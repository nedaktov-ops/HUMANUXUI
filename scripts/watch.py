#!/usr/bin/env python3
"""HUMANUXUI watch-signal reporter — "watch-dog with a leash".

Contract (W1-A10 / roadmap action 14 / GATE-1 item 9):

  * A proposal is a LABEL, never a CI gate. Every proposal row carries the
    literal status ``watch-only`` and ``gate=none``; proposal state can never
    change this program's exit code.
  * Two consecutive missed runs are an INCIDENT (SLO-12 watch signal), not a
    shrug. One miss is recorded and watched; two in a row raise an alert event
    routed ntfy -> GitHub issue.
  * SLO-3 is a ratchet from measured reality: 89% baseline -> >=95% first
    quarter -> >=99% steady state. Ratchet only after two clean windows.
  * No corpus DOI is minted until archival copies exist (SWHID + local WARC +
    a third copy). No third-party egress of corpus text: this script performs
    NO network calls, reads no corpus byte, and writes no file. It renders a
    report from pinned fixture state; live dispatch is a human/nedaktov-ops act.

Stdlib-only, portable Python 3. Deterministic output. ``--dry-run`` always
prints a report and exits 0.
"""

from __future__ import annotations

import argparse
import os
import sys

# ---------------------------------------------------------------------------
# Pinned constants (verbatim labels from the board — do not paraphrase)
# ---------------------------------------------------------------------------

# The five proposals that must stay watch-only, never CI gates.
PROPOSALS = (
    "llms.txt v2.1",
    "WebMCP",
    "WCAG 3",
    "APCA",
    "DTCG",
)

# SLO-3 DOI-resolution ratchet. Targets are proposals, not claims.
SLO3_RATCHET = (
    ("baseline", "89%"),
    ("first quarter", ">=95%"),
    ("steady state", ">=99%"),
)
SLO3_RATCHET_RULE = "ratchet only after two consecutive clean measurement windows"

# Alert path (SLO-12). Dry-run renders the route but never dispatches it.
ALERT_ROUTE = "ntfy -> GitHub issue"
ALERT_LABELS = ("evidence-integrity", "needs-reaudit")

MISS_THRESHOLD = 2  # two consecutive silent misses == incident (P1)

# Fixture "last N consecutive missed runs" per row id. In a real deployment
# this comes from evidence/freshness.json / a state file, never from the corpus.
MISS_STATE = {
    "LINK-001": 2,  # two misses -> raises an alert event in this report
    "LIC-003": 1,  # one miss -> watched, no alert
}

# (id, category, subject, observed, status, proposal?)
_ROW_SPEC = (
    # --- version / ToS rows -------------------------------------------------
    (
        "VER-001",
        "version/ToS",
        "GitHub ToS / AI-training clause (C-02)",
        "unchanged",
        "watch",
        False,
    ),
    (
        "VER-002",
        "version/ToS",
        "llms.txt v2.1",
        "informal proposal",
        "watch-only",
        True,
    ),
    ("VER-003", "version/ToS", "WebMCP", "informal proposal", "watch-only", True),
    ("VER-004", "version/ToS", "WCAG 3", "draft, not a standard", "watch-only", True),
    ("VER-005", "version/ToS", "APCA", "community proposal", "watch-only", True),
    ("VER-006", "version/ToS", "DTCG", "draft tokens format", "watch-only", True),
    (
        "VER-007",
        "version/ToS",
        "GitHub Actions SHA pinning snapshot",
        "dated 2026-11-29",
        "re-verify",
        False,
    ),
    # --- link-rot rows ------------------------------------------------------
    (
        "LINK-001",
        "link-rot",
        "canonical owner drift (amzn/ -> style-dictionary/)",
        "2 silent misses",
        "watch",
        False,
    ),
    (
        "LINK-002",
        "link-rot",
        "DeepSpeech / coqui-ai STT dead repos",
        "dead-archived",
        "contained",
        False,
    ),
    (
        "LINK-003",
        "link-rot",
        "negative-control fake URL must 404",
        "404 as expected",
        "control-ok",
        False,
    ),
    # --- licence rows -------------------------------------------------------
    (
        "LIC-001",
        "licence",
        "Open WebUI (NOASSERTION control)",
        "NOASSERTION",
        "BLOCKED",
        False,
    ),
    (
        "LIC-002",
        "licence",
        "SSPL / Elastic / BUSL source-available red line",
        "not OSD-conformant",
        "BLOCKED",
        False,
    ),
    (
        "LIC-003",
        "licence",
        "SPDX 3.0.1 / REUSE 3.3 snapshot re-verify",
        "1 silent miss",
        "watch",
        False,
    ),
    # --- claim rows ---------------------------------------------------------
    (
        "CLM-001",
        "claim",
        "SLO-3 DOI resolution (625 unique DOIs)",
        "89% baseline",
        "tracking",
        False,
    ),
    ("CLM-002", "claim", "corpus DOI mint", "archival copies absent", "blocked", False),
    (
        "CLM-003",
        "claim",
        "P06 f16 belonging 'halved the gap' (N=92)",
        "contested",
        "watch-list",
        False,
    ),
)

CATEGORIES = ("version/ToS", "link-rot", "licence", "claim")


