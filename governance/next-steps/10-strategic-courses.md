# HUMANUXUI — Strategic Courses of Action

**Agent:** N10 (next-step strategist)
**Date:** 2026-11-29
**Sources:** `governance/JOHARI-ANALYSIS.md`; `HUMANUXUI Vision.md`; `future-stack/STACK-DECISION-REPORT.md` §7–§8; `future-stack/reviews/RECONCILIATION-ADR.md` §D1/§D4.

> **Prioritisation rule.** These courses are ranked by the founder's bar — human-first, open source, anti-surveillance, challenge dogma, "holy shit this is impressive" — not by what is cheapest or most familiar. Where a course is cheap (Stage 0), it is stated as a *precondition*, not as a strategic achievement. Every course names what it deliberately deprioritises. The ADR (`RECONCILIATION-ADR.md` v1.0) is the sole build plan; `fs-*.md` files are evidence, not instructions; the three certified corpora (1,566 entries @ 96.4% / 627 findings @ 154/154 / 457 recommendations @ 315 HIGH) are the project's whole asset.

---

## Course 1 — Evidence-First Bootstrap

**The bet.** Trust is the product before it is a website: commit the 78 files unchanged, then make every claim in them machine-re-resolvable. Build `just verify` (the Stage 1 evidence gate) *before* the site, so the corpus can never silently decay or be quietly rewritten.

**Why it fits the vision.** "Never invent evidence; cite the source file" is the operational form of *design for humans first*. Integrity is anti-dogma: a claim that cannot be re-verified is a claim the reader must take on faith — the exact posture the vision rejects. It is also the only defence against the unknown-unknowns the Johari pass found: no provenance, silent edits, certification badges outrunning their evidence.

**First three moves.**
1. Execute ADR §D1 Stage 0 in the mandated order — `git init` → README → LICENSE(S) → CONTRIBUTING → SECURITY → `AGENTS.md` → ADR-0000 → commit both corpora **unchanged**; declare the ADR the sole build plan and mark `fs-*.md` as evidence.
2. Implement the real evidence gate as one `just verify`: Crossref → OpenAlex → Europe PMC/PubMed, matching title + author surnames + year, seeded with the three historical negative controls (P03 f9 false DOI, P18 f4 sepsis DOI, P19 f10/f11 "Fan & Chen"), ≥80% floor **recomputed**, `NOT_FOUND`/`NO_MACHINE_ID` quarantined, **never fail open**.
3. Encode independence in the forge, not in goodwill: CODEOWNERS to named re-auditors, branch protection (two approvals, code-owner review, approval by someone other than the pusher, stale-approval dismissal, no admin bypass); AI review never counts as an approval.

**Success signal.** A clean clone runs `just verify` green; a planted false DOI is caught and quarantined and the two fake controls 404; every published badge carries score + date + sample size + "unsampled not re-audited".

**Failure signal.** Any claim shipped that cannot be re-resolved; auto-merge on green checks; a badge with no date or sample size; the author certifying their own work.

**Deprioritised:** rendered-site polish, framework selection, catalogue expansion — all until the gate runs.

---

## Course 2 — Invention Before Catalogue

**The bet.** The sharpest unmet demand in the whole programme is the one no fleet has met: **no research file proposes a single unseen-before interaction concept.** Commission the generative/"wow" layer now and measure it, rather than letting the project settle into a well-indexed catalogue of other people's tools. This is the course that decides whether the vision's "holy shit" bar is ever met.

**Why it fits the vision.** It is the only course that directly attacks "re-design, re-vision, re-imagine the way we interact" and "what's been done well needs to be 100x improved." The corpora are defensive — excellent at naming what *not* to do; the vision demands an original *yes*. Grounding each concept in a certified finding keeps invention from becoming decoration.

**First three moves.**
1. Produce the *HUMANUXUI interaction patterns* document with the six named, testable concepts — calm completion ritual (P03 f22 peak-end), honest wait with real work, consent symmetry panel (P17 f13–f15), blameless error recovery (P18 f1/f6/f14), competence-adaptive depth dial (P09 f11–f12 expertise reversal), sound-budget status language (P16 f11/f20) — each citing its finding ID.
2. Build **one** pattern as a real in-browser experiment (recommend: calm completion ritual + consent symmetry panel) with PsychoPy/jsPsych/Gorilla or a browser experiment, against an explicit baseline.
3. Test with 5–10 real designers and assistive-technology users; measure task success, calm and dignity; publish raw results and label them **not validated** until measured.

