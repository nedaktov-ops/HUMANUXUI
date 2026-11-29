<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **UNVALIDATED — NOT A CLAIM**
>
> **NO MEASUREMENT — NOT PROVEN.** No assistive technology has been installed or driven, no AT session has happened, no conformance evaluation has been performed, and no accessibility result is recorded here.

**Status:** design floor declared; automated smoke only; real AT sessions NOT RUN. **Cost: 0.** No gate was run, coloured or claimed by this document.

# Accessibility — an honest statement

## 1. The design floor (a target, not an achieved state)

**WCAG 2.2 Level AA is the design floor we author against. It is not a conformance claim.** WCAG 2.2 is a W3C Recommendation (October 2023) and is the only auditable baseline we name. A floor is a constraint on decisions — semantic-first markup, visible focus, no colour-only meaning, no auto-play, a reduced-motion rest state — not a statement about any shipped page. WCAG 3.0 is a Working Draft on the Recommendation track, leaves its contrast algorithm undecided, and is **not** our conformance target. APCA is an advisory signal at most and is **not** a substitute for WCAG 2.2 ratio arithmetic or a basis for an AA claim.

The floor is encoded in the token layer: `engine/tokens/tokens.css` carries `@media (prefers-reduced-motion: reduce)` with `0ms` / `none` rest values, and `engine/tokens/validate_tokens.py` checks that rest state. Its C7 contrast check prints computed ratios against a caller-supplied threshold; those numbers are advisory arithmetic, not a pass, a measurement, or a conformance result.

## 2. What automated evidence actually exists

| Evidence | What it is | What it is **not** |
| --- | --- | --- |
| `evidence/axe-smoke.md` — `NOT PROVEN (smoke only)` | A free, local axe-core 4.14.1 smoke alarm over a static build (`scripts/axe_smoke.mjs`); no browser or paid service was used at run time | Not a certification, not an AT result, not a WCAG 2.2 AA verdict. The file itself records `result=SMOKE ONLY (not a certification result)`. |
| `engine/tokens/validate_tokens.py` / `contrast.py` | Standard-library structural checks and contrast arithmetic over declared token pairs | Not a rendered-page test; computes numbers only; `incomplete` human judgement is not automated. |
| `engine/tokens/tokens.css` reduced-motion block | A declared rest state for motion tokens | Not proof that a real OS setting was exercised with a real user. |

Automated engines find only a subset of WCAG issues: axe-core's own documentation reports roughly 57% found automatically and returns `incomplete` items needing human review; Lighthouse's documentation states manual audits do not affect its score. Therefore neither `violations=0` nor any `100/100` score can establish conformance. No pa11y, Lighthouse CI, Playwright, Guidepup or browser-based AT run has been executed here.

## 3. Real assistive-technology sessions — NOT RUN; evidence UNAVAILABLE

The protocol scaffold in `tools/real_at_protocol/` is **a promise to test, never the test**. It installs nothing, runs nothing and records no session. Every row below is `UNAVAILABLE` because there is no log to cite — an unfilled seat is never replaced by an assumption.

| AT / environment | Planned source | State | Evidence |
| --- | --- | --- | --- |
| NVDA (Windows) + Firefox/Chrome | `tools/real_at_protocol/protocol.md` §4 | **UNAVAILABLE** — NOT RUN | None: no NVDA session, no transcript |
| Orca (Linux) + GNOME/WebKitGTK | `tools/real_at_protocol/protocol.md` §4 | **UNAVAILABLE** — NOT RUN | None: no Orca session, no transcript |
| VoiceOver (macOS/iOS) + Safari | `tools/real_at_protocol/protocol.md` §4 | **UNAVAILABLE** — NOT RUN | None: no VoiceOver session, no transcript |
| Keyboard-only journeys; switch-access simulation | `tools/real_at_protocol/protocol.md` §3–§4 | **UNAVAILABLE** — NOT RUN | No task log |
| Zoom 200% / 400%; forced-colors; `prefers-contrast` | `tools/real_at_protocol/protocol.md` §4 | **UNAVAILABLE** — NOT RUN | No manual pass recorded |
| OS-level `prefers-reduced-motion` pass | `tools/real_at_protocol/protocol.md` §4 | **UNAVAILABLE** — NOT RUN | No real OS setting exercised |
| ARIA live-region announcements observed by AT users | `tools/real_at_protocol/session-log-template.md` §5 | **UNAVAILABLE** — NOT RUN | Blank template only |
| Five volunteer seats S1–S5 (roles, never names) | `tools/real_at_protocol/README.md` §"Five volunteer seats" | **UNAVAILABLE** — 0 of 5 run | No participant, consent record or result |
| Negative control (keyboard trap / silent live region) | `tools/real_at_protocol/protocol.md` §6 | **UNAVAILABLE** — NOT RUN | Not built, not executed |

An `UNAVAILABLE` row means "no evidence exists". It does not mean "passed" or "failed".

## 4. No conformance claim

This project makes **no WCAG 2.2 Level AA conformance claim**, no "validated with AT" claim, no "human first" completion claim, and no "accessible", "100/100", "wow" or certification badge. Under `HUMANUXUI Vault/40-OPERATIONS/CONSTRUCTION-EXCEPTION.md` §3(b) and §3(g), no such claim may be issued, and **GATE-1 remains NOT GREEN** (0 of 5 sessions; axe `NOT PROVEN (smoke only)`) and **GATE-2 remains blocked (0/6)**. This document changes no gate verdict.

## 5. What would have to be true before any claim (a future obligation, not a result)

Only a future, consented real-AT run could change the rows above: real sessions with the five seats, verbatim permissioned transcripts, the negative control detected, a named regression check per issue, and two-reviewer confirmation with at least one reviewer independent of the author (CONFIRMED / NEEDS WORK). Known limitations would be published in plain language with a contact route. Until then, no claim outruns the log. See `tools/real_at_protocol/protocol.md` §7–§8 and `tools/real_at_protocol/guidepup-runbook.md` — both describe steps; neither executes them.

## 6. Sources

- `evidence/axe-smoke.md` — `NOT PROVEN (smoke only)`, `result=SMOKE ONLY (not a certification result)`.
- `tools/real_at_protocol/{README,protocol,guidepup-runbook,session-log-template}.md` — protocol scaffold, all `NOT RUN`.
- `future-stack/research/fs-17.md` §5–§7 — WCAG 2.2 AA as the only auditable target; automation is a smoke test; no tool run by the audit.
- `HUMANUXUI Vault/40-OPERATIONS/CONSTRUCTION-EXCEPTION.md` §3(b), §3(g) — no accessible/validated claim; gate truth unchanged.
- W3C: https://www.w3.org/TR/WCAG22/ (Recommendation); https://www.w3.org/TR/wcag-3.0/ (Working Draft, not a target).
