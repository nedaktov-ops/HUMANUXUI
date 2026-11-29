# N08 — Evidence Freshness SLO & Operations Plan

**Agent:** NEXT-STEP N08 (custom recipe: evidence-reliability engineer).
**Date:** 2026-11-29.
**Status:** Proposed operations plan — targets are engineering choices anchored to measured baselines, **not achieved results**. Nothing in this document re-attests the 2026-11-28 certifications.

## What "production" means here

For HUMANUXUI the service whose reliability we govern is **not** a website — it is the *truthfulness over time* of two certified corpora:

- **Research corpus:** 1,566 counted GitHub links across 150 practices, 96.4% relevance, 0 FAIL, certified 2026-11-28 (`research/FINAL-REPORT.md`).
- **Psychology corpus:** 627 findings / 625 unique DOIs across 25 files, 154/154 re-verified *sampled* findings, certified 2026-11-28 (`psychology-research/PSYCHOLOGY-FINAL-REPORT.md`).

Both certifications were **sampled** (72 link fetches; 118 + 36 findings), both name a maintenance backlog, and both are point-in-time snapshots. The JOHARI analysis names exactly this as the dominant unknown-unknown: *"link rot begins immediately"*, *"certification badge outruns evidence"*, *"no provenance or rollback"*. ADR §D1 Stage 2 assigns one row — **Long-term integrity: Software Heritage SWHIDs, local ArchiveBox/WARC, scheduled freshness SLOs, signed tags, restic backups; no self-certification — trigger: "certification published at all"** — and cites fs-25. This plan is the operating manual for that row. Our SLOs measure **evidence freshness, not uptime**: an "error" is a stale, unarchived, dead, or falsely-cited row.

**Governing principles (non-negotiable, from ADR Stage 1 + the two audits):**
1. Never fail open. A checker that cannot run, or a negative control that passes, invalidates the run — no certification is issued.
2. Never self-certify. Any ship/badge claim needs an independent re-auditor who is not the author.
3. Resolution ≠ truth. A working DOI/HTTP 200/archived snapshot proves availability and provenance, not that the causal claim survives. Automation never converts a WEAK row into a PASS because a link works.
4. Preserve history silently replaced. Original URL + archive pointer + signed commit; never overwrite.
5. Evidence over assertion. "Done" means a passing check with printed evidence; a check that cannot run is reported as *not proven yet*.

---

## 1. The SLO set (exact targets, windows, measurement method)

All twelve SLOs from `future-stack/research/fs-25.md` §3, restated as the operating contract. `freshness.json` (committed by the audit jobs, see §2) is the single source of measurement; the published dashboard is generated from it. Counts in the corpus (1,566; 625; 1,566) are counted facts; *targets* below are proposals to be ratified on adoption.

