<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# ANALYSIS-C — code-grounded onboarding map and smallest-usable-change plan

> Analyst C · custom recipe: **code-grounded onboarding analyst**. Every statement
> below is grounded in file text I opened or a command I ran in this checkout on
> 2026-11-29. No marketing language, no intent inference, no quality verdicts.
> Proposed changes are separated from observed facts by the word **PROPOSED**.

Observed runtimes: `node v24.22.3`, `python3 3.12.15` (both reported by the
shell, not asserted as project targets).

---

## 1-Line Summary

HUMANUXUI is an offline, zero-dependency, read-only engine whose five pure ESM
interaction primitives, canon query library, audit CLI, tokens and evidence map
all have passing tests, but which contains no DOM adapter, no persistence
adapter, no single-import runtime, no research CLI and no token validator — so
it is usable today only by a developer importing functions by relative path from
a local checkout.

---

## 5-Minute Explanation — what is genuinely usable today

**Primary tasks in code**

1. Five pure JS functions return plain result objects describing a desirable
   interaction state; they perform no I/O and are invoked by the caller.
2. A Python package loads 627 findings and 1,566 repo rows from JSONL with
   fail-closed validation and returns verbatim, sorted rows.
3. A Python CLI (`audit`) scans source text for 12 cited DP-* dark-pattern rules
   and attaches advisory finding IDs as citations.
4. A token renderer projects `tokens.json` into `tokens.css` deterministically.
5. Four shell-facing entry points (`hux.py`, `justfile`, `scripts/hux_engine.py`,
   `engine/validate_evidence_map.py`) aggregate checks and print fixed stamps.

**Primary inputs**

- JS: plain argument objects (`{ write, readBack }`, `{ units, completed }`,
  `{ purposes, decisions }`, `{ condition, nextAction, input }`,
  `{ demonstrated, level }`). No DOM, clock or network input exists.
- Python: `root=` path override, `query`/`verb`/`domain`/`confidence` filters,
  a source path for `audit`, `--rules`/`--format`/`--report` flags.
- Tokens: `tokens.json`; renderer flags `--tokens`, `--out`.

**Primary outputs**

- JS: frozen-stamped result objects; all five carry
  `NOT PROVEN — advisory, not a validated outcome`.
- Python: dict/list rows; corpus label
  `NOT PROVEN — advisory evidence, not a gate`; audit exit codes 0/1/2.
- `hux.py`: printed step names, `EXIT=<n>` lines and a final `VERDICT`; label
  `NOT PROVEN (offline fixtures)`.
- Tokens: `tokens.css` with a `@media (prefers-reduced-motion: reduce)` block.

**Key files and responsibilities**

| Path | Responsibility (observed) |
| --- | --- |
| `engine/js/index.js` | Barrel: exactly five primitive functions + frozen `CONTROL_ARMS` name map; no control implementation |
| `engine/js/primitives/*.js` | Five primitives, each with a `Control`-suffixed arm exported only from the primitive file |
| `engine/js/package.json` | ESM (`"type": "module"`), zero deps, Node >=20, **`"private": true`**, exports `.`, `./primitives/*`, `./package.json` |
| `engine/python/hux_engine/canon.py` | Fail-closed JSONL loader; 627/1,566 frozen counts; root-keyed cache; deep-copy accessors |
| `engine/python/hux_engine/query.py` | `get_finding`, `search_findings`, `findings_for_ids`, `stats`, `canon_counts` |
| `engine/python/hux_engine/cli.py` | One subcommand, `audit`; `SourceInspector(HTMLParser)`; 12 DP-* rules; advisory resolution |
| `scripts/hux_engine.py` | In-tree wrapper; puts package on `sys.path`; pins `--root` only when `audit` is in argv |
| `scripts/hux.py` | Four subcommands: `doctor`, `verify`, `build`, `status` |
| `justfile` | `verify` aggregate + `verify-engine` aliases; exactly eight `verify*` recipes |
| `engine/tokens/render_tokens.py` | Projects tokens to CSS; validates only `$value` presence and non-empty `source` |
| `engine/validate_evidence_map.py` | Validates 17 bindings against canon and rules.json; forbids `validated`/`certified`/`wow` |
| `examples/tidy-note/` | Hand-written browser harness; in-memory adapter; no persistence |
| `mkdocs.yml` | Excludes `/engine/`, `/examples/`, `/scripts/`, `/tools/`, `/canon/` from the built site |

