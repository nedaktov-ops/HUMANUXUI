# HUMANUXUI — Final Research Report

**Date:** 28 November 2026
**Author:** Final report author (HUMANUXUI research fleet)
**Scope:** the founding vision, the 50-path master plan, all ten researcher files, the first supervisor audit, and the independent re-audit. Every number in this report was counted from those files; no result is asserted without a file behind it.

---

## 1. Executive summary

### What was asked

The initiator asked for a research base that could power an open-source GitHub project bringing the best UX/UI practices — and the open-source tools that implement them — to designers, while keeping the outcome designed **for humans first** in an internet increasingly optimised for AI data collection. The research had to cover **50 named paths**, give **three best-case practices per path**, and attach **verified, relevant GitHub repositories** to each practice, judged against the vision's demanding bar: human-first, anti-surveillance, 100x improvement, no recycled recipes, challenge dogma.

### What was delivered

| Deliverable | Detail |
| --- | --- |
| Founding vision | `HUMANUXUI Vision.md` (canonical) + `HUMANUXUI Vision.docx` (source format) |
| Shared specification | `research/00-master-plan.md` — 50 paths, 3 best practices each, standing rule |
| Research files | `research/paths-01-05.md` … `research/paths-46-50.md` — ten files, one per researcher |
| Quality gates | `research/supervisor-audit.md` (first audit) and `research/supervisor-reaudit.md` (independent re-audit) |
| This report | `research/FINAL-REPORT.md` — whole-picture synthesis |

### Headline numbers (counted from the current files)

- **50 paths × 3 best practices = 150 best practices**, held in **151 practice tables** (150 original tables plus one extra because compound practice 38.2 was split into 38.2a and 38.2b).
- **1,566 counted repo entries**, each with one verified GitHub URL — down from **1,814** in the first pass. (A further two archived XR entries in the `26–30` appendix are quarantined and explicitly *not* counted as live solutions; one literal `https://github.com/owner/repo` string in the `46–50` header is a verification-method illustration, not a repo link.)
- **47 practice tables contain fewer than 10 entries**; **34** of them carry an explicit "only N verified relevant repos found — quota intentionally not padded" / "Honest count" note. The quota was deliberately retired in favour of precision.
- **Supervisor audit (first): 71.0%** relevance accuracy — 781 PASS, 1,013 WEAK, **20 FAIL** — verdict **FAIL** (below the ≥80% bar).
- **Independent re-audit (final): 96.4%** relevance accuracy — 1,454 PASS, 112 WEAK, **0 FAIL** — verdict **CERTIFIED**. Conservative recalculation holding the two unchanged files at the first auditor's own counts: **94.4%**, still above the bar.
- **Link hygiene:** first audit 138/138 live fetches resolved, with a negative control correctly returning 404; re-audit **70/70 real repositories returned HTTP 200**, plus **2/2 deliberately fake control URLs returned 404**.

### Final certification status

> **CERTIFIED.** The independent re-auditor's verdict stands: all ten files individually exceed 80% (lowest 93.3%); all 20 former FAIL entries are gone from the practices where they failed; all ten tables marked for discard/rebuild were genuinely rebuilt; no dead or fabricated links were found. The residual issues listed in §9 are status-marking, canonical-owner and honest-enabler matters, not relevance or validity failures.

---

## 2. The founding vision

Source: `HUMANUXUI Vision.md` (26 lines; recorded verbatim in substance as the founding constant). Summarised faithfully:

- **Purpose.** Create a system that gathers best-case industry practices in UX and UI. Humans need better ways to interact with the internet, but most of the internet is now optimised for AI to collect and use data.
- **The bridge.** Bring the best of both worlds together: an **open-source GitHub repo** that helps designers bring the newest technologies and open-source tools into their projects, with the paramount emphasis that the **outcomes are designed for humans**.
- **Out-of-the-box thinking.** No recycled or re-used recipes. Results must be "holy shit this is impressive". Re-design, re-vision and re-imagine how people interact with the internet, sites and apps; make the impossible feel magical; **100x improve** what was done well; learn from what was done badly and never repeat those mistakes.
- **Real understanding of human dislike.** Understand what people do not like about interacting with their tools, then design elegant, intelligent, creative, unseen-before solutions that make interaction pleasurable and offer a new way of using familiar things.
- **Challenge dogma.** Switch to a new dimension of UX/UI thinking and execution, challenging dogma and standards.
- **Tie-breaker.** When in doubt about a design decision, return to the document: **design for humans first, with modern open-source technology serving that goal — never the reverse.**

The master plan converts this into a standing rule applied to every recommendation: human-first, open-source technology as servant, reject recycled recipes, 100x improve what was done well, never repeat past mistakes, make the impossible feel magical, challenge UX/UI dogma.

---

## 3. Methodology — the fleet architecture

### 3.1 Sequence of work

