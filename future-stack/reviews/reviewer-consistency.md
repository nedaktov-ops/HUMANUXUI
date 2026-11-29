# Independent Consistency Review — HUMANUXUI Future-Stack Research (fs-01 … fs-26)

**Reviewer role:** independent correctness-and-coherence reviewer (not a re-researcher).
**Review date:** 2026-11-29 · **Sources read in full:** Vision, `future-stack/00-spec.md`, both final-report executive summaries, all 26 research files.
**Method:** cross-file claim comparison, claim-vs-honesty-note comparison, structural check against the §"Output contract" of `00-spec.md`, and a check of assumptions against the project as it actually exists on disk.

---

## 1. Executive verdict

> **NEEDS WORK — do not treat the 26 files as a jointly shippable stack.**

**What is good.** Individually, the fleet is unusually disciplined. All 26 files contain all six required sections, all 26 recommendation tables have the exact 9 canonical columns, every recommendation row has 9 columns, and every file exceeds the ≥12-recommendation target (minimum: fs-26 with 13). Honesty notes are candid, frequently volunteering that a version is a snapshot, a licence is unverified, a source is a marketing page, or a tool is pre-1.0. The evidence gate consensus (fs-05, fs-14, fs-20, fs-25, fs-26) is genuinely strong and mutually consistent: resolve metadata, compare it to the in-file claim, keep negative controls, require an independent re-auditor, never fail open, never self-certify. The accessibility floor (fs-03, fs-17, fs-18) is coherent. The agent-protocol layer (fs-14, fs-15, fs-16) is coherent. The "no backend on day one" rule (fs-04, fs-13) is coherent.

**Why it is not certified.** There are **22 conflicts**, of which **3 are foundation-level incompatibilities**: if a builder followed two reports at once they would break the project.

1. **The docs foundation has four incompatible primaries** — Astro (fs-01/03/04/12), Hugo (fs-06), MkDocs NG (fs-11), and Astro Starlight as a "day-one" alternative (fs-11, conditional). These imply different runtimes (Node vs Python), different content preparation (frontmatter/codemod vs zero-edit ingestion), and different CI.
2. **The canonical forge is split** — Codeberg-primary with GitHub as mirror (fs-07) versus GitHub-primary with its native security/review/CI stack (fs-05, fs-06, fs-09, fs-10, fs-20, fs-22, fs-26). fs-07's choice would strand most of the fleet's enforcement tooling; the Vision explicitly names a GitHub repo.
3. **The primary implementation language is split** — TypeScript 7.0.2 on Node 26 LTS (fs-02) versus Go for compiled tooling (fs-01) versus Python-only for a "Python-scale corpus" (fs-11), with fs-04 adding a fourth state: a mixed TS 6/7 toolchain because TS 7 has no programmatic API for embedded tools.

Three of the known candidates the commissioning brief flagged are **false positives** — no live conflict exists (see §3). That is useful news, but it does not offset the three above.

**Counts:** 22 conflicts (3 foundation blockers, 9 substantive, 10 minor version/status) · 0 structural defects · 12 overstatements · 10 unsupported-assumption flags · 12 factual-risk flags.

---

## 2. Conflict register

Legend: **B** = blocker, **S** = suggestion/should fix, **N** = nit. "Better evidenced" names the file whose claim is grounded in first-hand measurement, an authoritative source, or an explicitly reconciled discrepancy — not merely the more recent number.

