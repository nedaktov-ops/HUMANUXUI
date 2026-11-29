<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-GOV-FS-I4-STATUS-20261129 -->

# Governance status index — N-22 / N-02 / N-12 neglected-item cleanup

**Author:** CODE AGENT FS-I4 (decision-record architect). **Date:** 2026-11-29.
**Report label:** `NOT PROVEN — advisory evidence, not a gate`. No gate was run, coloured, advanced or claimed; no git command, credential, corpus byte, canon file, existing ADR or other agent's file was touched. All commands below were **run by this agent** and their raw output is pasted verbatim; they establish the narrow facts stated, nothing more.

## Explicit status statement

> **V1–V9 and the canon vocabulary remain UNRATIFIED.** No owner decision selecting a vision-clause index is on file in `docs/decisions/`. `canon/VOCABULARY.md` self-labels its mapping "(ratified)" and cites `RECONCILIATION-ADR.md` §3A, but this packet did not find a signed owner slot recording that act and did **not** edit that file to assert one. The two V1–V9 mappings conflict on V4, V5 and V9. A clean governance lint is **not** ratification.

## Artefact index

| Artefact | What it is | Slot / status |
| --- | --- | --- |
| `docs/decisions/0002-stack-runtime.md` | Descriptive MADR for the as-built Python 3 stdlib + zero-dependency vanilla JS ESM stack; reconciles fs-02's stale "TypeScript 7 day one" text with the on-disk engine (C-1 N-02) | `**Owner ratification (signed slot):** EMPTY` (line 13) |
| `docs/decisions/0003-vision-clause-index.md` | Working index pairing the fs-22 verbatim-anchor mapping (Index A) with the `canon/VOCABULARY.md` mapping (Index B); no choice made | `**Owner ratification (signed slot):** EMPTY` (line 13) |
| `CHANGELOG.md` | Keep-a-Changelog-shaped pointer list of committed milestones from `01c1f8e` onward, transcribed from vault evidence with pointers; no invented entry | Additive; no gate claim |
| `tools/fixtures/governance/vision_clause_lint.py` | Python stdlib checker over `docs/decisions/*.md` for ADRs claiming an owner ratification without a signed slot | Exit `0` clean / `1` violations / `2` input error |
| `evidence/governance-status.md` | This index | `NOT PROVEN` |

## Conflict record (not resolved by this packet)

| Question | Evidence A | Evidence B | Owner decision |
| --- | --- | --- | --- |
| Which V1–V9 mapping is authoritative? | `future-stack/research/fs-22.md` §"Vision clause index": "not an initiator-authored numbering"; asks for a ratifying ADR | `canon/VOCABULARY.md` §1: "(ratified)", sourced to the strategy bible and `RECONCILIATION-ADR.md` §3A | **None on file in `docs/decisions/`** |
| Is the stack decision owner-approved? | `fs-02.md` §1.1 recommends TypeScript 7.0.2 on Node 26 LTS | `engine/README.md`, `engine/python/pyproject.toml`, `engine/js/package.json` show Python stdlib + zero-dep ESM as built | **None on file**; ADR-0002 records the observation only |
| Are the schema's seven `vision_clauses` tokens affected? | `canon/VOCABULARY.md` §1.1: `Vn` strings are an index only and may not enter record data | `fs-12.md` §3.2 closed enum | No change by this packet |

The contradictions above are deliberately left visible. `canon/VOCABULARY.md` and the two pre-existing ADRs were **not** edited, so this record cannot be read as resolving them in either direction.

## Evidence — commands actually run (2026-11-29)

### A. Real ADR scan

```
$ python3 tools/fixtures/governance/vision_clause_lint.py --root /home/nedaktov/Desktop/HUMANUXUI --format text
vision_clause_lint: scanned 4 ADR file(s) in /home/nedaktov/Desktop/HUMANUXUI/docs/decisions
  PASS       0001-licensing.md  (claims=0, slots=0, signed=false)
  PASS       0002-stack-runtime.md  (claims=0, slots=1, signed=false)
  PASS       0003-vision-clause-index.md  (claims=0, slots=1, signed=false)
  PASS       ADR-0000.md  (claims=0, slots=0, signed=false)
RESULT: CLEAN — 0 violation(s). This is not owner ratification.
EXIT=0
```

What this proves: no ADR in `docs/decisions/` claims an owner ratification without a signed slot. What it does **not** prove: that V1–V9 or the vocabulary are ratified; that any gate is green; that the stack is approved.

### B. Checker self-test (all three exit codes)

```
$ python3 tools/fixtures/governance/vision_clause_lint.py --self-test
vision_clause_lint self-test
  PASS  clean     expected exit 0, observed exit 0
  PASS  violation expected exit 1, observed exit 1
  PASS  signed    expected exit 0, observed exit 0
  PASS  empty-dir expected exit 2, observed exit 2
  PASS  missing-dir expected exit 2, observed exit 2
SELF-TEST: PASS
EXIT=0
```

### C. Input-error path

```
$ python3 tools/fixtures/governance/vision_clause_lint.py --root /home/nedaktov/Desktop/HUMANUXUI --decisions-dir /tmp/opencode/definitely-absent --format text
INPUT ERROR: decisions directory does not exist: /tmp/opencode/definitely-absent
EXIT=2
```

### D. Empty ratification slots confirmed

```
$ grep -nF 'ratification (signed slot):** EMPTY' docs/decisions/0002-stack-runtime.md docs/decisions/0003-vision-clause-index.md
docs/decisions/0002-stack-runtime.md:13:**Owner ratification (signed slot):** EMPTY — no owner decision is on file for this record. No signature, no date, no name.
docs/decisions/0002-stack-runtime.md:76:grep -nF 'ratification (signed slot):** EMPTY' docs/decisions/0002-stack-runtime.md docs/decisions/0003-vision-clause-index.md
docs/decisions/0003-vision-clause-index.md:13:**Owner ratification (signed slot):** EMPTY — no owner decision is on file. No signature, no date, no name. The owner has not selected between Index A and Index B.
docs/decisions/0003-vision-clause-index.md:100:grep -nF 'ratification (signed slot):** EMPTY' docs/decisions/0002-stack-runtime.md docs/decisions/0003-vision-clause-index.md
EXIT=0
```

Lines 76 and 100 are the documented confirmation commands inside the ADRs, not additional slots. Each real slot (line 13 of each file) is `EMPTY` with no name, no date and no signature.

### E. ADR section validation

```
$ python3 - <<'PY'   # read-only marker check over the two new ADRs
...
PY
0002-stack-runtime.md: 11/11 required markers present; missing=[]
0003-vision-clause-index.md: 11/11 required markers present; missing=[]
```

Markers checked: `## Status`, `## Context and Problem Statement`, `## Decision Drivers`, `## Considered Options`, `## Decision Outcome`, `### Consequences`, `### Confirmation`, `## Pros and Cons of the Options`, `## Alternatives`, `## More Information`, and the empty owner slot line. Both files also carry two SPDX headers in the first four lines.

## Scope and truth

- **Cost:** 0 external dependencies in the checker; Python standard library only.
- **No:** git operation, credential, corpus edit, canon edit, existing-ADR edit, other agent's file, dependency, lockfile, workflow, measurement, validity claim or gate claim.
- **Gate truth quoted, not changed:** from `OUTSTANDING-TASKS.md` — GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6).
- **Next owner act:** a signed decision choosing a V1–V9 index (and, separately, approving or rejecting the as-built stack) must be written in a **new** ADR with `supersedes: ADR-0002` / `supersedes: ADR-0003`. No agent may fill the slot.
