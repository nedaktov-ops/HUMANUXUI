# Supervisor Vision-Check — HUMANUXUI Future-Stack Research Fleet

**Reviewer:** Supervisor, HUMANUXUI future-stack fleet (mission-alignment gatekeeper)
**Date:** 2026-11-29
**Custom recipe:** judge every recommendation against the founding vision and against what the project has actually achieved — not against what is fashionable in 2026. Default to scepticism. "Newest" is not automatically best; a tool that conflicts with human-first / anti-surveillance is a FAIL regardless of how modern it is.

**Read in full for this review:** `HUMANUXUI Vision.md`; `future-stack/00-spec.md`; `research/FINAL-REPORT.md` (exec summary, §7–§9); `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` (exec summary, §6–§11); all 26 files `future-stack/research/fs-01.md` … `fs-26.md`.

---

## 1. Executive verdict

**26 HIGH VALUE · 0 MEDIUM VALUE · 0 LOW VALUE · 0 OFF-VISION files.** Final judgement: **ON_TRACK**, conditional on a short integration pass (§7) before any build claim.

This is an unusually disciplined fleet. Every one of the 26 files:

- reads the vision and both certified corpora, and starts from the stated reality — *two Markdown corpora, no git, no code, no README, no LICENSE, no CI*;
- uses the exact nine-column recommendation table with ≥12 entries, a "do not use / retire" section, a staged adoption path, "what would break this", and honesty notes;
- separates *"best recent"* from *"best durable foundation for THIS project"* and repeatedly declines fashionable options (Mojo, Zig, Bun, Deno as foundations; Next.js as default; WCAG 3 as a conformance target; WASM 3.0 / WASI 0.3 as a foundation; APCA as a gate; llms.txt as a standard);
- names versions from live official sources and honestly marks pre-release/RC/experimental/single-source items LOW or MEDIUM;
- actively *detects and bans* off-vision choices: Vercel Hobby's AI-training clause (fs-06), GA4 / session replay / cookie walls (fs-24), hosted AI APIs and webcam emotion inference (fs-15), source-available "fauxpen" licences and CLA copyright traps (fs-23), vendor-proprietary tool formats and closed vector indexes (fs-14), paid-only link-monitor SaaS and single archival copies (fs-25).

**Where the fleet is weaker:** no agent was assigned cross-file integration. Three conflicts between files remain un-reconciled (§7.1), the vision's *generative* demand — "unseen-before", "holy shit this is impressive", 100x improvement — is still almost entirely unmet (§6.1), and two individual recommendations should be struck or substituted before build (§3A). These are integration gaps, not reasons to reject the research.

**Score key.** VF = Vision Fit (human-first, anti-surveillance, open source, challenge dogma, local control, no recycled recipe). CD = Currency Discipline (verified current versions, honest pre-release/LOW labels). CA = Coherence With Achievement (builds on the 1,566-repo corpus, 627 findings and the two audit gates rather than ignoring them). Each /10.

---

## 2. Per-file score table (26 rows)