1. **Master plan first.** `00-master-plan.md` was authored from the vision: 50 paths, three best-case practices each, and a standing rule that every recommendation is judged against the vision. It is the shared specification every researcher read.
2. **Ten domain-matched researchers.** Each researcher received a slice of five paths and a customised recipe (verification method, honesty rules, deletion rules). Each wrote one file.
3. **Supervisor audit.** A value-and-relevance gatekeeper read all 10 files (2,911 lines), scored every entry under a stated rubric, ran 138 live GitHub fetches, and issued a FAIL verdict with specific deletion/rebuild instructions.
4. **Correction round.** Eight of the ten files were rewritten in place; two were left unchanged. Tail entries were deleted, mechanism language was added, short tables were given honest notes, compound practices were split.
5. **Independent re-audit.** A *different* agent re-read all ten current files (2,783 lines), re-scored all 1,566 entries from scratch under the same rubric with a tightened value rule, ran 72 live fetches (two negative controls), and certified the fleet at 96.4%.
6. **Final report author.** This agent read the vision, master plan, all ten research files and both audits; computed the counts from the files; and wrote this document. No new research was performed here.

### 3.2 The ten researchers, their specialties and assigned paths

| Researcher | File | Assigned paths | Specialty / customised recipe (as stated in the file) |
| --- | --- | --- | --- |
| R1 | `paths-01-05.md` | 01–05 | Corrected edition; no specialty label in the file header. Scope: human-centred design foundations, interaction beyond the screen, accessibility, neurodiversity, motion. Recipe: re-verify every URL, follow canonical repos, delete archived/link-list/self-referential/off-domain rows, name a mechanism per row, keep small utilities only when directly on-mechanism. |
| R2 | `paths-06-10.md` | 06–10 | No specialty label; file states scope: performance, privacy/anti-surveillance, local-first/offline-first, open-source design systems, tokens & theming. Recipe: live HTTP-200 check with canonical redirected URLs; explicitly label enablers as enablers. **Unchanged after the audit.** |
| R3 | `paths-11-15.md` | 11–15 | **Sensory-craft specialist** — typography, adaptive contrast, gesture, voice, haptics. Recipe: fetch from `github.com`, accept only HTTP 200 **and** a page title beginning `GitHub - owner/repo:`; no invented URLs. **Unchanged after the audit.** |
| R4 | `paths-16-20.md` | 16–20 | **Ethics-and-trust auditor** — cognitive load, delight, trust, dark patterns, personalisation. Recipe: name the specific feature/API/artefact; canonical `html_url` from the GitHub REST API; exclude archived and near-zero-star PoCs except labelled research prototypes in 19.3. |
| R5 | `paths-21-25.md` | 21–25 | **Interaction-craft engineer** — onboarding, errors, microinteractions, animation, creative coding. Recipe: strict correction round; every row names a concrete mechanism; 58 rows deleted, 32 verified replacements added; archived status checked. |
| R6 | `paths-26-30.md` | 26–30 | **Frontier / spatial specialist** — WebXR, generative UI, human–AI collaboration, data ownership, decentralised/federated UX. Recipe: mechanism-first; archived XR projects quarantined in an appendix and not counted as live solutions. |
| R7 | `paths-31-35.md` | 31–35 | No specialty label beyond "R7"; scope: local-first databases & CRDTs, secure/private by design, cross-platform consistency, PWAs, native-feeling web apps. Recipe: quota dropped; canonical redirects deduplicated; cross-lists require an explicit "here the mechanism is …" note; 31.3, 32.2 and 34.2 rebuilt from scratch. |
| R8 | `paths-36-40.md` | 36–40 | **Inclusion-and-sustainability specialist** — i18n/l10n, inclusive language, low-bandwidth, sustainability, design education. Recipe: mechanism in every contribution cell; compound 38.2 split into 38.2a/38.2b; archive-status checks; honest shortfall notes. |
| R9 | `paths-41-45.md` | 41–45 | **Design-systems-and-tooling specialist** — accessible component libraries, usability testing, design–engineering collaboration, Git-based design versioning, no-code/low-code. Recipe: mechanism-first; automated a11y checkers removed from the real-AT table; near-zero-star and meta-"skill" repos quarantined; 41.3 and 45.3 rebuilt. |
| R10 | `paths-46-50.md` | 46–50 | **Measurement-and-community specialist** — ethical analytics, content-first design, human-first discovery, community governance, well-being metrics. Recipe: every contribution names a specific repo feature; canonical owner corrections; small projects marked as such; honest-count notes. |

### 3.3 The two-stage quality gate

**Stage 1 — supervisor audit (`supervisor-audit.md`).** The rubric scored every entry on three axes:

| Axis | PASS | WEAK | FAIL |
| --- | --- | --- | --- |
| Relevance | Repo directly implements the named practice; no explanation needed beyond its stated purpose | Genuine enabler / adjacent tool; one inferential step | Keyword match, wrong domain, or factually wrong contribution claim |
| Value | Contribution names a concrete mechanism tied to the vision | Plausible but generic, or merely restates the layman's summary | Vague filler, hype, or contradicts the repo's nature |
| Link | Resolves to a matching real repo | — | Dead / fabricated |

An entry is **PASS only when relevance and value both pass**; **FAIL when relevance fails** (a good sentence cannot rescue a wrong-domain repo); everything else is **WEAK**. Accuracy is `(PASS + 0.5 × WEAK) / total entries`, giving partial credit to honest enablers. The fleet bar is **≥80%**. This stage fails the fleet at 71.0% and issues concrete repair instructions.

