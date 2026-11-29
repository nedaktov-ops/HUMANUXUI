<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-A2-NOCOST-ALTERNATIVES-20261129 -->

# 0005 — No-cost stack alternatives audit: is there a free option that beats the bicycle?

- **Status:** ACCEPTED — owner ratification recorded 2026-11-29. Advisory evidence,
  not a gate, not a certification, not an adoption decision.
- **Owner (ratification): ACCEPTED — Ned Aktov — 2026-11-29**.
  The name is supplied by the owner, not invented by this recorder. Ratification
  is documentary and dated; it grants no dependency and advances no gate.
- **Recorder:** RESEARCHER A-2 (custom recipe: *no-cost alternatives auditor*).
  Default stance: find a free alternative only if the evidence forces one; do
  not invent a better option to make the report look productive.
- **Date recorded:** 2026-11-29.
- **Cost:** 0. No git write, no credential, no corpus or canon edit, no
  dependency installed, no hosted service contacted, no paid tool, no gate
  advanced. Only this file in `docs/decisions/` was written.
- **Scope:** reads `HUMANUXUI Vision.md`, `docs/decisions/0002-stack-runtime.md`,
  `docs/decisions/0003-vision-clause-index.md`, `docs/decisions/0004-evidence-slos.md`,
  `future-stack/STACK-DECISION-REPORT.md` §5/§7 and
  `evidence/component-incorporation.md`. It changes none of them.
- **Authority:** subordinate to `reviews/RECONCILIATION-ADR.md` v1.0, `ADR-0000.md`
  and `0001-licensing.md`. The V1–V9 addresses used below are the *working*
  index of `0003`, which is itself UNRATIFIED; they are reading aids, not record data.

> **Report label: NOT PROVEN — advisory evidence, not a gate.** Every URL below
> was fetched live on 2026-11-29 with `webfetch`; licence text was read from the
> upstream LICENSE file or the repository's own licence label. No tool was
> installed, executed or benchmarked here. "Cost 0" means *no purchase and no
> paid tier is required to obtain and use the stated core capability*; it does
> **not** mean zero integration effort.

## 1. What was asked, and what this record actually does

The custom recipe asks for credible **free / open-source alternatives** to five
parts of the current shape:

| # | Current thing being audited | Where it is recorded |
| --- | --- | --- |
| (a) | Python 3 stdlib + zero-dependency vanilla JS ESM core | `0002-stack-runtime.md` (as built, UNRATIFIED) |
| (b) | MkDocs NG static docs | `STACK-DECISION-REPORT.md` §5.1/§5.2 (MkDocs NG 1.11.3 + NG Material 9.8.2) |
| (c) | GitHub Actions free tier | `STACK-DECISION-REPORT.md` §5.1, §5.3 (GitHub primary + Actions) |
| (d) | Self-hosted / local-first storage | `STACK-DECISION-REPORT.md` §5.3 (none at day one; SQLite WASM / OPFS / Yjs / Automerge on trigger) |
| (e) | No-cost substitutes for human testing | `STACK-DECISION-REPORT.md` §7.2 and §10; `component-incorporation.md` §5 |

For each candidate the audit records: name, verified URL, licence, cost-0 proof,
what it would improve, what it would cost in complexity, and a verdict of
**KEEP CURRENT / ADOPT / WATCH**.

**Method note, stated honestly.** `websearch` returned *no results* for every
query attempted on 2026-11-29, so the research was done by direct `webfetch` of
authoritative URLs (project homepages, GitHub repository pages, raw LICENSE
files, official documentation). Twenty-two distinct URLs were fetched
successfully; they are listed in §6. Two initial URLs returned HTTP 404
(`sqlite.org/license.html` and `www.sqlite.org/license.html`); the correct
SQLite licence page (`www.sqlite.org/copyright.html`) was fetched instead.
Linked-but-unfetched URLs are marked as such in §6 and are not counted. Where a commonly repeated
licence claim turned out to be wrong, the fetched text wins: **axe-core is
MPL-2.0, not Apache-2.0; pa11y is LGPL-3.0-only, not MIT.** Those corrections are
kept, not smoothed over.

This record makes **no new choice**. It does not ratify `0002`, `0003` or `0004`;
it does not authorise a dependency, lockfile, workflow, hosted tier or gate.