**Main code paths (verified by reading and by running)**

1. `examples/tidy-note/app.js:9-16` imports `engine/js/index.js`; `runTidy()`
   (`app.js:93-143`) reads inputs, calls `symmetricConsent`, then
   `honestProgress`, then `verifiedCompletion` with a caller-made in-memory
   adapter, then `blamelessError` and `adaptiveDepth`, and writes plain text
   into DOM nodes via `write()` (`app.js:52-55`). The DOM binding is written by
   hand in this file; it is not part of the engine.
2. `scripts/hux_engine.py:24-51` → `hux_engine.cli.main` (`cli.py:429-464`) →
   `load_rules` (`rules.py:33-101`) → `_resolve_advisory` (`cli.py:224-250`,
   calls `search_findings`) → `_collect_files` → `_scan` → `_json_payload` →
   stdout/`--report`; exit is `EXIT_FINDINGS if findings else EXIT_CLEAN`.
3. `python3 -m unittest discover -s engine/tests/python` → `test_canon_api.py`
   → `hux_engine.__init__` → `canon._dataset` → `_read_jsonl`/`_check_rows`;
   a corrupted sandbox copy fails closed on count drift.
4. `scripts/hux.py cmd_verify` (`hux.py:120-207`) → `just verify` →
   `prototype_check.py` → optional `site_check.py` → `just verify-engine` →
   `node --test engine/tests/js/*.test.mjs` → `python3 -m unittest discover`.

**Commands actually run, with observed results**

| Command | Result |
| --- | --- |
| `node --test engine/tests/js/*.test.mjs` | 12 tests, 12 pass, 0 fail |
| `PYTHONPATH=engine/python python3 -m unittest discover -s engine/tests/python` | 13 tests, `OK` |
| `node --test examples/tidy-note/example.test.mjs` | 12 tests, 12 pass, 0 fail |
| `python3 engine/validate_evidence_map.py --map engine/evidence-map.json --findings canon/data/findings.jsonl --rules engine/python/hux_engine/rules.json` | exit 0; `bindings: 17`, `finding references checked: 66`, `rule-ID keys checked: 12`, `section 1.1 seeds resolved: 39`, `rule-ID cross-check: ENFORCED` |
| `python3 scripts/hux_engine.py --help` | one subcommand only: `{audit}` |
| `python3 scripts/hux.py --help` | `{doctor,verify,build,status}` |
| `just --list` | 12 invocable recipes; `verify-engine*` are aliases |

`engine/tests/README.md:56-64` records an **open, unwaved defect**: the
directory-form command `node --test "$TESTS/js"` fails with `MODULE_NOT_FOUND`
on the observed Node v24.22.3; the `*.test.mjs` glob form is green. The glob form
is what `justfile:189` and `hux.py:180` actually use.

---

## Deep Dive — structure, boundaries and ownership

**Type**: hybrid — ESM library + Python library/CLI + documentation site, in one
non-monorepo checkout. **Primary runtimes**: Node.js ESM, Python 3 stdlib,
browser ES modules served from an HTTP origin.

**Entry points**

- `engine/js/index.js` — the only supported JS import surface; import-safe by
  construction (comment at line 4, enforced by `engine/tests/js/barrel.test.mjs`).
- `engine/python/hux_engine/__init__.py` — public API re-exports.
- `engine/python/hux_engine/cli.py:main` and `scripts/hux_engine.py:main` —
  audit CLI and its in-tree wrapper.
