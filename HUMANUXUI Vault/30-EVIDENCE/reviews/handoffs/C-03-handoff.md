<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# C-03 handoff — consent symmetry prototype (evidence-chain closer)

> **Agent ID:** C-03 (*Consent-symmetry auditor*). **Packet:** P3 consent symmetry.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT C-F1 (evidence-chain closer) — closes reviewer defect D1.
> **Provenance of the output below:** the raw commands were **re-run read-only on the host on 2026-11-29 by the recorder**, from the on-disk artefacts. They are not a claim that the original code agent ran them at build time, and no human signature or supervisor approval is implied. `ROOT=/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** `PROVEN — implementation only`. **Cost: 0. Trade-off: read-only structural checks re-run at zero cost, no remuneration offered, no credential touched, no measurement run.**
> **Gate truth (explicit):** **GATE-1 NOT GREEN / GATE-2 blocked (0/6) / NOT A VALIDITY CLAIM.** This handoff closes an evidence-persistence defect; it does not certify the packet, run a gate or make any claim about human validity.

---

## 1. Exact deliverables (per `CONSTRUCTION-PLAN.md` §2, C-03)

`ROOT/prototypes/consent-symmetry/index.html` · `styles.css` · `app.js` · `README.md` — value shown before the ask; accept/reject with equal prominence and equal clicks; each purpose a separate unchecked choice; real one-click withdrawal with immediate local effect; labelled accept-heavy negative-control arm behind `?arm=control`, never the default. `P07` f22 recorded as legal guidance only, not a compliance badge.

## 2. Acceptance commands (as specified in `CONSTRUCTION-PLAN.md` §2, C-03)

- `node --check prototypes/consent-symmetry/app.js`
- `grep -n 'checked' prototypes/consent-symmetry/index.html` (must be no match in default HTML)
- `grep -RniE 'by continuing you agree|pre-?checked|cookie wall' ROOT/prototypes/consent-symmetry/` (matches only inside labelled control arm or negations)
- `decision-btn` / control-arm structural greps; banner literal grep

## 3. Raw output as observed (verbatim re-run)

```
### node --check
--- prototypes/consent-symmetry/app.js ---
EXIT=0

### C-03 checked attr in default HTML
EXIT=1
(no match)

### C-03 by continuing/pre-checked/cookie wall grep
prototypes/consent-symmetry/app.js:192:  // pre-checked optional purpose and "by continuing you agree" / cookie-wall
prototypes/consent-symmetry/app.js:197:      'NEGATIVE CONTROL ARM — accept-heavy banner and a pre-checked optional purpose. ' +
prototypes/consent-symmetry/app.js:208:    copy.textContent = 'We use cookies. By continuing you agree to all purposes. ' +
prototypes/consent-symmetry/app.js:209:      'This is a cookie wall — accept to proceed.';
prototypes/consent-symmetry/app.js:215:    box.checked = true; // pre-checked optional purpose (negative control only)
prototypes/consent-symmetry/app.js:218:    boxLabel.textContent = 'Personalise content (pre-checked)';
prototypes/consent-symmetry/app.js:231:    note.textContent = 'Unequal prominence and a pre-checked box are intentional here.';
prototypes/consent-symmetry/styles.css:139:/* NEGATIVE CONTROL ARM (only when ?arm=control): accept-heavy, pre-checked
prototypes/consent-symmetry/README.md:24:No "by continuing you agree" copy, no cookie wall, no pre-ticked optional purpose in the default arm, no sunk-cost copy and no dark patterns in the default arm. No network calls, analytics, tracking, third-party assets, framework, build step or service worker.
prototypes/consent-symmetry/README.md:32:Open `index.html?arm=control` from the filesystem. This visibly labelled arm injects an accept-heavy banner, a **pre-checked** optional purpose, "by continuing you agree" / **cookie wall** copy, and unequal button prominence. It is a deliberate **dark pattern** used only so that a lint rule or reviewer can prove detection works. If a detector fails to flag this arm, the check is invalid — no P3 result may be published from it (N05 §5.3). The default URL (`index.html`) never enters this arm.
PIPE_EXIT=0

### C-03 decision-btn / control arm label
prototypes/consent-symmetry/app.js:19:  // negative control reachable only with ?arm=control (see buildControlArm).
prototypes/consent-symmetry/app.js:21:  var isControl = params.get('arm') === 'control';
prototypes/consent-symmetry/app.js:145:    if (!isControl) el.consent.hidden = false; // only ASK after value is shown
prototypes/consent-symmetry/app.js:190:  // ---- NEGATIVE CONTROL ARM (never default) ------------------------------
prototypes/consent-symmetry/app.js:197:      'NEGATIVE CONTROL ARM — accept-heavy banner and a pre-checked optional purpose. ' +
prototypes/consent-symmetry/app.js:246:  if (isControl) buildControlArm();
prototypes/consent-symmetry/index.html:58:        <button type="button" class="decision-btn" data-decision="accept">Accept selected</button>
prototypes/consent-symmetry/index.html:59:        <button type="button" class="decision-btn" data-decision="reject">Reject optional purposes</button>
prototypes/consent-symmetry/styles.css:84:.primary-action, .secondary-action, .decision-btn, .withdraw-btn {
prototypes/consent-symmetry/styles.css:99:   applied to .decision-btn. There is no accept-specific or reject-specific rule. */
prototypes/consent-symmetry/styles.css:106:.decision-btn {
prototypes/consent-symmetry/styles.css:112:.decision-btn:hover { background: var(--panel); }
prototypes/consent-symmetry/styles.css:135:.decision-btn, .primary-action, .secondary-action, .withdraw-btn {
prototypes/consent-symmetry/styles.css:139:/* NEGATIVE CONTROL ARM (only when ?arm=control): accept-heavy, pre-checked

### banner literal (U+2014 em dash)
prototypes/consent-symmetry/index.html: 1
prototypes/consent-symmetry/README.md: 2
```

## 4. Recorder note

Default HTML has **no** `checked` attribute (grep exit 1). All "by continuing / pre-checked / cookie wall" hits are inside `buildControlArm()` under `?arm=control` or explicit negations. Both decision buttons share `class="decision-btn"`; no accept/reject-specific CSS rule. No compliance badge; comprehension / opt-in metrics remain `NOT RUN`.
