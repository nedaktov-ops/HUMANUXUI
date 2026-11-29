<!--
SPDX-License-Identifier: CC-BY-SA-4.0
SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
-->

# E-08 handoff — integration into `hux verify` and packaging metadata

**Timestamp:** 2026-11-29T07:12:54+02:00
**Author:** CODE AGENT E-08 (writes files only; no gate, no git)
**Status:** AUTHOR OUTPUT — **NOT PROVEN** until Supervisor / Reviewer / Architect verdicts are file-backed here by the authorised roles. No gate advanced.
**Report label on every Engine step:** `NOT PROVEN (offline fixtures)`

## PACE D-E08

- **Primary chosen:** extend `cmd_verify` + add invocable Engine targets + final packaging metadata; existing `verify` aggregate untouched.
- **Alternate held:** standalone documented Engine commands if the aggregate grammar conflicted — not used; invocable targets exist.
- **Contingency:** no gate-integration claim, `NOT PROVEN` record only.
- **Emergency triggers watched:** silent aggregate change, workflow YAML, push, claim wording, corpus edit — none observed by this author.

## Files changed (author only)

- `scripts/hux.py` — `cmd_verify` now runs three extra steps (`just verify-engine`, `node --test …/engine/tests/js/*.test.mjs`, `python3 -m unittest discover -s …/engine/tests/python`); each Engine step prints `EXIT=…; NOT PROVEN (offline fixtures)` and joins the aggregate failure list. `doctor`, `build`, `status` untouched; still four subcommands.
- `justfile` — header documents Engine separation until an ADR amendment; `engine-verify*` recipes + `verify-engine*` invocable aliases + fail-closed `_guard-engine`. `verify:` aggregate line and its echo are byte-for-byte unchanged.
- `engine/python/pyproject.toml` — final metadata: `hux-engine = hux_engine.cli:main`, zero dependencies, SPDX `Apache-2.0 OR MIT`, version `0.1.0`, `dynamic = []`; no build-system stanza, dependency group, lockfile or release automation.
- `engine/js/package.json` — version `0.1.0`, `exports`, zero dependencies, SPDX license, `"private": true` (no publication), author/keywords.
- `engine/README.md` — install / import / audit / verify residue; evidence-map standards retained.

No workflow YAML, no lockfile, no release automation, no version bump, no corpus/canon edit, no other script edited.

## Two integration decisions (recorded, not hidden)

1. **Aliases, not new `verify*` recipe names.** `tests/verify_meta.bats` ZB-A02(i) asserts *exactly eight* `verify*` recipe names in the justfile. Adding three more recipe names would break `just verify` and therefore `hux verify`. The Engine checks are therefore defined as recipes `engine-verify`, `engine-verify-js`, `engine-verify-py` exposed by `just` aliases `verify-engine`, `verify-engine-js`, `verify-engine-py`; `just verify-engine` is fully invocable and the eight-recipe invariant stays true (measured: `grep -Ec '^verify(-[a-z]+)*:' justfile` → `8`). This is documented in the justfile header and README. Changing that invariant requires an Architect amendment.
2. **JS suite addressed by glob.** The observed Node `v24.22.3` rejects a bare directory argument to `--test` (`MODULE_NOT_FOUND`), while `node --test '…/engine/tests/js/*.test.mjs'` runs all 12 tests on that binary and on the 26.13.1 target. The path remains `ROOT/engine/tests/js`, just expressed as its documented `*.test.mjs` glob. Recorded here rather than left as an unexplained deviation.

## Acceptance — six exact commands from §E-08, raw output

### CMD 1 — `git --version >/dev/null 2>&1 && echo "note: git presence reported only; no git command run by agents"`

```
note: git presence reported only; no git command run by agents
```
EXIT=0. Presence check only; no git operation by this agent.

### CMD 2 — `just --justfile "$ROOT/justfile" verify-engine`

```
# Node accepts the documented *.test.mjs glob on every pinned version;
# a bare directory argument is not accepted on the observed 24.x build.
node --test "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/js/*.test.mjs"
✔ adaptiveDepth default: worked example first, fades on demonstrated skill, user dial (1.502707ms)
✔ adaptiveDepth negative arm is fixed/no-fade; default arm never is (0.430586ms)
✔ barrel exports exactly the five primitives (1.931762ms)
✔ barrel exposes only control-arm NAMES, never a control implementation (0.401627ms)
✔ blamelessError default: condition blamed, input preserved, one next action (1.487921ms)
✔ blamelessError negative arm blames the person; default arm never does (0.440795ms)
✔ honestProgress default: value is real work units; cancel discards; time is wall-clock only (1.411594ms)
✔ honestProgress negative arm is timer-driven; default arm is never timer-driven (0.305745ms)
✔ symmetricConsent default: value first, unchecked, equal weight, reversible (2.237944ms)
✔ symmetricConsent negative arm is pre-checked/asymmetric; default arm never is (0.390182ms)
✔ verifiedCompletion default: done only after exact write + read-back (1.897284ms)
✔ verifiedCompletion negative arm is optimistic; default arm is never false-done (0.366656ms)
ℹ tests 12
ℹ suites 0
ℹ pass 12
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 113.325775
python3 -m unittest discover -s "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python"
.............
----------------------------------------------------------------------
Ran 13 tests in 2.315s

OK
HUX verify-engine: JS + Python Engine suites passed (report label: NOT PROVEN - offline fixtures)
```
EXIT=0.