**Success signal.** At least one pattern that testers spontaneously describe in the founder's terms, backed by measured improvement in task success/calm/dignity over baseline and a repeatable protocol another person can rerun.

**Failure signal.** A document of concepts that was never built; a "wow" claim with no data; an existing tool relabelled as a new interaction; aesthetics rated HIGH and then deferred again.

**Deprioritised:** adding more catalogue rows, MDX/frontmatter work, site theming — until one pattern is built and measured.

---

## Course 3 — Local-First by Default

**The bet.** Make anti-surveillance an architectural property, not a policy paragraph: zero analytics at launch, local inference, offline search, portable scripts runnable on a self-hosted runner, and an exit ramp from every vendor. If measurement is ever justified, it is opted into, self-hosted and aggregate-only.

**Why it fits the vision.** The founding premise is that the internet is being optimised for AI data collection. Shipping a tool that itself collects data would be the project's first recycled recipe. "Open source at every layer" and reversibility are enforced by what the code *does*, including when the vendor changes terms (GitHub Actions, Cloudflare/Netlify preview tiers, Astro→Cloudflare, Deno→Cloudflare are already live watch signals).

**First three moves.**
1. Ship with **zero analytics** and encode the ADR rule that measurement needs a named decision the metric informs; the only permitted path is self-hosted Plausible CE + opt-in Formbricks/LimeSurvey with UMUX-Lite/SEQ and a voluntary calm item — never session replay, GA4, engagement KPIs or personal data in `props`.
2. Publish via MkDocs NG with offline search and no CDN; keep CI as plain portable scripts + `just`, so a self-hosted runner can execute every check; keep the Forgejo exit ramp live via git-level mirroring.
3. Ratify the AI-training policy ("cite yes / train no") with a named owner, date and artefact (`AGENTS.md` + ADR-0001), and verify Cloudflare/Netlify ToS for AI-training clauses before adopting any preview or mirror tier.

**Success signal.** A clean-room audit finds zero third-party egress and zero analytics calls; the full check suite passes on a self-hosted runner without proprietary SaaS; the training policy has an owner and a date.

**Failure signal.** Any engagement KPI, session replay, hosted inference as default, a CLA, or a drift to "cite yes / train yes"; CI that only works on a vendor's platform.

**Deprioritised:** convenience integrations, hosted preview/search/AI SaaS — no matter how polished.

---

## Course 4 — Zero-Rewrite Preservation

**The bet.** The 47-file, 5,604-pipe-line, zero-frontmatter corpus stays byte-unchanged; every derived artefact is **generated**, never hand-edited. Publish through the publisher chosen because it needed no codemod (MkDocs NG), and add licence/attribution data around the corpus rather than into it.

**Why it fits the vision.** "What's been done well before needs to be 100x improved" — improved, not erased. Rebuilding or restructuring certified evidence destroys the only asset the project owns and turns three audited corpora into prose. This is the human-first value of *not* making contributors re-learn a restructured knowledge base.

**First three moves.**
1. Commit all 78 files unchanged and declare the ADR the single builder entry point (the 22 resolved conflicts, 3 of them blockers, must not be re-litigated).
2. Normalise filenames with an explicit mapping table (`P01…P25`, `fs-01…fs-26`) and make `MASTER-RESEARCH-TABLE.md` generated from sources; add a regeneration script and a drift check.
3. Add REUSE/SPDX headers and licence/attribution fields to catalogued tools (including survey instruments PANAS, SUS, PERMA, CSAT) and run an SPDX scan before any starter kit is published.

**Success signal.** `git diff` on the corpora is empty after tooling changes; regenerating the master table is byte-identical; the SPDX/REUSE scan is clean.

**Failure signal.** A frontmatter codemod touching the 47 files; a hand-edited derived table; starter kits shipping tools with unverified or commercial-restricted licences.

**Deprioritised:** authoring convenience, MDX/Starlight, "cleaner" source rewrites — indefinitely.

---

## Course 5 — Challenge the Premise

**The bet.** "Challenge dogma" must include the project's own dogma. The founding premise — that the internet is switching toward AI data collection — has never been measured; ~473 psychology findings were never sampled and 112 research entries are WEAK. Put honest labels and a standing re-audit around all of it.