| ID | SLO | SLI — exact measurement method | Target | Window | Breach action |
| --- | --- | --- | --- | --- | --- |
| **SLO-1** | Link re-verification coverage | `count(rows with successful canonical API lookup AND recorded last_verified) / 1566`, computed from `freshness.json` | **100% / 90 d**, with **≥25% of corpus touched each month** so no row >95 d stale | rolling 90 d | Any row >95 d old blocks new "certified" claims; issue opened automatically |
| **SLO-2** | Dead/archived-link detection latency (MTTD) | Days from first `404` / `archived:true` / `disabled:true` / canonical-`html_url` mismatch to status flag written | **median ≤7 d, p95 ≤14 d** (weekly sweep) | rolling 30 d | Any dead row unflagged >14 d → **P1 evidence-integrity incident** |
| **SLO-3** | DOI resolution rate | Unique DOIs resolving via `doi.org` ÷ **625** (check the DOI string, not the cited claim) | **≥95% first quarter → ≥99% steady state** (baseline is 89% machine-resolution) | rolling 30 d, reviewed quarterly | Unresolved DOI → issue within 1 business day; >1% unresolved → **freeze new psychology findings** |
| **SLO-4** | DOI metadata match rate | DOIs where **Crossref AND OpenAlex** agree on title + author surnames + year with the cited row ÷ DOIs checked | **≥97%** (both registries required to agree) | quarterly | Mismatch → human adjudication before publish; **never auto-correct** |
| **SLO-5** | Uncorrected bad-citation budget | Known false DOIs / wrong-author strings present in a public file | **0, permanently** (P03 f9, P18 f4, P19 f10/f11 are the zero-tolerance template) | continuous | Any recurrence → revert to last signed good tag, re-run the recertification gate |
| **SLO-6** | Archival coverage — code | Cited repos with a stored, resolvable **SWHID** ÷ live cited repos | **≥95% within 30 d** of a row being added; **100% of 1,566 by end of Q1** | rolling 30 d | Missing SWHID → row is "unarchived", **not "certified"**; batch Save Code Now run |
| **SLO-7** | Archival coverage — web/DOI | Cited landing pages / DOI records with a Wayback snapshot **or** a local WARC copy ÷ cited URLs | **≥90% within 30 d** | rolling 30 d | Below target → ArchiveBox import of the shortfall before next badge |
| **SLO-8** | Negative-control integrity | ≥2 fake URLs + 1 known-bad DOI per run that **correctly fail** | **100%** — a control that passes invalidates the whole run | every run | Checker declared broken; **no certification until fixed** |
| **SLO-9** | Relevance gate | `(PASS + 0.5 × WEAK) / total`, FAIL counted separately | **≥80% fleet floor**; **≥95% and 0 FAIL** for any newly added batch | per audit + quarterly | Below floor → no ship claim; correction + independent re-auditor rule |
| **SLO-10** | Certification freshness | Published badge states date + sample size + independent sign-off | Re-audit within **30 d of any material table change**, and **≥annually** even if unchanged | rolling 365 d | Stale badge → **remove the badge**, do not merely update the number |
| **SLO-11** | Backup RPO / RTO | Data-loss window / measured time to restore full corpus + audit artifacts | **RPO ≤24 h** (daily encrypted restic + git push), **RTO ≤4 h**; restore drill **100% success** | daily backup, quarterly drill | Failed `restic check` or drill → **P1**; backup unverified until a restore succeeds |
| **SLO-12** | Alert delivery | Time from failed audit job to human-visible notification | **≤5 min** to ntfy/GitHub issue; ack **within 1 business day** | every run | No delivery → the audit is effectively not running |

**Error-budget policy.** Treat *stale or unarchived evidence* as the error budget. Breaching SLO-1 or SLO-6 **stops all new evidence claims** for that cycle; spend the cycle re-verifying and archiving, exactly as feature work freezes when an availability budget is exhausted. Because 1,566 authenticated API calls and 625 DOI lookups are cheap, 100% quarter-end coverage is achievable — the cost is discipline, not infrastructure. The scarce resource is the **independent re-auditor**, not the cron job; budget reviewer time before adding automation.

**Targets are ratchets, not claims.** SLO-3 deliberately starts at the achieved reality (89% machine resolution → ≥95% first quarter → ≥99% steady state). An SLO that begins at 99% when the baseline is 89% is theatre. Ratchet only after two consecutive clean measurement windows.

---

## 2. Scheduled resolver / archive jobs

Three CI workflows on `schedule` (UTC) + `workflow_dispatch` for manual runs, with SHA-pinned actions per ADR Stage 1. Each run writes `evidence/freshness.json`, opens issues for failures, posts to ntfy, and **fails loudly** if a negative control passes or `last_verified` is aging. Cron is best-effort: a missed run is never a pass — two consecutive misses is itself an alert (SLO-12 watch signal).