### CMD 3 — `python3 "$ROOT/scripts/hux.py" doctor`

```
[hux] doctor
[hux] report label: NOT PROVEN (offline fixtures)
[hux] doctor python3: AVAILABLE version=Python 3.12.15
[hux] doctor node: AVAILABLE version=v24.22.3
[hux] doctor just: AVAILABLE version=just 1.59.0
[hux] doctor mkdocs: AVAILABLE version=python -m mkdocs, version 1.11.3 from /home/nedaktov/.local/lib/python3.12/site-packages/mkdocs_ng/mkdocs (Python 3.12)
[hux] doctor reuse: AVAILABLE version=python -m reuse, version 6.3.0
[hux] doctor: all five tools reported; no install attempted
```
EXIT=0. Observed versions are reported, not asserted against the pinned targets.

### CMD 4 — `python3 "$ROOT/scripts/hux.py" verify 2>&1 | tee /tmp/hux-engine-verify.txt`

```
[hux] verify
[hux] report label: NOT PROVEN (offline fixtures)
[hux] $ just --justfile /home/nedaktov/Desktop/HUMANUXUI/justfile verify
python3 "/home/nedaktov/Desktop/HUMANUXUI/scripts/verify_structure.py"
REPORT: NOT PROVEN (offline fixtures)
source=corpus tables (read-only) network=none verification_bypass=none
paths=50 (research/paths-*.md unique headings: 1..50)
domains=25 (P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25)
tools=332 (across 25 findings files)
50/25/332
expected=50/25/332
GATE: PASS (NOT PROVEN (offline fixtures)) — counts match the evidence lockfile
python3 "/home/nedaktov/Desktop/HUMANUXUI/scripts/compare_metadata.py"
REPORT: NOT PROVEN (offline fixtures)
resolver=OfflineFixtureResolver network=none verification_bypass=none snapshots-dir=/home/nedaktov/Desktop/HUMANUXUI/fixtures/registry-snapshots
snapshots=crossref.json,openalex.json records=4
P03-f09 MATCH [PASS] title/author/year all agree
P18-f04 MATCH [PASS] title/author/year all agree
P19-f10 MATCH [PASS] title/author/year all agree
P19-f11 MATCH [PASS] title/author/year all agree
claims=4 MATCH=4 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0
MISMATCH => FAIL; NOT_FOUND and NO_MACHINE_ID also fail closed (no skip flag)
GATE: PASS (NOT PROVEN (offline fixtures)) — 4 corrected rows verified offline
python3 "/home/nedaktov/Desktop/HUMANUXUI/scripts/controls.py"
REPORT: NOT PROVEN (offline fixtures)
resolver=OfflineFixtureResolver network=none verification_bypass=none
snapshots=crossref.json,openalex.json records=4
E1=NOT_FOUND finding=P03-f09 verdict=NOT_FOUND gate=FAIL :: DOI absent from offline-fixture snapshot — not resolvable offline
E2=MISMATCH finding=P18-f04 verdict=MISMATCH gate=FAIL :: title Jaccard 0.071 < 0.80; author surnames ['danielmeier', 'jocham', 'ullsperger'] != ['iskander']
E3=CAUGHT finding=P19-f10/f11 verdict=MISMATCH gate=FAIL :: author surnames ['chen', 'fan'] != ['fan', 'guthrie', 'levinson']
E4=NO_MACHINE_ID finding=P99-no-id verdict=NO_MACHINE_ID gate=FAIL :: no DOI on the claim: cannot be machine-verified (fail-closed)
E1=NOT_FOUND E2=MISMATCH E3=CAUGHT
CORRECTED P03-f09 MATCH :: title/author/year all agree
CORRECTED P18-f04 MATCH :: title/author/year all agree
CORRECTED P19-f10 MATCH :: title/author/year all agree
CORRECTED P19-f11 MATCH :: title/author/year all agree
controls=4 corrected_match=4/4
GATE: PASS (NOT PROVEN (offline fixtures)) — negative controls behaved and corrected rows matched
bats "/home/nedaktov/Desktop/HUMANUXUI/tests/verify_meta.bats"
1..17
ok 1 entry point: four core fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): eight invocable targets plus verify-live; aggregate stays offline
ok 5 ZB-A02 (ii): simulated resolver failure exits non-zero twice (no cached green)
ok 6 ZB-A02 (iii): no skip flag in justfile
ok 7 ZB-A02 guard: empty or unset contact and missing resolver fail closed
ok 8 I-3 P08-f04: 'et al.' means ordered prefix, not a permissive author match
ok 9 I-3 P25-f02: a quoted nickname is not harvested as the whole title
ok 10 I-3 surname folding: NFKD, particles and suffixes normalise, errors do not
ok 11 I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts
ok 12 I-3 empty in-file author list never passes the 'et al.' prefix rule
ok 13 I-4 fail_input: missing evidence/config.json fails closed without crashing
ok 14 P-3 (i): hux.py has no bypass switch and exposes exactly four subcommands
ok 15 P-3 (ii): missing site directory fails closed in hux verify and verify-site
ok 16 P-3 (iii): corrupted prototype copy fails verify-prototypes twice
ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/prototype_check.py --root /home/nedaktov/Desktop/HUMANUXUI
PROTOTYPE CHECK — unvalidated-artefact guardian (labels + safety only)
root: /home/nedaktov/Desktop/HUMANUXUI
node: /home/nedaktov/.local/share/mise/installs/node/24/bin/node v24.22.3
[PASS] calm-completion: banner=ok no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
[PASS] honest-wait: banner=ok no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
[PASS] consent-symmetry: banner=ok no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
SUMMARY: 3/3 prototypes pass; 0 fail
[hux] EXIT=0
[hux] $ just --justfile /home/nedaktov/Desktop/HUMANUXUI/justfile verify-engine
# Node accepts the documented *.test.mjs glob on every pinned version;
# a bare directory argument is not accepted on the observed 24.x build.
node --test "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/js/*.test.mjs"
✔ adaptiveDepth default: worked example first, fades on demonstrated skill, user dial (1.430027ms)
✔ adaptiveDepth negative arm is fixed/no-fade; default arm never is (0.314837ms)
✔ barrel exports exactly the five primitives (2.584363ms)
✔ barrel exposes only control-arm NAMES, never a control implementation (0.758831ms)
✔ blamelessError default: condition blamed, input preserved, one next action (1.174909ms)
✔ blamelessError negative arm blames the person; default arm never does (0.363779ms)
✔ honestProgress default: value is real work units; cancel discards; time is wall-clock only (1.926595ms)
✔ honestProgress negative arm is timer-driven; default arm is never timer-driven (0.505116ms)
✔ symmetricConsent default: value first, unchecked, equal weight, reversible (1.913756ms)
✔ symmetricConsent negative arm is pre-checked/asymmetric; default arm never is (0.34585ms)
✔ verifiedCompletion default: done only after exact write + read-back (1.564512ms)
✔ verifiedCompletion negative arm is optimistic; default arm is never false-done (0.312808ms)
ℹ tests 12
ℹ suites 0
ℹ pass 12
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 115.139471
python3 -m unittest discover -s "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python"
.............
----------------------------------------------------------------------
Ran 13 tests in 2.378s

OK
HUX verify-engine: JS + Python Engine suites passed (report label: NOT PROVEN - offline fixtures)
[hux] EXIT=0
[hux] $ node --test /home/nedaktov/Desktop/HUMANUXUI/engine/tests/js/*.test.mjs
✔ adaptiveDepth default: worked example first, fades on demonstrated skill, user dial (1.733215ms)
✔ adaptiveDepth negative arm is fixed/no-fade; default arm never is (0.424985ms)
✔ barrel exports exactly the five primitives (2.502535ms)
✔ barrel exposes only control-arm NAMES, never a control implementation (0.54507ms)
✔ blamelessError default: condition blamed, input preserved, one next action (1.611836ms)
✔ blamelessError negative arm blames the person; default arm never does (0.539009ms)
✔ honestProgress default: value is real work units; cancel discards; time is wall-clock only (1.873804ms)
✔ honestProgress negative arm is timer-driven; default arm is never timer-driven (0.495241ms)
✔ symmetricConsent default: value first, unchecked, equal weight, reversible (2.403686ms)
✔ symmetricConsent negative arm is pre-checked/asymmetric; default arm never is (0.338392ms)
✔ verifiedCompletion default: done only after exact write + read-back (1.960342ms)
✔ verifiedCompletion negative arm is optimistic; default arm is never false-done (0.453543ms)
ℹ tests 12
ℹ suites 0
ℹ pass 12
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 112.692031
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 -m unittest discover -s /home/nedaktov/Desktop/HUMANUXUI/engine/tests/python
.............
----------------------------------------------------------------------
Ran 13 tests in 2.308s

OK
[hux] EXIT=0
[hux] engine step just verify-engine: EXIT=0; NOT PROVEN (offline fixtures)
[hux] engine step engine-js: node --test: EXIT=0; NOT PROVEN (offline fixtures)
[hux] engine step engine-py: python3 -m unittest: EXIT=0; NOT PROVEN (offline fixtures)
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] step just verify-engine: EXIT=0
[hux] step engine-js: node --test: EXIT=0
[hux] step engine-py: python3 -m unittest: EXIT=0
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
```
EXIT=0. Saved at `/tmp/hux-engine-verify.txt`.