- `scripts/hux.py:main` — the four-command truthful entry point.
- `engine/tokens/render_tokens.py:main` — token projection, not wired into verify.
- `engine/validate_evidence_map.py:main` — separate validator, not wired into verify.

**Top-level structure (code-bearing)**

| Path | Purpose | Notes |
| --- | --- | --- |
| `engine/js/` | Five primitives, barrel, package metadata | Zero deps; `"private": true` |
| `engine/python/` | Canon query package, rules, audit CLI | stdlib only; `pyproject.toml` declares one console script |
| `engine/tokens/` | `tokens.json` source of truth, generated `tokens.css`, renderer | No validator for contrast or reduced motion |
| `engine/tests/` | 12 JS tests, 13 Python tests, coverage contract in README | All green today in glob/discover forms |
| `engine/evidence-map.json` | 17 bindings: 5 primitives + 12 DP rules | Verbatim canon fields; no gate authority |
| `examples/tidy-note/` | Only browser consumer | In-memory adapter, no storage, hand-written DOM wiring |
| `scripts/` | `hux.py`, `hux_engine.py` plus 20+ corpus/site scripts | I inspected only the two named scripts plus `hux_engine.py` wrapper |
| `justfile` | Command surface | 8 `verify*` recipe invariant enforced by `tests/verify_meta.bats:171-176` |
| `mkdocs.yml` | Docs build, `exclude_docs` at lines 58-81 | Engine/examples/scripts excluded from site |

**Key boundaries**

- **Presentation**: only `examples/tidy-note/index.html` and `app.js`, plus
  `prototypes/*` (not inspected). No presentation code exists in `engine/js`.
- **Application/domain**: `engine/js/primitives/*`, `engine/python/hux_engine/query.py`,
  `engine/python/hux_engine/cli.py`.
- **Persistence/external I/O**: `engine/python/hux_engine/canon.py` (read-only JSONL),
  `cli.py:_scan` (read-only source files), `render_tokens.py` (writes one output
  file). No browser storage adapter exists; `examples/tidy-note/README.md:67-68`
  states "no local or session storage".
- **Cross-cutting**: three distinct stamps (JS `NOT PROVEN — advisory, not a
  validated outcome`; Python/map `NOT PROVEN — advisory evidence, not a gate`;
  `hux.py` `NOT PROVEN (offline fixtures)`). Fail-closed semantics recur in
  canon loader, rules loader, evidence-map validator and audit CLI.
- **Duplicate/misleading names worth knowing on day one**:
  - `scripts/hux_engine.py` (wrapper) and `engine/python/hux_engine/` (package)
    share a name; the wrapper comments on the shadowing problem at lines 27-31.
  - `hux.py verify` is not the same as `just verify`; the former calls the latter.
  - `CONTROL_ARMS` holds names, not implementations (`index.js:12-21`).
  - `docs/generated/50-path-finder.md` and `332-tool-index.md` are static views;
    no live query API backs them.

**How the pieces map together**

`app.js` → `index.js` → `primitives/*` (pure results) → `app.js` renders text.
`hux_engine.py` → `cli.py` → `rules.json` + `query.search_findings` →
`canon.load_findings` → JSONL. `hux.py verify` → `justfile` + engine suites →
child process exit codes. No path connects `hux verify` to
`validate_evidence_map.py`, `render_tokens.py` or `examples/tidy-note`.

**Files inspected**: all files under `engine/js/`, `engine/python/hux_engine/`
(including `rules.json`), `engine/tokens/`, `engine/tests/`, plus
`engine/README.md`, `engine/evidence-map.json`, `engine/validate_evidence_map.py`,
`scripts/hux.py`, `scripts/hux_engine.py`, `justfile`, `mkdocs.yml`, all four
`examples/tidy-note/` files, `canon/data/*.jsonl` first rows, both canon schemas,
`tests/verify_meta.bats:160-193,443-470`, `tools/calm_instrument/README.md` and
`tools/calm_instrument/calm_instrument.py:1-120`, and the
`01-CUSTOM-RECIPE-REVIEWER.md` role card.