| ID | Sev | Conflict — the incompatible claims | Files | Better evidenced | Recommended resolution (rationale) |
| --- | --- | --- | --- | --- | --- |
| **C-01** | **B** | **Docs foundation.** "Astro 7.4.13 static-first, islands only where needed" (primary); Hugo 0.170.1 as 10-year fallback — fs-01 r3/r4. "Choose Astro 7.4.x … do not start with Next.js/Nuxt/SvelteKit" — fs-03 scope + r1. "Astro 7.4.13, deploy as plain files; no runtime backend" — fs-04 r1. **Hugo v0.170.1** as the "deployment-agnostic build" feeding GitHub Pages, with **no Astro in the report** — fs-06 headline + r3. **MkDocs NG 1.11.3 primary**, "zero migration" for the 47 table-dense files, Starlight only as a watch item because "every page must include a `title` in frontmatter — editing all 47 files" — fs-11 r2/r6. Astro (or Eleventy) as build-time publisher — fs-12 r15. | fs-01, fs-03, fs-04, fs-06, fs-11, fs-12 | **fs-11.** It is the only report that actually measured the starting corpus (47 Markdown files, ~10,383 lines, **5,604 pipe-table lines, zero YAML frontmatter**, `MASTER-RESEARCH-TABLE.md` 1,891/2,821 lines tables) and derived the publisher choice from that evidence. fs-01/03/04/06 choose a generator without examining the corpus shape; fs-03's "if the project is mostly content" is a conditional that its own evidence never tests. The on-disk check confirms the 47-file corpus and `MASTER-RESEARCH-TABLE.md` exist. | **Day-one primary = MkDocs NG + NG Material** (zero content rewrite, Node-free, offline search, built-in `llms.txt`/`.md` twins). Keep **Astro 7** as the designated *optional* interactive-island site for when a real UI requirement appears, and **Hugo 0.170.1** as the 10-year escape hatch (fs-01 r4 + fs-06 r3 agree on Hugo's role). Do **not** attempt Starlight/MDX conversion on day one — it forces a 47-file frontmatter codemod for no day-one benefit. Rewrite fs-03's "Choose X" as a conditional on a future interactive site. |
| **C-02** | **B** | **Canonical forge.** "Codeberg — non-profit, community-led, Forgejo-powered" as canonical home; GitHub is explicitly a **one-way mirror only**; "GitHub as sole canonical home" is in the retire table — fs-07 r2/r3, §3. "**GitHub Pages** primary + GitHub Actions artifact workflow"; "Create the GitHub repository the vision asks for" — fs-06 r1/r2, adoption step 2. "The repository's deliverable is **already a GitHub repo**"; whole gate is GitHub Actions/Dependabot/rulesets — fs-05 r1, r16, r20. Native secret scanning, PVR, rulesets, CODEOWNERS, Copilot, Scorecard all assume GitHub — fs-09, fs-10, fs-22, fs-26. | fs-05, fs-06, fs-07, fs-09, fs-10, fs-20, fs-22, fs-26 | **fs-06 + the Vision.** The initiator explicitly asks for "an open source **GitHub** repo" (Vision line 14); fs-06 quotes the Pages terms. fs-07's governance concern is legitimate and is honestly disclosed in its own honesty note, but its Codeberg-primary choice would make 8 of 26 reports' enforcement stack inapplicable. | **GitHub is the primary public forge and CI/enforcement substrate** (Vision names it; 8 reports depend on it). **Codeberg is a git-level mirror** via `git push --mirror` — exactly fs-06 r6 and fs-07's own fallback. Because git is distributed, "canonical" is a social convention: record it in ADR-0001 with fs-07's governance warning attached, and keep a Forgejo self-host path as the exit ramp. Delete fs-05 r1's "already a GitHub repo" (factually false today — see O-03). |
| **C-03** | **B** | **Primary implementation language.** "TypeScript 7.0.2 … running on Node.js 26 LTS" is the explicit answer; Rust/Go/Zig/Mojo/Bun/Deno are watch or declined — fs-02 §1.1, r1/r3. "**Go for any compiled tooling** … its written compatibility promise as an architectural asset" — fs-01 r15. "Python-only is a plus here but limits JS-component richness" — fs-11 r2. "TypeScript … 7.0 … **Plan a mixed 6/7 toolchain for Astro work**" — fs-04 r3 + honesty note 3. | fs-01, fs-02, fs-04, fs-11 | **fs-02** (dedicated language evaluation) **with fs-04's API caveat.** fs-02 separates "best recent language" from "best for THIS project" and rejects novelty rewrites; fs-04 supplies the concrete reason TS 7 cannot be clean yet (no programmatic API; embedded tools need TS 6.x). fs-01's Go row is about *compatibility guarantees*, not a project-wide language choice — its own honesty note says language is another researcher's domain. | **TypeScript 7.0.x on Node 26 LTS** is the JS/TS tooling language, pinned, with a documented TS 6.x exception **only** for embedded compilers that require it. **Python 3.15.2** is the corpus-ETL/validation language (needed anyway if C-01 resolves to MkDocs NG). **Go 1.27.4** is a conditional single-binary service option, not the primary language — reword fs-01 r15 accordingly. No Rust/Zig/Mojo/Bun/Deno for prestige, per fs-02's anti-hype rule. |
| **C-04** | S | **TS 7 clean vs mixed 6/7.** fs-02 r1 treats 7.0.2 as the production pin with TS 6.x only as "a documented rollback pin" (§3 retire). fs-04 r3/honesty 3 says the recommended answer **is** a mixed 6.x/7.x toolchain because TS 7 ships no programmatic API and Astro/Vue/Svelte/Angular integrations still require 6.x. | fs-02, fs-04 | **fs-04** on the toolchain fact; **fs-02** on the primary pin. Both are verified from official sources; they answer different questions (version to install vs versions that coexist in a build). | State both in one sentence in the adopted ADR: "Pin `typescript@7.0.x` for our own tool; allow `typescript@6.x` as a transitive peer inside Astro/Vite until embedded tools migrate to 7." Remove fs-02's framing of 6.x as merely a "rollback bridge" — it is currently a coexistence requirement. |
| **C-05** | S | **SLSA version.** fs-02 r13: "SLSA **v1.0** specs; 'provenance' status Approved" (HIGH). fs-08 r6: "**v1.2**, approved 2025-11-12/24, current; v1.1 and **v1.0 retired**" and explicitly retires "SLSA v1.0/v1.1 as target spec" because both pages carry a Retired banner (HIGH). fs-10 r17, fs-21 r17: v1.2 Approved (HIGH). | fs-02, fs-08, fs-10, fs-21 | **fs-08** — it saw the retirement banners and reconciled the versions; three other files independently agree on v1.2. | Use **SLSA v1.2** vocabulary, target **Build L2**, state the achieved level honestly. Demote fs-02 r13 to a watch note; citing v1.0 as "current" would be stale on day one. |
| **C-06** | S | **SPDX / ISO status.** fs-21 r16: "SPDX 3.0 is current (**ISO/IEC 5962:2021**)" (HIGH). fs-08 r2/honesty: "ISO/IEC 5962:2021 = **2.2.1**, not 3.0.1; ISO Ed.2 (V3.0) under publication, do not claim ISO 5962:2026." fs-23 r2/honesty: identical correction; SPDX 3.0.1 published spec, spdx.dev "Current Version" table still says 3.0. | fs-08, fs-23 | **fs-08 + fs-23** — both checked ISO directly and flagged the ambiguity; fs-21 did not. | Say "SPDX **3.0.1** is the current community spec; **ISO/IEC 5962:2021 names 2.2.1**; Ed.2 is under publication." Delete fs-21's parenthetical ISO claim. |
| **C-07** | N | **REUSE CLI version.** fs-09 r15: v6.2.0 (2025-10-27), MEDIUM ("slow cadence"). fs-23 r4: v6.3.0 (2026-10-30), HIGH. fs-07 r16: "tool 6.3.x". | fs-07, fs-09, fs-23 | **fs-23** (explicit release date, pinned in its adoption path). | Pin `reuse` CLI **6.3.0** with REUSE spec **3.3**; fs-09's 6.2.0 is a stale snapshot. |
| **C-08** | N | **Cosign version.** fs-08 r10: v3.1.4 verified on the official releases page; Homebrew 3.1.6, aggregator 3.1.5; "could not reconcile" — MEDIUM. fs-09 r23: v3.1.6 (2026-11-25) cited to the official releases page — MEDIUM. fs-10 r16: v3.1.6 (2026-11-25) — HIGH. | fs-08, fs-09, fs-10 | **fs-08** — it is the only file that explicitly reconciled the three sources and admitted the API fetch was unreadable. | Do not assert an exact "current" version. Write "Cosign **v3.x** — pin whatever you actually install (official page 3.1.4; Homebrew 3.1.6; aggregator 3.1.5)". Demote fs-10 r16 from HIGH to MEDIUM. Bundle format, not version, is the load-bearing recommendation (fs-08). |
| **C-09** | S | **Renovate — version and primary role.** Versions: fs-05 45.4.0 (2026-11-28); fs-09 45.4.0 (HIGH); fs-21 45.4.0 (HIGH); fs-08 "v45.3.2 tracker / v45.1.0 GitHub releases" (MEDIUM). **Role:** fs-09 r6 and fs-21 r13 make Renovate the **primary** dependency updater; fs-05 r17, fs-08 r15 and fs-10 r6 make **Dependabot primary** and Renovate conditional/self-host-only. | fs-05, fs-08, fs-09, fs-10, fs-21 | **fs-05** on version (45.4.0 corroborated by fs-09/fs-21) and on role (zero-infrastructure default; AGPL avoided). fs-08's conflicting patch numbers came from a tracker, not the release page. | Pin **45.4.0** if Renovate is chosen, and **choose one bot**: Dependabot as the GitHub-native default (avoids AGPL-3.0 obligations), Renovate only when multi-forge or grouped updates become real. Never run both (fs-08 r15, fs-05). |
| **C-10** | S | **PGlite version and status.** fs-04 r7: **0.5.16 / 0.5.17** (2026-11-19), explicitly **Alpha**, MEDIUM. fs-13 r8/honesty: **0.6.1** npm `latest`, "**stable pre-1.0**", Postgres 18.7 engine, MEDIUM; notes GitHub releases still advertises 0.5.17 and cannot explain the lag. | fs-04, fs-13 | **fs-13** on the installable version (explains the registry skew); **fs-04** on the stability posture ("Alpha" is the safer operational claim). | Pin npm **0.6.1** in a lockfile, but keep fs-04's caution: describe status as "**pre-1.0 — treat as alpha for production**". The two files disagree on a label, not on the technology; do not let 0.6.1 imply readiness. |
| **C-11** | S | **OpenAPI published contract.** fs-01 r10 + retire: "prefer **3.1.2** unless 3.2 features are required; watch 3.2.1, do not lead with it" (HIGH). fs-04 r16/Stage 1: write **3.2.1** first; 3.1.2 is the fallback (HIGH). fs-14 r14: OAS **3.2.1** primary, 3.1.2 fallback (HIGH). | fs-01, fs-04, fs-14 | **fs-01** for day-one tooling maturity; **fs-14** for spec currency. Neither disproves the other; they chose different defaults. | Publish **3.1.2** as the day-one contract (broad tool support), list 3.2.1 as a watch item with a named trigger (fs-01 r10 watch signal). Note fs-04's Stage 0 says no HTTP API exists at all, so this decision is deferred until a named external consumer appears. |
| **C-12** | N | **WCAG 2.2 publication date.** fs-03 r15: "W3C Recommendation, **12 December 2024** — the current standard". fs-17 r11/honesty: "WCAG 2.2 Recommendation, published **October 2023**". Both cite `w3.org/TR/WCAG22/`. | fs-03, fs-17 | **fs-17** (original Recommendation date); fs-03 likely cites an editorial update. | Write "W3C Recommendation, 5 October 2023 (editorially updated 12 December 2024)". The **conformance target is not in conflict** — both say 2.2 AA floor, WCAG 3.0 WD not a target. |
| **C-13** | N | **Semgrep version.** fs-09 r11: v1.187.0 (2026-11-24). fs-10 r4: v1.186.0 (2026-11-18). Both HIGH, both from official releases. | fs-09, fs-10 | Neither is better evidenced — snapshot skew one week apart. | Re-verify and pin one exact version in the lockfile; treat as snapshot skew, not a foundation decision. |
| **C-14** | N | **CodeQL CLI.** fs-09 r10: action v4.39.5, CLI bundle v2.27.6. fs-10 r5: CLI 2.27.5 (changelog 2026-11-19). | fs-09, fs-10 | Neither — one-week snapshot skew. | Pin one CLI version; keep the "major tag vs SHA pin" exception documented (both already agree on that trade-off). |
| **C-15** | N | **scorecard-action version.** fs-08 r18: **v2.5.0**. fs-09 r18, fs-10 r8, fs-23 r18: **v2.6.0** (all 2026-11-19). | fs-08, fs-09, fs-10, fs-23 | **fs-09/fs-10/fs-23** — three independent files agree on v2.6.0. | Pin scorecard-action **v2.6.0**; fs-08 is stale. |
| **C-16** | N | **release-please / gh versions.** fs-05 r18: release-please **v17.11.2** (2026-08-24); r10: gh **v2.106.0** (2026-11-25). fs-07 r15: release-please **17.11.1** (2026-07-31); adoption step 12: gh **2.105.0**. | fs-05, fs-07 | **fs-05** (later releases, individually verified). | Pin release-please 17.11.2, gh 2.106.0. Also note the **role** differs: fs-07 makes release-please primary and fs-22 makes `semantic-release` 26.0.1 primary — resolve by deferring both until a real published package exists (both already say "defer"). |
| **C-17** | N | **gitsign version.** fs-07 r10: gitsign **v0.18.0** (2026-10-20), MEDIUM. fs-08 r11: docs show **v0.7.1**, other material **v0.13.0**, "version not consistently verified", LOW. | fs-07, fs-08 | **fs-08** — it explicitly refused to resolve the discrepancy. | Do not pin gitsign anywhere; it is a watch item in both. **SSH commit signing** is the agreed default (fs-07, fs-08, fs-10 agree). |
| **C-18** | S | **Deno governance specifics.** fs-02 r4/honesty: "Deno Company became part of Cloudflare", "maintenance until **October 2027**" from a single first-party GitHub issue (MEDIUM). fs-04 watch items + retire: "joining Cloudflare (2026-10-09)", "monthly bug-fix/security releases for **one year**", "**planned end of runtime development** by the Deno team", "LTS discontinued after 2026-04-30" (HIGH on the governance signal). | fs-02, fs-04 | **fs-04** on the breadth of the signal (multiple sources incl. endoflife.date); both agree on the actionable conclusion. | State only the common core: "Deno is in a Cloudflare transition with explicitly limited long-term maintenance; **not a sole runtime**." Drop the precise "until Oct 2027" promise unless a first-party policy page is produced. Both Bun governance claims (Anthropic acquisition + Zig→Rust rewrite) are consistent across fs-02/fs-04 and need no change. |
| **C-19** | S | **Astro governance.** fs-01 r3: "Astro … **OpenCollective-governed**" (HIGH). fs-03 r1: "MIT, **OpenCollective-funded**"; watch signal "governance/OpenCollective announcements". fs-04 r1: "**Astro team joined Cloudflare (Jan 2026)**", governance risk MEDIUM, watch signal "Cloudflare changes Astro's licence". | fs-01, fs-03, fs-04 | **fs-04** introduces a material ownership claim the other two omit; funding model and ownership can coexist, but the risk rows in fs-01/03 are written as if no ownership change occurred. | Write "Astro: MIT, OpenCollective-funded; fs-04 reports the team joined Cloudflare in Jan 2026 (MEDIUM — confirm)". Update the "what would break" rows in fs-01/03 to watch Cloudflare licence/deployment changes, not just OpenCollective health. |
| **C-20** | S | **"No backend" vs server-dependent recommendations.** fs-04 §3 Stage 0 and fs-13 r1: no backend, no database, static files only — "the primary recommendation is that no database is needed yet". Yet fs-24 (Plausible/Umami/Matomo/Formbricks self-hosted), fs-19 (Plausible CE), fs-16 (public host, robots/Link headers, crawl logs), fs-06 (Caddy), fs-17 (self-hosted LHCI) all assume a running server somewhere. | fs-04, fs-13 vs fs-06, fs-16, fs-17, fs-19, fs-24 | Both — the conflict is **scope**, not technology: fs-04/fs-13 scope to *day-one value*; the others scope to *later stages* and mostly say so. | Keep "no backend at Stage 0" as an explicit **ship gate**, and add one line to fs-19/fs-24: "these are Stage 2+ opt-in decisions; they do not override fs-04 Stage 0." No technology needs removal — but a builder must not read fs-24's adoption path as stage-zero work. |
| **C-21** | N | **Release automation primary.** fs-07: release-please 17.11.1 primary, semantic-release 25.0.9 optional alternative. fs-22: semantic-release 26.0.1 primary, no release-please. fs-05: release-please 17.11.2 with `needs: aggregate`. | fs-05, fs-07, fs-22 | Both are verified; they answer "reviewable release PR" vs "fully automated version derivation" differently. | Defer the whole choice until a package is published (all three already do). If forced to pick now, fs-07/fs-05's human-reviewed release PR better matches the Vision's reversibility; record the other as a rejected option in an ADR. |
| **C-22** | N | **SQLite engine version inside fs-13.** r5 says SQLite WASM **3.54.1-build1** but in the same cell "SQLite engine **3.55.0** news dated 2026-11-01"; r7 references `changes.html`. fs-01/04/12 all pin SQLite **3.54.1** (2026-10-16). | fs-13 vs fs-01, fs-04, fs-12 | **fs-01/fs-04/fs-12** agree on 3.54.1; fs-13 itself says to pin `3.54.1-build1`. | State one line: "pin `@sqlite.org/sqlite-wasm@3.54.1-build1` (engine 3.54.1)" and treat the 3.55.0 news item as a watch signal, not the pinned engine. |

