# ADR-RC-000: Reconciled Future-Stack Decision Record (HUMANUXUI)

## Status

**Accepted — authoritative. Version 1.0 · 2026-11-29.** Supersedes every conflicting recommendation in `future-stack/research/fs-01.md` … `fs-26.md`. Owner: reconciliation architect. Amendment rule: §Amendment procedure.

---

## AUTHORITATIVE RESOLUTION — read this first

> **This ADR is the single authoritative resolution of the HUMANUXUI future-stack research fleet. Where any `fs-*.md` recommendation conflicts with this ADR, this ADR wins.** A builder follows this document only; the 26 research files are evidence, not a build plan. Each superseded recommendation must carry the exact note `SUPERSEDED — see RECONCILIATION-ADR.md` (§Correction instructions). Conflicts that are **scope differences** (C-20) or **unstated preconditions** (A-01…A-10) are not contradictions: they are handled by adding banners, not by supersession. No claim here was re-researched; this record adjudicates the evidence already gathered in `reviewer-consistency.md` and `supervisor-vision-check.md`.

**Override index — exact file + recommendation superseded by this ADR:**

| File | Superseded rec # | File | Superseded rec # |
| --- | --- | --- | --- |
| fs-01 | r3, r4, r15, r17 | fs-14 | r14 |
| fs-02 | r1 (reword), r3, r4, r10, r13 | fs-15 | r4 |
| fs-03 | r1, r15 | fs-16 | §6 checks (banner only) |
| fs-04 | r1, r16 (r3/r7 retained with caveat) | fs-17 | none |
| fs-05 | r1 | fs-18 | none (banner only) |
| fs-06 | r3 + headline | fs-19 | none (banner only) |
| fs-07 | r2, r3, r10, r15, adoption step 12 | fs-20 | r10 |
| fs-08 | r15 (version), r18 | fs-21 | r13, r16 |
| fs-09 | r6, r10, r11, r15, r23 | fs-22 | none (deferred) |
| fs-10 | r4, r5, r16 | fs-23 | none (cosmetic meta-paragraph) |
| fs-11 | r2 (scope/Starlight framing) | fs-24 | r9 (r1–r13 banner only) |
| fs-12 | r4, r15 | fs-25 | none |
| fs-13 | r5, r8 (r7 clarified) | fs-26 | r13 |

---

## Context

The fleet of 26 research files is disciplined but not jointly shippable. `reviewer-consistency.md` found **22 conflicts** (3 foundation blockers, 9 substantive, 10 version/status), 12 overstatements, 10 unstated assumptions and 12 factual risks; it certified the evidence gate as strong but withheld a "jointly shippable" verdict. `supervisor-vision-check.md` rated all 26 files HIGH VALUE / ON_TRACK but found **two individually off-vision recommendations** that must be struck or substituted before build, and three un-ratified integration splits. The Vision (line 14) fixes the constants: an **open-source GitHub repo**, human-first, anti-surveillance, local control, reversibility, "no recycled recipes", "holy shit this is impressive". `00-spec.md` fixes the reality: **no git, no code, no README, no LICENSE, no CI**. This ADR is the integration pass both reviewers called for; it does not re-open settled evidence.

---

## Decision

### D1. The single coherent primary stack, by stage

#### Stage 0 — day one, no code yet (all 26 files agree)

- **Stored source of truth:** CommonMark 0.31.2 + GFM 0.29 pipe tables in Git 2.56.1, **no vendor extensions in stored files**; JSON Schema 2020-12 contracts; MADR 4.0.0 ADRs in `docs/decisions/`.
- **Licensing / governance:** code Apache-2.0 or MIT; prose CC BY-SA-4.0; data CC0-1.0; **DCO 1.1, no CLA**; REUSE spec 3.3 / CLI **6.3.0** (C-07).
- **Forge:** **GitHub primary** (Vision line 14) with GitHub Actions as the enforcement substrate; **Codeberg as a git-level `git push --mirror` mirror only**; Forgejo self-host as the exit ramp (C-02). "Canonical" is recorded socially in ADR-0001, with fs-07's governance warning attached.
- **Bootstrap sequence:** `git init` → README → LICENSE(S) → CONTRIBUTING → SECURITY → AGENTS.md → ADR-0000 → commit both corpora **unchanged**. **No framework, no site generator, no backend, no database before this exists.**
- **Publisher decided here, installed at first publish (C-01):** MkDocs NG **1.11.3** + NG Material **9.8.2** — zero content rewrite of the 47-file, 5,604-pipe-line, zero-frontmatter corpus; Node-free; offline search; built-in `llms.txt`/`.md` twins.