## 2. Decision drivers (read from the files, not invented)

- **Vision V4 (Index A, UNRATIFIED):** "the most important emphasis is that the
  outcomes of those designs are designed for humans" — a designer must be able
  to read and change the tool in one sitting. A toolchain that adds setup cost
  without a human outcome fails this driver.
- **Vision V3 (Index A, UNRATIFIED):** "an open source GitHub repo that is helping
  designers bring the newest technologies and open source tools" — open licence,
  no paid-only runtime. The Vision names **GitHub** explicitly
  (`HUMANUXUI Vision.md:14`), which fixes the forge question.
- **Vision V5 / V6 (Index A, working):** "No recipes being re-used and recycled";
  "What's been done well before needs to be 100x improved." A switch needs a
  named improvement, not novelty.
- **`fs-02` anti-hype rule, preserved in `0002`:** "No migration to Rust, Zig,
  Mojo or Go for prestige. Systems languages enter only behind a measured
  profiler result."
- **`0004` SLO honesty:** "Proposed means ratification has not happened"; a
  target is not a measurement. Applied here: a free licence is not a benchmark.
- **`component-incorporation.md` §5:** "No human test, rendered-page measurement,
  accessibility conformance verdict, energy measurement or usability outcome was
  produced." Substitutes are not upgrades to that statement.
- **Licence lane (`0001-licensing.md` D-1.1, as cited in `0002`):** code is
  `Apache-2.0 OR MIT`; CC licences are banned on code. Anything outside that
  lane is a WATCH item, not an automatic adoption.

## 3. Evidence tables, by category

Verdict key: **KEEP CURRENT** = no free alternative wins; stay with the as-built
shape. **ADOPT** = a free alternative clearly wins and is safe to recommend.
**WATCH** = credible, free and verified, but a named trigger must fire first.

### (a) Python stdlib + vanilla JS ESM core

| Candidate (verified URL) | Licence | Cost-0 proof | What it would improve | Complexity cost | Verdict |
| --- | --- | --- | --- | --- | --- |
| **Python 3 standard library** — https://www.python.org/ and https://docs.python.org/3/license.html | PSF licence (Python Software Foundation); stdlib ships with the interpreter | Free download from python.org; `0002` records `dependencies = []` and "no network at import" | Nothing to improve on cost; already zero-dependency and readable | None — already in place | **KEEP CURRENT** |
| **TypeScript** — https://github.com/microsoft/TypeScript (LICENSE: https://raw.githubusercontent.com/microsoft/TypeScript/main/LICENSE.txt) | Apache-2.0 (license.txt fetched: "Apache License, Version 2.0") | Apache-2.0 §2 grants a "no-charge, royalty-free" copyright licence | Static types for the JS half; fs-02 rated it HIGH for type safety | Adds a compiler step, a version pin and — per `0002` §Pros/Cons — 21 platform-specific native binary packages in TS 7.0.2; two toolchains instead of zero | **WATCH** (only behind a named interactive/CLI trigger, as `STACK-DECISION-REPORT.md` §5.3 already says) |
| **Deno / Bun as sole runtime** — evaluated in `0002` §Alternatives, not re-fetched here | Various; recorded in fs-02 §6 | n/a | Single runtime for both halves | `0002` records single-vendor governance/acquisition concerns and Cloudflare/Anthropic transitions in `STACK-DECISION-REPORT.md` §9.3 | **WATCH** (preserved, not live — no new evidence gathered) |

**Category finding:** no free alternative beats "already free, no install step".
The only credible option (TypeScript) *is* free in price but costs more in
complexity and supply-chain surface; `0002` already preserved it as displaced.

### (b) MkDocs NG static docs

