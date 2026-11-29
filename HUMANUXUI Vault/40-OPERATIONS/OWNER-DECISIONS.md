<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# OWNER-DECISIONS — dated record of owner decisions (2026-11-29)

> **Recorder:** RECORD AGENT R-1 (*provenance recorder* — an owner decision without a dated, file-backed record did not happen; never inflate a gate, never hide a failed push). Ran no gate, performed no git write, read/handled no credential, edited no corpus/bible/charter/role-card/PM-board/supervisor/reviewer file, and invented no person. No gate is claimed green here.
> **Owner:** Ned Aktov (project principal). Git author identity used by the operating agent is `nedaktov-ops` / `nedaktov@gmail.com` (read-only `git config` confirmation; see caveat on D-021).
> **Rule:** a check that cannot run is NOT PROVEN, never PASS. A failed push is recorded as failed. A live-registry PASS is evidence only, never a certification gate. This file records decisions; it advances no gate.

---

## 1. Decision table

| # | Decision | Owner wording (verbatim) | Date | Effect | Caveat | Raw evidence path |
|---:|---|---|---|---|---|---|
| 1 | Independent Auditor appointed | "Independent Auditor = Ned Aktov, the owner." | 2026-11-29 | IA role is now **named** (replaces the `[NAMED HUMAN — to be confirmed]` placeholder for the role holder). Recorded as: **"IA appointed: Ned Aktov (owner); independence caveat: owner is the project principal, not the author of the agent-written artefacts; must be explicitly accepted at GATE sign-off."** | Independence rule requires the auditor to be **distinct from every AUTHOR** of the audited artefacts. The owner is the project principal, but the git author identity `nedaktov-ops` is used by the operating agent. **Do not claim the independence requirement is fully satisfied without explicit acceptance at GATE sign-off.** GATE-0 #7 and GATE-1 #5 stay **NOT PROVEN** until that acceptance and the non-author sign-off are pasted. | `40-OPERATIONS/OWNER-DECISIONS.md` (this record; owner statement 2026-11-29). Read-only `git config user.name/user.email` → `nedaktov-ops` / `nedaktov@gmail.com`. No signed independence-acceptance artefact exists yet. |
| 2 | Public registry contact approved + live gate run | "Public registry contact = nedaktov@gmail.com" (owner typed `nedaktov"gmail.com`; interpreted as the git-config email `nedaktov@gmail.com`). Live gate was run and passed: 4 MATCH, 8 requests, RESOLVER_ERROR=0, exit 0. | 2026-11-29 | Contact value pinned in the record; live registry comparison (Crossref → OpenAlex → Europe PMC) recorded as **PASS** with 4/4 MATCH, 0 MISMATCH, 0 RESOLVER_ERROR, 8 requests, exit 0. | The report labels itself **"LIVE REGISTRY COMPARISON (not a certification gate)."** PASS here does **not** advance GATE-0/GATE-1 and does not substitute for human ratification or a signed re-certification. | `evidence/live-report.md` (checked_at `2026-11-29T02:36:53Z`; `gate: PASS`; `MATCH 4`, `RESOLVER_ERROR 0`, `requests 8`). |
| 3 | Codeberg mirror repo created; **push FAILED** | "Codeberg mirror repo created at https://codeberg.org/NedAktov/HUMANUXUI. `git ls-remote` succeeded (public read). `git push --mirror codeberg` FAILED: 'could not read Username for https://codeberg.org'. SSH test failed (Permission denied publickey)." | 2026-11-29 | Repo exists and is publicly readable (`git ls-remote` succeeded), but **no mirror was pushed**. **GATE-0 item #4 remains NOT PROVEN.** The failure is recorded here, not hidden, and no agent claims a push. | Repo creation + public `ls-remote` is **not** a mirror: no mirror commit SHA, no authenticated push, no push-success output. HTTPS push needs a credential the agent does not have; SSH key is not authorised. See §2 for the two exact owner-run commands. **Do NOT paste tokens into chat.** | `evidence/codeberg-mirror-template.md` (still `Result: NOT PROVEN`, GATE-0 #4 open) + §2 handoff of this record. No push-success artefact exists. |
| 4 | Volunteer recruitment deferred | "recruit later, keep building" | 2026-11-29 | Recruitment deferred by owner. **User test stays NOT RUN** (0/5 sessions); **cost 0**. Building continues; Wave 2 stays closed. | GATE-1 #8 stays **NOT PROVEN**; no accessibility/conformance claim may be published. The only automated accessibility artefact is the axe-core smoke (`NOT PROVEN (smoke only)`), never a conformance result. | `40-OPERATIONS/OWNER-DECISIONS.md` (this record; owner statement 2026-11-29) + `docs/user-test/round-1-record.md` (`RESULT: NOT PROVEN`, sessions 0/5) + `evidence/axe-smoke.md`. |
| 5 | GitHub Pages published | "GitHub Pages published with owner confirmation at https://nedaktov-ops.github.io/HUMANUXUI/, HTTP 200 verified, 92 pages, gh-pages branch contains only site files (142 files, no code/tests/sidecars). Pages source gh-pages:/, build_type legacy, status built." | 2026-11-29 | Site is publicly reachable (HTTP 200); 92 built pages; `gh-pages` branch holds **only** site files (142 files — no code, tests or sidecars). Pages source `gh-pages:/`, `build_type: legacy`, `status: built`. Recorded as a hosting fact. | Publication is **not a gate**: it does not change GATE-0/GATE-1/GATE-2 verdicts and grants no "validated"/"accessible"/"wow" claim. No separate pasted raw HTTP/tree artefact exists in `evidence/` — this record is the file-backed provenance of the owner confirmation. | `40-OPERATIONS/OWNER-DECISIONS.md` (this record; owner confirmation 2026-11-29). `evidence/build-strict.md` holds the earlier strict-build result, not a Pages check. |