| Job | Cadence (cron, UTC) | What it does | Controls | Writes |
| --- | --- | --- | --- | --- |
| **A — GitHub canonical sweep** | Weekly `0 6 * * 1` + monthly full-coverage assertion `0 6 1 * *` | Authenticated `GET /repos/{owner}/{repo}` for all 1,566 rows: canonical `html_url`, `archived`, `disabled`, `pushed_at`, `fork`, `license`; follow redirects before declaring rot; backoff on 403/429; ≥25% corpus touched monthly (SLO-1) | 2 fake URLs must 404 | per-row `last_verified`, `status`, canonical URL |
| **B — DOI resolution + metadata** | Monthly `0 7 15 * *` | `doi.org` resolution for 625 unique DOIs; then Crossref `/works/{doi}` **and** OpenAlex; compare title + author surnames + year; Retraction Watch / agency lookup; polite-pool `mailto`, cache locally | 1 known-bad DOI must fail; must not match | resolution + match verdicts, mismatch issues |
| **C — Wayback/WARC coverage** | Monthly `0 8 20 * *` | Wayback Availability API + CDX (`filter=statuscode:200`, bounded `from`/`to` around 2026-11-28) for cited URLs; local ArchiveBox/WARC where coverage short; assert JSON shape in CI (API "subject to change") | known-missing URL control | archive pointers, shortfall list |
| **D — Code archival (enrolment)** | Weekly `0 9 * * 2`, batched | Software Heritage Save Code Now / API for cited repos; store SWHID; verify a sample resolves via documented API (site is behind Anubis — never scrape UI) | known archived origin | SWHID column in manifest |
| **E — Backup + health** | Daily `0 3 * * *` | `restic backup` (encrypted) + `restic check` + `git push` to two independent remotes; monthly `git bundle create ... --all` offsite; quarterly restore drill | `restic check` must pass | `evidence/dr-drill.md`, backup logs |

**Queue discipline:** authenticated APIs only (GitHub token; Crossref polite-pool `mailto`); cache results locally; exponential backoff on 403/429 so throttling is never misread as link rot. A 404 is *deleted or renamed* — follow the API redirect before flagging. Keep CI logic in portable plain `just` recipes + scripts so a self-hosted runner can execute it (JOHARI unknown-unknown: GitHub Actions is proprietary SaaS; the ADR Codeberg/Forgejo exit ramp).

**Manifest.** All checks operate on a generated row-level manifest (YAML/JSONL + SQLite per ADR Stage 1), one entry per repo row and per finding: stable ID (`paths-06-10:7.2:3`, `P18-F4`), original URL, canonical URL, DOI, SWHID (empty at first), Wayback/WARC pointer, `last_verified`, `status` (`live|archived|dead|historical`), confidence, audit verdict. Generate from the Markdown tables — never retype; keep Markdown as the human-readable view.

---

## 3. Dead-repository runbook (a deleted repo is never silently deleted or guessed)

1. **Detect** — weekly job records `404` / `archived:true` / `disabled:true` / canonical-`html_url` mismatch; flag `status: dead-or-archived`; do **not** edit contribution text yet. SLO-2 clock starts.
2. **Alert** — labelled GitHub issue for the row + ntfy push: file, practice ID, row number, observed status (SLO-12).
3. **Recover the artifact** — resolve stored SWHID via Software Heritage (`swh:1:<type>:<hash>`); if none, query Save Code Now / API for the origin and mint one; Vault can build a self-contained bundle. This is what makes disappearance recoverable, not fatal (SLO-6).
4. **Recover the page** — Wayback CDX with `filter=statuscode:200`, bounded `from`/`to`; save the snapshot locally as WARC via ArchiveBox so our copy does not depend on archive.org's goodwill (SLO-7).
5. **Re-audit the claim, not just the link** — a snapshot is historical: re-score under the same rubric (relevance + value, named mechanism). If the mechanism is gone or was never in the archived version, mark WEAK/FAIL and replace with a live alternative or keep with an explicit "historical, not currently implementable" note. This prevents "archived but presented as live" — the exact residue the audit flagged (`mozilla/DeepSpeech`, `coqui-ai/STT`, `pattern-lab/patternlab-node`).
6. **Preserve provenance** — keep the original string *and* the new SWHID/snapshot URL; add `superseded_by` / `archived_snapshot` fields and a signed commit. Never overwrite history.
7. **Re-certify** — an independent re-auditor (not the editor) verifies before any badge refresh (SLO-10).
8. **Learn** — if predictable (known-archived project, canonical-owner drift such as `amzn/` → `style-dictionary/`, `getodk/collect`, `liblouis`), add to the watch list and pre-merge checklist so the next row is caught at contribution time.

