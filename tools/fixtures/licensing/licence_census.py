#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Live SPDX licence census over ``canon/data/repos.jsonl`` (DERIVED overlay only).

For every unique canonical GitHub URL in the corpus this tool asks the GitHub
licence API via the authenticated ``gh`` CLI::

    gh api repos/<owner>/<repo>/license --jq '.license.spdx_id'

Nothing is inferred, copied from the corpus ``licence`` field, or guessed.
A 404, 403, missing licence, NOASSERTION, empty/odd identifier, timeout or
unparseable URL is recorded literally as UNKNOWN. The certified corpus is
opened read-only and its SHA-256 is checked before and after the run.

Outputs (derived artefacts, never corpus edits):
  canon/data/licence-census.jsonl  one overlay row per corpus row, joined by evidence_key
  evidence/licence-census.md       human-readable census summary

A /tmp JSON cache makes reruns cheap and supports batching (--max-requests).
Exit codes: 0 census completed, 2 input/environment error (never a silent pass).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

# tools/fixtures/licensing/licence_census.py -> repository root
ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CORPUS = ROOT / "canon" / "data" / "repos.jsonl"
DEFAULT_OUTPUT = ROOT / "canon" / "data" / "licence-census.jsonl"
DEFAULT_SUMMARY = ROOT / "evidence" / "licence-census.md"
DEFAULT_CACHE_DIR = (
    Path(tempfile.gettempdir()) / "opencode" / "humanuxui-licence-census-cache"
)

RESOLVED = "RESOLVED"
UNKNOWN = "UNKNOWN"
UNKNOWN_ID = "UNKNOWN"

# Upper bound on workers: GitHub is a shared service; we do not hammer it.
MAX_WORKERS = 6
DEFAULT_WORKERS = 4
MAX_ATTEMPTS = 3
CALL_TIMEOUT = 45  # seconds per gh invocation

SPDX_RE = re.compile(r"^[A-Za-z0-9.+-]+(?:[ +(]OR[ +)][A-Za-z0-9.+-]+)*$")
UNKNOWN_VALUES = frozenset({"", "null", "none", "noassertion", "unknown", "n/a", "-"})


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_github_url(url: str) -> tuple[str, str] | None:
    """Return (owner, repo) for a canonical GitHub repo URL, else None."""
    if not isinstance(url, str) or not url.strip():
        return None
    try:
        parts = urlsplit(url.strip())
    except ValueError:
        return None
    if parts.scheme not in ("http", "https"):
        return None
    if (parts.hostname or "").lower() not in ("github.com", "www.github.com"):
        return None
    if parts.query or parts.fragment:
        return None
    segments = [segment for segment in parts.path.split("/") if segment]
    if len(segments) != 2:
        return None
    owner, repo = segments
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", owner) or not re.fullmatch(
        r"[A-Za-z0-9_.-]+", repo
    ):
        return None
    return owner, repo


def load_corpus(path: Path) -> list[dict[str, Any]]:
    """Read the corpus read-only. Any structural problem is an input error (exit 2)."""
    if not path.is_file():
        raise ValueError(f"corpus not found: {path}")
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_no}: invalid JSON: {exc.msg}") from exc
            if not isinstance(obj, dict):
                raise ValueError(f"{path}:{line_no}: row is not a JSON object")
            for field in ("evidence_key", "repo", "canonical_url"):
                if (
                    field not in obj
                    or not isinstance(obj[field], str)
                    or not obj[field]
                ):
                    raise ValueError(
                        f"{path}:{line_no}: missing/empty string field {field!r}"
                    )
            rows.append(obj)
    if not rows:
        raise ValueError(f"corpus is empty: {path}")
    keys = [row["evidence_key"] for row in rows]
    if len(set(keys)) != len(keys):
        raise ValueError(f"corpus has duplicate evidence_key values: {path}")
    return rows


def cache_path(cache_dir: Path, owner: str, repo: str) -> Path:
    token = hashlib.sha256(f"{owner}/{repo}".lower().encode("utf-8")).hexdigest()
    return cache_dir / f"{token}.json"


def read_cache(path: Path) -> dict[str, Any] | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict):
        return None
    required = ("spdx_id", "status", "reason", "checked_at", "source_api")
    if any(field not in data for field in required):
        return None
    if data["status"] not in (RESOLVED, UNKNOWN):
        return None
    if not isinstance(data["spdx_id"], str) or not isinstance(data["checked_at"], str):
        return None
    return data


