<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Contributing to HUMANUXUI

Thanks for wanting to help. This project is documentation-and-evidence first; the rules below protect provenance so that a contribution can be trusted later. Read the [authority rule](#1-authority-rule) before you build anything.

## 1. Authority rule

Before building, read `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 **only**. Do not treat `fs-*.md` as instructions: **the ADR is the sole build plan and `fs-*.md` are evidence**. Amendments follow the ADR's five-step amendment procedure; version-only snapshot skew is not evidence of change in kind. All 22 conflicts are closed — do not reopen them.

## 2. Developer Certificate of Origin 1.1

By making a contribution, you certify the following (Developer Certificate of Origin, Version 1.1, https://developercertificate.org/):

```text
Developer's Certificate of Origin 1.1

By making a contribution to this project, I certify that:

(a) The contribution was created in whole or in part by me and I have the
    right to submit it under the open source license indicated in the file; or

(b) The contribution is based upon previous work that, to the best of my
    knowledge, is covered under an appropriate open source license and I
    have the right under that license to submit that work with modifications,
    whether created in whole or in part by me, under the same open source
    license (unless I am permitted to submit under a different license), as
    indicated in the file; or

(c) The contribution was provided directly to me by some other person who
    certified (a), (b) or (c) and I have not modified it.

(d) I understand and agree that this project and the contribution are public
    and that a record of the contribution (including all personal information
    I submit with it, including my sign-off) is maintained indefinitely and
    may be redistributed consistent with this project or the open source
    license(s) involved.
```

**Every commit MUST carry `Signed-off-by: Real Name <email>` (`git commit -s`). No CLA will be required or accepted.** There is no copyright assignment. AI review is advisory and is never an approval.

## 3. Review and approvals

Every change requires:

- **at least two approvals** from human reviewers; and
- the **approver of the most recent push must be different from the pusher** — self-approval of your own latest push does not count.

Reviewers must not be the author of what they audit. A check that cannot be run is reported as `NOT PROVEN`, never as `PASS`; "correction applied" is not proof — the file is reopened and the source re-resolved.

## 4. Immutability rule for Stage 0

Do not rewrite, add frontmatter to, rename or normalise any of the **78 corpus files** (`research/`, `psychology-research/`, `future-stack/`, `HUMANUXUI Vision.md`, `HUMANUXUI Vision.docx`) in the bootstrap commit. Do not apply SPDX tags to them there either. Filename normalisation, master-table regeneration and REUSE tagging are follow-up commits, each with its own verification and checksum proof.

## 5. Banned classes (ADR §D4)

| Do not introduce | Why |
| --- | --- |
| CLA or copyright assignment | DCO 1.1 preserves contributor rights; a CLA is banned |
| `CC BY-SA` on code, SSPL/Elastic/BUSL, AGPL-by-default | Licence-class breach; code is `Apache-2.0 OR MIT` |
| Vercel Hobby, GA4, adtech, session replay, keypress logging, cookie walls | Anti-surveillance, human-first principle |
| Hosted AI as primary inference, autonomous write-access agents, manuscript egress to third-party copilots | Local control and reversibility |
| Proprietary docs/search/analytics SaaS as the only path | Open source at every layer |
| `llms.txt` treated as a standard | It is an informal proposal, watched only |
| Self-certification, or "HTTP 200 means true" | Evidence over assertion; independent re-auditor required |

If a requested tool or dependency falls in a banned class, stop and ask rather than adopting it.

## 6. Evidence over assertion

Publish a score with **date and sample size**, plus the note that unsampled rows were not re-audited. Use negative controls; a gate without one is theatre. An independent re-auditor who is not the author performs the verification.

## 7. Setup pointer

Stage-1 tooling (`just`, `mise`, REUSE CLI 6.3.0) is **future**, not a prerequisite for contributing documentation today. No framework, site generator, backend, database, CI workflow, lockfile or analytics exists at Stage 0. No repository or code exists yet at the time of writing.