#### Stage 1 — the evidence gate (strongest cross-file consensus; adopt unchanged)

- One `just verify` command; `just` 1.59.0 + `mise` 2026.11.14; GitHub Actions with SHA/workflow-lockfile pinned actions.
- **Crossref → OpenAlex → Europe PMC/PubMed** resolvers; compare **title + author surnames + year** against the in-file claim — never "HTTP 200 means true"; mandatory **negative controls**; `NOT_FOUND`/`NO_MACHINE_ID` quarantine; **never fail open**.
- **≥80%** relevance floor via `(PASS + 0.5×WEAK)/total`; **independent re-auditor who is not the author**; ≥3-finding-per-file random spot-check; "correction applied" is never proof.
- Derived rebuildable canon: JSONL + SQLite **3.54.1** (`@sqlite.org/sqlite-wasm@3.54.1-build1`, C-22), stable IDs (UUIDv5, RFC 9562), Parquet snapshots; **Python 3.15.2 + Pydantic 2 + markdown-it-py** ETL (C-03).
- Supply-chain floor at first lockfile: CycloneDX 1.7 primary / SPDX **3.0.1** export; SLSA **v1.2** Build L2, level stated honestly (C-05/C-06); **Dependabot** default, Renovate **45.4.0** only for multi-forge/grouped updates, never both (C-09).

#### Stage 2 — optional layers, each earned by a named trigger

| Layer | Decision | Named trigger | Sources |
| --- | --- | --- | --- |
| Docs publisher | MkDocs NG 1.11.3 + NG Material 9.8.2 (static first, JS progressive enhancement) | First publication | fs-11 (C-01) |
| Interactive island site | **Astro 7.4.x**, optional only; **Hugo 0.170.1** as 10-year single-binary escape hatch | A real interactive-UI requirement, or a reversibility drill | fs-01, fs-04, fs-06 (C-01/C-19) |
| Site basics | WCAG **2.2 AA** floor; axe-core 4.14.1 = smoke test only; real AT (NVDA/Orca/VoiceOver via Guidepup) mandatory before any "accessible" claim; APCA advisory only | Any accessibility claim | fs-03, fs-17, fs-18 (C-12) |
| Discovery | `robots.txt` RFC 9309; Atom 1.0 RFC 4287; sitemap; `/llms.txt` **v2.1 as an informal proposal**; `.md` alternates; JSON-LD 1.1 + schema.org 30.1 | First public site | fs-14, fs-16 |
| JS/TS tooling | TypeScript **7.0.x** on Node **26.13.1 LTS**; `typescript@6.x` only as a transitive peer inside Astro/Vite until embedded tools migrate (single-coexistence sentence, C-04); Vitest 5.1.2 / Playwright 1.65.1 | A real interactive island or shipped CLI | fs-02, fs-04, fs-20 (C-03) |
| Compiled helper | Go **1.27.4** single binary — not the primary language | Measured profiler result: >2 s routine command | fs-01 r15 (reworded), fs-02, fs-04 |
| Local data / sync | None → Dexie/SQLite WASM 3.54.1-build1 + OPFS → Yjs 13.6.x or Automerge 3.5.0 → self-hosted Electric only if Postgres shapes are needed | User-visible interactive state / offline collaboration | fs-04, fs-13 (C-10/C-22) |
| Hosting | GitHub Pages primary; Caddy 2.11.9 self-host proof; Codeberg/GitLab mirrors | Publication; domain + DNS acquired as a Stage-1 prerequisite cost | fs-06 (A-02) |
| Agent access | MCP **2026-07-28** stateless stdio server, read-only tools, `AGENTS.md`; WebMCP/A2A watch only | User demand for agent queries | fs-14, fs-15, fs-16 |
| AI features | Local Ollama/llama.cpp/GGUF, per-checkpoint Apache-2.0 verification, OSAID 1.0 gate, AG-UI approval events, **MIT Llama Chat** as shipped reference; no hosted inference by default | A named human-first AI feature | fs-15 (D3) |
| Measurement | **None at launch**; if needed, self-hosted Plausible CE 3.2.2, opt-in Formbricks/LimeSurvey, aggregate-only | A named decision the metric informs | fs-19, fs-24 (C-20) |
| Long-term integrity | Software Heritage SWHIDs, local ArchiveBox/WARC, scheduled freshness SLOs, signed tags, restic backups; no self-certification | Certification published at all | fs-25 |

