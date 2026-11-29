#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Sampled live re-audit of >=36 DOI-bearing corpus findings (audit-scale).

Custom recipe: "a certification is only as wide as its sample".  This script
EXPANDS THE NET: it reads the real corpus (psychology-research/P01..P25 and
research/paths-*.md), harvests the DOI/PMID plus the title/author/year claim
from the in-file citation text, and re-checks every harvested claim against
the free public registries Crossref -> OpenAlex -> Europe PMC.

It does NOT reimplement verification: the four verdicts, the 0.80 Jaccard
threshold, the comparison and the fail-closed rules are imported from
compare_metadata.py and resolve_live.py.  LiveResolver, compare_live,
read_config, LiveClaim, Result, ResolverFailure and gate_decision are reused
verbatim, so verdict shapes cannot drift from the existing resolver.

Caveat (emitted verbatim in both reports):
    sampled re-audit; unsampled rows not verified; not a certification gate

Politeness / reliability: contact is read from HUX_CONTACT and the run refuses
to start when it is empty; <=4 requests/second across all registries; 3 retries
with exponential backoff on 429/5xx/network; HTTP 200 is not truth; 404 is
definitive; 429 is never cached as success.  No paid API and no credential is
printed (the contact value is only placed in the outbound User-Agent).

Exit codes:
    0  audit completed (>=36 findings, no resolver failure)
    1  resolver failure, or negative control tripped (fabricated DOI present)
    2  input/config failure (empty HUX_CONTACT, too few findings, config drift)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence

# Same explicit-path import pattern as resolve_live.py.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from compare_metadata import JACCARD_THRESHOLD, ROOT, YEAR_TOLERANCE  # noqa: E402
from resolve_live import (  # noqa: E402
    DEFAULT_RATE,
    DEFAULT_RETRIES,
    DEFAULT_TIMEOUT,
    LABEL,
    LiveClaim,
    LiveResolver,
    ResolverFailure,
    Result,
    build_report,
    compare_live,
    gate_decision,
    read_config,
)

CAVEAT = "sampled re-audit; unsampled rows not verified; not a certification gate"
MIN_SAMPLE = 36
DEFAULT_SAMPLE = 40

# A DOI is a public identifier; only this text is extracted from the corpus and
# only the identifier is egressed. Title/author/year comparison stays local.
DOI_RE = re.compile(
    r"(?:https?://(?:dx\.)?doi\.org/|DOI\s*:\s*\[?|doi\s*:\s*)"
    r"(10\.\d{4,9}/[^\s\]>;,\"'\u2014\u2013]+)",
    re.IGNORECASE,
)
PMID_RE = re.compile(r"\bPMID\s*[:\-]?\s*(\d{6,9})\b", re.IGNORECASE)
PUBMED_URL_RE = re.compile(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", re.IGNORECASE)
YEAR_RE = re.compile(r"\((1[89]\d{2}|20\d{2})[a-z]?\)")
AUTHOR_RE = re.compile(r"\b([A-Z][A-Za-z\u00c0-\u00ff'’-]+,\s*(?:[A-Z]\.\s*){1,4})")
LABEL_PREFIX_RE = re.compile(
    r"^(?:review|replication failure|see also|plus|chapter|summary|open PDF|PDF)\s*[:\-]?\s*",
    re.IGNORECASE,
)
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]*\)")
ET_AL_RE = re.compile(r"\bet\s+al\.?", re.IGNORECASE)
TITLE_FIELD_RE = re.compile(r"\bTitle\s*:\s*(.+)", re.IGNORECASE)
QUOTE_OPEN = ('"', "\u201c", "\u201e")
QUOTE_CLOSE_RE = re.compile(r'["\u201d\u201e]')
TITLE_TOKEN_RE = re.compile(r"[A-Za-z0-9]+")


def _now() -> str:
    return (
        datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    )


# --------------------------------------------------------------------------- #
# Corpus citation parsing (local only; no network here).
# --------------------------------------------------------------------------- #
def _clean_doi(raw: str) -> str:
    return raw.strip().rstrip(".,;:)\"'")


def _tidy_title(value: str) -> str:
    """Drop DOI/URL tails and surrounding punctuation from a title candidate."""
    value = re.split(r"\bDOI\s*:", value, maxsplit=1, flags=re.IGNORECASE)[0]
    value = re.sub(r"https?://\S+", " ", value)
    return value.strip(" .;:,\u2014\u2013")


