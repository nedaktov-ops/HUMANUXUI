<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Honest wait — unvalidated prototype

**UNVALIDATED PROTOTYPE — NOT A CLAIM**

Status: construction-exception artefact, **not** a gate pass and **not** validation.
GATE-1 **NOT GREEN** (0/5 volunteer sessions `NOT RUN`; axe-core `NOT PROVEN`).
GATE-2 **blocked (0/6)**. No "wow", no 100×, no conformance claim, no badge.
Calibration error, dead-time metrics, n ≥ 24 counterbalanced pairs and five
think-alouds are all **NOT RUN**. **No measured outcome.** Nothing here is gate
evidence.

Cost: 0. Trade-off: a state-derived queue is less flashy than a spinner but cannot misreport work. No remuneration offered. No credential touched. No measurement run.

## What this is

A single page that replaces an indeterminate spinner with a truthful account of
a small, local, deterministic three-step work queue. Plain HTML + CSS + vanilla
JS. No framework, CDN, external font/image, build step, service worker, backend,
database, analytics, telemetry or network call. Open `index.html` directly via
`file://`; there is nothing to install and no lockfile is produced.

The default arm never derives progress from a timer. Each step performs real
in-memory checksum work (`doWorkUnit` in `app.js`); a step may become `done` only
after its full count of work items has actually completed. The percentage shown
is `completed work items / defined total`, both read from queue state. Elapsed
time is wall-clock time from `performance.now()`, presented as time only — never
as a fraction of completion. No delay is inserted to shorten or pad the wait:
the queue ends when the last real work item ends, and its duration is neither
measured, tuned nor claimed.

## State → string traceability

Every user-visible work string is looked up from a state key:

- `STEP_LABELS[step.id]` → the three step names (`Indexing local records`,
  `Matching records to candidates`, `Verifying matched entries`).
- `STATUS_LABELS[step.status]` → `Pending`, `Working now`, `Complete`,
  `Cancelled — discarded`.
- `step.completed + ' / ' + step.workUnits` → per-step item counts.
- `totalCompleted() + ' / ' + TOTAL_UNITS` → the `<progress>` value and its text.
- `state.startedAt` / `state.finishedAt` → elapsed wall clock.

No label is hard-coded into the rendered DOM: each `<span>` is populated from
these tables by `render()`. There is no "almost done" string and no endowed or
phantom step.

## Cancel

The Cancel button is a native `<button>` (Enter/Space when focused) and Escape
is handled globally while work runs. Cancel clears the pending timer, marks the
active step `cancelled`, zeroes every completed count and the checksum, freezes
the honest elapsed reading, and returns the queue to a clean startable state.
Nothing is persisted, so no partial result can survive a cancel. A subsequent
Start rebuilds the queue from `makeQueue()`.

## Negative control (opt-in, never default)

Open `index.html?arm=control`. The page then shows a visibly labelled
"NEGATIVE CONTROL ARM" panel whose bar advances on a timer with no work behind
it. This is the deliberately bad pattern, included to demonstrate the f17 ban.
The default `index.html` contains no timer-driven progress: the single
`setInterval` call sits inside `startControl()`, which is wired only when
`arm === 'control'`. The control arm is not offered as a feature and is not a
placebo button in the default arm.

## Finding-ID map (pre-existing certified rows; no new research)

| ID | File | Certified confidence | Use here |
| --- | --- | --- | --- |
| `P19` f17 — endowed / fake progress | `psychology-research/P19-waiting-time-perception.md` | HIGH | **Hard ban**: no invented progress or phantom steps; timer-driven bar confined to the labelled negative control only. |
| `P19` f13 — preference vs perceived duration diverge | same file | HIGH | Information-rich feedback is shown even though it does not claim to shorten felt duration. |
| `P19` f24 — "time flies" is a two-way inference | same file | MEDIUM | Wall-clock time is reported honestly and is never distorted to manufacture delight. |
| `P19` f7 — boredom and slowed felt time | same file | MEDIUM | Real step disclosure replaces blind waiting rather than decorating it. |
| `P15` f4 — legible state changes | `psychology-research/P15-visual-perception.md` | HIGH | Each real state transition is made visible as it occurs (caveat: lab flicker paradigms). |

## Design floor, not a claim

WCAG 2.2 AA semantics, keyboard operation and reduced motion are treated as a
**design floor only** — never as a conformance statement. The page uses a
visible banner, `main`/`h1`/`h2`, an `aria-live="polite"` status region,
`aria-current="step"`, labelled `<progress>`, visible focus rings and a
`prefers-reduced-motion` rule that removes transitions. No audit, score or
assistive-technology session was run for this artefact.

## Acceptance checks (commands + expected evidence)

```sh
cd ROOT/prototypes/honest-wait

# 1. literal banner (em dash U+2014) present in rendered DOM and README
grep -n 'UNVALIDATED PROTOTYPE — NOT A CLAIM' index.html README.md

# 2. every timer-driven progress driver is confined to the control arm
grep -n -B4 -A4 'setInterval' app.js

# 3. no un-negated fake-progress string in the default arm
grep -n -iE 'almost done|endowed|fake progress' index.html app.js

# 4. no external URL / analytics / claim string
grep -rniE 'https?://|analytics|wow|100×' . || echo 'no match'

# 5. syntax check (structural, not a browser run)
node --check app.js && echo 'node --check: 0'
```

Structural mapping (2–3) and the local state-machine check are evidence for
this packet; **no browser measurement, timing figure or participant result is
produced**. Runtime rendering is not claimed as proven here.

Per `CONSTRUCTION-PLAN.md` §3.6 the raw output of these checks is pasted into
`VAULT/30-EVIDENCE/reviews/handoffs/C-02-handoff.md`, then reviewed; an AI
supervisor/reviewer verdict is advisory only and never an approval.

<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