### CMD 5 — grep proving Engine steps appear in `hux verify`

```
grep -q 'verify-engine' /tmp/hux-engine-verify.txt && grep -q 'node --test' /tmp/hux-engine-verify.txt && grep -q 'NOT PROVEN' /tmp/hux-engine-verify.txt
```
EXIT=0. Matching raw lines from CMD 4: `[hux] $ just --justfile … verify-engine`, `[hux] $ node --test …/engine/tests/js/*.test.mjs`, and `[hux] engine step …: EXIT=0; NOT PROVEN (offline fixtures)`.

### CMD 6 — version / zero-dependency assertion

```
python3 -c 'import tomllib,json; p=tomllib.load(open("engine/python/pyproject.toml","rb")); j=json.load(open("engine/js/package.json")); print(p["project"]["version"],j["version"]); assert p["project"]["version"]==j["version"]=="0.1.0"; assert not p["project"].get("dependencies") and not j.get("dependencies")'
0.1.0 0.1.0
```
EXIT=0.

## Negative control — a failing Engine step fails `hux verify`

Env-only injected failure (`NODE=/nonexistent/node`); no file touched:

```
$ env NODE=/nonexistent/node python3 scripts/hux.py verify 2>&1 | tail -14
[hux] engine step just verify-engine: EXIT=1; NOT PROVEN (offline fixtures)
[hux] engine step engine-js: node --test: EXIT=0; NOT PROVEN (offline fixtures)
[hux] engine step engine-py: python3 -m unittest: EXIT=0; NOT PROVEN (offline fixtures)
[hux] VERDICT: FAILED steps = just verify-engine
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] step just verify-engine: EXIT=1
[hux] step engine-js: node --test: EXIT=0
[hux] step engine-py: python3 -m unittest: EXIT=0
EXIT=1
```