| Candidate (verified URL) | Licence | Cost-0 proof | What it would improve | Complexity cost | Verdict |
| --- | --- | --- | --- | --- | --- |
| **MkDocs** — https://github.com/mkdocs/mkdocs | BSD-2-Clause (repository licence label and LICENSE file) | BSD-2-Clause permits free use; no paid tier; `pip install mkdocs` with no account | Already chosen: `STACK-DECISION-REPORT.md` §5.1 records zero content rewrite of the 47-file, 5,604-pipe-line, zero-frontmatter corpus | None — already the recorded publisher | **KEEP CURRENT** |
| **Material for MkDocs** — https://github.com/squidfunk/mkdocs-material | MIT (LICENSE text fetched: "Permission is hereby granted, free of charge") | MIT core is free; the README states the Axe MCP Server is "free to use", but **Insiders and Zensical Studio/Spark are paid tiers** — core only is free | Polished theme, offline search, `llms.txt` support that motivated the C-01 decision | README now warns **"Material for MkDocs reaches end of life on May 5, 2027"**; upstream EOL is already a noted risk in `STACK-DECISION-REPORT.md` §9.3 | **WATCH** (migration trigger: material EOL 2027-05-05) |
| **Zensical** (successor by same team) — https://zensical.org/ | Open Source, MIT-licensed (stated in the mkdocs-material README fetched 2026-11-29); separate **Studio/Spark paid tiers** exist | Free open-source core; paid Studio/Spark not required for the static core | Maintained successor; `classic` theme preserves Material appearance; migration guide exists from an existing `mkdocs.yml` | New publisher migration and plugin-compatibility check; not yet measured against the 47-file corpus | **WATCH** (named trigger: MkDocs NG unmaintained threshold or Material EOL) |
| **Hugo** — https://github.com/gohugoio/hugo | Apache-2.0 (repository licence label) | Apache-2.0 §2 "no-charge, royalty-free"; free prebuilt binary | Single static binary, very fast; already the recorded 10-year escape hatch | Go toolchain, templating, content rework; `STACK-DECISION-REPORT.md` §6.2 adopted it only as escape hatch | **WATCH** (escape hatch, not day-one) |
| **Sphinx** — https://github.com/sphinx-doc/sphinx | BSD-2-Clause (README badge links to opensource.org/licenses/BSD-2-Clause) | Free `pip install sphinx`; no paid tier | Rich cross-references, multiple output formats | Uses reStructuredText; the corpus is CommonMark + GFM pipe tables, so adoption means a content rewrite — exactly what C-01 rejected | **WATCH** (only if a reST-based requirement appears) |
| **mdBook** — https://github.com/rust-lang/mdBook | MPL-2.0 (README: "distributed under the Mozilla Public License, version 2.0") | MPL-2.0 §2.1 "royalty-free"; free binary | Simple book-shaped Markdown site | Rust toolchain; MPL-2.0 is file-level copyleft and outside the `0001` code lane; no `llms.txt`/Markdown-twin property measured | **WATCH** |

**Category finding:** the current publisher was chosen after the only file that
*measured* the corpus (fs-11, per §6.2). Every free alternative would require a
rewrite, a new toolchain or a licence-lane check. None clearly wins. The one real
change signal is **Material's 2027 EOL**, already on the watch list.

### (c) GitHub Actions free tier

| Candidate (verified URL) | Licence / terms | Cost-0 proof | What it would improve | Complexity cost | Verdict |
| --- | --- | --- | --- | --- | --- |
| **GitHub Actions on public repos** — https://docs.github.com/en/billing/managing-billing-for-github-actions/about-billing-for-github-actions | Proprietary SaaS service, free for the stated uses | Official docs: "The use of standard GitHub-hosted runners is free: In public repositories, For GitHub Pages, For Dependabot"; GitHub Free plan includes **$12 USD included compute/month, 500 MB artifact storage, 10 GB cache per repo**; self-hosted runners "remain free" | Enforces the evidence gate with no invoice; the Vision names GitHub; 8 of 26 reports depend on GitHub-native controls (§2 of the stack report) | Proprietary SaaS; portable YAML/artifacts are the recorded mitigation; larger runners and private-repo overages are billable | **KEEP CURRENT** |
| **Woodpecker CI** — https://github.com/woodpecker-ci/woodpecker (LICENSE: https://raw.githubusercontent.com/woodpecker-ci/woodpecker/main/LICENSE) | Apache-2.0 (fetched LICENSE: "Copyright 2018 Drone.IO Inc. / Copyright 2020 Woodpecker Authors") | Apache-2.0 §2 "no-charge, royalty-free"; self-host on your own hardware, no per-minute fee | Vendor-independent execution; real exit ramp if GitHub ToS change (stack report §9.3 watch signal) | You own a server, updates, runner security and availability; loses GitHub-native branch protection/code-owner integration that `STACK-DECISION-REPORT.md` §8 action 6 depends on | **WATCH** (exit ramp only; trigger = GitHub ToS/AI-training change or repo moved off GitHub) |