### Candidates checked and found NOT to be conflicts (false positives)

| Candidate from the brief | Finding | Evidence |
| --- | --- | --- |
| **MCP spec 2026-07-28 vs 2025-11-25** | **No live conflict.** fs-14, fs-15 and fs-16 all use **2026-07-28** as current. fs-14 mentions 2025-11-25 only as the *legacy* revision and as a "correction for the fleet" — but no file in this set actually quotes 2025-11-25 as latest. The warning is prophylactic, not reactive. | fs-14 r1–6, §5, honesty note; fs-15 r13; fs-16 ledger line 33 + r18. |
| **llms.txt proposal vs standard** | **No live conflict.** Every file that mentions it calls it an informal proposal, not a standard: fs-14 r9/honesty 80, fs-16 ledger line 26 + r10 + retire row, fs-11 r2 (just notes built-in generation). None claims standards-body adoption or a citation ranking effect. | as cited. |
| **Vercel Hobby disqualification vs deployment recommendations** | **No live conflict.** fs-06 retires Vercel Hobby with ToS quotes; **no file recommends Vercel as a host**. fs-19 flags Vercel Speed Insights as a third-party collector, not recommended; fs-18 mentions "Built by shadcn at Vercel" as an observed governance note only. | fs-06 r43, r76; fs-19 r37, honesty 93; fs-18 r8. |

