<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-GOV-FS-I4-ADR-0002-20261129 -->

# ADR-0002: As-built stack and runtime — Python 3 standard library + zero-dependency vanilla JavaScript ESM

- **Status:** ACCEPTED — owner ratification recorded 2026-11-29 (signed slot below).
- **Template:** MADR 4.0.0
- **Scope:** records what is on disk on 2026-11-29. It makes **no new choice**, permits no dependency, and advances no gate.
- **Owner:** Ned Aktov — signed slot below. Agent observation is advisory and is **never** an approval.
- **Authority:** subordinate to `future-stack/reviews/RECONCILIATION-ADR.md` v1.0, `ADR-0000.md` and `0001-licensing.md`. The `fs-*.md` files are evidence, not instructions.

**Owner ratification (signed slot):** Ned Aktov — 2026-11-29. Recorded as supplied by the owner ("Ratify everything", `40-OPERATIONS/OWNER-DECISIONS-2026-11-29.md` §1 row 6). Documentary ratification only: it is not human evidence, not legal advice, and it advances no gate.

**Ratification addendum (2026-11-29):** the reasoning body below is preserved verbatim as the advisory record as written. Sentences that describe the slot as empty or the status as UNRATIFIED describe that original record; the signed slot and status above are the owner's dated ratification. The confirmation commands remain documented checks, **not** executed acceptance evidence, and a passing automated check is **not** human validation.

> **Report label:** NOT PROVEN — advisory description, not a gate. This ADR does not certify, validate or approve the stack; it only makes the as-built state auditable so the owner can decide later.

## Status

**ACCEPTED — owner ratification recorded.** Version 1.0 · 2026-11-29.

The owner has not made a stack decision on record. This file describes the runtime shape already present in the repository, preserves the alternatives that research proposed but the tree did not adopt, and leaves the owner slot empty. A later owner decision must be written into a **new** ADR with `supersedes: ADR-0002`; this record's reasoning body is not rewritten (fs-22 §Do not use: "Deleting or rewriting rejected/superseded ADRs").

## Context and Problem Statement

`future-stack/research/fs-02.md` §1.1 recommended **TypeScript 7.0.2 on Node.js 26 LTS** as the foundation, with Python only as a "supporting language for research-data tooling" (r14) and WASM/WASI as a portability target. The C-1 completeness audit (row fs-02, `evidence/future-stack-analysis/C-1-sections.md:27`) recorded the decisive mismatch: the actual tree is **Python + JS, not TypeScript** — "no `.nvmrc`, no `package.json`, no lockfile at root". Neglected item N-02 asks for an ADR reconciling that recommendation with the as-built engine.

This ADR performs that reconciliation **descriptively**. It does not ratify the research recommendation, and it does not invent an owner approval for the as-built state. The founding prose ("design for humans first, with modern open-source technology serving that goal — never the reverse", `HUMANUXUI Vision.md:26`) is quoted as context only; the V1–V9 numbering that indexes it is itself an **unratified working index** (see `0003-vision-clause-index.md`).

Concrete as-built facts, each with a file pointer:

| Observation | As built | Source |
| --- | --- | --- |
| Python dependency surface | `dependencies = []`, `dynamic = []`, `requires-python = ">=3.11"`; canon ETL and CLI are stdlib-only | `engine/python/pyproject.toml:12,22,26`; `engine/README.md:29` |
| Python interpreter observed | `Python 3.12.15` (reported, **not** asserted as a pin) | `ENGINE-DECISIONS.md:26` |
| Python version in research | `3.15.2` target (bugfix line); never adopted as a pin in this tree | `fs-02.md:44`; `fs-12.md:34`; C-1 N-02 acceptance string |
| JS module system | `"type": "module"`, plain ESM barrel and primitives; `"dependencies": {}`, `"devDependencies": {}` | `engine/js/package.json:5,26,27` |
| JS runtime observed | `node --version` → `v24.22.3` (reported, not asserted as a pin) | `ENGINE-DECISIONS.md:25`; `engine/README.md:92-95` |
| Node version declaration | floor `engines.node: ">=20"`; plan target `26.13.1 LTS` recorded, not verified | `engine/js/package.json:28-30`; `ENGINE-DECISIONS.md` ED-04 |
| Lockfile / build tool / published package | none | `engine/README.md:36-39`; `fs-02.md` C-1 row |
| Licence lane for code | `Apache-2.0 OR MIT` (code lane of `0001-licensing.md` D-1.1) | `engine/python/pyproject.toml:13`; `engine/js/package.json:7` |

## Decision Drivers

- **Vision V4 (working index, UNRATIFIED):** "the most important emphasis is that the outcomes of those designs are designed for humans" — a designer must be able to read and change the tools in one sitting; a compiler/toolchain that adds setup cost fails this driver.
- **Vision V3 (working index, UNRATIFIED):** "an open source GitHub repo that is helping designers bring the newest technologies and open source tools" — zero runtime dependencies and no paid-only runtime keep every layer open.
- **fs-02 §1.1 anti-hype rule:** "No migration to Rust, Zig, Mojo or Go for prestige. Systems languages enter only behind a measured profiler result."
- **C-1 N-02:** the reconciliation must name the 3.12/3.15/Node/stdlib reality rather than repeat the stale "TypeScript day one" text.
- **N-01 staleness finding:** 22 of 26 `fs-*.md` files still open with "no code exists today"; this record must not repeat that premise.

## Considered Options

