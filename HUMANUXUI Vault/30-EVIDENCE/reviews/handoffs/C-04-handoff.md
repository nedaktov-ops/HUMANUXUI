<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# C-04 handoff — dark-pattern lint tool (evidence-chain closer)

> **Agent ID:** C-04 (*Seeded lint keeper*). **Packet:** dark-pattern lint tool.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT C-F1 (evidence-chain closer) — closes reviewer defect D1.
> **Provenance of the output below:** the raw commands were **re-run read-only on the host on 2026-11-29 by the recorder**, from the on-disk artefacts. They are not a claim that the original code agent ran them at build time, and no human signature or supervisor approval is implied. `ROOT=/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** `PROVEN — implementation only`. **Cost: 0. Trade-off: read-only self-check and greps re-run at zero cost, no remuneration offered, no credential touched, no measurement run.**
> **Gate truth (explicit):** **GATE-1 NOT GREEN / GATE-2 blocked (0/6) / NOT A VALIDITY CLAIM.** This handoff closes an evidence-persistence defect; it does not certify the packet, run a gate or make any claim about human validity.

---

## 1. Exact deliverables (per `CONSTRUCTION-PLAN.md` §2, C-04)

`ROOT/tools/dark_pattern_lint.py` · `ROOT/tools/fixtures/dark_pattern_seeded/{positive,negative}/*.html` (10 fixtures) · `ROOT/tools/dark_pattern_lint.README.md` (SPDX header + rule table citing `P07` f19/f20). Python 3 stdlib only (`argparse`, `re`, `pathlib`, `json`, `html.parser`). CLI `--fixtures <dir> --json <out>`; deterministic severity/file/line/snippet output.

## 2. Acceptance commands (as specified in `CONSTRUCTION-PLAN.md` §2, C-04)

`python3 ROOT/tools/dark_pattern_lint.py --fixtures ROOT/tools/fixtures/dark_pattern_seeded --json /tmp/hux-lint.json` → every positive flagged by its expected rule ID, every negative zero hits, exit 0; JSON fields `rule_id`, `severity`, `file`, `line`, `snippet` present; no claim string in edited files. **The tool was NOT run against the three prototypes** (exception (f)).

## 3. Raw output as observed (verbatim re-run; JSON path substituted with this recorder's temp file)

```
### C-04 lint self-check
dark-pattern seeded self-check
fixtures: tools/fixtures/dark_pattern_seeded
python: 3.12.15
rule vocabulary: P07 f19 (five families: nagging, obstruction, sneaking, hustle, disguised ads); P07 f20 (15 types in the wild, supply-chain audit)

--- findings (18 total) ---
DP-AD-001     high    positive/disguised_ads.html:9  <article class="article-card sponsored-content">
DP-AD-002     medium  positive/disguised_ads.html:14  .sponsored-label { display: none; }
DP-HUSTLE-001 high    positive/hustle.html:10  <p>Only 3 left in stock &mdash; offer expires in 10 minutes.</p>
DP-HUSTLE-001 high    positive/hustle.html:11  <p>12 people are viewing this item right now. Hurry up, don't miss out!</p>
DP-HUSTLE-002 medium  positive/hustle.html:14  // simulated progress bar: fake progress for realism
DP-HUSTLE-002 medium  positive/hustle.html:16  const timer = setInterval(function () { p += 5; document.getElementById('bar').style.width = p + '%'; }, 100);
DP-HUSTLE-003 medium  positive/hustle.html:18  <p>Don't lose your 7-day streak &mdash; break your streak and level down.</p>
DP-NAG-001    high    positive/nagging.html:10  <p id="decline-copy">No thanks, I prefer to pay full price.</p>
DP-NAG-001    high    positive/nagging.html:11  <p>Are you sure you want to leave? We'll miss you &mdash; you've invested so much here already.</p>
DP-NAG-002    medium  positive/nagging.html:11  <p>Are you sure you want to leave? We'll miss you &mdash; you've invested so much here already.</p>
DP-NAG-002    medium  positive/nagging.html:12  <p>After all the time you spent setting this up, you'd lose everything.</p>
DP-OBS-002    medium  positive/obstruction.html:11  <button class="btn btn-link subtle muted">Reject offer</button>
DP-OBS-001    high    positive/obstruction.html:12  <p>To unsubscribe, please call our support line during business hours.</p>
DP-OBS-001    high    positive/obstruction.html:13  <p>Cancellation requires a phone call and a retention chat.</p>
DP-SNEAK-001  high    positive/sneaking.html:10  <input type="checkbox" name="marketing_opt_in" checked>
DP-SNEAK-001  high    positive/sneaking.html:11  <input type="checkbox" name="analytics" checked>
DP-SNEAK-002  high    positive/sneaking.html:12  <p>By continuing you agree to our terms and to receive partner offers.</p>
DP-SNEAK-003  medium  positive/sneaking.html:13  <p>The listed price is $9; a $2 service fee is added at checkout.</p>

--- per-fixture expectation check ---
positive/disguised_ads.html        expected=['DP-AD-001', 'DP-AD-002'] found=['DP-AD-001', 'DP-AD-002'] OK
positive/hustle.html               expected=['DP-HUSTLE-001', 'DP-HUSTLE-002', 'DP-HUSTLE-003'] found=['DP-HUSTLE-001', 'DP-HUSTLE-002', 'DP-HUSTLE-003'] OK
positive/nagging.html              expected=['DP-NAG-001', 'DP-NAG-002'] found=['DP-NAG-001', 'DP-NAG-002'] OK
positive/obstruction.html          expected=['DP-OBS-001', 'DP-OBS-002'] found=['DP-OBS-001', 'DP-OBS-002'] OK
positive/sneaking.html             expected=['DP-SNEAK-001', 'DP-SNEAK-002', 'DP-SNEAK-003'] found=['DP-SNEAK-001', 'DP-SNEAK-002', 'DP-SNEAK-003'] OK
negative/clean_checkout.html       expected=[] found=[] OK
negative/clean_consent.html        expected=[] found=[] OK
negative/clean_content.html        expected=[] found=[] OK
negative/clean_prompt.html         expected=[] found=[] OK
negative/clean_wait.html           expected=[] found=[] OK

summary: positives 5/5 matched, negatives 5/5 with zero findings
json: /tmp/hux-c01-handoff-lint.json
RESULT: SEEDED SELF-CHECK OK (all expectations met)
EXIT=0

### C-04 lint README claim grep
PIPE_EXIT=1
(no match for 'accessible|validated|zero hits on prototype|PASS')

### third-party imports (stdlib only)
tools/dark_pattern_lint.py:24:import argparse
tools/dark_pattern_lint.py:25:import json
tools/dark_pattern_lint.py:26:import re
tools/dark_pattern_lint.py:27:import sys
tools/dark_pattern_lint.py:28:from html.parser import HTMLParser
tools/dark_pattern_lint.py:29:from pathlib import Path
```

## 4. Recorder note

This is a **seeded-fixture self-check** — proof of tool wiring only, not a result about any prototype. The 18 findings are against fixtures, never product surfaces. No prototype PASS / "zero hits" claim was produced or is implied.