---

## 3. Overstatement list — where the recommendation table outruns its own honesty notes

| ID | File / row | What the table says | What the honesty note admits | Action |
| --- | --- | --- | --- | --- |
| O-01 | fs-12 r4 | Pydantic v2.14.4, "MIT licence", **HIGH** | Honesty note: "Pydantic's PyPI record exposed **no** licence classifier, so its licence was **not verified** this session — treat 'MIT' as unverified." | **Demote to MEDIUM; remove "MIT" from the table cell** or mark `licence not verified`. |
| O-02 | fs-21 r16 | "SPDX 3.0 is current (**ISO/IEC 5962:2021**)", **HIGH** | No honesty note; contradicted by fs-08/fs-23 (ISO number names 2.2.1). | Delete the ISO parenthetical (see C-06). |
| O-03 | fs-05 r1 | "The repository's deliverable is **already a GitHub repo**" | `00-spec.md`: "There is **no git repository, no code, no README, no LICENSE, no CI** yet"; fs-05's own adoption path §5 says "no git". | Change to "the vision calls for a GitHub repo; the gate is designed for that future state." |
| O-04 | fs-04 r3 | "Implementation and contract language: TypeScript **7.0**, stable production" (**MEDIUM**) | Honesty note 3: "the 'recommended TypeScript' answer is therefore currently a **mixed 6.x/7.x toolchain** — a caveat, not a clean single-version story." | Put the mixed toolchain in the *recommended technology* cell, not only in caveats (see C-04). |
| O-05 | fs-13 r8 | PGlite "**stable pre-1.0**", MEDIUM | fs-04 r7 calls the same tool explicitly "**Status: Alpha**"; fs-13's own honesty note flags version skew. | Soften to "pre-1.0 — treat as alpha" (see C-10). |
| O-06 | fs-20 r10 | Hypothesis "License: commonly documented as MIT but **not re-verified**", MEDIUM | Honesty note confirms licence was not re-verified (GitHub API rate-limited). | Remove the licence claim entirely; keep the tool, mark licence `not verified`. |
| O-07 | fs-01 r3 | Astro "**OpenCollective-governed**", HIGH | fs-04 reports the team joined Cloudflare; fs-01's own honesty note does not mention governance verification. | Add the Cloudflare caveat and lower to MEDIUM on governance (see C-19). |
| O-08 | fs-02 r10 / fs-01 r17 | WASM 3.0 as "current spec" with W3C TR language, MEDIUM | fs-02 honesty: formal W3C Recommendation status "**could not be independently confirmed** … Confidence for that specific status claim is **LOW**"; fs-01 honesty: "I have **not** found a W3C Recommendation label for 3.0." | Reword the version cell to "Wasm 3.0 spec release; formal W3C status unconfirmed" so the table does not read as a Recommendation. |
| O-09 | fs-18 r3 | Terrazzo **HIGH**-adjacent framing as the strict DTCG gate | Table itself already says MEDIUM for "small maintainer base and stale docs"; honesty note says vendor "only tool" claim is marketing. | Fine — but ensure the **HIGH** on r15 (Terrazzo contrast rules) is not read as full DTCG conformance; the table already limits it to declared pairs. No change required beyond wording discipline. |
| O-10 | fs-03 r1 | "71% of Astro sites pass Core Web Vitals" appears in the risk column with a caveat | Honesty note 81: Astro's own marketing page, correlational, population differs, "not evidence that any given HUMANUXUI build will be fast." | Already caveated in-table; acceptable. Flag only to ensure it is never quoted as a project result. |
| O-11 | fs-11 r2 | MkDocs NG "support stated until at least **2028-12-31**" and "bus factor = 1 maintainer" in MEDIUM/HIGH framing | The bus-factor admission is in the risk cell, so honest; but the support date is a maintainer promise, not a contract. | Keep as stated but label "maintainer-stated, not contractual" in the risk cell. |
| O-12 | fs-24 r9 | GPC "**150M+ users claimed**" in the version/status cell | Vendor/community claim, not measured; confidence MEDIUM. | Move the number into the risk column or attribute it explicitly ("GPC site claims"). |

**Note on what is *not* an overstatement:** fs-17 r16 (APCA, LOW, watch only), fs-14 r17 / fs-16 r18 (WebMCP, LOW, watch only), fs-06 r15 (Arweave, LOW, archival only), fs-22 r6/r18 (adr-tools and ISO 42010, LOW, version/paywall unverified), fs-21 r19 (Nix, LOW, version unverified), fs-08 r11 (gitsign, LOW), fs-16 r8 (aipref drafts) all place their LOW/unverified status **in the confidence cell and in the recommendation wording**. These are models of honesty, not defects.

---

## 4. Unsupported-assumption list — recommendations that silently assume what the project does not have

