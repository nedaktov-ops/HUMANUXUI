<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# ZERO-BUDGET-PM-PLAN — HUMANUXUI zero-expenditure amendment and zero-budget code-fleet delegation

> **Date:** 2026-11-29 · **Version:** 1.0 · **Status:** AUTHORITATIVE AMENDMENT IN PROGRESS — recorded, **not ratified by a named human**.
> **Author:** PM (delivery manager) under `nedaktov-ops`. **Authority order unchanged:** `HUMANUXUI Vision.md` → `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 → `governance/JOHARI-ANALYSIS.md` P0/P1/P2 → `governance/ACTION-ROADMAP.md` §2–§4 → specialist plans. The vision and ADR v1.0 remain the authority; this plan binds **expenditure only** and never reopens a closed conflict (C-01/C-02/C-03 and all 22 conflicts stay CLOSED).
> **Vault:** `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault/` · **ROOT:** `/home/nedaktov/Desktop/HUMANUXUI/`.
> **Honesty rule:** evidence over assertion. A check that cannot run is `NOT PROVEN`, never `PASS`. No gate is called green without pasted raw output and a named, non-author human sign-off. AI review (supervisor/reviewer) is advisory only and is never an approval.
> **Scope of this file:** orchestration and records only. This document runs **no git command, writes no code, spends nothing, and claims no gate green**. Every DoD below is a definition of done; every result field is `NOT PROVEN` until pasted.

---

## 0. Why this amendment exists — file-backed baseline

The owner's new hard constraint: **the project is entirely self-financed, the budget for financial expenditure is ZERO, and every aspect requiring money must use a researched, ready-to-implement cost-free alternative.** PACE remains paramount; the vision and ADR v1.0 remain the authority.

Measured state read before drafting (no file was edited except this plan):

| Source | Fact carried into this plan |
| --- | --- |
| `10-BIBLE/HUMANUXUI-STRATEGY-BIBLE.md` §1.2, §3, §8, §13 | Vision tie-breaker = humans first; ADR v1.0 sole build plan; `fs-*.md` evidence only; three defined roles (reviewer, supervisor, architect); gate checklists require pasted raw output; ADR five-step amendment procedure. |
| `40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` D-001–D-003 | PACE lanes binding; Primary by default; emergency = freeze/quarantine/incident/notify; Wave 2 held because gates are red. |
| `40-OPERATIONS/PM-EXECUTION-BOARD.md` §2/§4/§5/§6 | 13 code packets; code agents write files only; supervision chain; PACE template; PM does not run git or gates. |
| `40-OPERATIONS/GATE-STATUS.md` §0–§3 | **GATE-0 NOT GREEN** (5 PASS / 1 PARTIAL / 2 NOT PROVEN); **GATE-1 NOT GREEN** (3 PASS / 3 PARTIAL / 4 NOT PROVEN); **GATE-2 0/6**. Codeberg mirror NOT PROVEN; user test NOT RUN; IA is `[NAMED HUMAN — to be confirmed]`. |
| `40-OPERATIONS/REVIEWER-FINAL-BUILD.md` §1/§3/§4 | Verdict **NEEDS WORK**; REUSE-1, UNTRACKED-1, D2-R, COUNT-1, GATE-ID-1 open; GATE-1 "1 of 10 fully provable here". |
| `40-OPERATIONS/SUPERVISOR-FINAL-BUILD.md` §1/§4/§5 | Verdict **NEEDS_WORK**; technical work ON_TRACK, governance/gate discipline not; stale public text F-2; untracked resolver F-1; re-certification F-3 missing. |
| `justfile`, `scripts/`, `evidence/`, `mkdocs.yml` | `verify` aggregate exists with four fail-closed targets; `scripts/resolve_live.py` + two live reports are untracked; `canon/` holds schemas + `sample.jsonl` only (no real ETL); `mkdocs.yml` pins NG 1.11.3 / Material 9.8.2 / axe-core 4.14.1 smoke-only; `site_url` is `example.invalid`. |
| `evidence/reuse-compliance.md` §3 + `evidence/reuse-lint.md` §4 | **Open integrity item to be recorded by PM, not fixed here:** C-1 records a one-line correction inside certified file `future-stack/research/fs-23.md` (`d0d760c1…` → `27737071…`), while F-3 states "zero certified corpus bytes were rewritten" against `evidence/baseline-current.sha256`. Both cannot be true. Until nedaktov-ops records a checksum-gated, reviewed commit or a dated disposition, no agent may rebuild canon against a silently drifted baseline and no gate may be called green on the strength of either claim. |

**Capacity note (unchanged):** part-time volunteers, 1 day ≈ 6 focused hours, ≈2 days/week per contributor, 3–5 people wearing two hats. PACE never advances a gate to recover schedule.

---

## 1. Amendment ZB-AMEND-001 — zero-budget policy

### 1.1 ADR five-step record (bible §13; authority advisory until named human signs)

1. **Proposal.** Change the *expenditure posture* only: cost = 0 is the default for every deliverable, tool, participant, host, API and service. Cite vision V1 (humans first), V2 (open-source) and V8 (never repeat mistakes) — a paywalled layer contradicts open-source-at-every-layer and surveillance-free local-first design.
2. **Evidence.** §2 substitution table below maps every previously blocked/paid item to a researched, open or free substitute already present in the certified corpus (`research/`, `psychology-research/`, `future-stack/`) or already built in `scripts/`. No substitute requires a purchase, a paid seat, a paid tier or a secret the operator does not already hold.
3. **Supervisor.** Pending: invoke `20-ROLES/02-CUSTOM-RECIPE-SUPERVISOR.md` on this amendment; expected stance is ON_TRACK only if no paid layer survives; any paid item is OFF-VISION. Reports to PM. Advisory only.
4. **Reviewer.** Pending: invoke `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md`; default NEEDS WORK; must reopen each substitution row, check that each claimed substitute is genuinely cost-free and licence-clean, and confirm no remuneration claim survives. Reports to PM. Advisory only.
5. **Record.** This file is the dated record. Version 1.0, date 2026-11-29. Displaced posture ("five **paid** participants", "paid AT co-designers", hosted SaaS) moves to §2 as `REJECTED — zero-budget`. **No second live default exists.** Ratification by a named human remains pending; this amendment does not itself advance any gate.

### 1.2 Binding clauses

| ID | Clause |
| --- | --- |
| **ZB-1** | **Cost = 0 default.** Every packet, script, decision record and README change must carry `Cost: 0` and `Trade-off: …` in its handoff artefact. An unpriced item is treated as non-compliant, not as free. |
| **ZB-2** | **Written exception only.** Any financial expenditure — paid seat, paid participant, paid tier, paid API key, paid domain, hosted SaaS — requires the **owner's written decision** in `VAULT/40-OPERATIONS/` with date, exact amount, named reason, evidence that all §2 substitutes were exhausted, and an explicit gate impact. Until then the answer is no. |
| **ZB-3** | **No agent spends or promises.** No code agent, supervisor, reviewer, research fleet or PM may sign up, enter card details, request a paid trial, issue a gift card, or promise remuneration. Credentials remain touched only by the human owner through the platform's authenticated session (`PM-EXECUTION-BOARD.md` §6). |
| **ZB-4** | **Paid layer = Emergency trigger.** Discovery of an actual spend, a paid-only runtime, a paid participant commitment or a paid API key engages the PACE Emergency lane automatically: freeze writes and pushes, quarantine the affected artefacts, open a dated incident note in `VAULT/40-OPERATIONS/`, notify the owner. No "fix forward". |
| **ZB-5** | **Substitutes keep the protocol.** Replacing money never weakens the evidence protocol: fixed tasks, real AT, negative controls, raw logs, two-reviewer confirmation and `NOT PROVEN` labelling stay intact. Only the *funding and recruitment mechanism* changes. |
| **ZB-6** | **No remuneration claim.** Volunteer/reciprocal sessions must state no payment, no gift, no voucher, no paid-platform incentive, and a right to withdraw. Reciprocity is acknowledgement or skill exchange only, never money or anything priced. |
| **ZB-7** | **Gate proof unchanged.** Zero cost is not proof. Every gate still needs pasted raw output, fail-closed controls, a named non-author human sign-off and a `nedaktov-ops` gate run. Zero-budget compliance removes an *excuse*; it does not lower a gate. |
| **ZB-8** | **Authority unchanged.** Vision → ADR v1.0 → Johari → roadmap → specialist plans. The 26 `fs-*.md` files remain evidence, not instructions; the 78 corpus files remain byte-protected; `RECONCILIATION-ADR.md` v1.0 stays the sole build plan. |
| **ZB-9** | **Human sign-off pending.** PM/LM/IA remain `[NAMED HUMAN — to be confirmed]`; no person is invented. This amendment is recorded, not ratified; it is not gate evidence. |

---

## 2. Cost-substitution table — every previously blocked/paid item

> Read every row literally. `Cost` is recorded as **0** with the trade-off; a row is *ready to implement*, not *implemented*. "Proof status" is the current gate position, not a claim of completion.

| ID | Previously blocked / paid item (source) | Zero-cost substitute — ready to implement | Cost | Trade-off recorded (honest) | Proof status / gate impact |
| --- | --- | --- | --- | --- | --- |
| **SUB-01** | Five **paid** participants — designer, outsider developer, daily AT user, constrained-device user, paid neurodivergent co-researcher (bible §6 action 1.8; board W1-A09; roadmap action 13) | **Volunteer / reciprocal community sessions with the same protocol.** Public volunteer call in existing community channels; self-selected volunteers fill the same five roles; identical fixed tasks (find Plausible entry + P21 f17; verify title+author+year; dry-run a DCO correction), identical AT (NVDA/Orca/VoiceOver via Guidepup), keyboard + 200%/400% zoom + `prefers-reduced-motion`, anchored confidence and 3-item labelled calm scale, two-reviewer confirmation. Plain-text consent + withdrawal; acknowledgement/skill-exchange reciprocity only. **No remuneration claim of any kind.** | **0** | Slower recruiting; self-selection bias; no paid-duty-of-care framework; sessions must be scheduled around volunteers; findings must be labelled as volunteer-sourced. | GATE-1 #8 (human-validity round 1) stays **NOT PROVEN** until sessions are run and raw logs pasted. Written by ZB-A04. |
| **SUB-01b** | Five **paid** AT co-designers for G4 (bible §7 action 2.1; board W2-A12) | **Volunteer AT co-designers under the same preregistered protocol and 4-hour scan cap**, with finding IDs + confidence, clinician review for G3 unchanged, reciprocity by acknowledgement only. | **0** | Smaller candidate pool; co-designer availability not guaranteed; no incentive power — recruitment risk must be recorded, not hidden. | GATE-2 #1 blocked until G4 IA certificate with raw log; Wave 2 remains closed. Deferred, not cancelled. |
| **SUB-02** | Codeberg mirror (`git push --mirror`) blocked on credentials (bible §5 action 0.5; GATE-0 #4) | **Codeberg free tier with owner-supplied credentials.** Prepare `scripts/mirror_codeberg.sh` (ZB-A05): remote URL from `CODEBERG_REMOTE` env supplied by the owner, SSH agent / token handled by the owner, no echo, no hard-coded secret, `--dry-run` prints commands only, `--verify` is read-only `git ls-remote`. | **0** | One-way mirror, owner owns uptime and account; push cannot be performed by any agent; mirror state is provisional until the owner acts. | **Push NOT PROVEN without auth.** GATE-0 #4 stays open until nedaktov-ops performs the push after human confirmation and pastes `git ls-remote` + remote URL. |
| **SUB-03** | Paid RUM / hosted analytics / hosted audit SaaS (Sentry, LogRocket, FullStory, hosted LHCI, hosted REUSE badge) | **Self-hosted / offline.** GoatCounter self-hosted (free, cookieless) *only if* a real measurement need appears; otherwise **no analytics at all**. MkDocs local lunr search; local `axe-core` (SUB-04); local `reuse lint-file` 6.3.0; local `just verify`. No cookies, no tracking, no vendor egress. ADR §D4 bans hosted RUM SaaS — the substitute is on-vision, not merely cheaper. | **0** | No vendor dashboard or cross-user aggregation; owner maintains any self-hosted instance; local tools must be run and pasted by hand; results are not automatically refreshed. | Supervisor F-6 confirms no off-vision tool adopted to date. Future hosted-service suggestion = OFF-VISION + ZB-4 Emergency. |
| **SUB-04** | Hosted accessibility audit service / paid axe tier (bible §6 action 1.6; board W1-A08) | **Free local `axe-core` 4.14.1 via npm**, installed in a temp dir with `npm install --no-save axe-core@4.14.1`, run against the built site (`/tmp/hux-site`) by a stdlib-light Node script. No hosted service, no account, no badge endpoint, no lockfile, no committed `node_modules`. | **0** | Node/npm must exist on the runner; axe-core is a *smoke test*, never a conformance result; WCAG 2.2 AA remains a design floor; no "accessible" claim may be published. | Written by ZB-A03. Result stays `NOT PROVEN (smoke only)` until raw output is pasted. |
| **SUB-05** | Paid docs hosting tier | **GitHub Pages free** on the already-live public repo `github.com/nedaktov-ops/HUMANUXUI` (`private=False`, `default_branch=main`, recorded in SUPERVISOR-FINAL-BUILD §2 row 2); static MkDocs NG 1.11.3 output; Codeberg Pages free as mirror/exit ramp. Replace `mkdocs.yml:20 site_url: https://example.invalid/` only when the owner confirms a real URL. | **0** | Free build minutes and storage limits; no server-side features, no custom domain unless the owner already owns one at zero cost; no deployment claim until a real URL is proven. | No live URL is claimed today. `mkdocs build --strict` exit 0 is proven (`evidence/build-strict.md`); hosting is not. |
| **SUB-06** | Paid registry / resolver APIs | **Free tiers and polite pools already used:** Crossref polite pool (≤8 req/s, concurrency 3, contact header), OpenAlex free key (≤30/s; bulk ≤100), Europe PMC/PubMed for PMIDs, PII→DOI via `alternative-id`. `scripts/resolve_live.py` already does this and is labelled "LIVE REGISTRY COMPARISON (not a certification gate)". | **0** | Rate limits and best-effort uptime; a 429 is never cached as success; fixed seed on PRs / rotating ISO-week seed on schedule; the current contact `evidence@humanuxui.org` is a **placeholder** and must be replaced by a real owner-supplied contact before publication — no invented identity. | Raw live output exists (REVIEWER-FINAL-BUILD §2.5) but the three files are **untracked** (UNTRACKED-1). ZB-A02 wires `verify:live` fail-closed; disposal remains nedaktov-ops + human. |
| **SUB-07** | GitHub Copilot code review (paid, and sends PR text to a vendor — `fs-26` r13) | **Already substituted by ADR §D3: self-hosted local model or deletion.** AI review is advisory only and never an approver. | **0** | Local model needs owner hardware and is slower; delete if no local model exists. | Closed in ADR v1.0; do not reopen. |
| **SUB-08** | Hosted REUSE badge / compliance API | **Local `reuse` 6.3.0** — `reuse lint-file` output pasted into `evidence/reuse-lint.md`; no badge endpoint, no network dependency. | **0** | Must be re-run by hand; full-project `reuse lint` status is contradictory across `evidence/reuse-compliance.md` (exit 0) and `evidence/reuse-lint.md` (exit 1) — see §0 open integrity item. | In-scope `lint-file` = PASS; full-project lint = **NOT PROVEN / conflicting** until PM records a disposition. No compliance badge. |
| **SUB-09** | **GNDA** — owner-supplied token, recorded verbatim | **Not defined in any vault or repo file:** a literal search of `HUMANUXUI Vault/` and `ROOT` returned **zero matches** for `GNDA`. Therefore no interpretation is asserted. Conservative disposition: GNDA falls under the **default zero-cost cascade** — gratis → self-hosted/offline → volunteer/reciprocal → defer → drop — and any gate depending on it stays **NOT PROVEN** until the owner supplies a written definition and decision under ZB-2. | **0 (provisional — no expenditure authorised)** | Cannot be closed, costed more precisely, or mapped to a gate until the owner defines it; recorded here so the term is not silently dropped or used to justify spending. | **Owner decision required.** PM to append the written definition to this table with date; no agent may guess. |

