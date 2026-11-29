<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# REVIEWER — Fleet 1 reality check

Reviewer: TestingRealityChecker (adversarial integration reviewer)
Date: 2026-11-29
Root: `/home/nedaktov/Desktop/HUMANUXUI`
Mode: read-only verification. No file was edited except this report.

## Verdict

**NEEDS WORK.** The functional implementation is sound — every executable gate is
green and every behavioural contract in the brief is satisfied. Three concrete,
reproducible REUSE/SPDX metadata defects were introduced by Fleet 1's new vault
documents; two of them violate the explicit first-line-SPDX rule in `AGENTS.md` §5
and one re-introduces the exact invalid identifier that §8 says was corrected.
These are narrow and cheaply fixed; they are still defects and block a clean
certification. No fantasy approval.

## Raw outputs (commands actually run)

### 1. JS tests — PASS, count discrepancy noted
```
$ node --test engine/tests/js/*.test.mjs
ℹ tests 30
ℹ pass 30
ℹ fail 0
EXIT_CODE=0
```
Brief expected **20/20**; observed **30/30**. The +10 are the three new test files
(`runtime.test.mjs`, `storage.test.mjs`, `dom-adapters.test.mjs`) that are untracked
in this working tree. No failures; the expectation is stale, not a defect in code.

### 2. Canon stats — PASS
```
$ python3 scripts/hux_engine.py stats
"findings": 627, "repos": 1566,
"audit_verdict": {"CONFIRMED":119,"DOWNGRADED":4,"PARTIAL":504},
"confidence": {"HIGH":323,"MEDIUM":284,"LOW":20},
"label": "NOT PROVEN — advisory evidence, not a gate"
EXIT_CODE=0
```
Matches the required 627/1566.

### 3. dark pattern — PASS
```
$ grep -rni "dark pattern" ...          # many hits; representative:
engine/python/README.md:90: python3 scripts/hux_engine.py find 'dark pattern'
prototypes/consent-symmetry/README.md:32: deliberate dark pattern in control arm only
psychology-research/P17-trust-and-risk-psychology.md:26: Mathur et al. 2019, HIGH

$ python3 scripts/hux_engine.py find 'dark pattern'
P02-F26  title: Dark patterns at scale (audited in the wild)
P06-F12  title: Dark patterns — manufactured social proof
P07-F20  title: Dark patterns at scale (Mathur et al.)
P07-F21  claim: In two large experiments ... nearly quadrupled them ...
P11-F05  design_implication: Audit dark patterns as exploitation ...
P17-F12  title: Dark patterns in privacy UX
REPO-R19-19.03-0004 / -0006 / REPO-R48-48.03-0003 / -0005
EXIT=0  (10 matched rows)
```

### 4. Query subcommands — PASS
```
$ python3 scripts/hux_engine.py findings --verb act --confidence HIGH > /tmp/act_high.json
findings EXIT=0
act+HIGH findings: 66
all confidence HIGH: True
all have act verb: True

$ python3 scripts/hux_engine.py repos --practice 19.2 > /tmp/p192.json
repos EXIT=0
practice 19.2 repos: 9
all practice == 19.2: True

$ python3 scripts/hux_engine.py path 19
### PATH 19 — Dark-Pattern Avoidance / Ethical Persuasion
1. Ban forced continuity, confirmshaming and hidden costs.
2. Give cancel/unsubscribe parity with signup/subscribe.
3. Audit interfaces specifically for manipulation.
EXIT=0
```

### 5. Exit-code contracts — PASS
```
audit positive fixture  -> EXIT=1  finding_count=18 status="findings present"
audit negative fixture  -> EXIT=0  finding_count=0  status="no findings"
audit /nonexistent/path -> EXIT=2  ERROR: audit path does not exist: /nonexistent/path
find 'zzzzNONEXISTENTneedle12345' -> EXIT=3  "no matches"
findings --domain NO-SUCH-DOMAIN  -> EXIT=3  "no matches"
repos --practice 99.99            -> EXIT=3  "no matches"
findings --verb notaverb          -> EXIT=2  ERROR: unratified verb tag(s): notaverb
path 999                          -> EXIT=2  ERROR: invalid path id: '999'
find --limit 5 'x'                -> EXIT=2  unrecognized arguments (usage error)
```
Note: `path 999` is an *invalid id* (exit 2), not a no-match; `path 19` is valid.
`--limit` is supported on `findings`/`repos`, not on `find` — my first probe used it
on `find` and got a usage error; that was a reviewer mistake, not a product defect
(the README documents `--limit` only for `findings`/`repos`).

### 6. Network / analytics / CDN in new JS — PASS
```
$ grep -rnE "fetch\(|XMLHttpRequest|https?://|gtag|googletagmanager|sendBeacon|WebSocket|new Image|<script|createElement\(['\"]script" engine/js --include="*.js" | grep -v comment-only
NONE FOUND
```
The only textual hits are comments asserting the absence of network/analytics.
No runtime call to any of these APIs.