---

## 4. Backup & recovery for the evidence corpus

- **Layer 1 — Git provenance:** `evidence/SHA256SUMS` of every research file; signed annotated tags (`git tag -s`, verify with `git tag -v`) bind a "CERTIFIED 96.4%" badge to an exact tree; push to two **independent** remotes (GitHub + Codeberg mirror). A tag proves *who signed which tree*, not that the claims are true — that is what the gate is for. Note: `git bundle --all` covers refs/commits but **not** index, stash, hooks or working-tree state — back those separately.
- **Layer 2 — Encrypted backups:** `restic` v0.20.0 (BSD-2-Clause; pre-1.0, so pin version and test restores) daily to a self-hosted/independent store; keys stored **separately** from the repository; `restic check` after every backup. Monthly `git bundle create backup.bundle --all` offsite. Targets: **RPO ≤24 h, RTO ≤4 h** (SLO-11).
- **Layer 3 — Archival copies (three, never one):** stored **SWHID** (ISO/IEC 18670:2025) for code, local **ArchiveBox** v0.9.77 (MIT; pre-1.0 — pin) **WARC** (ISO 28500:2017) copies for pages/DOI landing pages, and optional Wayback as a third copy. Archive.org's own docs say the API "is subject to change"; a single copy is a single point of failure. Decide deliberately whether ArchiveBox submits to archive.org (third copy) or stays local-only, and document the choice. Do **not** mint a corpus DOI (DataCite/Zenodo) until these copies exist — a DOI promises persistence; without copies the promise is hollow.
- **Proof, not hope:** quarterly restore drill into a fresh directory, measured RTO written to `evidence/dr-drill.md`. A backup that is never restored is not proven. Watch signals: `restic check` failure, a breaking 0.x repository-format change, and backups landing on the same account/region as the source (simulate account loss to test independence).

---

## 5. Alert routing

| Stage | Mechanism | Route | Target |
| --- | --- | --- | --- |
| Primary | **ntfy** v≥2.38.3 (security fix; self-host or unguessable private topic — public relay topics are public) | `curl -d` from the audit job → maintainer device | ≤5 min (SLO-12) |
| Durable record | Labelled GitHub issue per failed row/run | `evidence-integrity`, `needs-reaudit`, `dead-link`, `negative-control-failed` | issue within 1 business day |
| Week-one fallback | GitHub issue only (no ntfy yet) | assigned maintainer | same ack SLA |
| Scale-up (later) | Prometheus Alertmanager v0.35.1 | grouping/inhibition/silences for noisy repeats | adopt only when a quarterly sweep floods attention — over-engineered for one maintainer |

**Rules:** no sensitive data in notifications; a control failure or a missed-schedule alert is **P1** and blocks certification; ack within 1 business day. Automation must never quietly "fix" a claim to make the check green — any commit changing a contribution claim requires an independent re-auditor's sign-off (JOHARI watch signal).

---

## 6. Quarterly re-audit cadence (and the rolling rhythm around it)

| Cadence | Activity | SLO served |
| --- | --- | --- |
| Daily | restic backup + `check`, git push to two remotes | SLO-11 |
| Weekly | GitHub canonical sweep; SH enrolment batch | SLO-1, SLO-2, SLO-6 |
| Monthly | DOI resolution + dual-registry metadata; Wayback/WARC coverage; ≥25% corpus touched; random spot-check (≥3 findings/file) | SLO-1, SLO-3, SLO-4, SLO-7 |
| Quarterly | Full re-verification of all 1,566 links; independent re-audit of all material changes; restore drill; ≥36 psychology findings re-audited; watch-signal review (versions, licences, governance, maintainer health) | SLO-1, SLO-9, SLO-10, SLO-11 |
| Event-driven | Re-audit within 30 d of any material table change; remove badge if stale | SLO-10 |

Work the named backlog first: flag DeepSpeech / Coqui STT as discontinued; reconcile `patternlab-node`; fix the `06–10` first-contributions note; deduplicate canonical-owner drift; keep the two corrected-but-fragile DOIs (`10.1037/0022-3514.81.1.146`, `10.1152/physrev.00041.2012`) under watch. Quarterly watch-signal review also covers the ADR §D2 "latest becomes abandoned" risk (Deno/Bun/Astro/Electric-style ownership moves) — SLOs for maintainer health and licence changes.

