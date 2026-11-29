<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Start here

**Five-second test.** HUMANUXUI publishes a certified evidence corpus — [50 paths](generated/50-path-finder.md), [25 psychology domains](generated/25-domain-finder.md), [332 tools](generated/332-tool-index.md) — as browsable pages *without changing a byte of the source*. You can open a claim, follow it to its source file, and see the audit score beside it. Start with a finder or read the [research report](../research/FINAL-REPORT.md).

> **Honest status: source document; strict build proven, gates red.** `python3 -m mkdocs build --strict --site-dir /tmp/hux-site` exited 0 with 89 built pages and an empty before/after manifest diff on 2026-11-29 (`evidence/build-strict.md`; GATE-1 #7). No site is deployed and no host exists — `site_url` is still `https://example.invalid/`. This is a source document, not a live site.

Gate status, copied verbatim from the project record `HUMANUXUI Vault/40-OPERATIONS/GATE-STATUS.md` (in the repository, excluded from this site):

| Gate | Status |
| --- | --- |
| **GATE-0** | **NOT GREEN** |
| **GATE-1** | **NOT GREEN** |
| **GATE-2** | **NOT GREEN — 0/6** |

Wave 2 stays closed. Row-level counts and raw-evidence locations are in `HUMANUXUI Vault/40-OPERATIONS/GATE-STATUS.md` in the repository; nothing here claims a gate green. Zero-budget policy and the six-packet proof record are in `HUMANUXUI Vault/40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md` and `ZERO-BUDGET-PROOF.md` in the repository (excluded from this site).

## What this is

Three certified corpora are served as static pages with deep links: the research corpus (`research/`), the psychology corpus (`psychology-research/`) and the future-stack decision corpus (`future-stack/`). A fourth set of pages holds [generated views](generated/50-path-finder.md) whose numbers are counted from those sources, never typed by hand.

The rule is absolute: **the corpus is evidence**. No table is reformatted, no citation is corrected, no phrase is smoothed. To confirm the bytes are unchanged, run:

```sh
python3 scripts/manifest.py --out /tmp/hux-docs-check.sha256
diff -u evidence/baseline-current.sha256 /tmp/hux-docs-check.sha256
```

The baseline is the 78-line `evidence/baseline-current.sha256`, not a `/tmp` file; the strict-build run records the same comparison in `evidence/build-strict.md`. An empty `diff` means zero rewrite. A non-empty diff means the asset is damaged and nothing downstream may call itself proven.

## Honest status strip

Every evidence page carries the same strip: **score + date + sample + "unsampled rows not re-audited"**. The values below are read from the certified reports; none was invented for this page.

| Corpus | Score | Date | Sample behind the score | Honest caveat |
| --- | --- | --- | --- | --- |
| Research (50 paths) | 96.4% relevance accuracy, independent re-audit, 0 FAIL | 2026-11-28 | Re-audit sampled; link hygiene 70/70 live repositories HTTP 200 plus 2/2 fake controls 404 | Unsampled rows not re-audited. See the failed first audit below. |
| Psychology (25 domains) | 93.2% first audit → 154/154 re-verified sample at final certification | 2026-11-28 | 118 findings sampled in the first audit, plus a 36-finding independent spot-check | Unsampled rows not re-audited (~473 of 627 findings). Final estimate ~98% fleet-wide, not a census. |
| Future stack (457 recommendations) | 315 HIGH → 22 conflicts closed | 2026-11-28 | Reviewer consistency pass over the closed conflicts | This is a decision record, not a conformance result. Unsampled rows not re-audited. |

!!! warning "Failed audits — kept visible on purpose"
    - **71.0%** — research first supervisor audit: 781 PASS, 1,013 WEAK, **20 FAIL**; verdict **FAIL** against the ≥80% bar. The later independent re-audit reached 96.4% with 0 FAIL, but the failed result stays in view.
    - **93.2%** — psychology first independent evidence audit: 110/118 confirmed, **2 false citations**, **6 relevance stretches**; verdict **NEEDS WORK**. The final re-certification reached 154/154 on the re-verified sample, but the failed result stays in view.

!!! note "Certification is sampled, not exhaustive"
    "CERTIFIED" means the named sample passed the named gate on the named date. **Unsampled rows were not re-audited.** Nothing here claims a full census re-check.

## What to read next

- [50-path finder](generated/50-path-finder.md) — every path with a deep link into its certified source table.
- [25-domain finder](generated/25-domain-finder.md) — psychology domains with finding and tool counts.
- [332-tool index](generated/332-tool-index.md) — every verified tool, pointing back to its domain file.
- [Folklore register](generated/folklore-register.md) — 24 corrections and where the verified text lives.
- [Psychology final report](../psychology-research/PSYCHOLOGY-FINAL-REPORT.md) and [future-stack decision report](../future-stack/STACK-DECISION-REPORT.md).
- [`/llms.txt` proposal](llms.md) — explicitly an informal proposal v2.1, not a standard.
- [Hugo escape hatch](hugo-escape-hatch.md) — the documented fallback generator, not an adopted stack.
- [Run the interaction lab locally](how-to/run-the-interaction-lab.md) — open the seventeen advisory primitives on this machine; `NOT PROVEN`, no measurement.

## Boundaries of this shell

- **WCAG 2.2 AA is a design floor, not a conformance claim.** No page here claims to be "accessible" or conformant.
- **axe-core 4.14.1 is named as a smoke test only.** A clean smoke run is not evidence of WCAG conformance. The human-validity record is a separate packet and remains `NOT PROVEN` — five volunteer sessions, unpaid, not yet run (RESULT: NOT PROVEN) — pending pasted raw logs per ZB-A04.
- **No analytics, cookies, tracking, third-party fonts or hosted search SaaS.** Search is a local lunr index built into the static site.
- **No hosted proprietary service is required to read or build this corpus.**
- **`/llms.txt` is an informal proposal v2.1, not a standard.** It is a convenience index, not a protocol promise.
- Corpus counts (paths, domains, tools) are generated in the [generated views](generated/50-path-finder.md), not maintained by hand. The audit figures in the strip are quoted from the certified reports with their dates and sample scope; they are not re-derived here.
