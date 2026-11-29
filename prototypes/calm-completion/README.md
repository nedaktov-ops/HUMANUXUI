<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Calm completion — guardrail-only prototype (P1)

> **UNVALIDATED PROTOTYPE — NOT A CLAIM**

**Cost: 0**
**Status:** planning artefact only. **no measured outcome** is reported here. n ≥ 24 counterbalanced pairs and 5 think-aloud sessions are **NOT RUN**. No ship claim is made.

## What this is

The smallest runnable single-page demonstration of one rule: a "done" state is not shown until a local save has been written and then read back and matched. Four static files, no build step. Open `index.html` from the local filesystem.

The ending is a quiet heading with at most three factual statements — what changed, what is saved, what you may do next — and one user-chosen stop control. There is no reward state, no next-task prompt in the primary position, no automatic redirect, and no timed animation. A single polite live region carries every state announcement; focus moves to the completion heading when it appears. Keyboard completion uses only native form controls. Movement is suppressed by a `prefers-reduced-motion` block.

The only non-default claim-bearing token in this folder is the negated banner word above; the page makes no claim of measured effect, of polish treated as evidence, or of suiting every user.

## Finding-ID map (cited, not re-tested)

These rows are cited from the certified corpus via preregistration P1 §2. Confidence is reproduced as labelled in the source and is not upgraded here. No new research is added.

| Finding ID | Name | Source confidence | Role in this prototype |
| --- | --- | --- | --- |
| `P03` f22 | Peak-end rule / duration neglect | HIGH | Motivates a clean, non-pressured final moment. Caveat from source: retrospective memory, not moment-to-moment welfare. |
| `P19` f6 | Duration neglect | MEDIUM | Remembered quality is not the mean of each second. |
| `P24` f5 | Story schema / explicit "done" | HIGH | A legible resolution for the flow. Source limit: simple stories, not software. |
| `P21` f7 | Recovery Experience Questionnaire | HIGH | Supports a "done" state as a recovery state; source is self-report, not physiological recovery. |
| `P18` f5 | Post-error slowing / do not rush recovery | HIGH | Guardrail against pressure at the completion boundary. |

Source: `invention/preregistrations/calm-completion.md` §1, §4, §8, §9, §12.

## Cost / Trade-off

- **Cost: 0** — no paid service, no framework, no external asset, no network call, no third-party script, no telemetry.
- **Trade-off:** a synchronous `localStorage` write-and-read-back is a deliberately weak verification signal. It proves the value survived one round trip in one browser, nothing more. It does not stand in for a durable server write, and it is unavailable where browser storage is blocked — in that case the page reports that nothing was confirmed and shows no done state.
- **Trade-off:** the quiet ending forgoes any engagement or continuation hook; that is the point, not an omission.

## Negative control (opt-in, never the default)

Open the page with the query string `?arm=control`. The control arm names itself visibly on screen with a dashed label: "done" is shown before the note is written or read back, and the write is deferred afterwards. It is reachable only through that explicit parameter; without it the verified arm runs, where the done state is unreachable until the read-back matches.

The control arm exists so a false-done audit can detect a completion that precedes the work. If it is not detected, the instrument is invalid and no result is published. A false done in the default arm is an instant kill condition (preregistration §9).

## Checks performed by the author

Structural render/lint of the HTML, presence of the literal banner, absence of external link strings, and confirmation that the control arm is non-default are recorded in the handoff note for this packet. These are structural checks only. They are **not** a user study and do not establish any experience or memory effect.

No measurement, score, sample result, or claim of measured validity is contained in this folder.