**Stage 2 — correction + independent re-audit (`supervisor-reaudit.md`).** After the correction round, a *different* agent re-scored all entries from scratch. The rubric stayed identical but the value rule was tightened: PASS requires a **concrete mechanism** (API, feature, CLI, file format, workflow), and guidance-only or "enabler, not implementation" rows are WEAK. Cross-lists earn credit only when a different mechanism is explicitly named. Archived repos presented as live solutions became FAIL. To remove any suspicion of inter-auditor generosity, the re-auditor recomputed the fleet while holding the two unchanged files at the **first auditor's own counts**: 94.4% — still above the bar. That conservative floor is what makes the certification robust.

---

## 4. The 50 paths and their three best-case practices

Source: `research/00-master-plan.md`. Practices condensed; wording preserved in substance.

| Path # | Path name | 3 best-case practices (condensed) |
| ---: | --- | --- |
| 01 | Human-Centered Design Foundations | Embed real user research before any pixel/component decision; define success by human outcomes (calm, task success, dignity), not engagement; maintain a living written design-principle charter checked against every decision. |
| 02 | Interaction Design Beyond the Screen | Design continuity across devices and contexts, not isolated screens; use spatial/ambient/environmental cues deliberately instead of copying flat web layouts; guarantee touch/pointer/keyboard/assistive parity from the start. |
| 03 | Accessibility as the Default | WCAG 2.2 AA as the floor, combining automated checks with manual assistive-tech testing; keyboard-first and screen-reader-first workflows, not retrofits; correct semantic HTML before ARIA. |
| 04 | Neurodiversity-Inclusive Design | Predictable, consistent, low-surprise and low-ambiguity patterns; adjustable sensory load (motion, sound, density, animation speed); clear focus, orientation and recovery cues for diverse attention styles. |
| 05 | Motion With Meaning | Motion explains state change and causality, never decoration; honour `prefers-reduced-motion` while preserving equivalent meaning; budget animation frames and treat jank as a UX defect. |
| 06 | Performance as Respect | Per-route Core Web Vitals budgets enforced in CI; minimal JavaScript and progressive enhancement; engineer perceived performance (skeletons, optimistic UI, instant feedback). |
| 07 | Privacy-Respecting Design (Anti-Surveillance) | Data minimisation by default — collect nothing unnecessary; process locally before sending to the cloud; explain data use in plain language at the point of collection. |
| 08 | Local-First / Offline-First Software | Write locally and optimistically, synchronise later; resolve conflicts with CRDT merge logic; keep content readable and actions queued while offline. |
| 09 | Open-Source Design Systems | Token-driven, themeable, composable components; licences and docs that actively invite contribution; accessibility baked into primitives, not examples. |
| 10 | Design Tokens & Theming | Single source of truth in W3C DTCG token format; runtime theming without a rebuild; derive dark, light and high-contrast variants from the same token set. |
| 11 | Typography for Readability | Legible type scales and comfortable measure; variable fonts for performance and expressive range; start from system font stacks and override intentionally. |
| 12 | Adaptive Contrast & Dark Mode Done Right | Semantic colour roles, never scattered raw hex; contrast-ratio checks in CI; respect OS preference but provide a manual override. |
| 13 | Gesture & Spatial Interaction | Make gestures discoverable via visible affordances; follow platform-native gesture conventions; provide a fallback control for every gesture. |
| 14 | Voice & Conversational UI (Human-Centred) | Voice optional, never mandatory; clear error recovery and explicit confirmation; prefer on-device/private speech processing where feasible. |
| 15 | Haptics & Tactile Feedback | Meaningful haptic signatures for confirmations and errors; respect system haptic and accessibility settings; use a cross-platform haptic abstraction layer. |
| 16 | Reducing Cognitive Load | Apply progressive disclosure to complex tasks; chunk information into clear hierarchies; provide safe, reversible defaults. |
| 17 | Emotional Design & Delight | Micro-moments of delight without manipulation; personality without harming usability; celebrate task completion, not compulsive engagement. |
| 18 | Trust & Transparency | Explain system state and automated decisions; make actions visible and reversible; use honest loading/error states instead of fake ones. |
| 19 | Dark-Pattern Avoidance / Ethical Persuasion | Ban forced continuity, confirmshaming and hidden costs; give cancel/unsubscribe parity with signup/subscribe; audit interfaces specifically for manipulation. |
| 20 | Personalization Without Surveillance | Learn preferences on-device; let users own, inspect and export profiles; make recommendations explainable and overridable. |
| 21 | Onboarding That Respects Time | Demonstrate value before requesting personal data; make onboarding skippable and resumable; prefer contextual help over long tutorials. |
| 22 | Empathetic Error Handling | Human-readable errors with a recovery path; preserve user input on failure; never blame the user. |
| 23 | Microinteractions | Feedback for every meaningful action; legible, fast state transitions (≤300 ms); subtle, performance-safe delight. |
| 24 | Animation Performance | Animate only GPU-friendly properties; hold 60/120 fps budgets under load; reduced-motion parity for every animation. |
| 25 | Creative Coding / WebGL for Immersive UX | Use 3D only when it genuinely aids comprehension; provide a graceful 2D fallback; use performance-aware asset pipelines. |
| 26 | WebXR & Spatial Web | Comfort first (no nausea, clear horizon); clear entry and exit affordances; cross-device handoff of spatial sessions. |
| 27 | Generative UI | Keep generation user-controlled and intentional; make outputs deterministic and inspectable where possible; avoid uncanny or deceptive automation. |
| 28 | Human–AI Collaboration (AI as Tool) | AI augments, never decides silently for the user; show AI provenance and confidence; make override and correction effortless. |
| 29 | Data Ownership & Portability | Export in open, documented formats; offer self-hosted options; give users control over retention and deletion. |
| 30 | Decentralized / Federated UX | Make identity federation-native; use interoperable protocols (e.g. ActivityPub); make trust boundaries legible to users. |
| 31 | Local-First Databases & CRDTs | CRDTs for collaboration; offline mutation logs; deterministic, verifiable sync. |
| 32 | Secure & Private by Design | End-to-end encryption where feasible; least-privilege data access; secret scanning in CI. |
| 33 | Cross-Platform Consistency | Share one design language across targets; adapt to platform conventions rather than forcing sameness; design responsively from the smallest viewport out. |
| 34 | Progressive Web Apps | Installable and offline-capable; app-like navigation and transitions; update without disrupting the user. |
| 35 | Native-Feeling Web Apps | Native scroll, momentum and focus behaviour; respect platform UI conventions; support deep linking and native share. |
| 36 | Internationalization & Localization | Locale-ready from day one; support RTL layouts; culturally aware formatting and content. |
| 37 | Inclusive Language in UI | Plain language with minimal jargon; respectful, gender-neutral phrasing; run readability checks. |
| 38 | Low-Bandwidth & Emerging Markets | Lightweight assets and lazy loading; offline-first with compressed payloads; functional progressive-enhancement baseline. |
| 39 | Sustainable / Low-Energy Design | Minimise data transfer and compute; efficient rendering and caching; measure carbon/energy impact of experiences. |
| 40 | Open-Source Design Education | Share docs, tutorials and patterns openly; teach by doing with runnable examples; maintain a searchable pattern library. |
| 41 | Accessible Component Libraries | ARIA and keyboard behaviour in primitives; composable, unstyled building blocks; test with real assistive technology. |
| 42 | Usability Testing With Real Users | Frequent small tests rather than rare big ones; diverse participants; convert findings into tracked, resolved issues. |
| 43 | Design–Engineering Collaboration | Share design tokens as code; version-control design artifacts; include design review in CI. |
| 44 | Git-Based Design Versioning | Text-based design sources; branching and review for design changes; visual regression checks. |
| 45 | Empowering No-Code / Low-Code | Standards-based portable export; avoid vendor lock-in; empower non-designers safely with guardrails. |
| 46 | Ethical, Privacy-Preserving Analytics | Aggregated, anonymised metrics; on-device or self-hosted analytics; measure human outcomes rather than manipulation. |
| 47 | Content-First Design | Real content before layout; structured, reusable content models; readable, scannable hierarchy. |
| 48 | Human-First Discovery (Anti-Enshittification) | Useful content over AI-optimised sludge; durable URLs and RSS/feeds; resist engagement bait and dark SEO. |
| 49 | Community Governance & Open Collaboration | Clear contribution paths and licences; transparent decision-making; welcoming, documented onboarding. |
| 50 | Human Well-Being Metrics | Measure calm, task success and satisfaction; reject addictive engagement KPIs; track longitudinal user well-being. |

