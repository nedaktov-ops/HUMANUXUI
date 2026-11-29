<!--
SPDX-License-Identifier: Apache-2.0 OR MIT
SPDX-FileCopyrightText: 2026 Ned Aktov
-->

# HUMANUXUI Engine v0.1 — install / import / audit (residue)

**NOT PROVEN — advisory evidence, not a gate.**

This directory is the installable Engine: `python/` (canon query library and
offline audit CLI), `js/` (importable ESM primitives) and `tokens/` (design
tokens). `evidence-map.json` and its validator bind each primitive and each
`DP-*` rule to real finding IDs in `canon/data/findings.jsonl`. The map is
**advisory**: it records a finding's own confidence, replication status, audit
verdict and source provenance verbatim; it never upgrades a `PARTIAL` /
`SINGLE_STUDY` finding into an established rule. No human test or impressiveness
measurement has been run. This README is residue of the build, not the product.

## Files

- `python/` — `hux-engine` package (`pyproject.toml`, `hux_engine/`).
- `js/` — ESM barrel `index.js`, `primitives/`, `package.json`.
- `tokens/` — `tokens.json`, generated `tokens.css`, `render_tokens.py`.
- `evidence-map.json` — `version: 0.1.0`, the `NOT PROVEN` label, and `bindings`.
- `validate_evidence_map.py` — stdlib validator (fail closed).

## Install

The Python half is stdlib-only and needs no network at runtime:

```bash
ROOT=/home/nedaktov/Desktop/HUMANUXUI
pip install -e "$ROOT/engine/python"     # exposes import + hux-engine console script
```

The JS half has **no install step**: it is a zero-dependency ESM package used by
relative import from a checkout. There is no lockfile, no build tool, no
published package and no release automation. Both halves declare version
`0.1.0`; both declare zero runtime dependencies.

## Import

```python
import hux_engine as h

h.canon_counts()                                   # {'findings': 627, 'repos': 1566}
h.get_finding("P18-F01")                           # a finding, or None
h.search_findings(verb="act", confidence="HIGH")   # sorted by id
h.findings_for_ids(["P01-F01", "missing-id"])      # only real ids, sorted by id
h.stats()                                          # deterministic counts + labels
```

```js
import {
  verifiedCompletion, honestProgress, symmetricConsent,
  blamelessError, adaptiveDepth, CONTROL_ARMS
} from './engine/js/index.js';
```

No DOM access, clock, network or credential read happens at import. Negative
controls are exported only from the individual primitive files, never from the
barrel. Pass `root=<project root>` to the Python loaders only for an isolated
regression sandbox — it is a path override, never a relaxation switch.

## Audit

```bash
python3 "$ROOT/scripts/hux_engine.py" audit "$ROOT/tools/fixtures/dark_pattern_seeded/positive" --format json
# after install: hux-engine audit <path> [--rules <rules.json>] [--format json|text] [--report <file>]
```

The auditor is read-only and offline. Exit codes are part of the interface:
`0` = no findings, `1` = findings present, `2` = input/usage error. Both the
JSON and text representations carry the stamp above; no score, certificate,
suppression, fix mode, cache or credential is involved. The `DP-*` rules are a
cited restatement of `tools/dark_pattern_lint.py`, not an original finding or a
third-party checker relabelled as one.

## Verify

Engine checks are invocable and are wired through the one entry point; they are
**not** dependencies of the existing `just verify` aggregate, whose contract is
unchanged. An Architect ADR amendment is required before that can change.

```bash
just --justfile "$ROOT/justfile" verify-engine
node --test "$ROOT/engine/tests/js/*.test.mjs"
python3 -m unittest discover -s "$ROOT/engine/tests/python"
python3 "$ROOT/scripts/hux.py" verify          # runs all three plus the offline gate
```

The JS suite is addressed by its documented `*.test.mjs` glob inside
`engine/tests/js`: the observed Node 24.22.3 binary rejects a bare directory
argument, while the glob runs the same files on both the observed build and the
26.13.1 target.

`_guard-engine` in the justfile fails closed on a missing `engine/js`,
`engine/python`, `evidence-map.json`, `examples/tidy-note` or test directory.
Every Engine step in `hux verify` is labelled `NOT PROVEN (offline fixtures)`.

## Validate the evidence map

```bash
ROOT=/home/nedaktov/Desktop/HUMANUXUI
python3 "$ROOT/engine/validate_evidence_map.py" \
  --map "$ROOT/engine/evidence-map.json" \
  --findings "$ROOT/canon/data/findings.jsonl" \
  --rules "$ROOT/engine/python/hux_engine/rules.json"
```

The validator exits non-zero on: an unresolved finding ID, a rule-binding key not
present in `rules.json`, a missing/empty required field, a canon field that is not
verbatim, any `validated`/`certified`/`wow` token in a claim field (`role`, `note`),
or a missing ENGINE-BUILD-PLAN §1.1 seed ID. When `rules.json` is not yet built
(E-03), rule-ID cross-check is reported as `NOT PROVEN` on stdout — never a silent
pass — and is enforced as a hard check once the file exists.

## Extending a binding — the same standards

1. **Cite a real ID.** The `finding_id` must already exist in `findings.jsonl`.
   Never invent an ID or a DOI. If the finding is not in the canon, stop; there is
   no binding to write.
2. **Copy, don't re-score.** Set `confidence`, `replication_status`, `audit_verdict`
   and `source_provenance` to the exact canon values. The validator compares them
   field-for-field and fails on any drift. Do not upgrade a status or relabel a
   verdict.
3. **Advisory text only.** `role` and `note` are this map's own words. Keep them
   descriptive and advisory. They must not contain the three forbidden claim
   tokens, and must not imply a human test, a gate, a conformance result or an
   impressiveness score.
4. **Primitive keys** are the five fixed names from §1.1. **Rule keys** are `DP-*`
   IDs and must match `hux_engine/rules.json` exactly.
5. **New primitives/rules** come with their own §1.1-equivalent seed list and an
   amendment recorded by the Architect (five-step procedure in the build plan).
   Do not widen a binding to smuggle in a new claim.
6. **Re-run the validator** and paste the raw output into the E-06 handoff. A check
   without pasted raw output is `NOT PROVEN`, never PASS.

## Scope

No corpus or canon edits. No workflow YAML, no lockfile, no release automation,
no publication, no network, telemetry, analytics or credential read. No gate is
advanced by this directory. All Engine output carries the stamp above.