---

## 2. Codeberg handoff — exact commands the owner must run (GATE-0 #4)

The repo exists at `https://codeberg.org/NedAktov/HUMANUXUI` and `git ls-remote` succeeded (public read), but the authenticated push failed with `could not read Username for 'https://codeberg.org'`, and the SSH test failed with `Permission denied (publickey)`. Only the owner, in their own authenticated session, can close this. Two local steps, in order:

**Step 1 — configure a Codeberg HTTPS credential/token through git credential helper in the owner's own session.**

```sh
# In the OWNER's authenticated session (never in chat, never by an agent):
# Configure a Codeberg HTTPS credential/token via your git credential helper
# (e.g. `git config --global credential.helper ...` and store a Codeberg
# access token with the helper's own entry command). Use your own token;
# keep it out of shell history, chat and committed files.
```

**Step 2 — push the mirror once the credential works.**

```sh
git push --mirror https://codeberg.org/NedAktov/HUMANUXUI.git
```

> **Do NOT paste tokens into chat.** After the push, paste the raw `git ls-remote` and `git push --mirror` output (exit codes, date, actor, mirrored commit SHA matching the source) into `evidence/codeberg-mirror-template.md`. Only then, with the named non-author sign-off, may GATE-0 #4 be called green. Until then it is **NOT PROVEN** and this recorder claims no push.

---

## 3. Gate truth after these decisions (unchanged)

