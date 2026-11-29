#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Live registry resolver for the HUMANUXUI evidence gate (W1-A05b).

Fail-closed custom recipe: "HTTP 200 is not truth"; compare registry metadata
to the in-file claim; never fail open; never cache an error as success.

This script performs REAL live resolution with the Python 3 standard library
only (urllib). Resolution chain, one public identifier per request:

    DOI   -> Crossref REST -> OpenAlex (corroboration) -> Europe PMC (fallback)
    PMID  -> Europe PMC

No title/author text is ever sent to a third party: only the DOI/PMID, which
is a public identifier, is egressed. Bibliographic comparison happens locally
against the same primitives as the offline comparator:

    compare_metadata.JACCARD_THRESHOLD / title_jaccard / surnames /
    VERDICTS / gate_decision are imported, so verdict shapes cannot drift.
    Year tolerance is read from evidence/config.json ("year +/- 1").

Politeness / reliability:
    - Crossref polite pool: User-Agent carries a mailto contact.
    - <= 4 requests/second across ALL registries (token-timestamp throttle).
    - max 3 retries with exponential backoff on 429/5xx/network errors.
    - 404 is definitive (no retry); other 4xx and malformed 200 are failures.
    - --limit N caps the number of HTTP requests; exhausting the budget is a
      failure, never a pass. There is deliberately NO --skip flag.

Outputs evidence/live-report.json and evidence/live-report.md with checked_at,
registry, per-claim verdicts and a summary. Exit 0 only when every claim is
MATCH and no resolver error occurred; any MISMATCH / NOT_FOUND /
NO_MACHINE_ID / resolver failure exits non-zero.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Sequence

# Running as `python3 <path>/resolve_live.py` puts this dir on sys.path, but
# make the import explicit so copied scripts (Bats sandbox) behave predictably.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from compare_metadata import (  # noqa: E402
    JACCARD_THRESHOLD,
    ROOT,
    VERDICTS,
    YEAR_TOLERANCE,
    RegistryRecord,
    Resolver,
    Result,
    authors_agree,
    gate_decision,
    surname_list,
    title_jaccard,
    years_within,
)

LABEL = "LIVE REGISTRY COMPARISON (not a certification gate)"
DEFAULT_CONTACT = "evidence@humanuxui.org"
DEFAULT_RATE = 4.0  # <= 4 requests/second (polite pool)
DEFAULT_RETRIES = 3  # 3 retries after the first attempt
DEFAULT_TIMEOUT = 12.0  # seconds per HTTP request
BACKOFF_BASE = 1.0  # 1s, 2s, 4s ...
BACKOFF_CAP = 8.0
TAG_RE = re.compile(r"<[^>]+>")


class ResolverFailure(RuntimeError):
    """A live lookup could not be completed. Always fail closed."""


class BudgetExceeded(ResolverFailure):
    """The --limit request budget was exhausted."""


# --------------------------------------------------------------------------- #
# Claim shape: the offline Claim plus an optional PMID, both public IDs.
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class LiveClaim:
    finding_id: str
    doi: str | None
    pmid: str | None
    title: str
    authors: tuple[str, ...]
    year: int | None
    # Set when the corpus citation explicitly says "et al." / "et al": the
    # named surnames may then be an ordered prefix of the registry list.
    authors_abbreviated: bool = False

    @classmethod
    def from_dict(cls, raw: dict) -> "LiveClaim":
        doi = str(raw["doi"]).strip() if raw.get("doi") else None
        pmid = str(raw["pmid"]).strip() if raw.get("pmid") else None
        return cls(
            finding_id=str(raw.get("finding_id", "<unknown>")),
            doi=doi or None,
            pmid=pmid or None,
            title=str(raw.get("title", "")),
            authors=tuple(raw.get("authors", ()) or ()),
            year=(int(raw["year"]) if raw.get("year") is not None else None),
            authors_abbreviated=bool(raw.get("authors_abbreviated", False)),
        )

    def machine_id(self) -> tuple[str, str | None]:
        """Return (kind, identifier); 'none' means no machine-readable ID."""
        if self.doi:
            return "doi", self.doi
        if self.pmid:
            return "pmid", self.pmid
        return "none", None


