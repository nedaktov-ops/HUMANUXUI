<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **UNVALIDATED PROTOTYPE — NOT A CLAIM**

> **NO MEASUREMENT — NOT PROVEN.** This is a protocol scaffold: a promise to test, never the test itself. No assistive technology has been installed or run, no session has happened, and no result is recorded here.

**Cost: 0** · **Status:** documentation and blank templates only. No AT execution, no install, no session, no transcript, no participant, no result, no ship claim.

# Real-AT protocol scaffold

## The one rule

> **A protocol is a promise to test, never the test itself.**

This directory holds the *plan* for a future real-assistive-technology (AT) study. It does not hold the study. Every result field is blank or marked `NOT RUN`. Nothing here may be read as a measurement, a conformance result, or evidence that anyone used the site with a screen reader.

## What is here

| File | What it is | Run state |
| --- | --- | --- |
| `README.md` | This orientation note | Documentation only — NOT RUN |
| `protocol.md` | The fixed protocol to follow *if and when* real sessions are actually scheduled | Promise only — NOT RUN |
| `session-log-template.md` | A **blank** log/transcript template; every field empty or `NOT RUN` | Blank template — NOT RUN |
| `guidepup-runbook.md` | Describes Guidepup commands; executes none | Description only — NOT RUN |

## What is deliberately not here

- No AT session, transcript, rating, or participant record (names or session outcomes).
- No "validated with AT" claim and no "WCAG AA achieved" badge — neither may be issued from automation or from this scaffold.
- No "human first" completion claim — that cannot be made until real AT users confirm it.
- No axe-core / pa11y-ci result relabelled as real-AT detection. Automated checks are necessary but insufficient; they are not a substitute for AT users.
- No `npm install`, no `node_modules`, no `package-lock`, no lockfile, no installed driver. Guidepup is named as a free, open-source tool only; it is not provisioned here.
- No payment, remuneration, gift card or voucher. Reciprocity is acknowledgement or skill exchange only.
- No claim that the site is accessible, publishable as a resource, or measured in any way.

## Five volunteer seats (roles only — never people)

The study uses five unpaid volunteer seats. Seats are recorded by session ID and role only; no seat is filled by an author of the corpus or of this protocol, and no participant name is stored. An unfilled seat is logged `NOT RUN` / "untested with AT" — never replaced by an assumption.

| Seat | Role (from `docs/user-test/volunteer-call.md`) |
| --- | --- |
| S1 | A working product/UX designer who occasionally reads documentation |
| S2 | A developer new to this repository — an outsider, not an author |
| S3 | A daily AT user (NVDA, VoiceOver or Orca), also a volunteer co-researcher |
| S4 | Someone on a constrained device or low bandwidth |
| S5 | A neurodivergent person with lived experience, also a volunteer co-researcher |

For this AT protocol, any seat taken as an AT co-designer must be a person who uses their AT daily (G4 brief §4). Consent and attribution choices (named / session ID / uncredited) are recorded per `docs/user-test/consent.md`; verbatim quotes are published only with permission.

## Concepts the protocol defines but does not measure

These are specified as targets with success criteria in `protocol.md`. None has been observed. All are `NOT RUN`:

- Task success: unaided AT completion vs mouse baseline (target gap ≤5 pp, time ratio ≤1.5×).
- Calm and dignity items (target: ≥4 of 5 rate dignity ≥6 of 7).
- Paired observations (target n ≥ 24) and five think-alouds — all `NOT RUN`.
- A negative control (keyboard trap / silent live region) that the measures must flag.
- A dignity-violation stop condition that halts a pattern immediately as a severity-1 defect.

## Confirmation and traceability rules (for a future run)

- **Two-reviewer confirmation:** before any result is published, two reviewers must confirm it, at least one independent of the author; verdict CONFIRMED / NEEDS WORK. No self-certification. Approval requires ≥2 approvals with the most-recent-push approver different from the pusher.
- **Issue IDs:** every observed defect or gap is tracked with a stable issue ID and recorded in the log; "no issue found" rows are also recorded.
- **Regression checks:** each issue ID carries a named regression check so a future re-run can verify the fix; an unrun check is `NOT RUN`, never `PASS`.
- **Unfilled seats / unrun checks stay `NOT RUN`.** No claim outruns the log.

## Sources

- `invention/briefs/G4-at.md` §4 (prototype scope), §5 (measurement), §6 (acceptance), §7 (kill), §9 (bans / non-goals).
- `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §10.1 gap 4 — AT/blindness/low-vision/motor "in depth" is an open, untested gap.
- `docs/user-test/{volunteer-call,consent,reciprocity}.md` — unpaid volunteer model, consent, and acknowledgement-only reciprocity.

## Final status

**NO MEASUREMENT — NOT PROVEN.** Zero of five seats run; zero sessions; zero transcripts. **Cost: 0.**
