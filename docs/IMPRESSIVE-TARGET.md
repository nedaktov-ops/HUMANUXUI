<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-STRATEGIST-A3-IMPRESSIVE-TARGET-20261129 -->

# IMPRESSIVE-TARGET — what "impressive" is allowed to mean here

> **STATUS: TARGET, NOT RESULT.** Nothing on this page has been achieved, measured or
> signed off. It defines what would count. The current state is recorded in section
> (e). No gate is green by this document.

The founder's vision (`HUMANUXUI Vision.md` line 16) asks for results that make a
person say "holy shit this is impressive", that make the impossible feel magical,
and that improve what was done well by 100x — while designing for humans first and
never repeating what was done badly. The research is blunt about where the project
currently falls short: it is strong on "what not to do" and almost empty on the
generative "wow" layer (`psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §8.1, §10.1;
`future-stack/STACK-DECISION-REPORT.md` §7.2). So "impressive" is defined here as
**a trust spectacle, not a polish spectacle**: the astonishing thing is that the
product shows a stranger, in a few seconds and without asking for anything, that
it did exactly what it said and can put things back.

## The one-sentence target

**A person opens one local page, types a note and presses the single "Save and show proof" button, and immediately sees a stamped "done" card that quotes the exact note, names the five findings behind the behaviour, and says "saved and read back on this device — no account, no network, no tracking"; pressing the single "Undo" button once puts the previous note back and shows "restored and read back — exact match", all from one `engine/js/hux.js` import.**

That sentence is the acceptance target. Sections (a)–(c) unpack it; section (d)
says why each part is there; section (e) says what is missing today; section (f)
says what to code next.

### What we are deliberately NOT chasing

A strategy is a choice about what not to do. To make "impressive" testable we are
deprioritising, for this target:

- 3D/WebXR scenes, shaders, particle effects and cinematic motion — the stack
  report explicitly classes these as infrastructure or off-vision for now.
- Streaks, points, badges, confetti, engagement KPIs and time-on-site — banned by
  psychology playbook §9 B (`P23` f6–f11, `P19` f17, `P04` f25).
- A hosted preview, analytics, session replay, sign-up funnel or AI-data pipeline
  — the exact internet behaviour the vision rejects.
- Any claim that this is "validated", "accessible", "100x", "unseen-before" or
  "wow". Those require measured human outcomes under a green GATE-1, the relevant
  GATE-2 check and a named non-author sign-off (`MOONSHOT-STATUS.md` §2, §4).

Trade-off accepted: the surface will look plainer than a marketing demo. In
exchange, every claim it makes can be checked on the screen and in a test.

## (a) The exact user action

1. Open `labs/interaction-lab/impressive.html` locally — double-click it, or serve
   the repository folder with `python3 -m http.server 8000` and open
   `localhost:8000/labs/interaction-lab/impressive.html`.
2. In the one text box, type one sentence. No name, email, password, cookie banner
   or consent wall is present.
3. Press the one primary button labelled **Save and show proof**.
4. To reverse it, press the one button labelled **Undo**. Nothing else is required;
   there is no "next step" prompt.

## (b) The exact result they can see

After step 3, without a page reload and without watching a spinner fill by time:

1. A calm card with the heading **Done — verified**, with no animation loop, no
   reward state and no navigation away.
2. At most three factual lines: the exact text that was saved, the words **saved and
   read back on this device**, and **no account · no network · no tracking**.
3. A short evidence block naming the five findings listed in section (d), each with
   its canon ID, its stated confidence label and the fixed engine stamp
   `NOT PROVEN — advisory, not a validated outcome`. The stamp is deliberately
   visible: the proof is about what the software did, not about a human effect.
4. The **Undo** button beside them. If the save cannot be confirmed by read-back,
   no "Done" card appears at all; the message names the changeable condition
   (for example, "the local store refused the write") and keeps the typed text.

After step 4:

5. The text box shows the previous text again, and the status line reads
   **restored and read back — exact match** (or plainly says the restore could not
   be confirmed). The saved state, not just the visible label, has changed back.

## (c) What must be true underneath

Each row is checkable; none is satisfied by prose alone.

| # | Requirement | What "true" means in this repository |
| --- | --- | --- |
| 1 | **No account** | No identity field, session, login call, token or user identifier anywhere in the new surface or its import path. |
| 2 | **No network** | Importing the page and running the flow issues zero `fetch`, `XMLHttpRequest`, `WebSocket`, `sendBeacon` or external URL request. The only file reads are local module imports. |
| 3 | **No tracking** | No analytics, no cookies, no fingerprinting, no event emission to a collector, no egress adapter. The privacy checker's own finding set on the real tree (`evidence/privacy-check.json`) is advisory and includes detection vocabulary in unrelated scripts; the new surface itself must be clean by source assertion. |
| 4 | **Visible evidence** | The card renders a record produced by the runtime: the five canon finding IDs with their confidence labels, what was actually written and read back, the backend used, and the fixed engine `STAMP`. No hand-written "we did it" copy substitutes for that record. |
| 5 | **One-click undo** | One button calls a real local undo that restores the previous value, then reads it back and compares exact bytes. The current advisory `undo.run()` that only returns `inputRestored` is not enough. |
| 6 | **One import** | The page has exactly one JavaScript import: `bootHux` (and `STAMP`) from `engine/js/hux.js`. No second bundle, no framework, no install step, no CDN. Every behaviour is mounted from `data-hux-*` hosts. |

## (d) The five named psychological findings that justify the parts

These are certified findings from `canon/data/findings.jsonl` and
`psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §6/§7/§9, with confidence copied
as labelled. They justify the design of the target; they are **not** evidence that
the target works on humans.

| # | Named finding | Canon ID / confidence | What it licenses here |
| --- | --- | --- | --- |
| **F1** | **Peak-end rule / duration neglect** — the worst moment and the final moment dominate remembered quality | `P03-F22` HIGH; `P19-F06` MEDIUM (caveat: retrospective memory, not moment-to-moment welfare) | End on an unmistakable, quiet **Done — verified** card; no sharp negative peak, no hook after the ending. |
| **F2** | **Feedback Intervention Theory (FIT)** — about a third of feedback interventions reduced performance when attention went to the self | `P18-F06` HIGH; wise feedback `P18-F14` HIGH (caveat on transfer context) | On failure, name the changeable condition, keep the text, offer one real next action and a working undo; never "You failed". |
| **F3** | **Affect heuristic** — a delightful interface makes risk look lower | `P17-F07` HIGH | State "no account, no network, no tracking" and show the evidence *while* the result is visible, before liking the design can hide the risk. |
| **F4** | **Dark patterns at scale** — manipulation is industrialised; the equal-prominence consent rule follows from the same register | `P07-F20` HIGH; taxonomy `P07-F19` HIGH; consent `P07-F22` HIGH (legal guidance, jurisdiction-specific), `P17-F13` HIGH (single-site field experiment) | No account wall, no pre-ticked purpose, no "by continuing you agree", no fake progress, no manufactured social proof, no sunk-cost copy at undo. |
| **F5** | **Expertise reversal effect** — guidance that helps a novice can harm a more experienced person | `P09-F11` HIGH; fade `P09-F14` MEDIUM (crossover point must be measured, not assumed) | One import serves all depths; a user-controlled depth dial and fading annotations instead of a forced tutorial or a second "advanced" product. |

Mapping of the six parts of the target to the five findings:

| Target part | Justified by |
| --- | --- |
| Exact user action (one button, no wizard) | **F5** (no forced tutorial) + **F4** (no obstruction) |
| Exact visible result (calm, factual ending) | **F1** |
| No account / no tracking | **F4** + **F3** (disclosure before affection suppresses risk) |
| Visible evidence on the card | **F3** + **F2** (task-focused, checkable feedback) |
| One-click undo | **F2** |
| Works from a single import | **F5** (one entry point with user-controlled depth). This is also an engineering constraint from the vision's "out-of-the-box" demand, not a psychological effect. |

Honest limit: the psychology report names aesthetics/beauty and design-for-joy as
**HIGH-priority unmet gaps** (§10.1 #1–2). F1–F5 explain why the target is built
this way; none of them proves it will feel impressive. That is precisely what has
to be measured later, not asserted now.

## (e) The gap — what exists versus the target

Counted from the tree on 2026-11-29, not remembered:

1. **The named single-import surface now exists — as code.** `labs/interaction-lab/impressive.html`
   is the §(f) Task 3 page: exactly one module import, `{ bootHux, STAMP }` from
   `../../engine/js/hux.js`, and one declared `data-hux="job"` host whose evidence
   region is mounted by the runtime adapter. It provides one notes textarea, one
   **Save and show proof** button, one **Undo** button and a visible
   `UNVALIDATED — NOT A CLAIM` banner. `labs/interaction-lab/tests/impressive-target.test.mjs`
   proves the single-import, declared-host, no-network and no-reimplemented-logic
   assertions. The pre-existing `index.html` / `lab.js` inspection surface is
   unchanged. This closes the *named acceptance path* at the code level only.
2. **Undo is advisory today.** `engine/js/primitives/recovery-guarantee.js` defines
   `undo.run()` as `() => ({ undone: true, inputRestored: input, stamp: STAMP })`:
   it returns the input but never writes it back. `engine/js/adapters/dom.js`
   `mountRecoveryGuarantee()` only updates a status line when that button is
   pressed. `engine/js/adapters/storage.js` exposes `write`, `readBack`, `clear` —
   no snapshot or undo. That standalone primitive still offers no one-click restore;
   the composed job's undo is real only because `oneJob` writes `previous` back
   through the caller-injected adapter and verifies the read-back.
3. **Evidence is on the composed result card — at code level.** `mountOneJob` in
   `engine/js/adapters/dom.js` renders the five canon finding IDs, their confidence
   labels, the written/read-back record and the fixed `STAMP` together on one card,
   and `impressive.html` shows that card from its single `data-hux="job"` host. This
   is a rendered software record: it proves what the device did, not that any human
   found it impressive or trustworthy.
4. **No validated outcome, by construction.** All five pattern contracts
   (`invention/patterns/p1…p5.md` §5) have empty measurement fields; P4 and P5 have
   no preregistration at all. `MOONSHOT-STATUS.md` §2 records 0/5 real sessions
   (`NOT RUN`), no baseline/after value, `claim-gate` refusing everything with exit
   2, GATE-1 **NOT GREEN**, GATE-2 blocked (0/6), and "no novelty / impressiveness
   finding".
5. **The vision's sharpest gap is still open.** `STACK-DECISION-REPORT.md` §7.2:
   "the generative / 'wow' layer is almost entirely unmet"; no research file
   proposes a single unseen-before interaction concept. The stack is "safe and
   durable, not yet 'holy shit this is impressive'".
6. **Privacy is not yet proven for a composed flow.** `scripts/hux_privacy.py` on
   the real tree currently reports `HITS_PRESENT`, exit 1, because unrelated
   checker scripts contain detection vocabulary; this is advisory, not a gate. The
   new surface needs its own source assertions rather than inheriting that verdict.

7. **No human outcome is claimed.** `impressive.html` and its test are code-level
   artefacts only. Under the permanent **NO-HUMAN-EVIDENCE** limitation
   (`HUMANUXUI Vault/40-OPERATIONS/GATE-STATUS.md` §14.2(b)/§14.3) there is no
   participant, no session, no measurement, no accessibility conformance result and
   no "wow"/"impressive"/100× finding. Nothing here advances a gate or certifies a
   human effect.

So: the §(f) Task 3 acceptance path now exists as code — section (c) row 6 (one
import) is met by `impressive.html` at source level — but the target's human
outcome remains **NOT PROVEN**. The surface is implemented; that is not a status,
a validation or a claim.

## (f) Next three code tasks to close the gap

Order matters: compose the primitive, make undo real, then expose and attack the
surface. All three are implementation tasks. Their acceptance commands prove code
behaviour only — **they do not prove a user outcome or green any gate**.

### Task 1 — Compose the single job in the one-import barrel

**Files**

- new `engine/js/primitives/one-job.js` — pure composition: take injected
  `write`/`readBack` and `storage`, count honest work units from real steps, permit
  a `done` state only when read-back matches exact bytes, and return an evidence
  record `{ verdict, backend, findingIds, confidences, stamp }` plus a `stop()`
  that requires nothing further. No clock, network, DOM or module-level state.
- edit `engine/js/index.js` — export `oneJob` from the same barrel (still 18
  default arms, controls still names-only in `CONTROL_ARMS`).
- edit `engine/js/adapters/dom.js` — add `mountOneJob()` that renders the ending via
  `textContent`, an `aria-live` status region, the stamp and the evidence block;
  never reimplement primitive logic.
- edit `engine/js/runtime.js` — add `job` to `BEHAVIOURS` and `DEFAULT_MOUNTS`.
- new `engine/tests/js/one-job.test.mjs` — default arm: false done on failed
  write / read-back mismatch; no extra required step; evidence record exact;
  negative `optimistic-done` and `timer-driven` arms detected; import-safe.

**Acceptance commands**

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
node --test engine/tests/js/one-job.test.mjs
node --test engine/tests/js/*.test.mjs
```

Expected: exit 0 on both; the second command prints the existing 114 tests plus the
new ones, with 0 failures and no control arm exported from the barrel.

### Task 2 — Make one-click undo restore real local state

**Files**

- edit `engine/js/adapters/storage.js` — add `snapshot(key)`, `undo(key)` and
  `undoReport()` to the frozen handle returned by `createStorage()`. `undo()` must
  restore the previous value through the same backend, read it back, compare exact
  bytes and return `{ undone, restored, exact, backend, stamp }`; fail closed when
  no snapshot exists. No remote transport, no clock, no identifier.
- edit `engine/js/primitives/recovery-guarantee.js` — accept an injected
  `undoStorage` adapter; when present, the `undo` action's `run()` calls it and
  exposes the real result; when absent, keep the pure advisory result but mark it
  `reversible: 'advisory'` so the UI cannot imply a real restore.
- edit `engine/js/adapters/dom.js` — `mountRecoveryGuarantee()` passes the injected
  undo adapter into the primitive and writes `data-undo-exact` on the button's
  status region from the real result.
- edit `engine/tests/js/storage.test.mjs` and
  `engine/tests/js/recovery-guarantee.test.mjs` — exact restore, no-snapshot
  refusal, memory/localStorage backends, and control arm still non-reversible.

**Acceptance commands**

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
node --test engine/tests/js/storage.test.mjs engine/tests/js/recovery-guarantee.test.mjs
node --test engine/tests/js/*.test.mjs
```

Expected: exit 0; a test prints an undo round-trip where the restored value equals
the pre-save value byte-for-byte, and the `person-blame` control never gains a
working undo.

### Task 3 — Expose the target surface and attack it adversarially

**Files**

- new `labs/interaction-lab/impressive.html` — one static host with one text box,
  one `Save and show proof` button, one `Undo` button, one
  `<div data-hux="job">`, a local `tokens.css` link, and exactly one module import:
  `import { bootHux } from '../../engine/js/hux.js'; bootHux();`. No external URL,
  no account field, no analytics.
- new `labs/interaction-lab/tests/impressive-target.test.mjs` — fake-DOM and source
  assertions for all six rows of section (c): exactly one JS import; no
  `fetch`/`XMLHttpRequest`/`WebSocket`/`sendBeacon`/analytics token in the page or
  its mount path; the exact action from (a) produces the exact visible strings from
  (b); the evidence block carries the five canon IDs and their confidence labels;
  one Undo click restores the exact previous value; and the `optimistic-done`,
  `timer-driven` and fake-undo controls are each detected as bad.
- edit `labs/interaction-lab/README.md` — document the new page as an additional
  inspection surface with the unchanged `NOT PROVEN — advisory, not a validated
  outcome` label. Do not add a nav entry, gate target or site claim.

**Acceptance commands**

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
node --test labs/interaction-lab/tests/impressive-target.test.mjs
node --test labs/interaction-lab/tests/*.test.mjs
node --test engine/tests/js/*.test.mjs
```

Expected: exit 0 on all three; the first test prints the exact user-visible
strings and the five finding IDs from the rendered fake DOM, with 0 failures. A
failure in any negative-control case invalidates the surface rather than lowering
the target.

## Assumptions that would falsify this target

1. *A verifiable, reversible result feels more impressive than spectacle.* If real
   sessions show people do not notice or value the proof, the target is wrong and
   must be rewritten — not relabelled as achieved. Test needs five consented
   sessions S1–S5, currently `NOT RUN` (`MOONSHOT-STATUS.md` §3, O-01).
2. *A local read-back is enough to feel reliable.* If users distrust a write that
   only survives in one browser, the fix is a stronger durable write, not a claim
   that the current one is "verified enough".
3. *One import can carry the whole job without side effects.* If importing
   `engine/js/hux.js` ever touches DOM, network, clock or analytics at import time,
   requirement 6 fails and task 1 is not done.

## Honesty statement

This document defines a target and three code tasks. It claims no outcome, no
effect size, no participant, no sign-off, no gate advance and no "wow", "100x",
"unseen-before", "validated" or "accessible" result. After tasks 1–3, the honest
statement would still be: **the target surface is implemented, the human outcome
is NOT PROVEN**. Only a real measurement under a green GATE-1, the applicable
GATE-2 check and a named non-author human sign-off could change that.

Trace: HUX-STRATEGIST-A3-IMPRESSIVE-TARGET-20261129 · TARGET, NOT A CLAIM.
