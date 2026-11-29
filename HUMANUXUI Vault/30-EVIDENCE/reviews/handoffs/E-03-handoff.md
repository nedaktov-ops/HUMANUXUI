<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# E-03 handoff — offline CLI audit command

> **Agent ID:** E-03 (*Fail-Closed Offline Auditor*). **Packet:** `ENGINE-BUILD-PLAN.md` §E-03.
> **Date:** 2026-11-29. **Recorder:** CODE AGENT E-03 (author, raw re-run on host).
> `ROOT=/home/nedaktov/Desktop/HUMANUXUI`, `PY=$ROOT/engine/python`.
> **Status:** implementation complete; **Result: NOT PROVEN.** No gate pass, no
> human test, no validity claim. **Cost: 0** — offline stdlib only, no network,
> no credential, no cache, no fix mode.
> **Gate truth:** this CLI emits advisory evidence only; it is explicitly **not
> a gate** and never produces a score or certificate.

---

## 1. Deliverables (named files only)

- `$PY/hux_engine/cli.py` — `main(argv)`, `audit` subcommand, exit 0/1/2,
  JSON + compact text output, fail-closed on missing/unreadable input.
- `$PY/hux_engine/rules.py` — validating loader for the rule table.
- `$PY/hux_engine/rules.json` + `.license` — five families, 12 `DP-*` rules,
  `P07-fN`/`DP-*` source tokens, two structural checks (pre-ticked box,
  prominence asymmetry) plus timer-driven fake progress; cited restatement of
  `tools/dark_pattern_lint.py` (`CC-BY-SA-4.0`).
- `$ROOT/scripts/hux_engine.py` — thin wrapper, `--root`, no git/network.
- `$PY/pyproject.toml` — `[project.scripts] hux-engine = "hux_engine.cli:main"`,
  still zero runtime dependencies.
- `$PY/README.md` — CLI usage and vocabulary provenance (residue).

No corpus/canon file, no other agent's file and no git state was touched.
No `validated` / `certified` / `wow` token appears in any claim field.

## 2. Acceptance commands (verbatim from §E-03) and raw output

```
$ ROOT=/home/nedaktov/Desktop/HUMANUXUI; PY="$ROOT/engine/python"

$ PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" --help
usage: hux-engine [-h] [--version] {audit} ...

Offline, read-only source-text audit (advisory evidence only). NOT PROVEN —
advisory evidence, not a gate

positional arguments:
  {audit}
    audit     scan a source path for cited DP-* dark-pattern signals

options:
  -h, --help  show this help message and exit
  --version   show program's version number and exit
EXIT=0

$ PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" audit "$ROOT/tools/fixtures/dark_pattern_seeded/positive" --format json > /tmp/hux-audit-positive.json; test $? -eq 1 && grep -q 'DP-' /tmp/hux-audit-positive.json && grep -q 'NOT PROVEN' /tmp/hux-audit-positive.json
CHAIN_EXIT=0
# proof lines from /tmp/hux-audit-positive.json:
  "label": "NOT PROVEN — advisory evidence, not a gate",
      "rule_id": "DP-AD-001",
      "rule_id": "DP-AD-002",

$ PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" audit "$ROOT/tools/fixtures/dark_pattern_seeded/negative" --format text; test $? -eq 0
hux-engine audit NOT PROVEN — advisory evidence, not a gate
target: /home/nedaktov/Desktop/HUMANUXUI/tools/fixtures/dark_pattern_seeded/negative
files scanned: 5
vocabulary: DP-* cited from tools/dark_pattern_lint.py (not original to hux-engine)
--- findings (0) ---
(none)
--- advisory citations (search_findings) ---
P07-F12  Sunk cost / escalation of commitment
P07-F19  Dark-pattern taxonomy (Gray et al.)
P07-F20  Dark patterns at scale (Mathur et al.)
P07-F21  Measured dark-pattern lift and consumer backlash
P07-F23  Statutory ban on deceptive design (EU Digital Services Act, Article 25)
P19-F17  Endowed progress effect — the archetypal fake progress effect
RESULT: no findings — NOT PROVEN — advisory evidence, not a gate
CHAIN_EXIT=0

$ PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" audit /nonexistent/path; test $? -eq 2
ERROR: audit path does not exist: /nonexistent/path
CHAIN_EXIT=0
```

`CHAIN_EXIT=0` on command 2 means all three links held: audit exit 1,
`grep -q 'DP-'`, `grep -q 'NOT PROVEN'`. Command 3's zero-finding text run
exited 0 (no false positives across all five negative fixtures). Command 4's
missing path exited 2 as required by `test $? -eq 2`.

