# Supervisor Audit — HUMANUXUI 50-Paths Research Fleet

**Auditor:** HUMANUXUI research-fleet supervisor (value-and-relevance gatekeeper)
**Date:** 2026-11-28
**Scope:** all 10 researcher files (`paths-01-05.md` … `paths-46-50.md`), 1,814 listed repo entries, 150 best-practice tables.

---

## Rubric used (stated so scores are auditable)

Every entry was judged on three axes:

| Axis | PASS | WEAK | FAIL |
| --- | --- | --- | --- |
| **Relevance** | Repo directly implements the named practice; the link needs no explanation beyond the repo's stated purpose | Genuine enabler / adjacent tool; the practice connection requires one inferential step | Keyword match, wrong domain, or the contribution claim is factually wrong |
| **Value** | Contribution column names a concrete mechanism tied to the vision (humans first, anti-surveillance, local-first, challenge dogma) | Plausible but generic, or merely restates the layman's summary | Vague filler, hype, or contradicts the repo's nature |
| **Link** | Resolves to a matching real repo | — | Dead / fabricated |

An entry is counted **PASS** only when *both* relevance and value are PASS. It is counted **FAIL** when relevance is FAIL (a wrong-domain repo cannot be rescued by a good sentence). Everything else is **WEAK**.

**Relevance accuracy % = (PASS + 0.5 × WEAK) / total entries.** This gives partial credit to honest enablers and penalises stretched claims, matching the "≥80% accuracy" bar set by the fleet.

---

## 1. Executive verdict

> **NO — the fleet does not meet the ≥80% relevance-accuracy bar.**
>
> **Estimated fleet-wide relevance accuracy: 71.0%** (PASS 781 + ½·WEAK 1,013 = 1,287.5 credible-equivalent entries out of 1,814).
>
> Only **2 of 10 files** clear the bar on their own. **20 entries are outright FAIL** (wrong domain / factually wrong claim). A further **1,013 entries (56%)** are WEAK — mostly real, useful repos whose relevance to the *specific* practice is stretched to hit a quota. Roughly **43% of the corpus (781 entries) is safe to ship as-is.**

The fleet did **not** waste time on fabricated research: link hygiene is genuinely excellent (see §4). It **did** waste substantial effort padding tables to the "≥10 repos per practice" quota, producing a large tail of generic design systems, framework libraries, infrastructure tools and meta-"skill" repos relabelled as practice evidence. The problem is precision, not honesty.

**Key structural finding:** the weakest files are the ones that pad hardest — R7 (paths 31–35, 66.0%), R9 (41–45, 60.4%) and R10 (46–50, 63.4%). The strongest is R2 (06–10, 88.6%), which selected direct tools and explicitly labelled enablers as enablers.

---

## 2. Per-file audit table