#### Deferred (no day-one decision)

- **OpenAPI contract:** publish **3.1.2** as day-one contract with 3.2.1 as a named watch item — but Stage 0 has no HTTP API, so this is deferred until a named external consumer appears (C-11, fs-04 r16 / fs-14 r14 superseded).
- **Release automation:** the whole release-please vs semantic-release choice is deferred until a real package is published; human-reviewed release PR (fs-05/fs-07) preferred on reversibility grounds (C-16/C-21).
- **Codeberg-canonical, Nix/Bazel, Docusaurus, hosted docs SaaS, Starlight/MDX codemod, network-service model** — all deferred or watch-only.

#### Rejected (do not adopt)

False positives explicitly checked and **not** live conflicts: MCP 2026-07-28 vs 2025-11-25, `llms.txt` proposal vs standard, Vercel Hobby disqualification vs deployment. Rejected as foundations: Rust/Zig/Mojo/Bun/Deno "for prestige" (fs-02 anti-hype rule), Next.js as default, WCAG 3 as conformance target, APCA as gate, WASM 3.0/WASI 0.3 as foundation, `llms.txt` as standard, hosted proprietary docs/search SaaS, cloud-only BaaS. See §D4 for the full banned class list.

---

### D2. Conflict register — final resolutions (C-01 … C-22)

Legend: **B** blocker · **S** substantive · **N** version/status nit. "Superseded" names the losing file/recommendation; where a losing claim is retained as a watch item, the watch signal is stated.

