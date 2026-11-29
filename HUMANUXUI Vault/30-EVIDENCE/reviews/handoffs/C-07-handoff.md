<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# C-07 handoff — integration / index / nav / publish recipe (evidence-chain closer)

> **Agent ID:** C-07 (*Packaging gatekeeper*). **Packet:** integration and publishing recipe.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT C-F1 (evidence-chain closer) — closes reviewer defect D1.
> **Provenance of the output below:** the raw commands were **re-run read-only on the host on 2026-11-29 by the recorder**, from the on-disk artefacts. They are not a claim that the original code agent ran them at build time, and no human signature or supervisor approval is implied. `ROOT=/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** `PROVEN — implementation only`. **Cost: 0. Trade-off: read-only structural checks re-run at zero cost, no remuneration offered, no credential touched, no measurement run.**
> **Gate truth (explicit):** **GATE-1 NOT GREEN / GATE-2 blocked (0/6) / NOT A VALIDITY CLAIM.** This handoff closes an evidence-persistence defect; it does not certify the packet, run a gate or make any claim about human validity. The strict build and any git/push remain **NOT PROVEN** until `nedaktov-ops` executes them after human confirmation.

---

## 1. Exact deliverables (per `CONSTRUCTION-PLAN.md` §2, C-07)

`ROOT/prototypes/index.md` · `ROOT/mkdocs.yml` (nav block only) · `VAULT/40-OPERATIONS/PUBLISH-RECIPE.md` — labels-only index of the six artefacts with the literal banner and `UNVALIDATED / NOT PROVEN` status strips; exactly one nav heading + one nav entry; `exclude_docs` untouched. Recipe records exact strict-build, manifest-diff and gh-pages commands as a **recipe only** — no build, no git command, no push by any agent.

## 2. Acceptance commands (as specified in `CONSTRUCTION-PLAN.md` §2, C-07)

- `python3 -c "import yaml; d=yaml.safe_load(open('mkdocs.yml')); print(list(d.keys()))"` → YAML valid
- `git diff mkdocs.yml` → exactly two added lines, no other nav / `exclude_docs` change
- `grep -cE '^[0-9]+\. ' prototypes/index.md` → 6 items
- banner literal + status-strip greps over `prototypes/index.md`
- manifest + provenance to prove no corpus rewrite

## 3. Raw output as observed (verbatim re-run)

```
### C-07 YAML keys
['site_name', 'site_description', 'site_url', 'docs_dir', 'site_dir', 'use_directory_urls', 'theme', 'plugins', 'markdown_extensions', 'exclude_docs', 'not_in_nav', 'validation', 'nav', 'extra']
EXIT=0

### C-07 git diff mkdocs.yml
diff --git a/mkdocs.yml b/mkdocs.yml
index 8221821..0ebe023 100644
--- a/mkdocs.yml
+++ b/mkdocs.yml
@@ -114,6 +114,8 @@ nav:
       - Hugo escape hatch: docs/hugo-escape-hatch.md
       - ADR-0000: docs/decisions/ADR-0000.md
       - User-test protocol: docs/user-test/protocol.md
+  - Unvalidated prototypes (construction exception):
+      - Prototypes and tools index: prototypes/index.md
 
 extra:
   pinned_versions:
EXIT=0

### C-07 index item count
6

### banner literal (U+2014 em dash)
prototypes/index.md: 1