---

## 5. Research deliverables

| Research file | Path range | Entry count | Practice tables | Notable focus |
| --- | ---: | ---: | ---: | --- |
| `paths-01-05.md` | 01–05 | 179 | 15 | Corrected edition; research instruments, human-outcome datasets, written design-principle sources, XR/ambient cues, keyboard/semantic accessibility, state-machine predictability, reduced-motion APIs. |
| `paths-06-10.md` | 06–10 | 163 | 15 | Performance budgets, cookieless analytics, on-device ML, CRDT/local-first stores, token-driven design systems and theming. Explicit enabler labelling; **unchanged after the audit**; still states its original ≥10-repo requirement in the closing note. |
| `paths-11-15.md` | 11–15 | 178 | 15 | Sensory craft: variable fonts and system stacks, semantic colour roles and CI contrast checks, gesture discoverability and fallbacks, optional/on-device voice, meaningful haptics. **Unchanged after the audit.** |
| `paths-16-20.md` | 16–20 | 117 | 15 | Ethics and trust: tree/group disclosure mechanisms, reversible editors, bounded delight, explainable AI and status pages, dark-pattern datasets, on-device personalisation. Nine honest short-count notes. |
| `paths-21-25.md` | 21–25 | 154 | 15 | Tours and contextual help, validation messages that preserve input, toast/progress microinteractions, GPU-friendly and frame-budgeted animation, comprehension-first WebGL with 2D fallbacks. Four honest notes. |
| `paths-26-30.md` | 26–30 | 174 | 15 (+1 appendix) | WebXR comfort/entry/handoff, interruptible generative UI, human-in-the-loop agent tooling, portable self-hosted data, federation-native identity and legible trust boundaries. Archived XR repos quarantined in a two-row appendix, not counted. |
| `paths-31-35.md` | 31–35 | 154 | 15 | Client-side CRDT/sync mechanisms, app-level authorisation and consent tools, secret scanning in CI, token-based cross-platform consistency, Navigation/View Transitions APIs, native-shell conventions and deep links. |
| `paths-36-40.md` | 36–40 | 162 | 16 | Locale-ready i18n and RTL, inclusive-language linters and readability scores, lightweight/offline assets, green software metrics (SCI, CO2.js), open design education. Compound 38.2 split into 38.2a/38.2b. |
| `paths-41-45.md` | 41–45 | 141 | 15 | Accessible primitives, remote/usability testing instruments, tokens-as-code and text-based design sources, visual regression in CI, portable low-code builders and user-facing guardrails. |
| `paths-46-50.md` | 46–50 | 144 | 15 | Privacy-preserving analytics, structured content CMSs, non-commercial search and feeds, transparent governance, CSAT/SUS/ESM well-being instruments. Eight honest-count notes. |
| **TOTAL** | **01–50** | **1,566** | **151** | 150 best practices plus the 38.2a/38.2b split. |

