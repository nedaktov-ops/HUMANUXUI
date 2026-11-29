<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# E-02 handoff — Python package with canon query API

> **Agent ID:** E-02 (*Stdlib Canon Query Fundamentalist*). **Packet:** `ENGINE-BUILD-PLAN.md` §E-02.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT E-F2 (Architect; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`; `PY=$ROOT/engine/python`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate; **GATE-1 NOT GREEN / GATE-2 blocked**.
> Observed runtime: Python **3.12.15** / Node **v24.22.3** (reported, not asserted against pinned
> 3.15.2 / 26.13.1 targets). No gate advanced; no "wow"/validated/certified/accessible claim.

---

## 1. Deliverables (named files only)

- `$PY/hux_engine/__init__.py`, `canon.py`, `query.py`, `version.py` — stdlib-only, read-only query
  API over `canon/data/findings.jsonl` and `canon/data/repos.jsonl`; `__version__ = "0.1.0"`.
- Public API: `load_findings`, `load_repos`, `get_finding`, `search_findings`, `findings_for_ids`,
  `stats`, `canon_counts`. Plain dict/list returns; deterministic ordering by `id`; unknown IDs
  omitted, never invented; no "validated" accessor; drift fails closed.
- `$PY/pyproject.toml` — metadata only: `hux-engine`, `0.1.0`, `Apache-2.0 OR MIT`,
  `requires-python = ">=3.11"`, empty runtime dependencies, console script reserved for E-03.
- `$PY/README.md` — residue only.

No corpus/canon file, no other agent's file, no git state and no credential was touched.

## 2. Exact acceptance commands and raw output (read-only re-run by this recorder, 2026-11-29)

Verbatim commands from `ENGINE-BUILD-PLAN.md` §E-02 lines 174–177. Raw output below was obtained by
this recorder re-running each command; nothing is copied from an author handoff.

```
$ PYTHONPATH="$PY" python3 -c 'import hux_engine as h; s=h.stats(); print(s); assert s["findings"]==627 and s["repos"]==1566; assert h.get_finding("P18-F01")["id"]=="P18-F01"; assert all(len(h.findings_for_ids(["P01-F01","missing-id"]))==1 for _ in [0])'
{'findings': 627, 'repos': 1566, 'canon_version': '1.0.0', 'confidence': {'HIGH': 323, 'LOW': 20, 'MEDIUM': 284}, 'replication_status': {'CONTESTED': 55, 'ESTABLISHED_MYTH_CORRECTION': 6, 'FAILED_REPLICATION': 9, 'META_ANALYSIS': 51, 'REPLICATED': 71, 'SINGLE_STUDY': 435}, 'audit_verdict': {'CONFIRMED': 119, 'DOWNGRADED': 4, 'PARTIAL': 504}, 'verbs': {'act': 101, 'behave': 99, 'feel': 139, 'interact': 81, 'react': 69, 'think': 437}, 'repo_audit_verdict': {'WEAK': 1566}, 'repo_link_status': {'UNVERIFIED': 1566}, 'label': 'NOT PROVEN — advisory evidence, not a gate'}
E02_C1_EXIT=0
```

Counts hold at **627 findings / 1,566 repos**; `get_finding("P18-F01")` resolves to itself; a mixed
`findings_for_ids(["P01-F01","missing-id"])` call returns exactly one row (the unknown ID is omitted,
not invented). The `label` field is copied verbatim from the module output.

```
$ PYTHONPATH="$PY" python3 -c 'import hux_engine as h; r=h.search_findings(verb="act",confidence="HIGH"); print("hits",len(r)); assert r==sorted(r,key=lambda x:x["id"])'
hits 66
E02_C2_EXIT=0
```

The sorted-order assertion held (66 hits for `verb="act", confidence="HIGH"`). Both acceptance
commands exit 0. This is implementation evidence only: no census re-audit, no gate pass and no claim
that `PARTIAL`/`SINGLE_STUDY` findings are validated rules.

## 3. Verdicts — file-backed, dated 2026-11-29 (transcribed from the 40-OPERATIONS reports)

- **Supervisor (value / V1–V9), 2026-11-29: ON_TRACK (value score HIGH).**
  Transcribed from `40-OPERATIONS/SUPERVISOR-ENGINE.md` §3: "Stdlib-only read-only JSONL query API;
  627/1,566; unknown IDs omitted not invented; no 'validated' accessor; drift fails closed. No E-02
  handoff file." This handoff now files the missing raw output, closing the E-02 part of gap A1.
  §4 further records the canon read-only / count-drift gap as closed by E-02.
- **Reviewer (correctness / coherence), 2026-11-29: NEEDS WORK at programme level; no E-02-specific
  defect raised.** Transcribed from `40-OPERATIONS/REVIEWER-ENGINE.md` §1/§2: 627/1,566 counts,
  fail-closed sandbox test, unknown IDs omitted, no `validated` accessor; evidence/citation integrity
  graded B+. Programme NEEDS WORK rests on D1–D4, not on this packet.
- **Architect (single live default): no §6 amendment required.** No signature, path, version or
  `verify` aggregate change was made by E-02; the one live default remains unchanged.

## 4. Honest limits / hand-on

- Counts and fields are read from the existing canon; this packet does not re-audit or re-certify
  the 78-file corpus or promote any `PARTIAL`/`SINGLE_STUDY` finding.
- Fail-closed behaviour (missing/malformed files, duplicate IDs, count drift) is covered in the
  E-07 unittest suite, not re-proven here.
- Human sign-off and any gate decision stay with `nedaktov-ops` after human confirmation.
  **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of E-02-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