This proves the `_guard-engine` fail-closed path is reached through the one command and that a non-zero Engine step propagates to `hux verify`.

## Verdicts — file-backed, dated 2026-11-29 (transcribed from the 40-OPERATIONS reports)

- **Author:** files written, raw output above, no gate claimed — **NOT PROVEN**.
- **Supervisor (value / V1–V9), 2026-11-29: NEEDS_WORK (value score MEDIUM).** Transcribed from
  `40-OPERATIONS/SUPERVISOR-ENGINE.md` §3: "Engine steps genuinely in `hux verify`; aggregate
  byte-for-byte unchanged; 8-recipe invariant preserved; failing step propagates. Packaging metadata
  incomplete (D1–D3); two decisions recorded but Architect verdict outstanding in that report." The
  outstanding verdict is superseded by the Architect verdict below; the metadata debt remains open.
- **Reviewer (correctness / coherence), 2026-11-29: NEEDS WORK — not CERTIFIED.** Transcribed from
  `40-OPERATIONS/REVIEWER-ENGINE.md` §1.6/§6: all three Engine steps are present in `hux verify` and a
  failing step propagates (`env NODE=/nonexistent/node …` → `FAILED steps = just verify-engine`,
  EXIT=1); no skip, no cached green; functional correctness B+. Packaging/process graded C; not
  CERTIFIED because `reuse lint` exits 1 with a build-introduced defect, nine new files lack metadata
  and the handoff protocol was incomplete. Those debts are recorded, not waived.
- **Architect (single live default / ADR record), 2026-11-29: recorded — NEEDS_WORK on metadata debt
  only.** The two integration decisions above are now recorded as the single live default in
  `40-OPERATIONS/ENGINE-DECISIONS.md`: ED-03 (invocable `just` aliases, not new `verify*` recipe names
  and not dependencies of the existing `verify` aggregate) and ED-04 (glob form of the JS test path;
  `engines.node: ">=20"` compatibility floor with pinned target 26.13.1). Displaced options are
  preserved in that record's §Alternatives. No ADR amendment was authored here and no gate was
  advanced; D1–D3 remain open. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

Gate truth remains as recorded in `GATE-STATUS.md` (GATE-0/1/2 NOT GREEN). No "wow", validated, certified or accessibility claim is made.