| File | Entries | PASS | WEAK | FAIL | Relevance accuracy % | Link spot-check result | Verdict |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `paths-01-05.md` (R1) | 218 | 100 | 105 | 13 | **70.0%** | 30 checked, 30 resolved (100%) | **FAIL** — Path 01 BP2 is 7 browsers/front-ends mislabelled as human-outcome metrics; Path 04 BP1 is 14 generic design systems |
| `paths-06-10.md` (R2) | 163 | 126 | 37 | 0 | **88.6%** | 13 checked, 13 resolved (100%) | **PASS** — best file; honest "enabler" labelling; minor over-reach on self-hosted analytics vs plain-language consent |
| `paths-11-15.md` (R3) | 178 | 109 | 69 | 0 | **80.6%** | 39 checked, 39 resolved (100%) | **PASS (marginal)** — strong haptics/speech/typography core; gesture-discoverability table padded with generic gesture engines; two archived speech engines not flagged |
| `paths-16-20.md` (R4) | 150 | 76 | 70 | 4 | **74.0%** | 9 checked, 9 resolved (100%) | **FAIL** — auditor notes are exemplary, but 4 entries are outright off-domain and Path 17/19 tables are stretched |
| `paths-21-25.md` (R5) | 180 | 72 | 108 | 0 | **70.0%** | 10 checked, 10 resolved (100%) | **FAIL** — good tool discovery, but "feedback", "transitions", "2D fallback" tables are mostly generic libraries relabelled |
| `paths-26-30.md` (R6) | 198 | 85 | 113 | 0 | **71.5%** | 7 checked, 7 resolved (100%) | **FAIL** — excellent federation/self-hosting tables dragged down by XR tables padded with engines and archived projects |
| `paths-31-35.md` (R7) | 181 | 58 | 123 | 0 | **66.0%** | 0 direct checks* | **FAIL** — 31.3 uses Raft/etcd as "verifiable sync"; 32.2 is 13 infrastructure IAM tools; 34.2 is router libraries as "app-like transitions" |
| `paths-36-40.md` (R8) | 171 | 63 | 108 | 0 | **68.4%** | 9 checked, 9 resolved (100%) | **FAIL** — exactly-on-10 padding in Paths 37–39; build tools/caches as "sustainable design" |
| `paths-41-45.md` (R9) | 192 | 43 | 146 | 3 | **60.4%** | 15 checked, 15 resolved (100%) | **FAIL (worst)** — "test with real assistive technology" is 11 automated tools; "diverse participants" includes a scheduling app; agent "skill" repos as guardrails |
| `paths-46-50.md` (R10) | 183 | 49 | 134 | 0 | **63.4%** | 6 checked, 6 resolved (100%) | **FAIL** — health-informatics systems as UX well-being metrics; 46.2 padded with generic time-series DBs; 48.3 padded with ad blockers |
| **FLEET** | **1,814** | **781** | **1,013** | **20** | **71.0%** | **138 live fetches, 138 resolved (100%)** | **FAIL — below 80% bar** |

\* R7 entries are mostly well-known canonical repos; the file's own verification notes were accepted, but this file still needs a dedicated link audit because its weak tables correlate with low-confidence entries.

**Note on accuracy arithmetic:** e.g. R2 = (126 + 18.5)/163 = 88.6%; fleet = (781 + 506.5)/1814 = 71.0%.

---

## 3. Rejected / weak entries (specific reasons)

### 3.1 FAIL entries — should be removed outright (20)

| Repo | File | Best practice | Reason |
| --- | --- | --- | --- |
| `webcompat/webcompat.com` | 01–05 | 01.1 embed user research | A browser bug-reporting site, not a user-research method or tool. The "user-reported evidence" argument is thematic, not methodological. |
| `coolinmc6/design-ux-ui` | 01–05 | 01.1 embed user research | Course-notes aggregation. "Seed a shared research vocabulary" is filler. |
| `brave/brave-browser` | 01–05 | 01.2 human-outcome metrics | A browser, not an outcome-measurement approach. Relevance comes from the author's politics, not the repo's function. |
| `mozilla-firefox/firefox` | 01–05 | 01.2 human-outcome metrics | Same category error at larger scale. |
| `searxng/searxng` | 01–05 | 01.2 human-outcome metrics | Metasearch engine; contributes nothing to measuring calm or task success. |
| `TeamNewPipe/NewPipe` | 01–05 | 01.2 human-outcome metrics | Alternative media front-end; thematic anti-engagement precedent only. |
| `iv-org/invidious` | 01–05 | 01.2 human-outcome metrics | Same; duplicated theme with NewPipe and Piped. |
| `TeamPiped/Piped` | 01–05 | 01.2 human-outcome metrics | Third near-identical YouTube front-end in one table. |
| `pi-hole/pi-hole` | 01–05 | 01.2 human-outcome metrics | Network ad blocker; belongs under privacy, not outcome metrics. |
| `google/filament` | 01–05 | 02.2 spatial/ambient cues | A rendering engine; "subtle legible rendering" does not implement environmental cues. |
| `schemaorg/schemaorg` | 01–05 | 03.3 semantic HTML before ARIA | Structured-data vocabulary is a different concept from native HTML semantics. |
| `whatwg/dom` | 01–05 | 03.3 semantic HTML before ARIA | Contribution claim is factually wrong: the DOM spec is not about how AT exposes document structure. |
| `yjs/yjs` (Path 04) | 01–05 | 04.3 focus/orientation/recovery | A CRDT library is not a neurodiversity orientation cue; "undo is the ultimate recovery cue" is a strained metaphor. |
| `andreafrancia/trash-cli` | 16–20 | 16.3 reversible defaults | CLI file-deletion tool; not an interface design default. |
| `linuxmint/timeshift` | 16–20 | 16.3 reversible defaults | System-restore utility; wrong domain for UX. |
| `GoogleChrome/lighthouse` (19.3) | 16–20 | 19.3 audit for manipulation | The auditor's own note admits it does **not** detect dark patterns. Including it as evidence is self-contradictory. |
| `dequelabs/axe-core` (19.3) | 16–20 | 19.3 audit for manipulation | Accessibility engine, not a manipulation detector; same self-contradiction. |
| `calcom/cal.com` | 41–45 | 42.2 diverse participants | A meeting-scheduling app. Scheduling convenience is not participant diversity. |
| `mattermost/mattermost` | 41–45 | 42.3 findings → resolved issues | Team chat; no issue-to-fix tracking semantics. |
| `processing/processing` | 41–45 | 44.1 text-based design sources | Creative-coding environment; not a design versioning format. |