| File | Domain | Recs | VF | CD | CA | Verdict | One-line basis |
|---|---|---:|---:|---:|---:|---|---|
| fs-01 | System architecture | 18 | 10 | 10 | 10 | HIGH VALUE | "Boring, standard, replaceable core so the experience can be astonishing"; Git = source of truth, Atom 1.0, JSON Schema, static-first, no trackers; names the 1,566+627 entries and the independent re-auditor. |
| fs-02 | Language choice | 15 | 10 | 10 | 9 | HIGH VALUE | Explicit anti-hype rule; TS 7 + ECMA-2026 + Node 26 LTS as *foundation*, Rust/Zig/Mojo/Go as evidence-gated watch; Mojo and Bun declined on governance/anti-surveillance grounds. |
| fs-03 | Frontend / rendering | 16 | 10 | 10 | 9 | HIGH VALUE | Astro zero-JS + islands, WCAG 2.2 AA (WCAG 3 = draft); Next.js/RSC demoted for Vercel-shaped lock-in and real RCE advisories; novelty explicitly ranked last. |
| fs-04 | Runtime / backend | 18 | 10 | 10 | 10 | HIGH VALUE | "No backend needed" Stage 0, self-hostable Caddy; edge functions rejected as vendor control plane; Bun→Anthropic and Deno→Cloudflare governance flags; Electric Cloud winding-down flagged. |
| fs-05 | CI/CD evidence gate | 20 | 10 | 10 | 10 | HIGH VALUE | Automates the *actual* audit catches (false DOIs, sepsis DOI, "Fan & Chen"): metadata comparison not existence checks, negative controls, fixed vs rotating seeds. Honestly names GitHub Actions' proprietary-SaaS tension. |
| fs-06 | Hosting / deployment | 15 | 9 | 10 | 8 | HIGH VALUE | Catches Vercel Hobby's AI-training/arbitration clauses and retires it; Pi fallback + exit drill. IPFS/Arweave are speculative and Arweave's PoW energy cost is flagged; GitHub-Pages-primary conflicts with fs-07's Codeberg-canonical. |
| fs-07 | Version control / contribution | 18 | 10 | 10 | 9 | HIGH VALUE | Codeberg canonical, GitHub *mirror only* with explicit AI-training warning; DCO not CLA; no submodules; beginner path with no local toolchain beyond a browser and Git. |
| fs-08 | Supply chain | 19 | 10 | 10 | 9 | HIGH VALUE | "Proportionate provenance"; no paid tier; flags public Rekor metadata and TruffleHog's default live-verification egress; Dependabot default, Renovate conditional. |
| fs-09 | Security controls | 23 | 9 | 10 | 8 | HIGH VALUE | Excellent defensive content with no user-data scope, but assumes GitHub is canonical (fs-07 says mirror only) and makes Renovate the default updater against fleet consensus; free-tier/paid-mode splits stated. |
| fs-10 | Secure SDLC | 18 | 10 | 10 | 9 | HIGH VALUE | LINDDUN used specifically to stop HUMANUXUI becoming a data collector; Semgrep local rules with `--metrics off`; hosted SAST/SCA upload rejected; threat model before code. |
| fs-11 | Docs-as-code | 17 | 10 | 10 | 10 | HIGH VALUE | Zero-migration CommonMark/GFM choice grounded in a static scan of all 47 files (5,604 pipe lines); hosted SaaS, MDX conversion and Meta-maintained Docusaurus rejected; bus-factor-1 honestly flagged. |
| fs-12 | Knowledge-base canon | 16 | 10 | 10 | 10 | HIGH VALUE | Directly implements PSYCHOLOGY §11.1/§11.2: stable UUIDv5 IDs, one canonical owner, `duplicate_of`, closed confidence enum, JSON Schema 2020-12; closed warehouse and binary office formats rejected. |
| fs-13 | Local-first data | 15 | 10 | 10 | 8 | HIGH VALUE | "No database needed yet"; files/OPFS/SQLite-WASM and open formats; cloud-only BaaS and Databricks lakehouse rejected; declares its own pro-local bias and labels every pre-1.0/RC item. Mostly conditional future-app territory. |
| fs-14 | Agent interoperability | 19 | 10 | 10 | 9 | HIGH VALUE | MCP 2026-07-28, human-controlled Prompts/Tools, local stdio, robots.txt; vendor-only tool formats and closed vector indexes rejected; corrects the fleet's stale MCP revision; WebMCP/A2A/llms.txt marked proposal/watch. |
| fs-15 | AI tooling | 20 | 10 | 10 | 9 | HIGH VALUE | All inference local/on-device; no cloud account; bans engagement analytics, webcam emotion inference, hosted AI APIs and custom-licence "open-washed" weights; per-checkpoint licence discipline. |
| fs-16 | Agent discovery / crawler policy | 19 | 10 | 10 | 9 | HIGH VALUE | "Discoverable ≠ harvestable"; standards-vs-proposals ledger; rejects Cloudflare AI Labyrinth, blanket bot blocks and treating robots.txt as enforcement; training decision correctly left to the initiator. |
| fs-17 | Accessibility tooling | 17 | 10 | 10 | 10 | HIGH VALUE | axe = ~57% smoke test, never proof; real AT via Guidepup/NVDA/Orca/VoiceOver; WCAG 2.2 AA only; APCA and WCAG 3 watch-only; explicitly closes gap 41.3. |
| fs-18 | Tokens / components | 17 | 10 | 10 | 9 | HIGH VALUE | DTCG 2025.10 stable, Git as source of truth, OS preference wins on-device, contrast/reduced-motion lint in CI; proprietary token registry and paid a11y SaaS as gate rejected. |
| fs-19 | Performance / sustainability | 17 | 10 | 10 | 9 | HIGH VALUE | Enforceable budgets, no visitor tracking; explicitly flags Vercel Speed Insights, GA4 and Sentry/Datadog RUM as data collectors; SWDM v4/SCI reported honestly with model versions. |
| fs-20 | Testing stack | 19 | 10 | 10 | 10 | HIGH VALUE | Tests protect *evidence claims*: certified-number manifest, negative controls, anti-surveillance request assertion in Playwright, "gate itself is tested" meta-tests; no cloud diff service. |
| fs-21 | Reproducibility | 20 | 10 | 10 | 9 | HIGH VALUE | Proportionate baseline (lockfiles, mise, `just`); Nix/Bazel explicitly watch-only *because designers are the audience*; no paid IDE, no self-hosted runners on a public repo. |
| fs-22 | ADR / governance | 18 | 10 | 10 | 10 | HIGH VALUE | V1–V9 vision-clause index and `human-outcome-test` make the tie-breaker checkable; rejects "because everyone uses it" reasoning, hosted decision platforms and silent breaking changes. |
| fs-23 | Licensing / governance | 21 | 10 | 10 | 9 | HIGH VALUE | Three-lane licence architecture, DCO not CLA; rejects copyright-assignment CLAs, SSPL/Elastic/BUSL, Hippocratic-as-open-source, CC BY-SA on code, AGPL as default for a local-first KB. |
| fs-24 | Privacy measurement | 15 | 10 | 10 | 10 | HIGH VALUE | DPO stance: default-off, aggregate-by-design, no session replay; directly tackles the "calm metric" gap with opt-in UMUX-Lite/SEQ + a voluntary calm item; bans cookie walls and personal data in props. |
| fs-25 | Long-term integrity | 14 | 10 | 10 | 10 | HIGH VALUE | 12 SLOs for evidence freshness, SWHID/WARC/ArchiveBox, a "repo disappears" runbook, 100% negative-control integrity, no self-certification; names the exact §8 backlog items. |
| fs-26 | Review gates | 13 | 10 | 10 | 10 | HIGH VALUE | Designs the gate that would have caught all three historical errors; author-independence encoded in branch protection; fail-open and DOI-existence-only rejected; AI review never an approver. |

