# hux-engine (Python half: canon library + offline audit CLI)

The E-02 deliverable is the importable canon query package; E-03 adds a thin,
read-only source-text audit CLI. Both are part of the HUMANUXUI Engine v0.1
corrective build. Nothing here certifies a gate.

**NOT PROVEN — advisory evidence, not a gate.** No "validated", "certified",
"accessible" or "wow" claim is made here. The canon is sampled, the repo rows
carry `audit_verdict=WEAK` and `link_status=UNVERIFIED` verbatim, and no human
test or measurement has been run.

## Install / import

```bash
pip install -e engine/python      # no network at runtime; stdlib-only package
```

```python
import hux_engine as h

h.canon_counts()                                   # {'findings': 627, 'repos': 1566}
h.get_finding("P18-F01")                           # one finding, or None
h.search_findings(verb="act", confidence="HIGH")   # sorted by id
h.findings_for_ids(["P01-F01", "missing-id"])      # only real ids, sorted by id
h.stats()                                          # deterministic counts + labels
h.load_findings()                                  # all 627 rows, sorted by id
h.load_repos()                                     # all 1566 rows, sorted by id
```

Public API: `load_findings(root=...)`, `load_repos(root=...)`,
`get_finding(id)`, `search_findings(query="", verb=None, domain=None,
confidence=None)`, `findings_for_ids(ids)`, `stats()`, `canon_counts()`.
All return plain dicts/lists. There is deliberately no "validated" accessor.

## Data contract

Reads `canon/data/findings.jsonl` and `canon/data/repos.jsonl` read-only, with
the default root found relative to the installed package. Pass `root=<project
root>` to point at an isolated regression sandbox. The `root` argument is a
path override for isolation, never a relaxation switch: every root is held to
the same checks.

Fail-closed on: missing JSONL or schema file, malformed JSONL, non-object rows,
count drift from 627 / 1,566, duplicate ids, and any schema violation. Unknown
filter tokens in the closed verb/confidence vocabularies are hard errors; a
well-formed query with no matches returns an empty list. Nothing is softened:
`PARTIAL` / `SINGLE_STUDY` / `WEAK` / `UNVERIFIED` survive exactly as recorded.

## Offline audit CLI (E-03)

```bash
# from the project root; no install needed for the in-tree wrapper
python3 scripts/hux_engine.py --help
python3 scripts/hux_engine.py audit path/to/source --format json
python3 scripts/hux_engine.py audit path/to/source --format text --report /tmp/report.json
```

After `pip install -e engine/python`, the equivalent console script is
`hux-engine audit <path> [--rules engine/python/hux_engine/rules.json]
[--format json|text] [--report <file>]`. Args: `--rules` selects a rule table
(default: packaged `hux_engine/rules.json`), `--format` selects the stdout
representation (`text` by default), `--report` always writes the full JSON
report, and `--root` pins the canon data root (isolation, never relaxation).

Exit codes are part of the interface: `0` = no findings, `1` = findings present,
`2` = input/usage error (missing path, unreadable input, broken rule table or an
unresolved advisory finding ID). There is no fix mode, suppression flag, score,
certificate, cache or credential handling; the input is only ever read.

Both representations are stamped `NOT PROVEN — advisory evidence, not a gate`.
The `DP-*` rule IDs, families, regex patterns and structural checks in
`hux_engine/rules.json` are a **cited restatement** of
`tools/dark_pattern_lint.py` (`RULES` + `SourceInspector`, `CC-BY-SA-4.0`); they
are not relabelled as original to this package. Each hit attaches advisory
finding IDs resolved through E-02 `search_findings` as citations only — no
confidence, verdict or status is upgraded.

## Read-only canon query CLI

The 627 findings and 1,566 repo rows are queryable from the terminal without
editing a byte of the canon. All five subcommands select whole, verbatim rows
through E-02 (or read the master plan directly); they never write, never touch
the network, have no fix mode and never claim a finding was "validated".

```bash
python3 scripts/hux_engine.py findings --verb act --confidence HIGH --limit 2
python3 scripts/hux_engine.py findings --domain P07-persuasion-and-ethics
python3 scripts/hux_engine.py repos --path 19 --practice 19.2 --limit 2
python3 scripts/hux_engine.py repos --text 'dark patterns' --limit 5
python3 scripts/hux_engine.py find 'dark pattern'
python3 scripts/hux_engine.py stats
python3 scripts/hux_engine.py path 19          # also accepts PATH-19
```

`findings` prints full canon rows sorted by id, filtered by one ratified verb
(`think`, `feel`, `act`, `react`, `interact`, `behave`), one confidence level
(`HIGH` / `MEDIUM` / `LOW`, case-insensitive) and/or one exact domain token.
`repos` prints full corpus rows sorted by id, filtered by exact `path`, exact
`practice` and/or a case-insensitive text substring. Both accept a positive
`--limit`. `find <query>` prints matched finding and repo IDs with one matched
field snippet each. `stats` prints the frozen counts (627 / 1,566) plus the
verbatim distributions. `path <id>` prints the matching `### PATH nn — …` block
from `research/00-master-plan.md` verbatim.

Query exit codes: `0` = rows returned, `2` = input / usage error (bad verb,
confidence, limit, path id, empty query, missing canon or master plan),
`3` = no matches. The `audit` exit codes are unchanged: `0` = no findings,
`1` = findings present, `2` = input / usage error. `--root` pins the canon /
master-plan root for isolation, never as a relaxation of the checks.

Python 3.11+ (3.15.2 target), standard library only. Metadata is in
`pyproject.toml`; no dependencies are declared.

Licence: code `Apache-2.0 OR MIT`; this prose `CC-BY-SA-4.0` (see sidecar).