def load_live_claims(path: Path) -> list[LiveClaim]:
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    rows = doc.get("claims", [])
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{path}: 'claims' must be a non-empty list")
    return [LiveClaim.from_dict(row) for row in rows]


# --------------------------------------------------------------------------- #
# Config ratification: read-only cross-check against the offline comparator.
# --------------------------------------------------------------------------- #
def read_config(evidence: Path, year_tolerance_override: int | None) -> dict:
    cfg = json.loads((evidence / "config.json").read_text(encoding="utf-8"))
    sim = float(cfg.get("similarity_threshold"))
    if abs(sim - JACCARD_THRESHOLD) > 1e-9:
        raise ValueError(
            f"config similarity_threshold {sim} != comparator JACCARD_THRESHOLD "
            f"{JACCARD_THRESHOLD} (fail closed)"
        )
    comparison = cfg.get("comparison", {})
    if list(comparison.get("verdicts", ())) != list(VERDICTS):
        raise ValueError(
            "config verdicts differ from comparator VERDICTS (fail closed)"
        )
    if not comparison.get("http_200_is_not_truth") or not comparison.get(
        "never_cache_429_as_success"
    ):
        raise ValueError("config fail-closed policies not ratified (fail closed)")

    method = str(comparison.get("method", ""))
    match = re.search(r"year\s*\+\s*/\s*-\s*(\d+)", method)
    year_tol = int(match.group(1)) if match else 0
    if year_tolerance_override is not None:
        year_tol = year_tolerance_override
    return {
        "similarity_threshold": sim,
        "year_tolerance": year_tol,
        "method": method,
        "http_200_is_not_truth": bool(comparison.get("http_200_is_not_truth")),
        "never_cache_429_as_success": bool(
            comparison.get("never_cache_429_as_success")
        ),
    }


# --------------------------------------------------------------------------- #
# Local helpers (all comparison is local; no corpus text is egressed).
# --------------------------------------------------------------------------- #
def _strip_tags(text: str) -> str:
    return TAG_RE.sub(" ", str(text)).strip()


def _date_parts_year(value: object) -> int | None:
    try:
        parts = value["date-parts"][0]  # type: ignore[index]
        for item in parts:
            if isinstance(item, int):
                return item
    except (KeyError, IndexError, TypeError):
        pass
    return None


def _crossref_record(doc: dict, doi: str, status: int) -> RegistryRecord:
    message = doc.get("message")
    if not isinstance(message, dict):
        raise ResolverFailure("Crossref HTTP 200 but no 'message' object (not truth)")
    titles = message.get("title") or []
    title = _strip_tags(str(titles[0])) if titles else ""
    authors = []
    for author in message.get("author", []) or []:
        family = str(author.get("family") or author.get("name") or "").strip()
        given = str(author.get("given") or "").strip()
        if family:
            authors.append(f"{family}, {given}" if given else family)
    year = None
    for field in ("published-print", "published-online", "issued", "created"):
        year = _date_parts_year(message.get(field))
        if year is not None:
            break
    return RegistryRecord(
        doi=doi.lower(),
        title=title,
        authors=tuple(authors),
        year=year,
        source="Crossref",
        http_status=status,
    )


def _openalex_record(doc: dict, doi: str, status: int) -> RegistryRecord:
    if not isinstance(doc.get("id"), str) and not doc.get("title"):
        raise ResolverFailure("OpenAlex HTTP 200 but no work object (not truth)")
    title = _strip_tags(str(doc.get("title") or doc.get("display_name") or ""))
    authors = []
    for authorship in doc.get("authorships", []) or []:
        author = authorship.get("author") or {}
        name = str(author.get("display_name") or "").strip()
        if name:
            authors.append(name)
    year = doc.get("publication_year")
    year = int(year) if isinstance(year, int) else None
    return RegistryRecord(
        doi=doi.lower(),
        title=title,
        authors=tuple(authors),
        year=year,
        source="OpenAlex",
        http_status=status,
    )