def _extract_title(tail: str) -> str:
    """Return the title claim from the text following the (year).

    Never reduce a title to a quoted nickname: in a citation such as
    ``"Technoference": The interference of technology ...`` the quotation is
    the first clause of one long title, not a standalone short title. A
    structured ``Title:`` field takes precedence; otherwise take the longest
    sensible segment before the *italic journal* boundary, keeping a leading
    quoted nickname when more title text follows it.
    """
    text = MD_LINK_RE.sub(r"\1", tail)
    text = re.sub(r"https?://\S+", " ", text)
    text = LABEL_PREFIX_RE.sub("", text)
    text = text.strip(" .;:,\u2014\u2013")
    if not text:
        return ""

    # 1. Explicit structured field — authoritative over any heuristic.
    field = TITLE_FIELD_RE.search(text)
    if field:
        field_text = _tidy_title(field.group(1))
        field_boundary = re.search(r"[.,?!]\s*\*", field_text)
        if field_boundary:
            field_text = _tidy_title(field_text[: field_boundary.start()])
        return field_text

    # 2. Longest segment before the italic journal / year boundary.
    boundary = re.search(r"[.,?!]\s*\*", text)
    candidate = _tidy_title(text[: boundary.start()] if boundary else text)
    if not candidate:
        return ""

    # 3. Quoted-title handling. A quotation that is followed by a colon and
    # further title prose is a nickname inside one title, not the whole title.
    if candidate[0] in QUOTE_OPEN:
        closing = QUOTE_CLOSE_RE.search(candidate[1:])
        if closing:
            end = 1 + closing.start()
            inner = candidate[1:end].strip(" .;:")
            remainder = candidate[end + 1 :].lstrip(" .;:,:").strip(" .;:,")
            if re.match(r"\*", remainder):  # quoted title, then *journal*
                return inner
            # Keep the nickname plus the rest when the remainder contains
            # substantive title text (P25-f02: "Technoference": The ...).
            if len(TITLE_TOKEN_RE.findall(remainder)) >= 3:
                return candidate
            return inner
        return candidate[1:].strip(" .;:")

    if candidate.startswith("*"):
        closing = re.search(r"\*", candidate[1:])
        if closing:
            return candidate[1 : 1 + closing.start()].strip(" .;:")
    return candidate


def parse_citation(segment: str, doi: str, finding_id: str) -> LiveClaim | None:
    """Build one claim from one citation segment; None when too weak to audit."""
    year_match = YEAR_RE.search(segment)
    if year_match is None:
        return None
    year = int(year_match.group(1))
    head = LABEL_PREFIX_RE.sub("", segment[: year_match.start()]).strip().rstrip(",;:-")
    authors = tuple(a.strip() for a in AUTHOR_RE.findall(head))
    title = _extract_title(segment[year_match.end() :])
    if not authors or len(title) < 10 or re.search(r"\bDOI\s*:", title, re.IGNORECASE):
        return None  # cannot form a faithful title/author/year claim

    pmid_match = PMID_RE.search(segment) or PUBMED_URL_RE.search(segment)
    pmid = pmid_match.group(1) if pmid_match else None
    return LiveClaim(
        finding_id=finding_id,
        doi=doi,
        pmid=pmid,
        title=title,
        authors=authors,
        year=year,
        authors_abbreviated=bool(ET_AL_RE.search(segment)),
    )


def _finding_id(source: Path, line_no: int, cells: list[str]) -> str:
    stem = source.stem.split("-")[0]  # e.g. P01
    if cells and re.fullmatch(r"\d+", cells[0].strip()):
        return f"{stem}-f{int(cells[0].strip()):02d}"
    return f"{stem}-l{line_no}"