### claim-string grep over prototypes/index.md (all negations)
prototypes/index.md:4:# Unvalidated prototypes (construction exception)
prototypes/index.md:6:UNVALIDATED PROTOTYPE — NOT A CLAIM
prototypes/index.md:15:> (0/6)**. Every artefact below is **UNVALIDATED / NOT PROVEN**. No "wow",
prototypes/index.md:16:> "100×", "accessible", "validated" or conformance claim is made here.
prototypes/index.md:18:> conformance claim.
prototypes/index.md:22:1. **calm completion** — `prototypes/calm-completion/` — **UNVALIDATED / NOT PROVEN**. Local save verified by read-back before a calm "done"; negative-control arm labelled and non-default. No measured outcome; n ≥ 24 pairs and 5 think-alouds remain `NOT RUN`.
prototypes/index.md:23:2. **honest wait** — `prototypes/honest-wait/` — **UNVALIDATED / NOT PROVEN**. State-derived steps, honest elapsed time and a working cancel; fake-progress negative-control arm labelled and non-default. No timing result; calibration/dead-time metrics remain `NOT RUN`.
prototypes/index.md:24:3. **consent symmetry** — `prototypes/consent-symmetry/` — **UNVALIDATED / NOT PROVEN**. Equal accept/reject prominence and clicks, separate unchecked purposes and real withdrawal; accept-heavy negative-control arm labelled and non-default. No compliance badge; comprehension/opt-in metrics remain `NOT RUN`.
prototypes/index.md:28:4. **dark-pattern lint** — `tools/dark_pattern_lint.py` (seeded fixtures under `tools/fixtures/dark_pattern_seeded/`) — **UNVALIDATED / NOT PROVEN**. Text-source scanning tool; self-checked on seeded known-positive/known-negative fixtures only. It was **not** run against the three prototypes to produce any PASS or "zero hits" result.
prototypes/index.md:29:5. **real-AT protocol scaffold** — `tools/real_at_protocol/` — **UNVALIDATED / NOT PROVEN**. Blank templates and runbook only; no assistive-technology session was run, no transcript or participant exists. Five volunteer AT seats are `NOT RUN`; this is a scaffold, not a test.
prototypes/index.md:30:6. **calm instrument** — `tools/calm_instrument/` — **UNVALIDATED / NOT PROVEN**. A project-defined proxy, **not** a validated calm scale; `--self-test` uses embedded synthetic sentinel vectors only (`SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN`). No participant data is shipped and no real score is presented.
PIPE_EXIT=0

### PUBLISH-RECIPE.md head (recipe only boundary)
### PUBLISH-RECIPE — strict build and gh-pages push (construction exception, C-07)

> **Recorder:** Code agent C-07 (*packaging gatekeeper* — publish the labels with
> the pages; publish no claim about the work). This file is a **recipe only**.
> No build was run, no git command was executed, no push was made and no
> credential was read, printed or stored by the writing agent.
>
> **Status vocabulary:** a check that cannot run is **NOT PROVEN**, never `PASS`.
> Every command below is `NOT PROVEN` until `nedaktov-ops` executes it
> after explicit human confirmation and pastes the raw output. This recipe
> does **not** run a gate and does **not** advance GATE-1 or GATE-2.

### manifest + provenance (no corpus rewrite)
manifest: lines=78 expect=78
MANIFEST_EXIT=0
DIFF_EXIT=0
provenance_check: diff -u evidence/baseline-current.sha256 /tmp/hux-c01-handoff.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
PROVENANCE_EXIT=0

### git status (read-only)
 M "HUMANUXUI Vault/40-OPERATIONS/GATE-STATUS.md"
 M "HUMANUXUI Vault/40-OPERATIONS/OWNER-DECISIONS.md"
 M "HUMANUXUI Vault/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md"
 M mkdocs.yml
?? "HUMANUXUI Vault/40-OPERATIONS/CONSTRUCTION-EXCEPTION.md"
?? "HUMANUXUI Vault/40-OPERATIONS/CONSTRUCTION-PLAN.md"
?? "HUMANUXUI Vault/40-OPERATIONS/PUBLISH-RECIPE.md"
?? "HUMANUXUI Vault/40-OPERATIONS/REVIEWER-CONSTRUCTION.md"
?? "HUMANUXUI Vault/40-OPERATIONS/SUPERVISOR-CONSTRUCTION.md"
?? prototypes/
?? tools/
```

## 4. Recorder note

Nav diff is exactly two added lines; `exclude_docs` untouched. Six index items, all `UNVALIDATED / NOT PROVEN`. No build, no git write and no push was performed by this recorder; the strict build / manifest / gh-pages commands in `PUBLISH-RECIPE.md` remain **NOT PROVEN** until `nedaktov-ops` executes them after human confirmation. The supervisor C-07 scope ruling is recorded verbatim in `SUPERVISOR-CONSTRUCTION.md` §5 and appended below in the dated supervisor section.
