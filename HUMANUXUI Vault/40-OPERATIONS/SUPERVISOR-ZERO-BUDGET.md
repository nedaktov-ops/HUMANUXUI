<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# SUPERVISOR-ZERO-BUDGET — vision-alignment and value monitor (2026-11-29 04:16:54 +02:00)

> **Role:** CUSTOM-RECIPE SUPERVISOR for the zero-budget code fleet; reports to PM.
> **Custom recipe:** default scepticism; "newest" is not automatically best; volume is not value. **No self-report accepted** — every `Cost: 0` line and every "honest caveat" was reopened against raw command output. **"Cost 0" must be true, not asserted.** **No gate goes green on claimed output.**
> **Authority read:** `HUMANUXUI Vision.md` (founding constant); bible §3.2 (this recipe), §8; `ZERO-BUDGET-PM-PLAN.md` (§0 open integrity item, §1 ZB-1…ZB-9, §2 SUB-01…SUB-09, §3.2 commands, §4.1, §5.3); `ZERO-BUDGET-PROOF.md`; `PACE-DECISION-FRAMEWORK.md` (D-001…D-003, invariants); `GATE-STATUS.md`.
> **Method:** re-ran every acceptance command in `ROOT=/home/nedaktov/Desktop/HUMANUXUI` on 2026-11-29 and read the underlying files. Read-only except `--build` (its declared outputs) — no corpus file, no credential, no git commit/push, no gate run, no spend. AI verdict is **advisory only**, never an approval.

---

## 0. Executive verdict — **NEEDS_WORK** (confidence: HIGH on findings, MEDIUM on completeness)

**NEEDS_WORK.** All six packets serve the founding constant and no paid layer was introduced, and the six integrity caveats the PM asked to be checked are genuinely present, not merely asserted. But the fleet is **not clean**: two packets carry defects (ZB-A03 REUSE header/sidecar gap; ZB-A06 stale "five paid sessions" public text), the mandated handoff artefacts do not exist, the PACE D-015…D-020 entries were never opened, the REUSE scan now fails on six newly introduced files, and the gate/governance records are stale relative to `HEAD`. Per ZB-7 / §5.3, **no gate is green** and no packet result may be upgraded from `NOT PROVEN` by this review. My own re-runs are evidence for the PM; they are not a gate.

**Vision alignment (V1–V9):** ON-VISION in substance — open-source-first, local/offline substitutes, no data collection, no surveillance analytics, no lock-in; the volunteer protocol preserves the human-validity controls rather than weakening them to save money. Value is **HIGH** for ZB-A01/A02/A04/A05, **MEDIUM–HIGH** for ZB-A03/A06 (both need a small repair before the value is safe to publish). The founder's "wow"/100× bar remains deferred and unmeasured — correctly.

---

## 1. Per-packet verdict table