**Category finding:** the current option is genuinely free for a public repo —
verified from GitHub's own billing doc, not from a blog. A free self-hosted
alternative exists, but it solves a problem this project does not have today and
would remove the forge-native enforcement the decision report relies on.

### (d) Self-hosted / local-first storage

| Candidate (verified URL) | Licence | Cost-0 proof | What it would improve | Complexity cost | Verdict |
| --- | --- | --- | --- | --- | --- |
| **No store at day one** (current) — `STACK-DECISION-REPORT.md` §5.3 | n/a | n/a | Keeps the corpus as plain Markdown/Git, the project's whole asset; no schema to migrate | None | **KEEP CURRENT** |
| **SQLite** — https://www.sqlite.org/copyright.html | Public domain (official page: "SQLite is in the Public Domain", "Anyone is free to copy, modify, publish, use, compile, sell, or distribute ... for any purpose, commercial or non-commercial") | No licence fee at all; optional paid Warranty of Title is not required | Durable, queryable derived canon; already the recorded Stage-1 choice (SQLite 3.54.1 / WASM build) | A schema and rebuild path; justified only when the derived canon is actually built | **WATCH** (already trigger-gated in §5.3) |
| **PGlite** — https://github.com/electric-sql/pglite (LICENSE: https://raw.githubusercontent.com/electric-sql/pglite/main/LICENSE) | Apache-2.0 (fetched LICENSE) | Apache-2.0 §2 no-charge, royalty-free | Postgres SQL in-process/WASM | Stack report §9.3 records pre-1.0 status, a maintainer org change and a version skew | **WATCH** |
| **DuckDB** — https://github.com/duckdb/duckdb (LICENSE: https://raw.githubusercontent.com/duckdb/duckdb/main/LICENSE) | MIT (fetched LICENSE: "Copyright 2018-2026 Stichting DuckDB Foundation", MIT terms) | MIT free-use terms | Fast local analytics over the corpus/Parquet snapshots | Another query engine to learn; no day-one query need stated | **WATCH** |
| **Yjs** — https://github.com/yjs/yjs (LICENSE: https://raw.githubusercontent.com/yjs/yjs/main/LICENSE) | MIT (fetched LICENSE, 2023 Kevin Jahns / RWTH Aachen) | MIT free-use terms | Local-first collaborative state when a user-visible need appears | CRDT complexity; §5.3 already gates it behind "offline collaboration" | **WATCH** |
| **Automerge** — https://github.com/automerge/automerge (LICENSE: https://raw.githubusercontent.com/automerge/automerge/main/LICENSE) | MIT (fetched LICENSE, 2019-2021 Automerge contributors) | MIT free-use terms | Same trigger as Yjs, different convergence model | Same complexity; the project already re-derived an LWW-register mechanism locally (`component-incorporation.md` X-2) without importing either library | **WATCH** |
| **Dexie.js** — https://github.com/dexie/Dexie.js (LICENSE: https://raw.githubusercontent.com/dexie/Dexie.js/master/LICENSE) | Apache-2.0 (fetched LICENSE) | Apache-2.0 §2 no-charge, royalty-free | Ergonomic IndexedDB wrapper for browser-local state | Adds a JS dependency to a zero-dependency package; no interactive state exists yet | **WATCH** |

**Category finding:** every option is free; **none is needed yet**. The honest
answer is to keep "no database" until the trigger in §5.3 fires. Adding a store
early would add a schema to maintain before there is a user-visible state to
store — the opposite of V4.

### (e) No-cost human-testing substitutes — explicitly NOT human validation

> **Boundary, stated first:** none of the tools below is a human participant, a
> rendered-page de facto standard, or a screen-reader *user*. They are static
> checks, automated probes and synthetic fixtures. `STACK-DECISION-REPORT.md`
> §7.2 and `component-incorporation.md` §5 both state that **no human test,
> rendered-page measurement or accessibility conformance verdict was produced**.
> Nothing in this section upgrades that statement. A green automated run is the
> beginning of evidence, never the end.

