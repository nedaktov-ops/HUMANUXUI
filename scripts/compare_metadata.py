#!/usr/bin/env python3
"""Offline metadata comparator — the core of the HUMANUXUI evidence gate (W1-A05).

Fail-closed gatekeeper: "HTTP 200 is not truth; a gate with no negative control
is theatre." This module NEVER calls a network resolver. It compares claims
against committed registry snapshots (pure fixture data) and returns one of
four ratification verdicts:

    MATCH         DOI found; title Jaccard >= 0.80; author surnames equal; year equal.
    MISMATCH      DOI found (even with HTTP 200) but one or more checks fail. MISMATCH => FAIL.
    NOT_FOUND     DOI absent from the resolver snapshot (a fabricated DOI here).
    NO_MACHINE_ID claim carries no DOI, so it cannot be machine-verified at all.

One resolver interface (``Resolver.resolve(doi) -> RegistryRecord | None``) is
shared by the offline fixture stub and a future live implementation. Swapping
the resolver never changes the verdict shapes or ``compare()``.

Gate decision: PASS only for MATCH. MISMATCH is FAIL by ratification; NOT_FOUND
and NO_MACHINE_ID are also FAIL (fail-closed — an unverifiable claim never
passes). There is deliberately NO verification-bypass switch.

Every report is labelled: NOT PROVEN (offline fixtures).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Mapping, Sequence

LABEL = "NOT PROVEN (offline fixtures)"
VERDICTS = ("MATCH", "MISMATCH", "NOT_FOUND", "NO_MACHINE_ID")
JACCARD_THRESHOLD = 0.80

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FIXTURES = ROOT / "fixtures" / "registry-snapshots"
DEFAULT_EVIDENCE = ROOT / "evidence"
DEFAULT_MANIFEST = DEFAULT_EVIDENCE / "manifest.json"
DEFAULT_CLAIMS = DEFAULT_EVIDENCE / "corrected-rows.json"

_TOKEN = re.compile(r"[a-z0-9]+")
_WORD = re.compile(r"[A-Za-z][A-Za-z'-]+")


# --------------------------------------------------------------------------- #
# Data shapes — these are the verdict shapes that a live resolver cannot change.
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class Claim:
    finding_id: str
    doi: str | None
    title: str
    authors: Sequence[str] = ()
    year: int | None = None

    @classmethod
    def from_dict(cls, raw: Mapping[str, object]) -> "Claim":
        return cls(
            finding_id=str(raw.get("finding_id", "<unknown>")),
            doi=(str(raw["doi"]).strip() if raw.get("doi") else None),
            title=str(raw.get("title", "")),
            authors=tuple(raw.get("authors", ()) or ()),
            year=(int(raw["year"]) if raw.get("year") is not None else None),
        )


@dataclass(frozen=True)
class RegistryRecord:
    doi: str
    title: str
    authors: Sequence[str]
    year: int | None
    source: str = "fixture"
    http_status: int | None = None


@dataclass(frozen=True)
class Result:
    finding_id: str
    verdict: str
    reason: str
    details: Mapping[str, object] = field(default_factory=dict)


# --------------------------------------------------------------------------- #
# The single resolver interface. Offline stub now; live implementation later.
# --------------------------------------------------------------------------- #
class Resolver(ABC):
    """One interface for every registry backend. No network in this packet."""

    name = "abstract"

    @abstractmethod
    def resolve(self, doi: str) -> RegistryRecord | None:
        """Return a record for ``doi``, or None when the DOI is not found."""


class OfflineFixtureResolver(Resolver):
    """Committed-snapshot resolver: reads JSON only, merges snapshots, never egresses.

    Two snapshots (Crossref / OpenAlex) corroborate each other. If they disagree
    on any DOI we fail closed with ValueError rather than pick a convenient one.
    """

    name = "offline-fixture"

    def __init__(self, snapshot_dir: Path) -> None:
        self._records: dict[str, RegistryRecord] = {}
        self._corroborations: dict[str, int] = {}
        self.snapshot_files: list[str] = []
        directory = Path(snapshot_dir)
        if not directory.is_dir():
            raise FileNotFoundError(f"registry snapshot directory missing: {directory}")
        for path in sorted(directory.glob("*.json")):
            doc = json.loads(path.read_text(encoding="utf-8"))
            records = doc.get("records", {})
            if not isinstance(records, dict):
                raise ValueError(f"{path}: 'records' must be an object")
            self.snapshot_files.append(path.name)
            for doi, raw in records.items():
                key = str(doi).strip().lower()
                record = RegistryRecord(
                    doi=key,
                    title=str(raw.get("title", "")),
                    authors=tuple(raw.get("authors", ()) or ()),
                    year=(int(raw["year"]) if raw.get("year") is not None else None),
                    source=str(raw.get("source", doc.get("registry", path.stem))),
                    http_status=(
                        int(raw["http_status"])
                        if raw.get("http_status") is not None
                        else None
                    ),
                )
                if key not in self._records:
                    self._records[key] = record
                    self._corroborations[key] = 1
                    continue
                first = self._records[key]
                # Fail closed if two snapshots tell different stories.
                if (
                    title_jaccard(first.title, record.title) < 1.0
                    or set(surnames(first.authors)) != set(surnames(record.authors))
                    or first.year != record.year
                ):
                    raise ValueError(
                        f"snapshot disagreement for {key}: {first.source!r} vs {record.source!r}"
                    )
                self._corroborations[key] += 1

    def resolve(self, doi: str) -> RegistryRecord | None:
        return self._records.get(str(doi).strip().lower())

    @property
    def record_count(self) -> int:
        return len(self._records)

    def corroborations(self, doi: str) -> int:
        return self._corroborations.get(str(doi).strip().lower(), 0)


class LiveResolver(Resolver):
    """Drop-in placeholder for a future online Crossref/OpenAlex resolver.

    W1-A05 forbids live network calls, so ``resolve`` raises until a transport
    is supplied by a later packet. The verdict shapes and ``compare()`` stay
    identical — only this class is replaced, never the comparator.
    """

    name = "live (disabled)"

    def __init__(self, transport=None) -> None:
        self._transport = transport

    def resolve(self, doi: str) -> RegistryRecord | None:
        if self._transport is None:
            raise NotImplementedError(
                "live resolver is out of scope for W1-A05 (no network calls); "
                "inject a transport in a later packet"
            )
        raw = self._transport(doi)  # later implementation supplies this callable
        if raw is None:
            return None
        return RegistryRecord(
            doi=str(doi),
            title=str(raw["title"]),
            authors=tuple(raw.get("authors", ())),
            year=(int(raw["year"]) if raw.get("year") is not None else None),
            source=str(raw.get("source", "live")),
            http_status=(
                int(raw["http_status"]) if raw.get("http_status") is not None else None
            ),
        )


# --------------------------------------------------------------------------- #
# Normalisation and the comparison itself.
# --------------------------------------------------------------------------- #
def _tokens(text: str) -> frozenset[str]:
    return frozenset(_TOKEN.findall(str(text).lower()))


def title_jaccard(left: str, right: str) -> float:
    """Case/punctuation-insensitive token Jaccard overlap of two titles."""
    a, b = _tokens(left), _tokens(right)
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def surname_of(display: str) -> str:
    """Accept 'Surname, F. M.' or 'First Surname' and return a lower surname."""
    value = str(display).strip()
    if not value:
        return ""
    if "," in value:
        return value.split(",", 1)[0].strip().lower()
    words = _WORD.findall(value)
    return words[-1].lower() if words else value.lower()


def surnames(authors: Iterable[str]) -> frozenset[str]:
    return frozenset(s for s in (surname_of(a) for a in authors) if s)


def compare(claim: Claim, resolver: Resolver) -> Result:
    """Compare one claim to the registry through the resolver interface."""
    base = {"doi": claim.doi, "finding_id": claim.finding_id}

    if not claim.doi:
        return Result(
            claim.finding_id,
            "NO_MACHINE_ID",
            "no DOI on the claim: cannot be machine-verified (fail-closed)",
            {**base, "caution": "NO_MACHINE_ID never passes the gate"},
        )

    record = resolver.resolve(claim.doi)
    if record is None:
        return Result(
            claim.finding_id,
            "NOT_FOUND",
            f"DOI absent from {resolver.name} snapshot — not resolvable offline",
            {**base, "resolver": resolver.name},
        )

    jaccard = title_jaccard(claim.title, record.title)
    claimed = surnames(claim.authors)
    registered = surnames(record.authors)
    author_ok = claimed == registered
    year_ok = claim.year == record.year
    failed: list[str] = []
    if jaccard < JACCARD_THRESHOLD:
        failed.append(f"title Jaccard {jaccard:.3f} < {JACCARD_THRESHOLD:.2f}")
    if not author_ok:
        failed.append(f"author surnames {sorted(claimed)} != {sorted(registered)}")
    if not year_ok:
        failed.append(f"year {claim.year} != {record.year}")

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
            "resolver": resolver.name,
        },
    )


def gate_decision(result: Result) -> str:
    """MATCH => PASS. MISMATCH, NOT_FOUND and NO_MACHINE_ID all fail closed."""
    return "PASS" if result.verdict == "MATCH" else "FAIL"


# --------------------------------------------------------------------------- #
# Integrity of the committed fixtures ("lockfile for evidence").
# --------------------------------------------------------------------------- #
def check_integrity(manifest_path: Path, root: Path) -> list[str]:
    """Return a list of integrity problems; an empty list means fixtures are intact."""
    path = Path(manifest_path)
    if not path.is_file():
        return [f"manifest missing: {path}"]
    doc = json.loads(path.read_text(encoding="utf-8"))
    problems: list[str] = []
    hashed = doc.get("fixtures_sha256", {})
    if not isinstance(hashed, dict) or not hashed:
        problems.append("manifest has no fixtures_sha256 entries (fail closed)")
    for rel, expected in hashed.items():
        target = Path(root) / rel
        if not target.is_file():
            problems.append(f"fixture missing: {rel}")
            continue
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != str(expected).lower():
            problems.append(
                f"fixture sha256 drift: {rel} expected={expected} got={actual}"
            )
    return problems


def load_claims(path: Path) -> list[Claim]:
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    rows = doc.get("claims", [])
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{path}: 'claims' must be a non-empty list")
    return [Claim.from_dict(row) for row in rows]


# --------------------------------------------------------------------------- #
# CLI.
# --------------------------------------------------------------------------- #
def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--fixtures", type=Path, default=None)
    parser.add_argument("--evidence", type=Path, default=None)
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--claims", type=Path, default=None)
    args = parser.parse_args(argv)

    root = args.root.resolve()
    evidence = (args.evidence or (root / "evidence")).resolve()
    fixtures = (args.fixtures or (root / "fixtures" / "registry-snapshots")).resolve()
    manifest = (args.manifest or (evidence / "manifest.json")).resolve()
    claims_path = (args.claims or (evidence / "corrected-rows.json")).resolve()

    print(f"REPORT: {LABEL}")
    print(
        f"resolver=OfflineFixtureResolver network=none verification_bypass=none snapshots-dir={fixtures}"
    )

    problems = check_integrity(manifest, root)
    if problems:
        for problem in problems:
            print(f"INTEGRITY-FAIL: {problem}", file=sys.stderr)
        print(f"GATE: FAIL ({LABEL})", file=sys.stderr)
        return 2

    try:
        resolver = OfflineFixtureResolver(fixtures)
        claims = load_claims(claims_path)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"INPUT-FAIL: {exc}", file=sys.stderr)
        print(f"GATE: FAIL ({LABEL})", file=sys.stderr)
        return 2

    print(
        f"snapshots={','.join(resolver.snapshot_files)} records={resolver.record_count}"
    )
    results = [compare(claim, resolver) for claim in claims]
    for result in results:
        print(
            f"{result.finding_id} {result.verdict} [{gate_decision(result)}] {result.reason}"
        )

    counts = {name: sum(1 for r in results if r.verdict == name) for name in VERDICTS}
    failures = [r for r in results if gate_decision(r) == "FAIL"]
    print(
        "claims={total} MATCH={MATCH} MISMATCH={MISMATCH} "
        "NOT_FOUND={NOT_FOUND} NO_MACHINE_ID={NO_MACHINE_ID}".format(
            total=len(results), **counts
        )
    )
    print(
        f"MISMATCH => FAIL; NOT_FOUND and NO_MACHINE_ID also fail closed (no skip flag)"
    )
    if failures:
        print(f"GATE: FAIL ({LABEL}) — {len(failures)} claim(s) unverifiable")
        return 1
    print(f"GATE: PASS ({LABEL}) — {len(results)} corrected rows verified offline")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