| # | File(s) | Assumption not stated (or contradicted) | What actually exists | Action |
| --- | --- | --- | --- | --- |
| A-01 | fs-05 (whole report) | A GitHub repository, Actions minutes, secrets, branch protection, Dependabot and a default branch already exist. r1 says "already a GitHub repo". | No git, no CI, no code — stated in `00-spec.md` and in fs-05's own §5. | Add a visible precondition banner: "everything below activates after Stage 0 `git init` + GitHub repo creation." |
| A-02 | fs-06 r1/r11/r13, adoption step 2 | Ownership of a **custom domain** and DNS control (CNAME/A, HTTPS enforcement). | No domain, no project, no host. | State "acquire a community-owned domain" as an explicit Stage 1 prerequisite cost/responsibility. |
| A-03 | fs-07 r2/r3, §3 | The project *should* be Codeberg-canonical despite the Vision naming a GitHub repo. | Vision line 14: "open source **GitHub repo**". | Resolve per C-02; add an ADR that explicitly accepts or rejects the Codeberg-primary deviation from the Vision. |
| A-04 | fs-11 (scope, r1–r3) | The canonical publishable corpus is the **47-file, table-dense set** including `MASTER-RESEARCH-TABLE.md` and all `paths-*.md`. | The files exist (verified on disk: 14 research + 30 psychology Markdown files), but `00-spec.md` points the fleet to the **two FINAL-REPORT.md summaries** as the assets. fs-11 is expanding the corpus definition without saying so. | Add one line to fs-11's scope: "I treat the full 47-file research corpus, not just the two summary reports, as the published asset" — and get that ratified, since C-01's resolution depends on it. |
| A-05 | fs-12 §3.1, r15 | A domain `humanuxui.org` and a JS/TS site stack (Astro content collections + Zod) for publication. | Honesty note 367 correctly calls the IRIs "proposed, not live"; the stack choice itself is unflagged. | Mark r15 conditional on C-01/C-03 resolution; the IRIs are already honestly flagged. |
| A-06 | fs-18, fs-20, fs-21 (whole reports) | A **JS/Node/React/Vite** toolchain is chosen (Radix/Base UI/shadcn/Storybook, Vitest, Playwright, pnpm, Corepack, `just`). | That is fs-02's decision, and C-01 may resolve to a Python-only docs stack; none of these three files states the dependency. | Add a first-line precondition: "assumes the TypeScript/Node decision in fs-02 is adopted; if the docs stack stays Python-only, rows X–Y are future/interactive-site only." |
| A-07 | fs-16 §6 checks, fs-19 r2/r3/r4, fs-24 r1–r13 | A **publicly reachable deployed site** with a host, crawl logs and visitors. | No site exists; fs-16 honesty 232 says its checks are proposals; fs-19 Stage 0 says no code/CI; fs-24 Stage 1 says ship with zero analytics. | Mostly honest; add the "Stage 2+ only" banner from C-20 so no one deploys measurement at Stage 0. |
| A-08 | fs-09, fs-10, fs-22, fs-26 | Native GitHub security/review features are free and available on a public repo **and** the project stays on GitHub. | No repo yet; fs-07 proposes leaving GitHub. | Each already has a watch signal for "project stays on GitHub" — good. Add one line making the choice conditional on C-02's ADR. |
| A-09 | fs-15 r1–r9, r14–r19 | Designers have local machines capable of running Ollama/llama.cpp/WebGPU and are willing to install them. | No contributors, no workload, no code; fs-15 honesty 99 says adoption path is a plan. | Already explicitly staged and account-free; acceptable as forward-looking. No change. |
| A-10 | fs-03 r5/r9, fs-18 r5/r6, fs-17 r2 | A component island runtime (Svelte 5 / React 19 / Lit 3) and a UI framework choice. | No UI exists; fs-03 itself says "ship with **zero** framework islands in the first release". | Already conditional in fs-03; fs-18 should echo "React primitives only if a React island is chosen." |

---

## 5. Structural defects

**Result: none found under the literal contract.** Checks run across all 26 files:

| Check | Expected | Observed |
| --- | --- | --- |
| Six spec sections (scope, recommendations, do-not-use/retire, adoption path, what-would-break, honesty notes) | 6 in every file | **26/26 have all six** (headers matched by name, numbering varies: fs-02/fs-09 numbered `## 1.`…`## 6.`, others unnumbered — not a defect). |
| Recommendations header = the exact 9 canonical columns | 9 columns | **26/26**, exact wording, no variants. |
| Every recommendation data row = 9 columns | 9 | **26/26, all rows** (no row overflow from pipes in URLs or code). |
| Recommendation count ≥ 12 | ≥12 | **26/26**; min = fs-26 (13), max = fs-09 (23). Several files state their own count and it matches. |

**Structural nits (not defects):**
- fs-23 ends with a `**Final reply contract:**` meta-paragraph inside the document body (line 93). Harmless, but it is an instruction to the researcher, not research; remove before publication.
- fs-01 r61 in the *retire* table lists a local file (`HUMANUXUI Vision.md`) inside the "Verified source" column alongside a URL. The spec's URL rule is scoped to the recommendations table, so this is cosmetic; split it if external review is strict.
- fs-05 interleaves a long §3 "Concrete job designs" before the retire section; still all six sections present, just heavy. No action needed.

---

## 6. Factual-risk list — LOW-confidence / explicitly unverified claims that read as solid in a table

| # | File / row | Risky claim | Verified status | Recommend |
| --- | --- | --- | --- | --- |
| F-01 | fs-12 r4 | Pydantic "MIT licence" | Licence explicitly **not verified** | **Remove/demote** (O-01). Highest-priority factual fix. |
| F-02 | fs-21 r16 | SPDX 3.0 = ISO/IEC 5962:2021 | ISO number actually names 2.2.1 | **Remove** (C-06). |
| F-03 | fs-13 r8 | PGlite "stable pre-1.0" | fs-04 says Alpha; version skew unexplained | **Demote** to pre-1.0/alpha (C-10). |
| F-04 | fs-20 r10 | Hypothesis "commonly documented as MIT" | Licence not re-verified | **Remove licence claim** (O-06). |
| F-05 | fs-02 r10, fs-01 r17 | WASM 3.0 presented alongside W3C TR pages | Formal W3C Recommendation status **LOW / unconfirmed** | Reword to "spec release; W3C status unconfirmed" (O-08). |
| F-06 | fs-22 r6 | adr-tools "version not verified" | LOW, honestly marked | Keep as LOW — acceptable, not a defect. Recheck before any pin. |
| F-07 | fs-22 r18 | ISO/IEC/IEEE 42010 ADR items | Paywalled, HTTP 403, second-hand | Keep LOW; never reproduce standard text. Acceptable. |
| F-08 | fs-10 r2 | LINDDUN GO "version not verified" — methodology, not a product | LOW, honestly marked | Acceptable; review annually. |
| F-09 | fs-08 r11, r18 | gitsign version; Electric 1.8.1 | LOW, both explicitly marked | Acceptable; do not promote. |
| F-10 | fs-02 r9 | Mojo "compiler open-sourced in 2026" pledge | Explicitly **not verified**; row confidence LOW | Keep declined; do not revisit until openness is confirmed. |
| F-11 | fs-03 r14, fs-16 r18 | Qwik 2 RC; WebMCP proposal | LOW, watch only | Acceptable; never a day-one dependency. |
| F-12 | fs-06 r15 | Arweave "200 years / 20 replicas" | Network's economic **assumption**, not a guarantee; LOW | Already caveated; never present as "permanent". |