| ID | Sev | Final decision | Superseded file / rec | Rationale (one line) | Watch signal |
| --- | --- | --- | --- | --- | --- |
| C-01 | B | **MkDocs NG 1.11.3 + NG Material 9.8.2** day-one publisher; Astro 7.4.x optional island site; Hugo 0.170.1 escape hatch; no Starlight/MDX codemod | fs-01 r3, r4; fs-03 r1 + scope; fs-04 r1; fs-06 r3 + headline; fs-12 r15 | Only fs-11 measured the 47-file, 5,604-pipe-line, zero-frontmatter corpus; others chose a generator without examining it. | A real interactive-UI requirement appears; Hugo/Astro reversibility drill fails. |
| C-02 | B | **GitHub primary** forge + Actions; Codeberg **git-level mirror**; Forgejo exit ramp; record "canonical" in ADR-0001 with fs-07 warning | fs-07 r2, r3, §3; fs-05 r1 (false "already a repo") | Vision names GitHub and 8 of 26 reports' enforcement stack depends on it; git-level mirroring preserves fs-07's governance concern. | GitHub ToS/AI-training change, or repo moved off GitHub. |
| C-03 | B | **TypeScript 7.0.x on Node 26 LTS** for JS/TS tooling; Python 3.15.2 for corpus ETL; Go 1.27.4 conditional single-binary option; no Rust/Zig/Mojo/Bun/Deno for prestige | fs-01 r15 (reword); fs-11 r2 ("Python-only"); fs-04 r3 (clarified) | fs-02 separates "best recent" from "best for THIS project"; fs-04 supplies the concrete TS-7 API caveat. | A profiler result >2 s routine command; embedded tool still pinned to TS 6. |
| C-04 | S | One sentence: pin `typescript@7.0.x` for our tool; allow `typescript@6.x` as transitive peer inside Astro/Vite | fs-02 r1 + §3 retire row (6.x as "rollback bridge") | Both files verify official sources; they answer install-version vs coexisting-version, not the same question. | Embedded tools migrate to TS 7 API → drop peer exception. |
| C-05 | S | **SLSA v1.2**, target Build L2, achieved level stated honestly; fs-02 r13 demoted to watch | fs-02 r13 | fs-08 saw the retirement banners; fs-10/fs-21 independently agree on v1.2. | A target spec is cited as v1.0/v1.1 anywhere. |
| C-06 | S | "SPDX **3.0.1** is current community spec; **ISO/IEC 5962:2021 names 2.2.1**; Ed.2 under publication" | fs-21 r16 (ISO parenthetical) | fs-08 and fs-23 checked ISO directly; fs-21 did not. | ISO Ed.2 publishes → revisit the number. |
| C-07 | N | Pin `reuse` CLI **6.3.0** with REUSE spec **3.3** | fs-09 r15 (6.2.0) | fs-23 gives an explicit release date and pins it in its adoption path. | New official CLI release with spec change. |
| C-08 | N | Do **not** assert an exact "current" Cosign version: "Cosign **v3.x** — pin whatever you actually install (official 3.1.4; Homebrew 3.1.6; aggregator 3.1.5)" | fs-10 r16 (HIGH exact version); fs-09 r23 (exact version) | fs-08 alone reconciled all three sources and admitted the API fetch was unreadable; bundle format is the load-bearing claim. | Official releases page becomes machine-readable. |
| C-09 | S | Pin **45.4.0** if Renovate chosen; **Dependabot** is the GitHub-native default; never run both bots | fs-09 r6, fs-21 r13 (Renovate primary); fs-08 r15 (patch numbers) | fs-05's zero-infrastructure default avoids AGPL-3.0 obligations; corroborated by fs-09/fs-21 on version. | Multi-forge or grouped-update requirement becomes real. |
| C-10 | S | Pin npm **0.6.1** in a lockfile; describe status "**pre-1.0 — treat as alpha for production**" | fs-13 r8 ("stable pre-1.0") | fs-13 explains the registry skew; fs-04's "Alpha" is the safer operational label. | Upstream publishes a 1.0 or retires the package. |
| C-11 | S | Publish **3.1.2** day-one contract; 3.2.1 watch with named trigger; **deferred** until a named external consumer | fs-04 r16 (3.2.1 first); fs-14 r14 (3.2.1 primary) | fs-01 wins on day-one tooling maturity; fs-14 on spec currency; no HTTP API exists at Stage 0. | A named external consumer requires 3.2.1 features. |
| C-12 | N | "W3C Recommendation, **5 October 2023** (editorially updated 12 December 2024)"; conformance target unchanged (2.2 AA) | fs-03 r15 (date) | fs-17 has the original Recommendation date; fs-03 likely cites the editorial update. | WCAG 3 leaves draft — still not a target. |
| C-13 | N | Re-verify and pin **one exact Semgrep version** in the lockfile | fs-09 r11 (1.187.0); fs-10 r4 (1.186.0) | Neither better evidenced; one-week snapshot skew, not a foundation decision. | Next official release changes the pin. |
| C-14 | N | Pin **one CodeQL CLI version**; keep the "major tag vs SHA pin" exception documented | fs-09 r10; fs-10 r5 | One-week snapshot skew; both already agree on the trade-off. | New CLI changelog entry. |
| C-15 | N | Pin scorecard-action **v2.6.0** | fs-08 r18 (v2.5.0) | Three independent files agree on v2.6.0; fs-08 is stale. | New action release. |
| C-16 | N | Pin release-please **17.11.2**, gh **2.106.0**; release automation deferred (C-21) | fs-07 r15 (17.11.1), adoption step 12 (gh 2.105.0) | fs-05 verified later releases individually. | A real package is published → reopen automation. |
| C-17 | N | **Do not pin gitsign**; SSH commit signing is the default | fs-07 r10 (v0.18.0); fs-08 r11 already LOW/watch | fs-08 explicitly refused to resolve a 0.7.1/0.13.0 discrepancy. | A consistent first-party version policy appears. |
| C-18 | S | "Deno is in a Cloudflare transition with explicitly limited long-term maintenance; **not a sole runtime**"; drop "until Oct 2027" | fs-02 r4 (exact date); fs-04 watch rows (reword) | fs-04 has the broader signal; both agree on the actionable conclusion. | First-party policy page produced. |
| C-19 | S | "Astro: MIT, OpenCollective-funded; team joined Cloudflare Jan 2026 (MEDIUM — confirm)"; watch Cloudflare licence/deployment changes | fs-01 r3, fs-03 r1 (governance framing) | fs-04 introduces a material ownership claim the others omit; funding and ownership coexist. | Cloudflare changes Astro's licence/deployment terms. |
| C-20 | S | **Scope difference, not contradiction.** Keep "no backend at Stage 0" as a ship gate; fs-19/fs-24/fs-16/fs-06/fs-17 are Stage 2+ opt-in | none superseded — add banner to fs-19 r2–r4, fs-24 r1–r13, fs-16 §6, fs-06, fs-17 | fs-04/fs-13 scope to day-one value; the others scope to later stages and mostly say so. | A builder reads fs-24's adoption path as stage-zero work. |
| C-21 | N | **Defer** release automation; if forced now, fs-07/fs-05 human-reviewed release PR beats fs-22 fully automated version derivation | fs-22 (semantic-release primary) recorded as rejected option | Both verified; they answer "reviewable PR" vs "automated version" differently; all already defer. | First published package. |
| C-22 | N | Pin `@sqlite.org/sqlite-wasm@3.54.1-build1` (engine **3.54.1**); 3.55.0 news is a watch signal | fs-13 r5 (engine cell), fs-13 r7 (clarify) | fs-01/fs-04/fs-12 agree on 3.54.1; fs-13 itself says pin `3.54.1-build1`. | Official 3.55.0 WASM build actually ships. |