* **A — Python 3 stdlib + zero-dependency vanilla JS ESM** (the state on disk)
* **B — TypeScript 7.0.x on Node 26.13.1 LTS** (fs-02 r1/r3 recommendation)
* **C — Python stdlib only, no JS layer** (single-language reduction)
* **D — Rust/Go compiled helper behind a measured interface** (fs-02 §6 escape hatch)

## Decision Outcome

**Observed option: A — Python 3 stdlib + zero-dependency vanilla JS ESM.** This is a statement of fact about the tree, not an owner choice. The Python half is a read-only canon query library and offline audit CLI with no third-party runtime dependency; the JS half is an importable ESM package of interaction primitives with no install step, no lockfile and no build tool (`engine/README.md:27-39`). No source file, dependency, version pin or package manifest is changed by this ADR.

Because no owner decision is on file, the status remains **Proposed / UNRATIFIED** and the signed slot stays empty.

### Consequences

* Good, because the as-built stack is readable end-to-end by a designer-contributor: two small language surfaces, no install step for JS, no network at import (`engine/README.md:60`).
* Good, because "zero runtime dependency" is a checkable property (`dependencies = []`, `"dependencies": {}`) rather than a claim.
* Bad, because the research recommendation (B) remains unreconciled at the decision level: a reader of `fs-02.md` still sees "TypeScript 7 day one" and must read this record to learn the tree did not follow it.
* Bad, because no runtime is actually pinned: the observed `3.12.15` / `v24.22.3` are reported values, while `3.15.2` / `26.13.1` are research targets. A fresh-clone reproducibility recipe is still open (C-1 N-21).
* Neutral, because this ADR changes no file outside `docs/decisions/` and grants no permission to add a dependency, lockfile, CI workflow or analytics.

### Confirmation

A future owner or gate run may confirm the descriptive claims with read-only commands; none has been run by this recorder:

```
grep -nF 'ratification (signed slot):** EMPTY' docs/decisions/0002-stack-runtime.md docs/decisions/0003-vision-clause-index.md
grep -nE '3\.12|3\.15|Node|stdlib' docs/decisions/0002-stack-runtime.md
grep -F '"dependencies": {}' engine/js/package.json
grep -F 'dependencies = []' engine/python/pyproject.toml
```

These are documented checks, **not** executed acceptance evidence from this agent. Each stays `NOT PROVEN` until raw output is pasted by the responsible operator.

## Pros and Cons of the Options

### A — Python 3 stdlib + zero-dependency vanilla JS ESM (as built)

* Good, because both halves declare zero dependencies and version `0.1.0`; the Python half needs no network at runtime (`engine/README.md:29-39`).
* Good, because the exit-code contract is explicit (`0` no findings, `1` findings, `2` input/usage error) and reused by the governance checker in this packet.
* Neutral, because the split follows the work shape (text/I/O canon tooling in Python, browser-facing primitives in JS) — a descriptive fit, not a new principle.
* Bad, because two languages mean two test runners (`unittest` and `node --test`) and two version-reporting paths.

### B — TypeScript 7.0.x on Node 26.13.1 LTS (displaced in research)

* Good, because fs-02 rates it HIGH for type safety and a mature toolchain; type annotations are erasable to plain JS.
* Bad, because the tree never adopted it: no root `package.json`, no `.nvmrc`, no lockfile, no `tsc` step (C-1 N-02); adopting it now would be a new decision, not a description.
* Bad, because TS 7.0.2 pulls 21 platform-specific native binary packages as optional dependencies (`fs-02.md:31`) — a supply-chain surface the as-built stack does not have.
* Neutral, because "JS as durable substrate" survives either choice; the disagreement is about the type layer, not the language substrate.

## Alternatives (displaced — preserved, not live)

1. **Displaced — TypeScript 7.0.x + Node 26.13.1 LTS** (fs-02 r1/r3). Kept for traceability; requires a new owner decision and a lockfile before it becomes live. Not adopted here.
2. **Displaced — Python 3.15.2 pin** (fs-12 r16 / research target). The tree reports 3.12.15; 3.15.2 was never pinned. Preserved as a watch item, not a claim.
3. **Displaced — Python stdlib only, no JS layer.** Would remove the ESM primitives and the declarative runtime; not chosen and not evaluated here.
4. **Displaced — Rust 1.100 / Go 1.27 compiled helper** (fs-02 §6). Explicitly evidence-gated: "Do not adopt without profiler evidence." No benchmark exists.
5. **Displaced — WASM 3.0 / WASI 0.3 as a foundation** (fs-02 r10/r11). Rejected as a foundation; a portability target only.
6. **Displaced — Deno 2.9.x / Bun 1.4.x as sole runtime** (fs-02 r4/r15). Watch only; single-vendor governance and acquisition concerns recorded in fs-02 §6.
7. **Displaced — Mojo / Zig as project language** (fs-02 r9/r7). Explicitly declined; novelty is not a selection criterion.

## More Information

- Reconciliation of the TypeScript recommendation: `evidence/future-stack-analysis/C-1-sections.md` row fs-02, item **N-02**.
- Research basis: `future-stack/research/fs-02.md` §1.1/§2/§6; `fs-12.md` §2 r16.
- Runtime observations and the five-step amendment record: `HUMANUXUI Vault/40-OPERATIONS/ENGINE-DECISIONS.md` ED-01/ED-04.
- Licence lane: `0001-licensing.md` D-1.1 (`Apache-2.0 OR MIT` for code; CC licences banned on code).
- Revisit condition: any owner decision on the stack, or a measured profiler result exceeding the fs-02 §6 threshold, opens a **new** ADR with `supersedes: ADR-0002`. No owner decision is invented by this record.