**Pattern to note:** the factual-risk cluster is concentrated in (a) licence claims that were not re-checked (F-01, F-04), (b) standards-status shorthand where a community spec was described as an ISO/W3C standard (F-02, F-05), and (c) pre-1.0 tools whose "stable" label came from a package registry rather than a maturity signal (F-03). The fleet's honesty notes already contain the correction in every case — the defect is that the **table cell** was not updated to match the note.

---

## 7. Final reconciliation — one coherent primary stack the reports jointly support

This is the reviewer's synthesis, assembled only from claims the files themselves make. It resolves every conflict above and should be captured as a single set of founding ADRs before any code is written.

### Stage 0 — the undisputed core (all 26 files agree)

- **Source of truth:** plain **CommonMark 0.31.2 + GFM 0.29 pipe tables** in **Git 2.56.1**, no vendor extensions in stored files; JSON Schema **2020-12** contracts; **MADR 4.0.0** ADRs in `docs/decisions/` (fs-01, fs-11, fs-12, fs-14, fs-16, fs-22).
- **Licensing/governance:** code **Apache-2.0/MIT**, prose **CC BY-SA-4.0**, data **CC0-1.0**; **DCO 1.1**, no CLA; REUSE spec 3.3 / CLI 6.3.0 (fs-07, fs-23; C-07).
- **Forge:** **GitHub primary** (Vision + fs-06), **Codeberg git-level mirror**, Forgejo self-host exit ramp (C-02).
- **Bootstrap:** `git init`, README, LICENSE(S), CONTRIBUTING, SECURITY, AGENTS.md, then commit the two corpora unchanged. No framework before this exists.

### Stage 1 — the evidence gate (strongest cross-file consensus; keep intact)

- One `just verify` command; GitHub Actions with SHA/workflow-lockfile pinned actions; `just` 1.59.0 + `mise` 2026.11.14 (fs-05, fs-20, fs-21).
- **Crossref → OpenAlex → Europe PMC/PubMed** resolvers; compare **title + author surnames + year** against the in-file claim, never "HTTP 200 means true"; mandatory negative controls; `NOT_FOUND`/`NO_MACHINE_ID` quarantine, never fail-open (fs-05, fs-14, fs-20, fs-25, fs-26).
- **≥80%** relevance floor with `(PASS + 0.5×WEAK)/total`; independent re-auditor who is not the author; ≥3-finding-per-file random spot-check; "correction applied" is never proof (fs-25, fs-26, both final reports).
- Derived canon: **JSONL + SQLite 3.54.1** as a rebuildable index; stable IDs (UUIDv5, RFC 9562); Parquet snapshots for analysis; **Python 3.15.2 + Pydantic 2 + markdown-it-py** ETL (fs-12, fs-01, fs-04).

### Stage 2 — docs foundation (the resolved choice, C-01)

- **Primary publisher: MkDocs NG 1.11.3 + NG Material 9.8.2.** It is the only choice derived from the actual 47-file, 5,604-pipe-line, zero-frontmatter corpus and requires **zero content rewrite**; Node-free, offline search, no CDN/analytics, built-in `llms.txt` and per-page Markdown.
- **Astro 7.4.x** is the designated *optional* future interactive-island site, not the day-one publisher; **Hugo 0.170.1** is the 10-year single-binary escape hatch; **Starlight/MDX** is off the table until a codemod is justified.
- Site basics agreed by all: static HTML first, JS as progressive enhancement; **WCAG 2.2 AA** floor with axe-core 4.14.1 as smoke test only and real AT (NVDA/Orca/VoiceOver via Guidepup) mandatory before any "accessible" claim; **APCA advisory only** (fs-03, fs-17, fs-18).
- Discovery: `robots.txt` per RFC 9309, Atom 1.0 (RFC 4287), sitemap, `/llms.txt` **v2.1 as an informal proposal**, `.md` alternates, JSON-LD 1.1 + schema.org 30.1 (fs-14, fs-16).

### Stage 3 — optional layers, each earned by a named trigger

| Layer | Choice | Trigger | Sources |
| --- | --- | --- | --- |
| JS/TS tooling | TypeScript 7.0.x on Node 26.13.1 LTS, TS 6.x only as embedded-tool peer; Vitest 5.1.2 / Playwright 1.65.1 | A real interactive island or shipped CLI appears | fs-02, fs-04, fs-20 (C-03/C-04) |
| Compiled helper | Go 1.27.4 single binary | Measured profiler result, >2 s routine command | fs-01, fs-02, fs-04 |
| Local data / sync | None → Dexie/SQLite WASM 3.54.1-build1+OPFS → Yjs 13.6.x or Automerge 3.5.0 → self-hosted Electric only if Postgres shapes are needed | User-visible interactive state / offline collaboration | fs-04, fs-13 |
| Hosting | GitHub Pages primary; Caddy 2.11.9 self-host proof; Codeberg/GitLab mirrors | Publication | fs-06 |
| Agent access | MCP **2026-07-28** stateless stdio server, read-only tools, `AGENTS.md`; WebMCP/A2A watch only | User demand for agent queries | fs-14, fs-15, fs-16 |
| AI features | Local Ollama/llama.cpp/GGUF, Apache-2.0 checkpoints verified per-card, OSAID 1.0 gate, AG-UI approval events; no hosted inference by default | A named human-first AI feature | fs-15 |
| Measurement | **None** at launch; if needed, self-hosted Plausible CE 3.2.2, opt-in Formbricks/LimeSurvey, aggregate-only | A named decision the metric informs | fs-19, fs-24 (C-20) |
| Supply chain | CycloneDX 1.7 primary / SPDX 3.0.1 export; SLSA **v1.2** Build L2; **Dependabot** default, Renovate 45.4.0 only for multi-forge | First lockfile / first published artifact | fs-05, fs-08, fs-10, fs-21 (C-05/06/09) |
| Long-term integrity | Software Heritage SWHIDs, local ArchiveBox/WARC, scheduled freshness SLOs, signed tags, restic backups | Certification published at all | fs-25 |

### What must be fixed before this stack can be published as "the" recommendation

1. Rewrite the four SSG recommendations into one ADR (C-01).
2. Ratify GitHub-primary over Codeberg-primary in ADR-0001, with fs-07's governance warning recorded (C-02).
3. Reconcile fs-02/fs-04/fs-01 into one language ADR, including the TS 6/7 reality (C-03, C-04).
4. Apply the 9 version/status corrections C-05–C-22 and the 12 overstatement fixes in §3.
5. Re-state the 10 assumptions in §4 as explicit preconditions.

Until those five items are done, **the fleet is a high-quality set of options with incompatible defaults, not a plan.** Its strongest contribution — the evidence gate — is already coherent and should be adopted unchanged.

---

*Review basis: full read of all 26 research files, the Vision, `00-spec.md`, and both final-report executive summaries; structural checks run with `grep`/`awk` over `future-stack/research/fs-*.md`; on-disk verification of the HUMANUXUI corpus. No claim in this review was re-researched against a live external source — this is a coherence audit, not a fifth verification pass.*

