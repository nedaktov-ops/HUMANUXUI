<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# C-01 handoff — calm completion prototype (evidence-chain closer)

> **Agent ID:** C-01 (*Calm-ending craftsperson*). **Packet:** P1 calm completion.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT C-F1 (evidence-chain closer) — closes reviewer defect D1.
> **Provenance of the output below:** the raw commands were **re-run read-only on the host on 2026-11-29 by the recorder**, from the on-disk artefacts. They are not a claim that the original code agent ran them at build time, and no human signature or supervisor approval is implied. `ROOT=/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** `PROVEN — implementation only`. **Cost: 0. Trade-off: read-only structural checks re-run at zero cost, no remuneration offered, no credential touched, no measurement run.**
> **Gate truth (explicit):** **GATE-1 NOT GREEN / GATE-2 blocked (0/6) / NOT A VALIDITY CLAIM.** This handoff closes an evidence-persistence defect; it does not certify the packet, run a gate or make any claim about human validity.

---

## 1. Exact deliverables (per `CONSTRUCTION-PLAN.md` §2, C-01)

`ROOT/prototypes/calm-completion/index.html` · `styles.css` · `app.js` · `README.md` — a local save verified by read-back before any "done" state; ≤3 factual statements; explicit user-chosen stop; focus to completion heading; ARIA live region; labelled negative-control arm behind `?arm=control`, never the default.

## 2. Acceptance commands (as specified in `CONSTRUCTION-PLAN.md` §2 / packet README)

- `node --check prototypes/calm-completion/app.js`
- literal banner grep over rendered DOM and README
- `grep -n 'prefers-reduced-motion' prototypes/calm-completion/styles.css`
- `grep -nE 'verifiedSave|showDone|readFromStore|arm=control|NEGATIVE' ...app.js`
- external URL / analytics / claim-string greps over `prototypes/`

## 3. Raw output as observed (verbatim re-run)

```
### C-01/C-02/C-03 node --check
--- prototypes/calm-completion/app.js ---
EXIT=0
--- prototypes/honest-wait/app.js ---
EXIT=0
--- prototypes/consent-symmetry/app.js ---
EXIT=0

### banner literal (U+2014 em dash) in rendered DOM + README + index
prototypes/calm-completion/index.html: 1
prototypes/honest-wait/index.html: 1
prototypes/consent-symmetry/index.html: 1
prototypes/calm-completion/README.md: 1
prototypes/honest-wait/README.md: 2
prototypes/consent-symmetry/README.md: 2
prototypes/index.md: 1

### C-01 reduced-motion
146:@media (prefers-reduced-motion: reduce) {
EXIT=0

### C-01 verifiedSave / showDone / control arm
prototypes/calm-completion/app.js:26:     the false-done arm is opt-in through ?arm=control and never otherwise. */
prototypes/calm-completion/app.js:30:    armLabel.textContent = 'NEGATIVE CONTROL ARM — “done” is shown before the save is written or checked. This is never the default.';
prototypes/calm-completion/app.js:44:  function readFromStore() {
prototypes/calm-completion/app.js:54:  function verifiedSave(value) {
prototypes/calm-completion/app.js:58:    return readFromStore() === value;
prototypes/calm-completion/app.js:61:  function showDone(value, early) {
prototypes/calm-completion/app.js:89:      showDone(value, true);
prototypes/calm-completion/app.js:97:    if (!verifiedSave(value)) {
prototypes/calm-completion/app.js:101:    showDone(value, false);
prototypes/calm-completion/README.md:41:Open the page with the query string `?arm=control`. The control arm names itself visibly on screen with a dashed label: "done" is shown before the note is written or read back, and the write is deferred afterwards. It is reachable only through that explicit parameter; without it the verified arm runs, where the done state is unreachable until the read-back matches.

### URL/analytics grep over prototypes/ (C-01-relevant hits shown; all negations)
prototypes/calm-completion/README.md:35:- **Cost: 0** — no paid service, no framework, no external asset, no network call, no third-party script, no telemetry.
PIPE_EXIT=0

### claim-string grep over prototypes/ (C-01-relevant hits shown; all negations)
prototypes/calm-completion/index.html:8:  <title>Calm completion — unvalidated prototype</title>
prototypes/calm-completion/index.html:14:  <p class="banner" role="note">UNVALIDATED PROTOTYPE — NOT A CLAIM</p>
prototypes/calm-completion/README.md:6:> **UNVALIDATED PROTOTYPE — NOT A CLAIM**
prototypes/calm-completion/README.md:21:These rows are cited from the certified corpus via preregistration P1 §2. Confidence is reproduced as labelled in the source and is not upgraded here. No new research is added.
PIPE_EXIT=0
```

## 4. Recorder note

All greps are negations or structural source facts. No rendering claim, no measured outcome, no gate pass. `n ≥ 24` pairs and `5` think-alouds remain `NOT RUN`.