**Files not inspected**: `canon/canon.sqlite`, `scripts/verify_structure.py`,
`scripts/compare_metadata.py`, `scripts/controls.py`, `scripts/site_check.py`,
`scripts/prototype_check.py`, `scripts/resolve_live.py`,
`tools/dark_pattern_lint.py`, `prototypes/**`, `docs/generated/332-tool-index.md`
body, governance/Vault strategy documents other than the role card, and all
`.license` sidecars. Any claim about those files is out of scope here.

---

## What is missing for a designer to actually use this toolkit on their own site

Stated as code facts, not as critique:

1. **No DOM adapter exists.** All five primitives accept and return plain
   objects. The only element-to-primitive wiring in the repository is the
   hand-written `runTidy()` in `examples/tidy-note/app.js:93-143`, which is a
   test harness, not engine code.
2. **No single-script runtime or declarative markup.** There is no `bootHux`,
   no `data-hux-*` attribute handling and no auto-binding module. A consumer
   must import five named functions by relative path, supply five adapters and
   write all DOM updates, as the harness does.
3. **Not installable.** `engine/js/package.json:6` sets `"private": true`; there
   is no bundler, no lockfile, no published package and no CDN (the token README
   states "no CDN" at line 13). Browser use requires serving a checkout over
   HTTP (`examples/tidy-note/README.md:34-41`).
4. **No persistence adapter.** The harness adapter is in-memory
   (`app.js:27-44`) and the README explicitly says no local/session storage.
   `verifiedCompletion` needs a caller-supplied `write`/`readBack` pair; none is
   shipped for a real browser.
5. **No research queries in the CLI.** `hux-engine` exposes only `audit`.
   `search_findings` exists in Python, but there is no `get_repo`,
   `search_repos` or path/practice filter even though repo rows carry `path`,
   `practice`, `mechanism`, `licence`, `link_status` and `audit_verdict`
   (confirmed in `canon/schemas/repo-entry.schema.json`).
6. **No designer-facing outcome measurement.** `tools/calm_instrument/` scores
   an operator-supplied local JSON file (`--score`) or synthetic sentinels
   (`--self-test`); it collects nothing, has no browser collector, no
   anonymisation step and no local aggregate. Its README:107-109 states no
   measurement may be presented while GATE-1 is not green.
7. **No token validation.** `render_tokens.py:validate` checks only that each
   token has `$value` and a non-empty `source` string. It computes no contrast
   ratio, does not resolve `source` IDs against `canon/data/findings.jsonl`, and
   does not check reduced-motion key parity. In `tokens.css`,
   `--motion-transition` and `--motion-animation` appear only inside the
   reduced-motion media block (lines 57-65).
8. **No verify integration for engine residue.** `scripts/hux.py cmd_verify`
   runs `just verify`, the prototype checker, optional site check, engine JS and
   Python suites. It does not run `validate_evidence_map.py`, `render_tokens.py`,
   `examples/tidy-note/example.test.mjs` or the calm self-test.
9. **The built site does not expose the engine.** `mkdocs.yml:58-81` excludes
   `/engine/`, `/examples/`, `/scripts/` and `/tools/`, so none of the runnable
   code is present on the published site.
10. **No evidence bindings for new primitives.**
    `validate_evidence_map.py:52-58` fixes `PRIMITIVES` to the original five;
    any other non-`DP-` binding key is treated as a rule ID and fails against
    `rules.json`. `engine/README.md:118-135` records that new primitives require
    an Architect amendment.

---

## Ranked code-level enhancements (12)

Each item lists exact files, observed baseline, PROPOSED signature/behaviour and
an acceptance command. Acceptance commands for proposed files are the commands
to run *after* the change; they are not claims that the files exist today.

### 1. DOM/browser adapter module (highest priority)