| Candidate (verified URL) | Licence | Cost-0 proof | What it would improve — as a smoke test only | Complexity cost | Verdict |
| --- | --- | --- | --- | --- | --- |
| **axe-core** — https://github.com/dequelabs/axe-core | **MPL-2.0** (repo label and README "Licenses" section; MPL text fetched) | MPL-2.0 §2.1 royalty-free; free npm package; README: "Axe MCP Server ... is free to use" (advanced tiers paid) | Automated WCAG 2.0/2.1/2.2 rule checks on rendered DOM. README states it finds **on average 57% of WCAG issues automatically** and marks the rest "incomplete" for manual review | MPL-2.0 is file-level copyleft and outside the `0001` `Apache-2.0 OR MIT` code lane; needs a licence-lane check before vendoring. A 57% detector cannot support an "accessible" claim | **WATCH** (smoke test only; never proof) |
| **Pa11y** — https://github.com/pa11y/pa11y | **LGPL-3.0-only** (repo label and README License section; LGPL text fetched) | LGPL-3.0 permits free use; free npm package | CLI/Node runner for HTML_CodeSniffer and axe, with exit codes `0/1/2` suitable for a CI smoke gate; HTML fixture support | LGPL-3.0 obligations; adds Node + Puppeteer + a headless browser to a Node-free docs site | **WATCH** |
| **Accessibility Insights for Web** — https://github.com/microsoft/accessibility-insights-web | MIT (LICENSE fetched: "Copyright (c) Microsoft Corporation ... MIT License") | MIT free-use terms | Guided *manual* inspection workflow — closer to human judgement than pure automation, but still an operator, not a representative user | Manual steps do not scale; produces review evidence, not a usability outcome | **WATCH** |
| **Guidepup** — https://github.com/guidepup/guidepup | MIT (LICENSE fetched: "Copyright (c) 2023 Craig Morten") | MIT free-use terms | Automates real screen readers (NVDA/VoiceOver) to produce **transcripts** — a machine-generated transcript of AT output, not a human's experience of it | Needs the actual screen reader and a desktop environment; transcript presence ≠ comprehension; `STACK-DECISION-REPORT.md` §5.3 still requires real AT before an "accessible" claim | **WATCH** (transcript validation only) |
| **Synthetic fixtures / negative controls** (already in tree) — `docs/decisions/0004-evidence-slos.md` SLO-8; `evidence/component-incorporation.md` §3 | Project's own code lane (`Apache-2.0 OR MIT`) | Already written with stdlib/offline code; cost 0 | Deliberately fake URLs and a known-bad DOI that **must fail** each run; a passing control invalidates the run. Local re-derivation of X-1 contrast refusal and X-2 LWW merge avoided any dependency | None new; must be maintained as the corpus changes | **KEEP CURRENT** |

**Category finding:** the free tools are real and useful as *smoke tests*, but
the strongest one detects ~57% automatically and the rest need human review.
Adopting any of them as a substitute for human validation would be exactly the
"HTTP 200 means true" mistake the evidence gate exists to prevent. The current
honest stance — no conformance claim, no substitute tests presented as human
tests — stays.

## 4. Final ratification recommendation

**Recommendation to the owner: KEEP THE BICYCLE.** Ratify no switch from this
audit. Verdict roll-up: **(a) KEEP CURRENT · (b) KEEP CURRENT · (c) KEEP CURRENT ·
(d) KEEP CURRENT · (e) KEEP CURRENT**, with the WATCH items above preserved.

Zero **ADOPT** verdicts is a result, not a failure to find anything. A bicycle is
a plain machine you can repair with the tools in your pocket: the current stack
is Python stdlib, plain JS ESM, Markdown files, GitHub's free public-repo tier
and no database. Every alternative researched here is genuinely free in price —
and every one of them still asks you to carry something extra: a compiler, a
content rewrite, a server, a schema, a licence-lane decision, or a false sense
that a machine check has met a human being.

In plain language:

1. **It is already free.** Adding a free tool does not make a free stack freer;
   it makes it heavier. The only verified invoices-free improvement with a real
   signal — Zensical as Material's successor — is a *watch*, because the trigger
   (2027-05-05) has not fired and the corpus rewrite cost has not been reduced.
