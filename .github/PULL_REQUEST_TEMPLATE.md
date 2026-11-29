<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

<!--
HUMANUXUI pull request template. Plain Markdown; portable to any forge.
Authority: CONTRIBUTING.md, docs/reviews/independence-policy.md, GOVERNANCE.md.
Fill every field. A field you cannot complete is NOT PROVEN - say so; do not
invent a source, a licence, a reviewer or a result. Templates prompt; they do
not enforce. AI output is advisory and is never an approval.
Required evidence fields include: human problem, source link, before/after,
asset licence, and what would break this.
-->

## 1. Evidence checklist

- [ ] **Human problem addressed** — which real person, which task, which harm is reduced? (No abstract "improves UX" claims.)
- [ ] **Evidence / source link** — canonical URL or file path; for a citation, include identifier, title, authors and year. A link that merely resolves is not verification.
- [ ] **Before / after** — screenshots or file diff, with the file path of the changed evidence.
- [ ] **Asset licence** — SPDX identifier for every new asset (`CC-BY-SA-4.0` prose, `Apache-2.0 OR MIT` code, `CC0-1.0` metadata). Write `NOASSERTION` if unknown; never infer, never invent a holder.
- [ ] **What would break this** — name the assumption, the watch signal, and what would make this change wrong or off-vision.
- [ ] **Human-outcome tag** — one of `calm`, `dignity`, `local control`, `reversibility`, `no surveillance`.
- [ ] **Confidence** — `HIGH | MEDIUM | LOW`, with date and sample size for any score.
- [ ] **Rubric counts** — `PASS=… WEAK=… FAIL=…` per changed file; score `(PASS + 0.5×WEAK)/total = …`. State that unsampled rows were not re-audited.
- [ ] **DCO 1.1** — every commit carries `Signed-off-by: Real Name <email>` (`git commit -s`). No CLA, no copyright assignment.
- [ ] **Banned classes** — no CLA, `CC BY-SA` on code, SSPL/Elastic/BUSL, AGPL-by-default, analytics/tracking, hosted AI as primary inference, or manuscript egress to a third-party copilot. `ASVS L1` review performed where the change touches a UI path.

## 2. Independence and approvals (read before requesting review)

The author **never approves** this PR. AI review is **advisory only** and never counts toward the two required approvals.

- Required: **two human approvals** from reviewers who are not the author.
- The **approver of the most recent reviewable push must be different from the pusher**; a fix must be approved by someone else. Stale approvals are dismissed on new commits.
- Admin bypass and auto-merge are blocked. "Correction applied" is not proof — reopen the file and re-resolve the source.
- A check that cannot run is `NOT PROVEN`, never `PASS`.

- [ ] I have not approved my own change and will not self-approve a later push.
- [ ] I requested review from an independent reviewer (role code `@HUMANUXUI/re-auditors`), not from myself.

## 3. Named reviewers (role slots — no person is invented)

- **Independent Auditor (IA):** `[NAMED HUMAN - to be confirmed]` — role assigned; the owner names the human and accepts the independence caveat at sign-off.
- **Re-auditor (not the author):** `[NAMED HUMAN - to be confirmed]`
- **Approvals:** `[NAMED HUMAN - to be confirmed]` × 2, distinct from the author and from the pusher of the latest push.

> Replace each placeholder only with an owner-confirmed, non-author human. An agent must never fill a slot or sign on a human's behalf. See `docs/reviews/independence-policy.md`.

## 4. Verification evidence (paste raw output; never assert)

```
command:
output:
exit code:
```

List the exact commands run (for example `python3 scripts/controls.py`, `bats tests/verify_meta.bats`, `python3 tools/fixtures/licensing/check_licence_fields.py`) and paste the raw output. This PR does not claim a gate is green.