- **Baseline**: no DOM code in `engine/js/`; DOM wiring lives only in the harness.
- **Files to add**: `engine/js/adapters/dom.js`,
  `engine/tests/js/adapters-dom.test.mjs`.
- **Files to change**: `engine/js/package.json` export map (add `"./adapters/*"`),
  `engine/js/README.md` (import example).
- **PROPOSED signatures** (import-safe; touch `document` only inside a mount
  function, guarded by `typeof document === 'undefined'`):
  - `mountVerifiedCompletion({ element, write, readBack, render })` →
    `{ update(), stop() }`; `update()` calls the real `verifiedCompletion` and
    passes its unmodified result to `render(state)`; writes via `textContent`,
    never `innerHTML`.
  - `mountHonestProgress({ element, units })` → `{ setCompleted(n), cancel(), value() }`;
    sets `aria-valuenow`, `aria-valuemax` and the primitive's `label`; elapsed
    time is not accepted.
  - `mountSymmetricConsent({ container, purposes, onChange })` → `{ decisions(), destroy() }`;
    creates unchecked `input[type=checkbox]` elements with one class for accept
    and reject, and returns the `symmetricConsent(...)` result on change.
  - `mountBlamelessError({ element })` → `{ show({ condition, nextAction, input }) }`;
    renders `blamelessError(...).message` as text.
  - `mountAdaptiveDepth({ workedExample, detailPanel, dial })` → `{ update(state) }`;
    applies `1 - fade` opacity and `hidden = depth === 0`, matching harness lines
    139-142.
- **Contract**: every adapter delegates to the existing primitive; no primitive
  body is copied; negative control arms are not reachable from this module.
- **Acceptance**: `node --test engine/tests/js/adapters-dom.test.mjs` with a
  minimal zero-dependency fake-DOM stub, asserting import safety and that each
  mount delegates to the real primitive.

### 2. Single-script runtime, one import

- **Baseline**: consumers import five names and write their own orchestration.
- **Files to add**: `engine/js/runtime.js`, `engine/js/hux.js` (single re-export
  of barrel + adapters + runtime), `engine/tests/js/runtime.test.mjs`.
- **Files to change**: `engine/js/package.json` (add `"./hux": "./hux.js"`),
  `engine/js/README.md`.
- **PROPOSED signature**:
  `bootHux({ root = document, storage = null, selectors = {}, emit = () => {} } = {})`
  → `{ mount(), destroy(), state() }`. It discovers elements by `data-hux-*`
  attributes, calls the five mount functions from enhancement 1, and uses the
  storage adapter from enhancement 3 when present. `bootHux()` performs no work
  at import; repeating `mount()` twice is idempotent.
- **One-import contract**: a page adds exactly one module script
  `import { bootHux } from './engine/js/hux.js'; bootHux();` — no build step.
- **Acceptance**: `node --test engine/tests/js/runtime.test.mjs` asserting
  single-import boot, idempotent mount and teardown with the fake DOM.

### 3. Local-first storage adapter

- **Baseline**: `verifiedCompletion` requires caller adapters; only the in-memory
  harness adapter exists, and it writes no storage.
- **Files to add**: `engine/js/adapters/storage.js`,
  `engine/tests/js/adapters-storage.test.mjs`.
- **PROPOSED signature**:
  `createLocalStorageAdapter({ key, store = globalThis.localStorage, serialize = JSON.stringify })`
  → `{ write(bytes), readBack(), clear(), snapshot() }`. `write` stores bytes and
  returns `{ ok: true, bytes }`; `readBack` re-reads the store so
  `verifiedCompletion` genuinely verifies the round trip; an absent or throwing
  store returns `{ ok: false, reason }` (maps to `state: 'write-failed'`). No
  network path is exposed.
- **Acceptance**: `node --test engine/tests/js/adapters-storage.test.mjs` using
  an injected fake store: exact round-trip reaches `done`, corrupted read-back
  reaches `pending`, missing store reaches `write-failed`.