**Totals:** HIGH VALUE **26** · MEDIUM VALUE **0** · LOW VALUE **0** · OFF-VISION **0**. Mean VF ≈ 9.9, CD = 10.0, CA ≈ 9.3.

---

## 3. Off-vision recommendation list

### 3A. Individual recommendations that FAIL the vision as written — strike or substitute before build

These are positive recommendations that conflict with open-source-at-every-layer / anti-surveillance. Each researcher flagged the tension honestly, but a flagged conflict is still a conflict. Neither is a default-day-one dependency; both must be removed from the adopted stack.

| File | Rec # | Tool | Exact conflict | Required action |
|---|---:|---|---|---|
| **fs-15** | 4 | **Open WebUI v0.13.5** (self-hosted assistant UI) | Recommended as the designer-facing reference UI, but its licence is `NOASSERTION` — a source-available "Open WebUI License" requiring preservation of Open WebUI branding, with earlier contributions under their original licences. That is **not OSI open source**, so it breaks "open source at every layer"; v0.13.x agent/Tether features route through user-connected computers and hosted agents (data egress) and must be disabled. | The file already supplies the fix: substitute llama.cpp's **MIT-licensed Llama Chat** as the shipped reference; keep Open WebUI only as a private, non-shipped study of approval UX. |
| **fs-26** | 13 | **GitHub Copilot code review** (advisory ruleset) | Proprietary and **paid** (Pro/Pro+/Max/Business/Enterprise) and **sends PR content — i.e. HUMANUXUI doctrine manuscript text — to a vendor**. The vision requires open source at every layer and no data egress/surveillance; a paid vendor analysis of the canon is in direct tension even when counted only as advisory. | Delete the recommendation as written, or replace with a **self-hosted local model** (which the file itself offers). AI review must never be an approver — but "advisory" does not cure the egress. |

