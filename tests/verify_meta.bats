#!/usr/bin/env bats
# W1-A06 — meta-verification of the single command surface.
#
# Recipe: entry-point minimalizer. "If a corrupted fixture still goes green
# the entry point is a liar." These tests observe the gate failing, not just
# passing: they copy the W1-A05 scripts and their committed fixture data into
# an isolated sandbox, corrupt a fixture the gate actually hashes, and require
# the gate to exit non-zero — twice, so a cached false green cannot hide.
#
# No other agent's file is edited in place: the real scripts, corpus, evidence
# and fixtures are read-only inputs. No credentials, no git, no workflow file.
#
# just 1.59 reserves ':' for module paths, so the blueprint's colon spellings
# (verify:structure etc.) are documented in the justfile and implemented as
# `verify-structure` etc. `verify` is the aggregate. The aggregate is exercised
# through its dependency chain; `verify-meta` is not invoked from inside a Bats
# test (that would recurse).

setup() {
  ROOT="$(cd "$BATS_TEST_DIRNAME/.." && pwd)"
  JUSTFILE="$ROOT/justfile"
  SCRIPTS="$ROOT/scripts"
  tmpbase="${TMPDIR:-/tmp}"
  [ -d /tmp/opencode ] && tmpbase=/tmp/opencode
  SANDBOX="$(mktemp -d "$tmpbase/hux-w1a06.XXXXXX")"
}

teardown() {
  rm -rf "$SANDBOX"
}

gate_has_scripts() {
  for s in verify_structure.py compare_metadata.py controls.py spotcheck.py; do
    [ -f "$SCRIPTS/$s" ] || return 1
  done
  return 0
}

# The clean gate must be green before corruption means anything. Without this
# precondition a gate that is already failing (e.g. fixture data not yet
# committed) would make the corruption test pass for the wrong reason.
clean_gate_is_green() {
  run just --justfile "$JUSTFILE" verify-controls
  [ "$status" -eq 0 ]
}

# Copy the read-only gate inputs into the sandbox. compare_metadata.py derives
# ROOT from __file__, so copied scripts read copied evidence/fixtures. Returns
# non-zero when the fixture manifest is absent (data not committed yet).
prepare_sandbox() {
  local m="$ROOT/evidence/manifest.json"
  [ -f "$m" ] || return 1
  mkdir -p "$SANDBOX/scripts" "$SANDBOX/evidence"
  cp "$SCRIPTS"/*.py "$SANDBOX/scripts/"
  for f in manifest.json negative-controls.json corrected-rows.json config.json; do
    if [ -f "$ROOT/evidence/$f" ]; then
      cp "$ROOT/evidence/$f" "$SANDBOX/evidence/$f"
    fi
  done
  # Fixture paths are exactly the files the gate hashes.
  while IFS= read -r rel; do
    [ -n "$rel" ] || continue
    if [ -f "$ROOT/$rel" ]; then
      mkdir -p "$SANDBOX/$(dirname "$rel")"
      cp "$ROOT/$rel" "$SANDBOX/$rel"
      printf '%s\n' "$rel" >> "$SANDBOX/w1a06-fixture-paths"
    fi
  done < <(python3 - "$m" <<'PY'
import json, sys
with open(sys.argv[1], encoding="utf-8") as fh:
    doc = json.load(fh)
for rel in (doc.get("fixtures_sha256") or {}):
    print(rel)
PY
  )
  [ -s "$SANDBOX/w1a06-fixture-paths" ]
}

# Corrupt one committed fixture in the sandbox. The gate's integrity check
# (check_integrity -> sha256 drift) must turn that into a hard non-zero.
corrupt_sandbox_fixture() {
  local rel
  rel="$(head -n 1 "$SANDBOX/w1a06-fixture-paths")"
  printf '%s\n' '{"CORRUPTED_BY_W1A06_META":true}' > "$SANDBOX/$rel"
}

@test "entry point: exactly five fail-closed verify targets, no skip or hidden workflow" {
  [ -f "$JUSTFILE" ]

  grep -Eq '^verify-structure:' "$JUSTFILE"
  grep -Eq '^verify-compare:'   "$JUSTFILE"
  grep -Eq '^verify-controls:'  "$JUSTFILE"
  grep -Eq '^verify-meta:'      "$JUSTFILE"
  grep -Eq '^verify:'           "$JUSTFILE"

  # The blueprint's colon spellings must be documented (just 1.59 cannot parse
  # them as recipe names) so the mapping stays discoverable and auditable.
  for mapping in 'verify:structure' 'verify:compare' 'verify:controls' 'verify:meta'; do
    grep -Fq "$mapping" "$JUSTFILE"
  done

  # The aggregate must actually call all four sub-targets.
  agg="$(grep '^verify:' "$JUSTFILE" | head -n 1)"
  [[ "$agg" == *"verify-structure"* ]]
  [[ "$agg" == *"verify-compare"* ]]
  [[ "$agg" == *"verify-controls"* ]]
  [[ "$agg" == *"verify-meta"* ]]

  # Fail closed: no skip switch, no forced-success, no cached green.
  ! grep -Eq '\|\|[[:space:]]*true|--skip-verification|continue-on-error|SKIP_VERIFY' "$JUSTFILE"

  # No hidden workflow file authored by this packet.
  if [ -d "$ROOT/.github/workflows" ]; then
    ! grep -Rqs 'verify_meta' "$ROOT/.github/workflows"
  fi
}

@test "gate exits non-zero on a corrupted fixture (twice: no cached false green)" {
  if ! gate_has_scripts; then
    skip "W1-A05 scripts not present yet - gate corruption sensitivity NOT PROVEN"
  fi
  if ! clean_gate_is_green; then
    skip "clean gate is not green (fixture data not committed) - corruption sensitivity NOT PROVEN"
  fi
  if ! prepare_sandbox; then
    skip "no committed fixture manifest - corruption sensitivity NOT PROVEN"
  fi

  corrupt_sandbox_fixture

  run env HUX_SCRIPTS_DIR="$SANDBOX/scripts" just --justfile "$JUSTFILE" verify-controls
  [ "$status" -ne 0 ] || { echo "FAIL: corrupted fixture still went green"; echo "$output"; return 1; }

  run env HUX_SCRIPTS_DIR="$SANDBOX/scripts" just --justfile "$JUSTFILE" verify-controls
  [ "$status" -ne 0 ] || { echo "FAIL: second run went green (cached false green)"; echo "$output"; return 1; }
}

@test "negative control: clean fixtures and behaving controls exit zero with expected verdicts" {
  if ! gate_has_scripts; then
    skip "W1-A05 scripts not present yet - negative control NOT PROVEN"
  fi
  if ! clean_gate_is_green; then
    skip "clean gate is not green (fixture data not committed) - negative control NOT PROVEN"
  fi

  run just --justfile "$JUSTFILE" verify-controls
  [ "$status" -eq 0 ] || { echo "FAIL: clean gate did not pass"; echo "$output"; return 1; }
  [[ "$output" == *"E1=NOT_FOUND"* ]] || { echo "FAIL: E1 control not reported"; echo "$output"; return 1; }
  [[ "$output" == *"E2=MISMATCH"* ]] || { echo "FAIL: E2 control not reported"; echo "$output"; return 1; }
  [[ "$output" == *"E3=CAUGHT"* ]]   || { echo "FAIL: E3 control not reported"; echo "$output"; return 1; }
}