### 4. Repo query API (data layer for CLI research)

- **Baseline**: `load_repos()` returns 1,566 verbatim rows but there is no
  filter/get/path API; `stats()` counts repos only by `audit_verdict` and
  `link_status` (`query.py:150-151`).
- **Files to change**: `engine/python/hux_engine/query.py`,
  `engine/python/hux_engine/__init__.py`,
  `engine/tests/python/test_repo_query.py` (new).
- **PROPOSED signatures**:
  `get_repo(repo_id, root=None)` → row or `None`;
  `search_repos(query="", path=None, practice=None, licence=None, verdict=None, link_status=None, root=None)`
  → verbatim rows sorted by id, with the same closed-enum fail-closed rule as
  `search_findings` (`verdict ∈ PASS|WEAK|FAIL|QUARANTINED`,
  `link_status ∈ HTTP_200|HTTP_404|REDIRECT_CANONICALISED|UNVERIFIED`);
  `repos_for_path(path, root=None)` → rows sorted by id;
  `repo_stats(root=None)` → counts by `path`, `practice`, `verdict`,
  `link_status`, copying labels verbatim.
- **Acceptance**: `PYTHONPATH=engine/python python3 -m unittest discover -s engine/tests/python` (new tests included; existing 13 stay green).

### 5. CLI research queries: `find`, `tool`, `stats`, `path`

- **Baseline**: `hux-engine --help` shows only `{audit}`; `scripts/hux_engine.py`
  pins `--root` only when `"audit" in args` (lines 35-41).
- **Files to change**: `engine/python/hux_engine/cli.py` (`_build_parser`,
  `main`, renderers), `scripts/hux_engine.py` (root pinning for all new
  subcommands), `engine/python/README.md`, `engine/tests/python/test_cli_research.py`
  (new).
- **PROPOSED behaviour**: four subcommands, each `--format json|text --root ...`,
  all stamped with `LABEL`:
  - `find [--query] [--verb] [--domain] [--confidence]` → `search_findings` rows.
  - `tool [--query] [--path] [--practice] [--licence] [--verdict] [--link-status]`
    → `search_repos` rows.
  - `stats [--by path|practice|confidence|verdict]` → `stats()`/`repo_stats()`.
  - `path <NN|--list>` → rows from `repos_for_path`.
  - Exit 0 on a well-formed query with no matches; exit 2 on an unknown filter
    token, missing file or bad JSON, matching the existing fail-closed rule.
    `audit`'s 0/1/2 semantics stay unchanged.
- **Acceptance**:
  `python3 scripts/hux_engine.py find --verb act --confidence HIGH --format json`
  and `python3 scripts/hux_engine.py path 07 --format json` both exit 0 and emit
  the label; a bogus verb exits 2.

### 6. Token validation: contrast and reduced motion

- **Baseline**: `render_tokens.py:validate` checks `$value` and non-empty
  `source` only; it is not called by `hux verify`.
- **Files to add**: `engine/tokens/validate_tokens.py`,
  `engine/tests/python/test_token_validation.py` (new).
- **PROPOSED signature**: CLI
  `validate_tokens.py --tokens <tokens.json> --findings <findings.jsonl> [--rules <rules.json>]`;
  function `validate_tokens(doc, findings_by_id)` → `{ errors, notes, ratios }`.
  Checks: (a) every `source` string that looks like a finding ID resolves in
  `findings.jsonl` (`primitive:*` sources are allowed and reported as notes);
  (b) compute WCAG relative-luminance contrast for declared pairs
  (`fg`/`bg`, `fg`/`surface`, `accent`/`surface`, `focus`/`surface`,
  `status.calm.fg`/`status.calm.bg`, `status.attention.fg`/`status.attention.bg`)
  and fail below the declared 4.5:1 floor (3:1 for large text), printing the
  actual ratios; (c) every `motion.*` base key has a `motion.reduced.*`
  counterpart, with durations `0ms` and `transition`/`animation` `none`;
  (d) renderer output is byte-identical to the committed `tokens.css`.
  Exit 0 clean, 1 validation failure, 2 unreadable input; print the fixed stamp.
