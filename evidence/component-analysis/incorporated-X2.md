<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Incorporation record X-2 — deterministic-merge engineer

**Date:** 2026-11-29. **Agent:** CODE AGENT X-2 (custom recipe: deterministic-merge engineer — "idempotent, commutative updates or it is not a merge").

**Status:** `NOT PROVEN — advisory, not a validated outcome`. This records what was written and the exact output of the two acceptance commands. It is not a gate result, not a certification, not a human test and not a measurement claim. No git operation, credential, network call, corpus edit, baseline edit or edit to another agent's file was made.

## 1. Source components (mechanism studied, not code copied)

| Source URL | Role in this incorporation | Mechanism taken |
| --- | --- | --- |
| `https://github.com/automerge/automerge` | Reference CRDT implementation | Convergence by explicit per-key version identity: an update is a register write with a version, not a command whose meaning depends on when it arrives. |
| `https://github.com/yjs/yjs` | Reference CRDT implementation | Updates as content-addressed, replay-safe deltas: re-applying the same update is a no-op and concurrent writes are surfaced rather than silently lost. |

Both URLs are cited in the header of `engine/js/primitives/mergeable-state.js` and in `engine/evidence-bindings/mergeable-state.json`. Neither package was installed, imported, downloaded or invoked. No network call was made in this task: the URLs are provenance citations for the mechanism idea, not fetched code.

## 2. Superior mechanism

A merge is only a merge if the result does not depend on the order in which updates arrive, and if replaying an update cannot change the answer a second time. An order-dependent "last write wins" is a reduction, not a merge: the same inputs produce different states, so a retry, a reconnect or a second tab can silently change the user's data.

The adopted mechanism is an **LWW register per key with a total order over a version tag**:

- each update carries `{ key, value, tag: { counter, actor } }`; the optional caller-supplied `clock` is consulted lazily only when an update omits a tag, and there is no clock or random read at import;
- the winner is chosen by descending `(counter, actor, canonical value)` — a total order, so application order cannot affect the outcome;
- updates are **content-addressed** by `(key, counter, actor, canonical value)`, so duplicates and replays are counted once and cannot inflate `applied`;
- equal-counter writes from different actors are **reported as conflicts** with a deterministic winner, rather than hidden;
- the caller-supplied clock is never implicit: with fully tagged updates it is not called at all.

The negative control `mergeableStateControl` deliberately keeps the anti-pattern — array position decides, tags are ignored, conflicts are invisible — and is isolated: it is exported from the primitive file only, is not re-exported by the barrel, and the default arm never exposes its `order_dependent` marker. The integration agent owns `engine/js/index.js`; it was not touched here.

## 3. Exact change

| Path | Action |
| --- | --- |
| `engine/js/primitives/mergeable-state.js` | **Created.** Pure `mergeableState({ base, updates, clock })` → `{ state, applied, conflicts, stamp }`; isolated `mergeableStateControl` negative arm. No global mutable state, no DOM, no network, no import-time clock/random. All outputs carry `NOT PROVEN — advisory, not a validated outcome`. |
| `engine/tests/js/mergeable-state.test.mjs` | **Created.** Six `node:test` gates: replay identity (full result, in-batch duplicate, replay-as-base), arrival-order independence across three permutations, equal-counter conflict reporting with deterministic winner and supersede clearing, control-arm divergence including reversal, malformed-input safety (null/scalars/bad updates/cycles/`__proto__`), and lazy caller clock. |
| `engine/evidence-bindings/mergeable-state.json` (+ `.license` sidecar) | **Created.** Five **VERIFIED** canon findings (`audit_verdict: CONFIRMED`, all evidence rows `resolves: true`), with `confidence`, `replication_status`, `audit_verdict`, `last_verified` and `source_provenance` copied verbatim from `canon/data/findings.jsonl`: `P24-F14`, `P01-F05`, `P20-F02`, `P09-F22`, `P17-F19`. Advisory only, no gate authority. |
| `evidence/component-analysis/incorporated-X2.md` | **Created.** This record. |

Files deliberately **not** edited: `engine/js/index.js`, `engine/evidence-map.json`, `engine/tests/README.md`, canon data, and every other agent's file.

## 4. Acceptance output (captured verbatim)

Command 1 — `node --test engine/tests/js/mergeable-state.test.mjs` (run from `/home/nedaktov/Desktop/HUMANUXUI`):

```text
✔ mergeableState: replay of the same updates is identical (3.95845ms)
✔ mergeableState: updates commute — arrival order does not change the result (0.344873ms)
✔ mergeableState: equal-counter concurrent writes are reported, not hidden (0.418371ms)
✔ mergeableStateControl: isolated order-dependent arm differs from the default (0.453171ms)
✔ mergeableState: malformed input is safe — no throw, empty result (0.54888ms)
✔ mergeableState: caller-supplied clock is lazy and never implicit (0.400919ms)
ℹ tests 6
ℹ suites 0
ℹ pass 6
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 93.925897
```

Command 2 — Python check that every binding ID is a VERIFIED canon finding and that all copied fields are verbatim:

```text
### ACCEPTANCE 2: python VERIFIED canon ID check
binding count: 5
OK P24-F14  verdict=CONFIRMED  confidence=MEDIUM  replication=CONTESTED  resolves=all  fields=verbatim
OK P01-F05  verdict=CONFIRMED  confidence=MEDIUM  replication=REPLICATED  resolves=all  fields=verbatim
OK P20-F02  verdict=CONFIRMED  confidence=MEDIUM  replication=REPLICATED  resolves=all  fields=verbatim
OK P09-F22  verdict=CONFIRMED  confidence=HIGH  replication=FAILED_REPLICATION  resolves=all  fields=verbatim
OK P17-F19  verdict=CONFIRMED  confidence=HIGH  replication=SINGLE_STUDY  resolves=all  fields=verbatim
ALL VERIFIED CANON IDS PRESENT AND FIELDS COPIED VERBATIM
```

## 5. Limit of this evidence

Six deterministic tests prove properties of this implementation against its own specification: replay identity, commutativity, conflict reporting, control divergence and malformed-input safety. They do **not** prove a production merge system, cross-language interoperability with Automerge or Yjs, network behaviour, or any human outcome. The binding findings are advisory samples and carry no gate authority. No impressiveness measurement or human test was run.

**NOT PROVEN — advisory, not a validated outcome**
