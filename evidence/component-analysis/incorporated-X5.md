<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# X-5 — zero-identifiers ledger: incorporation record (advisory only)

**Source URL:** https://github.com/electerious/Ackee

Status: **NOT PROVEN — advisory, not a measurement**. This is an unvalidated
Wave 2 artefact: **UNVALIDATED PROTOTYPE — NOT A CLAIM** under
`HUMANUXUI Vault/40-OPERATIONS/CONSTRUCTION-EXCEPTION.md` §2–§3. It advances no
gate, runs no gate and makes no claim about human behaviour. GATE-1 and GATE-2
remain NOT GREEN / blocked on the record.

Date: 2026-11-29. Agent: CODE AGENT X-5. No git operation, no credential read,
no corpus/evidence-baseline edit, no edit to another agent's file, no network
call, no real project data written.

## 1. Source component and superior mechanism

Ackee (https://github.com/electerious/Ackee, MIT) is self-hosted, cookieless
website analytics "for those who care about privacy". The superior mechanism is
**data minimisation by construction**: no cookies, no unique visitor tracking,
no fingerprint; visitor-level traces are actively destroyed rather than merely
promised not to be used. The slice-3 mechanism row additionally records a
UA+domain hash with a daily salt that is never stored.

What is adopted here is strictly the *minimisation-by-construction* principle:
the smallest possible data shape, written locally, with no identity-shaped
field at all. What is deliberately **not** adopted: cookies, UA/domain/referrer
collection, hashed fingerprints, daily salts, hosted/demo/Netlify/Vercel paths,
MongoDB, or any egress. A salt is still an identifier-shaped secret; this tool
has no per-visitor key to salt.

## 2. Change — exact files

- `scripts/hux_ledger.py` (new, stdlib only): `hux ledger <event> [--root ROOT]
  [--report FILE]`, plus bare `hux ledger --report` for aggregated counts.
  The fixed allowlist is `opt_out`, `consent_withdrawn`, `disclosure_shown`,
  `setting_changed`, `cancellation`. Each allowed event appends one
  timestamp-free JSONL line to `evidence/ledger.jsonl` under the supplied
  root, containing only `event`, `count` (integer 1) and `schema` ("1.0").
  No IP, user id, session id, free text, timestamp, device or network field;
  no network, credential, subprocess or environment access; no cache. Every
  run re-reads and revalidates all lines and fails closed (exit 2) on an
  unexpected key, unknown event, count != 1, unsupported schema, blank line,
  symlink or malformed JSON. Aggregate output is stamped
  `NOT PROVEN — advisory, not a measurement` and carries `claim=none`,
  `gate=false`. Exit 0 success, 2 bad event/input. The source URL is cited in
  the module header.
- `engine/tests/python/test_ledger.py` (new, unittest): proves allowlist
  enforcement before any write, the no-identifier invariant by scanning the
  written JSONL keys and rejecting an injected `user_id`, deterministic
  aggregation (byte-identical report output across runs, fixed sorted totals),
  report sidecar JSON, and exit 2 for every bad-input path. All writes are
  confined to a fresh `tempfile.mkdtemp(prefix="hux-ledger-test-",
  dir="/tmp/opencode")` root, removed in `tearDown`.
- `scripts/hux_ledger.py.license` and `incorporated-X5.md.license` (new
  sidecars): REUSE SPDX metadata; `test_ledger.py` carries its SPDX header
  inline, matching the other files in `engine/tests/python/`.
- `evidence/ledger.jsonl` was **not created**. The ledger was not run on real
  project data and no decision count was collected.

## 3. Acceptance — command and raw output

Command run from the project root, against /tmp sandboxes only:

```
python3 -m unittest discover -s engine/tests/python -p 'test_ledger.py' -v
```

Raw output (unmodified, captured 2026-11-29):

```
test_allowlist_enforced_before_any_write (test_ledger.LedgerAcceptance.test_allowlist_enforced_before_any_write) ... ok
test_bad_input_exits_two (test_ledger.LedgerAcceptance.test_bad_input_exits_two) ... ok
test_deterministic_aggregation_and_report_sidecar (test_ledger.LedgerAcceptance.test_deterministic_aggregation_and_report_sidecar) ... ok
test_no_identifier_invariant_on_written_lines_and_poisoned_input (test_ledger.LedgerAcceptance.test_no_identifier_invariant_on_written_lines_and_poisoned_input) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.025s

OK
```

Additional check (read-only): the offline privacy checker reported 0 findings
for `scripts/hux_ledger.py`; `evidence/ledger.jsonl` remained absent after all
runs. This is a tool-execution result, not validation of any gate or human
outcome.

## 4. Compliance with the construction exception

- (a) labelled UNVALIDATED PROTOTYPE — NOT A CLAIM here; tool output carries
  its own `NOT PROVEN — advisory, not a measurement` stamp.
- (b) no "wow"/100×/accessible/validated/conformance claim and no badge.
- (c) stdlib only, zero cost, no analytics service, telemetry, lockfile or
  hosted runtime introduced; the local counter stores no identifier.
- (d) no corpus, baseline, provenance or other agent's file edited.
- (e)/(f) no measurement attempted, no participant or session invented, no
  fabricated result; only a /tmp-sandboxed unittest execution is reported.
- (g) no gate verdict changed or implied.
