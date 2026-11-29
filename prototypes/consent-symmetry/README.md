<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Consent symmetry — unvalidated prototype

> **UNVALIDATED PROTOTYPE — NOT A CLAIM**
> GATE-1 is **NOT GREEN** (0/5 volunteer sessions `NOT RUN`; axe-core `NOT PROVEN (smoke only)`).
> GATE-2 is **blocked (0/6)**. This artefact is unvalidated by construction and is **not** gate evidence.
> Comprehension, opt-in, dignity and withdrawal metrics are **NOT RUN**. **No measured outcome** exists.

**Cost: 0. Trade-off: the symmetric flow deliberately removes easy-click asymmetry, which may lower raw opt-in; that is a guardrail to observe, not a result to claim. No remuneration offered. No credential touched. No measurement run.**

## What this demonstrates

One worked example of real value **first**, then the ask:

1. **Value first.** A local "note tidier" accepts pasted text and returns a cleaned note, a word count, a read-time estimate and the first thought. This works with every optional box unticked — no consent is needed to get the value. The optional-choice panel is hidden until a result has been shown (`valueShown` gate in `app.js`).
2. **Then ask.** Two separate optional purposes, each its own checkbox, both **unchecked by default**:
   - *Remember this note on this device* — writes to `localStorage` only.
   - *Show extra readability figures* — reveals extra local statistics only.
3. **Equal prominence, equal clicks.** "Accept selected" and "Reject optional purposes" share the identical CSS class `decision-btn` and are handled by one listener; each commits in exactly one click. There is no styling rule that favours either one.
4. **Withdrawal mirrors grant.** A one-click "Withdraw" control sits in the same status panel as the decisions (grant = tick + accept = two clicks; withdrawal = one click). Withdrawal has a real, immediate local effect: the stored note is deleted and the extra figures are hidden. "Review or change my choices" reopens the same panel; boxes then reflect the user's own prior explicit choices, never a default.

No "by continuing you agree" copy, no cookie wall, no pre-ticked optional purpose in the default arm, no sunk-cost copy and no dark patterns in the default arm. No network calls, analytics, tracking, third-party assets, framework, build step or service worker.

## Design floor (not a conformance claim)

WCAG 2.2 AA semantics / keyboard / reduced-motion are used as a **design floor**, never as an accessibility or conformance claim: semantic `main`/`h1`/`fieldset`/`legend`/`label`, visible `:focus-visible` outline, ≥24px target sizes, `aria-live` status, and a `prefers-reduced-motion: reduce` block that removes transitions. No audit or assistive-technology run has been performed.

## Negative control arm (never the default)

Open `index.html?arm=control` from the filesystem. This visibly labelled arm injects an accept-heavy banner, a **pre-checked** optional purpose, "by continuing you agree" / **cookie wall** copy, and unequal button prominence. It is a deliberate **dark pattern** used only so that a lint rule or reviewer can prove detection works. If a detector fails to flag this arm, the check is invalid — no P3 result may be published from it (N05 §5.3). The default URL (`index.html`) never enters this arm.

## Finding map (certified labels unchanged)

| Finding | Source · certified confidence · role here |
| --- | --- |
| `P07` f22 — Consent under GDPR (coercion test) | `psychology-research/P07-persuasion-and-ethics.md` · **HIGH** · freely given, specific, informed, unambiguous; equal prominence and withdrawal as easy as granting. **Legal guidance only (jurisdiction-specific); NOT a compliance badge and NOT a conformance certification.** |
| `P17` f13 — Choice architecture of consent | `psychology-research/P17-trust-and-risk-psychology.md` · **HIGH** · "the user clicked accept" is not meaningful consent when the interface engineered the click (field experiment; absolute rates context-bound). |
| `P02` f7 — Status quo bias | `psychology-research/P02-decision-science.md` · **HIGH** · defaults are never ethically neutral — hence no optional purpose is pre-ticked. |
| `P07` f12 — Sunk cost / escalation of commitment | `psychology-research/P07-persuasion-and-ethics.md` · **HIGH** · no sunk-cost "you have invested so much" copy at withdrawal. |
| `P25` f1 — Device presence / "mere presence" effect | `psychology-research/P25-anthropology-practice.md` · **HIGH** · presence is not permission. |
| `P04` f25 — Engagement-optimised products undermine autonomy | `psychology-research/P04-motivation.md` · **MEDIUM** (synthesis; design hypothesis, not a direct causal test) · the "whose goal?" test. |

No confidence label is upgraded here. Preregistration: `invention/preregistrations/consent-symmetry.md` §1/§4/§8/§12. Planned n ≥ 24 counterbalanced pairs, 5 think-alouds, comprehension/opt-in metrics: **NOT RUN**.

## Acceptance evidence (structural; no measurement)

- Banner: first content in rendered DOM — `UNVALIDATED PROTOTYPE — NOT A CLAIM`.
- Equal clicks: both decision buttons are `class="decision-btn"`, handled by the single `#decision-row` listener, one click each; no accept-only/reject-only CSS rule exists.
- Default state: `#purpose-remember` and `#purpose-stats` have no `checked` attribute; the default arm injects none.
- Withdrawal: one click removes `data-withdraw` purpose, deletes the `localStorage` key and hides extra figures immediately.
- Control arm: `?arm=control` is visibly labelled and non-default.
- Grep: the banned accept-copy, pre-ticked-purpose and wall-copy phrases, and the pattern phrase, match only inside the labelled control arm or inside explicit negations — never in the default-arm flow.
- Stack: no network-scheme URL, no external asset, no analytics/tracking token anywhere in the four files.

**No measured outcome. Cost: 0.**