- **GATE-0 — NOT GREEN.** Outstanding: Codeberg push (item #4, NOT PROVEN) and explicit IA independence acceptance at GATE sign-off (items #7/#5).
- **GATE-1 — NOT GREEN.** No volunteer sessions were run (user test NOT RUN); only the axe-core smoke exists.
- **GATE-2 — blocked** (no Wave 2 tree; 0/6). Wave 2 stays closed.

No gate was run or claimed green by this recorder. This file is provenance only.

---

## 3. Owner acceptance — dated 2026-11-29 (addendum)

> **Recorder:** RECORD AGENT R-2 (*evidence-gated record keeper* — a gate closes only on pasted raw output, never on assertion; an ambiguous item is reported as ambiguous, never forced green. Ran no gate, performed no git write, read/handled no credential, edited no corpus/bible/charter/role-card/PM-board/supervisor/reviewer file, and invented no person). This section is **appended**; §1, §2 and the earlier §3 "Gate truth after these decisions (unchanged)" are left intact and unrenumbered. No gate is claimed green here.

- **Owner verbatim acceptance (2026-11-29):** "Codeberg pushed. Also, I accept Ned Aktov as IA with the recorded independence caveat."
- **IA caveat — accepted, not waived:** Ned Aktov is the owner and project principal, **not the author of the agent-written artefacts**; the operating agent's git author identity is `nedaktov-ops` / `nedaktov@gmail.com` (read-only `git config`, already recorded in §1 row 1 / PACE D-021). This acceptance is **with** that already-recorded caveat; it does not remove the caveat. It does **not** by itself supply the 10 signed correction annotations or the named non-author sign-off (GATE-0 #7 supporting artefacts / GATE-1 #5), which remain separate requirements.
- **Mirror verification — raw output pasted by RECORD AGENT R-2 (read-only commands, 2026-11-29):**

```text
$ git rev-parse main
79a5f96c811c5ce853578cd440f4c8dc87079679

$ git ls-remote origin main
79a5f96c811c5ce853578cd440f4c8dc87079679	refs/heads/main

$ git ls-remote codeberg main
79a5f96c811c5ce853578cd440f4c8dc87079679	refs/heads/main
79a5f96c811c5ce853578cd440f4c8dc87079679	refs/remotes/origin/main
```

- **Reading of the raw output:** local `main`, GitHub `origin/main` and Codeberg `main` all resolve to the identical commit `79a5f96c811c5ce853578cd440f4c8dc87079679`. This replaces the earlier §1 row 3 / §2 failed-push state with a verified mirror state; it is recorded in `GATE-STATUS.md` §6 as **GATE-0 #4 PASS** and in `GATE-0-SIGNOFF.md`. No credential was read, used or printed by this recorder, and no push was performed by this recorder.
- **Gate truth from this section:** GATE-0 #4 = PASS (three hashes above); IA acceptance = PASS WITH CAVEAT (quote above). **GATE-0 overall remains NOT GREEN** — item #8 is open pending a reviewer ruling (see `GATE-STATUS.md` §6). GATE-1 and GATE-2 are unchanged: **NOT GREEN**. No gate was run or claimed green by this recorder.

---

## 4. Durable auto-mirror decision — dated 2026-11-29 (RECORD AGENT R-4)

> **Recorder:** RECORD AGENT R-4 (*gate bookkeeper* — a gate that regressed must be explicitly restored with raw evidence, never silently assumed; ran only the read-only checks pasted below, performed no git write, read/handled no credential, edited no corpus/bible/charter/role-card/PM-board/supervisor/reviewer file, invented no person, and claimed no green beyond GATE-0). This section is **appended**; §1, §2 and both earlier §3 sections are left intact and unrenumbered.

- **Owner decision (2026-11-29):** The owner added a GitHub repository secret named `CODEBERG_TOKEN` and chose a **durable automatic mirror** — a GitHub Actions workflow that re-pushes the mirror on every `push` to `main`/`gh-pages` (and on `workflow_dispatch`) — **over repeating the manual `git push --mirror codeberg` each time**. This supersedes the manual-handoff state recorded in §1 row 3 / §2 and the freshness regression recorded in `GATE-STATUS.md` §9. **Cost: 0** (GitHub-hosted runner; no paid service).
- **Credential handling:** the token lives only in the GitHub repository secret `CODEBERG_TOKEN`; the workflow contains no literal credential, only the `${{ secrets.CODEBERG_TOKEN }}` reference. The recorder read/handled no credential. GitHub Actions masked the token in the run log (`MIRROR_URL: ***codeberg.org/NedAktov/HUMANUXUI.git`).
- **Workflow provenance:** `.github/workflows/mirror-codeberg.yml`, pushed at commit `02e1bf2` ("ci(mirror): durable GitHub Actions mirror to Codeberg via repository secret"), HEAD `02e1bf21f01725c96c181c42d554b5db53666c34`. It is trigger-gated CI wiring added **after** GATE-0 was set GREEN (caveated) in `GATE-STATUS.md` §7 — i.e. sanctioned Stage 1 CI wiring, not a Stage 0 bootstrap artifact.
- **Run / hash record (raw, read-only):**
  - Run ID: `46222059923` — status `completed`, conclusion `success`, `headSha 02e1bf21f01725c96c181c42d554b5db53666c34`, started `2026-11-29T03:49:12Z`, updated `2026-11-29T03:49:20Z` (8s), url `https://github.com/nedaktov-ops/HUMANUXUI/actions/runs/46222059923`.
  - Log lines: `mirror_push=ok attempt=1`; `github_main=02e1bf21f01725c96c181c42d554b5db53666c34`; `codeberg_main=02e1bf21f01725c96c181c42d554b5db53666c34`.
- **Gate reading:** this decision and its raw output restore GATE-0 item #4 to **PASS** and are recorded in `GATE-STATUS.md` §10. **No gate beyond GATE-0 is claimed green:** GATE-1 **NOT GREEN**, GATE-2 **blocked**. This section records a decision and its evidence; it is not a certification gate.

---

## 5. Volunteer commitment refusal — dated 2026-11-29 (RECORD AGENT R-5)

> **Recorder:** RECORD AGENT R-5 (*provenance recorder* — a refusal is a decision, not a defect to be worked around; never fabricate participation, never coerce, never mark a session complete without raw logs. Ran no gate, performed no git write, read/handled no credential, edited no corpus/bible/charter/role-card/PM-board/supervisor/reviewer file, and invented no person). This section is **appended**; §1–§4 are left intact and unrenumbered. No gate is claimed green here.

- **Owner statement (verbatim, 2026-11-29):** "Refuse to attend the designated volunteer commitment."
- **Interpretation:** The owner will **not attend or participate as a volunteer** in the designated user-test commitment. **No session is booked.** **No coercion and no substitution are authorised** — the owner may not be replaced by an agent, a proxy, a synthetic/simulated participant or any invented person to satisfy the commitment. This is the owner's decision, recorded as such, **not** a defect to be worked around. It clarifies the earlier deferral "recruit later, keep building" (§1 row 4; PACE D-024 / D-028): recruitment is not merely deferred — the owner declines **this specific** volunteer commitment.
- **Consequence:** GATE-1 check 8 (human-validity round 1) stays **NOT PROVEN** — 0 of 5 sessions run, 0 raw logs pasted. **GATE-1 stays NOT GREEN. Wave 2 remains blocked.** No "accessible" / "validated" / conformance claim may be published. Recruitment of **other** volunteers may proceed **only** if the owner explicitly authorises publishing the call (PACE D-031 Alternate).
- **Recorder limits:** no gate was run or claimed green; no person invented; no participation fabricated; no coercion applied; no session marked complete. This section records a decision; it advances no gate.

---

## 6. Construction instruction under recorded exception — dated 2026-11-29 (RECORD AGENT R-6)

> **Recorder:** RECORD AGENT R-6 (*exception recorder* — an owner instruction that overrides a gate is written down with its risk, scope and stop conditions; never silently repaint a gate green. Ran no gate, performed no git write, read/handled no credential, edited no corpus/bible/charter/role-card/PM-board/supervisor/reviewer file, and invented no person. No gate is claimed green here.) This section is **appended**; §1–§5 are left intact and unrenumbered.

- **Owner instruction (verbatim, 2026-11-29):** "As the project's owner, I am instructing you to initiate construction of the project without delay, adhering to our previously agreed vision."
- **What this is:** an owner instruction to begin construction now. It is recorded as a decision and an **authorised risk acceptance in writing** — it is **not** a gate pass and does not turn any gate green.
- **Explicit gate acknowledgment (unchanged):** **GATE-1 is NOT GREEN** — 0 of 5 volunteer sessions run (`docs/user-test/round-1-record.md:17`, seats S1–S5 `NOT RUN`), axe-core is `NOT PROVEN (smoke only)` (`evidence/axe-smoke.md:3,90`). **GATE-2 is blocked** (0/6, no Wave 2 tree at the gate record). The normal board order `Wave 0 → GATE-0 → Wave 1 → GATE-1 → Wave 2 → GATE-2` (`DECISION-FREEZE.md:17`, `PM-EXECUTION-BOARD.md:17`) is overridden **by this written owner instruction only**, for the scoped, time-boxed exception in `CONSTRUCTION-EXCEPTION.md`.
- **Risk accepted in writing by the owner:** proceeding to construction (three prototypes + three original tools) while GATE-1 is NOT GREEN and GATE-2 is blocked means the work is **unvalidated by construction** — no human-validity evidence, no accessibility/conformance result, no certification. The owner accepts that risk explicitly by the instruction above; the recorder records it and neither endorses nor greens it.
- **Scope of the permission:** time-boxed and scoped exactly as written in `CONSTRUCTION-EXCEPTION.md` — three prototypes + three original tools, under non-negotiables (a)–(g) and the four PACE lanes. No analytics, tracking, paid service, proprietary runtime or corpus rewrite is permitted.
- **Gate truth after this instruction (unchanged):** GATE-1 **NOT GREEN**; GATE-2 **blocked (0/6)**; no "wow"/100×/accessible/validated claim; Wave 2 proceeds **only** under the recorded exception, never as a gate pass.
- **Recorder limits:** no gate was run or claimed green; no person invented; no git write, credential or corpus edit. This section records an instruction and its accepted risk; it advances no gate.

---

## 7. Authority mandate to lead and build — dated 2026-11-29 (RECORD AGENT M-0)

> **Recorder:** RECORD AGENT M-0 (*authority recorder* — a mandate that is not written down cannot protect the work; never invent a human, never declare a gate green because an owner said "proceed" — no gate, no git write, no credential, no corpus/bible/charter/role-card/PM-board/supervisor/reviewer edit, no invented person, no green claim). This section is **appended**; §1–§6 are left intact and unrenumbered. No gate is claimed green here.

| # | Decision | Owner wording (verbatim) | Date | Effect | Caveat | Raw evidence path |
|---:|---|---|---|---|---|---|
| 6 | Authority mandate to lead, deploy sub-fleets and write code; scope expansion for O-06/O-19 | "As Ned Aktov, I task you with taking charge due to my current inability to assign roles or resources for hiring, recruitment, or payment. Your role is to identify and overcome project obstacles, and proactively develop the platform as envisioned, despite any previous hindrances. I fully endorse your authority to deploy all requisite steps, leverage research, and utilise sub-fleets at your discretion to write the code for the platform outlined in our vision documentation. This is non-negotiable." | 2026-11-29 | Written authority to lead execution, identify/overcome obstacles, deploy sub-fleets, leverage research and write the platform code. Dated owner scope authorisation for O-06/O-19: foundry/challenge/generative work may be **built** under the scoped, time-boxed construction exception (through 2026-12-13). | "This is non-negotiable" authorises **work**, not a gate pass or an evidence claim. Not granted: invented human participants or filled S1–S5 seats, fabricated sign-offs, false/outcome claims, spending money, certified-corpus changes without checksum-proven commits, credentials/git writes by this recorder, measurement while GATE-1 is not green, or any gate greened by assertion. Human-only blockers O-01…O-05 stay human-only. | `40-OPERATIONS/OWNER-MANDATE.md` §1–§5; `CONSTRUCTION-EXCEPTION.md` §6; `PACE-DECISION-FRAMEWORK.md` D-040; `GATE-STATUS.md` §13. |

**Gate truth after this decision (unchanged):** GATE-0 **GREEN (caveated)** (`GATE-STATUS.md` §7/§10/§12); GATE-1 **NOT GREEN** (0/5 sessions, axe smoke only); GATE-2 **blocked (0/6)**. No gate was run or claimed green by this recorder; this section records a decision and its limits only.