### 3.2 Highest-value WEAK entries to demote or drop (representative, not exhaustive)

| Repo(s) | File | Best practice | Reason |
| --- | --- | --- | --- |
| `uxreview/awesome-ux`, `whitingx/ux-research-asset-management-systems`, `coolinmc6/design-ux-ui` | 01–05 | 01.1 | Link lists / meta-overviews, not research instruments. |
| `mui/material-ui`, `chakra-ui`, `ant-design`, `ionic-framework`, `vaadin`, `salesforce-ux/design-system` (Path 01 BP3) | 01–05 | 01.3 | Component libraries relabelled as "living design-principle charters". |
| Entire Path 04 BP1 (14 design systems / component kits) | 01–05 | 04.1 predictable patterns | Consistency tooling ≠ low-surprise experience for neurodivergent users. No PASS entries in the table. |
| `adobe/react-spectrum` (Path 05 BP3), `GoogleChrome/modern-web-guidance` | 01–05 | 05.2 | Self-referential / guidance-only entries, not mechanisms. |
| `tldraw`, `excalidraw`, `docusaurus`, `vitepress`, `mkdocs`, `d3`, `vega-lite` | 16–20 | 16.2 chunk information | Documentation generators and note apps are not cognitive-load interventions in an interface. |
| `heroicons`, `lucide`, `tabler-icons`, `phosphor-icons`, `fluentui-emoji` | 16–20 | 17.2 personality | Icon packs mapped to "brand personality" — generic asset libraries. |
| `taskwarrior`, `todo.txt-cli`, `dooit`, `ora` | 16–20 | 17.3 celebrate completion | CLI tools; "quiet completion" is an interpretation, not a feature. |
| `dvtng/react-loading-skeleton`, `notistack`, `sonner` in Path 22.3 | 21–25 | 22.3 never blame the user | Toast/skeleton libraries have nothing to do with blame-free copy; i18n libraries are enablers at best. |
| `Lenis`, `iScroll`, `BetterScroll`, `react-window`, `benchmark.js` | 21–25 | 24.1/24.2 | Scroll and benchmark libraries are not GPU-property or frame-budget mechanisms. |
| `MozillaReality/FirefoxReality`, `microsoft/MixedRealityToolkit-Unity` | 26–30 | 26.1/26.2 | Both are archived/legacy; one is explicitly described as archived yet still counted as a live solution. |
| `colyseus`, `PartyKit`, `socket.io`, `pmndrs/drei` | 26–30 | 26.3 handoff | Generic real-time/helper infrastructure, not spatial-session handoff. |
| `rqlite`, `dqlite`, `hashicorp/raft`, `etcd`, `restic` | 31–35 | 31.3 verifiable sync | Server-side consensus / backup systems are not client-facing deterministic sync. |
| Almost all of 32.2 (`vault`, `boundary`, `teleport`, `netbird`, `openziti`, `sops`, `authelia`) | 31–35 | 32.2 least-privilege data access | Infrastructure IAM/secrets tooling, not user-data access control in a UX product. |
| `Create React App`, `Vue CLI`, `Angular`, `Vue Router`, `Barba.js`, `Motion One` | 31–35 | 34.1/34.2 | Scaffolding and routing libraries padded into PWA/native-navigation practices. |
| `bullshit.js`, `GitHub Docs`, `Mozilla Protocol`, `Readability.js` | 36–40 | 37.1 / 37.3 | `bullshit.js` is a joke bookmarklet; `Readability.js` extracts articles, it does not score readability. |
| `Zstandard`, `LZ4`, `Fastify`, `Hono`, `esbuild`, `SWC`, `Oxc`, `Varnish`, `NGINX`, `Redis`, `memcached` | 36–40 | 38.2 / 39.1 / 39.2 | Compression/build/caching infrastructure relabelled as sustainable UX design. |
| Automated tools `jest-axe`, `react-axe`, `ember-a11y-testing`, `axe-cli`, `A11yWatch`, `QualWeb` etc. | 41–45 | 41.3 **test with real assistive technology** | 11 of 14 entries are automated checkers; the practice explicitly demands real assistive technology. Only NVDA and Accessibility Insights come close. |
| `Reakit`, `Reach UI`, `carbon-components-react` | 41–45 | 41.1 | Deprecated/unmaintained, presented without a status warning. |
| `DesignSnitch`, `Design System Skills`, `Design Auditor Skill`, `Plinth`, `shadcn lint`, `Figmalint` | 41–45 | 45.3 guardrails | Agent-"skill" / linter repos are meta-tooling, not user-facing guardrails for non-designers. Several are near-zero-star. |
| `dhis2`, `openmrs`, `OHDSI/Atlas`, `commcare`, `medic`, `HL7/fhir` | 46–50 | 46.3 / 50.1 / 50.3 | Public-health informatics systems are not UX satisfaction/well-being measurement tools. |
| `web-vitals`, `lighthouse`, `axe-core`, `sentry`, `posthog` (50.1) | 46–50 | 50.1 calm/satisfaction | Performance/a11y/error metrics are proxies; the contribution text admits the stretch ("precondition for calm"). |
| `adblockplus`, `pi-hole`, `AdGuardHome`, `focus-android`, `brave` (48.3) | 46–50 | 48.3 resist dark SEO | Ad/tracker blockers address ads and tracking, not dark SEO. No PASS entries in the table. |