### 3B. Conflicts correctly identified and banned/retired (good behaviour — no action needed)

These are not recommendations; they are explicit exclusions. Listed because the task asks for every conflict found.

| File | Section | Tool / choice | Exact conflict |
|---|---|---|---|
| fs-06 | Do not use | **Vercel Hobby** | ToS 2026-10-19: non-commercial only; content submitted "may use Your Content to train our artificial intelligence and machine learning models, and … share Your Content with third parties"; unilateral removal; California law + binding JAMS arbitration + class-action waiver. Direct conflict with anti-surveillance, AI-training-rights and reversibility. |
| fs-24 | Do not use | **GA4 / adtech analytics; session replay, per-user heatmaps, keypress/scroll recording; cookie walls, pre-ticked boxes, hidden reject; free text/e-mails/user IDs in analytics `props`** | Cross-site identifiers, persistent storage, data egress, manufacture of consent, DSA dark patterns, and conversion of an aggregate counter into a personal-data store — all contradict "dignity", anti-surveillance and "measure humans, not eyeballs". |
| fs-15 | Do not use | **Hosted AI APIs as primary inference; engagement-optimised "AI analytics", webcam eye-tracking, emotion inference, behavioural profiling; Llama 4 Community Licence (700M-MAU clause) and Gemma ToU treated as open source; fully autonomous write-access agents** | Prompt egress/retention dependency; surveillance apparatus; non-OSI custom terms ("openwashing"); silent writes violate "augment, show provenance, easily corrected". |
| fs-23 | Do not use | **CLA with copyright assignment / broader grant; SSPL, Elastic License, BUSL; Hippocratic License 3.0 presented as open source; CC BY-SA 4.0 on source code; AGPL as default** | Rights transfer and relicensing traps; "fauxpen" field-of-use restrictions that forfeit OSD freedoms; ethical-source licences that are explicitly non-OSD; licence contamination of reusable code; network obligations with no network-service model. |
| fs-14 | Do not use | **Vendor-proprietary tool formats as primary integration; `window.openai.*` aliases; closed/paid hosted vector index as the only query path** | Lock-in to one AI host; disintermediation of the human UI; data egress and a closed index for a corpus whose value is portability. |
| fs-16 | Do not use | **Cloudflare AI Labyrinth honeypots; blanket-blocking all AI crawlers; treating robots.txt as enforcement; `llms-full.txt` dump; trusting UA strings** | Adversarial resource-wasting posture ("manipulative, antagonistic" vs the vision's calm transparency); conflation of citation with training; false privacy guarantees. |
| fs-25 | Do not use | **Closed paid-only link-monitor SaaS with no export; HTTP-200-as-live; reinstating the ≥10-per-practice quota; single archival copy; self-certification** | Egress lock-in exactly where the project should be exemplary; padding multiplies maintenance and caused 1,013 WEAK entries; single point of failure; self-certification is what the first audit caught. |
| fs-05 | Do not use | **Lighthouse / axe-core as dark-pattern or real-AT detectors; auto-merge on green checks; Crossref Metadata Plus (paid); bare `curl -I` as authority** | Those tools cannot detect manipulation and are not assistive technology; green automation must produce a reviewable artefact, never self-certify; paid pool and "200 means true" both conflict with evidence-over-assertion. |
| fs-03 | Do not use | **Next.js as default; RSC as default for static content; Wix/Squarespace/Webflow-hosted; WCAG 3 as a conformance claim** | Vercel-shaped hosting/caching lock-in and repeated critical RCEs; closed data silo with no rebuild-from-git path; claiming an incomplete draft is dishonest. |
| fs-11 | Do not use | **Hosted proprietary docs SaaS / hosted search & analytics; Docusaurus as default; MDX as default authoring** | Hosted silo and reader-query egress; Meta governance needs a waiver; conversion of 47 portable table-dense files buys nothing. |
| fs-06 | Do not use | **Netlify old-free-tier budgeting; Cloudflare Pages as default new target; IPFS = permanent; Arweave as only live host; closed site builders** | Credit-meter pause risk; vendor's own deprecation guidance; unpinned IPFS vanishes without pinning; Arweave PoW energy cost and "forever" as an economic assumption. |
| fs-19 | Flag table | **Vercel Speed Insights, GA4 recipe, Sentry/Datadog RUM SaaS, LHCI `temporary-public-storage`** | Per-visitor telemetry on vendor infrastructure with no opt-out; ad-tech model; session-level data lock-in; report egress to a public URL. Flagged, not recommended. |
| fs-18 | Do not use | **Proprietary token registry / Figma as only copy; `forced-color-adjust: none`; paid a11y/token SaaS as the gate; Storybook 11 beta** | Egress and lock-in; disabling the user's forced colours removes essential contrast; off-device data and paid gate. |
| fs-20 | Do not use | **Cypress paid-dashboard workflow; cloud-only link checkers/screenshot-diff that upload the corpus; `test.skip`/disabled suites** | Closed dashboard, data egress and evidence theatre. |
| fs-22 | Do not use | **Hosted commercial decision platforms as canonical record; GitHub Releases as only changelog; permanent 0.y.z; lowercase `must` in normative docs** | Account/vendor lock-in for the project's memory; non-portable history; hidden breakage; ambiguous requirements. |

### 3C. Recommended-but-flagged tensions (allowed under spec §47 because warnings are explicit; monitor at adoption)

| File / rec | Tool | Tension |
|---|---|---|
| fs-05 #1 | GitHub Actions | Honesty note: "the one recommendation that sits in tension with 'open source at every layer'"; portable YAML + plain-text artifacts are the mitigation. |
| fs-06 #8/#9/#10 | Cloudflare Pages / Workers Static Assets / Netlify Deploy Previews | Proprietary SaaS as optional mirrors/previews; not canonical, removable in one step. ToS AI-training terms were **not** re-verified for these vendors (only Vercel's was) — a real blind spot. |
| fs-07 #3 / #10 | GitHub mirror; gitsign | Microsoft-owned/AI-training concerns (mirror only); keyless OIDC identity conflicts with pure self-hosting (optional watch only). |
| fs-08 #10 / fs-09 #23 / fs-10 #16 | Sigstore cosign keyless / Rekor | Public append-only log records signing identity + artifact digest permanently — flagged as published metadata; acceptable for public releases only. |
| fs-08 #13 / fs-09 #4 | TruffleHog | AGPL-3.0 + CLA (poor fit if vendored) and **live verification makes outbound calls to credential issuers**; disable by default. |
| fs-09 #6, #19, #1/#2/#5/#21/#22 | Renovate; harden-runner; GitHub-native security features | AGPL + single-vendor stewardship; vendor-hosted SaaS registry; several strong modes are paid/preview; entire control set evaporates if the repo moves to Codeberg. |
| fs-14 #7/#8/#17, fs-16 #9/#19 | MCP Registry (preview), MCP Apps, WebMCP (Chrome origin trial), Cloudflare Content Signals / Web Bot Auth | Vendor-co-originated or IETF-draft-only; CDN policy creates egress/lock-in; flagged watch / progressive enhancement only. |
| fs-15 #1 / #17 | Ollama; OpenCode | Ollama ships cloud-model features (disable by policy); OpenCode's shipped default `*:* → allow` is the over-permissive posture the vision forbids (must harden with `ask`/`deny`). |
| fs-19 #17 / fs-24 #1/#2/#3/#10/#11 | Plausible CE, Umami, Matomo, Formbricks, LimeSurvey | Copyleft servers (AGPL/GPL/EUPL), transient IP processing, proprietary EE directories — all self-hosted, default-off, aggregate-only; Formbricks EE explicitly out of scope. |
| fs-18 #4/#8 | Tokens Studio for Figma; shadcn CLI registry | Proprietary design host and third-party registry payloads; Git canonical, `--dry-run --diff` review required. |

---

## 4. "Latest" vs "stable and durable" — concerns

**Overall finding: good discipline, not a systemic problem.** The fleet repeatedly separates novelty from foundation with explicit justification. Strong examples: fs-02's anti-hype rule ("a rewrite justified by 'it's the newest language' is rejected by construction"); fs-04's "backend must be earned"; fs-03 ranking novelty last; fs-17 refusing WCAG 3 / APCA as gates; fs-21 making Nix and Bazel opt-in *because designers are the audience*; fs-12 keeping Kuzu, Eleventy 4, Python 3.16 and Node 27 out; fs-11 keeping Zensical 0.1.x and Docusaurus as alternatives; fs-16's standards-vs-proposals ledger.

**Borderline cases where "newest" entered a primary or near-term slot — all hedged, all should be watched at adoption:**

| File / rec | Tool | Concern | Mitigation actually present |
|---|---|---|---|
| fs-02 #1 | TypeScript 7.0.2 (GA 8 Jul 2026, native Go port, 21 platform-specific native binaries) | Newest major as primary for a project with no code; larger supply-chain surface. | ECMA-2026 erasable substrate is the real bet; TS 6.0 documented rollback pin; 7.1 beta excluded. |
| fs-13 #8 / fs-04 #7 | PGlite 0.6.1 (pre-1.0 Alpha) | An Alpha recommended for "SQL fidelity" when stable SQLite exists; npm 0.6.1 vs GitHub "latest" 0.5.17. | Marked MEDIUM/alpha, conditional, governance shift disclosed. |
| fs-15 #6 | WebLLM 0.2.89 called the "conservative primary" for browser chat | Conservative primary is itself pre-1.0. | WASM fallback via Transformers.js, WebGPU feature detection, Apache-2.0; wllama 4.0 kept as flexible option. |
| fs-13 #13 / #12 | TanStack DB `1.0.0-rc.1.6`; DuckDB WASM npm `latest` is a `-dev` build | RC/dev tags in a recommendation table. | Pinned-exactly instructions, MEDIUM confidence, RC/dev status explicit. |
| fs-12 #7/#9 | DuckDB 2.0.1 and Polars 2.2.0 (fresh majors) | New majors adopted quickly for analysis. | "Verified version, not breaking-change audit"; pin before adoption. |
| fs-06 #14/#15 / fs-16 #7/#8 | IPFS, Arweave, `__usage_ai-training` individual I-D, `Content-Usage` WG draft | Fashionable durability/AI-preference signals adopted ahead of standards. | LOW/MEDIUM, archival-only, "no formal IETF standing" stated; vendor tokens remain primary. |
| fs-11 #2/#3 | MkDocs NG + NG Material (community forks of EOL upstream) | New forks as primary instead of the stable-but-unmaintained upstream. | Justified by upstream EOL 2027-05-05; 90-day handover governance; Zensical as successor watch. |

**No researcher recommended "latest" over "stable" without at least naming the risk and a stable fallback.** That is the discipline §46 of the spec demands.

---

## 5. Gap-closure map — recommendations that operationalise known achievements/gaps

| Known gap (source) | Closing recommendation(s) | Assessment |
|---|---|---|
| **No git repo / no README / no LICENSE / no CI** (`00-spec.md` §12; every file) | All 26 adoption paths start with `git init` + LICENSE + README; primary: **fs-07** (bootstrap with DCO sign-off, Codeberg origin), **fs-22** (ADR-0000 before code), **fs-21** (`just check` day one) | **Fully covered**, though no single file owns the integrated sequence (§7.1). |
| **Two audit gates / ≥80% relevance rubric / independent re-auditor** (`FINAL-REPORT.md` §9.4) | **fs-26** (G0 independence, G2 rubric recomputation, G3 human spot-check), **fs-05** (four-verdict resolver gate, negative controls), **fs-20** (manifest + meta-tests), **fs-25** (SLO-9, SLO-10, no self-certification) | **Fully covered — strongest area of the fleet.** The exact three historical errors are traced to concrete checks. |
| **Canon de-duplication / stable IDs / inconsistent confidence labels** (`PSYCHOLOGY-FINAL-REPORT.md` §11.1–11.2; 627 findings, ~15 duplicates) | **fs-12** (UUIDv5 `evidence_key`, one `canonical_owner`, `duplicate_of`, closed confidence enum + preserved original label), **fs-20** (counts manifest), **fs-11** (frontmatter), **fs-22** (ratify vocabulary) | **Fully covered**, including the `MEDIUM-HIGH → MEDIUM + note` rule. |
| **Dark-pattern detection — no production-grade scanner** (`FINAL-REPORT.md` §8.1; psychology §10.1 #8) | **fs-26** (Vale House rules + Danger rubric lint), **fs-10** (Semgrep project rule "no analytics SDK"), **fs-15** (ban engagement analytics/emotion inference), **fs-24** (DSA consent-dark-pattern ban), **fs-05** (explicitly *refuses* to mislabel axe/Lighthouse as detectors) | **Partially covered.** CI lint + policy are strong; nobody proposes actually *building* the missing scanner or the consolidated dark-pattern engineering artefact. |
| **Real assistive-technology testing (41.3)** (`FINAL-REPORT.md` §8.2) | **fs-17** (Guidepup + NVDA 2026.3.1 + Orca 51.2 + VoiceOver, AT support matrix, "automated = smoke test"), **fs-03**, **fs-20** (ARIA snapshots) | **Fully covered** — the strongest operationalisation of a single gap anywhere in the fleet. |
| **"Calm" metric absent (46.3 / 50.1 / 50.3)** (`FINAL-REPORT.md` §8.3) | **fs-24** (opt-in UMUX-Lite + SEQ + voluntary calm item, aggregate-only, no session replay), **fs-19** (no engagement KPIs; aggregate/beacon measurement) | **Covered with an honest caveat:** fs-24 states construct validity is unresolved — it minimises intrusion but does not solve "what is calm". |
| **Archived repos presented as live / canonical-owner drift / cross-file contradiction** (`FINAL-REPORT.md` §8 items 6–9) | **fs-25** (SLO-2, named backlog: DeepSpeech, Coqui STT, `patternlab-node`, `06–10` firstcontributions note), **fs-05** (redirect canonicalisation), **fs-20** (link gate) | **Fully covered** with a concrete runbook for a disappearing repository. |
| **Link rot / DOI decay / 625 unique DOIs** (`FINAL-REPORT.md` §1, §9.4) | **fs-25** (12 SLOs, SWHID ISO/IEC 18670:2025, WARC ISO 28500, ArchiveBox, restic), **fs-05**, **fs-20** | **Fully covered.** |
| **User-facing recommendation override (20.3)** (`FINAL-REPORT.md` §8.3) | Adjacent only: fs-14 (human can deny MCP tool calls), fs-15 (approval cards), fs-18 (OS preference wins) | **Not covered.** The specific control — a user-facing override of a recommendation — still has to be designed. |
| **Evidence over assertion / no "done" without proof** (vision + both reports) | fs-05, fs-20, fs-25, fs-26 all require dated raw evidence, negative controls and re-openable verdicts | **Fully covered.** |

---

## 6. Missing coverage — aspects no agent addressed

1. **The generative / invention layer (HIGH).** The psychology supervisor found the fleet "defensive over generative" (§8.1) and the report calls for a *HUMANUXUI interaction patterns* document — calm completion ritual, honest wait with real work, consent symmetry panel, blameless error recovery, competence-adaptive depth dial, sound-budget status language (§11.4). **No research file proposes a single unseen-before interaction concept.** fs-01 ("delight lives in swappable edges"), fs-14 (MCP Apps "wow" review) and fs-18 (tokens encode calm) come closest but all describe *infrastructure for* delight, not delight. This is the vision's sharpest unmet demand.
2. **Aesthetics / "wow" and the psychology of beauty (HIGH).** Psychology §10.1 #1–2 names it as the highest-priority gap; the future-stack fleet offers component libraries, tokens and rendering — no treatment of how to make something thrilling or measure awe.
3. **Un-reconciled stack conflicts (HIGH).** Three split-brain decisions remain: (a) static generator — MkDocs NG (fs-11) vs Astro (fs-01/03/04/12) vs Hugo (fs-06); (b) canonical forge — Codeberg (fs-07) vs GitHub Pages primary (fs-06) vs GitHub-native gates (fs-05/09/10/26); (c) dependency bot — Dependabot default (fs-05/08) vs Renovate default (fs-09/21). No file owns cross-file integration; fs-22 proposes the ADR process but nobody ran it.
4. **No integrated "delete and rebuild from canonical files" drill.** fs-01 has an annual Astro↔Hugo reversibility drill and fs-06 a quarterly exit drill; nobody specifies one end-to-end proof that the *whole* stack (canon → site → index → archive → CI) can be rebuilt on a clean machine with no vendor account.
5. **Human owner and decision date for the AI-training policy.** fs-16 (§1.1, honesty) correctly leaves "cite yes / train no" to the initiator but assigns no owner, date or ratification artefact; fs-14's `AGENTS.md` and fs-22's ADR-0001 are the natural home.
6. **Accessibility of the research data itself.** fs-11 counts 5,604 pipe-table lines and fs-17 tests the rendered site, but nobody designs how a 1,566-row or 627-finding table is *read* by a screen reader (linearisation, row headers, per-finding HTML pages instead of table walls).
7. **Energy/cost budget for the proposed automation fleet itself.** fs-19 measures page carbon but not the scheduled sweeps, 625-DOI weekly jobs, 1,566-link monthly crawls, self-hosted analytics, LHCI servers and archives that the other 25 files propose. "Anti-waste" is applied to content, not to the project's own operations.
8. **Clinical / problematic-use treatment and deep AT (MEDIUM).** Psychology §10.1 #3–4 are only partially met: fs-15 bans extraction mechanics, fs-17 covers screen readers/keyboard/contrast but not switch access, motor impairment or severe low vision in depth.
9. **No "no recycled recipe" audit of the chosen stack.** Many picks are conventional (Git, SQLite, GitHub Actions, MkDocs, Semgrep). Each is individually argued, but no file demonstrates that the *assembled* stack is not just a recycled OSS docs template.

---

## 7. Final judgement: **ON_TRACK** (conditional)

**Verdict: ON_TRACK.** All 26 files are HIGH VALUE; there are no wasted files and no file whose thrust opposes the vision. Currency discipline is exemplary — the fleet verified versions live on 2026-11-29, labelled pre-release/experimental honestly, and declined fashionable immature options. Coherence with achievement is the fleet's strongest suit: the evidence gate, canon de-duplication, real AT, evidence freshness and privacy measurement are not abstractions but mechanisms traced to the two certified corpora and the three real audit errors.

**Conditions that must be met before any build/ship claim:**

1. **Strike or substitute the two items in §3A** (fs-15 #4 Open WebUI → MIT Llama Chat; fs-26 #13 Copilot review → self-hosted model or deletion).
2. **Hold one integration pass** to ratify the V1–V9 clause index (fs-22), choose one static generator and one canonical forge, and resolve the Dependabot/Renovate split — then record each as ADR-0001… and *supersede* the losing recommendations rather than leaving parallel options.
3. **Commission the missing generative layer** (§6.1–6.2): without an invention document, the fleet delivers a durable, human-safe *knowledge base* but not the "unseen-before", "holy shit" interaction layer the vision actually asks for.
4. **Verify Cloudflare/Netlify ToS for AI-training clauses** before adopting any preview/mirror tier (fs-06 verified Vercel but not these).

If 1–2 are not done, the research remains ON_TRACK as doctrine but must not be treated as a build-ready stack. If 3 is not done, the project will be safe and durable but will fail the vision's most distinctive requirement.

---

*Supervisor note: scores are mission-alignment judgements under the stated rubric, not measurements. Version claims inside the research files were not independently re-fetched by this reviewer; this review judges alignment, currency discipline and coherence, and records where the researchers themselves declared uncertainty.*

---

**Post-correction closure note (2026-11-29, independent re-review):** the supervisor's two §3A off-vision findings are **closed** — fs-15 r4 now ships MIT-licensed `llama.cpp` Llama Chat (Open WebUI is a private, non-shipped study only), and fs-26 r13 now substitutes a self-hosted local model with Copilot struck from the recommendation. Verified in the actual file text; see `reviewer-consistency.md` §"FINAL RE-REVIEW". Overall fleet verdict remains **NEEDS WORK** for unrelated coherence defects (competing prose defaults in fs-03/fs-07 and the C-13/C-14 pin contradiction), not for either vision finding.