- **Observed fact to record in the result**: base `:root` has no
  `--motion-transition` or `--motion-animation`; those two exist only in the
  reduced-motion block (`tokens.css:57-65`).
- **Acceptance**:
  `python3 engine/tokens/validate_tokens.py --tokens engine/tokens/tokens.json --findings canon/data/findings.jsonl`.

### 7. Integrate the residue checks into `hux verify`

- **Baseline**: `hux.py cmd_verify` (`scripts/hux.py:120-207`) invokes six step
  groups and none of the four residue checks.
- **Files to change**: `scripts/hux.py` only — add steps inside `cmd_verify`:
  `engine/validate_evidence_map.py` (with the three existing paths),
  `engine/tokens/validate_tokens.py`, a renderer byte-compare into a temp dir,
  `node --test examples/tidy-note/example.test.mjs`, and
  `python3 tools/calm_instrument/calm_instrument.py --self-test`.
- **Constraints observed in code**: do **not** add a new `verify-*` recipe —
  `tests/verify_meta.bats:171-176` requires exactly eight; do **not** add a new
  `hux.py` subcommand — `tests/verify_meta.bats:445-463` checks the four-command
  surface; and `hux.py` must contain zero occurrences of the literal "skip"
  (`verify_meta.bats:449-453`) and no forced-success pattern (`:455-456`).
- **PROPOSED behaviour**: each new step joins `steps`, prints
  `[hux] step <name>: EXIT=<n>`, and contributes to `failures`, so a non-zero
  child fails `verify` with no bypass.
- **Acceptance**: `python3 scripts/hux.py verify` prints every new step with
  `EXIT=0` and ends with the existing `VERDICT` line; `bats tests/verify_meta.bats`
  stays green.

### 8. Human-outcome capture, local and anonymised

- **Baseline**: `tools/calm_instrument/calm_instrument.py` exposes `score_record`
  (lines 76-120) and `python3 .../calm_instrument.py --self-test`; it reads an
  operator-supplied file, ships no participant data and opens no socket. No
  collector, anonymiser or aggregate exists.
- **Files to add**: `tools/outcome_capture/collect.py`,
  `tools/outcome_capture/summarise.py`, `tools/outcome_capture/README.md`,
  `tools/outcome_capture/test_collect.py`.
- **PROPOSED signatures**:
  `anonymise(record, salt=None)` → `{ case_id: <fresh random UUID>, panas_na, felt_rushed, knew_what_was_happening, stamp }`;
  CLI `collect.py --in <responses.json> --out <local-dir>` writes one JSON line
  to a local file and never accepts a URL; `summarise.py --dir <local-dir>`
  reads the lines, calls `calm_instrument.score_record` on each, and prints
  record count plus the composite distribution, stamped
  `UNVALIDATED — NOT A CLAIM`. No raw participant identifier is ever written.
- **Constraint to preserve**: the existing README:107-109 says measurement may
  not be presented while GATE-1 is not green; this enhancement is code plumbing
  only and makes no validity or gate claim.
- **Acceptance**:
  `python3 tools/outcome_capture/test_collect.py` and
  `python3 tools/calm_instrument/calm_instrument.py --self-test`.

### 9. Convert `examples/tidy-note` into the worked one-import example

- **Baseline**: `app.js` imports five barrel functions and hand-writes DOM
  updates; `example.test.mjs:176-189` asserts the harness imports the barrel,
  has no `fetch`/`XMLHttpRequest`/URL and imports controls from primitive files.
- **Files to change**: `examples/tidy-note/app.js`, `index.html`,
  `example.test.mjs`, `README.md`.