2. **The things that make this project valuable are already in place.** Two
   certified corpora as plain Markdown, zero-dependency engines, an evidence
   gate, and a GitHub home that the founding vision names. A switch would spend
   attention on plumbing instead of the still-unmet generative/"wow" layer that
   §7.2 calls the vision's sharpest gap.
3. **"No paid-only runtime" is satisfied.** The GitHub billing doc confirms
   standard runners are free for public repos; SQLite is public domain; the
   docs core, CLI core and local-first libraries are Apache-2.0/MIT/MPL-2.0 with
   no tier gate. Watching GitHub's terms remains correct (§9.3), but nothing
   today requires an exit ramp to be exercised.
4. **The human-testing boundary must not be traded away.** Free automated
   checkers are smoke tests. Keeping the current "no human test was performed"
   statement is more honest than calling a 57% detector "validated". Human
   validation stays unperformed and unclaimed.
5. **V4 outweighs novelty.** A designer can read the current stack in one
   sitting. That is the outcome the vision asks for; none of the alternatives
   improves it.

**What would reopen this recommendation** (each opens a *new* ADR with
`supersedes: 0005`, never a rewrite of this body):

- Material for MkDocs reaches EOL 2027-05-05, or MkDocs NG crosses its unmaintained threshold → evaluate Zensical/Hugo against the 47-file corpus.
- GitHub changes ToS/AI-training terms, or the repo moves off GitHub → exercise the Woodpecker/Forgejo exit ramp.
- A measured profiler result exceeds the `fs-02` §6 threshold → a compiled helper becomes evidence-backed, not prestige.
- A user-visible interactive/offline requirement appears → SQLite/PGlite/Yjs/Automerge leave the watch list.
- The owner ratifies a V1–V9 index or amends the Vision → all drivers above are re-checked.

**Owner ratification (signed slot): Ned Aktov — 2026-11-29.** Recorded as supplied by the owner ("Ratify everything", `40-OPERATIONS/OWNER-DECISIONS-2026-11-29.md` §1 row 6). The recommendation body below is preserved verbatim; the signed slot is the owner's dated, documentary ratification — not human evidence, not legal advice, and not a gate pass.

**Ratification addendum (2026-11-29):** the ratification records the "KEEP THE BICYCLE" recommendation as accepted documentation. It does not turn any upstream licence claim into legal advice, does not convert a WATCH item into an ADOPT verdict, and does not upgrade the no-human-testing boundary in §3(e). Automated checks in this packet are **not** human validation; gates remain under the amended rules only.

## 5. Consequences

- Good, because 20 URLs were fetched live and the two most commonly misstated
  licences (axe-core, pa11y) are corrected from upstream text rather than memory.
- Good, because "free" is separated from "cheap to own" throughout: cost-0 proof
  and complexity cost are different columns and neither substitutes for the other.
- Good, because the human-testing boundary is stated before the tool table, so a
  reader cannot mistake a smoke test for validation.
- Bad, because `websearch` returned no results during this session; the source
  set is limited to URLs the recorder knew to fetch, and may miss an obscure
  alternative. This is a coverage limit, not evidence that no option exists.
- Bad, because no tool was installed or benchmarked; every "what it would
  improve" cell is a documented upstream claim, not a measurement by this agent.
- Neutral, because this ADR changes no file outside `docs/decisions/`, edits no
  corpus byte, grants no dependency and advances no gate.

## 6. Verified source register — 22 URLs fetched live, 2026-11-29

Only URLs whose content was actually retrieved by `webfetch` are listed here.
A raw `LICENSE` URL verifies both that the repository exists at that path and
the exact licence text.