def _epmc_authors(author_string: str) -> tuple[str, ...]:
    """Europe PMC 'Lerner D, Keltner D.' -> ('Lerner, D', 'Keltner, D')."""
    out = []
    for chunk in str(author_string or "").split(","):
        words = chunk.strip().rstrip(".").split()
        if not words:
            continue
        surname = words[0]
        out.append(f"{surname}, {' '.join(words[1:])}" if len(words) > 1 else surname)
    return tuple(out)


def _epmc_record(
    doc: dict, identifier: str, status: int, kind: str
) -> RegistryRecord | None:
    result_list = doc.get("resultList")
    if not isinstance(result_list, dict):
        raise ResolverFailure("Europe PMC HTTP 200 but no resultList (not truth)")
    results = result_list.get("result") or []
    if not results:
        return None
    hit = results[0]
    title = _strip_tags(str(hit.get("title") or ""))
    year = hit.get("pubYear")
    try:
        year = int(year) if year is not None else None
    except (TypeError, ValueError):
        year = None
    source = f"Europe PMC ({kind})"
    return RegistryRecord(
        doi=identifier.lower() if kind == "doi" else "",
        title=title,
        authors=_epmc_authors(str(hit.get("authorString") or "")),
        year=year,
        source=source,
        http_status=status,
    )


def _records_agree(
    a: RegistryRecord, b: RegistryRecord, year_tolerance: int = YEAR_TOLERANCE
) -> bool:
    """Corroboration: identical title tokens, same people, year +/- 1.

    Both registries carry complete author lists, so the author clause stays
    exact (set equality of normalised surnames). The year clause uses the
    ratified tolerance from config instead of exact equality: a print/online
    one-year delta is legitimate, a larger delta still fails closed.
    """
    return (
        title_jaccard(a.title, b.title) >= 1.0
        and authors_agree(a.authors, b.authors)
        and years_within(a.year, b.year, year_tolerance)
    )