---

### D3. Supervisor off-vision substitutions (strike or substitute before build)

| File | Rec | Off-vision item | Final action |
| --- | --- | --- | --- |
| fs-15 | **r4** | Open WebUI v0.13.5 — `NOASSERTION` source-available licence with branding-preservation clause; v0.13.x agent/Tether egress | **Superseded.** Substitute llama.cpp's **MIT-licensed Llama Chat** as the shipped reference; Open WebUI only as a private, non-shipped study of approval UX with Tether/agent features disabled. |
| fs-26 | **r13** | GitHub Copilot code review — proprietary, paid, sends manuscript text to a vendor; "advisory" does not cure egress | **Superseded.** Delete as written, or replace with a **self-hosted local model**; AI review is never an approver. |

The supervisor's §3C "recommended-but-flagged tensions" (GitHub Actions, Cloudflare/Netlify preview tiers, gitsign, Sigstore public log, TruffleHog egress, Renovate AGPL, MCP Registry preview, Ollama/OpenCode cloud features, copyleft analytics servers, Figma/token registries) are **allowed under spec §47** because warnings are explicit; monitor at adoption, no supersession.

### D4. Banned conflict classes — incorporated unchanged (supervisor §3B)

These are exclusions, not recommendations; the ADR carries them forward as permanent bans. No change from the supervisor's finding.

1. **fs-06** — Vercel Hobby (AI-training clause, arbitration, unilateral removal).
2. **fs-24** — GA4/adtech, session replay, per-user heatmaps, keypress/scroll recording, cookie walls, pre-ticked/hidden reject, personal data in analytics `props`.
3. **fs-15** — hosted AI APIs as primary inference, engagement analytics, webcam emotion inference, Llama 4 Community Licence / Gemma ToU as "open source", autonomous write-access agents.
4. **fs-23** — CLA with copyright assignment, SSPL/Elastic/BUSL, Hippocratic-as-open-source, CC BY-SA on code, AGPL as default.
5. **fs-14** — vendor-proprietary tool formats as primary integration, `window.openai.*` aliases, closed/paid hosted vector index as only query path.
6. **fs-16** — Cloudflare AI Labyrinth, blanket AI-crawler blocks, `robots.txt` as enforcement, `llms-full.txt` dump, trusting UA strings.
7. **fs-25** — closed paid-only link-monitor SaaS, HTTP-200-as-live, ≥10-per-practice quota, single archival copy, self-certification.
8. **fs-05** — Lighthouse/axe-core as dark-pattern or real-AT detectors, auto-merge on green checks, Crossref Metadata Plus, bare `curl -I` as authority.
9. **fs-03** — Next.js as default, RSC for static content, Wix/Squarespace/Webflow-hosted, WCAG 3 as conformance claim.
10. **fs-11** — hosted proprietary docs/search/analytics SaaS, Docusaurus as default, MDX as default authoring.
11. **fs-06** — Netlify old-free-tier budgeting, Cloudflare Pages as default, IPFS = permanent, Arweave as only live host, closed site builders.
12. **fs-19** (flag table) — Vercel Speed Insights, GA4 recipe, Sentry/Datadog RUM SaaS, LHCI `temporary-public-storage`.
13. **fs-18** — proprietary token registry / Figma as only copy, `forced-color-adjust: none`, paid a11y/token SaaS as gate, Storybook 11 beta.
14. **fs-20** — Cypress paid dashboard, cloud-only link checkers/screenshot-diff that upload the corpus, `test.skip`/disabled suites.
15. **fs-22** — hosted commercial decision platforms as canonical record, GitHub Releases as only changelog, permanent `0.y.z`, lowercase `must` in normative docs.