def harvest(root: Path, target: int) -> tuple[list[LiveClaim], dict]:
    """Round-robin sample >=target DOI-bearing claims across the real corpus."""
    corpus = sorted((root / "psychology-research").glob("P*.md"))
    corpus += sorted((root / "research").glob("paths-*.md"))
    if not corpus:
        raise ValueError(
            "no corpus files found under psychology-research/ or research/"
        )

    per_file: dict[str, list[LiveClaim]] = {}
    seen: set[tuple[str, str, int | None]] = set()
    files_with_hits = 0
    for source in corpus:
        claims: list[LiveClaim] = []
        for line_no, line in enumerate(
            source.read_text(encoding="utf-8").splitlines(), start=1
        ):
            if not line.lstrip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            source_cells = [c for c in cells if DOI_RE.search(c)]
            if not source_cells:
                continue
            # The citation column is the one with the richest citation text.
            cell = max(source_cells, key=len)
            fid = _finding_id(source, line_no, cells)
            segments = re.split(r"\s*;\s*", cell)
            local_dois: dict[str, tuple[LiveClaim, int]] = {}
            for segment in segments:
                for match in DOI_RE.finditer(segment):
                    doi = _clean_doi(match.group(1))
                    if not doi:
                        continue
                    claim = parse_citation(segment, doi, fid)
                    if claim is None:
                        continue
                    quality = len(claim.title) + 10 * len(claim.authors)
                    if doi not in local_dois or quality > local_dois[doi][1]:
                        local_dois[doi] = (claim, quality)
            for claim, _ in local_dois.values():
                key = (claim.doi.lower(), claim.title.lower(), claim.year)
                if key in seen:
                    continue
                seen.add(key)
                claims.append(claim)
        if claims:
            per_file[source.name] = claims
            files_with_hits += 1

    selected: list[LiveClaim] = []
    for index in range(max((len(v) for v in per_file.values()), default=0)):
        for name in sorted(per_file):
            if index < len(per_file[name]):
                selected.append(per_file[name][index])
                if len(selected) >= target:
                    break
        if len(selected) >= target:
            break

    meta = {
        "corpus_files_scanned": len(corpus),
        "corpus_files_with_claims": files_with_hits,
        "parseable_claims": sum(len(v) for v in per_file.values()),
        "harvest_strategy": "round-robin across corpus files; dedup by (doi,title,year)",
    }
    return selected, meta


# --------------------------------------------------------------------------- #
# Reports.
# --------------------------------------------------------------------------- #
def write_reports(report: dict, evidence: Path) -> tuple[Path, Path]:
    evidence.mkdir(parents=True, exist_ok=True)
    json_path = evidence / "live-audit-36.json"
    md_path = evidence / "live-audit-36.md"
    json_path.write_text(
        json.dumps(report, indent=2, sort_keys=False) + "\n", encoding="utf-8"
    )

    summary = report["summary"]
    verdict_counts = report["verdict_counts"]
    lines = [
        # REUSE-IgnoreStart
        "<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->",
        # REUSE-IgnoreEnd
        "<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->",
        "",
        "# Live audit 36 — sampled re-audit",
        "",
        f"**CAVEAT: {CAVEAT}**",
        "",
        f"- **checked_at:** {report['checked_at']}",
        f"- **registry:** {report['registry']}",
        f"- **sample_size:** {report['sample_size']}",
        f"- **resolver:** {report['resolver']}",
        f"- **threshold:** Jaccard {report['config']['similarity_threshold']:.2f}; "
        f"year +/-{report['config']['year_tolerance']}",
        f"- **requests:** {report['transport']['request_count']} "
        f"(<= {report['transport']['rate_limit_rps']:.0f}/s, "
        f"{report['transport']['max_retries']} retries max)",
        f"- **outcome:** {report['outcome']}",
        "",
        "HTTP 200 is not truth: a resolved record is still compared token-by-token "
        "against the in-file claim. 429/5xx are never cached as success. Only the "
        "public DOI/PMID is egressed; no corpus prose is sent to a third party.",
        "",
        "## Verdict counts",
        "",
        "| Verdict | Count |",
        "| --- | ---: |",
    ]
    for key in (
        "MATCH",
        "MISMATCH",
        "NOT_FOUND",
        "NO_MACHINE_ID",
        "RESOLVER_ERROR",
        "TOTAL",
    ):
        lines.append(f"| {key} | {verdict_counts.get(key, summary.get(key, 0))} |")
    lines += [
        "",
        "## Per-finding rows",
        "",
        "| finding_id | doi/pmid | verdict | gate | registry | jaccard | reason |",
        "| --- | --- | --- | --- | --- | ---: | --- |",
    ]
    for row in report["results"]:
        d = row.get("details", {})
        ident = d.get("machine_id") or d.get("doi") or d.get("pmid") or "-"
        reason = str(row.get("reason", "")).replace("|", "\\|")
        lines.append(
            f"| {row.get('finding_id', '')} | {ident} | {row.get('verdict', '')} | "
            f"{row.get('gate', '')} | {d.get('registry') or '-'} | "
            f"{d.get('jaccard', '-')} | {reason} |"
        )
    lines += ["", "## Notes", ""]
    for note in report["notes"]:
        lines.append(f"- {note}")
    lines.append("")
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return json_path, md_path