Counting method and reconciliations:

- A "repo entry" is a numbered table row (`| N | … |`); each row contains exactly **one** verified GitHub URL, so **1,566 entries = 1,566 counted repo links**.
- Raw grep across the ten files gives **1,568 numbered rows / 1,568 table headers**. Two of those rows (`A1`, `A2`) belong to the `26–30` **appendix** of archived/legacy XR references, which the file itself says are "not counted as live solutions" — hence 1,566 counted entries and 151 practice tables (152 headers minus the appendix).
- Raw grep also finds 1,569 `https://github.com/` strings: the extra is the literal method-illustration URL in the `46–50` header, not a link.

---

## 6. How to read a repo row

Every practice table uses the same five columns:

| Column | What it contains | How to use it |
| --- | --- | --- |
| **#** | Row number within the table. | An identifier for discussion and audit; it is *not* a ranking of quality. |
| **Repo** | `owner/repo` name, sometimes a display name. | The canonical repository identity; redirects were followed so duplicates under old owners were removed. |
| **Verified GitHub URL** | Full `https://github.com/owner/repo` link. | Checked live on 2026-11-28 (HTTP 200, matching repository title). R3 additionally required the page title to begin `GitHub - owner/repo:`; several files used the GitHub REST API `html_url` for canonical deduplication. |
| **Layman's summary** | One or two plain sentences describing what the repo actually does. | Lets a designer decide relevance without reading the source. It deliberately avoids jargon where possible. |
| **Contribution to HUMANUXUI vision** | The **named mechanism** — the specific API, property, hook, CLI command, file format or workflow that implements the practice, tied to a human-first outcome (calm, dignity, local control, reversibility, no surveillance). | This is the column the audits scored. If a repo cannot name a mechanism here, it must not be in the table. Some rows say "enabler, not an implementation" or "small project"; those are honest WEAK rows, not PASS-grade implementations. |

### Honest short-count notes

The original master plan asked for at least ten repos per practice. The first audit diagnosed that quota as the direct cause of 1,013 WEAK entries, and recommended a floor of five genuinely strong repos plus an honest note. The correction followed that advice: **47 practice tables now hold fewer than ten entries**, and **34** carry an explicit note in one of two formats:

- `_only N verified relevant repos found — quota intentionally not padded_` (e.g. 01.2 with 8, 01.3 with 6, 26.3 with 4, 37.2 with 6, 41.3 with 9);
- `Honest count: N verified relevant repos found — quota intentionally not padded` (e.g. 46.3 with 9, 48.3 with 7, 50.1 with 8, 50.3 with 6), sometimes with the reason for the shortfall stated.

Where a table is short for a *structural* reason, the file says so plainly: `19.3` records that **no production-grade open-source dark-pattern scanner was found** and labels its entries as academic datasets, classifier prototypes or user-side consent tools; `41.3` says automated rule checkers were deliberately removed because they are not real assistive technology; `20.3` says no listed library implements a user-facing override switch. These notes are a feature of the research, not a defect — they mark where the vision demands new work rather than recycled tools.

---

## 7. Quality assurance story

### 7.1 First supervisor audit — FAIL at 71.0%

Scope: all 10 files, **1,814 entries, 150 best-practice tables**. Verdict: **NO — the fleet does not meet the ≥80% bar**; 781 PASS, 1,013 WEAK, 20 outright FAIL. Only 2 of 10 files cleared the bar on their own; roughly 43% of the corpus was safe to ship as-is.