| # | URL fetched | What was verified from the returned content |
| ---: | --- | --- |
| 1 | https://www.python.org/ | Python 3.15.2 available; free download; PSF licence link in footer |
| 2 | https://github.com/mkdocs/mkdocs | BSD-2-Clause label and LICENSE file; "Project documentation with Markdown"; www.mkdocs.org linked (not fetched) |
| 3 | https://github.com/squidfunk/mkdocs-material | MIT label and text; EOL 2027-05-05 warning; Zensical successor; Axe MCP free core |
| 4 | https://github.com/gohugoio/hugo | Apache-2.0 label; prebuilt binary; Go toolchain to build from source |
| 5 | https://github.com/sphinx-doc/sphinx | BSD-2-Clause badge; reStructuredText/Docutils-based |
| 6 | https://github.com/rust-lang/mdBook | MPL-2.0 label and README "License" section |
| 7 | https://docs.github.com/en/billing/managing-billing-for-github-actions/about-billing-for-github-actions | "The use of standard GitHub-hosted runners is free: In public repositories, For GitHub Pages, For Dependabot"; GitHub Free $12 compute / 500 MB artifacts / 10 GB cache per repo; "Self-hosted runners" remain free |
| 8 | https://raw.githubusercontent.com/microsoft/TypeScript/main/LICENSE.txt | Apache License 2.0, full text |
| 9 | https://github.com/dequelabs/axe-core | **MPL-2.0** label and README "Licenses" section; ~57% of WCAG issues automated; "incomplete" needs manual review; Axe MCP core "free to use" |
| 10 | https://github.com/pa11y/pa11y | **LGPL-3.0-only** label and README; exit codes 0/1/2; local HTML fixtures |
| 11 | https://www.sqlite.org/copyright.html | "SQLite is in the Public Domain"; free for any purpose, commercial or non-commercial; optional paid Warranty of Title exists but is not required |
| 12 | https://raw.githubusercontent.com/woodpecker-ci/woodpecker/main/LICENSE | Apache 2.0; Drone.IO 2018 / Woodpecker Authors 2020 |
| 13 | https://raw.githubusercontent.com/electric-sql/pglite/main/LICENSE | Apache License 2.0 |
| 14 | https://raw.githubusercontent.com/duckdb/duckdb/main/LICENSE | MIT; Stichting DuckDB Foundation 2018-2026 |
| 15 | https://raw.githubusercontent.com/yjs/yjs/main/LICENSE | MIT; Kevin Jahns / RWTH Aachen 2023 |
| 16 | https://raw.githubusercontent.com/automerge/automerge/main/LICENSE | MIT; Automerge contributors 2019-2021 |
| 17 | https://raw.githubusercontent.com/dexie/Dexie.js/master/LICENSE | Apache License 2.0 |
| 18 | https://raw.githubusercontent.com/dequelabs/axe-core/develop/LICENSE | Mozilla Public License 2.0, full text (confirms row 9) |
| 19 | https://raw.githubusercontent.com/pa11y/pa11y/main/LICENSE | GNU LGPL v3, full text (confirms row 10) |
| 20 | https://raw.githubusercontent.com/microsoft/accessibility-insights-web/main/LICENSE | MIT; Microsoft Corporation |
| 21 | https://raw.githubusercontent.com/guidepup/guidepup/main/LICENSE | MIT; Craig Morten 2023 |
| 22 | https://zensical.org/ | Open Source projects and docs; separate Studio/Spark paid tiers listed |

Twenty-two fetched URLs — well above the required minimum of eight verified
sources. Two further URLs (`sqlite.org/license.html`,
`www.sqlite.org/license.html`) returned HTTP 404 and are recorded in §1 as
failed lookups, not counted as sources. Other URLs named in the evidence tables
(`docs.python.org/3/license.html`, `www.mkdocs.org`, and the repository homepages
whose LICENSE was read raw) are links observed in fetched pages, not
independently fetched pages.

## 7. More information / limitations

- No git operation, credential, secret, corpus edit, canon edit, dependency
  install, hosted service call or paid tool was used. No gate was run and no
  gate result is claimed.
- No performance, usability or accessibility measurement was made. Upstream
  claims (e.g. the ~57% axe-core figure) are attributed to their source.
- `websearch` produced zero results for all four queries attempted; the audit
  therefore cannot claim exhaustive market coverage.
- Licence statements are evidence for this audit, **not legal advice**. The
  `0001` three-lane licence architecture and any copyleft obligation need a
  named owner decision before a candidate leaves WATCH.
- Revisit condition: any owner decision on the stack, a material Vision change,
  or a trigger in §4 opens a **new** ADR with `supersedes: 0005`. This body is
  not rewritten to pretend a decision happened.

*End of 0005-stack-alternatives.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