def write_cache(path: Path, payload: dict[str, Any]) -> None:
    tmp = path.with_suffix(f".tmp.{os.getpid()}.{random.randint(0, 1_000_000)}")
    tmp.write_text(
        json.dumps(payload, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    os.replace(tmp, path)


def classify_output(text: str) -> tuple[str, str, str]:
    """Map gh stdout to (status, spdx_id, reason). Never guesses an identifier."""
    candidate = text.strip().strip('"').strip()
    if candidate.lower() in UNKNOWN_VALUES:
        return UNKNOWN, UNKNOWN_ID, "no_licence_or_noassertion"
    if candidate.lower().startswith("licenseref-"):
        return UNKNOWN, UNKNOWN_ID, "licenseref_manual_review"
    if not SPDX_RE.fullmatch(candidate):
        return UNKNOWN, UNKNOWN_ID, "unrecognised_identifier"
    return RESOLVED, candidate, "api_resolved"


def classify_error(stderr: str, returncode: int) -> str:
    """Categorise a gh CLI failure without ever printing credentials or raw stderr."""
    text = stderr.lower()
    if "not found" in text or "404" in text:
        return "http_404"
    if (
        "rate limit" in text
        or "secondary rate" in text
        or "abuse" in text
        or "403" in text
    ):
        return "http_403_rate_limit"
    if "401" in text or "authentication" in text or "unauthorized" in text:
        return "http_401_auth"
    if "timed out" in text or "timeout" in text:
        return "timeout"
    if "502" in text or "503" in text or "504" in text or "bad gateway" in text:
        return "http_5xx"
    return f"gh_error_{returncode}"


def query_license(owner: str, repo: str) -> dict[str, Any]:
    """One cached lookup, with polite bounded retries. UNKNOWN is a first-class result."""
    command = [
        "gh",
        "api",
        f"repos/{owner}/{repo}/license",
        "--jq",
        ".license.spdx_id",
    ]
    source_api = "gh api repos/{owner}/{repo}/license --jq '.license.spdx_id'"
    result: dict[str, Any] | None = None
    last_reason = "not_attempted"
    for attempt in range(1, MAX_ATTEMPTS + 1):
        # Small jitter de-synchronises parallel workers; still well inside rate limits.
        time.sleep(random.uniform(0.02, 0.12))
        try:
            proc = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=CALL_TIMEOUT,
                check=False,
            )
        except subprocess.TimeoutExpired:
            last_reason = "timeout"
            result = None
        except OSError as exc:
            last_reason = f"gh_unavailable:{type(exc).__name__}"
            result = None
        else:
            if proc.returncode == 0:
                status, spdx_id, reason = classify_output(proc.stdout)
                return {
                    "spdx_id": spdx_id,
                    "status": status,
                    "reason": reason,
                    "checked_at": utc_now(),
                    "source_api": source_api,
                }
            last_reason = classify_error(proc.stderr, proc.returncode)
            result = None

        # 404, auth failures and structural errors are definitive: no pointless retries.
        if last_reason in ("http_404", "http_401_auth") or last_reason.startswith(
            "gh_unavailable"
        ):
            break
        if attempt < MAX_ATTEMPTS:
            time.sleep(min(2**attempt, 8) + random.uniform(0, 0.5))

    return {
        "spdx_id": UNKNOWN_ID,
        "status": UNKNOWN,
        "reason": last_reason,
        "checked_at": utc_now(),
        "source_api": source_api,
    }


def rate_limit_remaining() -> int | None:
    """Best-effort preflight; failure here never fabricates a licence."""
    try:
        proc = subprocess.run(
            ["gh", "api", "rate_limit", "--jq", ".resources.core.remaining"],
            capture_output=True,
            text=True,
            timeout=CALL_TIMEOUT,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if proc.returncode != 0:
        return None
    try:
        return max(0, int(proc.stdout.strip()))
    except ValueError:
        return None


def render_summary(
    *,
    corpus: Path,
    output: Path,
    rows_processed: int,
    unique_urls: int,
    api_queries: int,
    cache_hits: int,
    resolved: int,
    unknown: int,
    licence_counts: Counter[str],
    reason_counts: Counter[str],
    before: str,
    after: str,
    cache_dir: Path,
    workers: int,
    batch_cap: int,
    started: str,
    finished: str,
) -> str:
    lines = [
        "# HUMANUXUI licence census — DERIVED DATA",
        "",
        "**This is derived data. The certified corpus `canon/data/repos.jsonl` is untouched.**",
        "Neither this summary nor `canon/data/licence-census.jsonl` is a corpus edit,",
        "a licence decision, a ship approval or legal advice. UNKNOWN means *not verified*:",
        "it is never filled in by inference, precedent or the corpus `licence` field.",
        "",
        f"- Started: {started}",
        f"- Finished: {finished}",
        f"- Corpus (read-only): `{corpus}`",
        f"- Derived overlay: `{output}`",
        f"- Method: `gh api repos/<owner>/<repo>/license --jq '.license.spdx_id'`",
        f"- Concurrency: {workers} workers; max {MAX_ATTEMPTS} attempts per URL; /tmp cache `{cache_dir}`",
        f"- Batch cap (--max-requests): {batch_cap or 'none (all unique URLs)'}",
        "",
        "## Counts",
        "",
        f"- Rows processed: **{rows_processed}**",
        f"- Unique canonical GitHub URLs: **{unique_urls}**",
        f"- Live API queries this run: **{api_queries}**",
        f"- Cache hits (previous runs): **{cache_hits}**",
        f"- Resolved SPDX identifiers (rows): **{resolved}**",
        f"- UNKNOWN (rows): **{unknown}**",
        "",
        "## Top licences (resolved rows)",
        "",
        "| SPDX identifier | Rows |",
        "| --- | ---: |",
    ]
    for name, count in licence_counts.most_common(15):
        lines.append(f"| {name} | {count} |")
    if not licence_counts:
        lines.append("| (none resolved) | 0 |")
    lines += [
        "",
        "## UNKNOWN reasons (rows)",
        "",
        "| Reason | Rows |",
        "| --- | ---: |",
    ]
    for name, count in reason_counts.most_common():
        lines.append(f"| {name} | {count} |")
    if not reason_counts:
        lines.append("| (none) | 0 |")
    lines += [
        "",
        "## Corpus integrity proof",
        "",
        f"- SHA-256 before: `{before}`",
        f"- SHA-256 after:  `{after}`",
        f"- Unchanged: **{'YES' if before == after else 'NO — INVESTIGATE'}**",
        "",
        "Every 404/403/NOASSERTION/no-licence result is recorded as UNKNOWN, not guessed.",
        "Per-row reason codes live in the /tmp cache; the overlay schema is fixed to",
        "`evidence_key, repo, url, spdx_id, status, checked_at, source_api`.",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--path", type=Path, default=DEFAULT_CORPUS, help="corpus JSONL (read-only)"
    )
    parser.add_argument(
        "--out", type=Path, default=DEFAULT_OUTPUT, help="derived overlay JSONL"
    )
    parser.add_argument(
        "--summary", type=Path, default=DEFAULT_SUMMARY, help="derived summary Markdown"
    )
    parser.add_argument(
        "--cache-dir", type=Path, default=DEFAULT_CACHE_DIR, help="/tmp result cache"
    )
    parser.add_argument(
        "--workers", type=int, default=DEFAULT_WORKERS, help=f"1..{MAX_WORKERS}"
    )
    parser.add_argument(
        "--max-requests",
        type=int,
        default=0,
        help="cap live API queries this run (0=all); rest UNKNOWN",
    )
    parser.add_argument(
        "--refresh", action="store_true", help="ignore cached results and re-query"
    )
    args = parser.parse_args(argv)

    if not 1 <= args.workers <= MAX_WORKERS:
        print(f"ERROR: --workers must be between 1 and {MAX_WORKERS}", file=sys.stderr)
        return 2
    if args.max_requests < 0:
        print("ERROR: --max-requests must be >= 0", file=sys.stderr)
        return 2
    if shutil.which("gh") is None:
        print("ERROR: gh CLI not found on PATH", file=sys.stderr)
        return 2
    for destination in (args.out, args.summary):
        if not destination.parent.is_dir():
            print(
                f"ERROR: output directory not found: {destination.parent}",
                file=sys.stderr,
            )
            return 2

    started = utc_now()
    try:
        before = sha256(args.path)
        rows = load_corpus(args.path)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    # Key the cache by unique (owner, repo); every corpus row reuses the same answer.
    unique: dict[tuple[str, str], list[int]] = {}
    for index, row in enumerate(rows):
        parsed = parse_github_url(row["canonical_url"])
        if parsed is None:
            continue  # row-level UNKNOWN below; never guessed
        unique.setdefault(parsed, []).append(index)

    try:
        args.cache_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(
            f"ERROR: cannot create cache dir {args.cache_dir}: {exc}", file=sys.stderr
        )
        return 2

    cached: dict[tuple[str, str], dict[str, Any]] = {}
    pending: list[tuple[str, str]] = []
    for key in unique:
        hit = None if args.refresh else read_cache(cache_path(args.cache_dir, *key))
        if hit is not None:
            cached[key] = hit
        else:
            pending.append(key)

    # Rate-limit guard / optional batching: capped URLs are UNKNOWN, never invented.
    skipped: dict[tuple[str, str], str] = {}
    remaining = rate_limit_remaining() if pending else None
    cap_request = args.max_requests if args.max_requests else len(pending)
    cap_rate = remaining if remaining is not None else len(pending)
    budget = min(len(pending), cap_request, cap_rate)
    skip_reason = (
        "rate_limit_guard" if cap_rate <= cap_request else "batch_cap_not_checked"
    )
    for key in pending[budget:]:
        skipped[key] = skip_reason

    fetched: dict[tuple[str, str], dict[str, Any]] = {}
    api_queries = 0
    todo = pending[:budget]
    if todo:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = {pool.submit(query_license, *key): key for key in todo}
            for future in as_completed(futures):
                key = futures[future]
                fetched[key] = future.result()
                api_queries += 1
                if api_queries % 100 == 0:
                    print(
                        f"progress: {api_queries}/{len(todo)} live queries", flush=True
                    )

    for key, result in fetched.items():
        write_cache(cache_path(args.cache_dir, *key), result)
    for key, result in cached.items():
        write_cache(
            cache_path(args.cache_dir, *key), result
        )  # normalise/refresh cache copy

    # Compose the overlay in corpus order.
    overlay: list[dict[str, str]] = []
    status_counts: Counter[str] = Counter()
    licence_counts: Counter[str] = Counter()
    reason_counts: Counter[str] = Counter()
    for index, row in enumerate(rows):
        parsed = parse_github_url(row["canonical_url"])
        if parsed is not None and parsed in cached:
            result = cached[parsed]
            reason = result.get("reason", "cached")
        elif parsed is not None and parsed in fetched:
            result = fetched[parsed]
            reason = result.get("reason", "unknown")
        elif parsed is not None and parsed in skipped:
            reason = skipped[parsed]
            result = {
                "spdx_id": UNKNOWN_ID,
                "status": UNKNOWN,
                "checked_at": utc_now(),
                "source_api": "gh api repos/{owner}/{repo}/license --jq '.license.spdx_id'",
            }
        else:
            reason = "invalid_or_non_github_canonical_url"
            result = {
                "spdx_id": UNKNOWN_ID,
                "status": UNKNOWN,
                "checked_at": utc_now(),
                "source_api": "not queried (canonical URL is not a GitHub repo URL)",
            }
        status = result["status"]
        status_counts[status] += 1
        if status == RESOLVED:
            licence_counts[result["spdx_id"]] += 1
        else:
            reason_counts[reason] += 1
        source_api = (
            f"gh api repos/{parsed[0]}/{parsed[1]}/license --jq '.license.spdx_id'"
            if parsed is not None
            else result["source_api"]
        )
        overlay.append(
            {
                "evidence_key": row["evidence_key"],
                "repo": row["repo"],
                "url": row["canonical_url"],
                "spdx_id": result["spdx_id"],
                "status": status,
                "checked_at": result["checked_at"],
                "source_api": source_api,
            }
        )

    # Atomic writes of derived artefacts only.
    try:
        tmp_out = args.out.with_suffix(f".tmp.{os.getpid()}")
        with tmp_out.open("w", encoding="utf-8") as handle:
            for record in overlay:
                handle.write(
                    json.dumps(record, sort_keys=True, ensure_ascii=False) + "\n"
                )
        os.replace(tmp_out, args.out)
        after = sha256(args.path)
        finished = utc_now()
        summary = render_summary(
            corpus=args.path,
            output=args.out,
            rows_processed=len(overlay),
            unique_urls=len(unique),
            api_queries=api_queries,
            cache_hits=len(cached),
            resolved=status_counts[RESOLVED],
            unknown=status_counts[UNKNOWN],
            licence_counts=licence_counts,
            reason_counts=reason_counts,
            before=before,
            after=after,
            cache_dir=args.cache_dir,
            workers=args.workers,
            batch_cap=args.max_requests,
            started=started,
            finished=finished,
        )
        tmp_md = args.summary.with_suffix(f".tmp.{os.getpid()}")
        tmp_md.write_text(summary, encoding="utf-8")
        os.replace(tmp_md, args.summary)
    except OSError as exc:
        print(f"ERROR: cannot write derived artefacts: {exc}", file=sys.stderr)
        return 2

    if before != after:
        print(
            "ERROR: corpus checksum changed during census — corpus integrity violated",
            file=sys.stderr,
        )
        return 2

    print(summary, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