**Diagnosis — quota padding, not dishonesty.** Link hygiene was genuinely excellent (138/138 live fetches resolved; one deliberate fake control correctly 404'd). The waste came from padding tables to the "≥10 repos per practice" quota: nearly every table landed at exactly 10–13, and the tail entries were systematically the weakest — general-purpose libraries relabelled in the contribution column to fit the practice. The audit also found repos recycled across practices without justification, off-domain popular repos used as filler (health-information systems as UX well-being metrics, infrastructure IAM as least-privilege data access, CLI tools as reversible UI defaults, routers as app-like transitions), self-referential agent-"skill" repos, and archived/dead projects presented as live solutions.

### 7.2 Correction round — what changed

Eight files were rewritten (R1, R4–R10); R2 and R3 were left untouched. The repair was substantive:

- **All 20 outright FAIL entries removed from the practices where they failed.** Examples: browsers and front-ends (`brave`, `firefox`, `NewPipe`, `invidious`, `Piped`, `pi-hole`) from human-outcome metrics; `whatwg/dom` and `schemaorg/schemaorg` from semantic-HTML-before-ARIA; `trash-cli` and `timeshift` from reversible defaults; Lighthouse and axe-core from "audit for manipulation" (their own notes admitted they do not detect dark patterns); `cal.com`, `mattermost` and `processing` from paths 41–45. The re-audit confirmed **20/20 removed, 0 still present** in the failing practices; three legitimately reappear elsewhere with a different mechanism (e.g. SearXNG at 48.1).
- **22 §3.2 padded item groups removed or rebuilt**, including link lists and meta-overviews as research instruments, component libraries relabelled as design-principle charters, the entire 04.1 design-system kit table, icon packs as "personality", toast/skeleton libs as "never blame the user", Raft/etcd/backup systems as client-side sync, infrastructure IAM as least privilege, scaffolding/routers as PWA transitions, `bullshit.js` and `Readability.js` as language guidance/scoring, compression/build/caching infrastructure as sustainable design, 11 automated checkers mislabelled as real assistive technology, health informatics as well-being metrics, and ad blockers as dark-SEO tools.
- **All 10 §6 "discard or rebuild entirely" tables genuinely rebuilt**: 04.1 (now state machines, visual regression, tokens and a legibility font); 16.2 (tree/group/drill-down APIs); 27.3 (built from scratch — interrupt/approval protocols, responsible-AI dashboards, evals); 32.2 (app-level authorisation and consent tools); 38.2 (split into 38.2a offline and 38.2b compression); 39.2 (virtualisation and stale-while-revalidate); 41.3 (real screen readers and AT automation); 45.3 (user-facing constrained components); 48.3 (consent-parity and dark-pattern-detection tools); 50.1 (CSAT/SUS/ESM instruments).
- **Mechanism language added throughout**; rows without a nameable mechanism were deleted rather than relabelled. Per-file evidence includes: 58 rows deleted and 32 replacements added (R5); 44 deleted and 29 added (R8); 72 deleted and 34 replaced (R10); canonical owner redirects deduplicated (e.g. `amzn/` → `style-dictionary/`, `klaro-org/` → `kiprotect/`, `endograph/` → `rt2zz/`); archived XR projects quarantined in an appendix; near-zero-star and meta-"skill" repos excluded.
- **Honest notes added** in place of filler; see §6.

### 7.3 Independent re-audit — CERTIFIED at 96.4%

A different agent re-read all ten current files (2,783 lines), re-scored all 1,566 entries under the same rubric with a tightened value rule, ran 72 live `curl -L` fetches spread across all ten files and biased toward obscure/young/renamed repos, and verified every rejected entry from the first audit's §3.1/§3.2 and every rebuild target in §6 at table level.

Result: **1,454 PASS + ½ × 112 WEAK = 1,510 / 1,566 = 96.4%**, **0 FAIL**. All ten files clear 80% individually. **70/70 real repos returned HTTP 200; 2/2 negative controls returned 404**; a 12-repo title check matched the layman's summaries. Conservative recalculation using the first auditor's counts for the two unchanged files: **94.4%**. Certification issued 2026-11-28.

### 7.4 Per-file before/after accuracy comparison

| File | Status | Entries: first → re-audit | First accuracy | Re-audit accuracy | Change |
| --- | --- | --- | ---: | ---: | ---: |
| `paths-01-05.md` (R1) | rewritten | 218 → 179 | 70.0% | **93.3%** | +23.3 |
| `paths-06-10.md` (R2) | unchanged | 163 → 163 | 88.6% | **94.5%** | +5.9 (re-scorer variance) |
| `paths-11-15.md` (R3) | unchanged | 178 → 178 | 80.6% | **93.3%** | +12.7 (re-scorer variance) |
| `paths-16-20.md` (R4) | rewritten | 150 → 117 | 74.0% | **94.9%** | +20.9 |
| `paths-21-25.md` (R5) | rewritten | 180 → 154 | 70.0% | **96.8%** | +26.8 |
| `paths-26-30.md` (R6) | rewritten | 198 → 174 | 71.5% | **99.4%** | +27.9 |
| `paths-31-35.md` (R7) | rewritten | 181 → 154 | 66.0% | **99.7%** | +33.7 |
| `paths-36-40.md` (R8) | rewritten | 171 → 162 | 68.4% | **99.7%** | +31.3 |
| `paths-41-45.md` (R9) | rewritten | 192 → 141 | 60.4% | **93.3%** | +32.9 |
| `paths-46-50.md` (R10) | rewritten | 183 → 144 | 63.4% | **99.7%** | +36.3 |
| **FLEET** | 8 rewritten, 2 unchanged | **1,814 → 1,566** | **71.0%** | **96.4%** | **+25.4** |

The two unchanged files score higher in the re-audit than in the first audit. The re-auditor attributes this to **inter-auditor variance**, not to a change in the files: it treats a contribution describing a concrete capability as satisfying the "named mechanism" rule even when it does not name an identifier. The conservative 94.4% recalculation removes that generosity from the verdict.

---

## 8. Known limitations and gaps

The re-auditor's §5 lists seven non-blocking residual problems; the researchers' own honesty notes add several structural gaps. All are stated plainly here.

**Scarce or absent open-source tooling (structural gaps):**

1. **Dark-pattern detection (19.3, 48.3).** No production-grade open-source dark-pattern scanner was found. The entries are academic datasets, classifier prototypes, research artefacts and user-side consent tools, explicitly labelled as such; manual adversarial review remains mandatory. Lighthouse and axe-core were removed because they do not detect manipulation; ad blockers were removed because they are not audit tools.
2. **Real assistive-technology testing (41.3).** Genuine AT coverage is thin — NVDA, Orca, BRLTTY, Liblouis and the Guidepup automation family, plus Accessibility Insights as guided *manual* inspection aids. The original table's 11 automated checkers were removed. Testing with real users and real AT remains expensive and mostly manual.
3. **Well-being metrics (46.3, 50.1, 50.3).** There is no dedicated open-source measure of "calm". Proxy metrics (web-vitals, Lighthouse, axe-core, Sentry, PostHog) were removed; what remains are survey and instrument tools (CSAT/NPS, SUS, ESM, PsychoPy, jsPsych) and short tables — 50.1 has 8 entries, 50.3 has 6. "Learn preferences on-device" exists (20.1), but **no listed library implements a user-facing recommendation override (20.3)**; that control has to be designed.
4. **Cross-device spatial handoff (26.3).** Only 4 entries. The re-auditor flags one overstated claim: WebXR anchors are session/device-local without a separate sharing service, so the `pmndrs/xr` "re-entered on another device" claim is scored WEAK.
5. **Honest half-practice tables.** 43.2 and 44.2 each label 7 rows as "enablers, not version-control systems"; 42.2 explicitly says no listed repo implements participant recruitment itself. These are transparency successes, not PASS-grade implementations.

**Status and metadata caveats:**

6. **Archived/discontinued repos still presented as live (only partly fixed).** `mozilla/DeepSpeech` and `coqui-ai/STT` at 14.3 in the **unchanged** R3 file are effectively discontinued and unflagged; `pattern-lab/patternlab-node` at 47.1 is confirmed archived but is explicitly excluded for that reason in `paths-36-40.md` (cross-file contradiction). `FirefoxReality` and `MixedRealityToolkit-Unity` were correctly quarantined in the `26–30` appendix.
7. **Canonical-owner drift persists** (mostly harmless redirects but duplicate-looking breadth): `errata-ai/vale` vs `vale-cli/vale`; `opendatakit/collect` → `getodk/collect`; `jcsteh/liblouis` is a fork of canonical `liblouis/liblouis`; `yocontra/react-responsive` vs `contra/react-responsive`.
8. **Cross-file verification contradiction.** The `06–10` verification note says `firstcontributions/first-contributions` "returned 404 and was dropped", but it returns HTTP 200 and is listed at 49.3 in `46–50`. The `06–10` note is wrong.
9. **Guidance/meta entries remain in the two unchanged files**, scored WEAK: variable-font tutorials at 11.2, skill/checklist repos at 13.1 and 13.3, engineer-facing XAI dashboards at 18.1, explanation-only libraries at 20.3.

**Methodological caveats:**

10. **Residual WEAK tail:** 112 entries (7.2% of the corpus) remain, concentrated in `41–45` (19), `01–05` (24), `11–15` (24) and `06–10` (18). None is wrong-domain or fabricated; they are enablers, adjacent tools, guidance and honestly labelled half-practice rows.
11. **Accuracy is judgement, not ground truth.** Both auditors state that scores are evidence-based judgements under a rubric, not objective measurements; the 5.9 and 12.7-point gains in the two unchanged files quantify the inter-auditor variance.
12. **Link hygiene is sampled, not exhaustive.** The re-audit performed 72 fetches (70 real repos) across ten files, not a re-check of all 1,566 URLs; confidence rests on the stratified sample plus the first audit's 138 fetches.
13. **A stale quota note survives in `06–10`.** Its closing summary still says "every practice met the ≥10 verified repositories requirement", although the fleet retired that quota and the file was not updated. Treat that line as historical, not current policy.

None of these block the certification; they are the maintenance backlog.

---

## 9. Recommendations and practical roadmap

### 9.1 How HUMANUXUI should use this research

**Start with the ship set.** The highest-confidence material is the 1,454 PASS entries, especially the files at 99.7% (`31–35`, `36–40`, `46–50`) and the near-clean tables named by the first audit: 6.2 minimal JS/progressive enhancement, 7.2 process locally, 8.1/8.2 local-first and CRDT, 9.3 accessibility in primitives, 10.1–10.3 tokens and theming, 15.x haptics, 29.2 self-hosted options, 30.2 interoperable protocols, 32.3 secret scanning, 48.2 durable URLs/RSS. These can seed a real repository with minimal re-checking.

**Tackle first, in this order:**

1. **Path 03 Accessibility as the Default** and **Path 41 Accessible Component Libraries** — non-negotiable for "human first", and the corrected 41.3 now points to real assistive technology.
2. **Path 07 Anti-Surveillance**, **Path 08 Local-First**, **Path 29 Data Ownership**, **Path 31 CRDTs**, **Path 32 Secure by Design** — this cluster is the vision's strongest differentiator against an AI-data-collection internet, and it is densely populated with verified tools.
3. **Paths 09/10 Design Systems and Tokens**, **Paths 43/44 Design–Engineering Collaboration** — the practical mechanism for turning research into a shipped, contribution-friendly repo.
4. **Paths 46/50 Well-being Metrics** — adopt CSAT/SUS/ESM instruments now, and treat the absence of a genuine "calm" metric as a project opportunity.
5. **Paths 19/41.3/20.3 (dark-pattern detection, real AT testing, recommendation override)** — the genuinely scarce areas. This is where the vision's "challenge dogma" and "make the impossible feel magical" demands should be spent: build the missing tool rather than relabel an existing one.

### 9.2 Turning the tables into a real open-source repo

- **One issue per row, one table per practice.** Use the five-column row as the issue template: repo, verified URL, layman's summary, **named mechanism**, and a human-outcome tag (calm / dignity / local control / reversibility / no surveillance).
- **Adopt the corrected recipe as contribution policy.** Require a concrete mechanism; delete rows without one; allow one primary practice per repo and require an explicit justification for cross-lists; deduplicate by canonical repo after following redirects; record `archived: yes/no`, last push and stars.
- **Keep the honest short-count rule.** A five-tool table with a reason beats a ten-tool table padded with filler. Preserve the "only N verified relevant repos found — quota intentionally not padded" note format.
- **Make the repo itself exemplary.** Licences and docs that invite contribution (Path 09/49), transparent decisions via ADRs (49.2), welcoming first-contribution onboarding (49.3), secret scanning in CI (32.3), contrast checks in CI (12.2), visual regression (44.3), and plain-language content (37.x).
- **Build a starter kit, not a catalogue.** Pick a small coherent set of tools per path and ship a runnable example that demonstrates the human outcome, rather than exposing all 1,566 links at once.

### 9.3 Keeping the human-first bar

Every proposed component or tool must answer: *which human outcome does its named mechanism improve, and does open-source technology serve that goal rather than reverse it?* Success is calm, task success and dignity — not engagement, time-on-site or data collection. Reject recycled recipes; improve what was done well by 100x; never repeat documented mistakes; return to `HUMANUXUI Vision.md` whenever a decision is ambiguous. Preserve the practice of labelling enablers as enablers and prototypes as prototypes.

### 9.4 Maintaining the relevance gate

1. Keep the **≥80% accuracy bar** and the rubric (relevance + value, PASS/WEAK/FAIL, `(PASS + 0.5×WEAK)/total`) as the permanent definition of "verified".
2. **Never reinstate the ≥10-per-practice quota**; allow short tables with honest notes.
3. Require an **independent re-auditor** (a different agent from the author) before any ship claim — self-certification was exactly what the first audit caught.
4. **Re-audit after every material change** to the tables, with live link fetches, a negative control, canonical-owner checks and archived-status checks.
5. Work the §8 backlog in a routine maintenance pass: fix the `06–10` firstcontributions note, reconcile `patternlab-node` across files, flag DeepSpeech/Coqui STT as discontinued, deduplicate owner drift, and quarantine or remove guidance/meta rows.
6. Publish the scores per file alongside the repo so the gate remains visible and traceable.

---

## 10. File index

| File | One-line description |
| --- | --- |
| `HUMANUXUI Vision.md` | Canonical founding vision and tie-breaker rule (human first, open source as servant, 100x improvement, challenge dogma). |
| `HUMANUXUI Vision.docx` | Source-format copy of the founding vision from which the Markdown canonical was recorded. |
| `research/00-master-plan.md` | Shared fleet specification: 50 paths, three best-case practices each, and the standing vision-derived rule. |
| `research/paths-01-05.md` | R1, corrected: human-centred foundations, beyond-screen interaction, accessibility, neurodiversity and meaningful motion — 179 entries. |
| `research/paths-06-10.md` | R2, unchanged: performance, privacy/anti-surveillance, local-first/offline, open design systems, tokens/theming — 163 entries. |
| `research/paths-11-15.md` | R3, unchanged: sensory craft — typography, contrast/dark mode, gesture, voice, haptics — 178 entries. |
| `research/paths-16-20.md` | R4, corrected: cognitive load, delight, trust, dark-pattern avoidance, surveillance-free personalisation — 117 entries. |
| `research/paths-21-25.md` | R5, corrected: onboarding, empathetic errors, microinteractions, animation performance, creative coding — 154 entries. |
| `research/paths-26-30.md` | R6, corrected: WebXR, generative UI, human–AI collaboration, data ownership, federated UX; archived XR appendix — 174 counted entries. |
| `research/paths-31-35.md` | R7, corrected: local-first databases/CRDTs, secure/private design, cross-platform consistency, PWAs, native-feeling web apps — 154 entries. |
| `research/paths-36-40.md` | R8, corrected: i18n/l10n, inclusive language, low-bandwidth, sustainability, open design education; 38.2 split — 162 entries. |
| `research/paths-41-45.md` | R9, corrected: accessible libraries, usability testing, design–engineering collaboration, Git-based design versioning, no-code/low-code — 141 entries. |
| `research/paths-46-50.md` | R10, corrected: ethical analytics, content-first design, anti-enshittification, community governance, well-being metrics — 144 entries. |
| `research/supervisor-audit.md` | First supervisor audit: 71.0% accuracy, 20 FAIL and 1,013 WEAK entries, quota-padding diagnosis and repair instructions — verdict FAIL. |
| `research/supervisor-reaudit.md` | Independent re-audit: 96.4% accuracy, 0 FAIL, 70/70 links live, 10/10 rebuilds confirmed — verdict CERTIFIED. |
| `research/FINAL-REPORT.md` | This document: whole-picture synthesis, counted figures, limitations and roadmap. |

---

*Report basis: full read of the vision, master plan, ten research files (2,783 lines in their current form) and both audits; entry, table, URL, honest-note and accuracy figures counted or recomputed from those files. No result in this report was invented or inferred beyond what the files state.*