def default_root() -> str:
    """ROOT is the parent of the scripts/ directory holding this file."""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def build_rows() -> list[dict]:
    """Materialise report rows with derived gate/miss fields."""
    rows = []
    for rid, category, subject, observed, status, is_proposal in _ROW_SPEC:
        if is_proposal:
            # Hard invariant: a proposal can only ever be a watch-only label.
            status = "watch-only"
            gate = "none (label only)"
        else:
            gate = "n/a"
        rows.append(
            {
                "id": rid,
                "category": category,
                "subject": subject,
                "observed": observed,
                "status": status,
                "misses": MISS_STATE.get(rid, 0),
                "proposal": is_proposal,
                "gate": gate,
            }
        )
    return rows


def alert_events(rows: list[dict]) -> list[dict]:
    """Two consecutive misses raise a P1 alert event; one miss does not.

    Proposal rows never gate and never alert: their state is a label only.
    """
    events = []
    for row in rows:
        if row["proposal"]:
            continue
        if row["misses"] >= MISS_THRESHOLD:
            events.append(
                {
                    "row": row["id"],
                    "subject": row["subject"],
                    "consecutive_misses": row["misses"],
                    "severity": "P1",
                    "route": ALERT_ROUTE,
                    "labels": ALERT_LABELS,
                    "kind": "two-consecutive-misses",
                }
            )
    return events


def load_claim_register(root: str) -> tuple[str, int]:
    """Read-only sanity check of evidence/watch/claims.json.

    Returns (state, count). Never fails the report if the file is absent —
    the register is evidence, not a gate.
    """
    path = os.path.join(root, "evidence", "watch", "claims.json")
    if not os.path.isfile(path):
        return "missing", 0
    try:
        import json  # stdlib

        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        claims = data.get("claims", []) if isinstance(data, dict) else []
        return "loaded", len(claims)
    except (OSError, ValueError):
        return "unreadable", 0


def render_report(root: str, dry_run: bool) -> str:
    rows = build_rows()
    events = alert_events(rows)
    reg_state, reg_count = load_claim_register(root)
    mode = "dry-run" if dry_run else "scaffold"

    out: list[str] = []
    add = out.append
    add("=" * 78)
    add("HUMANUXUI watch-signal report")
    add("mode=%s  source=pinned-fixture-state  egress=NONE  corpus_writes=NONE" % mode)
    add("scope=W1-A10 / roadmap action 14 / GATE-1 item 9")
    add("=" * 78)
    add("")

    add("POLICY -- a proposal is a label, never a CI gate")
    add("  proposals: %s" % ", ".join(PROPOSALS))
    add("  every proposal row -> status=watch-only, gate=none (label only)")
    add("  proposal state NEVER changes the exit code; this report exits 0")
    add("")

    add("SLO-3 ratchet (DOI resolution, benchmark 625 unique DOIs)")
    add("  " + "  ->  ".join("%s=%s" % (k, v) for k, v in SLO3_RATCHET))
    add("  rule: %s" % SLO3_RATCHET_RULE)
    add("")

    add("DOI-MINT RULE -- no corpus DOI minted until archival copies exist")
    add("  corpus_doi_minted=NO  blocked_by='SWHID + local WARC + third copy absent'")
    add("  a DOI promises persistence; without archival copies the promise is hollow")
    add("")

    for category in CATEGORIES:
        add("-" * 78)
        add("[%s]" % category)
        add(
            "%-10s %-36s %-14s %-18s misses gate"
            % ("id", "subject", "status", "observed")
        )
        for row in rows:
            if row["category"] != category:
                continue
            subject = row["subject"]
            if len(subject) > 36:
                subject = subject[:33] + "..."
            add(
                "%-10s %-36s %-14s %-18s %d      %s"
                % (
                    row["id"],
                    subject,
                    row["status"],
                    row["observed"],
                    row["misses"],
                    row["gate"],
                )
            )
        add("")

    add("-" * 78)
    add(
        "[alert events]  threshold=%d consecutive misses -> %s"
        % (MISS_THRESHOLD, ALERT_ROUTE)
    )
    if events:
        for event in events:
            add(
                "  ALERT row=%s severity=%s kind=%s misses=%d"
                % (
                    event["row"],
                    event["severity"],
                    event["kind"],
                    event["consecutive_misses"],
                )
            )
            add("        subject=%s" % event["subject"])
            add(
                "        labels=%s route=%s"
                % (",".join(event["labels"]), event["route"])
            )
            if dry_run:
                add(
                    "        dispatch=WOULD-DISPATCH (dry-run: no egress, no credentials)"
                )
            else:
                add(
                    "        dispatch=NOT-EXECUTED (scaffold: human/nedaktov-ops dispatch)"
                )
    else:
        add("  none (no row reached %d consecutive misses)" % MISS_THRESHOLD)
    add("  note: one miss is watched; two consecutive misses are a P1 incident")
    add("")

    add("-" * 78)
    add(
        "[claim register]  evidence/watch/claims.json state=%s claims=%d"
        % (reg_state, reg_count)
    )
    add("  register is evidence, not a gate: unreadable/missing never fails this run")
    add("")
    add(
        "SUMMARY rows=%d proposals=%d watch_only_rows=%d alert_events=%d exit=0"
        % (
            len(rows),
            sum(1 for r in rows if r["proposal"]),
            sum(1 for r in rows if r["status"] == "watch-only"),
            len(events),
        )
    )
    add("=" * 78)
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="print the report without any dispatch (no network, no writes)",
    )
    parser.add_argument(
        "--root",
        default=default_root(),
        help="project root (default: parent of this script's directory)",
    )
    args = parser.parse_args(argv)

    # The leash: this program NEVER gates on a proposal and NEVER egresses.
    # It only renders evidence. Exit 0 by construction.
    sys.stdout.write(render_report(os.path.abspath(args.root), args.dry_run))
    sys.stdout.write("\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
