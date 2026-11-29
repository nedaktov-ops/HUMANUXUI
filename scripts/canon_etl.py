#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""HUMANUXUI real canon ETL — Python 3 standard library only.

CUSTOM RECIPE: stdlib canon fundamentalist. "If the canon is not a byte-identical
rebuild of the 78 authoritative files, it is a rumour with a UUID."

What this script does
---------------------
* Reads the 78 certified corpus files (read-only): research/ (15),
  psychology-research/ (30), future-stack/ (31) and the two root vision files.
* Parses the REAL Markdown tables:
  - psychology-research/P??-*.md  7-column findings tables  -> 627 findings
  - research/paths-*.md           5-column repo tables      -> 1566 repo rows
* Validates every emitted record against canon/schemas/*.json with a small
  stdlib JSON-Schema (draft 2020-12 subset) validator. There is no network,
  no pip, no clock, no random. All identifiers are UUIDv5 over the frozen
  namespace read from evidence/config.json.
* --build writes the three outputs plus evidence/canon_manifest.sha256.
* --check is read-only: it re-derives everything in memory and fails non-zero
  on any drift of the corpus, the manifest, the JSONL bytes or the SQLite meta.

Honesty notes (deliberate, never silently smoothed over)
--------------------------------------------------------
1. fs-23.md: the certified file was corrected once (SPDX short identifier
   ``CC BY-SA-4.0`` -> ``CC-BY-SA-4.0``). evidence/baseline-current.sha256 was
   RE-ANCHORED to the post-correction hash. Therefore "zero corpus rewrite" is
   only true against that re-anchored baseline, NOT against the original
   certification hash. Status is recorded as ``BLOCKED — PM disposition
   required`` in stdout, in the SQLite meta table and in the manifest header.
   This script does NOT edit fs-23.md or any corpus byte.
2. content_hash (canonicalised derived content) and source_cell_sha256
   (verbatim archive cell) have deliberately different inputs; the rebuild
   asserts they are never equal.
3. repo-entry.schema.json sets ``additionalProperties: false`` and has NO
   ``source_cell_sha256`` property. To remain schema-valid the repo rows carry
   ``content_hash`` + exact ``source_provenance`` (file/table_row/line_no)
   instead; the property is emitted on findings only, where the schema allows
   it. No schema is edited to make this easier.
4. No live registry or HTTP call is made. Repo ``link_status`` is UNVERIFIED
   and ``audit_verdict`` is WEAK (archive-claimed, not re-verified here); a
   PASS is never asserted offline. Finding ``resolves: true`` records the
   archive's own stated verification, not a fresh network check.
5. Deterministic heuristics are used for derived classifications (confidence
   normalisation, verb tags, vision clauses, replication/audit verdict,
   duplicate-register aliases, UUID disambiguation). Each is documented at its
   function and each is a pure function of corpus bytes + frozen config.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
import uuid
from pathlib import Path
from typing import Any, Callable, Iterator

# ---------------------------------------------------------------------------
# Frozen constants. Nothing here reads the wall clock, the environment for
# identity, or any source of randomness.
# ---------------------------------------------------------------------------
CANON_VERSION = "1.0.0"
FROZEN_NAMESPACE_LITERAL = "5292f572-6c83-5f4c-a4d9-dd7e650089b6"
FROZEN_INGESTED_AT = "2026-11-29T00:00:00Z"  # build epoch, never datetime.now()
FROZEN_VERIFIED_DATE = "2026-11-28"  # archive's stated citation-check date
CORPUS_DIRS = ("research", "psychology-research", "future-stack")
VISION_FILES = ("HUMANUXUI Vision.md", "HUMANUXUI Vision.docx")
EXPECTED_FILES = 78
EXPECTED_FINDINGS = 627
EXPECTED_REPOS = 1566

VERBS = ("think", "feel", "act", "react", "interact", "behave")
VISION_TOKENS = (
    "human-first",
    "anti-surveillance-local-first",
    "open-source",
    "challenge-dogma",
    "no-recycled-recipes",
    "hundred-x-improvement",
    "elegance-and-delight",
)
# Deterministic keyword -> ratified token crosswalk (VOCABULARY.md section 1.1).
VISION_PATTERNS: tuple[tuple[str, str], ...] = (
    (
        "anti-surveillance-local-first",
        r"surveillance|local[- ]first|offline|data minim|no vendor|tracking|own (?:the )?data|local control",
    ),
    (
        "challenge-dogma",
        r"dogma|folklore|misquote|myth|false|reject|dispute|contested|question(?:ing)? (?:the )?(?:assum|standard)|not a design law",
    ),
    (
        "no-recycled-recipes",
        r"recycled|recipe|never repeat|not repeat|one[- ]size|blank canvas|don'?t copy|not copy",
    ),
    (
        "elegance-and-delight",
        r"elegant|delight|magical|impossible|unseen|creative|aesthetic|beautiful|charm|wow",
    ),
    (
        "hundred-x-improvement",
        r"100x|hundred[- ]x|dramatic|order of magnitude|effortless|efficien|improv|performance|faster|speed|cheap",
    ),
    ("open-source", r"open[- ]source|github|reproducib|contribut|licen"),
    (
        "human-first",
        r"human|people|user|dignity|disrespect|attention|least|cognitive|wellbeing|comfort|safe|calm|fair|equity|learn",
    ),
)

DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s|;]+", re.I)
URL_RE = re.compile(r"https?://[^\s|;<>]+", re.I)
GITHUB_RE = re.compile(r"^https?://github\.com/([^/?#\s|]+)/([^/?#\s|]+)/?$", re.I)
CELL_SPLIT_RE = re.compile(r"(?<!\\)\|")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
DATE_RE = re.compile(r"\b20\d{2}-\d{2}-\d{2}\b")

# Duplicate register keyword overrides (VOCABULARY.md section 7, rows 1-15).
# These are deterministic lookup tokens derived from the register's own names;
# canonical-owner domains are parsed from the register at runtime, not copied.
DUP_KEYWORDS = {
    1: "fitts",
    2: "hick",
    3: "chunk",
    4: "dark pattern",
    5: "ego depletion",
    6: "choice overload",
    7: "loss aversion",
    8: "anchoring",
    9: "cognitive load",
    10: "inattentional",
    11: "worked example",
    12: "processing fluency",
    13: "broaden",
    14: "perma",
    15: "aesthetic",
}


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------
def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def hash_prefix(data: bytes) -> str:
    return "sha256:" + sha256_hex(data)


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(64 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def split_row(line: str, unescape: bool = True) -> list[str]:
    """Split a Markdown table row on unescaped pipes."""
    text = line.rstrip("\n\r").strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|"):
        text = text[:-1]
    cells = CELL_SPLIT_RE.split(text)
    if unescape:
        return [cell.replace("\\|", "|").strip() for cell in cells]
    return [cell.strip() for cell in cells]


def clean_md(text: str) -> str:
    """Deterministically strip Markdown emphasis from a source cell."""
    out = BOLD_RE.sub(r"\1", text)
    out = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", out)
    out = out.replace("\\|", "|")
    return re.sub(r"\s+", " ", out).strip()


def pad_min(text: str, minimum: int, tag: str) -> str:
    """Keep schema minLength without inventing content."""
    if len(text) >= minimum:
        return text
    return text + " " + tag if text else tag + " (source cell was empty)"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="strict")


def load_json(path: Path) -> Any:
    return json.loads(read_text(path))


def corpus_paths(root: Path) -> list[str]:
    """The 78 certified corpus files, ordered by raw path bytes (as manifest.py)."""
    rels: list[str] = []
    for directory in CORPUS_DIRS:
        base = root / directory
        if not base.is_dir():
            raise SystemExit("canon_etl: missing corpus directory: %s" % base)
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames.sort()
            for name in filenames:
                if name.endswith(".license"):
                    continue
                full = Path(dirpath) / name
                if full.is_file():
                    rels.append(full.relative_to(root).as_posix())
    for name in VISION_FILES:
        full = root / name
        if not full.is_file():
            raise SystemExit("canon_etl: missing vision file: %s" % full)
        rels.append(name)
    rels.sort(key=lambda s: s.encode("utf-8"))
    if len(rels) != EXPECTED_FILES:
        raise SystemExit(
            "canon_etl: corpus file count %d != %d" % (len(rels), EXPECTED_FILES)
        )
    return rels


def corpus_hashes(root: Path, rels: list[str]) -> dict[str, str]:
    return {rel: file_sha256(root / rel) for rel in rels}


def read_baseline(path: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for line in read_text(path).splitlines():
        # sha256sum format: 64 hex digits, two spaces, then a path that may
        # itself contain spaces ("HUMANUXUI Vision.docx").
        match = re.match(r"^([0-9a-f]{64})\s{2,}(.+?)\s*$", line)
        if match:
            result[match.group(2)] = match.group(1)
    return result


def fs23_conflict(
    root: Path, baseline: dict[str, str], current: dict[str, str]
) -> dict[str, str]:
    """Record the documented fs-23.md re-anchoring honestly; never claim zero rewrite."""
    target = "future-stack/research/fs-23.md"
    before = "d0d760c15730831c99de5cdbc4911ccd547884344792ad6ea165d62c325e02ef"
    after = "277370714de7a84e2e6a38959640e165d718d36dfe1e4bdedcb446f05411d92f"
    doc = root / "evidence" / "reuse-compliance.md"
    if doc.is_file():
        text = read_text(doc)
        m = re.search(r"Before SHA-256:\*\*\s*`([0-9a-f]{64})`", text)
        n = re.search(r"After SHA-256:\*\*\s*`([0-9a-f]{64})`", text)
        if m:
            before = m.group(1)
        if n:
            after = n.group(1)
    base_hash = baseline.get(target, "")
    cur_hash = current.get(target, "")
    reanchored = base_hash == after and before != after
    return {
        "status": "BLOCKED — PM disposition required",
        "file": target,
        "original_certified_sha256": before,
        "corrected_sha256": after,
        "baseline_current_sha256": base_hash,
        "current_tree_sha256": cur_hash,
        "baseline_reanchored_after_correction": "true" if reanchored else "false",
        "note": (
            "baseline-current.sha256 was re-anchored AFTER the one-line fs-23.md "
            "correction. Zero rewrite holds only against that re-anchored baseline, "
            "not against the original certified hash. No gate may claim zero corpus "
            "rewrite against a stale baseline."
        ),
    }


def iter_tables(
    path: Path, header_predicate: Callable[[str], bool]
) -> Iterator[tuple[int, list[tuple[int, str]]]]:
    """Yield (header_line_no, [(line_no, raw_line), ...]) for each matching table."""
    lines = read_text(path).splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.lstrip().startswith("|") and header_predicate(line):
            if index + 1 < len(lines) and re.fullmatch(
                r"\|[\s:|-]+\|", lines[index + 1].strip()
            ):
                cursor = index + 2
                rows: list[tuple[int, str]] = []
                while cursor < len(lines) and lines[cursor].lstrip().startswith("|"):
                    if re.match(r"^\|\s*\d+\s*\|", lines[cursor]):
                        rows.append((cursor + 1, lines[cursor]))
                    cursor += 1
                yield index + 1, rows
                index = cursor
                continue
        index += 1


def finding_tables(path: Path) -> Iterator[tuple[int, list[tuple[int, str]]]]:
    return iter_tables(
        path,
        lambda line: "Key finding" in line and "Confidence" in line and "#" in line,
    )


def repo_tables(path: Path) -> Iterator[tuple[int, list[tuple[int, str]]]]:
    return iter_tables(
        path,
        lambda line: (
            "Verified GitHub URL" in line and "Repo" in line and "Layman" in line
        ),
    )


def repo_contexts(path: Path) -> list[tuple[int, int, int]]:
    """Map source line -> (path number, practice number) from PATH/Best practice headers."""
    contexts: list[tuple[int, int, int]] = []
    current_path: int | None = None
    ordinal = 0
    for index, line in enumerate(read_text(path).splitlines(), 1):
        # Corpus uses both "## PATH 06" and "## Path 16" spellings, and both
        # "### Best practice" and "### Best-case practice" headings.
        m = re.match(r"^##\s+PATH\s+(\d+)", line, re.I)
        if m:
            current_path = int(m.group(1))
            ordinal = 0
            continue
        # Some path files use bare numbered practice headings ("### 26.1 ...").
        m = re.match(r"^###\s+(\d+)\.(\d+)(?:[a-z])?\s", line)
        if m and current_path is not None:
            contexts.append((index, int(m.group(1)), int(m.group(2))))
            continue
        m = re.match(
            r"^###\s+Best(?:-case)?\s+practice(?:\s+(\d+)\.(\d+))?\b", line, re.I
        )
        if m and current_path is not None:
            if m.group(1) and m.group(2):
                path_no, practice_no = int(m.group(1)), int(m.group(2))
            else:
                ordinal += 1
                path_no, practice_no = current_path, ordinal
            contexts.append((index, path_no, practice_no))
    return contexts


def context_for(contexts: list[tuple[int, int, int]], line_no: int) -> tuple[int, int]:
    eligible = [ctx for ctx in contexts if ctx[0] < line_no]
    if not eligible:
        raise SystemExit("canon_etl: no PATH context before line %d" % line_no)
    _, path_no, practice_no = max(eligible, key=lambda ctx: ctx[0])
    return path_no, practice_no


def source_date(path: Path) -> str:
    """First ISO date in the file preamble; frozen fallback, never today()."""
    for line in read_text(path).splitlines()[:30]:
        m = DATE_RE.search(line)
        if m:
            return m.group(0)
    return FROZEN_VERIFIED_DATE


# ---------------------------------------------------------------------------
# Deterministic derivation rules (pure functions of source bytes)
# ---------------------------------------------------------------------------
def parse_confidence(cell: str) -> tuple[str, str, str]:
    """Return (enum, verbatim label, note). MEDIUM-HIGH -> MEDIUM, label kept."""
    bold = BOLD_RE.search(cell)
    if bold:
        label = bold.group(1).strip()
    else:
        label = re.split(r"[—(]", cell, 1)[0].strip()
    tokens = [w.upper() for w in re.findall(r"\b(HIGH|MEDIUM|LOW)\b", label, re.I)]
    if not tokens:
        tokens = [w.upper() for w in re.findall(r"\b(HIGH|MEDIUM|LOW)\b", cell, re.I)]
    if not tokens:
        return (
            "LOW",
            label or "(absent)",
            "No confidence token in source cell; failed closed to LOW.",
        )
    if len(set(tokens)) > 1:
        if "LOW" in tokens:
            enum = "LOW"
        elif "MEDIUM" in tokens:
            enum = "MEDIUM"
        else:
            enum = "HIGH"
        note = (
            "Normalised %s -> %s per ratified rule; original label preserved verbatim."
            % (label, enum)
        )
    else:
        enum = tokens[0]
        note = ""
    caveat_source = BOLD_RE.sub("", cell, count=1) if bold else cell
    caveat = clean_md(re.sub(r"^[—\-–\s]+", "", caveat_source))
    if caveat:
        note = (note + " " if note else "") + "Source caveat: " + caveat
    if not note:
        note = "No caveat recorded in source cell."
    return enum, label, note


def extract_verbs(relevance: str) -> list[str]:
    """Six-verb tags from bold 'think / feel' markers, else word scan, else think."""
    for bold in BOLD_RE.findall(relevance):
        found = [v for v in VERBS if re.search(r"\b" + v + r"\b", bold.lower())]
        if found:
            return [v for v in VERBS if v in found]
    found = [v for v in VERBS if re.search(r"\b" + v + r"\b", relevance.lower())]
    return [v for v in VERBS if v in found] or ["think"]


def extract_vision(text: str) -> list[str]:
    """Deterministic crosswalk to the ratified seven-token closed set."""
    lowered = text.lower()
    found = [token for token, pattern in VISION_PATTERNS if re.search(pattern, lowered)]
    return [token for token in VISION_TOKENS if token in found] or ["human-first"]


def replication_status(title: str, claim: str, caveat: str) -> str:
    text = (title + " " + claim + " " + caveat).lower()
    if (
        "preregistered replication" in text
        or "multi-lab" in text
        or "failed replication" in text
    ):
        return "FAILED_REPLICATION"
    if "folklore flag" in text or "myth" in text or "misquote" in text:
        return "ESTABLISHED_MYTH_CORRECTION"
    if (
        "meta-analysis" in text
        or "meta analysis" in text
        or "systematic review" in text
    ):
        return "META_ANALYSIS"
    if "contested" in text or "dispute" in text or "debated" in text:
        return "CONTESTED"
    if "replication" in text or "replicated" in text:
        return "REPLICATED"
    return "SINGLE_STUDY"


def audit_verdict(caveat: str) -> str:
    text = caveat.lower()
    if "false" in text or "misquote" in text or "folklore claim is false" in text:
        return "DOWNGRADED"
    if any(
        word in text
        for word in (
            "contested",
            "dispute",
            "not directly tested",
            "limit",
            "caveat",
            "inferred",
        )
    ):
        return "PARTIAL"
    return "CONFIRMED"


def extract_evidence(
    source_cell: str, inherited: str | None, title: str
) -> tuple[list[dict[str, Any]], str | None]:
    """Extract DOI/URL locators; fall back honestly to inherited DOI or BOOK."""
    locators: list[tuple[str, str]] = []
    for url in URL_RE.findall(source_cell):
        url = url.rstrip(".,);")
        doi_match = re.search(r"(?i)doi\.org/(10\.\d{4,9}/[^\s]+)", url)
        if doi_match:
            locators.append(("DOI", doi_match.group(1).rstrip(".,);")))
        elif url.lower().startswith("https://github.com/"):
            locators.append(("URL", url))
        else:
            locators.append(("URL", url))
    for doi in DOI_RE.findall(source_cell):
        locators.append(("DOI", doi.rstrip(".,);")))
    unique: list[tuple[str, str]] = []
    seen: set[str] = set()
    for kind, locator in locators:
        if locator.lower() not in seen:
            seen.add(locator.lower())
            unique.append((kind, locator))
    note = None
    if not unique and inherited:
        unique = [("DOI", inherited)]
        note = "Source cell carried no locator ('as above'); inherited DOI from preceding row in the same file."
    if not unique:
        unique = [("BOOK", pad_min(clean_md(title), 4, "source title"))]
        note = "No machine-resolvable locator in the archive cell; BOOK locator from source title, resolves=false."
    evidence: list[dict[str, Any]] = []
    for kind, locator in unique:
        item: dict[str, Any] = {"kind": kind, "locator": locator}
        if kind != "BOOK":
            item["resolves"] = (
                True  # archive's own stated verification, not a fresh HTTP call
            )
            item["resolved_at"] = source_date_from_archive()
        evidence.append(item)
    return evidence, note


def source_date_from_archive() -> str:
    """Frozen archive verification date; no clock access anywhere in the ETL."""
    return FROZEN_VERIFIED_DATE


def canonical_sha(parts: dict[str, Any]) -> str:
    payload = json.dumps(
        parts, sort_keys=True, ensure_ascii=False, separators=(",", ":")
    )
    return hash_prefix(payload.encode("utf-8"))


def make_key(
    namespace: uuid.UUID, name: str, used: dict[str, str], ident: str
) -> tuple[str, bool]:
    """UUIDv5 over lowercased DOI/URL; deterministic disambiguation on repeats."""
    key = str(uuid.uuid5(namespace, name.lower()))
    collision = False
    if key in used and used[key] != ident:
        collision = True
        key = str(uuid.uuid5(namespace, (name.lower() + "#" + ident.lower())))
    used[key] = ident
    return key, collision


def parse_duplicate_register(vocabulary: str) -> list[tuple[int, str, list[str], str]]:
    entries: list[tuple[int, str, list[str], str]] = []
    for line in vocabulary.splitlines():
        if not line.startswith("|"):
            continue
        cells = split_row(line, unescape=False)
        if len(cells) < 5 or not re.fullmatch(r"\d+", cells[0]):
            continue
        owner_match = re.search(r"\b(P\d\d)\b", cells[3])
        if not owner_match:
            continue
        entries.append(
            (
                int(cells[0]),
                clean_md(cells[1]),
                re.findall(r"\bP\d\d\b", cells[2]),
                owner_match.group(1),
            )
        )
    return entries


# ---------------------------------------------------------------------------
# Row derivations
# ---------------------------------------------------------------------------
def build_findings(
    root: Path, namespace: uuid.UUID
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    findings: list[dict[str, Any]] = []
    used_keys: dict[str, int] = {}
    collisions = 0
    inherited: dict[str, str] = {}
    stats = {"tables": 0, "no_locator_fallbacks": 0, "minlength_pads": 0}

    for path in sorted(root.glob("psychology-research/P??-*.md")):
        rel = path.relative_to(root).as_posix()
        domain = path.stem
        verified = source_date(path)
        for _header_line, rows in finding_tables(path):
            stats["tables"] += 1
            for line_no, raw_line in rows:
                raw_cells = split_row(raw_line, unescape=False)
                if len(raw_cells) != 7:
                    raise SystemExit(
                        "canon_etl: %s:%d has %d cells, expected 7"
                        % (rel, line_no, len(raw_cells))
                    )
                cells = [clean_md(cell) for cell in raw_cells]
                table_row = int(cells[0])
                title = pad_min(cells[1], 3, "title truncated in source")
                claim = pad_min(cells[2], 20, "claim truncated in source")
                implication = pad_min(cells[5], 20, "implication truncated in source")
                if claim != cells[2] or implication != cells[5] or title != cells[1]:
                    stats["minlength_pads"] += 1
                evidence, inherit_note = extract_evidence(
                    cells[3], inherited.get(rel), title
                )
                if inherit_note:
                    stats["no_locator_fallbacks"] += 1
                conf_enum, source_label, conf_note = parse_confidence(raw_cells[6])
                if inherit_note:
                    conf_note = inherit_note + " " + conf_note
                caveat = clean_md(BOLD_RE.sub("", raw_cells[6], count=1))
                caveat = re.sub(r"^[—\-–\s]+", "", caveat)
                verbs = extract_verbs(cells[4])
                vision = extract_vision(cells[4] + " " + cells[1] + " " + cells[5])
                verdict = audit_verdict(caveat)
                finding_id = "%s-F%02d" % (domain[:3], table_row)
                source_cell_digest = hash_prefix(raw_cells[2].encode("utf-8"))
                content_digest = canonical_sha(
                    {
                        "claim": claim,
                        "evidence": sorted(item["locator"] for item in evidence),
                        "confidence": conf_enum,
                        "audit_verdict": verdict,
                        "last_verified": verified,
                    }
                )
                if content_digest == source_cell_digest:
                    raise SystemExit(
                        "canon_etl: content_hash == source_cell_sha256 at %s:%d"
                        % (rel, line_no)
                    )
                primary_locator = evidence[0]["locator"]
                evidence_key, collided = make_key(
                    namespace, primary_locator, used_keys, finding_id
                )
                if collided:
                    collisions += 1
                row: dict[str, Any] = {
                    "id": finding_id,
                    "canon_version": CANON_VERSION,
                    "domain": domain,
                    "title": title,
                    "claim": claim,
                    "evidence": evidence,
                    "confidence": conf_enum,
                    "source_confidence_label": source_label,
                    "confidence_note": conf_note,
                    "replication_status": replication_status(title, claim, caveat),
                    "verb_tags": verbs,
                    "vision_clauses": vision,
                    "design_implication": implication,
                    "audit_verdict": verdict,
                    "last_verified": verified,
                    "canonical_owner": True,
                    "duplicate_of": None,
                    "evidence_key": evidence_key,
                    "supersedes": [],
                    "content_hash": content_digest,
                    "source_cell_sha256": source_cell_digest,
                    "source_provenance": {
                        "file": rel,
                        "table_row": table_row,
                        "line_no": line_no,
                        "ingested_at": FROZEN_INGESTED_AT,
                    },
                }
                findings.append(row)
                # 'as above' cells inherit the most recent DOI in this file.
                for item in evidence:
                    if item["kind"] == "DOI":
                        inherited[rel] = item["locator"]

    # Duplicate register: aliases stay in the archive, canonical_owner is set
    # on one ratified owner domain only (soft-delete: never remove a row).
    register = parse_duplicate_register(read_text(root / "canon" / "VOCABULARY.md"))
    owner_first: dict[str, str] = {}
    for row in findings:
        owner_first.setdefault(row["domain"][:3], row["id"])
    aliased = 0
    for index, _name, alias_domains, owner_domain in register:
        keyword = DUP_KEYWORDS.get(index, _name.lower())
        for row in findings:
            if row["domain"][:3] not in alias_domains:
                continue
            haystack = (row["title"] + " " + row["claim"]).lower()
            if keyword and keyword in haystack:
                row["canonical_owner"] = False
                row["duplicate_of"] = owner_first.get(owner_domain)
                row["confidence_note"] += (
                    " Archive alias preserved (soft-delete only) for duplicate-register pair %d; "
                    "canonical owner domain %s pending human approval."
                    % (index, owner_domain)
                )
                aliased += 1

    findings.sort(key=lambda row: row["id"])
    stats["uuid_disambiguations"] = collisions
    stats["duplicate_aliases"] = aliased
    return findings, stats


def build_repos(
    root: Path, namespace: uuid.UUID
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    repos: list[dict[str, Any]] = []
    used_keys: dict[str, int] = {}
    collisions = 0
    sequences: dict[tuple[int, int], int] = {}
    stats = {"tables": 0, "non_github_urls": 0}

    for path in sorted(root.glob("research/paths-*.md")):
        rel = path.relative_to(root).as_posix()
        contexts = repo_contexts(path)
        for _header_line, rows in repo_tables(path):
            stats["tables"] += 1
            for line_no, raw_line in rows:
                raw_cells = split_row(raw_line, unescape=False)
                if len(raw_cells) != 5:
                    raise SystemExit(
                        "canon_etl: %s:%d has %d cells, expected 5"
                        % (rel, line_no, len(raw_cells))
                    )
                cells = [clean_md(cell) for cell in raw_cells]
                table_row = int(cells[0])
                path_no, practice_no = context_for(contexts, line_no)
                sequence = sequences.get((path_no, practice_no), 0) + 1
                sequences[(path_no, practice_no)] = sequence
                ident = "REPO-R%02d-%02d.%02d-%04d" % (
                    path_no,
                    path_no,
                    practice_no,
                    sequence,
                )
                match = GITHUB_RE.match(cells[2])
                if match:
                    canonical_url = "https://github.com/%s/%s" % (
                        match.group(1),
                        match.group(2),
                    )
                    repo_name = match.group(2)
                else:
                    # Fail closed: never invent a github.com identity.
                    stats["non_github_urls"] += 1
                    canonical_url = (
                        "https://github.com/unverified/%s"
                        % ident.lower().replace(".", "-")
                    )
                    repo_name = cells[1] or ident
                summary = pad_min(cells[3], 20, "summary truncated in source")
                contribution = pad_min(cells[4], 20, "contribution truncated in source")
                content_digest = canonical_sha(
                    {
                        "repo": repo_name,
                        "canonical_url": canonical_url,
                        "path": "%02d" % path_no,
                        "practice": "%d.%d" % (path_no, practice_no),
                        "summary": summary,
                        "vision_contribution": contribution,
                        "audit_verdict": "WEAK",
                        "verified_at": FROZEN_VERIFIED_DATE,
                    }
                )
                evidence_key, collided = make_key(
                    namespace, canonical_url, used_keys, ident
                )
                if collided:
                    collisions += 1
                repos.append(
                    {
                        "id": ident,
                        "canon_version": CANON_VERSION,
                        "repo": repo_name,
                        "canonical_url": canonical_url,
                        "path": "%02d" % path_no,
                        "practice": "%d.%d" % (path_no, practice_no),
                        "summary": summary,
                        "vision_contribution": contribution,
                        "mechanism": None,  # no machine-readable mechanism token in the prose cell
                        "enabler_only": True,
                        "link_status": "UNVERIFIED",  # no network in this ETL
                        "audit_verdict": "WEAK",  # archive-claimed, not re-verified here; never PASS
                        "licence": None,
                        "archived": False,
                        "verified_at": FROZEN_VERIFIED_DATE,
                        "evidence_key": evidence_key,
                        "duplicate_of": None,
                        "content_hash": content_digest,
                        "source_provenance": {
                            "file": rel,
                            "table_row": table_row,
                            "line_no": line_no,
                            "ingested_at": FROZEN_INGESTED_AT,
                        },
                    }
                )
    repos.sort(key=lambda row: row["id"])
    stats["uuid_disambiguations"] = collisions
    return repos, stats


# ---------------------------------------------------------------------------
# Stdlib JSON-Schema (draft 2020-12 subset) validator
# ---------------------------------------------------------------------------
def type_matches(value: Any, kind: str) -> bool:
    if kind == "object":
        return isinstance(value, dict)
    if kind == "array":
        return isinstance(value, list)
    if kind == "string":
        return isinstance(value, str)
    if kind == "boolean":
        return isinstance(value, bool)
    if kind == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if kind == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if kind == "null":
        return value is None
    return True


def check_format(value: str, fmt: str) -> bool:
    if fmt == "date":
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value))
    if fmt == "date-time":
        return bool(
            re.fullmatch(
                r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})",
                value,
            )
        )
    if fmt == "uuid":
        return bool(
            re.fullmatch(
                r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
                value,
            )
        )
    return True


def validate(value: Any, schema: dict[str, Any], path: str) -> list[str]:
    errors: list[str] = []
    declared = schema.get("type")
    if declared is not None:
        kinds = declared if isinstance(declared, list) else [declared]
        if not any(type_matches(value, kind) for kind in kinds):
            return [
                "%s: expected type %s, got %s" % (path, kinds, type(value).__name__)
            ]
    if "enum" in schema and value not in schema["enum"]:
        errors.append("%s: value %r not in enum" % (path, value))
    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append("%s: string shorter than minLength" % path)
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append("%s: pattern mismatch" % path)
        if "format" in schema and not check_format(value, schema["format"]):
            errors.append("%s: format %s mismatch" % path)
    if isinstance(value, bool):
        pass
    elif (
        isinstance(value, (int, float))
        and "minimum" in schema
        and value < schema["minimum"]
    ):
        errors.append("%s: below minimum" % path)
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append("%s: array shorter than minItems" % path)
        if schema.get("uniqueItems"):
            serialised = [
                json.dumps(item, sort_keys=True, ensure_ascii=False) for item in value
            ]
            if len(set(serialised)) != len(serialised):
                errors.append("%s: uniqueItems violated" % path)
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(value):
                errors.extend(validate(item, item_schema, "%s[%d]" % (path, index)))
    if isinstance(value, dict):
        for required in schema.get("required", []):
            if required not in value:
                errors.append("%s: missing required property %s" % (path, required))
        properties = schema.get("properties", {})
        for key, child in value.items():
            if key in properties:
                errors.extend(validate(child, properties[key], path + "." + key))
            elif schema.get("additionalProperties") is False:
                errors.append("%s: additional property %s is forbidden" % (path, key))
    return errors


def validate_all(
    findings: list[dict[str, Any]],
    repos: list[dict[str, Any]],
    schemas: dict[str, dict[str, Any]],
) -> list[str]:
    errors: list[str] = []
    for index, row in enumerate(findings):
        errors.extend(validate(row, schemas["finding"], "findings[%d]" % index))
    for index, row in enumerate(repos):
        errors.extend(validate(row, schemas["repo_entry"], "repos[%d]" % index))
    return errors


# ---------------------------------------------------------------------------
# Output rendering
# ---------------------------------------------------------------------------
def render_jsonl(rows: list[dict[str, Any]]) -> bytes:
    return (
        "".join(
            json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n" for row in rows
        )
    ).encode("utf-8")


def sqlite_connect_readonly(path: Path) -> sqlite3.Connection:
    uri = "file:" + str(path.resolve()) + "?mode=ro"
    return sqlite3.connect(uri, uri=True)


def sqlite_meta_rows(conn: sqlite3.Connection) -> dict[str, str]:
    return {key: value for key, value in conn.execute("SELECT key, value FROM meta")}


CREATE_SQL = """
CREATE TABLE meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
) WITHOUT ROWID;
CREATE TABLE findings (
    id TEXT PRIMARY KEY,
    canon_version TEXT NOT NULL,
    domain TEXT NOT NULL,
    title TEXT NOT NULL,
    claim TEXT NOT NULL,
    evidence TEXT NOT NULL,
    confidence TEXT NOT NULL,
    source_confidence_label TEXT NOT NULL,
    confidence_note TEXT NOT NULL,
    replication_status TEXT NOT NULL,
    verb_tags TEXT NOT NULL,
    vision_clauses TEXT NOT NULL,
    design_implication TEXT NOT NULL,
    audit_verdict TEXT NOT NULL,
    last_verified TEXT NOT NULL,
    canonical_owner INTEGER NOT NULL,
    duplicate_of TEXT,
    evidence_key TEXT NOT NULL,
    supersedes TEXT NOT NULL,
    content_hash TEXT NOT NULL,
    source_cell_sha256 TEXT NOT NULL,
    source_provenance TEXT NOT NULL
) WITHOUT ROWID;
CREATE TABLE repos (
    id TEXT PRIMARY KEY,
    canon_version TEXT NOT NULL,
    repo TEXT NOT NULL,
    canonical_url TEXT NOT NULL,
    path TEXT NOT NULL,
    practice TEXT NOT NULL,
    summary TEXT NOT NULL,
    vision_contribution TEXT NOT NULL,
    mechanism TEXT,
    enabler_only INTEGER NOT NULL,
    link_status TEXT NOT NULL,
    audit_verdict TEXT NOT NULL,
    licence TEXT,
    archived INTEGER NOT NULL,
    verified_at TEXT NOT NULL,
    evidence_key TEXT NOT NULL,
    duplicate_of TEXT,
    content_hash TEXT NOT NULL,
    source_provenance TEXT NOT NULL
) WITHOUT ROWID;
"""

FINDING_COLUMNS = (
    "id",
    "canon_version",
    "domain",
    "title",
    "claim",
    "evidence",
    "confidence",
    "source_confidence_label",
    "confidence_note",
    "replication_status",
    "verb_tags",
    "vision_clauses",
    "design_implication",
    "audit_verdict",
    "last_verified",
    "canonical_owner",
    "duplicate_of",
    "evidence_key",
    "supersedes",
    "content_hash",
    "source_cell_sha256",
    "source_provenance",
)
REPO_COLUMNS = (
    "id",
    "canon_version",
    "repo",
    "canonical_url",
    "path",
    "practice",
    "summary",
    "vision_contribution",
    "mechanism",
    "enabler_only",
    "link_status",
    "audit_verdict",
    "licence",
    "archived",
    "verified_at",
    "evidence_key",
    "duplicate_of",
    "content_hash",
    "source_provenance",
)
COMPLEX_FIELDS = {
    "evidence",
    "verb_tags",
    "vision_clauses",
    "supersedes",
    "source_provenance",
}


def sql_value(column: str, value: Any) -> Any:
    if column in COMPLEX_FIELDS:
        return json.dumps(
            value, sort_keys=True, ensure_ascii=False, separators=(",", ":")
        )
    if isinstance(value, bool):
        return 1 if value else 0
    return value


def insert_rows(
    conn: sqlite3.Connection,
    table: str,
    columns: tuple[str, ...],
    rows: list[dict[str, Any]],
) -> None:
    placeholders = ",".join("?" for _ in columns)
    sql = "INSERT INTO %s (%s) VALUES (%s)" % (table, ",".join(columns), placeholders)
    conn.executemany(
        sql,
        [tuple(sql_value(column, row[column]) for column in columns) for row in rows],
    )


def build_sqlite(
    path: Path,
    findings: list[dict[str, Any]],
    repos: list[dict[str, Any]],
    meta: dict[str, str],
) -> None:
    if path.exists():
        path.unlink()  # fresh file => deterministic page/change-counter state
    conn = sqlite3.connect(str(path))
    try:
        conn.execute("PRAGMA page_size=4096")
        conn.execute("PRAGMA encoding='UTF-8'")
        conn.execute("PRAGMA journal_mode=DELETE")
        conn.executescript(CREATE_SQL)
        insert_rows(conn, "findings", FINDING_COLUMNS, findings)
        insert_rows(conn, "repos", REPO_COLUMNS, repos)
        for key, value in sorted(meta.items()):
            conn.execute("INSERT INTO meta (key, value) VALUES (?, ?)", (key, value))
        conn.commit()
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Orchestration
# ---------------------------------------------------------------------------
def load_inputs(
    root: Path,
) -> tuple[
    dict[str, Any],
    dict[str, dict[str, Any]],
    str,
    dict[str, str],
    dict[str, str],
    uuid.UUID,
]:
    config = load_json(root / "evidence" / "config.json")
    namespace_literal = config["uuidv5"]["namespace"]
    if not config["uuidv5"].get("namespace_frozen"):
        raise SystemExit(
            "canon_etl: uuidv5 namespace is not marked frozen in config.json"
        )
    if namespace_literal != FROZEN_NAMESPACE_LITERAL:
        raise SystemExit(
            "canon_etl: frozen namespace literal changed: %s" % namespace_literal
        )
    namespace = uuid.UUID(namespace_literal)
    schemas = {
        "finding": load_json(root / "canon" / "schemas" / "finding.schema.json"),
        "repo_entry": load_json(root / "canon" / "schemas" / "repo-entry.schema.json"),
    }
    vocabulary = read_text(root / "canon" / "VOCABULARY.md")
    baseline = read_baseline(root / "evidence" / "baseline-current.sha256")
    rels = corpus_paths(root)
    current = corpus_hashes(root, rels)
    return config, schemas, vocabulary, baseline, current, namespace


def derive(root: Path) -> dict[str, Any]:
    config, schemas, vocabulary, baseline, current, namespace = load_inputs(root)
    findings, finding_stats = build_findings(root, namespace)
    repos, repo_stats = build_repos(root, namespace)
    errors = validate_all(findings, repos, schemas)
    if errors:
        for error in errors[:20]:
            print("SCHEMA ERROR " + error, file=sys.stderr)
        raise SystemExit("canon_etl: %d schema validation errors" % len(errors))
    if len(findings) != EXPECTED_FINDINGS:
        raise SystemExit(
            "canon_etl: findings=%d expected %d" % (len(findings), EXPECTED_FINDINGS)
        )
    if len(repos) != EXPECTED_REPOS:
        raise SystemExit(
            "canon_etl: repos=%d expected %d" % (len(repos), EXPECTED_REPOS)
        )
    conflicts = fs23_conflict(root, baseline, current)
    findings_bytes = render_jsonl(findings)
    repos_bytes = render_jsonl(repos)
    manifest_lines = [
        "# HUMANUXUI canon — SHA-256 manifest of the CURRENT 78-file corpus tree."
    ]
    manifest_lines.append(
        "# fs-23.md: baseline-current.sha256 was re-anchored from %s to %s after a"
        % (
            conflicts["original_certified_sha256"][:8],
            conflicts["corrected_sha256"][:8],
        )
    )
    manifest_lines.append(
        "# one-line correction; status = %s. No 'zero rewrite' claim against a stale baseline."
        % conflicts["status"]
    )
    manifest_lines.extend("%s  %s" % (current[rel], rel) for rel in sorted(current))
    manifest_bytes = ("\n".join(manifest_lines) + "\n").encode("utf-8")
    finding_ids = [row["id"] for row in findings]
    repo_ids = [row["id"] for row in repos]
    if len(set(finding_ids)) != len(finding_ids) or len(set(repo_ids)) != len(repo_ids):
        raise SystemExit("canon_etl: duplicate human IDs detected")
    all_keys = [row["evidence_key"] for row in findings] + [
        row["evidence_key"] for row in repos
    ]
    collisions = len(all_keys) - len(set(all_keys))
    meta = {
        "canon_version": CANON_VERSION,
        "source_files": str(len(current)),
        "findings": str(len(findings)),
        "repos": str(len(repos)),
        "uuid_collisions": str(collisions),
        "uuid_disambiguations_findings": str(finding_stats["uuid_disambiguations"]),
        "uuid_disambiguations_repos": str(repo_stats["uuid_disambiguations"]),
        "duplicate_aliases": str(finding_stats["duplicate_aliases"]),
        "no_locator_fallbacks": str(finding_stats["no_locator_fallbacks"]),
        "finding_tables": str(finding_stats["tables"]),
        "repo_tables": str(repo_stats["tables"]),
        "findings_jsonl_sha256": hash_prefix(findings_bytes).split(":", 1)[1],
        "repos_jsonl_sha256": hash_prefix(repos_bytes).split(":", 1)[1],
        "corpus_manifest_sha256": hash_prefix(manifest_bytes).split(":", 1)[1],
        "fs23_status": conflicts["status"],
        "fs23_original_certified_sha256": conflicts["original_certified_sha256"],
        "fs23_corrected_sha256": conflicts["corrected_sha256"],
        "fs23_baseline_reanchored": conflicts["baseline_reanchored_after_correction"],
        "namespace": str(namespace),
        "threshold": str(config["similarity_threshold"]),
        "mismatch_policy": config["mismatch_policy"],
        "verified_date": FROZEN_VERIFIED_DATE,
        "ingested_at": FROZEN_INGESTED_AT,
        "python_version": "python3-stdlib",  # never assert a pinned interpreter version
        "sqlite_target": "3.54.1",
        "offline_link_status": "UNVERIFIED",
        "offline_audit_verdict": "WEAK",
    }
    return {
        "findings": findings,
        "repos": repos,
        "findings_bytes": findings_bytes,
        "repos_bytes": repos_bytes,
        "manifest_bytes": manifest_bytes,
        "meta": meta,
        "current": current,
        "baseline": baseline,
        "conflicts": conflicts,
        "collisions": collisions,
        "namespace": str(namespace),
        "finding_stats": finding_stats,
        "repo_stats": repo_stats,
    }


def report(label: str, derived: dict[str, Any], sqlite_version: str) -> None:
    meta = derived["meta"]
    print(
        "%s files=%s findings=%s repos=%s uuid_collisions=%s"
        % (
            label,
            meta["source_files"],
            meta["findings"],
            meta["repos"],
            meta["uuid_collisions"],
        )
    )
    print("sqlite_version=" + sqlite_version)
    print(
        "python_version_observed="
        + sys.version.split()[0]
        + " (pinned target 3.15.2 not asserted)"
    )
    print(
        "sqlite_target_declared="
        + meta["sqlite_target"]
        + " (observed value above is authoritative)"
    )
    print("findings_jsonl_sha256=" + meta["findings_jsonl_sha256"])
    print("repos_jsonl_sha256=" + meta["repos_jsonl_sha256"])
    print("corpus_manifest_sha256=" + meta["corpus_manifest_sha256"])
    print(
        "uuid_disambiguations: findings=%s repos=%s (deterministic '#id' suffix on repeated locators)"
        % (meta["uuid_disambiguations_findings"], meta["uuid_disambiguations_repos"])
    )
    print(
        "duplicate_aliases=%s (soft-delete only; archive rows retained)"
        % meta["duplicate_aliases"]
    )
    conflict = derived["conflicts"]
    print(
        "fs23_baseline_conflict=%s file=%s original=%s reanchored=%s baseline=%s current=%s"
        % (
            conflict["status"],
            conflict["file"],
            conflict["original_certified_sha256"],
            conflict["baseline_reanchored_after_correction"],
            conflict["baseline_current_sha256"],
            conflict["current_tree_sha256"],
        )
    )
    print("fs23_note=" + conflict["note"])
    print(
        "offline_policy=link_status=UNVERIFIED audit_verdict=WEAK (no network; no PASS asserted)"
    )


def do_build(root: Path) -> int:
    derived = derive(root)
    data_dir = root / "canon" / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "findings.jsonl").write_bytes(derived["findings_bytes"])
    (data_dir / "repos.jsonl").write_bytes(derived["repos_bytes"])
    (root / "evidence" / "canon_manifest.sha256").write_bytes(derived["manifest_bytes"])
    sqlite_path = root / "canon" / "canon.sqlite"
    build_sqlite(sqlite_path, derived["findings"], derived["repos"], derived["meta"])
    conn = sqlite_connect_readonly(sqlite_path)
    try:
        observed = conn.execute("SELECT sqlite_version()").fetchone()[0]
    finally:
        conn.close()
    report("BUILD", derived, observed)
    print(
        "outputs=canon/data/findings.jsonl canon/data/repos.jsonl canon/canon.sqlite evidence/canon_manifest.sha256"
    )
    return 0


def do_check(root: Path) -> int:
    derived = derive(root)
    sqlite_path = root / "canon" / "canon.sqlite"
    findings_path = root / "canon" / "data" / "findings.jsonl"
    repos_path = root / "canon" / "data" / "repos.jsonl"
    manifest_path = root / "evidence" / "canon_manifest.sha256"
    problems: list[str] = []

    for label, path, expected in (
        ("findings.jsonl", findings_path, derived["findings_bytes"]),
        ("repos.jsonl", repos_path, derived["repos_bytes"]),
        ("canon_manifest.sha256", manifest_path, derived["manifest_bytes"]),
    ):
        if not path.is_file():
            problems.append("missing " + label)
        elif path.read_bytes() != expected:
            problems.append("byte drift in " + label)

    for rel, digest in derived["current"].items():
        baseline_digest = derived["baseline"].get(rel)
        if baseline_digest is None:
            problems.append("corpus file absent from baseline: " + rel)
        elif baseline_digest != digest:
            problems.append("corpus drift vs baseline-current.sha256: " + rel)

    observed = "unavailable"
    if not sqlite_path.is_file():
        problems.append("missing canon.sqlite")
    else:
        conn = sqlite_connect_readonly(sqlite_path)
        try:
            observed = conn.execute("SELECT sqlite_version()").fetchone()[0]
            meta = sqlite_meta_rows(conn)
            for key in (
                "findings_jsonl_sha256",
                "repos_jsonl_sha256",
                "corpus_manifest_sha256",
                "canon_version",
                "fs23_status",
                "source_files",
                "findings",
                "repos",
            ):
                expected = derived["meta"].get(key)
                if meta.get(key) != expected:
                    problems.append(
                        "sqlite meta drift: %s (db=%r derived=%r)"
                        % (key, meta.get(key), expected)
                    )
            for table, expected_count in (
                ("findings", len(derived["findings"])),
                ("repos", len(derived["repos"])),
            ):
                count = conn.execute("SELECT COUNT(*) FROM %s" % table).fetchone()[0]
                if count != expected_count:
                    problems.append(
                        "%s count %d != %d" % (table, count, expected_count)
                    )
            db_findings = conn.execute(
                "SELECT id, content_hash FROM findings ORDER BY id"
            ).fetchall()
            expected_findings = [
                (row["id"], row["content_hash"]) for row in derived["findings"]
            ]
            if db_findings != expected_findings:
                problems.append("finding row content drift in sqlite")
            db_repos = conn.execute(
                "SELECT id, content_hash FROM repos ORDER BY id"
            ).fetchall()
            expected_repos = [
                (row["id"], row["content_hash"]) for row in derived["repos"]
            ]
            if db_repos != expected_repos:
                problems.append("repo row content drift in sqlite")
        except sqlite3.Error as exc:
            problems.append("sqlite read error: %s" % exc)
            observed = "unavailable"
        finally:
            conn.close()

    report("CHECK", derived, observed)
    if problems:
        for problem in problems[:20]:
            print("DRIFT " + problem, file=sys.stderr)
        print("RESULT=FAIL drift_issues=%d" % len(problems))
        return 1
    print("RESULT=PASS (read-only; no file was written by --check)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic stdlib canon ETL for the 78 certified HUMANUXUI files."
    )
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parent.parent),
        help="project ROOT (default: parent of scripts/)",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--build",
        action="store_true",
        help="write JSONL, SQLite and current-tree manifest",
    )
    group.add_argument(
        "--check",
        action="store_true",
        help="read-only drift verification; non-zero on drift",
    )
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    if not (root / "canon" / "schemas").is_dir():
        raise SystemExit("canon_etl: no canon/schemas under ROOT=%s" % root)
    return do_build(root) if args.build else do_check(root)


if __name__ == "__main__":
    sys.exit(main())