**Why it fits the vision.** A movement that exempts its own founding story from scrutiny has become the dogma it set out to challenge. Publishing the unsampled tail as *open challenges* is more human-first than presenting an estimate as a census, and it invites the community in instead of asking for trust.

**First three moves.**
1. Commission a dedicated evidence check of the founding premise with a named owner and artefact, and publish the result even if it qualifies or weakens the narrative.
2. Publish every certification with score + date + sample size + "unsampled not re-audited"; start the rolling re-audit of ≥36 psychology findings per cycle.
3. Publish the 112 WEAK research entries and the 47 short tables as open challenges, with a maintenance pass plus scheduled resolver checks; record the DOCX→MD transformation in provenance/CHANGELOG.

**Success signal.** A published, sourced finding that changed or qualified one of the project's own claims; the re-audit cadence running on schedule; no estimate presented as a census.

**Failure signal.** The premise repeated unexamined; a badge implying full coverage; silent edits with no provenance.

**Deprioritised:** a tidier public narrative — honesty outranks marketing.

---

## Courses rejected — and why

| Rejected course | Reason (vision / ADR) |
| --- | --- |
| **Rebuild the research from scratch** | Destroys the sole certified asset (1,566 entries @ 96.4%, 627 findings @ 154/154, 457 recommendations). The ADR and Johari pass both say: never rewrite, operationalise. |
| **Adopt the latest framework for prestige** (Rust/Zig/Mojo/Bun/Deno as foundation; Next.js as default) | ADR §D1/C-03 and the fs-02 anti-hype rule explicitly reject "for prestige." Technology is the servant; a fashionable foundation is a recycled recipe. |
| **Ship analytics at launch** (GA4, session replay, heatmaps) | D4 banned class; "measurement at zero" is an explicit Stage 2 decision. It is the exact surveillance posture the vision opposes. |
| **Convert the corpus to MDX / run a frontmatter codemod on day one** | fs-11 measured the zero-frontmatter corpus; MkDocs NG was chosen precisely to avoid a rewrite. It risks 5,604 pipe-table lines for authoring convenience — technology serving itself, not humans. |
| **Chase SEO / AI harvesting** (`llms.txt` as a standard, `llms-full.txt` dump, blanket crawler blocks, `robots.txt` as enforcement, trusting UA strings) | These are proposals or Internet-Drafts, not standards; `robots.txt` is a request, not enforcement (RFC 9309). Feeding the machine is off-vision; D4 bans the associated classes. |
| **Re-litigate the 22 resolved conflicts / follow both reports at once** | Three were blockers; the ADR is the single builder entry point and the 26 files are subordinate. Reopening them re-creates the failure the ADR was written to end. |
| **Adopt WCAG 3 or APCA as a conformance gate** | Draft/advice, not standards; D4 banned class. Commit to WCAG 2.2 AA plus real AT testing (NVDA/Orca/VoiceOver) before any "accessible" claim. |
| **Hosted proprietary docs/search/AI SaaS as the default layer** | Violates "open source at every layer" and D4. It also reintroduces the vendor-governance and egress risks the local-first course exists to remove. |
| **Build the product shell before the evidence gate** | A check that cannot run reports NOT PROVEN, never PASS. A beautiful catalogue with no gate is an assertion dressed as a resource. |

---

## Recommendation — which course runs first

Run **Invention Before Catalogue** first, and treat Stage 0/Stage 1 (Evidence-First Bootstrap) as a non-negotiable precondition completed in the *same first week* — a table stake, not a competing strategic priority. The reason is the vision's own ordering: the corpora are already certified, the gate is a few days' mechanical work, and the only thing that can still make or break this project is whether it produces one genuinely new, measured human interaction. If we spend the first cycle perfecting tooling, licensing and site build-out, we will end up with a trustworthy, well-indexed catalogue — exactly the "safe and durable, not yet holy shit" outcome the ADR's Consequences warn about. So the creative commitment must be made now, while the bootstrap happens in parallel. The explicit tradeoff: we accept a rougher site, no MDX conversion, no SEO work, no new catalogue rows, and no framework prestige for one cycle, in exchange for a single built-and-measured interaction pattern. Decision gate at the end of that cycle: if one pattern shows measured task-success/calm improvement and survives testing with real designers and AT users, commission the remaining five; if not, fund the four HIGH psychology gaps and re-run the sprint before publishing any "wow" claim.