**Open conditions from the supervisor, not yet satisfied:** (i) the two §3A substitutions above are satisfied by D3; (ii) this integration pass ratifies the V1–V9 clause index, one generator and one forge — done here; (iii) the **generative layer** ("unseen-before" interaction concepts, aesthetics/"wow") remains **unmet** and is the vision's sharpest gap — no research file proposes one; (iv) Cloudflare/Netlify ToS for AI-training clauses must be verified before adopting any preview/mirror tier.

---

## Consequences

**Easier:** A builder has one stack, not 26 parallel defaults. The three foundation blockers (docs generator, forge, language) are closed; every version/status nit has one pin or an explicit "do not assert". The evidence gate and accessibility floor — the fleet's strongest work — ship unchanged. Git-level mirroring keeps the Codeberg governance exit ramp without stranding GitHub-native enforcement.

**Harder / accepted costs:** MkDocs NG's bus factor is 1 and its support date is maintainer-stated, not contractual (accept; keep Hugo r4 as escape hatch). Renovate's grouped-update convenience is forgone to avoid AGPL-3.0 obligations. Proprietary/paid review and AI-UI options are dropped even when flagged. Some pins (Semgrep, CodeQL) require a fresh re-verification at adoption rather than being decided here. The generative/"wow" layer is still a document that must be commissioned — this ADR makes the project safe and durable, not yet "holy shit this is impressive".

**Neutral:** Several "conflicts" were scope differences (C-20) or false positives; they are recorded as banners, not re-decisions, so no working code is invalidated.

---

## Alternatives

| Option | Why not adopted |
| --- | --- |
| Astro 7 as day-one publisher (fs-01/03/04/12) | Forces a 47-file frontmatter codemod and a Node runtime for no day-one benefit; not derived from corpus measurement. Retained as optional island site. |
| Hugo as primary (fs-06) | Same corpus-blind choice; retained as 10-year single-binary escape hatch. |
| Codeberg canonical, GitHub mirror-only (fs-07) | Strands 8 of 26 reports' enforcement stack and contradicts Vision line 14; retained as git mirror. |
| TS 7 clean single version (fs-02 as originally written) | TS 7 has no programmatic API; embedded Astro/Vite tools need 6.x today. Coexistence is a fact, not a rollback bridge. |
| Go or Python as primary implementation language | fs-01's Go row is about compatibility guarantees; fs-11's Python-only limits JS richness. Go is conditional; Python is ETL. |
| Merging bots / running Renovate primary | AGPL-3.0 obligations and zero-infrastructure default favour Dependabot. |
| Keeping Open WebUI and Copilot review as "flagged" recommendations | Flagging does not cure a non-OSI licence or manuscript egress; both are struck or substituted. |

---

## Amendment procedure

A future finding updates this ADR **only** through this sequence — no researcher may amend a superseded `fs-*.md` row directly and claim it live:

1. **Evidence.** Submit a dated finding with a live official source and the exact claim it overturns; quote the current ADR row. Version-only snapshot skew is not evidence of a change in kind.
2. **Independent reviewer.** A reviewer who did not author the finding re-checks the source and confirms the conflict is real (not a scope difference or false positive). If it is a scope difference, add a banner instead of amending a decision.
3. **Vision check.** Re-run the supervisor test: open source at every layer, human-first, anti-surveillance, reversible, no recycled recipe. A tool that fails is rejected regardless of currency.
4. **Record.** Bump version and date, add a dated amendment line here, update the affected row(s) in D1/D2 and the override index, and update the `SUPERSEDED — see RECONCILIATION-ADR.md` notes in §Correction instructions. State which prior decision is superseded; never leave two live defaults.
5. **Reversibility.** Keep the displaced decision in §Alternatives with its reason, so a later reversal is cheap.

---

## Correction instructions

A correction fleet applies these mechanically. For every rec number below, insert the exact note **`SUPERSEDED — see RECONCILIATION-ADR.md`** at the start of that recommendation's "Recommended technology / tool" cell (or the section named). Do not delete the row. For "banner only" files, insert a first-line banner instead — these are scope/precondition clarifications, **not** supersessions.

### SUPERSEDED notes (exact file + rec number)

| File | Rec # to annotate | Reason (conflict ID) |
| --- | --- | --- |
| fs-01 | r3 | Astro primary + OpenCollective-only governance → C-01, C-19 |
| fs-01 | r4 | Hugo as "fallback" → retained only as 10-year escape hatch (C-01) |
| fs-01 | r15 | "Go for compiled tooling" → conditional single binary only (C-03) |
| fs-01 | r17 | WASM 3.0 "current spec" wording → "spec release; W3C status unconfirmed" (O-08/F-05) |
| fs-02 | r1 | add TS 6.x coexistence sentence (C-04) |
| fs-02 | r3 | §3 retire row: 6.x is a coexistence requirement, not a rollback bridge (C-04) |
| fs-02 | r4 | Deno "maintenance until October 2027" → drop precise promise (C-18) |
| fs-02 | r10 | WASM 3.0 W3C status wording (O-08/F-05) |
| fs-02 | r13 | SLSA v1.0 → v1.2, demote to watch (C-05) |
| fs-03 | r1 | "Choose Astro 7.4.x" → conditional on future interactive site; governance caveat (C-01, C-19, O-07) |
| fs-03 | r15 | WCAG date → 5 Oct 2023, editorially updated 12 Dec 2024 (C-12) |
| fs-04 | r1 | Astro as day-one publisher → MkDocs NG (C-01) |
| fs-04 | r16 | "write 3.2.1 first" → 3.1.2 day-one watch/deferred (C-11) |
| fs-05 | r1 | "already a GitHub repo" → future-state gate (C-02, O-03) |
| fs-06 | r3 + headline | Hugo primary → escape hatch (C-01) |
| fs-07 | r2 | Codeberg canonical → GitHub primary (C-02) |
| fs-07 | r3 | GitHub mirror-only → Codeberg git mirror (C-02) |
| fs-07 | r10 | gitsign pin → do not pin; SSH signing default (C-17) |
| fs-07 | r15 | release-please 17.11.1 → 17.11.2 (C-16) |
| fs-07 | adoption step 12 | gh 2.105.0 → 2.106.0 (C-16) |
| fs-08 | r15 | Renovate patch versions → 45.4.0 if chosen; Dependabot default (C-09) |
| fs-08 | r18 | scorecard-action v2.5.0 → v2.6.0 (C-15) |
| fs-09 | r6 | Renovate primary → Dependabot default (C-09) |
| fs-09 | r10 | CodeQL CLI → re-pin one version (C-14) |
| fs-09 | r11 | Semgrep → re-pin one version (C-13) |
| fs-09 | r15 | REUSE 6.2.0 → 6.3.0 (C-07) |
| fs-09 | r23 | exact Cosign version → "v3.x, pin what you install" (C-08) |
| fs-10 | r4 | Semgrep → re-pin one version (C-13) |
| fs-10 | r5 | CodeQL CLI → re-pin one version (C-14) |
| fs-10 | r16 | Cosign v3.1.6 HIGH → v3.x / MEDIUM (C-08) |
| fs-11 | r2 | "Python-only" framing + Starlight day-one → Python ETL only; MkDocs NG primary (C-01, C-03) |
| fs-12 | r4 | Pydantic "MIT licence" → licence not verified, MEDIUM (O-01/F-01) |
| fs-12 | r15 | Astro/Eleventy publisher → MkDocs NG; IRI conditional (C-01, A-05) |
| fs-13 | r5 | SQLite engine 3.55.0 → pin 3.54.1-build1 / engine 3.54.1 (C-22) |
| fs-13 | r8 | "stable pre-1.0" → "pre-1.0 — treat as alpha" (C-10, O-05/F-03) |
| fs-13 | r7 | clarification only: pin the build, 3.55.0 is a watch item (C-22) |
| fs-14 | r14 | OAS 3.2.1 primary → 3.1.2 day-one, 3.2.1 watch, deferred (C-11) |
| fs-15 | r4 | Open WebUI → MIT Llama Chat (supervisor §3A) |
| fs-20 | r10 | Hypothesis "commonly MIT" → remove licence claim (O-06/F-04) |
| fs-21 | r13 | Renovate primary → Dependabot default (C-09) |
| fs-21 | r16 | "SPDX 3.0 = ISO/IEC 5962:2021" → delete parenthetical (C-06, O-02/F-02) |
| fs-24 | r9 | GPC "150M+ users" → attribute to GPC site, move to risk column (O-12) |
| fs-26 | r13 | Copilot code review → delete or self-hosted local model (supervisor §3A) |

