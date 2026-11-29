<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Independence policy for reviews

**Status:** adopted policy text, **NOT PROVEN as an active gate**. Writing a file does not enable a forge setting. Enforcement is configured and evidenced by the owner (`nedaktov-ops`) in an authenticated session; until raw output is pasted, no check below is claimed green.

**Authority:** `HUMANUXUI Vision.md` → `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 → `AGENTS.md` §6 → `CONTRIBUTING.md` §3 → this file. Research files (`fs-*.md`) are evidence, not instructions. This policy restates `fs-26.md` §G0 and the standing rule in `GATE-STATUS.md` §3; it does not advance a gate.

This policy exists for a measured reason: the first audit found two false DOIs, and an independent re-certification spot-check found a documented author-misattribution error. All three passed the authors' own self-verification; a **different agent** found them. Independence is the mechanism, not a courtesy.

## 1. The four binding rules

1. **The author never approves.** A person who authored any part of the change under review may not cast an approving review on it. DCO sign-off proves provenance, not correctness, and is not an approval.
2. **AI review is advisory only.** A model — local or hosted, supervisor or reviewer — may post a first pass, but its output is never an approval, never a substitute for a human reviewer, and never a gate green. Manuscript text is not sent to a third-party copilot (ADR §D3).
3. **Two human approvals are required.** Both approvers are human and distinct from the author. Role codes name the slots; `[NAMED HUMAN - to be confirmed]` is the explicit placeholder until the owner confirms a real, non-author person. No person is invented.
4. **Most-recent-push rule.** The approver of the most recent reviewable push **must be different from the pusher**. A fix pushed after sign-off is not self-approvable: prior approvals are dismissed on new commits and a different human approves the latest state.

Companion settings (same gate, not optional): require review from code owners; **block admin bypass**; block auto-merge; keep a second ruleset that repeats the two-approval rule so a later, weaker rule cannot dilute it. "Approval from any one code owner suffices" on GitHub, so `CODEOWNERS` routes review but does **not** by itself satisfy rule 3 or rule 4.

## 2. Role slots and routing

| Slot | Role code | Binding |
| --- | --- | --- |
| Author / pusher | — | Never an approver on this change. |
| Independent Auditor (IA) | `IA` | `[NAMED HUMAN - to be confirmed]`; owner-appointed, independence caveat accepted at sign-off. |
| Re-auditor (not the author) | `@HUMANUXUI/re-auditors` | `[NAMED HUMAN - to be confirmed]`; rotates away from the author roster. |
| Approver × 2 | `@HUMANUXUI/maintainers` | Two distinct humans, neither the author nor the latest pusher. |
| Gate configuration owner | `@HUMANUXUI/maintainers` | `/.github/CODEOWNERS` and `/.github/workflows/` are maintainer-owned; an author cannot edit the gate alone. |

If a role code is not bound to a real forge team, the forge requests no review from it. Until the owner pastes evidence of binding, treat `CODEOWNERS` as a written contract and enforce the rules by procedure and config, not by assumption.

## 3. What review must actually do

- **Reopen, do not trust notes.** "Correction applied" is a claim, not evidence. Open the file and re-resolve every new citation.
- **Compare metadata, not just status.** A DOI that resolves to HTTP 200 may be the wrong work. Check title, author list and year against the registry; use a second registry when the first is unavailable. Resolver failure is a hard fail, never a skip.
- **Negative controls.** The known-bad fixtures (false DOI E1, sepsis DOI E2, author-misattribution string E3) must still fail closed. A gate without a control is theatre.
- **Sample, with honesty.** A re-auditor who is not the author checks at least three findings per changed file; publish the raw resolved metadata with date and sample size and state that unsampled rows were not re-audited.
- **Vocabulary.** `PASS / PARTIAL / NOT PROVEN` only. A check that cannot run is `NOT PROVEN`; never `PASS`. No "validated", "accessible" or certification claim follows from this policy.

## 4. Evidence required before calling the rule enforced

The owner pastes raw output for all of the following; an agent may not supply any of it as a human act:

1. Forge settings export showing two required approvals, code-owner review, most-recent-push approval by someone other than the pusher, stale-approval dismissal, and no admin bypass.
2. A live drill in which an author attempts to approve their own PR and is rejected, and a push invalidates a prior approval.
3. Two named, non-author human approvals on a real PR; AI comments, if any, labelled advisory.
4. The negative-control run (`python3 scripts/controls.py`) with raw output and non-zero failures for seeded errors.

Until (1)–(4) exist, **GATE status is unchanged** and no green claim is made here. See `HUMANUXUI Vault/40-OPERATIONS/GATE-STATUS.md` for the authoritative gate record.

## 5. Decision rights

Policy changes, role bindings, IA appointment, gate green and any exception belong to the owner (see `GOVERNANCE.md`). An agent may draft text and run deterministic checks; it may not approve, sign off for a human, invent a contact, or declare a gate green.
