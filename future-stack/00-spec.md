# HUMANUXUI — Future-Proof Technology Stack Research Specification

> Shared contract for the future-stack research fleet. Every researcher reads this file.

## The project we are choosing a stack for

Read in full: `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vision.md`

What exists so far (read the summaries, do not assume code exists):
- `research/FINAL-REPORT.md` — 50 paths, 150 practices, 1,566 verified open-source repo entries; certified 96.4%.
- `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` — 25 domains, 627 findings, 332 tools; certified 154/154.
- There is **no git repository, no code, no README, no LICENSE, no CI** yet. This programme is the bridge from two certified research corpora to a real, maintainable, open-source project.

## The demand

"Future-proof. Use the latest technology and tools. Stay open source. Use the best, most recent programming language and technology." Translated against the vision:

- **Open source at every layer** — no proprietary lock-in, no paid-only runtime, no closed data silo.
- **Human-first** — technology serves the human outcome (calm, dignity, local control, reversibility, no surveillance), never the reverse.
- **Anti-surveillance / local-first** — prefer on-device, self-hostable, privacy-preserving, user-owned data.
- **Standards-based and durable** — open formats, portable exports, W3C/ISO/ECMA standards, low dependence on a single vendor.
- **Challenge dogma** — justify choices with evidence; name what is deprecated and why; do not repeat recycled stacks.
- **Verified currency** — today is **29 November 2026**. State the current version/status of every recommendation as verified from a live source, not from memory. Mark pre-release/experimental explicitly.

## Output contract (each researcher)

Write ONE Markdown file to the assigned path. It must contain:

1. **Scope paragraph** — the decision territory covered and why it matters to HUMANUXUI's future.
2. **Recommendations table** with EXACTLY these columns:
   `| # | Decision area | Recommended technology / tool | Current version + status (verified 2026-11) | Verified source URL | Why it fits the HUMANUXUI vision | Future-proofing rationale | Risks / caveats | Confidence |`
   - Target **≥12 well-verified recommendations**. More only if genuinely relevant.
   - Every source URL must be verified live via websearch/webfetch against the official project/site. Never invent a URL or version. If you cannot verify a version, write `version not verified` and mark confidence LOW.
   - Confidence: `HIGH` (official source + stable release), `MEDIUM` (official but pre-release/rapidly changing or context-dependent), `LOW` (early/experimental/single source).
3. **"Do not use / retire" section** — deprecated, locked-in, surveillant or energy-wasteful choices being deliberately avoided, with reasons and verified sources.
4. **"Adoption path" section** — concrete, staged steps to adopt the recommendations in a project that currently has only Markdown research files and no git.
5. **"What would break this recommendation" section** — the assumptions and future events that would invalidate the choice; include a watch signal for each.
6. **Honesty notes** — unverifiable claims, paywalls, fast-moving versions, and anything you could not confirm.

## Quality rules

- Prefer official documentation, release notes, repositories and standards bodies over blogs.
- Distinguish **stable / release candidate / experimental / abandoned**.
- Name licence and governance model where relevant (MIT/Apache-2.0/GPL/MPL/AGPL, foundation-backed vs single-vendor).
- Call out vendor lock-in and data-egress risk explicitly.
- Where the "latest" tool is immature, say so and recommend the stable alternative as the primary choice with the newer one as a watch item.
- Do not recommend anything that conflicts with the vision's human-first / anti-surveillance stance without an explicit warning.

## Final reply

Short: assigned file path, recommendation count, and any honesty flags. Do not paste tables into the reply.
