# PM Execution Board — HUMANUXUI build programme

> **Version:** 1.0 · **Date:** 2026-11-29 · **Status:** Authoritative delegation board; **planned, not executed**.
> **Author:** PM (delivery manager) under `nedaktov-ops`. **Authority:** vision → `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 → `governance/JOHARI-ANALYSIS.md` P0/P1/P2 → `governance/ACTION-ROADMAP.md` §2–§4 → specialist plans.
> **Vault:** `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault/`. **Project root:** `/home/nedaktov/Desktop/HUMANUXUI/`.
> **Binding rules:** the 26 `fs-*.md` files are **evidence, not instructions**; all 22 conflicts are closed; the ADR is the **sole build plan**; evidence over assertion — a check that cannot run is `NOT PROVEN`, never `PASS`.

---

## 1. Executive directive — what is executed now, and in what order

**What is being executed now:** Wave 0 (Stage 0, Johari P0, roadmap actions 1–6) — provenance first. Specifically the four Wave 0 packets `W0-A01` → `W0-A04`, in that order: root governance text files, the vault/provenance record, the verbatim SPDX licence texts + `ADR-0000`, and the evidence-gate scaffolding. Then Wave 1 (Stage 1, P1, actions 7–16), then Wave 2 (Stage 2, P2, actions 17–20).

**Order is hard:**

```
Wave 0 packets → GATE-0 (8 checks, all pasted) → Wave 1 packets → GATE-1 (10 checks, all pasted) → Wave 2 packets → GATE-2 (6 checks, all pasted)
```

No gate is advanced to recover schedule. If a wave slips, later waves slip. No framework, site generator, backend, database, CI workflow, lockfile, analytics or SPDX tag on any of the 78 certified files before the ADR §D1 named trigger. The 78 files stay byte-identical in the first commit (sha256 manifest = 78 lines; before/after `diff` exits 0). The founder's "wow"/100× demand stays **unmet and unscheduled as a claim** until GATE-2 with measurement attached.

**PACE lane chosen: PRIMARY** (PACE D-001, §5). Primary is the ADR-governed, evidence-first path; it is the only lane that establishes provenance before any other claim. Alternate is the documented fallback (local-only init, defer DCO identity and remotes until the human supplies them) — same provenance outcome, reversible. Contingency and Emergency are defined per packet in §5; Emergency always freezes writes, quarantines artefacts, opens an incident note and notifies the human, and never self-resolves.

**Scope of this board:** 13 code packets (`W0-A01`–`W0-A04`, `W1-A05`–`W1-A11`, `W2-A12`–`W2-A13`). Code agents **write files only**; they do not run `git`, commits, pushes, tags or formal gate runs — see §6.

### 1.1 Path constants and pinned values used in §3 (do not paraphrase)

| Constant | Exact value |
| --- | --- |
| `ROOT` | `/home/nedaktov/Desktop/HUMANUXUI` |
| `VAULT` | `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault` |
| Certified corpus | `research/` (15) + `psychology-research/` (30) + `future-stack/` (31) + `HUMANUXUI Vision.md` + `HUMANUXUI Vision.docx` = **78 files** |
| ADR / build plan | `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 §D1/§D2/§D3/§D4 |
| Governance text set (11 files) | `.gitignore`, `README.md`, `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, `AGENTS.md`, `docs/decisions/ADR-0000.md`, `LICENSES/Apache-2.0.txt`, `LICENSES/MIT.txt`, `LICENSES/CC-BY-SA-4.0.txt`, `LICENSES/CC0-1.0.txt` |
| Pinned stack values | CommonMark **0.31.2**; GFM **0.29**; Git **2.56.1**; JSON Schema **2020-12**; MADR **4.0.0**; DCO **1.1** (no CLA); REUSE spec **3.3** / CLI **6.3.0**; MkDocs NG **1.11.3** + NG Material **9.8.2**; just **1.59.0** + mise **2026.11.14**; SQLite **3.54.1** / `@sqlite.org/sqlite-wasm@3.54.1-build1`; Python **3.15.2** + Pydantic **2** + markdown-it-py; UUIDv5 per **RFC 9562**; WCAG **2.2 AA**; axe-core **4.14.1** smoke only; Atom **1.0 / RFC 4287**; `robots.txt` **RFC 9309**; `/llms.txt` **v2.1 informal proposal**; Hugo **0.170.1** escape hatch; Astro **7.4.x** optional; TypeScript **7.0.x** on Node **26.13.1 LTS**; Vitest **5.1.2**; Playwright **1.65.1**; CycloneDX **1.7** / SPDX **3.0.1** export; SLSA **v1.2** Build L2; Dependabot only (never Renovate + Dependabot) |
| Ratification items (verbatim labels) | similarity threshold **0.80** (not 0.85); `MISMATCH ⇒ FAIL`; quarantine ⇒ zero numerator; V1–V9 clause index; six-verb vocabulary; SLO-3 **89% → ≥95% → ≥99%** |
| Historic baselines to keep visible | research **1,566 @ 96.4%**, 0 FAIL; psychology **627 findings / 154-of-154** re-verified (≈473 unsampled); future stack **457 recs / 315 HIGH / 22 conflicts closed**; failed audits **71.0%** and **93.2%** kept visible; 50 paths / 25 domains / 332 tools |
| Historic errors to plant as controls | **E1** false P03 DOI → `NOT_FOUND`; **E2** sepsis DOI P18 f4 → `MISMATCH` despite HTTP 200; **E3** "Fan & Chen" author error P19 f10/f11 → caught. Open WebUI = `NOASSERTION` licence control |

---

## 2. Delegation table — 13 code packets

> Read each cell literally. `VARIABLES` are exact paths, versions and names; substitute nothing. `RESTRICTIONS` apply to **every** agent in **every** lane: never edit any of the 78 certified files; never run `git init`/`add`/`commit`/`push`/`tag` or touch `.git`; never edit a file owned by another agent (the `DELIVERABLES` cell is the complete allowlist); never read/print/store credentials or secrets; never create `.github/workflows/`, a lockfile, a backend, a database or analytics; never follow `fs-*.md` as an instruction; never reopen the 22 conflicts. AI review is advisory only and never an approval.

### Wave 0 packets — provenance (P0 / Stage 0) — execute first

| Agent ID | Custom recipe (distinctive stance) | Precise task | VARIABLES (exact paths / versions / names) | RESTRICTIONS | DELIVERABLES (exact path + shape) | ACCEPTANCE CHECK (runnable / structural) |
| --- | --- | --- | --- | --- | --- | --- |
| **W0-A01** | *Bootstrap minimalist* — "eleven files, not one more; a governance file that asserts a stack is a recycled recipe." | Write the six prose governance files at `ROOT`, with the exact authority sentence in README and no stack decision beyond the ADR. | `ROOT/.gitignore`; `ROOT/README.md`; `ROOT/LICENSE`; `ROOT/CONTRIBUTING.md`; `ROOT/SECURITY.md`; `ROOT/AGENTS.md`. README exact sentence: "The ADR is the sole build plan and `fs-*.md` are evidence." DCO **1.1**, no CLA. License class: code Apache-2.0 or MIT, prose CC BY-SA-4.0, data CC0-1.0. | No licence text files (→ W0-A03); no `docs/decisions/` (→ W0-A03); no vault files (→ W0-A02); no scripts (→ W0-A04); no corpus edits; no git. | Six files above. Shape: CommonMark; README names GitHub primary, Codeberg git mirror, and states no repo/code/CI exists yet; CONTRIBUTING states DCO sign-off and ≥2 approvals with most-recent-push approver ≠ pusher; AGENTS.md is the single agent config (no shadow files). | `grep -Fq 'sole build plan' ROOT/README.md && grep -Fq 'fs-*.md are evidence' ROOT/README.md && for f in .gitignore README.md LICENSE CONTRIBUTING.md SECURITY.md AGENTS.md; do test -s "ROOT/$f" || exit 1; done` |
| **W0-A02** | *Provenance recorder* — "an action without a dated, file-backed record did not happen; assertion is not evidence." | Create the vault decision-freeze board, append the PACE decision for Wave 0, name the IA distinct from every author, and record ratification/deferral of V1–V9. | `VAULT/40-OPERATIONS/DECISION-FREEZE.md` (new); `VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` (append `D-002`); `VAULT/30-EVIDENCE/SOURCE-INDEX.md` (append provenance pointer only); IA name = a named human, never an author; ADR v1.0; C-01/C-02/C-03 + 22 conflicts = closed. | Must not modify bible, role cards, charter, corpus, root governance files or any `DELIVERABLES` of other agents; no git. | Three files above. Shape: signed task-board table (roadmap action → named human → status), written authority declaration, IA name, V1–V9 ratify-or-defer line, and a `D-002` PACE entry with all four lanes. Result field = `NOT PROVEN` until nedaktov-ops pastes raw output. | Structural: `test -f VAULT/40-OPERATIONS/DECISION-FREEZE.md && grep -Fq 'D-002' VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md && grep -Fq 'NOT PROVEN' VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md`; board has one row per roadmap action 1–20. |
| **W0-A03** | *Verbatim purist* — "a hand-typed licence is a counterfeit; fetch the bytes or ship nothing." | Fetch the four SPDX licence texts verbatim and write Stage-0 `ADR-0000` (MADR 4.0.0) with bootstrap order and exit ramps. | `ROOT/LICENSES/Apache-2.0.txt`, `ROOT/LICENSES/MIT.txt`, `ROOT/LICENSES/CC-BY-SA-4.0.txt`, `ROOT/LICENSES/CC0-1.0.txt` from `spdx/license-list-data`; `ROOT/docs/decisions/ADR-0000.md`; MADR **4.0.0**; REUSE spec **3.3** / CLI **6.3.0** decided, `reuse lint` **not** a GATE-0 item; Forgejo exit ramp + GitHub-ToS watch signal C-02. | No hand-typing licence text; no SPDX headers on the 78 files; no `REUSE.toml`; no git. | Five files above. Shape: ADR-0000 has Status / Context / Decision / Consequences / Alternatives / Compliance / override index; records the REUSE decision and "tag corpus in a later checksum-gated Stage-1 commit". | `for f in Apache-2.0 MIT CC-BY-SA-4.0 CC0-1.0; do test -s "ROOT/LICENSES/$f.txt" || exit 1; done && grep -Fq '## Alternatives' ROOT/docs/decisions/ADR-0000.md && grep -Fq 'Forgejo' ROOT/docs/decisions/ADR-0000.md` |
| **W0-A04** | *Checksum fundamentalist* — "if the manifest is not 78 lines and the diff is not empty, nothing downstream is allowed to call itself proven." | Write the read-only scaffolding scripts that produce and compare the 78-file manifest and check internal links, for GATE-0. | `ROOT/scripts/manifest.py` (hash `research/`, `psychology-research/`, `future-stack/` + append both root vision files → 78 lines); `ROOT/scripts/linkcheck.py` (internal Markdown ref check → 0 broken); `ROOT/scripts/provenance_check.py` (`diff -u before after` wrapper, exit 0 on clean); outputs `/tmp/hux-corpus-before.sha256`, `/tmp/hux-corpus-after.sha256`. | Scripts **read** the corpus only — never write to it; no gate execution; no git. | Three files above. Shape: portable plain Python **3.15.2** standard library; deterministic sorted order (`sort -z` equivalent); clear stdout counts. | `python3 ROOT/scripts/manifest.py --out /tmp/hux-corpus-before.sha256 && test "$(wc -l < /tmp/hux-corpus-before.sha256)" -eq 78 && python3 ROOT/scripts/linkcheck.py --root ROOT` (prints `broken=0`). |

### Wave 1 packets — evidence and shell (P1 / Stage 1) — only after GATE-0 green

| Agent ID | Custom recipe (distinctive stance) | Precise task | VARIABLES (exact paths / versions / names) | RESTRICTIONS | DELIVERABLES (exact path + shape) | ACCEPTANCE CHECK (runnable / structural) |
| --- | --- | --- | --- | --- | --- | --- |
| **W1-A05** | *Fail-closed gatekeeper* — "HTTP 200 is not truth; a gate with no negative control is theatre." | Offline evidence-gate core: structure parser, metadata comparator, controls, spot-check sampler, four verdicts. | `ROOT/scripts/verify_structure.py`; `ROOT/scripts/compare_metadata.py`; `ROOT/scripts/controls.py`; `ROOT/scripts/spotcheck.py`. Verdicts `MATCH`/`MISMATCH`/`NOT_FOUND`/`NO_MACHINE_ID`; `MISMATCH ⇒ FAIL`; Jaccard **0.80**; controls **E1** P03 false DOI→`NOT_FOUND`, **E2** P18 f4 sepsis DOI→`MISMATCH`, **E3** P19 f10/f11 author error; report labelled `NOT PROVEN (offline fixtures)`; no `--skip-verification`. | No live resolver calls (offline MVP only); no `justfile` (→ W1-A06); no corpus edits; no git. | Four files above. Shape: one resolver interface so offline stub and later live implementation are interchangeable without changing verdict shapes; fixed seed on PRs, rotating ISO-week seed scheduled, ≥3 findings/file, ≥36 per cycle. | `python3 ROOT/scripts/controls.py` → prints `E1=NOT_FOUND E2=MISMATCH E3=CAUGHT`; a corrupted fixture makes the script exit non-zero; `python3 ROOT/scripts/verify_structure.py` prints counts 50/25/332. |
| **W1-A06** | *Entry-point minimalizer* — "one command, five targets, no hidden workflow file; if a corrupted fixture still goes green the entry point is a liar." | Write the `justfile` aggregating the verify targets and Bats meta-tests proving non-zero exit on corruption. | `ROOT/justfile`; `ROOT/tests/verify_meta.bats`; targets `verify:structure`, `verify:compare`, `verify:controls`, `verify:meta`, `verify`; tools just **1.59.0** + mise **2026.11.14**; portable plain-script runner for self-hosted runner. | Must NOT create `.github/workflows/` (CI wiring is nedaktov-ops after GATE-0 with human confirmation); no corpus edits; no git. | Two files above. Shape: `just verify` = aggregate of four sub-targets; fail-closed with no skip flag. | `just --justfile ROOT/justfile verify` exits 0 on clean fixtures; `bats ROOT/tests/verify_meta.bats` shows corrupted fixture → non-zero gate exit. |
| **W1-A07** | *Schema conservative* — "a stable ID or a frozen namespace is a promise; never invent a vocabulary the ADR did not ratify." | Canon JSON Schema 2020-12 contracts, frozen UUIDv5 namespace, `content_hash` rule, `VOCABULARY.md`, evidence config. | `ROOT/canon/schemas/finding.schema.json`, `ROOT/canon/schemas/repo-entry.schema.json`; `ROOT/evidence/config.json`; `ROOT/canon/VOCABULARY.md`; UUIDv5 **RFC 9562**; `MEDIUM-HIGH → MEDIUM` (original preserved); V1–V9 ratified index; threshold **0.80**; archive rows stay **627** / **1,566**. | No canon data generation before schema ratification; no `canon/` outputs beyond schemas + vocabulary (rebuild is nedaktov-ops at gate); no corpus edits; no git. | Four files above. Shape: `content_hash` distinct from `source_cell_sha256`; finding record has stable ID, claim, DOI/URL, confidence + original label, replication status, six-verb tags, vision clause, audit verdict, `last-verified`; ~15 duplicate pairs recorded with one `canonical_owner` each and a human-approval flag (data committed later). | Validate a 20-entry sample: `python3 -c "import jsonschema,json; [jsonschema.validate(json.loads(l), json.load(open('ROOT/canon/schemas/finding.schema.json'))) for l in open('ROOT/canon/sample.jsonl')]"` → 0 errors; 0 UUID collisions in sample. |
| **W1-A08** | *Zero-rewrite publisher* — "the corpus is evidence; a site that changes a byte to make a table pretty has destroyed the asset." | MkDocs NG skeleton over unchanged corpus, generated views, honest certification strips. | `ROOT/mkdocs.yml`; `ROOT/docs/start-here.md`; `ROOT/docs/generated/` skeleton (50-path finder, 25-domain finder, 332-tool index, folklore register); `/llms.txt` + `.md` twins labelled **informal proposal**; `robots.txt` **RFC 9309**; Atom **1.0**; sitemap; WCAG **2.2 AA** floor; axe-core **4.14.1** smoke only; MkDocs NG **1.11.3** + NG Material **9.8.2**; Hugo **0.170.1** escape hatch documented. | No rewrite of any of the 78 files; no "accessible" claim; no analytics/cookies/tracking; no hosted proprietary docs/search SaaS; no git. | Files above. Shape: certification strip on every evidence page = score + date + sample size + "unsampled rows not re-audited"; failed audits 71.0% / 93.2% kept visible; no number hand-copied into a hand-written page. | `mkdocs build --strict --site-dir /tmp/hux-site` exits 0; `diff -u /tmp/hux-corpus-before.sha256 <(python3 ROOT/scripts/manifest.py --out /dev/stdout)` exits 0 (zero rewrite); generated counts print 50/25/332. |
| **W1-A09** | *Paid-participant realist* — "five real sessions with a screen reader beat fifty optimistic assumptions; no claim without a raw log." | Write the human-validity round-1 record and protocol for the published shell (not invention patterns). | `ROOT/docs/user-test/round-1-record.md`; `ROOT/docs/user-test/protocol.md`; five **paid** seats: designer, outsider developer, daily AT user, constrained-device user, paid neurodivergent co-researcher; real AT NVDA/Orca/VoiceOver via Guidepup; keyboard + 200%/400% zoom on pipe tables + `prefers-reduced-motion`; 3-item labelled calm scale; anchored confidence; fixed tasks find Plausible entry + P21 f17, verify title+author+year, dry-run DCO correction. | No analytics/cookies/tracking; no "accessible"/"publishable as a resource" claim; no git. | Two files above. Shape: blank raw-data tables with session IDs, task success, capped time, confidence, calm items, issue IDs + regression checks, and a two-reviewer confirmation field. Result field stays `NOT PROVEN` until five sessions are actually run and pasted. | Structural: record has 5 session blocks, 3 fixed tasks, AT list, zoom/reduced-motion rows, and no string "accessible" asserted as a result; `grep -Fq 'NOT PROVEN' ROOT/docs/user-test/round-1-record.md`. |
| **W1-A10** | *Watch-dog with a leash* — "a proposal is a label, never a CI gate; two silent misses are an incident, not a shrug." | Watch-signal cron config, link-rot resolver scaffold, claim register, SLO ratchet, alert path. | `ROOT/scripts/watch.py`; `ROOT/evidence/watch/report.md` (first-report template); `ROOT/evidence/watch/claims.json`; SLO-3 **89% → ≥95% → ≥99%**; proposals llms.txt **v2.1**, WebMCP, WCAG 3, APCA, DTCG labelled watch-only; alert path ntfy → GitHub issue; no corpus DOI minted until archival copies exist. | No corpus edits; no CI gate from proposals; no third-party egress of corpus text; no git. | Three files above. Shape: first-report template has version/ToS, link-rot, licence and claim rows; every proposal row carries the literal `watch-only`; two consecutive misses raise an alert event. | `python3 ROOT/scripts/watch.py --dry-run` prints a report with `watch-only` on every proposal row and exits 0; `grep -c 'watch-only' ROOT/evidence/watch/report.md` ≥ 5. |
| **W1-A11** | *Licence triage auditor* — "`NOASSERTION` is a stop sign, not a footnote; no blocked item ships because it is convenient." | Licence architecture decision + catalogue inventory classification skeleton with negative controls. | `ROOT/docs/decisions/0001-licensing.md`; `ROOT/evidence/licence-inventory.csv` (header + classification rules, not a completed 1,566-row census); three lanes code Apache-2.0/MIT, prose CC BY-SA-4.0, data CC0-1.0; DCO **1.1**; SPDX **3.0.1** export; `BLOCKED` for source-available/fauxpen; Open WebUI = `NOASSERTION` control; instrument permissions PANAS/SUS/PERMA/CSAT table; counts to reach **1,566** repos / **332** tools. | No SPDX headers on the 78 files; no `REUSE.toml`; no release of a starter kit before instrument permissions filed; no git. | Two files above. Shape: decision has Status/Context/Decision/Consequences; inventory has `owner_repo`, `asset_class`, `licence`, `spdx_status`, `blocked` columns and the Open WebUI control row; instrument table has one row per instrument with permission status. | `grep -Fq 'NOASSERTION' ROOT/evidence/licence-inventory.csv && grep -Fq 'BLOCKED' ROOT/evidence/licence-inventory.csv && grep -Fq 'PANAS' ROOT/docs/decisions/0001-licensing.md`; zero `BLOCKED` rows marked `ship=yes`. |

### Wave 2 packets — invention (P2 / Stage 2) — only after GATE-1 green

| Agent ID | Custom recipe (distinctive stance) | Precise task | VARIABLES (exact paths / versions / names) | RESTRICTIONS | DELIVERABLES (exact path + shape) | ACCEPTANCE CHECK (runnable / structural) |
| --- | --- | --- | --- | --- | --- | --- |
| **W2-A12** | *Preregistered skeptic* — "an unmeasured 'wow' is an assertion dressed as delight; kill honestly or measure properly." | Preregistration + smallest runnable prototypes for the three named patterns; commissioning briefs for four HIGH psychology gaps. | `ROOT/invention/preregistrations/{calm-completion,honest-wait,consent-symmetry}.md`; `ROOT/invention/prototypes/` (three throwaway prototypes); `ROOT/invention/briefs/{G1-aesthetics,G2-joy,G3-clinical,G4-at}.md`; n ≥ **24** counterbalanced pairs; 5 think-alouds each; negative control per pattern; 100× publication rule (baseline, ceiling, measurement resolution, re-audit all present); extra three patterns = named follow-on backlog; dignity-violation stop conditions. | Prototypes are throwaway, **not ship claims**; no "wow"/100× claim in any deliverable; no causal overclaim, no AT-conformance or clinical badge; no analytics/cookies; no git. | Files above. Shape: each preregistration has hypothesis, metric, baseline, kill criterion, negative control, stop condition; each brief has one-pass 4-hour corpus scan cap, finding IDs + confidence, clinician review for G3, five **paid** AT co-designers for G4. | Structural: each of 3 preregistrations contains `baseline`, `ceiling`, `negative control`, `kill`; each of 4 briefs contains `4-hour` and `finding IDs`; `grep -R 'holy shit' ROOT/invention/prototypes/` returns 0 matches. |
| **W2-A13** | *Original-tool purist* — "a relabelled axe-core is not an invention; a tool earns its name with a seeded run and a log." | Three original tools with evidence artefacts. | `ROOT/tools/dark-pattern-lint/` (seeded set, zero false positives — not an axe-core/Lighthouse relabel); `ROOT/tools/at-protocol/` (Guidepup NVDA/Orca/VoiceOver, three run logs, uses W2-A12 G4 as input); `ROOT/tools/calm-instrument/` (psychometric reliability note, clear licence — not a web-vitals/Sentry proxy). Bans from ADR §D4: Lighthouse/axe-core as dark-pattern or real-AT detectors, hosted RUM SaaS. | No relabelling existing tools; no proprietary/paid runtime; no corpus edits; no git. | Three folders above. Shape: seeded-pattern output + zero-FP run, three AT logs, reliability report + licence record, each with a `NOT PROVEN`-until-pasted result field. | `ROOT/tools/dark-pattern-lint/run.sh --seeded` prints `false_positives=0`; three AT log files exist and are non-empty; reliability report names a coefficient and sample size (not asserted as validated). |

---

## 4. Supervision protocol — after every completed packet

**Chain (binding, `bible` §3.4):**

```
Code agent writes packet
  → handoff artefact (agent → PM)
    → Custom-Recipe Supervisor: vision/value check → reports to PM
      → Custom-Recipe Reviewer: correctness/coherence → recommends fixes to PM
        → if CERTIFIED: PM releases packet to nedaktov-ops (§6)
        → if NEEDS WORK: targeted research fleet → GitHub solutions → PM resumes code agent