---

## 7. Publishing certification status without overclaiming

A badge is a **dated, sampled judgement**, never a census or a permanent claim (JOHARI: *"certification badge outruns evidence"*). Every published status — in README, site, or derived table — must carry all of:

1. **Score + date + sample size + explicit limit**, e.g. *"Research corpus: 96.4% relevance (0 FAIL) — certified 2026-11-28 on a 72-fetch sample; unsampled rows not re-audited this cycle."* and *"Psychology: 154/154 sampled findings conform (of 627 total; ~473 unsampled) — certified 2026-11-28."*
2. **Freshness pointer:** `last_verified` range from `freshness.json` and a link to the generated, dated dashboard (committed Markdown or GitHub Pages — no external service needed). Never let a number appear without its date.
3. **Independent sign-off:** name the re-auditor (not the author) and the signed tag the badge refers to (`git tag -v`). Signing proves identity, not truth — say so.
4. **Stale-badge rule (SLO-10):** if re-audit is >365 d old, or >30 d after a material change, **remove the badge** — do not just bump the number. A badge whose evidence cannot be produced is withdrawn.
5. **Never equate resolution with truth:** keep contested psychology findings contested; archived snapshots labelled historical; WEAK rows WEAK. No auto-promotion because a link works.
6. **No inventing attestations:** this plan inherits the 2026-11-28 certifications and does not re-attest them. Until a fresh independent audit runs with evidence printed, the only honest published date is the inherited one.

---

## 8. Week-one minimal version (Phase 0 — trustworthy base before automation)

Goal: rollback and provenance **before any automation touches the data**. This is a prerequisite of ADR Stage 2's "certification published at all" trigger — do not automate a corpus you cannot roll back.

- [ ] `git init`; single first commit of all 78 files **unchanged** (no rewrite; JOHARI P0).
- [ ] Write `evidence/SHA256SUMS` (`sha256sum` of every research file) and commit it.
- [ ] Create first signed annotated tag `v0-evidence-baseline` (`git tag -s`) with a documented verification command (`git tag -v`); record the re-auditor.
- [ ] Push to **two independent remotes** (e.g. GitHub + Codeberg mirror).
- [ ] From the existing reports, write the inherited certification lines verbatim — score + **2026-11-28** date + sample size + "unsampled not re-audited" — into README. No new badge, no re-attestation.
- [ ] Create `evidence/freshness.json` skeleton with the counted baselines (1,566 links / 625 unique DOIs / 154-of-627 sampled) and empty `last_verified` fields; it is explicitly **not yet a measured SLO**.
- [ ] Open the backlog issues by hand (DeepSpeech, Coqui STT, patternlab-node, `06–10` note, owner drift, two fragile DOIs) and label them `evidence-integrity`.
- [ ] Publish a one-line honest status: *"Certifications inherited from 2026-11-28; automated freshness checks not yet running — not proven."*

**Do not in week one:** mint a corpus DOI (no archival copies yet); install Alertmanager; auto-correct any row; claim any SLO is met. Pick up §2 jobs in the Phase 1→5 order from fs-25 once Stage 0 is committed and the manifest is generated.

---

### Traceability

- **JOHARI-ANALYSIS.md** — time-decay unknown-unknowns (link rot, badge outruns evidence, no provenance/rollback, "latest becomes abandoned") and P0/P1/P2 sequencing.
- **future-stack/research/fs-25.md** — 14 recommendations, 12 SLOs (§3), dead-repo runbook (§4), adoption phases (§6), watch signals (§7), honesty notes (§8).
- **RECONCILIATION-ADR.md §D1** — Stage 1 evidence gate (resolvers, negative controls, ≥80% floor, independent re-auditor, no self-certification); Stage 2 *Long-term integrity* row (SWHIDs, ArchiveBox/WARC, freshness SLOs, signed tags, restic backups; trigger: certification published at all).