### Banner / clarification only (NOT superseded)

| File | Banner to insert |
| --- | --- |
| fs-05 (whole report) | "All controls activate after Stage 0 `git init` + GitHub repo creation; no repo exists today." (A-01) |
| fs-06, fs-16 §6, fs-19 r2–r4, fs-24 r1–r13, fs-17 r2 | "Stage 2+ opt-in only — these do not override fs-04/fs-13 Stage 0 no-backend ship gate." (C-20, A-07) |
| fs-11 (scope) | "I treat the full 47-file research corpus, not just the two summary reports, as the published asset." (A-04) |
| fs-11 r2 | label support date "maintainer-stated, not contractual" (O-11) |
| fs-12 r15, fs-18 r5/r6, fs-03 r5/r9 | mark conditional on the C-01/C-03 resolution; React primitives only if a React island is chosen (A-05, A-10) |
| fs-18, fs-20, fs-21 (first line) | "Assumes the TypeScript/Node decision in fs-02 is adopted; if docs stay Python-only, rows X–Y are future/interactive-site only." (A-06) |
| fs-09, fs-10, fs-22, fs-26 | "Native GitHub controls apply only while the repo stays on GitHub (C-02 ADR)." (A-08) |
| fs-02/fs-04 Deno watch rows | state common core only; drop "until Oct 2027" (C-18) |
| fs-23 | remove the trailing `**Final reply contract:**` meta-paragraph before publication (structural nit) |
| fs-01 r61 | split the local `HUMANUXUI Vision.md` out of the "Verified source" URL column (cosmetic) |

---

## Compliance

- **Authority:** this ADR overrides all 26 `fs-*.md` recommendations where they conflict; the override index and §Correction instructions are exhaustive. Builder reads this file only.
- **Note-form exception (R-08/R-09 accepted):** for `fs-13` r7 the exact note is present as a clarification-only marker; for `fs-15` r4 and `fs-26` r13 the D3-specific form `SUPERSEDED — OFF-VISION, see RECONCILIATION-ADR.md §D3` is accepted in place of the generic string because it names the exact clause that substitutes the recommendation. Both forms are compliant.
- **Vision:** human-first, anti-surveillance, open source at every layer, local-first, reversible, no recycled recipe — enforced by §D3 substitutions and §D4 banned classes. The one unmet vision demand (generative/"wow" layer) is declared open, not claimed satisfied.
- **Reality:** no code, no git, no CI at Stage 0; no framework before bootstrap; no backend before a named trigger.
- **Evidence over assertion:** every pin is either adopted from the better-evidenced file or explicitly re-verified at adoption; no "done" without a passing check; independent re-auditor and negative controls preserved unchanged.
- **Reversibility:** GitHub primary keeps a git-level Codeberg/Forgejo exit; MkDocs NG keeps the Hugo escape hatch; displaced options live in §Alternatives.