```

**4.1 Supervisor step (after each packet, before the reviewer).** Invoke `20-ROLES/02-CUSTOM-RECIPE-SUPERVISOR.md`. Custom recipe: default scepticism; "newest" is not automatically best; score against V1–V9, currency discipline (verified versions, honest pre-release labels) and coherence with what is actually achieved (three certified corpora, ADR v1.0, no git/code/CI yet). Treat the code agent's honesty notes as **claims marked for the reviewer**, not proof. Off-vision items (proprietary SaaS, data collection, AI-training clauses, closed formats, lock-in, surveillance analytics) are rejected regardless of fashion. Output: per-packet score table, off-vision list, latest-vs-durable concerns, gap-closure map, ON_TRACK / NEEDS_WORK with confidence. Reports to **PM**.

**4.2 Reviewer step (after the supervisor).** Invoke `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md`. Custom recipe: default verdict **NEEDS WORK**; never accept a confidence label, honesty note or "fix applied" claim without reopening the file and re-resolving the source. Failure modes: FALSE CITATION, OVERCLAIM, FOLKLORE, RELEVANCE STRETCH. Verify structural contracts (counts, sections, numbering), require negative controls, run risk-based sample plus random spot-check (≥3 per file, ≥36 per cycle). Never the author of what it audits. Output: conflict register (B/S/N), overstatement list, assumption list, structural defects, factual risks, reconciliation recommendation, dated final line `CERTIFIED` or `NEEDS WORK`.

**4.3 Defect → targeted research fleet → resume.** If the reviewer returns `NEEDS WORK`, PM deploys a **targeted research fleet of 3 sub-agents**, each bounded to one question from the reviewer's defect list:
- RF-1: search GitHub issues/discussions for an existing fix to the flagged defect;
- RF-2: search GitHub repos/releases for a maintained implementation with a verified licence;
- RF-3: check whether the defect is a scope difference (ADR C-20) or false positive, and cite the exact source.

Research fleet output contract: exact URL + quoted snippet + licence + date + "does not touch any packet file". No code changes, no git. PM reads the findings, updates the defect register to RESOLVED/REJECTED with rationale, and only then resumes the original code agent with the specific finding. The reviewer reopens the file and re-certifies — "correction applied" is never proof.

**4.4 Exact handoff artefacts and storage.** All supervision artefacts are **new files under the vault** so they stay out of the git first commit and out of the 78-file corpus:

| Artefact | Exact path | Written by |
| --- | --- | --- |
| Code-agent handoff per packet | `VAULT/30-EVIDENCE/reviews/handoffs/<AGENT-ID>-handoff.md` | code agent (deliverables + acceptance output pasted) |
| Supervisor value check | `VAULT/30-EVIDENCE/reviews/supervisor-vision-check.md` (append dated per-packet section) | supervisor → PM |
| Reviewer consistency gate | `VAULT/30-EVIDENCE/reviews/reviewer-consistency.md` (append dated per-packet section) | reviewer → PM |
| Defect register (triggers research fleet) | `VAULT/30-EVIDENCE/reviews/reviewer-defect-register.md` | reviewer → PM |
| Research-fleet GitHub findings | `VAULT/30-EVIDENCE/reviews/research/<AGENT-ID>-github-solutions.md` | research fleet → PM |
| Packet release record | `VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` (`D-002…D-014`, one per packet) | PM |

**4.5 Gate cadence.** Before GATE-0 the reviewer checks the 10 IA correction spot-checks and the supervisor checks value; before GATE-1 both certify `just verify`, docs zero-rewrite and the user-test record; before GATE-2 both certify the three patterns, three tools and four IA certificates. AI review is advisory only and never counts as an approval.

---

## 5. PACE register template — one entry per packet

PM opens one `D-NNN` entry in `VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` **before releasing each packet**, copying this template verbatim and filling every field:

```
### D-NNN — [packet ID: decision title]
- Date / actor: [2026-11-29 / nedaktov-ops (PM orchestration; code agent writes only)]
- Context (file-backed): [packet ID, roadmap action, ADR §D1 stage, exact deliverable paths]
- Primary: [ADR-governed path: write deliverables to allowlisted paths only; offline/structural self-check; evidence pasted]
- Alternate: [same outcome, different mechanism, no integrity trade-off — e.g. local-only scaffold; reversible and logged]
- Contingency: [degraded but safe: keep vault as record, freeze corpus edits, publish NOT PROVEN, do NOT advance a gate]
- Emergency: [freeze all writes/pushes, quarantine affected artefacts, open incident note in VAULT/40-OPERATIONS/, notify human; never self-resolve]
- Chosen lane + rationale: [PRIMARY by default per D-001; any change recorded with date, reason and evidence]
- Evidence required to close: [exact acceptance check command + named raw artefact path]
- Result: [paste raw output; "NOT PROVEN" until then]
- Follow-up / unblock condition: [supervisor verdict, reviewer verdict, human confirmation, nedaktov-ops gate run]
```

**Freeze rule (absolute):** the moment any PACE invariant is breached — sha256 manifest ≠ 78 lines or before/after `diff` fails, a corpus file was modified, a check reported PASS without pasted raw output, a credential was touched, a framework/generator/backend/database/CI workflow/analytics appears before its named trigger, or a licence red-line/data egress appears — the **Emergency lane engages automatically**: freeze all writes and pushes, quarantine the affected artefacts, open a dated incident note in `VAULT/40-OPERATIONS/`, and notify the human owner. No agent may "fix forward"; resumption requires a recorded plan authorised by the human. Contingency never advances a gate.

---

## 6. PM does not execute — the execution boundary

The PM **orchestrates and records only**. The PM does **not** write application code and does **not** run git or gates.

| Act | Who performs it | Prerequisite |
| --- | --- | --- |
| Write packet files | Code sub-agents (W0-A01…W2-A13), deliverables-only allowlist | Packet released by PM via PACE entry |
| Vision/value check, correctness check, defect research | Custom-recipe supervisor, custom-recipe reviewer, targeted research fleet | Packet handoff artefact exists |
| Approve a packet, record verdicts, update PACE register | PM | Supervisor + reviewer artefacts pasted |
| `git init -b main`, DCO identity, staging by explicit path, first and later commits, `git push --mirror` to Codeberg, tags | **nedaktov-ops**, after the **responsible human confirms the specific action** | All 8 GATE-0 checks green with raw output for first commit; later commits checksum-gated |
| Formal gate runs (`just verify`, `mkdocs build --strict`, 78-file manifest before/after `diff`, SPDX scan, GATE-0/1/2) | **nedaktov-ops**, evidence pasted into the vault | Code written and self-verified by agents; supervisor + reviewer certified |
| Any secret, token, SSH key or credential use | Human owner through the platform's authenticated session | nedaktov-ops never reads, prints, stores or transmits secrets |

Consequences: no agent may run `git` or a formal gate; no agent may claim a task "done" in place of pasted evidence; no commit, push, tag or published badge exists until nedaktov-ops executes it after human confirmation and records the raw output in the vault. The first commit remains the byte-identical 78-file baseline; later corpus changes require their own reviewed, checksum-proven commit.

---

## 7. Packet → action → gate crosswalk (traceability)

| Packet(s) | Roadmap action(s) | Gate evidence contributed |
| --- | --- | --- |
| W0-A01, W0-A02, W0-A03 | 1 (decision freeze), 2 (first commit governance) | GATE-0 #1, #3, #7 |
| W0-A04 | 2 (manifest proof), 3 (link-check) | GATE-0 #1, #2, #5 |
| W1-A05, W1-A06 | 8 (evidence gate offline MVP) | GATE-1 #1, #2, #3, #6 |
| W1-A07 | 7 (canon schema), 8 (config ratification) | GATE-1 #4 |
| W1-A08 | 11–12 (docs skeleton + generated views) | GATE-1 #7 |
| W1-A09 | 13 (human-validity round 1) | GATE-1 #8 |
| W1-A10 | 14 (watch-signal cron) | GATE-1 #9 (watch report) |
| W1-A11 | 10 (licensing architecture + inventory) | GATE-1 #9 (licence/instrument table) |
| W2-A12 | 17–18 (four gaps, three patterns) | GATE-2 #1, #2, #3 |
| W2-A13 | 19 (three original tools) | GATE-2 #4 |

Actions 4 (ADR correction fleet), 5 (forge wiring), 6/16/20 (GATE-0/1/2), 9 (independence/CI wiring) and 15 (re-audit roll) are executed by nedaktov-ops and the defined governance roles, not by these code packets; they are recorded in the vault with raw output before the corresponding gate is called green.

---

*End of board. Keep this the single execution surface: update here first, then mirror decisions into `VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` and `governance/ACTION-ROADMAP.md`. Nothing here is a report of completion — every DoD is a definition of done, and every result is `NOT PROVEN` until pasted.*