| Packet | What I re-ran (raw result) | Cost-0 verification | Honest caveats present | Vision / value | Supervisor verdict |
| --- | --- | --- | --- | --- | --- |
| **ZB-A01** canon ETL | `--build` and `--check`: `files=78 findings=627 repos=1566 uuid_collisions=0`, `sqlite_version=3.53.1`, exit 0/0. Second `--build` byte-identical: findings `f34c6294…`, repos `dc714466…`, sqlite `57beb97a…`, manifest `298153b3…` unchanged. `sha256sum -c evidence/baseline-current.sha256` → 78/78 OK, exit 0; `manifest.py` diff exit 0. | Python stdlib only (`json/sqlite3/hashlib/uuid/re/csv/pathlib/argparse`); no pip, no network, no third-party package; corpus read-only. | Python **3.12.15 observed vs 3.15.2 pinned**; sqlite **3.53.1 observed vs 3.54.1 declared**; fs-23 `BLOCKED — PM disposition required`, original `d0d760c1…` vs re-anchored/current `27737071…`; `offline_policy=link_status=UNVERIFIED audit_verdict=WEAK`; duplicate aliases **20** (plan said ≈15 — benign variance, note to reviewer). | HIGH — real deterministic canon, provenance fields, no hand-copied sample; directly serves V2/open-source and provenance. | **ON_TRACK** (result stays `NOT PROVEN` until raw output is pasted to handoff). |
| **ZB-A02** fail-closed entry | `just verify` exit 0 with four checks + `1..7 ok` Bats, all labelled `NOT PROVEN (offline fixtures)`; `env -u HUX_CONTACT just verify-live` → `HUX-GATE-LIVE: HUX_CONTACT is empty; live resolution is fail-closed`, exit **1**; direct `bats tests/verify_meta.bats` → `1..7` all ok, exit 0; `grep -E 'skip|\|\| true|--skip' justfile` → no matches. | No new API/key/hosted resolver; contact is owner-supplied via `HUX_CONTACT`; live path is outside the offline aggregate. | **Empty live contact fails closed**; 429 never cached as success; report stays "LIVE REGISTRY COMPARISON (not a certification gate)"; three resolver files remain untracked (not committed by this fleet). | HIGH — fail-closed entry point is exactly the "no claim outruns the control" behaviour. | **ON_TRACK**. |
| **ZB-A03** axe smoke | axe-core **4.14.1** already present in `/tmp/opencode/hux-axe` (no network install needed); `node axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1` → `pages=89 violations=0 serious=0 result=SMOKE ONLY (not a certification result)`, exit 0; `--check` same shape; negative control (missing axe dir) → `result=NOT PROVEN (tool failure)`, exit 1. | Free npm package in a temp dir, `--no-save`, no lockfile, no `node_modules` under ROOT, no hosted service, no badge endpoint, no account. | **`mode=local-static-fallback` — the real axe-core rule engine did NOT run**; six shallow static checks only; evidence says zero count is **not** a pass and says nothing about contrast/focus/real AT. | MEDIUM–HIGH — useful smoke alarm, honestly labelled; value drops if the missing SPDX/licence metadata ships. | **NEEDS_WORK** — defect D-1 (below). |
| **ZB-A04** volunteer protocol | `grep -Fq 'RESULT: NOT PROVEN'` present (lines 15, 299); banned-string grep returns **only explicit negations**; 5 session blocks, 3 task blocks; NVDA/Orca/VoiceOver, keyboard, 200%/400%, `prefers-reduced-motion`, anchored confidence, 3-item calm scale, two-reviewer confirmation all present; parity with bible §6 action 1.8 holds with **only** funding/recruitment changed. | No payment, gift card, voucher, fee, prize, paid platform or remuneration promise; acknowledgement/skill-exchange only; withdrawal right; session IDs S1–S5, no invented names; sessions **0/5**, raw logs **0/5**. | Result `NOT PROVEN`; no "accessible"/conformance claim; findings labelled volunteer-sourced, self-selection bias recorded. | HIGH — preserves fixed tasks, real AT and two-reviewer confirmation at zero cost (SUB-01). | **ON_TRACK** for its own five files; the stale "paid" text is a ZB-A06 defect, not this packet's. |
| **ZB-A05** mirror preparation | `bash -n` exit 0; `env -u CODEBERG_REMOTE … --dry-run` → exit **3**, no URL printed; dummy remote `--dry-run` prints `git push --mirror "$CODEBERG_REMOTE"` as literal text, contacts nothing; `git remote -v` shows **only** GitHub `origin`; no Codeberg remote/repo. | Codeberg free tier; URL only from owner-supplied env; credential-like values are redacted, never echoed; no push by any agent (none by me). | **Codeberg push NOT PROVEN**; proof template `Result: NOT PROVEN`, names `git ls-remote` + `git push --mirror` raw outputs as the closing evidence; GATE-0 #4 stays open. | HIGH — reversible preparation with zero credential handling. | **ON_TRACK** (push remains `NOT PROVEN`). |
| **ZB-A06** proof + public text | Proof table has exactly **6** rows, each `Cost: 0`, `Trade-off:` and `Result: NOT PROVEN`; README authority sentence byte-for-byte intact; stale "no git repository, no code and no CI" absent (0 matches); gate table copies GATE-0/1/2 `NOT GREEN`; claim scan over edited files → no `(wow\|accessible\|validated)…(achieved\|proven\|green)` match. | No spend, no credential, no corpus edit, no gate claim. | Gate statuses copied verbatim (not re-assessed); fs-23 integrity item recorded as open. | MEDIUM–HIGH — correct shape, but public text still contradicts zero-budget and the proof pointers dangle. | **NEEDS_WORK** — defects D-2, D-3, D-4 (below). |