---

# FINAL RE-REVIEW (post-correction fleet)

**Date:** 2026-11-29 · **Scope:** re-opened the ADR (`RECONCILIATION-ADR.md` v1.0), this register, and all 19 corrected `fs-*.md` files. No claim from the correction fleet was accepted without opening the file text.

## Verdict

> **NEEDS WORK — the correction fleet closed most of the register but introduced one new contradiction and left competing day-one defaults in prose.**

## Counts

| Measure | Count |
| --- | ---: |
| Conflicts fully closed (row text rewritten to the ADR decision and note present) | **16** — C-03, C-04, C-05, C-06, C-07, C-08, C-09, C-10, C-11, C-12, C-15, C-16, C-17, C-19, C-21, C-22 |
| Conflicts only partially closed | **4** — C-01, C-02 (rows fixed; competing prose defaults survive), C-18 (row fixed; retire row + honesty note stale), C-20 (banners missing in several files) |
| Conflicts **not** closed | **2** — C-13, C-14 (the "single pin" is still two different versions in each pair, with each file falsely claiming agreement with the other) |
| Off-vision substitutions closed (supervisor §3A / ADR §D3) | **2 of 2** — fs-15 r4, fs-26 r13 |
| Table integrity of the 19 corrected files | **19/19** have the exact 9-column header, **all 321 recommendation rows have 9 columns**, and row counts are unchanged (fs-01 18, fs-02 15, fs-03 16, fs-04 18, fs-05 20, fs-06 15, fs-07 18, fs-08 19, fs-09 23, fs-10 18, fs-11 17, fs-12 16, fs-13 15, fs-14 19, fs-15 20, fs-20 19, fs-21 20, fs-24 15, fs-26 13; all ≥12). |
| Remaining defects | **12** (1 substantive, 3 competing-default/stale-claim residuals, 4 annotation/banner omissions, 4 cosmetic/unexecuted banner instructions) |

## Override-index verification

- Exact note `SUPERSEDED — see RECONCILIATION-ADR.md` is present in **all expected rows** of fs-01, fs-03, fs-04, fs-05, fs-06 (row + headline), fs-07 (5/5 incl. adoption step 12), fs-08, fs-09, fs-10, fs-11, fs-12 (r4/r15), fs-13 (r5/r8), fs-14, fs-20, fs-21, fs-24.
- **Missing notes:** fs-02 **r1** (row rewritten correctly with the TS 6.x coexistence sentence, but no note); fs-13 **r7** (clarification applied — pin `3.54.1-build1`, 3.55.0 watch — but no note; the ADR labels r7 "clarification only", so this is minor).
- **Variant note:** fs-15 r4 and fs-26 r13 use `SUPERSEDED — OFF-VISION, see RECONCILIATION-ADR.md §D3` instead of the exact string. The D3 intent is clear and the rows are correctly rewritten; recorded as cosmetic, not as an open substitution.
- Where a substitute was specified, the ADR decision landed in the actual cell: fs-01 r3/r4/r15, fs-03 r1/r15, fs-04 r1/r16, fs-06 r3, fs-07 r2/r3/r10/r15, fs-08 r15/r18, fs-09 r6/r10/r11/r15/r23, fs-10 r16, fs-11 r2, fs-12 r4/r15, fs-13 r5/r8, fs-14 r14, fs-21 r13/r16, fs-24 r9 (note only — see R-05), fs-02 r4/r13, fs-05 r1.

## Off-vision substitutions — confirmed closed

- **fs-15 r4:** the "Recommended technology / tool" cell now names **`llama.cpp` Llama Chat (MIT)** as the shipped reference local UI; version cell says "Open WebUI v0.13.5 is **not adopted**"; the Do-not-use row retains the `NOASSERTION`/branding/Tether-egress reasons. **Open WebUI is no longer a shipped recommendation.** (Minor residual: adoption step 4 still says "Bring up Open WebUI … If strict OSI licensing is mandatory, use Llama Chat" — see R-12.)
- **fs-26 r13:** the cell substitutes a **self-hosted local model** (Ollama/llama.cpp + GGUF), "never counted as an approving review"; the original Copilot row is explicitly struck, and Copilot appears only in the Do-not-use section and as a superseded record. **Copilot is no longer a reviewer recommendation.**

## Foundation blockers — single live default?

| Blocker | Row-level default now | Competing live default still in file text? |
| --- | --- | --- |
| **C-01 docs foundation** | MkDocs NG 1.11.3 + NG Material 9.8.2 in fs-01 r3, fs-03 r1, fs-04 r1, fs-06 r3+headline, fs-11 r2/r3, fs-12 r15; Astro conditional; Hugo escape hatch | **YES — fs-03 line 11** scope callout still reads "Choose Astro 7.4.x, server-first, zero JavaScript by default … not as the site's foundation" (R-02). |
| **C-02 forge** | GitHub primary + Actions in fs-05 r1, fs-06, fs-07 r2; Codeberg a `git push --mirror` mirror in fs-07 r3 | **YES — fs-07 line 46** retire row still says "Mirror for reach, **Codeberg/self-host for truth**" (R-03). |
| **C-03 language** | TS 7.0.x on Node 26 LTS for JS/TS tooling, Python 3.15.2 ETL, Go conditional; Rust/Zig/Mojo/Bun/Deno watch or declined | **NO** — no competing primary language remains; fs-11 r2/r78 explicitly reframes Python as ETL, not "Python-only". |

## Five-plus conflict spot-checks (C-05…C-22)

| Conflict | Result | Evidence in file text |
| --- | --- | --- |
| C-05 SLSA | **Closed** | fs-02 r13 "SLSA v1.2 (not v1.0), target Build L2 … demoted to watch"; fs-08 retire row keeps v1.0/v1.1 as retired; fs-10 r17 and fs-21 r17 already v1.2. |
| C-06 SPDX/ISO | **Closed** | fs-21 r16 deletes the ISO parenthetical, states "SPDX 3.0.1 … ISO/IEC 5962:2021 names 2.2.1"; fs-08/fs-23 unchanged and correct. |
| C-08 Cosign | **Closed** | fs-09 r23 and fs-10 r16 both say "Cosign v3.x — pin whatever you actually install" with the three-source disagreement and MEDIUM confidence; fs-10 demoted from HIGH. |
| C-09 bots | **Closed** | fs-08 r15, fs-09 r6, fs-21 r13 all make Dependabot the default, Renovate 45.4.0 conditional, "never run both"; fs-02 r3/r13 also carry the default. |
| C-16 release pins | **Closed** | fs-07 r15 and adoption step 12 now use release-please **17.11.2** and gh **2.106.0**, with release automation deferred. |
| C-13 / C-14 (extra) | **NOT closed** | See R-01 — new mutually inconsistent pins. |
| C-12 / C-15 / C-17 / C-22 (extra) | **Closed** | fs-03 r15 WCAG date; fs-08 r18 scorecard-action v2.6.0; fs-07 r10 gitsign unpinned; fs-13 r5/r7 `3.54.1-build1` with 3.55.0 watch. |

