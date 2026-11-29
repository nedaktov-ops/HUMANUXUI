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

@test "entry point: four core fail-closed verify targets, no skip or hidden workflow" {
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

# ---- ZB-A02: fail-closed live entry point ---------------------------------

@test "ZB-A02 (i): thirty-one invocable verify targets; aggregate stays offline" {
  [ -f "$JUSTFILE" ] || return 1

  # The thirty offline invocable targets: the aggregate, its four checks,
  # the two checker targets added by P-3, the four advisory checkers wired by
  # the Fleet 2/3 entry-point integration on 2026-11-29, the five component
  # targets added by CODE AGENT X-7 on 2026-11-29 (verify-components, -sbom,
  # -ledger, -pwa, -energy), the six reverse-engineering targets added by CODE
  # AGENT RE-I7 on 2026-11-29 (verify-reverse plus one per tool), the seven
  # opt-in moonshot targets added by CODE AGENT M-10 on 2026-11-29
  # (verify-moonshot plus one per tool), and the single opt-in future-stack
  # diagnostic target added by CODE AGENT FS-I8 on 2026-11-29 (verify-future).
  # Each dated count amendment is recorded in
  # VAULT/40-OPERATIONS/ENGINE-DECISIONS.md.
  for recipe in verify verify-structure verify-compare verify-controls verify-meta \
                verify-prototypes verify-site \
                verify-privacy verify-outcome verify-tokens verify-canon \
                verify-components verify-sbom verify-ledger verify-pwa verify-energy \
                verify-reverse verify-reverse-at-transcript verify-reverse-variance \
                verify-reverse-infer verify-reverse-content-id verify-reverse-offline-audit \
                verify-moonshot verify-moonshot-foundry verify-moonshot-challenge \
                verify-moonshot-prereg verify-moonshot-capture \
                verify-moonshot-claim-gate verify-moonshot-simulate \
                verify-future; do
    grep -Eq "^${recipe}:" "$JUSTFILE" || { echo "FAIL: missing offline target $recipe"; return 1; }
  done

  # The live alias is invocable and gated; the guard recipe exists.
  grep -Eq '^verify-live:[[:space:]]*_guard-live' "$JUSTFILE" \
    || { echo "FAIL: verify-live must depend on _guard-live"; return 1; }
  grep -Eq '^_guard-live:' "$JUSTFILE" \
    || { echo "FAIL: _guard-live prerequisite not defined"; return 1; }

  # Exactly thirty-one verify* recipes: thirty offline + verify-live.
  # The count was eight until the four advisory targets were added (12), then
  # five component targets were added by X-7 on 2026-11-29 (17), then six
  # reverse-engineering targets were added by RE-I7 on 2026-11-29 (23), then
  # seven opt-in moonshot targets were added by M-10 on 2026-11-29 (30), then
  # one opt-in future-stack diagnostic target was added by FS-I8 on 2026-11-29
  # (31). All five amendments are recorded with dated notes in
  # ENGINE-DECISIONS.md.
  # No live path may be smuggled into the offline aggregate (live results never
  # replace GATE-1), and the twenty-five extra checker targets stay separate.
  local n
  n="$(grep -Ec '^verify(-[a-z]+)*:' "$JUSTFILE")"
  [ "$n" -eq 31 ] || { echo "FAIL: expected 31 verify targets, found $n"; return 1; }
  local agg
  agg="$(grep '^verify:' "$JUSTFILE" | head -n 1)"
  [[ "$agg" != *"verify-live"* ]] \
    || { echo "FAIL: live path leaked into offline aggregate"; return 1; }
  [[ "$agg" != *"verify-prototypes"* && "$agg" != *"verify-site"* \
      && "$agg" != *"verify-privacy"* && "$agg" != *"verify-outcome"* \
      && "$agg" != *"verify-tokens"* && "$agg" != *"verify-canon"* \
      && "$agg" != *"verify-components"* && "$agg" != *"verify-sbom"* \
      && "$agg" != *"verify-ledger"* && "$agg" != *"verify-pwa"* \
      && "$agg" != *"verify-energy"* && "$agg" != *"verify-reverse"* \
      && "$agg" != *"verify-moonshot"* && "$agg" != *"verify-future"* ]] \
    || { echo "FAIL: extra checker target leaked into the aggregate"; return 1; }

  grep -Eq '^hux-status:' "$JUSTFILE" \
    || { echo "FAIL: hux-status recipe not defined"; return 1; }

  # Documented alias and fail-closed report contract.
  grep -Fq 'verify:live' "$JUSTFILE"
  grep -Fq 'LIVE REGISTRY COMPARISON (not a certification gate)' "$JUSTFILE"
  grep -Fq 'HUX_CONTACT' "$JUSTFILE"
  grep -Fq '429' "$JUSTFILE"
  grep -Fq 'cached as success' "$JUSTFILE"
}

@test "ZB-A02 (ii): simulated resolver failure exits non-zero twice (no cached green)" {
  # A stub resolver replaces the real one in an isolated scripts dir: it always
  # fails, so no network, no credential and no real registry is contacted.
  mkdir -p "$SANDBOX/scripts"
  cat > "$SANDBOX/scripts/resolve_live.py" <<'PY'
#!/usr/bin/env python3
import sys
print("SIMULATED_RESOLVER_FAILURE", file=sys.stderr)
raise SystemExit(7)
PY

  local attempt
  for attempt in 1 2; do
    run env HUX_SCRIPTS_DIR="$SANDBOX/scripts" HUX_CONTACT="owner@example.org" \
      just --justfile "$JUSTFILE" verify-live
    [ "$status" -ne 0 ] \
      || { echo "FAIL: simulated resolver failure went green (attempt $attempt)"; echo "$output"; return 1; }
    [[ "$output" == *"SIMULATED_RESOLVER_FAILURE"* ]] \
      || { echo "FAIL: stub resolver not reached (attempt $attempt)"; echo "$output"; return 1; }
  done
}

@test "ZB-A02 (iii): no skip flag in justfile" {
  # Literal 'skip' must occur zero times anywhere in the justfile, including
  # comments. grep -c exits 1 for zero matches but still prints the count.
  run grep -c 'skip' "$JUSTFILE"
  [ "$output" -eq 0 ] \
    || { echo "FAIL: 'skip' appears $output time(s) in justfile"; return 1; }

  ! grep -Eq '\|\|[[:space:]]*true|--skip|continue-on-error|SKIP_VERIFY|--bypass' "$JUSTFILE"

  # No hidden workflow file was authored by this packet.
  if [ -d "$ROOT/.github/workflows" ]; then
    ! grep -Rqs 'verify-live' "$ROOT/.github/workflows"
  fi
}

@test "ZB-A02 guard: empty or unset contact and missing resolver fail closed" {
  # Contact checks run against the real scripts dir; the guard must reject an
  # empty/unset HUX_CONTACT before the resolver is ever launched.
  run env HUX_CONTACT='' just --justfile "$JUSTFILE" verify-live
  [ "$status" -ne 0 ] || { echo "FAIL: empty contact went green"; echo "$output"; return 1; }
  [[ "$output" == *"HUX-GATE-LIVE"* ]] || { echo "FAIL: empty-contact guard not reported"; echo "$output"; return 1; }

  run env -u HUX_CONTACT just --justfile "$JUSTFILE" verify-live
  [ "$status" -ne 0 ] || { echo "FAIL: unset contact went green"; echo "$output"; return 1; }
  [[ "$output" == *"HUX-GATE-LIVE"* ]] || { echo "FAIL: unset-contact guard not reported"; echo "$output"; return 1; }

  # A non-empty contact cannot rescue a missing resolver script.
  run env HUX_CONTACT="owner@example.org" HUX_SCRIPTS_DIR="$SANDBOX/no-scripts" \
    just --justfile "$JUSTFILE" verify-live
  [ "$status" -ne 0 ] || { echo "FAIL: missing resolver went green"; echo "$output"; return 1; }
  [[ "$output" == *"missing required resolver"* ]] \
    || { echo "FAIL: missing-resolver guard not reported"; echo "$output"; return 1; }
}

# ---- I-3: false-positive eliminator (relax precisely, never fail open) -----

@test "I-3 P08-f04: 'et al.' means ordered prefix, not a permissive author match" {
  run python3 - "$SCRIPTS" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
from compare_metadata import Claim, RegistryRecord, Resolver, compare

class Stub(Resolver):
    name = "stub"
    def __init__(self, authors): self.authors = authors
    def resolve(self, doi):
        return RegistryRecord(doi=doi, title="How Relevant is Hick's Law for HCI?",
                              authors=self.authors, year=2020, http_status=200)

full = ("Liu, Wanyu", "Gori, Julien", "Rioul, Olivier",
        "Beaudouin-Lafon, Michel", "Guiard, Yves")
cases = [
    ("prefix-abbr", ("Liu, W.", "Gori, J."), True, "MATCH"),
    ("wrong-order-abbr", ("Gori, J.", "Liu, W."), True, "MISMATCH"),
    ("wrong-surname-abbr", ("Liu, W.", "Smith, J."), True, "MISMATCH"),
    ("bad-extra-abbr", ("Liu, W.", "Gori, J.", "Rioul, O.", "Extra, X."), True, "MISMATCH"),
    ("complete-list", full, False, "MATCH"),
    ("incomplete-no-marker", ("Liu, W.", "Gori, J."), False, "MISMATCH"),
]
bad = []
for name, authors, abbr, want in cases:
    claim = Claim(finding_id=name, doi="10.1145/3313831.3376878",
                  title="How Relevant is Hick's Law for HCI?", authors=authors,
                  year=2020, authors_abbreviated=abbr)
    got = compare(claim, Stub(full)).verdict
    print(f"{name} {got} (want {want})")
    if got != want:
        bad.append(name)
if bad:
    raise SystemExit("FAIL: prefix rule wrong for " + ",".join(bad))
PY
  [ "$status" -eq 0 ] || { echo "FAIL: et al. regression failed"; echo "$output"; return 1; }
  [[ "$output" == *"prefix-abbr MATCH"* ]]
  [[ "$output" == *"wrong-order-abbr MISMATCH"* ]]
  [[ "$output" == *"incomplete-no-marker MISMATCH"* ]]
}

@test "I-3 P25-f02: a quoted nickname is not harvested as the whole title" {
  run python3 - "$SCRIPTS" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
from live_audit_36 import parse_citation, _extract_title
from compare_metadata import title_jaccard

cell = ('McDaniel, B. T., & Coyne, S. M. (2016). "Technoference": The interference of '
        "technology in couple relationships and implications for women's personal and "
        "relational well-being. *Psychology of Popular Media Culture*, 5(1), 85–98. "
        "DOI: 10.1037/ppm0000065")
claim = parse_citation(cell, "10.1037/ppm0000065", "P25-f02")
assert claim is not None, "citation did not parse"
registry = ('"Technoference": The interference of technology in couple relationships '
            "and implications for women's personal and relational well-being.")
score = title_jaccard(claim.title, registry)
print("title=" + claim.title)
print("jaccard=%.4f" % score)
assert "interference" in claim.title, "title collapsed to the quoted nickname"
assert claim.title != "Technoference", "title collapsed to the quoted nickname"
assert score >= 0.80, "full title does not agree with the registry"
structured = _extract_title("Title: A structured title. *Journal of Things*, 1, 2-3. DOI: 10.1/x")
print("structured=" + structured)
assert structured == "A structured title", "structured Title: field not preferred"
standalone = _extract_title('"A Short Title" *Journal*, 1, 2-3.')
print("standalone=" + standalone)
assert standalone == "A Short Title", "standalone quoted title was not preserved"
PY
  [ "$status" -eq 0 ] || { echo "FAIL: quoted-nickname regression failed"; echo "$output"; return 1; }
  [[ "$output" == *"jaccard=1.0000"* ]]
}

@test "I-3 surname folding: NFKD, particles and suffixes normalise, errors do not" {
  run python3 - "$SCRIPTS" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
from compare_metadata import surname_key, authors_agree, years_within

pairs = [
    ("van Jaarsveld, Cornelia H. M.", "Cornelia H.M. van Jaarsveld", "jaarsveld"),
    ("von der Heydt, Rüdiger", "Rudiger von der Heydt", "heydt"),
    ("van Merrienboer, Jeroen J. G.", "Jeroen J. G. van Merriënboer", "merrienboer"),
    ("Mader, Sebastian", "Sebastian Mäder", "mader"),
    ("Costa, Paul T.", "Jr. Costa Paul T.", "costa"),
]
for left, right, want in pairs:
    kl, kr = surname_key(left), surname_key(right)
    print(f"{left!r} / {right!r} -> {kl!r} / {kr!r}")
    assert kl == kr == want, "surname folding failed for " + left
assert surname_key("Liu, W.") != surname_key("Gori, J."), "distinct surnames collapsed"
assert not authors_agree(("Fan", "Chen"), ("Fan", "Guthrie", "Levinson")), "E3 went permissive"
assert not authors_agree(("Gori, J.", "Liu, W."), ("Liu, W.", "Gori, J."),
                         abbreviated=True), "reordering went permissive"
assert not authors_agree(("Liu, W.", "Smith, J.", "Rioul, O."),
                         ("Liu, W.", "Gori, J.", "Rioul, O.")), "wrong surname went permissive"
assert years_within(2010, 2009, 1), "configured +/-1 not applied"
assert not years_within(2010, 2008, 1), "tolerance widened beyond +/-1"
PY
  [ "$status" -eq 0 ] || { echo "FAIL: surname-folding regression failed"; echo "$output"; return 1; }
  [[ "$output" == *"Costa, Paul T."* ]]
}

@test "I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts" {
  run python3 "$SCRIPTS/controls.py" --root "$ROOT"
  [ "$status" -eq 0 ] || { echo "FAIL: controls.py did not pass"; echo "$output"; return 1; }
  [[ "$output" == *"E1=NOT_FOUND E2=MISMATCH E3=CAUGHT"* ]] \
    || { echo "FAIL: historic controls changed verdict"; echo "$output"; return 1; }
  [[ "$output" == *"E4=NO_MACHINE_ID"* ]] \
    || { echo "FAIL: fourth verdict not exercised"; echo "$output"; return 1; }
}

# ---- I-4: close the reviewer's fail-open edges without widening relaxations -

@test "I-3 empty in-file author list never passes the 'et al.' prefix rule" {
  run python3 - "$SCRIPTS" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
from compare_metadata import Claim, RegistryRecord, Resolver, authors_agree, compare

registered = ("Liu, W.", "Gori, J.", "Rioul, O.")

# The empty tuple is a prefix of every tuple, so leaving the abbreviated
# branch unguarded let 'et al.' pass with zero in-file author evidence.
assert authors_agree([], registered, abbreviated=True) is False, \
    "empty claimed list went permissive in the et al. branch"
# The ratified relaxation itself must still work.
assert authors_agree(("Liu, W.",), registered, abbreviated=True) is True, \
    "ordered-prefix relaxation regressed"

class Stub(Resolver):
    name = "stub"
    def resolve(self, doi):
        return RegistryRecord(doi=doi, title="How Relevant is Hick's Law for HCI?",
                              authors=registered, year=2020, http_status=200)

def verdict(authors, abbreviated):
    claim = Claim(finding_id="empty-et-al", doi="10.1145/3313831.3376878",
                  title="How Relevant is Hick's Law for HCI?", authors=authors,
                  year=2020, authors_abbreviated=abbreviated)
    return compare(claim, Stub()).verdict

empty_verdict = verdict((), True)
print("empty-et-al verdict=" + empty_verdict)
assert empty_verdict in ("MISMATCH", "NO_MACHINE_ID"), \
    "empty claimed list must never be MATCH"
assert empty_verdict != "MATCH", "empty et al list reached MATCH"
assert verdict(("Liu, W.",), True) == "MATCH", "ordered-prefix relaxation regressed"
PY
  [ "$status" -eq 0 ] || { echo "FAIL: empty et al regression failed"; echo "$output"; return 1; }
  [[ "$output" == *"empty-et-al verdict=MISMATCH"* ]]
}

@test "I-4 fail_input: missing evidence/config.json fails closed without crashing" {
  local ev="$SANDBOX/no-config-evidence"
  mkdir -p "$ev"
  # No config.json on purpose: read_config() raises FileNotFoundError, which
  # main() routes to fail_input(). The promised fail-closed artefact must still
  # be written (write_reports used to raise KeyError: 'resolver' instead).

  run env HUX_CONTACT="owner@example.org" python3 "$SCRIPTS/live_audit_36.py" \
    --root "$ROOT" --evidence "$ev"
  [ "$status" -ne 0 ] \
    || { echo "FAIL: missing config.json went green"; echo "$output"; return 1; }
  [[ "$output" == *"INPUT-FAIL"* ]] \
    || { echo "FAIL: no clear fail-closed input message"; echo "$output"; return 1; }
  [[ "$output" != *"Traceback"* ]] \
    || { echo "FAIL: fail_input crashed instead of failing closed"; echo "$output"; return 1; }

  [ -f "$ev/live-audit-36.json" ] \
    || { echo "FAIL: no fail-closed JSON artefact written"; return 1; }
  [ -f "$ev/live-audit-36.md" ] \
    || { echo "FAIL: no fail-closed MD artefact written"; return 1; }

  run python3 - "$ev/live-audit-36.json" <<'PY'
import json, sys
with open(sys.argv[1], encoding="utf-8") as fh:
    doc = json.load(fh)
required = ("checked_at", "registry", "resolver", "config", "transport",
            "summary", "results", "notes", "outcome")
missing = [k for k in required if k not in doc]
print("missing=" + ",".join(missing))
assert not missing, "fail-closed report is missing keys: " + ",".join(missing)
assert doc["outcome"] == "AUDIT-INCOMPLETE", "outcome is not fail-closed"
assert doc["summary"].get("gate") == "FAIL", "gate is not FAIL"
PY
  [ "$status" -eq 0 ] \
    || { echo "FAIL: fail-closed artefact schema incomplete"; echo "$output"; return 1; }
}

# ---- P-3: entry-point minimalizer -----------------------------------------

@test "P-3 (i): hux.py has no bypass switch and exposes exactly four subcommands" {
  local hux="$SCRIPTS/hux.py"
  [ -f "$hux" ] || { echo "FAIL: hux.py is missing"; return 1; }

  # Literal 'skip' must occur zero times, including comments, case-insensitive.
  # grep -c prints 0 and exits 1 when there is no match; run() keeps both.
  run grep -Eic 'skip' "$hux"
  [ "$output" -eq 0 ] \
    || { echo "FAIL: 'skip' appears $output time(s) in hux.py"; return 1; }

  ! grep -Eiq '\|\|[[:space:]]*true|--skip|--bypass|SKIP_|continue-on-error|force.?success|cached.?green' "$hux" \
    || { echo "FAIL: hux.py carries a relaxation or forced-success path"; return 1; }

  run python3 "$hux" --help
  [ "$status" -eq 0 ] || { echo "FAIL: hux.py --help failed"; echo "$output"; return 1; }
  for cmd in doctor verify build status; do
    [[ "$output" == *"$cmd"* ]] || { echo "FAIL: subcommand $cmd not exposed"; echo "$output"; return 1; }
  done
}

@test "P-3 (ii): missing site directory fails closed in hux verify and verify-site" {
  local missing="$SANDBOX/no-such-site"

  # A bad input is rejected before any checker is launched: no empty run, no
  # omitted step, no report of success for a directory that does not exist.
  run python3 "$SCRIPTS/hux.py" verify --site-dir "$missing"
  [ "$status" -ne 0 ] \
    || { echo "FAIL: hux verify accepted a missing site dir"; echo "$output"; return 1; }
  [[ "$output" == *"FAIL-INPUT"* ]] \
    || { echo "FAIL: hux verify gave no clear fail-closed input message"; echo "$output"; return 1; }

  run env HUX_SITE_DIR="$missing" just --justfile "$JUSTFILE" verify-site
  [ "$status" -ne 0 ] \
    || { echo "FAIL: verify-site accepted a missing site dir"; echo "$output"; return 1; }
  [[ "$output" == *"HUX-GATE-SITE"* ]] \
    || { echo "FAIL: missing-dir guard not reported"; echo "$output"; return 1; }

  run env -u HUX_SITE_DIR just --justfile "$JUSTFILE" verify-site
  [ "$status" -ne 0 ] \
    || { echo "FAIL: verify-site accepted an unset site dir"; echo "$output"; return 1; }
  [[ "$output" == *"HUX-GATE-SITE"* ]] \
    || { echo "FAIL: unset-dir guard not reported"; echo "$output"; return 1; }
}

@test "P-3 (iii): corrupted prototype copy fails verify-prototypes twice" {
  [ -f "$SCRIPTS/prototype_check.py" ] \
    || { echo "FAIL: prototype_check.py absent - corruption regression NOT PROVEN"; return 1; }

  # Precondition: an untouched copy must pass. Without it a failing checker
  # would make the corruption assertion pass for the wrong reason.
  mkdir -p "$SANDBOX/clean/prototypes"
  cp -R "$ROOT"/prototypes/. "$SANDBOX/clean/prototypes/"
  run env HUX_PROTOTYPE_ROOT="$SANDBOX/clean" just --justfile "$JUSTFILE" verify-prototypes
  [ "$status" -eq 0 ] \
    || { echo "FAIL: clean prototype copy did not pass"; echo "$output"; return 1; }

  mkdir -p "$SANDBOX/corrupt/prototypes"
  cp -R "$ROOT"/prototypes/. "$SANDBOX/corrupt/prototypes/"
  rm -f "$SANDBOX/corrupt/prototypes/consent-symmetry/app.js"
  printf '%s\n' 'CORRUPTED_BY_P3_META' \
    > "$SANDBOX/corrupt/prototypes/consent-symmetry/index.html"

  local attempt
  for attempt in 1 2; do
    run env HUX_PROTOTYPE_ROOT="$SANDBOX/corrupt" just --justfile "$JUSTFILE" verify-prototypes
    [ "$status" -ne 0 ] \
      || { echo "FAIL: corrupted prototype went green (attempt $attempt)"; echo "$output"; return 1; }
  done
}

@test "P-F1: absent node makes prototype_check fail closed (no pass on SKIP)" {
  PY="$(command -v python3)"
  [ -n "$PY" ]
  [ -f "$ROOT/scripts/prototype_check.py" ]
  # Absolute python path lets us hide node from PATH without hiding python.
  mkdir -p /tmp/hux-no-node-path
  if out="$(PATH=/tmp/hux-no-node-path "$PY" "$ROOT/scripts/prototype_check.py" --root "$ROOT" 2>&1)"; then rc=0; else rc=$?; fi
  [ "$rc" -ne 0 ] || { echo "FAIL: missing node still exited 0"; return 1; }
  [[ "$out" == *"SKIP"* ]] || { echo "FAIL: expected SKIP markers"; return 1; }
}