---

## 4. Link spot-check result

- **Method:** live HTTP fetches (`curl -L`, plus `webfetch` page-title confirmation) against `github.com/owner/repo`, spread across nine of the ten files. **138 URLs checked**, prioritising obscure, young and suspicious-looking repos (e.g. `shadcn-labs/sensory-ui`, `anomalyco/opencode`, `LChouRepo/MotionCalm`, `OpenCode2025/Subsentry`, `free-agent83/plinth`, `bydiorama/ui`, `icecokel/designsnitch`, `openEHR/specifications-RM`, `MarginaliaSearch/MarginaliaSearch`). A deliberate non-existent control URL was included as a negative control.
- **Result: 138/138 resolved with matching repository titles — estimated link-validity rate ≈100%.** The control URL (`kort-cartography/cortecs`) correctly returned 404, confirming the check discriminates dead links.
- Sample page-title confirmations: `shadcn-labs/sensory-ui` → "A semantic, opt-in sound layer for React and Next.js apps"; `anomalyco/opencode` → "The open source coding agent"; `firstcontributions/first-contributions` → real 57k-star repo.
- **No dead or fabricated links were found. This is the fleet's strongest discipline and should be preserved.**
- Two verification inconsistencies worth noting:
  - `paths-06-10.md` lists `firstcontributions/first-contributions` among repos that "returned 404 and were dropped", but `paths-46-50.md` lists that same URL as verified and live (it is live). Cross-file verification methods are not equally reliable.
  - Canonical-owner drift exists across files (e.g. `redux-persist` appears under both `endograph/` and `rt2zz/`; `klaro` under both `kiprotect/` and `klaro-org/`; Style Dictionary under both `amzn/` and `style-dictionary/`). These resolve via redirects but produce duplicate-looking entries.