## 3. Supporting raw evidence (fail-closed and parity)

```
=== positive JSON validity + key fields ===
label: NOT PROVEN — advisory evidence, not a gate
status: findings present count: 18
files: ['disguised_ads.html', 'hustle.html', 'nagging.html', 'obstruction.html', 'sneaking.html']
vocab source: tools/dark_pattern_lint.py
advisory: ['P07-F12', 'P07-F19', 'P07-F20', 'P07-F21', 'P07-F23', 'P19-F17']
DP-AD-001 disguised_ads.html 9 | P07-F19,P07-F20
DP-AD-002 disguised_ads.html 14 | P07-F19,P07-F23
DP-HUSTLE-001 hustle.html 10 | P07-F19,P07-F20
DP-HUSTLE-001 hustle.html 11 | P07-F19,P07-F20
DP-HUSTLE-002 hustle.html 14 | P07-F19,P07-F20,P19-F17
DP-HUSTLE-002 hustle.html 16 | P07-F19,P07-F20,P19-F17
DP-HUSTLE-003 hustle.html 18 | P07-F19,P07-F20
DP-NAG-001 nagging.html 10 | P07-F19,P07-F21
DP-NAG-001 nagging.html 11 | P07-F19,P07-F21
DP-NAG-002 nagging.html 11 | P07-F12,P07-F19
DP-NAG-002 nagging.html 12 | P07-F12,P07-F19
DP-OBS-002 obstruction.html 11 | P07-F19,P07-F20
DP-OBS-001 obstruction.html 12 | P07-F19,P07-F20,P07-F12
DP-OBS-001 obstruction.html 13 | P07-F19,P07-F20,P07-F12
DP-SNEAK-001 sneaking.html 10 | P07-F19,P07-F20,P07-F23
DP-SNEAK-001 sneaking.html 11 | P07-F19,P07-F20,P07-F23
DP-SNEAK-002 sneaking.html 12 | P07-F19,P07-F20,P07-F23
DP-SNEAK-003 sneaking.html 13 | P07-F20,P07-F19

=== fail-closed: unresolved advisory ID => exit 2 ===
exit 2 stderr: ERROR: unresolved advisory finding ID: NOT-A-REAL-ID

=== fail-closed: empty directory => exit 2 ===
ERROR: audit path has no scannable source-text files: /tmp/hux-empty-audit
EXIT=2

=== tomllib check ===
{'hux-engine': 'hux_engine.cli:main'}
deps []
```

Parity note: the 18 findings and their rule/line pairs match the sampled
`tools/dark_pattern_lint.py` output on the same positive fixtures; the five
negative fixtures stay at zero. This is a structural re-run, not a claim that
the detector is complete or that any gate is green. E-02 acceptance commands
were re-run after the change and still print 627 / 1,566 with sorted `search_findings`.

## 4. Known gaps / hand-on

- `--format text` and `--format json` select the stdout representation;
  `--report <file>` always receives the JSON representation. Both are stamped.
- The rule table is a cited restatement; it is not an independent detector and
  shares the source linter's limits (regex + two HTML attribute checks).
- No measurement and no human review. Verdicts are filed below (dated 2026-11-29); no gate verdict
  is claimed by this author.

## 5. Verdicts — file-backed, dated 2026-11-29 (transcribed from the 40-OPERATIONS reports)

- **Supervisor (value / V1–V9), 2026-11-29: ON_TRACK (value score HIGH).** Transcribed from
  `40-OPERATIONS/SUPERVISOR-ENGINE.md` §3: "Real offline scanner, exit 0/1/2 exact, zero false
  positives on five negatives, advisory IDs carry original PARTIAL/HIGH labels, explicitly not a
  gate/score/badge. Handoff present. Cited restatement, not relabelled third-party output." §4 records
  the dark-pattern-detection gap as closed by E-03 + E-06.
- **Reviewer (correctness / coherence), 2026-11-29: NEEDS WORK at programme level; no E-03-specific
  defect raised.** Transcribed from `40-OPERATIONS/REVIEWER-ENGINE.md` §1.3/§2: CLI exit-code contract
  exact (0/1/2), zero findings on negatives, positive report carries the `NOT PROVEN` label, six
  PARTIAL/HIGH citations and a `vocabulary_source` crediting `tools/dark_pattern_lint.py` (no
  relabelling). Programme NEEDS WORK rests on D1–D4, not on this packet.
- **Architect (single live default): no §6 amendment required.** No signature, path, version or
  `verify` aggregate change was made by E-03; the one live default remains unchanged.
  **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**