---

## 2. Cost verification — "cost 0" is true, not merely asserted

| Claim | Verified how | Finding |
| --- | --- | --- |
| Stdlib-only ETL (ZB-A01) | Read imports and re-ran build twice; no pip/network invocation observed. | **TRUE** |
| Offline `verify` (ZB-A02) | `just verify` runs four local scripts + Bats; `network=none verification_bypass=none` printed by each; no `.github/workflows`, no `|| true`, no `--skip`. | **TRUE** |
| Free axe smoke (ZB-A03) | axe-core 4.14.1 in `/tmp/opencode/hux-axe`; no lockfile, no `package.json`, no `node_modules` under ROOT; no hosted endpoint in script. | **TRUE** (fee-free; licence metadata defective — D-1) |
| Volunteer protocol (ZB-A04) | Every money/incentive string in `docs/user-test/` is a negation; reciprocity = acknowledgement/skill exchange; no paid recruitment platform. | **TRUE** |
| Credential-free mirror (ZB-A05) | No hard-coded URL/token in script; unset env exits 3; credential-like pattern suppresses echo; `--verify` is read-only `ls-remote`; no push by any agent. | **TRUE** |
| No paid layer anywhere (ZB-1/2/3/4) | Scan of scripts, justfile, docs, plan for paid services found no adopted paid tool. `getsentry/sentry` appears only as a **pre-existing certified-corpus tool name** in `docs/generated/332-tool-index.md`, not a hosted service adoption — not a defect. | **TRUE** |
| No remuneration / no invented human | Banned-string greps and named-owner scan clean; PM/LM/IA remain `[NAMED HUMAN — to be confirmed]`. | **TRUE** |

**ZB-4 Emergency trigger: NOT engaged.** No actual spend, paid-only runtime, paid participant commitment or paid API key was observed. Note: `docs/start-here.md:63` is a *stale claim*, not a paid commitment — it must be corrected, not escalated as a spend.

---

## 3. Integrity findings and gate status

### 3.1 Verified intact

- 78/78 corpus hashes match `evidence/baseline-current.sha256` (`sha256sum -c` exit 0); fresh `manifest.py` output is 78 lines and `diff -u` against baseline exits 0.
- `evidence/canon_manifest.sha256` is **81 lines = 3 comment lines + 78 hash lines**, not manifest drift (comment header records the fs-23 conflict).
- Two canon builds byte-identical across all four outputs; `--check` is read-only and does not write.
- No gate modified or claimed green by me. `GATE-STATUS.md` and `ZERO-BUDGET-PROOF.md` both record GATE-0 **NOT GREEN**, GATE-1 **NOT GREEN**, GATE-2 **NOT GREEN — 0/6**; six `Result: NOT PROVEN` fields in the proof record.

### 3.2 Defects requiring PM action