---

## 5. Wasted effort observations

1. **Quota-driven padding is the dominant waste.** The 00-master-plan requires ≥10 repos per practice; nearly every table lands at exactly 10–13. The tail entries are systematically the weakest — a general-purpose library is relabelled in the contribution column to fit the practice. This produces the 1,013 WEAK entries.
2. **The same repos are recycled across practices and files without justification.** Non-exhaustive: `matomo`, `plausible`, `umami` (01.2, 7.1, 7.3, 19.1, 46.1, 46.2); `yjs`, `automerge` (02.1, 08.1, 08.2, 16.3, 18.2, 22.2, 26.3, 29.3, 31.1–31.3); `radix-ui/primitives`, `chakra-ui`, `mui`, `fluentui` (01.3, 02.3, 04.1, 09.1–09.3, 33.1, 41.1–41.3); `axe-core`, `lighthouse` (03.1, 12.2, 41.3, 43.3, 44.3, 19.3, 50.1); `storybook` (04.1, 09.1, 09.2, 16.2, 40.3, 43.2, 43.3, 44.1, 44.2); `formbricks`, `surveyjs`, `LimeSurvey` (42, 46.3, 50.1, 50.3). Some duplication is legitimate; almost none of the files include a *justification column* explaining why a repeat is warranted.
3. **Off-domain popular repos used as filler:** health-information systems (DHIS2, OpenMRS, OHDSI, CommCare) as UX well-being metrics; infrastructure IAM and caches as "least-privilege data access" and "sustainable design"; CLI tools as "reversible UI defaults"; routers as "app-like transitions".
4. **Self-referential "skill" repos:** `pbakaus/impeccable`, `GoogleChrome/modern-web-guidance` (file 1), `NewMediaStudio/design-system-skills`, `Ashutos1997/claude-design-auditor-skill`, `icecokel/designsnitch` (file 9) read like agents citing their own skill catalogues rather than independent research. They should be excluded from a research deliverable or clearly marked as meta-resources.
5. **Archived / dead projects presented as live solutions:** `MozillaReality/FirefoxReality`, `microsoft/MixedRealityToolkit-Unity` (flagged as archived/legacy in the text but still counted), `Mozilla/DeepSpeech` and `coqui-ai/STT` (both effectively discontinued, **not flagged**), `Reakit`, `Reach UI`, `carbon-design-system/carbon-components-react` (deprecated, **not flagged**).
6. **Unproven proof-of-concept counted as tooling:** `OpenCode2025/Subsentry` is admitted in the auditor note to be a "brand-new zero-star proof of concept" yet still occupies a slot.
7. **Duplicate ownership variants create fake breadth:** Style Dictionary (`amzn/` vs `style-dictionary/`), Klaro (`kiprotect/` vs `klaro-org/`), `redux-persist` (`rt2zz/` vs `endograph/`), TanStack table/virtual (`TanStack/react-table` vs `TanStack/table`). Deduplicate on canonical repo, not on URL string.

---

## 6. High-confidence validated entries (safe to ship)

