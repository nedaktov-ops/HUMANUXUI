<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# C-06 handoff — calm instrument + licence note (evidence-chain closer)

> **Agent ID:** C-06 (*Instrument licensor*). **Packet:** calm instrument + scoring + licence note.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT C-F1 (evidence-chain closer) — closes reviewer defect D1.
> **Provenance of the output below:** the raw commands were **re-run read-only on the host on 2026-11-29 by the recorder**, from the on-disk artefacts. They are not a claim that the original code agent ran them at build time, and no human signature or supervisor approval is implied. `ROOT=/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** `PROVEN — implementation only`. **Cost: 0. Trade-off: read-only self-test and greps re-run at zero cost, no remuneration offered, no credential touched, no measurement run.**
> **Gate truth (explicit):** **GATE-1 NOT GREEN / GATE-2 blocked (0/6) / NOT A VALIDITY CLAIM.** This handoff closes an evidence-persistence defect; it does not certify the packet, run a gate or make any claim about human validity.

---

## 1. Exact deliverables (per `CONSTRUCTION-PLAN.md` §2, C-06)

`ROOT/tools/calm_instrument/calm_instrument.py` · `LICENCE-NOTE.md` · `README.md` — SPDX-headed, Python 3 stdlib deterministic 0–100 composite with formula/ceiling-resolution table from P1 §5; explicit **project-defined proxy, NOT a validated calm scale** (N05 §5.1); attribution and non-copy of third-party item text; `--self-test` on embedded synthetic sentinels only, stamped `SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN`. No participant data file, no real score presented.

## 2. Acceptance commands (as specified in `CONSTRUCTION-PLAN.md` §2, C-06)

`python3 ROOT/tools/calm_instrument/calm_instrument.py --self-test` (synthetic stamp, no participant-derived value); `find tools/calm_instrument -type f` (no data file); `--score` without a file → non-zero exit; `grep -Rni 'validated calm' ROOT/tools/calm_instrument/` → negations only.

## 3. Raw output as observed (verbatim re-run)

```
### C-06 calm instrument self-test
SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN
UNVALIDATED — NOT A CLAIM
calm_instrument 0.1.0 — self-test on embedded SYNTHETIC sentinels only
No file is read. No participant-derived value is produced.

S1-best-case: expected 75.7 | got 75.7 | PASS
S2-worst-case: expected 17.1 | got 17.1 | PASS
S3-mid-case: expected 46.4 | got 46.4 | PASS

3/3 sentinel wiring checks passed.
These are arithmetic wiring checks, NOT validation of the instrument.
SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN
UNVALIDATED — NOT A CLAIM
EXIT=0

### C-06 --score refusal
usage: calm_instrument.py [-h] [--score FILE] [--self-test]
calm_instrument.py: error: argument --score: expected one argument
EXIT=2

### C-06 files
tools/calm_instrument/README.md
tools/calm_instrument/calm_instrument.py
tools/calm_instrument/LICENCE-NOTE.md

### C-06 validated calm grep
tools/calm_instrument/README.md:7:> validated calm scale.
tools/calm_instrument/calm_instrument.py:29:PROXY_NOTE = "project-defined proxy, NOT a validated calm scale"
tools/calm_instrument/LICENCE-NOTE.md:18:the composite is **not a validated calm scale**.
tools/calm_instrument/LICENCE-NOTE.md:23:  scale. No dedicated validated calm instrument exists (N05 §5.1; P1 §4).
EXIT=0

### third-party imports (stdlib only)
tools/calm_instrument/calm_instrument.py:15:from __future__ import annotations
tools/calm_instrument/calm_instrument.py:17:import argparse
tools/calm_instrument/calm_instrument.py:18:import json
tools/calm_instrument/calm_instrument.py:19:import sys
tools/calm_instrument/calm_instrument.py:20:from decimal import Decimal, ROUND_HALF_UP
tools/calm_instrument/calm_instrument.py:21:from pathlib import Path
```

## 4. Recorder note

The `PASS` tokens at S1/S2/S3 are **arithmetic wiring checks on synthetic sentinels**, not validation and not a score about any design. The three values 75.7 / 17.1 / 46.4 must never be quoted as results. `find` shows exactly three files — no participant data. `--score` refusal path intact (exit 2). No real score presented.