# --------------------------------------------------------------------------- #
# CLI.
# --------------------------------------------------------------------------- #
def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--evidence", type=Path, default=None)
    parser.add_argument("--sample-size", type=int, default=DEFAULT_SAMPLE)
    parser.add_argument("--rate", type=float, default=DEFAULT_RATE)
    parser.add_argument("--retries", type=int, default=DEFAULT_RETRIES)
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    parser.add_argument(
        "--negative-control",
        metavar="DOI",
        default=None,
        help="append a deliberately fabricated DOI and prove it is rejected",
    )
    args = parser.parse_args(argv)

    root = args.root.resolve()
    evidence = (args.evidence or (root / "evidence")).resolve()
    if args.sample_size < MIN_SAMPLE:
        parser.error(f"--sample-size must be >= {MIN_SAMPLE}")
    if args.rate <= 0 or args.rate > 4.0:
        parser.error("--rate must be > 0 and <= 4 requests/second")
    if args.retries < 0:
        parser.error("--retries must be >= 0")

    # Fail closed when the polite-pool contact is missing. Never print it.
    contact = os.environ.get("HUX_CONTACT", "").strip()
    if not contact:
        print(
            "INPUT-FAIL: HUX_CONTACT is empty; refusing to run (fail closed)",
            file=sys.stderr,
        )
        return 2

    checked_at = _now()
    notes: list[str] = []

    def fail_input(message: str) -> int:
        notes.append(f"INPUT-FAIL: {message}")
        print(f"INPUT-FAIL: {message}", file=sys.stderr)
        # Schema-complete so the fail-closed artefact is still written when the
        # input/config read fails (e.g. evidence/config.json absent). Missing
        # keys here used to make write_reports() raise KeyError: 'resolver'.
        empty_report = {
            "checked_at": checked_at,
            "label": f"NOT PROVEN ({LABEL}; input failure)",
            "registry": "Crossref -> OpenAlex -> Europe PMC",
            "sample_size": 0,
            "verdict_counts": {},
            "caveat": CAVEAT,
            "results": [],
            "summary": {"TOTAL": 0, "gate": "FAIL"},
            "resolver": "none (input failure; no resolver launched)",
            "config": {
                "similarity_threshold": JACCARD_THRESHOLD,
                "year_tolerance": YEAR_TOLERANCE,
            },
            "transport": {
                "request_count": 0,
                "rate_limit_rps": 0.0,
                "max_retries": 0,
            },
            "outcome": "AUDIT-INCOMPLETE",
            "notes": notes,
        }
        write_reports(empty_report, evidence)
        return 2

    try:
        cfg = read_config(evidence, None)
        claims, meta = harvest(root, args.sample_size)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        return fail_input(f"{type(exc).__name__}: {exc}")

    if len(claims) < MIN_SAMPLE:
        return fail_input(
            f"only {len(claims)} DOI-bearing claims parsed "
            f"(need >= {MIN_SAMPLE}); never fail open"
        )

    negative = None
    if args.negative_control:
        negative = LiveClaim(
            finding_id="NEGATIVE-CONTROL",
            doi=args.negative_control.strip(),
            pmid=None,
            title="Deliberately fabricated citation used as a negative control",
            authors=("Fabricated",),
            year=1900,
        )

    resolver = LiveResolver(
        contact=contact,
        rate=args.rate,
        max_retries=args.retries,
        timeout=args.timeout,
        year_tolerance=cfg["year_tolerance"],
    )

    print(f"REPORT: {LABEL} — sampled re-audit (not a certification gate)")
    print(
        f"registry=Crossref -> OpenAlex -> Europe PMC "
        f"rate<={args.rate}/s retries={args.retries} "
        f"contact_source=HUX_CONTACT (value withheld)"
    )
    print(
        f"corpus_files_scanned={meta['corpus_files_scanned']} "
        f"files_with_claims={meta['corpus_files_with_claims']} "
        f"parseable_claims={meta['parseable_claims']} "
        f"findings={len(claims)} threshold={cfg['similarity_threshold']:.2f} "
        f"year_tolerance=+/-{cfg['year_tolerance']}"
    )
    if negative is not None:
        print(f"negative_control_injected_doi={negative.doi}")

    rows: list[dict] = []
    for claim in [*claims, *([negative] if negative is not None else [])]:
        try:
            result = compare_live(claim, resolver, cfg["year_tolerance"])
            error = None
        except (ResolverFailure, ValueError, OSError, KeyError, TypeError) as exc:
            error = f"{type(exc).__name__}: {exc}"
            result = Result(
                claim.finding_id,
                "RESOLVER_ERROR",
                error,
                {
                    "doi": claim.doi,
                    "pmid": claim.pmid,
                    "finding_id": claim.finding_id,
                    "registry": None,
                    "resolver": resolver.name,
                },
            )
            notes.append(f"{claim.finding_id}: resolver failure: {error}")
        rows.append(
            {
                "finding_id": result.finding_id,
                "verdict": result.verdict,
                "reason": result.reason,
                "gate": gate_decision(result),
                "error": error,
                "details": dict(result.details),
            }
        )
        print(
            f"{result.finding_id} {result.verdict} [{gate_decision(result)}] {result.reason}"
        )

    counts = {
        name: sum(1 for r in rows if r["verdict"] == name)
        for name in (
            "MATCH",
            "MISMATCH",
            "NOT_FOUND",
            "NO_MACHINE_ID",
            "RESOLVER_ERROR",
        )
    }
    resolver_errors = counts["RESOLVER_ERROR"]
    verdict_counts = dict(counts)
    verdict_counts["TOTAL"] = len(rows)
    passing = sum(1 for r in rows if r["gate"] == "PASS")
    summary = {
        "TOTAL": len(rows),
        **counts,
        "sampled_gate_pass": passing,
        "sampled_gate_fail": len(rows) - passing,
        "gate": "PASS" if passing == len(rows) else "FAIL",
    }

    report = build_report(
        checked_at,
        f"{LABEL} — sampled re-audit (not a certification gate)",
        cfg,
        resolver,
        rows,
        summary,
        resolver_errors == 0,
        notes,
    )
    report.update(
        {
            "label": f"{LABEL} — sampled re-audit",
            "sample_size": len(claims),  # corpus findings only; control excluded
            "verdict_counts": verdict_counts,
            "caveat": CAVEAT,
            "harvest": meta,
            "outcome": "AUDIT-COMPLETE" if resolver_errors == 0 else "AUDIT-INCOMPLETE",
            "contact_source": "HUX_CONTACT (value withheld)",
            "negative_control": None,
        }
    )
    # The contact is a mailto address for registries, not a credential: do not
    # persist its value in the report or echo it to stdout.
    report["transport"].pop("user_agent_contact", None)

    control_exit = 0
    if negative is not None:
        control_row = next(r for r in rows if r["finding_id"] == "NEGATIVE-CONTROL")
        rejected = control_row["verdict"] != "MATCH"
        report["negative_control"] = {
            "doi": negative.doi,
            "verdict": control_row["verdict"],
            "rejected": rejected,
            "expected": "NOT_FOUND or non-MATCH; MATCH would be fail-open",
        }
        if rejected:
            print(
                f"NEGATIVE CONTROL: PASS — fabricated DOI rejected "
                f"({control_row['verdict']}); exiting non-zero as fail-closed proof"
            )
        else:
            print(
                "NEGATIVE CONTROL: FAIL — fabricated DOI was accepted "
                "(fail-open); exiting non-zero",
                file=sys.stderr,
            )
        control_exit = 1

    json_path, md_path = write_reports(report, evidence)
    print(
        "findings={total} MATCH={MATCH} MISMATCH={MISMATCH} "
        "NOT_FOUND={NOT_FOUND} NO_MACHINE_ID={NO_MACHINE_ID} "
        "RESOLVER_ERROR={RESOLVER_ERROR} requests={requests}".format(
            total=len(claims), requests=resolver.request_count, **counts
        )
    )
    print(f"sample_size={len(claims)} (minimum {MIN_SAMPLE}) caveat: {CAVEAT}")
    print(f"wrote {json_path}")
    print(f"wrote {md_path}")

    if resolver_errors:
        print(
            "AUDIT-INCOMPLETE: resolver did not complete every claim", file=sys.stderr
        )
        return 1
    if control_exit:
        return control_exit
    print(f"OUTCOME: AUDIT-COMPLETE (not a certification gate)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