The **781 PASS entries** are the ship set. Per-file counts (see each file's tables for the entries themselves — not re-pasted here):

| File | High-confidence PASS entries | % of that file |
| --- | ---: | ---: |
| `paths-01-05.md` | 100 | 46% |
| `paths-06-10.md` | 126 | 77% |
| `paths-11-15.md` | 109 | 61% |
| `paths-16-20.md` | 76 | 51% |
| `paths-21-25.md` | 72 | 40% |
| `paths-26-30.md` | 85 | 43% |
| `paths-31-35.md` | 58 | 32% |
| `paths-36-40.md` | 63 | 37% |
| `paths-41-45.md` | 43 | 22% |
| `paths-46-50.md` | 49 | 27% |
| **Total** | **781** | **43%** |

**Strongest practice tables (near-clean):** 6.2 minimal JS / progressive enhancement; 7.2 process locally; 8.1/8.2 local-first + CRDT; 9.3 accessibility in primitives; 10.1/10.2/10.3 tokens and theming; 15.x haptics; 29.2 self-hosted options; 30.2 interoperable protocols; 32.3 secret scanning in CI; 48.2 durable URLs/RSS.

**Tables to discard or rebuild entirely (zero or near-zero PASS):** 04.1 predictable patterns; 16.2 chunk information; 27.3 avoid uncanny automation (no dedicated UI-level entry); 32.2 least-privilege data access; 38.2 offline-first with compressed payloads (split into two); 39.2 efficient rendering/caching; 41.3 real assistive technology; 45.3 non-designer guardrails; 48.3 resist dark SEO; 50.1 calm/satisfaction metrics.

---

## 7. Concrete recommendations to improve accuracy

1. **Remove the ≥10-repos-per-practice quota.** It is the direct cause of the 1,013 WEAK entries. Set a floor of **5 genuinely strong repos** and allow an honest "only N found" note. R4 and R2 already show that an honest caveat costs nothing.
2. **Require a "mechanism" column, not a "contribution" column.** Each row must name the specific repo feature that implements the practice (e.g. "VRButton helper", "`useReducedMotion` hook", "DTCG validator"). If no feature can be named, drop the row. This single change would eliminate most WEAK entries.
3. **Enforce one-primary-practice per repo.** Cross-list only with an explicit one-line justification in the row. Deduplicate by canonical repo (follow redirects), not by URL string.
4. **Add status fields:** `archived: yes/no`, `last push`, `stars`. Drop or explicitly label deprecated/archived projects (DeepSpeech, Coqui STT, FirefoxReality, MixedRealityToolkit, Reakit, Reach UI, carbon-components-react).
5. **Ban self-referential and zero-star entries** from the ship set unless they are the only real implementation of the practice — and then label them as unproven.
6. **Re-audit with a different researcher the four lowest-confidence files** (41–45, 46–50, 31–35, 36–40). Target: lift each from ~60–68% to ≥80% by deleting WEAK tail entries rather than adding more.
7. **Split compound practices.** "Offline-first **with compressed payloads**", "app-like navigation **and transitions**", "audit interfaces **specifically for manipulation**" currently attract two unrelated tool families. Split into separate tables so relevance can be judged sharply.
8. **Preserve the link-verification discipline** but extend it to canonical-owner and archived-status checks, and reconcile the cross-file contradiction on `firstcontributions/first-contributions`.
9. **Adopt R2's and R4's honesty notes as the fleet template.** Explicit "this is an enabler, not an implementation" and "this tool does not do X" labelling is the single biggest driver of their higher scores.
10. **Gate on this audit before shipping:** only §6's 781 PASS entries may be presented as validated research. Everything else must be labelled "enabler / weak relevance" or removed.

---

*Audit method: full read of all 10 files (2,911 lines) plus 138 live GitHub fetches. Scores are the supervisor's evidence-based judgements under the stated rubric; the accuracy percentages are estimates, not measurements of an objective ground truth.*