### 7. package.json exports / zero deps — PASS
```
"exports": { ".", "./primitives/*", "./adapters/*", "./runtime", "./hux", "./package.json" }
"dependencies": {}, "devDependencies": {}, "sideEffects": false
. -> ./index.js exists: true
./runtime -> ./runtime.js exists: true
./hux -> ./hux.js exists: true
./package.json -> ./package.json exists: true
runtime exports: STAMP, bootHux
hux exports: CONTROL_ARMS, STAMP, adaptiveDepth, blamelessError, bootHux,
             honestProgress, mount* (5), symmetricConsent, verifiedCompletion
```
`./adapters/*` resolves to `dom.js` and `storage.js`. Both new entry points import
cleanly with no DOM side effects (separate test: "importing runtime.js and hux.js
never touches the DOM" passed).

### 8. Storage fallback order / no false-done — PASS
`engine/js/adapters/storage.js:30` — `BACKENDS = ['indexeddb','localstorage','memory']`;
`backendOrder(prefer)` moves a valid preference to the front, ignores unknown
values, and memory is always the last resort. Source inspection plus passing tests:
- "fallback order is IndexedDB, then localStorage, then memory" ✔
- "prefer reorders backends; an unknown preference is ignored" ✔
- "failure path: both durable backends unavailable still round-trips in memory" ✔
- "async-only drivers are not treated as available by the sync contract" ✔

`engine/js/primitives/verified-completion.js:45-67` — `done` is set only when
`write()` returns ok **and** `readBack()` returns ok **and** `exactBytes()` matches.
Passing tests:
- "verifiedCompletion default: done only after exact write + read-back" ✔
- "verifiedCompletion negative arm is optimistic; default arm is never false-done" ✔
- "pair satisfies the synchronous verifiedCompletion contract without a false done" ✔
- "invalid inputs and corrupt payloads fail loudly instead of silently passing" ✔
The control arm (`verifiedCompletionControl`) is exported only via `CONTROL_ARMS`
names, never mounted on the default path.

### 9. REUSE lint — FAIL on new files (the defects below)
```
$ reuse --version                     -> reuse, version 6.3.0
$ reuse lint                          -> EXIT=1  (documented Stage-0 expectation)
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT
* Invalid SPDX License Expressions: 1
* Files with copyright information: 318 / 320
* Files with license information: 317 / 320
...
# INVALID SPDX LICENSE EXPRESSIONS
'HUMANUXUI Vault/40-OPERATIONS/ANALYSIS-B-RESEARCH.md' contains invalid SPDX License Expressions:
* CC BY-SA-4.0
```
`AGENTS.md` §8 explicitly permits whole-project `reuse lint` exit 1 at Stage 0 for
pre-existing, out-of-scope occurrences. However, here the single invalid expression
is in a **new Fleet 1 file**, so Fleet 1 added to the problem rather than leaving it
untouched. `reuse lint-file` on the four new vault files:
```
ANALYSIS-A-VISION-BIBLE.md  -> (clean)
ANALYSIS-B-RESEARCH.md      -> invalid SPDX License Expression 'CC BY-SA-4.0'
                              no license identifier
ANALYSIS-C-CODE.md          -> no license identifier; no copyright notice
ENHANCEMENT-PLAN.md         -> no license identifier; no copyright notice
```
All seven new JS files (`runtime.js`, `hux.js`, `adapters/dom.js`,
`adapters/storage.js`, and the three new `.test.mjs`) pass `reuse lint-file`.

### 10. Manifest 78 + provenance — PASS
```
$ python3 scripts/manifest.py --out /dev/stdout > /tmp/corpus-now.sha256
EXIT=0 ; lines=78 ; expect=78 ; manifest: lines=78 expect=78
$ sha256sum -c evidence/baseline-current.sha256 | tail -1
research/supervisor-reaudit.md: OK   (all lines OK)
EXIT=0
$ python3 scripts/provenance_check.py evidence/baseline-current.sha256 /tmp/corpus-now.sha256
before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
PROV_EXIT=0
```
Zero corpus bytes rewritten; the 78 files remain untouched.

### 11. No positive "validated / wow / accessible" claim — PASS
```
$ grep -rniE "\b(validated|wow|accessible)\b" on all six new Fleet 1 docs + new JS
```
Every occurrence is a *ban*, a negation, or a description of a gate that forbids
the word — e.g. `runtime.js:26` `STAMP='NOT PROVEN — advisory, not a validated
outcome'`; `ANALYSIS-A-VISION-BIBLE.md:145` "no `wow`/`100×`/`accessible`/
`validated` ... wording"; `ANALYSIS-C-CODE.md:71` "forbids `validated`/`certified`/
`wow`". No artefact asserts itself validated, wow, or accessible.

### 12. Gates unchanged — PASS
```
$ git status --short   (modified)
 M engine/js/package.json
 M engine/python/README.md
 M engine/python/hux_engine/cli.py
 M scripts/hux_engine.py
```
`justfile`, `scripts/verify_structure.py`, `scripts/compare_metadata.py`,
`scripts/controls.py`, `scripts/spotcheck.py`, `scripts/prototype_check.py`,
`scripts/site_check.py`, `tests/verify_meta.bats` are all **unmodified**.
`git diff` on the four changed files shows only: new exports/README docs, the
five query subcommands in `cli.py` (read-only: no socket/requests/urllib/credential
access), and docstring updates in the wrapper. The `audit` path and its 0/1/2 codes
are byte-for-byte unchanged (`_run_audit` extracted verbatim).

```
$ just verify
ok 17 I-4 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)
VERIFY_EXIT=0

$ just verify-engine
Ran 13 tests ... OK
HUX verify-engine: JS + Python Engine suites passed (report label: NOT PROVEN - offline fixtures)
ENGINE_EXIT=0
```
Also `PYTHONPATH=engine/python python3 -m pytest engine/tests/python/ -q`:
13 passed (one unrelated pytest-asyncio deprecation warning).

## Exact defects and fixes

| # | File / line | Defect | Evidence | Fix |
| --- | --- | --- | --- | --- |
| D1 | `HUMANUXUI Vault/40-OPERATIONS/ANALYSIS-B-RESEARCH.md:1` | Invalid SPDX identifier `CC BY-SA-4.0` (space instead of hyphen). Re-introduces the exact form `AGENTS.md` §8 says was corrected. | `reuse lint-file` → `invalid SPDX License Expression 'CC BY-SA-4.0'`; `no license identifier`; whole-project `reuse lint` invalid-expression count 1 now points here. | Replace line 1's licence tag with the canonical hyphenated `CC-BY-SA-4.0` identifier (same two-line HTML-comment header as the correct `ANALYSIS-A-VISION-BIBLE.md:1`). Keep line 2 copyright as-is. |
| D2 | `HUMANUXUI Vault/40-OPERATIONS/ANALYSIS-C-CODE.md:1` | No SPDX header at all. Violates `AGENTS.md` §5 "SPDX identifier on the first line of each new Markdown file". | `reuse lint-file` → `no license identifier`; `no copyright notice`. File starts with `# ANALYSIS-C — ...`. | Prepend the standard two-line HTML-comment header: canonical hyphenated `CC-BY-SA-4.0` licence tag plus `2026 HUMANUXUI Project Contributors` copyright tag, as lines 1-2 (copy from `ANALYSIS-A-VISION-BIBLE.md:1-2`). |
| D3 | `HUMANUXUI Vault/40-OPERATIONS/ENHANCEMENT-PLAN.md:1` | Same as D2: no SPDX header. | `reuse lint-file` → `no license identifier`; `no copyright notice`. File starts with `# HUMANUXUI Platform Enhancement Plan ...`. | Same two-line header as D2. |

Consistency note: the fourth new vault file, `ANALYSIS-A-VISION-BIBLE.md`, already
carries the correct hyphenated header, so the gap is confined to three of the four
new documents. No functional code defect was found.

## Research questions for the owner / PM

1. **Brief's test count.** The brief states "expect 20/20" JS tests but the tree
   now yields 30/30 (three new untracked test files). Confirm whether the target
   should be updated to 30, or whether the ten new tests were added outside the
   approved Fleet 1 scope.
2. **Vault-doc SPDX scope.** `AGENTS.md` §5 says every *new* Markdown file needs a
   first-line SPDX identifier. Please confirm whether the vault `40-OPERATIONS/`
   analyses are in scope (my reading: yes — they are new, untracked files). If they
   are exempt, amend `AGENTS.md` explicitly rather than relying on an undocumented
   exception; `ANALYSIS-A-VISION-BIBLE.md` already follows the rule.
3. **REUSE baseline.** Whole-project `reuse lint` exit 1 was previously attributed
   (§8) to out-of-scope historical occurrences. With D1 now in a new file, should
   Fleet 1 remediate only its own three files (my recommendation) or take the
   programme-wide spaced-form fix as a separate, checksum-gated commit?

## Re-assessment criteria

Re-review required after D1-D3 are fixed. Expected evidence on re-check:
`reuse lint-file` clean on all four new vault docs; whole-project `reuse lint`
invalid-expression count returns to its pre-Fleet-1 baseline (0 from Fleet 1
files); all 30 JS tests, 13 Python tests, `just verify`, `just verify-engine`,
manifest-78 and provenance still green; gates still byte-unchanged.
