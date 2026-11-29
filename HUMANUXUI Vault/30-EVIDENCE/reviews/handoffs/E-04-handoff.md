<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# E-04 handoff — design tokens + CSS

> **Agent ID:** E-04 (*Token Constraint Keeper*). **Packet:** `ENGINE-BUILD-PLAN.md` §E-04.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT E-F2 (Architect; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`; `TOKENS=$ROOT/engine/tokens`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate; **GATE-1 NOT GREEN / GATE-2 blocked**.
> Observed runtime: Python **3.12.15** / Node **v24.22.3** (reported, not asserted against pinned
> 3.15.2 / 26.13.1 targets). No gate advanced; no "wow"/validated/certified/accessible claim.

---

## 1. Deliverables (named files only)

- `$TOKENS/tokens.json` — single source of truth; groups `color`, `space`, `type` (system stack),
  `motion` (with `reduced`), `density`, `sound-budget`, `status`; every token carries a `source`
  string citing a primitive or finding ID.
- `$TOKENS/tokens.css` — generated projection; header marks it generated, do not hand-edit;
  `@media (prefers-reduced-motion: reduce)` rest state at line 57.
- `$TOKENS/render_tokens.py` — stdlib generator, no build tool; regenerates CSS byte-identically.
- `$TOKENS/README.md` — residue: token→primitive mapping (`P12-F*`/`P16-F*`).

No corpus/canon file, no other agent's file, no git state and no credential was touched.
**Open defect D1 (not waived):** `render_tokens.py:22-23` embeds the generated CSS SPDX header as
Python string literals, producing one invalid SPDX expression under `reuse` 6.3.0; `tokens.css`
itself is clean. Recorded in `REVIEWER-ENGINE.md` §4 / `SUPERVISOR-ENGINE.md` §5.

## 2. Exact acceptance commands and raw output (read-only re-run by this recorder, 2026-11-29)

Verbatim commands from `ENGINE-BUILD-PLAN.md` §E-04 lines 224–230. Raw output below was obtained by
this recorder re-running each command; nothing is copied from an author handoff.

```
$ python3 "$TOKENS/render_tokens.py" --tokens "$TOKENS/tokens.json" --out /tmp/hux-tokens-1.css
(no output)
E04_C1_EXIT=0

$ python3 "$TOKENS/render_tokens.py" --tokens "$TOKENS/tokens.json" --out /tmp/hux-tokens-2.css
(no output)
E04_C2_EXIT=0

$ cmp /tmp/hux-tokens-1.css /tmp/hux-tokens-2.css && cmp /tmp/hux-tokens-1.css "$TOKENS/tokens.css"
(no output — both comparisons byte-identical)
E04_C3_EXIT=0

$ grep -rEni '(https?://|@import|gtag|analytics)' "$TOKENS/tokens.css"
(no output — no URL/@import/gtag/analytics token)
E04_GREP_RAW_EXIT=1
$ ! grep -rEni '(https?://|@import|gtag|analytics)' "$TOKENS/tokens.css"
E04_C4_WRAPPED_EXIT=0

$ grep -q 'prefers-reduced-motion' "$TOKENS/tokens.css"
(no output)
E04_C5_EXIT=0
```

Supporting raw context (reduced-motion block location in the generated CSS):

```
$ grep -n 'prefers-reduced-motion' "$TOKENS/tokens.css"
57:@media (prefers-reduced-motion: reduce) {
```

Two renders are byte-identical to each other **and** to the committed `tokens.css`; the CSS carries
no CDN/analytics token and does carry a reduced-motion rest state. This is implementation evidence
only: WCAG 2.2 AA is a design floor, not a conformance claim, and no accessibility result is asserted.

## 3. Verdicts — file-backed, dated 2026-11-29 (transcribed from the 40-OPERATIONS reports)

- **Supervisor (value / V1–V9), 2026-11-29: NEEDS_WORK (metadata only); value score HIGH, completion
  MEDIUM.** Transcribed from `40-OPERATIONS/SUPERVISOR-ENGINE.md` §3: "Deterministic byte-identical
  projection, system stack only, reduced-motion rest state, no CDN/@import/analytics. But generator
  carries an invalid licence-tag expression (D1). No E-04 handoff file." This handoff now files the
  missing raw output, closing the E-04 part of gap A1; D1 remains open and is **not** waived.
- **Reviewer (correctness / coherence), 2026-11-29: NEEDS WORK at programme level; D1 is an E-04
  defect.** Transcribed from `40-OPERATIONS/REVIEWER-ENGINE.md` §4 D1 (Medium): `reuse lint-file
  engine/tokens/render_tokens.py` → `invalid SPDX License Expression 'Apache-2.0 OR MIT */",'`;
  fix by wrapping lines 22–23 with `# REUSE-IgnoreStart` / `# REUSE-IgnoreEnd` or assembling the tag
  from fragments; acceptance requires `reuse lint-file` EXIT 0 **and** two renders plus `cmp` against
  committed `tokens.css` still EXIT 0. The first reviewer invocation used positional args and failed
  (`error: the following arguments are required: --tokens, --out`); re-run with the documented form
  passed — not a build defect (§1.7).
- **Architect (single live default): no §6 amendment required.** No signature, path, version or
  `verify` aggregate change was made by E-04; the one live default remains unchanged. The D1
  metadata debt is recorded, not silently fixed here.

## 4. Honest limits / hand-on

- Defect D1 is a metadata defect in the generator, not a token/CSS behaviour defect; it blocks
  certification and is preserved as NEEDS_WORK.
- Deterministic regeneration is re-proven above; no design floor is promoted to an accessibility
  conformance or "validated" claim.
- Human sign-off and any gate decision stay with `nedaktov-ops` after human confirmation.
  **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of E-04-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