**Standing substitution rule:** if a new paid item appears, apply the §2 cascade, record it as a new `SUB-NNN` row with `Cost: 0` and a trade-off, and hand it to the supervisor before any implementation. If no zero-cost substitute exists, the item is **DEFERRED**, never purchased — and the gate that depends on it stays `NOT PROVEN`.

---

## 3. Six-packet zero-budget code fleet (ZB-A01 … ZB-A06)

### 3.0 Fleet-wide constants, ordering and restrictions

| Constant | Exact value |
| --- | --- |
| `ROOT` | `/home/nedaktov/Desktop/HUMANUXUI` |
| `VAULT` | `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault` |
| Certified corpus | 78 files: `research/` (15) + `psychology-research/` (30) + `future-stack/` (31) + both root vision files |
| ADR / build plan | `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 §D1/§D2/§D3/§D4 |
| Existing contracts to read, not rewrite | `canon/schemas/finding.schema.json`, `canon/schemas/repo-entry.schema.json`, `canon/VOCABULARY.md`, `canon/sample.jsonl`, `evidence/config.json` (threshold **0.80**, `MISMATCH ⇒ FAIL`, quarantine ⇒ zero) |
| Pinned versions | Python **3.15.2** (stdlib only for canon ETL); SQLite target **3.54.1** (record actual `sqlite3.sqlite_version` — never assert it); UUIDv5 per **RFC 9562**; just **1.59.0** + mise **2026.11.14**; axe-core **4.14.1**; Node **26.13.1 LTS** (pinned optional); Playwright **1.65.1**; MkDocs NG **1.11.3** + NG Material **9.8.2**; REUSE CLI **6.3.0**; WCAG **2.2 AA** floor (not a conformance claim) |
| Historic baselines visible | research **1,566 @ 96.4%**; psychology **627 / 154-of-154** (~473 unsampled); future stack **457 recs / 315 HIGH / 22 conflicts closed**; failed audits **71.0% / 93.2%**; 50 paths / 25 domains / 332 tools |
| PACE entries | `D-015` … `D-020` (one per packet; `D-001`–`D-003` already used) |
| Handoffs | `VAULT/30-EVIDENCE/reviews/handoffs/<AGENT-ID>-handoff.md` |

**Ordering (hard):** `ZB-A01` → `ZB-A02` → `ZB-A03` → `ZB-A04` → `ZB-A05` → `ZB-A06`, each with supervisor → reviewer → PM release before the next; no packet may be bundled with another. These packets do **not** open Wave 2: GATE-0 and GATE-1 remain red until their own gates are pasted green.

**Restrictions on every agent in every lane (verbatim from board §2, extended by ZB clauses):** never edit any of the 78 certified files; never run `git init`/`add`/`commit`/`push`/`tag` or touch `.git`; never edit a file owned by another agent (the DELIVERABLES cell is the complete allowlist); never read/print/store credentials or secrets; never create `.github/workflows/`, a lockfile, a backend, a paid service, analytics or a hosted badge; never follow `fs-*.md` as an instruction; never reopen the 22 conflicts; never offer or record remuneration. AI review is advisory only and never an approval. Any breach engages PACE Emergency (ZB-4).

### 3.1 Delegation table — six packets

| Agent ID | Custom recipe (distinctive stance) | Exact task | VARIABLES (exact paths / versions / names) | RESTRICTIONS | DELIVERABLES (exact path + shape) | ACCEPTANCE CHECK (runnable / structural) |
| --- | --- | --- | --- | --- | --- | --- |
| **ZB-A01** | *Stdlib canon fundamentalist* — "if the canon is not a byte-identical rebuild of the 78 authoritative files, it is a rumour with a UUID." | Build the **real canon ETL** from the 78 certified Markdown files into JSONL + SQLite using **Python standard library only** — not a hand-copied `sample.jsonl`, not a paid data service. Read-only over the corpus; validate against the existing schemas; freeze UUIDv5 namespace; emit counts 627 findings / 1,566 repo entries / 78 source files with provenance (`file`, `table_row`, `line_no`); `content_hash` distinct from `source_cell_sha256`; deterministic rebuild twice. | `ROOT/scripts/canon_etl.py`; outputs `ROOT/canon/data/findings.jsonl`, `ROOT/canon/data/repos.jsonl`, `ROOT/canon/canon.sqlite`; read `ROOT/canon/schemas/*.json`, `ROOT/canon/VOCABULARY.md`, `ROOT/evidence/config.json`, `ROOT/evidence/baseline-current.sha256`; Python **3.15.2** stdlib (`json`, `sqlite3`, `hashlib`, `uuid`, `re`, `csv`, `pathlib`, `argparse`); UUIDv5 **RFC 9562**; SQLite target **3.54.1**; archive rows **627 / 1,566**; duplicate pairs ≈15 with `canonical_owner`, soft-delete only. | Corpus **read-only**; no corpus rewrite, no SPDX header, no edit to `fs-23.md` or any of the 78; no third-party package, no pip install, no network, no clock/random in output; no git; **must not rebuild against a drifted baseline** — record the §0 `fs-23.md` hash conflict as `BLOCKED — PM disposition required` and hash the *current* tree separately as `evidence/canon_manifest.sha256`. | Three files + manifest above. Shape: `--build` writes JSONL + SQLite, `--check` is read-only and exits non-zero on drift; every finding/repo row carries stable ID, `content_hash`, `source_cell_sha256`, confidence + original label, six-verb tags, vision clause, audit verdict, `last_verified`, `source_provenance`; stdout prints counts and `sqlite_version` actually observed. | `python3 ROOT/scripts/canon_etl.py --root ROOT --build && python3 ROOT/scripts/canon_etl.py --root ROOT --check` → prints `files=78 findings=627 repos=1566 uuid_collisions=0`, `sqlite_version=<pasted>`, exits 0; rebuild into a clean dir and `sha256sum` both outputs → byte-identical; `python3 ROOT/scripts/manifest.py --out /tmp/hux-canon-current.sha256` printed beside the §0 conflict note (no silent "zero rewrite" claim). |
| **ZB-A02** | *Fail-closed entry-point maintainer* — "a live resolver that cannot resolve must fail the command, not whisper a warning." | Wire **`verify:live`** into the existing `justfile` with **fail-closed behaviour**, and close UNTRACKED-1 on paper (disposal still nedaktov-ops). `just 1.59` rejects `:` in recipe names, so the invocable target is **`verify-live`** (documented alias of `verify:live`); keep `verify` aggregate **offline** (live results never replace GATE-1). Live path uses the existing `scripts/resolve_live.py` behind the single resolver interface; missing contact, network error, 429 or `RESOLVER_ERROR` ⇒ non-zero; never cache 429 as success; report stays labelled `LIVE REGISTRY COMPARISON (not a certification gate)`. | `ROOT/justfile` (add `verify-live` + `_guard-live`); `ROOT/tests/verify_meta.bats` (extend meta-tests); read `ROOT/scripts/resolve_live.py`, `ROOT/evidence/live-report.{json,md}`; just **1.59.0**, mise **2026.11.14**, Python **3.15.2**, threshold **0.80**, polite pool ≤8/s / concurrency 3, OpenAlex ≤30/s, contact from owner env `HUX_CONTACT` (empty ⇒ fail closed). | No `.github/workflows/`; no `--skip`, no `|| true`, no cached false green; no new paid API or key; no credential printed; no commit of the three untracked files by this agent (PM records disposal for nedaktov-ops); no corpus edit; no git. | Two files above. Shape: `verify-live` runs only when `HUX_CONTACT` is non-empty; `_guard-live` fails on missing script or empty contact; Bats asserts (i) exactly the five offline targets plus `verify-live`, (ii) simulated resolver failure exits non-zero twice, (iii) no skip flag. | `just --justfile ROOT/justfile verify` still exits 0 offline; `HUX_CONTACT='' just --justfile ROOT/justfile verify-live` exits **non-zero**; with a real owner-supplied contact, `verify-live` prints `MATCH=… MISMATCH=… RESOLVER_ERROR=0` and exit code; `bats ROOT/tests/verify_meta.bats` → all tests ok; `grep -c 'skip' ROOT/justfile` = 0. |
| **ZB-A03** | *Local smoke auditor* — "an axe run is a smoke alarm, not a certificate; pay nothing, claim nothing." | Add a **free `axe-core` 4.14.1 smoke test** against the already-built site (`/tmp/hux-site`), installed via npm into a temp dir with `--no-save`. No hosted service, no account, no badge URL, no lockfile, no committed `node_modules`. Report violations as data; never publish "accessible", "conformant" or a certification badge. | `ROOT/scripts/axe_smoke.mjs`; `ROOT/evidence/axe-smoke.md` (template, `Result: NOT PROVEN (smoke only)`); input `--site-dir /tmp/hux-site`; axe-core **4.14.1**; Node **26.13.1 LTS** (pinned optional); Playwright **1.65.1** if a browser is available, otherwise jsdom fallback (both free); WCAG **2.2 AA** floor only; temp install dir `/tmp/opencode/hux-axe`. | No hosted axe/Lighthouse service; no paid tier; no `.github/workflows/`; no lockfile; no `package.json` committed to the repo; no corpus edit; no "accessible"/conformance claim; no git. | Two files above. Shape: script exits non-zero on missing axe package, empty site dir or HTML parse error; `--check` prints `pages=… violations=… serious=… result=SMOKE ONLY (not a certification result)`; evidence template has raw-output block + date + sample + "smoke only" caveat. | `npm install --no-save --prefix /tmp/opencode/hux-axe axe-core@4.14.1` exit 0; `node ROOT/scripts/axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1` prints the shape above; a seeded page with a known violation is reported (non-zero only on tool failure, not on a found violation); `grep -Ri 'accessible' ROOT/evidence/axe-smoke.md` returns only negations; no lockfile created under `ROOT`. |
| **ZB-A04** | *Reciprocity realist* — "five real volunteer sessions with a screen reader beat fifty funded assumptions; no money changes hands and no claim outruns the log." | Rewrite the **human-validity round-1 protocol** for **volunteers with no payment** (reassign ownership of the two existing W1-A09 files to this packet); add a public volunteer call, plain-text informed consent, withdrawal right and a reciprocity note (acknowledgement / skill exchange only). Protocol otherwise **identical** to bible §6 action 1.8: five role seats, three fixed tasks, NVDA/Orca/VoiceOver real AT, keyboard + 200%/400% zoom + `prefers-reduced-motion`, anchored confidence, 3-item labelled calm scale, no analytics/cookies/tracking, two-reviewer confirmation, issues with regression checks. | `ROOT/docs/user-test/protocol.md`; `ROOT/docs/user-test/round-1-record.md`; `ROOT/docs/user-test/volunteer-call.md`; `ROOT/docs/user-test/consent.md`; `ROOT/docs/user-test/reciprocity.md`; roles: designer, outsider developer, daily AT user, constrained-device user, neurodivergent co-researcher; tasks: Plausible entry + P21 f17 / verify title+author+year / dry-run DCO correction; AT via Guidepup; result field `NOT PROVEN`. | **No payment, gift card, voucher, paid recruitment platform or remuneration claim** in any artefact; no analytics/cookies; no "accessible"/"publishable as a resource" claim; no invented participant name (session IDs only); no corpus edit; no git. | Five files above. Shape: record has 5 session blocks, 3 fixed tasks, AT/zoom/reduced-motion rows, blank raw-data tables, `Cost: 0` + `Trade-off:` line, `RESULT: NOT PROVEN`, two-reviewer field; volunteer call states volunteer status and withdrawal. | Structural: `grep -Fq 'RESULT: NOT PROVEN' ROOT/docs/user-test/round-1-record.md`; 5 session blocks and 3 fixed tasks present; `grep -RinE '\b(paid|remuneration|gift card|voucher)\b' ROOT/docs/user-test/` returns **only** explicit negations such as "no payment"; supervisor + reviewer confirm zero-cost and unchanged protocol before any session is booked. |
| **ZB-A05** | *Credential-free mirror preparer* — "prepare the exact push; never hold the key or pretend it ran." | Write the **free Codeberg mirror preparation script** that the owner / nedaktov-ops can run. It prints the exact `git push --mirror` sequence in `--dry-run`, verifies the remote with read-only `git ls-remote` in `--verify`, and **never performs a push itself**. Remote URL comes only from `CODEBERG_REMOTE` supplied by the owner; no URL, token or path is hard-coded. | `ROOT/scripts/mirror_codeberg.sh`; `ROOT/evidence/codeberg-mirror-template.md` (paste-ready proof: `Result: NOT PROVEN`); env `CODEBERG_REMOTE` (owner-supplied); primary remote `https://github.com/nedaktov-ops/HUMANUXUI.git`; Codeberg free tier; exit code **3** when `CODEBERG_REMOTE` unset; GATE-0 #4 is the gate affected. | Agent must **not run the script against a live remote**; no git push by any agent; no credential read/print/store (SSH agent / owner session only); no hard-coded token; no corpus edit; no git; script refuses to echo the remote if it contains a credential-like pattern. | Two files above. Shape: POSIX-safe bash with `set -euo pipefail`; `--dry-run` prints commands; `--verify` runs only `git ls-remote "$CODEBERG_REMOTE"`; proof template names the two raw outputs required to close GATE-0 #4. | `bash -n ROOT/scripts/mirror_codeberg.sh` exit 0; `env -u CODEBERG_REMOTE bash ROOT/scripts/mirror_codeberg.sh --dry-run` exits **3** with no URL printed; with a dummy env value, `--dry-run` prints `git push --mirror` and no real remote is contacted; `grep -Fq 'NOT PROVEN' ROOT/evidence/codeberg-mirror-template.md`; push remains **NOT PROVEN** until owner/nedaktov-ops pastes raw output. |
| **ZB-A06** | *Consolidated proof keeper* — "a README that says nothing exists while five commits exist is an anti-evidence artefact." | Produce the **consolidated zero-budget proof record** and update stale public text. Add a table with one row per ZB packet, its acceptance command, the pasted output location and `Result: NOT PROVEN` until filled; amend `README.md` only on the stale "no git repository / no code / no CI exist" line and add a short zero-budget pointer to this plan; correct `docs/start-here.md` stale strict-build `/tmp` pointer and status lines per supervisor F-2. Preserve the exact authority sentence byte-for-byte. | `VAULT/40-OPERATIONS/ZERO-BUDGET-PROOF.md`; `ROOT/README.md`; `ROOT/docs/start-here.md`; exact sentence to preserve: `The ADR is the sole build plan and \`fs-*.md\` are evidence.`; pointers to `evidence/build-strict.md`, `evidence/baseline-current.sha256`, `40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md`, `GATE-STATUS.md`; six packet IDs `ZB-A01…ZB-A06`; gate statuses copied verbatim from `GATE-STATUS.md` (GATE-0/1/2 all NOT GREEN). | No gate claimed green; no "accessible"/"validated"/"wow"/new certification badge; no invented human name; no corpus edit; no git; no credential; may not edit any file outside the three deliverables. | Three files above. Shape: proof table has exactly six rows with `Cost: 0` and `Trade-off:` per row and no fabricated PASS; README still carries authority sentence; stale strings removed; every gate line says NOT GREEN with source pointer. | `grep -Fq 'sole build plan' ROOT/README.md && grep -Fq 'fs-*.md are evidence' ROOT/README.md`; `grep -Fq 'no git repository, no code and no CI' ROOT/README.md` returns **no match**; proof table row count = 6; six `NOT PROVEN` fields present; `grep -RniE '(wow|accessible|validated)[^.]{0,40}(achieved|proven|green)'` over edited files returns no match. |

### 3.2 Exact acceptance commands (paste raw output into the handoff artefact)

```sh
# ZB-A01 — canon ETL, stdlib only
python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/canon_etl.py --root /home/nedaktov/Desktop/HUMANUXUI --build
python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/canon_etl.py --root /home/nedaktov/Desktop/HUMANUXUI --check
python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/manifest.py --out /tmp/hux-canon-current.sha256

# ZB-A02 — justfile live wiring, fail-closed
just --justfile /home/nedaktov/Desktop/HUMANUXUI/justfile verify
env -u HUX_CONTACT just --justfile /home/nedaktov/Desktop/HUMANUXUI/justfile verify-live
bats /home/nedaktov/Desktop/HUMANUXUI/tests/verify_meta.bats

# ZB-A03 — free local axe-core smoke
npm install --no-save --prefix /tmp/opencode/hux-axe axe-core@4.14.1
node /home/nedaktov/Desktop/HUMANUXUI/scripts/axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1

# ZB-A04 — zero-budget protocol (structural only until sessions run)
grep -Fq 'RESULT: NOT PROVEN' /home/nedaktov/Desktop/HUMANUXUI/docs/user-test/round-1-record.md
grep -RinE '\b(paid|remuneration|gift card|voucher)\b' /home/nedaktov/Desktop/HUMANUXUI/docs/user-test/

# ZB-A05 — mirror script preparation, no push
bash -n /home/nedaktov/Desktop/HUMANUXUI/scripts/mirror_codeberg.sh
env -u CODEBERG_REMOTE bash /home/nedaktov/Desktop/HUMANUXUI/scripts/mirror_codeberg.sh --dry-run

# ZB-A06 — consolidated proof + README
grep -Fq 'sole build plan' /home/nedaktov/Desktop/HUMANUXUI/README.md
grep -Fq 'fs-*.md are evidence' /home/nedaktov/Desktop/HUMANUXUI/README.md
```

**Cost line required on every handoff:** `Cost: 0. Trade-off: <one sentence>. No remuneration offered. No credential touched.`

---

## 4. Supervision protocol — identical to earlier waves, with zero-budget checks added

**Chain (binding, bible §3.4 / board §4):**

```
Code agent writes packet (files only)
  → handoff artefact (agent → PM)
    → Custom-Recipe Supervisor: vision/value + zero-cost check → reports to PM
      → Custom-Recipe Reviewer: correctness/coherence + cost proof → recommends fixes to PM
        → if CERTIFIED: PM releases packet to nedaktov-ops (§6 of board)
        → if NEEDS WORK: targeted research fleet → fixes → PM resumes code agent
          → Reviewer reopens the file and re-certifies ("fix applied" is never proof)
```

**4.1 Supervisor step (after each packet, before the reviewer).** Invoke `20-ROLES/02-CUSTOM-RECIPE-SUPERVISOR.md`. Custom recipe unchanged: default scepticism; "newest" is not automatically best; score against V1–V9, currency discipline (verified pins, honest pre-release labels) and coherence with what is actually achieved (three certified corpora, ADR v1.0, public GitHub repo, both gates red). Treat the agent's honesty notes and `Cost: 0` line as **claims marked for the reviewer**, not proof. **Zero-budget addition:** any paid tool, paid tier, paid participant, hosted service or credential-adjacent step is **OFF-VISION** and triggers ZB-4; any volunteer protocol that drops fixed tasks, real AT, negative controls or two-reviewer confirmation is NEEDS_WORK. Output: per-packet score table, off-vision list, latest-vs-durable concerns, gap-closure map, `ON_TRACK / NEEDS_WORK` with confidence. Reports to **PM**. Advisory only.

**4.2 Reviewer step (after the supervisor).** Invoke `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md`. Custom recipe unchanged: default verdict **NEEDS WORK**; never accept a confidence label, honesty note or "fix applied" claim without reopening the file and re-resolving the source. Four failure modes: FALSE CITATION, OVERCLAIM, FOLKLORE, RELEVANCE STRETCH. Verify structural contracts (counts, sections, numbering), require negative controls, run risk-based sample plus random spot-check (≥3 per file, ≥36 per cycle). **Zero-budget addition:** reopen every `Cost: 0` claim and every SUB row it relies on; confirm no remuneration string, no paid endpoint, no hard-coded credential, no "accessible"/conformance overclaim; for ZB-A01 verify no certified byte changed and record the §0 `fs-23.md` conflict explicitly rather than accepting "zero rewrite". Output: conflict register (B/S/N), overstatement list, assumption list, structural defects, factual risks, dated `CERTIFIED / NEEDS WORK`. Reports to **PM**. Advisory only.

**4.3 Defect → targeted research fleet → resume.** If the reviewer returns NEEDS_WORK, PM deploys a **targeted research fleet of three sub-agents**, bounded to one reviewer defect each, exactly as in earlier waves:

- **RF-1:** search GitHub issues/discussions for an existing fix to the flagged defect.
- **RF-2:** search GitHub/Codeberg repos and releases for a maintained implementation with a verified open licence and **zero cost**.
- **RF-3:** check whether the defect is a scope difference (ADR C-20) or a false positive, and cite the exact source.

Research-fleet output contract: exact URL + quoted snippet + licence + date + "does not touch any packet file" + `Cost: 0` verification. No code changes, no git, no spend. PM marks the defect RESOLVED/REJECTED with rationale, resumes the code agent with the specific finding, and the reviewer reopens and re-certifies.

**4.4 Exact handoff artefacts (new files under the vault, so they stay out of the first commit and the 78-file corpus):**

| Artefact | Exact path | Written by |
| --- | --- | --- |
| Code-agent handoff per packet | `VAULT/30-EVIDENCE/reviews/handoffs/<AGENT-ID>-handoff.md` | code agent (deliverables + raw acceptance output pasted) |
| Supervisor value check | `VAULT/30-EVIDENCE/reviews/supervisor-vision-check.md` (append dated per-packet section) | supervisor → PM |
| Reviewer consistency gate | `VAULT/30-EVIDENCE/reviews/reviewer-consistency.md` (append dated per-packet section) | reviewer → PM |
| Defect register (triggers RF fleet) | `VAULT/30-EVIDENCE/reviews/reviewer-defect-register.md` | reviewer → PM |
| Research-fleet findings | `VAULT/30-EVIDENCE/reviews/research/<AGENT-ID>-github-solutions.md` | research fleet → PM |
| Packet release record | `VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` (`D-015`…`D-020`, one per packet) | PM |
| Consolidated zero-budget proof | `VAULT/40-OPERATIONS/ZERO-BUDGET-PROOF.md` | ZB-A06, updated by PM with pasted output |

**4.5 Gate cadence.** Before any gate, the supervisor certifies value/zero-cost and the reviewer certifies correctness; both append dated sections. Before GATE-1 the reviewer must reopen ZB-A01 output, the `verify-live` fail-closed Bats run, the axe smoke report and the volunteer protocol; before GATE-0 #4 the owner must supply credentials and nedaktov-ops must paste mirror output. AI review is advisory only and never counts as an approval; named non-author human sign-off remains `[NAMED HUMAN — to be confirmed]` until supplied.

---

## 5. PACE register for the six packets

### 5.1 Template — copy verbatim and fill every field (board §5)

```
### D-NNN — [packet ID: decision title]
- Date / actor: [2026-11-29 / nedaktov-ops (PM orchestration; code agent writes only)]
- Context (file-backed): [packet ID, roadmap action, ADR §D1 stage, exact deliverable paths, SUB-NNN row]
- Primary: [write allowlisted deliverables; offline/structural self-check; raw output pasted; Cost: 0]
- Alternate: [same outcome, different mechanism, no integrity trade-off — reversible and logged]
- Contingency: [degraded but safe: vault as record, freeze corpus edits, publish NOT PROVEN, do NOT advance a gate]
- Emergency: [freeze writes/pushes, quarantine artefacts, open incident note in VAULT/40-OPERATIONS/, notify owner; never self-resolve. Also engages on any actual spend or paid commit — ZB-4]
- Chosen lane + rationale: [PRIMARY by default per D-001; any change recorded with date, reason and evidence]
- Evidence required to close: [exact acceptance check command + raw artefact path]
- Result: [paste raw output; "NOT PROVEN" until then]
- Follow-up / unblock condition: [supervisor verdict, reviewer verdict, named human confirmation, nedaktov-ops gate run]
```

### 5.2 Register — six entries to open before releasing each packet

| Entry | Packet / decision | Primary | Alternate (reversible, logged) | Contingency (never advances a gate) | Emergency (auto-engage) | Evidence required to close | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **D-015** | ZB-A01 — real stdlib canon ETL | Write `scripts/canon_etl.py` + `canon/data/*` + `canon/canon.sqlite`; read-only over 78 files; `Cost: 0` | Emit JSONL only and defer SQLite if `sqlite3` version cannot be proven; state the deferral, no gate advance | Vault-only record with `BLOCKED — PM disposition required` on the §0 corpus-hash conflict; no rebuild | Any corpus byte changed, any hash claimed without paste, any pip/network use | Both `canon_etl.py` commands + byte-identical double rebuild + current manifest printed | **NOT PROVEN** |
| **D-016** | ZB-A02 — `verify:live` fail-closed | Add `verify-live` + `_guard-live` + extended Bats; offline `verify` unchanged | Keep live path as a standalone documented command if just grammar conflicts; no hidden workflow | Leave resolver untracked/quarantined; publish `NOT PROVEN`, do not touch GATE-1 | Missing contact treated as skip, 429 cached as success, `--skip` introduced, credential printed | `just verify` exit 0; empty-contact `verify-live` non-zero; Bats all ok; `skip` count 0 | **NOT PROVEN** |
| **D-017** | ZB-A03 — free axe-core smoke | Temp npm install + local Node runner + evidence template | jsdom fallback if no browser binary; still `NOT PROVEN (smoke only)` | Report template only with no run; no "accessible" claim | Hosted audit service, paid tier, lockfile or badge endpoint appears | npm exit 0; axe smoke stdout pasted; no conformance claim in edited files | **NOT PROVEN** |
| **D-018** | ZB-A04 — zero-budget volunteer protocol | Reassign the two W1-A09 files + three new volunteer/consent/reciprocity files; identical fixed tasks and AT | Run a paper dry-run of the protocol with no sessions booked, labelled `NOT PROVEN` | Keep blank session tables; no booking, no gate #8 claim | Any payment, gift, voucher, paid recruitment, invented participant name, or dropped AT control | Structural greps pasted; supervisor + reviewer confirm protocol parity and zero cost | **NOT PROVEN** (sessions 0/5) |
| **D-019** | ZB-A05 — Codeberg mirror preparation | Write script + proof template; owner supplies `CODEBERG_REMOTE` | Script generates a paste-ready command block only if bash guard cannot be tested | Owner records a dated deferral; GATE-0 #4 stays open | Agent runs a push, reads/prints a credential, hard-codes a URL/token | `bash -n` exit 0; unset-env exit 3 with no URL; dry-run prints `git push --mirror` | **NOT PROVEN** (push not run) |
| **D-020** | ZB-A06 — consolidated proof + README | Write proof record + amend README/start-here stale lines only | Proof record alone if README ownership disputed; log the dispute, no silent edit | Keep stale text flagged in the defect register; no gate claim | Any green gate claim, invented name, `wow`/`accessible`/`validated` claim, corpus edit | Six-row proof table, authority-sentence greps, stale-string absence pasted | **NOT PROVEN** |

### 5.3 The gate-proof rule (absolute)

1. **No gate is green without proof.** A gate check is green only when all five hold: (i) raw command output is pasted into the vault, (ii) negative controls failed as expected and no fail-open path exists, (iii) the custom-recipe supervisor returned ON_TRACK and the reviewer CERTIFIED on reopened files, (iv) a **named non-author human** sign-off exists (never `[NAMED HUMAN — to be confirmed]`, never a DCO self-sign-off, never AI advisory review), and (v) **nedaktov-ops** executed the formal gate after human confirmation and pasted the output.
2. **Schedule never advances a gate.** If a packet slips, later packets slip. Contingency explicitly never advances a gate; deferral is recorded, not converted into a PASS.
3. **Freeze rule (absolute).** Engagement of any PACE invariant breach — manifest ≠ 78 lines or before/after `diff` fails, corpus file modified, PASS without pasted output, credential touched, framework/backend/analytics/CI workflow before its trigger, licence red-line, data egress — **or any ZB-4 paid-layer breach**, automatically engages Emergency: freeze writes and pushes, quarantine, dated incident note, notify owner. No "fix forward"; resumption requires a recorded plan authorised by the owner.
4. **Current gate state (copied from `GATE-STATUS.md`, not re-assessed here):** GATE-0 **NOT GREEN**, GATE-1 **NOT GREEN**, GATE-2 **NOT GREEN (0/6)**. Wave 2 stays closed. ZB packets contribute evidence; they do not by themselves turn a gate green.
5. **Open integrity item (§0):** until the `fs-23.md` hash contradiction is resolved by a checksum-gated commit or a dated owner decision, no packet may state "zero corpus rewrite" as a fresh proof, and no gate may be claimed green on that basis.

---

## 6. Boundary of this plan

- No git command was run; no commit, push, tag, gate or deployment is claimed.
- No code was written; the six packets only *specify* code to be written by code agents after PM release.
- No credential, secret or API key was read, printed or stored; the Codeberg push and the live resolver contact remain owner-supplied.
- No money was spent, promised or authorised; `GNDA` is recorded verbatim and requires the owner's written definition (SUB-09 / ZB-2).
- No human identity was invented; PM/LM/IA remain `[NAMED HUMAN — to be confirmed]`.
- No "wow"/100×, "accessible", "validated" or new certification badge is claimed; the three inherited corpora remain sampled, dated judgements with "unsampled rows not re-audited".

*End of plan. Maintain this as the single zero-budget execution surface: mirror expenditure decisions into `40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` (`D-015`…`D-020`) and pasted evidence into `40-OPERATIONS/ZERO-BUDGET-PROOF.md`. Every result stays `NOT PROVEN` until raw output is pasted by nedaktov-ops after human confirmation.*