- **PROPOSED behaviour**: replace the five imports and the hand-written binding
  with one `bootHux()` call from enhancement 2, keep the in-memory or local
  storage adapter injected explicitly, keep the `?arm=control` path, and keep
  the "no egress" assertion. Add markup using `data-hux-*` attributes as the
  documented pattern.
- **Acceptance**: `node --test examples/tidy-note/example.test.mjs` (12 existing
  tests adapted, still green) and the local-server check in
  `examples/tidy-note/README.md:34-41`.

### 10. Make the JS package importable outside the checkout

- **Baseline**: `"private": true` (`engine/js/package.json:6`); `files` lists
  only `index.js`, `primitives/`, `README.md`; there is no `./adapters/*` export.
- **Files to change**: `engine/js/package.json`, `engine/js/README.md`.
- **PROPOSED behaviour**: add `"./adapters/*": "./adapters/*.js"` and
  `"./hux": "./hux.js"` to `exports`, add `adapters/`, `runtime.js`, `hux.js` to
  `files`, and decide explicitly whether to keep `private: true` (vendored
  checkout only) or flip it for npm publication. This is a packaging decision,
  not a behaviour change to any primitive.
- **Acceptance**:
  `node --input-type=module -e "import('hux-engine-js/hux').then(m => console.log(typeof m.bootHux))"`
  after a local link/install; `node --test engine/tests/js/barrel.test.mjs` stays green.

### 11. Make the runnable path discoverable on the built site

- **Baseline**: `mkdocs.yml:58-81` excludes `/engine/` and `/examples/`, so the
  published site contains no runnable code; `docs/how-to/` is not excluded and
  already holds five guides.
- **Files to add**: `docs/how-to/engine-on-your-site.md` (copyable one-import
  snippet, local-server instruction, explicit `NOT PROVEN` notice).
- **Files to change**: `mkdocs.yml` `nav` (add one how-to entry under Site
  notes) if navigation is desired; `not_in_nav: "*"` already silences omissions.
- **PROPOSED behaviour**: the page documents the exact one-import path and
  states that the engine relies on relative imports from a checkout or a linked
  package; it makes no conformance, validation or "wow" claim.
- **Acceptance**:
  `python3 scripts/hux.py build --site-dir /tmp/hux-site` (strict build + site
  check) and `grep -F 'bootHux' docs/how-to/engine-on-your-site.md`.

### 12. Evidence-map bindings for adapter primitives (gated last)

- **Baseline**: `validate_evidence_map.py:52-58` hard-codes five `PRIMITIVES`
  and a `SEED_BY_PRIMITIVE` map; other non-`DP-` keys fail as unknown rules
  (`:292-301`). `engine/README.md:118-135` requires an Architect amendment for
  new primitives.
- **Files to change**: `engine/validate_evidence_map.py` (`PRIMITIVES`,
  `SEED_BY_PRIMITIVE`), `engine/evidence-map.json` (`bindings`),
  `engine/tests/python/test_evidence_map.py` (new negative controls).
- **PROPOSED behaviour**: only if adapters are reclassified as primitives, add
  named bindings with real finding IDs copied verbatim (`confidence`,
  `replication_status`, `audit_verdict`, `source_provenance`) and advisory
  `role`/`note` with no forbidden token. If adapters remain plain adapters,
  this enhancement is explicitly **not needed** — record that decision instead.
- **Acceptance**:
  `python3 engine/validate_evidence_map.py --map engine/evidence-map.json --findings canon/data/findings.jsonl --rules engine/python/hux_engine/rules.json`
  (exit 0, seeds resolved) plus `bats tests/verify_meta.bats`.

---

## Smallest path to a designer using this on their own site

From the code as it stands, the minimum is enhancements **1 + 2 + 3 + 10**:
a DOM adapter layer, one `bootHux()` entry, a storage adapter, and an export map
that lets the consumer add one import. Everything else (CLI research, token
validation, verify integration, outcome capture, docs, bindings) is supporting
infrastructure and does not unblock the import path by itself.