- **D-1 (ZB-A03, source-defect):** `reuse lint` (tool now installed, v6.3.0) exits **1** — six files lack copyright/licence info: `scripts/axe_smoke.mjs` (no SPDX header at all), `canon/canon.sqlite`, `canon/data/findings.jsonl`, `canon/data/repos.jsonl`, `evidence/axe-smoke.md`, `evidence/canon_manifest.sha256` (no `.license` sidecars). `reuse lint-file` on key packet files exits 1 solely because of `axe_smoke.mjs`. This confirms GATE-1 #9 is **NOT PROVEN**; no badge may be added.
- **D-2 (ZB-A06, stale public text):** `docs/start-here.md:63` still reads "until **five paid sessions** are run and pasted". This contradicts `ZB-AMEND-001` / SUB-01 / ZB-6 and the volunteer protocol in `docs/user-test/`. Correct narrowly to "five volunteer sessions"; leave the authority sentence and gate table byte-for-byte intact.
- **D-3 (protocol gap, PM/release ownership):** `VAULT/30-EVIDENCE/reviews/handoffs/` **does not exist**; all six raw-output locations named in `ZERO-BUDGET-PROOF.md` are dangling. My raw re-run output is in this report only. Per §5.3(i), packet results stay `NOT PROVEN` until pasted into handoffs by `nedaktov-ops` after human confirmation. Also absent: `supervisor-vision-check.md` dated sections, `reviewer-consistency.md` sections, and PACE entries **D-015…D-020** (plan §5.2 required them before release).
- **D-4 (governance stale-state):** `git log` shows `HEAD=4cedb0b`, authored by **nedaktov-ops**, with `526ff39` ("documented single corpus typo correction") and `4cedb0b` ("exclude REUSE sidecars from 78-file corpus manifest; re-anchor baseline"); `origin/main` is at the same commit. But `GATE-STATUS.md` / PACE D-003 still enumerate only five commits ending `b660630`, and ZB-A01 still labels fs-23 `BLOCKED — PM disposition required`. The repair commits appear to satisfy plan §0's "checksum-gated, reviewed commit or dated disposition" — **PM must issue the dated disposition and update the records** (conservative `BLOCKED` labelling stays correct until PM does; no gate may be advanced on this review).
- **D-5 (minor, low priority):** observed Python 3.12.15 / sqlite 3.53.1 differ from pins 3.15.2 / 3.54.1; duplicate aliases 20 vs "≈15". All are honestly printed by the ETL; pins remain unverified in this environment, so any version-dependent claim stays NOT PROVEN.

### 3.3 Confirmed honest caveats (all six required ones present)

| Required caveat | Observed |
| --- | --- |
| sqlite 3.53.1 vs declared 3.54.1 | Printed by `--build`/`--check`; "observed value is authoritative". |
| Python 3.12.15 vs 3.15.2 | Printed; "pinned target not asserted". |
| axe static fallback, not full rule engine | `mode=local-static-fallback`; evidence says the real engine never ran; zero count is not a pass. |
| fs-23 baseline re-anchor | Original `d0d760c1…` vs re-anchored `27737071…`; `BLOCKED — PM disposition required`; no "zero rewrite" claim against the stale baseline. |
| Codeberg push NOT PROVEN | No remote; script never pushes; proof template `Result: NOT PROVEN`. |
| Live contact empty | `verify-live` exits 1 with empty `HUX_CONTACT`; resolver never launched. |

### 3.4 Gate status (unchanged by this supervisor)

GATE-0 **NOT GREEN** · GATE-1 **NOT GREEN** · GATE-2 **NOT GREEN — 0/6** · Wave 2 **closed**. No named non-author human sign-off exists; AI review (including this one) is advisory only; `nedaktov-ops` has not run a formal gate on these packets. No packet result is upgraded.

---

## 4. Required PM actions (in order)

1. **ZB-A03 repair:** add SPDX header to `scripts/axe_smoke.mjs` and `.license` sidecars for the five generated/evidence files, then re-run `reuse lint` and paste raw output; keep the smoke-only caveat unchanged.
2. **ZB-A06 repair:** change `docs/start-here.md:63` from "five paid sessions" to "five volunteer sessions"; re-run the claim greps.
3. **Create `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A01…A06-handoff.md`** and paste the six packets' raw acceptance output (this report contains my independent re-run output for all six); have `nedaktov-ops` confirm after human approval. Keep all six results `NOT PROVEN` until then.
4. **Open PACE entries D-015…D-020** in `PACE-DECISION-FRAMEWORK.md` (required by plan §5.2 before packet release), and append dated supervisor/reviewer sections per §4.4.
5. **Issue the dated fs-23 disposition:** reconcile commits `526ff39`/`4cedb0b` with plan §0, update `GATE-STATUS.md` and PACE D-003's commit list; keep gate status red.
6. **Route to the custom-recipe reviewer** for correctness/coherence re-check on reopened files (default NEEDS WORK); only then may PM consider release. No gate may be called green without all five §5.3 conditions, including a named non-author human sign-off.

---

## 5. Boundary statement

This supervisor re-ran commands and wrote **only** this artefact. It did not edit any of the 78 certified files, run `git add`/`commit`/`push`/`tag`, read or print a credential, spend or promise money, run a formal gate, or publish an "accessible"/"wow"/certification claim. Its verdict is advisory to PM and is not an approval.

*End of supervisor record.*