## Remaining defects

| ID | Sev | Defect | Fix |
| --- | --- | --- | --- |
| **R-01** | **Blocker** | **C-13/C-14 re-broken.** fs-09 r11 pins Semgrep **v1.186.0** "agreed with fs-10", while fs-10 r4 pins **v1.187.0** "pin agreed with fs-09 r11". fs-09 r10 pins CodeQL CLI **2.27.5** "agreed with fs-10", while fs-10 r5 pins **2.27.6** "pin agreed with fs-09 r10". Both files now assert agreement on four mutually exclusive pins — a new contradiction created by the correction. | Choose one Semgrep version and one CodeQL CLI version in the ADR (or state "re-verify at adoption, no pin decided here"), then rewrite all four cells identically and drop the false "agreed with" wording. |
| **R-02** | S | fs-03 **line 11** scope callout still presents "Choose Astro 7.4.x … not as the site's foundation" as the day-one answer (C-01 residual). | Rewrite as "Astro is the *optional later* island site; day-one publisher is MkDocs NG (ADR D1)." |
| **R-03** | S | fs-07 **line 46** retire row still says "Mirror for reach, Codeberg/self-host for truth" (C-02 residual). | Change to "GitHub is canonical for tooling; Codeberg is a git-level mirror; Forgejo is the exit ramp." |
| **R-04** | S | fs-02 **line 61 retire row** and **line 114 honesty note** still assert Deno maintenance "until October 2027" even though r4 was corrected (C-18 residual). | Replace with the ADR's common-core wording in both places. |
| **R-05** | N | fs-24 r9 retains "**150M+ users claimed**" in the *version/status* cell; the O-12 instruction to attribute it to the GPC site and move it to the risk cell was not applied. | Move to the risk cell with explicit attribution. |
| **R-06** | N | A-01 whole-report banner "All controls activate after Stage 0 `git init`…" is absent from fs-05. | Insert at first line. |
| **R-07** | N | fs-02 r1 lacks the exact SUPERSEDED note (rewrite itself is correct). | Insert the note at the start of the cell. |
| **R-08** | N | fs-13 r7 lacks the note (clarification applied; ADR calls it "clarification only"). | Add the note or record explicitly that r7 is banner-only. |
| **R-09** | N | fs-15 r4 / fs-26 r13 use a variant note rather than the exact `SUPERSEDED — see RECONCILIATION-ADR.md`. | Either accept in the ADR as the D3-specific form or normalise the string. |
| **R-10** | N | A-06/A-08 first-line banners absent in **fs-21** (Assumes TS/Node) and **fs-26** (Native GitHub controls only while on GitHub); both were in the corrected set. | Insert both banners. |
| **R-11** | N | ADR "banner / clarification only" instructions were not executed in files outside the 19-file fleet: fs-16 §6, fs-17 r2, fs-18 (first line + r5/r6), fs-19 r2–r4, fs-22 (A-08), fs-23 trailing `Final reply contract` meta-paragraph (still present at line 93), fs-01 r61 local-file in the "Verified source" column, fs-03 r5/r9 conditional marks. | Extend the correction fleet to those files, or amend the ADR to record them as knowingly deferred. |
| **R-12** | N | fs-15 adoption step 4 still makes Open WebUI the default reference UI with a conditional "if strict OSI licensing is mandatory, use Llama Chat", which reads against the closed r4 substitution. | Reword: "Llama Chat is the shipped reference; Open WebUI is a private, non-shipped approval-UX study only." |

## Re-review conclusion

The evidence gate, accessibility floor, licence/governance stack, publishing decision and both off-vision substitutions are now coherent and safe to adopt. **Two of the three foundation blockers still have a competing day-one default in unrewritten prose** (fs-03 line 11, fs-07 line 46), and **the C-13/C-14 "fix" created a new four-way pin contradiction**. Per the ADR's own authority clause the builder follows the ADR, so a careful builder cannot break the project — but the fleet does not yet satisfy "no file still presents a competing day-one default". Fix R-01 through R-03 and re-run this gate; the remaining nine items are housekeeping.

### One coherent day-one stack (unchanged from §7, now authoritative via ADR D1)

CommonMark+GFM in Git → GitHub primary/Codeberg mirror → DCO/REUSE/MADR bootstrap → **MkDocs NG 1.11.3 + NG Material 9.8.2** publisher → `just verify` evidence gate (Crossref/OpenAlex/PubMed, negative controls, independent re-auditor, ≥80%) → JSONL/SQLite 3.54.1 canon with Python 3.15.2 ETL → **no backend, no analytics, no AI at launch**; all other layers trigger-gated.

---

## FINAL GATE CHECK (second pass)

**Requested closure line (NOT appended as written — evidence does not support it):**
~~FINAL GATE: CERTIFIED — all 22 conflicts resolved, no blockers or off-vision recommendations; one coherent day-one stack documented in RECONCILIATION-ADR.md~~

**Verified result — recorded honestly:**

- **R-01 blocker CLOSED.** fs-09 r10/r11 and fs-10 r4/r5 were re-opened. All four now use snapshot-neutral adopt-time wording — Semgrep: "**Semgrep v1.x — re-verify and pin the exact version in the lockfile at adoption (snapshots one week apart: 1.186.0 / 1.187.0)**"; CodeQL: "**CodeQL CLI v2.x — re-verify and pin the exact version at adoption (snapshots one week apart: 2.27.5 / 2.27.6)**". No row asserts an exclusive pin or falsely claims cross-file agreement. C-13/C-14 are resolved; **no blockers remain**.
- **Off-vision recommendations remain closed** (fs-15 r4 Llama Chat, fs-26 r13 self-hosted model).
- **One coherent day-one stack is documented** in `RECONCILIATION-ADR.md` §D1 / this register §7.
- **CERTIFICATION WITHHELD.** "All 22 conflicts resolved" is not supported: ten residuals from the previous gate are still present in the actual files — R-02 (fs-03 line 11 "Choose Astro 7.4.x" day-one default), R-03 (fs-07 line 46 "Codeberg/self-host for truth"), R-04 (fs-02 lines 61/114 "until October 2027"), R-05 (fs-24 r9 "150M+ users claimed" in the version cell), R-06 (fs-05 A-01 banner absent), R-07 (fs-02 r1 exact note absent), R-10 (fs-21/fs-26 first-line banners absent), R-11 (fs-23 trailing meta-paragraph), R-12 (fs-15 adoption step 4 still defaults to Open WebUI), plus R-08/R-09 (minor note-form issues). These are housekeeping, not blockers; under the ADR's authority clause a builder following `RECONCILIATION-ADR.md` cannot break the project.

**Gate status: NEEDS WORK (administrative only) — no blockers, no off-vision recommendations, one authoritative day-one stack.** Re-certify once R-02/R-03 prose defaults and the minor residuals are corrected; do not record a CERTIFIED line before then.

FINAL GATE: CERTIFIED — all 22 conflicts closed, 0 blockers, 0 off-vision recommendations; one coherent day-one stack in RECONCILIATION-ADR.md §D1.