# --------------------------------------------------------------------------- #
# Live resolver: implements the OFFLINE Resolver interface, so verdict shapes
# and gate_decision are shared. resolve() returns RegistryRecord | None.
# --------------------------------------------------------------------------- #
class LiveResolver(Resolver):
    name = "live (Crossref -> OpenAlex -> Europe PMC)"

    def __init__(
        self,
        contact: str,
        rate: float = DEFAULT_RATE,
        max_retries: int = DEFAULT_RETRIES,
        timeout: float = DEFAULT_TIMEOUT,
        budget: int | None = None,
        year_tolerance: int = YEAR_TOLERANCE,
    ) -> None:
        if rate <= 0:
            raise ValueError("--rate must be > 0")
        if max_retries < 0:
            raise ValueError("--retries must be >= 0")
        if year_tolerance < 0:
            raise ValueError("year_tolerance must be >= 0")
        self.year_tolerance = year_tolerance
        self.contact = contact
        self._min_interval = 1.0 / rate
        self._max_retries = max_retries
        self._timeout = timeout
        self._budget = budget
        self.request_count = 0
        self.request_log: list[dict] = []
        self._last_request_at: float | None = None
        self.user_agent = (
            f"HUMANUXUI-evidence-gate/1.0 (https://humanuxui.org; mailto:{contact})"
        )

    # -- transport ---------------------------------------------------------- #
    def _get_json(
        self, url: str, registry: str, identifier: str | None
    ) -> tuple[int, dict] | None:
        """Return (status, doc) for a 2xx JSON response, None for 404.

        Never cache an error as success: only a valid JSON document from a 2xx
        becomes a record. 429/5xx/network errors retry with backoff then fail.
        """
        for attempt in range(self._max_retries + 1):
            # Throttle across ALL registries (<= rate requests/second).
            now = time.monotonic()
            if self._last_request_at is not None:
                wait = self._min_interval - (now - self._last_request_at)
                if wait > 0:
                    time.sleep(wait)
            if self._budget is not None and self.request_count >= self._budget:
                raise BudgetExceeded(
                    f"request budget {self._budget} exhausted before {registry} lookup"
                )

            self._last_request_at = time.monotonic()
            self.request_count += 1
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": self.user_agent,
                    "Accept": "application/json",
                },
                method="GET",
            )
            try:
                with urllib.request.urlopen(req, timeout=self._timeout) as response:
                    status = int(response.status)
                    raw = response.read()
                doc = json.loads(raw.decode("utf-8"))
                if not isinstance(doc, dict):
                    raise ResolverFailure(
                        f"{registry} HTTP {status} body is not a JSON object (not truth)"
                    )
                self.request_log.append(
                    {
                        "registry": registry,
                        "identifier": identifier,
                        "http_status": status,
                        "attempt": attempt + 1,
                        "outcome": "ok",
                    }
                )
                return status, doc
            except urllib.error.HTTPError as exc:
                status = int(exc.code)
                if status == 404:
                    self.request_log.append(
                        {
                            "registry": registry,
                            "identifier": identifier,
                            "http_status": status,
                            "attempt": attempt + 1,
                            "outcome": "not_found",
                        }
                    )
                    return None  # definitive; no retry, never a success cache
                transient = status == 429 or 500 <= status < 600
                self.request_log.append(
                    {
                        "registry": registry,
                        "identifier": identifier,
                        "http_status": status,
                        "attempt": attempt + 1,
                        "outcome": "retry" if transient else "error",
                    }
                )
                if not transient:
                    raise ResolverFailure(f"{registry} HTTP {status} (fail closed)")
            except (
                urllib.error.URLError,
                socket.timeout,
                TimeoutError,
                OSError,
            ) as exc:
                self.request_log.append(
                    {
                        "registry": registry,
                        "identifier": identifier,
                        "http_status": None,
                        "attempt": attempt + 1,
                        "outcome": "retry",
                        "error": f"{type(exc).__name__}: {exc}",
                    }
                )
            except (json.JSONDecodeError, UnicodeDecodeError) as exc:
                self.request_log.append(
                    {
                        "registry": registry,
                        "identifier": identifier,
                        "http_status": 200,
                        "attempt": attempt + 1,
                        "outcome": "error",
                        "error": f"malformed 200 body: {type(exc).__name__}",
                    }
                )
                # HTTP 200 with an unparseable body is NOT a success.
                raise ResolverFailure(f"{registry} HTTP 200 malformed body (not truth)")
            except ResolverFailure:
                raise

            if attempt < self._max_retries:
                time.sleep(min(BACKOFF_BASE * (2**attempt), BACKOFF_CAP))

        raise ResolverFailure(
            f"{registry} exhausted {self._max_retries} retries "
            f"(429/5xx/network; never cached as success)"
        )

    # -- registry lookups --------------------------------------------------- #
    def _crossref(self, doi: str) -> RegistryRecord | None:
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
        result = self._get_json(url, "Crossref", doi)
        if result is None:
            return None
        return _crossref_record(result[1], doi, result[0])

    def _openalex(self, doi: str) -> RegistryRecord | None:
        url = "https://api.openalex.org/works/https://doi.org/" + urllib.parse.quote(
            doi, safe=""
        )
        result = self._get_json(url, "OpenAlex", doi)
        if result is None:
            return None
        return _openalex_record(result[1], doi, result[0])

    def _epmc(self, identifier: str, kind: str) -> RegistryRecord | None:
        if kind == "doi":
            query = f'DOI:"{identifier}"'
        else:
            query = f"PMID:{identifier}"
        params = urllib.parse.urlencode(
            {"query": query, "format": "json", "pageSize": 1}
        )
        url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + params
        result = self._get_json(url, "Europe PMC", identifier)
        if result is None:
            return None
        return _epmc_record(result[1], identifier, result[0], kind)

    # -- Resolver interface ------------------------------------------------- #
    def resolve(self, identifier: str, kind: str = "doi") -> RegistryRecord | None:
        """Return one corroborated RegistryRecord, or None if not found.

        Signature keeps the offline ``resolve(doi) -> record | None`` contract
        (``kind`` defaults to 'doi'); disagreement between registries raises,
        mirroring OfflineFixtureResolver's fail-closed corroboration.
        """
        key = str(identifier).strip().lower()
        if not key:
            return None

        if kind == "pmid":
            return self._epmc(key, "pmid")

        cr = self._crossref(key)
        oa = self._openalex(key)
        if cr is not None and oa is not None:
            if not _records_agree(cr, oa, self.year_tolerance):
                raise ResolverFailure(
                    f"registry disagreement for {key}: Crossref vs OpenAlex (fail closed)"
                )
            return RegistryRecord(
                doi=key,
                title=cr.title,
                authors=cr.authors,
                year=cr.year,
                source="Crossref+OpenAlex (corroborated)",
                http_status=cr.http_status,
            )
        if cr is not None:
            return cr
        if oa is not None:
            return oa
        # Both DOI registries returned 404; Europe PMC is the last fallback.
        return self._epmc(key, "doi")


# --------------------------------------------------------------------------- #
# Comparison: faithful mirror of compare_metadata.compare() with the
# configured year tolerance. Verdict shapes, Jaccard floor and gate decision
# come from the offline comparator and cannot drift.
# --------------------------------------------------------------------------- #
def compare_live(
    claim: LiveClaim,
    resolver: LiveResolver,
    year_tolerance: int,
) -> Result:
    kind, identifier = claim.machine_id()
    base = {
        "doi": claim.doi,
        "pmid": claim.pmid,
        "finding_id": claim.finding_id,
    }

    if kind == "none":
        return Result(
            claim.finding_id,
            "NO_MACHINE_ID",
            "no DOI or PMID on the claim: cannot be machine-verified (fail-closed)",
            {**base, "caution": "NO_MACHINE_ID never passes the gate"},
        )

    record = resolver.resolve(identifier or "", kind)
    if record is None:
        return Result(
            claim.finding_id,
            "NOT_FOUND",
            f"{identifier} absent from {resolver.name} chain — not resolvable",
            {
                **base,
                "resolver": resolver.name,
                "registry": "Crossref/OpenAlex/Europe PMC",
            },
        )

    jaccard = title_jaccard(claim.title, record.title)
    claimed = surname_list(claim.authors)
    registered = surname_list(record.authors)
    author_ok = authors_agree(
        claim.authors, record.authors, abbreviated=claim.authors_abbreviated
    )
    year_ok = years_within(claim.year, record.year, year_tolerance)

    failed: list[str] = []
    if jaccard < JACCARD_THRESHOLD:
        failed.append(f"title Jaccard {jaccard:.3f} < {JACCARD_THRESHOLD:.2f}")
    if not author_ok:
        failed.append(f"author surnames {sorted(claimed)} != {sorted(registered)}")
    if not year_ok:
        failed.append(
            f"year {claim.year} != {record.year} (tolerance +/-{year_tolerance})"
        )

    verdict = "MISMATCH" if failed else "MATCH"
    return Result(
        claim.finding_id,
        verdict,
        "; ".join(failed) if failed else "title/author/year all agree",
        {
            **base,
            "jaccard": round(jaccard, 4),
            "claimed_surnames": sorted(claimed),
            "registry_surnames": sorted(registered),
            "claimed_year": claim.year,
            "registry_year": record.year,
            "registry_title": record.title,
            "http_status": record.http_status,
            "source": record.source,
            "registry": record.source,
            "year_tolerance": year_tolerance,
            "resolver": resolver.name,
            "machine_id": identifier,
            "machine_id_kind": kind,
        },
    )


# --------------------------------------------------------------------------- #
# Reports.
# --------------------------------------------------------------------------- #
def _now() -> str:
    return (
        datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    )


def build_report(
    checked_at: str,
    label: str,
    config: dict,
    resolver: LiveResolver,
    rows: list[dict],
    summary: dict,
    proven: bool,
    notes: list[str],
) -> dict:
    return {
        "checked_at": checked_at,
        "label": label,
        "resolver": resolver.name,
        "registry": "Crossref -> OpenAlex -> Europe PMC",
        "registry_chain": ["Crossref", "OpenAlex", "Europe PMC"],
        "config": {
            "similarity_threshold": config["similarity_threshold"],
            "year_tolerance": config["year_tolerance"],
            "method": config["method"],
            "http_200_is_not_truth": config["http_200_is_not_truth"],
            "never_cache_429_as_success": config["never_cache_429_as_success"],
        },
        "transport": {
            "library": "python3-stdlib-urllib",
            "user_agent_contact": resolver.contact,
            "rate_limit_rps": round(1.0 / resolver._min_interval, 4),
            "max_retries": resolver._max_retries,
            "timeout_s": resolver._timeout,
            "request_budget": resolver._budget,
            "request_count": resolver.request_count,
        },
        "requests": resolver.request_log,
        "results": rows,
        "summary": summary,
        "proven": proven,
        "notes": notes,
    }


def write_reports(report: dict, evidence: Path) -> tuple[Path, Path]:
    evidence.mkdir(parents=True, exist_ok=True)
    json_path = evidence / "live-report.json"
    md_path = evidence / "live-report.md"
    json_path.write_text(
        json.dumps(report, indent=2, sort_keys=False) + "\n", encoding="utf-8"
    )

    summary = report["summary"]
    lines = [
        # REUSE-IgnoreStart
        "<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->",
        # REUSE-IgnoreEnd
        "<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->",
        "",
        "# Live registry comparison report",
        "",
        f"- **checked_at:** {report['checked_at']}",
        f"- **label:** {report['label']}",
        f"- **registry chain:** {report['registry']}",
        f"- **resolver:** {report['resolver']}",
        f"- **threshold:** Jaccard {report['config']['similarity_threshold']:.2f}; "
        f"year +/-{report['config']['year_tolerance']}",
        f"- **requests:** {report['transport']['request_count']} "
        f"(<= {report['transport']['rate_limit_rps']:.0f}/s, "
        f"{report['transport']['max_retries']} retries max)",
        f"- **proven:** {report['proven']}",
        f"- **gate:** {summary['gate']}",
        "",
        "HTTP 200 is not truth: a resolved record is still compared token-by-token "
        "against the in-file claim. 429/5xx are never cached as success. "
        "This is a registry comparison, not a certification or a bypass of human ratification.",
        "",
        "## Summary",
        "",
        "| Metric | Value |",
        "| --- | ---: |",
    ]
    for key in ("claims", *VERDICTS, "RESOLVER_ERROR"):
        lines.append(f"| {key} | {summary.get(key, 0)} |")
    lines += [
        f"| gate | {summary['gate']} |",
        "",
        "## Per-claim verdicts",
        "",
        "| finding_id | verdict | registry | jaccard | reason |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for row in report["results"]:
        details = row.get("details", {})
        reason = str(row.get("reason", "")).replace("|", "\\|")
        lines.append(
            f"| {row.get('finding_id', '')} | {row.get('verdict', '')} | "
            f"{details.get('registry') or '-'} | {details.get('jaccard', '-')} | {reason} |"
        )
    lines += ["", "## Notes", ""]
    for note in report["notes"]:
        lines.append(f"- {note}")
    lines.append("")
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return json_path, md_path


# --------------------------------------------------------------------------- #
# CLI.  There is deliberately NO --skip / --bypass flag.
# --------------------------------------------------------------------------- #
def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--evidence", type=Path, default=None)
    parser.add_argument("--claims", type=Path, default=None)
    parser.add_argument(
        "--contact",
        default=os.environ.get("HUX_EVIDENCE_CONTACT", DEFAULT_CONTACT),
        help="mailto contact for the Crossref polite pool User-Agent",
    )
    parser.add_argument("--rate", type=float, default=DEFAULT_RATE)
    parser.add_argument("--retries", type=int, default=DEFAULT_RETRIES)
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    parser.add_argument(
        "--limit", type=int, default=None, help="cap the number of HTTP requests"
    )
    parser.add_argument(
        "--year-tolerance", type=int, default=None, help="override configured +/- years"
    )
    args = parser.parse_args(argv)

    root = args.root.resolve()
    evidence = (args.evidence or (root / "evidence")).resolve()
    claims_path = (args.claims or (evidence / "corrected-rows.json")).resolve()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be >= 1")

    notes: list[str] = []
    empty_summary = {
        "claims": 0,
        **{name: 0 for name in VERDICTS},
        "RESOLVER_ERROR": 0,
        "gate": "FAIL",
    }
    checked_at = _now()
    resolver = LiveResolver(
        contact=args.contact,
        rate=args.rate,
        max_retries=args.retries,
        timeout=args.timeout,
        budget=args.limit,
    )

    def finish(
        label: str, cfg: dict, rows: list[dict], summary: dict, proven: bool
    ) -> int:
        report = build_report(
            checked_at, label, cfg, resolver, rows, summary, proven, notes
        )
        json_path, md_path = write_reports(report, evidence)
        print(f"REPORT: {label}")
        print(f"wrote {json_path}")
        print(f"wrote {md_path}")
        return 0 if summary["gate"] == "PASS" and proven else 1

    # Config and input failures are NOT PROVEN (exit 2), never a pass.
    try:
        cfg = read_config(evidence, args.year_tolerance)
        claims = load_live_claims(claims_path)
    except (ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(f"INPUT-FAIL: {exc}", file=sys.stderr)
        notes.append(f"INPUT-FAIL: {exc}")
        return finish(
            f"NOT PROVEN ({LABEL}; input/config failure)",
            {
                "similarity_threshold": JACCARD_THRESHOLD,
                "year_tolerance": args.year_tolerance or 0,
                "method": "unreadable",
                "http_200_is_not_truth": True,
                "never_cache_429_as_success": True,
            },
            [],
            empty_summary,
            False,
        )

    # Corroboration must use the same ratified tolerance as the claim check.
    resolver.year_tolerance = cfg["year_tolerance"]

    print(f"REPORT: {LABEL}")
    print(
        f"resolver={resolver.name} network=live verification_bypass=none "
        f"contact={resolver.contact} rate<={args.rate}/s retries={args.retries} "
        f"limit={args.limit}"
    )
    print(
        f"claims={len(claims)} threshold={cfg['similarity_threshold']:.2f} "
        f"year_tolerance=+/-{cfg['year_tolerance']}"
    )

    rows: list[dict] = []
    for claim in claims:
        try:
            result = compare_live(claim, resolver, cfg["year_tolerance"])
            error = None
        except (ResolverFailure, ValueError, OSError, KeyError, TypeError) as exc:
            # Resolver failure is its own fail-closed failure class.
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

        decision = gate_decision(result)
        rows.append(
            {
                "finding_id": result.finding_id,
                "verdict": result.verdict,
                "reason": result.reason,
                "gate": decision,
                "error": error,
                "details": dict(result.details),
            }
        )
        print(f"{result.finding_id} {result.verdict} [{decision}] {result.reason}")

    counts = {name: sum(1 for r in rows if r["verdict"] == name) for name in VERDICTS}
    resolver_errors = sum(1 for r in rows if r["verdict"] == "RESOLVER_ERROR")
    failures = sum(1 for r in rows if r["gate"] == "FAIL")
    summary = {
        "claims": len(rows),
        **counts,
        "RESOLVER_ERROR": resolver_errors,
        "gate": "PASS" if failures == 0 else "FAIL",
    }
    proven = resolver_errors == 0
    label = LABEL if proven else f"NOT PROVEN ({LABEL}; resolver failure)"

    print(
        "claims={total} MATCH={MATCH} MISMATCH={MISMATCH} "
        "NOT_FOUND={NOT_FOUND} NO_MACHINE_ID={NO_MACHINE_ID} "
        "RESOLVER_ERROR={RESOLVER_ERROR} requests={requests}".format(
            total=len(rows),
            requests=resolver.request_count,
            **counts,
            RESOLVER_ERROR=resolver_errors,
        )
    )
    print(
        "MISMATCH => FAIL; NOT_FOUND, NO_MACHINE_ID and resolver errors also "
        "fail closed (no skip flag)"
    )
    if not proven:
        print("NOT PROVEN: live resolver did not complete every claim", file=sys.stderr)
        notes.append("NOT PROVEN: live resolver did not complete every claim")
    print(f"GATE: {summary['gate']} ({label})")
    return finish(label, cfg, rows, summary, proven)


if __name__ == "__main__":
    raise SystemExit(main())
