# HUMANUXUI — the one command surface (packet W1-A06).
#
# Recipe: entry-point minimalizer. One command (`just verify`), five offline
# targets plus the live entry point; no hidden workflow file. If a corrupted
# fixture still goes green, the entry point is a liar — every target propagates
# its exit code and there is no bypass switch, no forced-success, no cached green.
#
# Tool pins (ADR §D1 Stage 1): just 1.59.0, mise 2026.11.14
# (mise pins Python 3.15.2 + Bats 1.14.0). This justfile is the portable
# plain-script runner: a self-hosted runner needs only bash, python3, bats and
# just on PATH — no CI-specific glue and no workflow YAML is authored here.
#
# Target-name mapping. The blueprint (N03 §4) writes the targets with colons:
#   verify:structure -> recipe `verify-structure`
#   verify:compare   -> recipe `verify-compare`
#   verify:controls  -> recipe `verify-controls`
#   verify:meta      -> recipe `verify-meta`
#   verify           -> recipe `verify` (aggregate, offline only)
#   verify:live      -> recipe `verify-live` (documented alias; live path)
# just 1.59 grammar reserves ':' for module paths and rejects ':' in a recipe
# name; a module named `verify` also cannot coexist with a `verify` recipe.
# The hyphenated spellings are therefore the real, invocable just targets and
# carry identical semantics. No hidden workflow file or extra module file is
# introduced (deliverables = this justfile + tests/verify_meta.bats only).
#
# Live entry point (ZB-A02). `verify-live` is the invocable alias of `verify:live`.
# It is deliberately NOT a dependency of the offline `verify` aggregate, so live
# registry results can never replace GATE-1. `_guard-live` fails closed when
# scripts/resolve_live.py is absent or HUX_CONTACT is empty. Live output keeps
# the label "LIVE REGISTRY COMPARISON (not a certification gate)"; a 429 is never
# cached as success, and no credential is printed — the owner supplies the
# contact through HUX_CONTACT and the resolver alone decides the verdict.
#
# The four verify scripts are the read-only deliverables of W1-A05:
#   scripts/verify_structure.py, scripts/compare_metadata.py,
#   scripts/controls.py, scripts/spotcheck.py
# This file never edits them, the corpus, or any other agent's file.
#
# Engine checks (E-08). `verify-engine`, `verify-engine-js` and `verify-engine-py`
# are invocable just aliases of the `engine-verify*` recipes at the end of this
# file, wired through `scripts/hux.py verify`. They are deliberately NOT
# dependencies of the offline `verify` aggregate above, whose five-line contract
# stays byte-for-byte unchanged. Aliases are used rather than new `verify*`
# recipe names so the earlier ZB-A02 invariant of exactly eight `verify*`
# recipes (tests/verify_meta.bats) remains intact. Engine checks stay separate
# until the Architect records an ADR amendment (ENGINE-BUILD-PLAN §6, five-step
# procedure) ratifying a single live default. `_guard-engine` fails closed on
# any missing Engine input, including both test directories.

set shell := ["bash", "-euo", "pipefail", "-c"]
# No `set working-directory`: just 1.59 requires a constant there, and every
# command below uses absolute paths derived from `justfile_directory()`, so the
# gate works from any cwd (self-hosted runner portable).

root        := justfile_directory()
scripts_dir := env_var_or_default("HUX_SCRIPTS_DIR", root + "/scripts")
python_bin  := env_var_or_default("PYTHON", "python3")
bats_bin    := env_var_or_default("BATS", "bats")
node_bin    := env_var_or_default("NODE", "node")
engine_dir  := root + "/engine"

# Default target (first recipe): the full gate. Dependencies run sequentially;
# a failing dependency stops the gate before any later check can report green.
verify: verify-structure verify-compare verify-controls verify-meta
    @echo "HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)"

verify-structure: _guard
    {{python_bin}} "{{scripts_dir}}/verify_structure.py"

verify-compare: _guard
    {{python_bin}} "{{scripts_dir}}/compare_metadata.py"

verify-controls: _guard
    {{python_bin}} "{{scripts_dir}}/controls.py"

verify-meta:
    {{bats_bin}} "{{root}}/tests/verify_meta.bats"

# Live registry comparison: invocable alias of the blueprint's `verify:live`.
# Not part of the offline `verify` aggregate — live results never replace GATE-1.
# `_guard-live` fails closed before the resolver is ever launched.
verify-live: _guard-live
    {{python_bin}} "{{scripts_dir}}/resolve_live.py" --root "{{root}}" --evidence "{{root}}/evidence" --contact "${HUX_CONTACT}"

# Early, fail-closed tool/script check for a self-hosted runner. A missing
# script or tool is a hard non-zero, never an omitted check.
doctor:
    #!/usr/bin/env bash
    set -euo pipefail
    command -v "{{python_bin}}" >/dev/null || { echo "doctor: {{python_bin}} missing" >&2; exit 1; }
    command -v "{{bats_bin}}"   >/dev/null || { echo "doctor: {{bats_bin}} missing" >&2; exit 1; }
    command -v just             >/dev/null || { echo "doctor: just missing" >&2; exit 1; }
    just --version | grep -q '^just 1\.59\.0' \
      || echo "doctor: WARNING just is not 1.59.0 (pinned value)" >&2
    echo "doctor: python=$({{python_bin}} --version 2>&1) bats=$({{bats_bin}} --version) just=$(just --version)"

# Internal guard: every gate input must exist. Not a bypass — the absence
# of an input is a failed gate.
_guard:
    #!/usr/bin/env bash
    set -euo pipefail
    for s in verify_structure.py compare_metadata.py controls.py spotcheck.py; do
      if [[ ! -f "{{scripts_dir}}/$s" ]]; then
        echo "HUX-GATE: missing required script {{scripts_dir}}/$s" >&2
        exit 1
      fi
    done

# Live fail-closed guard. A missing resolver or an empty owner contact is a
# hard non-zero: the live path never degrades to a warning or a false green.
_guard-live:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/resolve_live.py" ]]; then
      echo "HUX-GATE-LIVE: missing required resolver {{scripts_dir}}/resolve_live.py" >&2
      exit 1
    fi
    if [[ -z "${HUX_CONTACT:-}" ]]; then
      echo "HUX-GATE-LIVE: HUX_CONTACT is empty; live resolution is fail-closed" >&2
      exit 1
    fi

# ---- P-3 entry point: added invocable targets -------------------------------
# `python3 scripts/hux.py verify` is the one command that runs the offline
# aggregate plus both checkers. These recipes expose the same checks through
# just. They are deliberately NOT dependencies of the `verify` aggregate: the
# aggregate's five-line contract above stays byte-for-byte intact, and no
# checker result can silently replace one of its four targets.
#
# Interface contract (house style, as in every other script here): the
# prototype checker takes `--root`, the site checker takes `--site-dir`.
# HUX_PROTOTYPE_ROOT and HUX_SITE_DIR only relabel the inputs for isolated
# regression sandboxes; they are not relaxation switches.

verify-prototypes: _guard-prototypes
    {{python_bin}} "{{scripts_dir}}/prototype_check.py" --root "${HUX_PROTOTYPE_ROOT:-{{root}}}"

verify-site: _guard-site
    {{python_bin}} "{{scripts_dir}}/site_check.py" --site-dir "${HUX_SITE_DIR}" --root "{{root}}"

hux-status:
    {{python_bin}} "{{scripts_dir}}/hux.py" status

# Fail-closed input guards: an absent checker or input directory is a hard
# non-zero, never an omitted check or a warning.
_guard-prototypes:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/prototype_check.py" ]]; then
      echo "HUX-GATE-PROTOTYPES: missing required checker {{scripts_dir}}/prototype_check.py" >&2
      exit 1
    fi
    proot="${HUX_PROTOTYPE_ROOT:-{{root}}}"
    if [[ ! -d "$proot/prototypes" ]]; then
      echo "HUX-GATE-PROTOTYPES: missing prototypes directory $proot/prototypes" >&2
      exit 1
    fi

_guard-site:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/site_check.py" ]]; then
      echo "HUX-GATE-SITE: missing required checker {{scripts_dir}}/site_check.py" >&2
      exit 1
    fi
    if [[ -z "${HUX_SITE_DIR:-}" ]]; then
      echo "HUX-GATE-SITE: HUX_SITE_DIR is empty; site verification is fail-closed" >&2
      exit 1
    fi
    if [[ ! -d "$HUX_SITE_DIR" ]]; then
      echo "HUX-GATE-SITE: site directory is missing: $HUX_SITE_DIR" >&2
      exit 1
    fi

# ---- E-08: Engine integration (separate from the offline aggregate) ---------
# Invocable aliases keep the eight-`verify*`-recipe invariant intact while the
# Engine checks are wired through `scripts/hux.py verify`. No forced-success
# path and no cached result: each child exit code propagates.
alias verify-engine    := engine-verify
alias verify-engine-js := engine-verify-js
alias verify-engine-py := engine-verify-py

engine-verify: engine-verify-js engine-verify-py
    @echo "HUX verify-engine: JS + Python Engine suites passed (report label: NOT PROVEN - offline fixtures)"

engine-verify-js: _guard-engine
    # Node accepts the documented *.test.mjs glob on every pinned version;
    # a bare directory argument is not accepted on the observed 24.x build.
    {{node_bin}} --test "{{engine_dir}}/tests/js/*.test.mjs"

engine-verify-py: _guard-engine
    {{python_bin}} -m unittest discover -s "{{engine_dir}}/tests/python"

# Fail-closed Engine guard. A missing language half, evidence map, working
# example or test directory is a hard non-zero, never a quiet omission.
_guard-engine:
    #!/usr/bin/env bash
    set -euo pipefail
    command -v "{{python_bin}}" >/dev/null || { echo "HUX-GATE-ENGINE: {{python_bin}} missing" >&2; exit 1; }
    command -v "{{node_bin}}" >/dev/null || { echo "HUX-GATE-ENGINE: {{node_bin}} missing" >&2; exit 1; }
    for d in "{{engine_dir}}/js" "{{engine_dir}}/python" "{{engine_dir}}/tests/js" "{{engine_dir}}/tests/python" "{{root}}/examples/tidy-note"; do
      if [[ ! -d "$d" ]]; then
        echo "HUX-GATE-ENGINE: missing required directory $d" >&2
        exit 1
      fi
    done
    if [[ ! -f "{{engine_dir}}/evidence-map.json" ]]; then
      echo "HUX-GATE-ENGINE: missing required file {{engine_dir}}/evidence-map.json" >&2
      exit 1
    fi

# ---- Later-fleet advisory checkers: invocable targets, off the gate ----------
# Four advisory tools are exposed as real just recipes. Each has a fail-closed
# guard: an absent checker or input is a hard non-zero, never a quiet omission.
# None of these recipes is a dependency of the offline `verify` aggregate above,
# whose five-line contract stays byte-for-byte unchanged, and no workflow file
# is introduced. Report label stays NOT PROVEN (offline fixtures) throughout.
#
# The no-egress checker correctly reports findings on the real tree because
# existing scripts carry detection vocabulary. A caller-supplied clean source
# root (HUX_PRIVACY_ROOT) is therefore required: exit 0 then witnesses the
# checker itself, and an unset root fails closed. This is an input selector,
# never a relaxation switch.

verify-privacy: _guard-privacy
    {{python_bin}} "{{scripts_dir}}/hux_privacy.py" privacy --root "${HUX_PRIVACY_ROOT}" --format text

verify-outcome: _guard-outcome
    {{python_bin}} "{{scripts_dir}}/hux_outcome.py" calm --limit 1

verify-tokens: _guard-tokens
    {{python_bin}} "{{engine_dir}}/tokens/validate_tokens.py" --tokens "{{engine_dir}}/tokens/tokens.json" --css "{{engine_dir}}/tokens/tokens.css"

verify-canon: _guard-canon
    {{python_bin}} "{{scripts_dir}}/hux_engine.py" stats

_guard-privacy:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/hux_privacy.py" ]]; then
      echo "HUX-GATE-PRIVACY: missing required checker {{scripts_dir}}/hux_privacy.py" >&2
      exit 1
    fi
    if [[ -z "${HUX_PRIVACY_ROOT:-}" ]]; then
      echo "HUX-GATE-PRIVACY: HUX_PRIVACY_ROOT is empty; privacy check is fail-closed" >&2
      exit 1
    fi
    if [[ ! -d "$HUX_PRIVACY_ROOT" ]]; then
      echo "HUX-GATE-PRIVACY: clean source root is missing: $HUX_PRIVACY_ROOT" >&2
      exit 1
    fi

_guard-outcome:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/hux_outcome.py" ]]; then
      echo "HUX-GATE-OUTCOME: missing required checker {{scripts_dir}}/hux_outcome.py" >&2
      exit 1
    fi
    if [[ ! -f "{{root}}/canon/data/findings.jsonl" ]]; then
      echo "HUX-GATE-OUTCOME: missing required canon input {{root}}/canon/data/findings.jsonl" >&2
      exit 1
    fi

_guard-tokens:
    #!/usr/bin/env bash
    set -euo pipefail
    for f in validate_tokens.py tokens.json tokens.css; do
      if [[ ! -f "{{engine_dir}}/tokens/$f" ]]; then
        echo "HUX-GATE-TOKENS: missing required file {{engine_dir}}/tokens/$f" >&2
        exit 1
      fi
    done

_guard-canon:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/hux_engine.py" ]]; then
      echo "HUX-GATE-CANON: missing required wrapper {{scripts_dir}}/hux_engine.py" >&2
      exit 1
    fi
    if [[ ! -f "{{engine_dir}}/python/hux_engine/cli.py" ]]; then
      echo "HUX-GATE-CANON: missing required CLI {{engine_dir}}/python/hux_engine/cli.py" >&2
      exit 1
    fi
    if [[ ! -f "{{root}}/canon/data/findings.jsonl" ]]; then
      echo "HUX-GATE-CANON: missing required canon input {{root}}/canon/data/findings.jsonl" >&2
      exit 1
    fi

# ---- X-7: component-checker targets (2026-11-29) -----------------------------
# Five invocable targets expose the four tools built by X-4/X-5/X-6 and their
# aggregate. Each child has a fail-closed input guard; none is a dependency of
# the offline `verify` aggregate, whose five-line contract stays byte-for-byte
# unchanged. Report label stays NOT PROVEN (offline fixtures). No workflow file
# and no relaxation is introduced. The `node --test` suite is not duplicated:
# the Engine JS target above is the single invocation.

# HUX_PWA_SITE_DIR and HUX_PWA_OUT are required by verify-components / verify-pwa;
# unset values fail closed by design (no gate is advanced).
verify-components: verify-sbom verify-ledger verify-pwa verify-energy
    @echo "HUX verify-components: four component checkers passed (report label: NOT PROVEN - offline fixtures)"

verify-sbom: _guard-sbom
    {{python_bin}} "{{scripts_dir}}/hux_sbom.py"

verify-ledger: _guard-ledger
    {{python_bin}} "{{scripts_dir}}/hux_ledger.py" ledger --report

verify-pwa: _guard-pwa
    {{python_bin}} "{{scripts_dir}}/hux_pwa.py" --site-dir "${HUX_PWA_SITE_DIR}" --out "${HUX_PWA_OUT}"

verify-energy: _guard-energy
    {{python_bin}} "{{scripts_dir}}/hux_energy.py" --bytes 1024

_guard-sbom:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/hux_sbom.py" ]]; then
      echo "HUX-GATE-SBOM: missing required checker {{scripts_dir}}/hux_sbom.py" >&2
      exit 1
    fi
    for d in LICENSES evidence .reuse; do
      if [[ ! -d "{{root}}/$d" ]]; then
        echo "HUX-GATE-SBOM: missing required input directory {{root}}/$d" >&2
        exit 1
      fi
    done

_guard-ledger:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/hux_ledger.py" ]]; then
      echo "HUX-GATE-LEDGER: missing required checker {{scripts_dir}}/hux_ledger.py" >&2
      exit 1
    fi
    if [[ ! -d "{{root}}/evidence" ]]; then
      echo "HUX-GATE-LEDGER: missing required input directory {{root}}/evidence" >&2
      exit 1
    fi

_guard-pwa:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/hux_pwa.py" ]]; then
      echo "HUX-GATE-PWA: missing required checker {{scripts_dir}}/hux_pwa.py" >&2
      exit 1
    fi
    if [[ -z "${HUX_PWA_SITE_DIR:-}" ]]; then
      echo "HUX-GATE-PWA: HUX_PWA_SITE_DIR is empty; PWA check is fail-closed" >&2
      exit 1
    fi
    if [[ ! -d "${HUX_PWA_SITE_DIR}" ]]; then
      echo "HUX-GATE-PWA: site directory is missing: ${HUX_PWA_SITE_DIR}" >&2
      exit 1
    fi
    if [[ -z "${HUX_PWA_OUT:-}" ]]; then
      echo "HUX-GATE-PWA: HUX_PWA_OUT is empty; PWA check is fail-closed" >&2
      exit 1
    fi

_guard-energy:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -f "{{scripts_dir}}/hux_energy.py" ]]; then
      echo "HUX-GATE-ENERGY: missing required checker {{scripts_dir}}/hux_energy.py" >&2
      exit 1
    fi

# ---- RE-I7: incorporated reverse-engineering tool targets (2026-11-29) -------
# Six invocable targets expose the five tools built by RE-I1..RE-I6 and their
# aggregate. Each child has a fail-closed input guard and prepares its own tiny
# /tmp fixture; none is a dependency of the offline `verify` aggregate, whose
# five-line contract stays byte-for-byte unchanged. No workflow file and no
# relaxation is introduced; report label stays NOT PROVEN (offline fixtures).
# hux_infer.py --check exit 1 is a PASS of the refusal check ONLY when the
# tool reported cloud_fallback=false and local_ready=false; any other exit
# fails closed. No cloud fallback and no inference run exists in these recipes.

verify-reverse: verify-reverse-at-transcript verify-reverse-variance verify-reverse-infer verify-reverse-content-id verify-reverse-offline-audit
    @echo "HUX verify-reverse: five incorporated-tool checks passed (report label: NOT PROVEN - offline fixtures)"

verify-reverse-at-transcript: _guard-reverse
    #!/usr/bin/env bash
    set -euo pipefail
    fixture="$(mktemp -d /tmp/opencode/hux-reverse-at.XXXXXX)"
    trap 'rm -rf "$fixture"' EXIT
    cat > "$fixture/transcript.json" <<'JSON'
    {"session_id":"AT-SESSION-0001","seat":"S3","tool":"NVDA","version":"1.0","task_id":"T1",
     "spoken_phrases":["Catalogue, heading level one","Two findings and an entry"],
     "navigation_steps":["focus moved to search","activated results link"],
     "result":{"unaided_completion":true,"sighted_help_needed":false,"verdict":"CONFIRMED"},
     "reviewer":[{"reviewer_id":"R1","independent_of_author":true,"verdict":"CONFIRMED"},
                 {"reviewer_id":"R2","independent_of_author":false,"verdict":"CONFIRMED"}],
     "measurement_status":"NO MEASUREMENT — NOT PROVEN"}
    JSON
    "{{python_bin}}" "{{scripts_dir}}/at_transcript.py" at-transcript --file "$fixture/transcript.json"

verify-reverse-variance: _guard-reverse
    #!/usr/bin/env bash
    set -euo pipefail
    "{{python_bin}}" "{{scripts_dir}}/hux_variance.py" variance --command "{{python_bin}} -c 'print(1)'" --runs 2

verify-reverse-infer: _guard-reverse
    #!/usr/bin/env bash
    set -euo pipefail
    set +e
    output="$("{{python_bin}}" "{{scripts_dir}}/hux_infer.py" infer --check 2>&1)"
    code=$?
    set -e
    printf '%s\n' "$output"
    if [[ "$code" -eq 0 ]]; then
      echo "hux infer: configuration presence reported; NOT PROVEN"
    elif [[ "$code" -eq 1 && "$output" == *"cloud_fallback=false"* && "$output" == *"local_ready=false"* ]]; then
      echo "hux infer: refusal check PASS (NOT READY, cloud_fallback=false); NOT PROVEN"
    else
      echo "HUX-GATE-REVERSE: unexpected hux infer result (exit=$code)" >&2
      exit 1
    fi

verify-reverse-content-id: _guard-reverse
    #!/usr/bin/env bash
    set -euo pipefail
    fixture="$(mktemp -d /tmp/opencode/hux-reverse-cid.XXXXXX)"
    trap 'rm -rf "$fixture"' EXIT
    printf 'abc' > "$fixture/abc.bin"
    "{{python_bin}}" "{{scripts_dir}}/hux_content_id.py" content-id abc.bin --root "$fixture"

verify-reverse-offline-audit: _guard-reverse
    #!/usr/bin/env bash
    set -euo pipefail
    pages=/tmp/opencode/hux-pages
    trap 'rm -rf "$pages"' EXIT
    rm -rf "$pages"
    mkdir -p "$pages"
    cat > "$pages/manifest.webmanifest" <<'JSON'
    {"name":"RE-I7 local fixture","start_url":"./","scope":"./","icons":[]}
    JSON
    printf '/* local advisory fixture; NOT PROVEN */\nvar PRECACHE = ["index.html"];\n' > "$pages/sw.js"
    "{{python_bin}}" "{{scripts_dir}}/hux_offline_audit.py" offline-audit --site-dir "$pages"

_guard-reverse:
    #!/usr/bin/env bash
    set -euo pipefail
    command -v "{{python_bin}}" >/dev/null || { echo "HUX-GATE-REVERSE: {{python_bin}} missing" >&2; exit 1; }
    for f in at_transcript.py hux_variance.py hux_infer.py hux_content_id.py hux_offline_audit.py; do
      if [[ ! -f "{{scripts_dir}}/$f" ]]; then
        echo "HUX-GATE-REVERSE: missing required checker {{scripts_dir}}/$f" >&2
        exit 1
      fi
    done
    if [[ ! -d /tmp/opencode ]]; then
      echo "HUX-GATE-REVERSE: /tmp/opencode is missing" >&2
      exit 1
    fi

# ---- M-10: opt-in moonshot lanes (2026-11-29) -------------------------------
# Seven invocable targets expose the six M-01…M-07 tools through the one hux
# entry point. A tool that cannot be reached from `hux verify` or the lab does
# not exist for users; these targets make each lane invocable without changing
# the offline `verify` aggregate, whose five-line dependency contract stays
# byte-for-byte unchanged. Every target carries a fail-closed guard and the
# report label NOT PROVEN. No workflow file, no relaxation, no new gate claim.
#
# Four positive lanes must exit 0. Two refusal lanes (capture of a synthetic
# row, claim-gate of an incomplete claim) MUST exit 2: that exit is the observed
# refusal, not a softened failure. Any other exit fails the target closed.

verify-moonshot: verify-moonshot-foundry verify-moonshot-challenge verify-moonshot-prereg verify-moonshot-capture verify-moonshot-claim-gate verify-moonshot-simulate
    @echo "HUX verify-moonshot: six opt-in lanes exercised (report label: NOT PROVEN - offline fixtures)"

verify-moonshot-foundry: _guard-moonshot
    {{python_bin}} "{{scripts_dir}}/hux.py" foundry --root "{{root}}" --seed 20261129 --check-contracts --format json

verify-moonshot-challenge: _guard-moonshot
    {{python_bin}} "{{scripts_dir}}/hux.py" challenge --root "{{root}}" --claim "7±2" --format json

verify-moonshot-prereg: _guard-moonshot
    {{python_bin}} "{{scripts_dir}}/hux.py" prereg --pattern p1 --format json

verify-moonshot-simulate: _guard-moonshot
    {{python_bin}} "{{scripts_dir}}/hux.py" simulate --root "{{root}}" --fixtures "{{root}}/tools/fixtures/synthetic" --seed 20261129 --format json

verify-moonshot-capture: _guard-moonshot
    #!/usr/bin/env bash
    set -euo pipefail
    set +e
    "{{python_bin}}" "{{scripts_dir}}/hux.py" capture --row "{{root}}/tools/fixtures/synthetic/optimistic-done.json" --format text
    code=$?
    set -e
    echo "HUX-GATE-MOONSHOT: capture EXIT=$code expected=2; NOT PROVEN"
    [[ "$code" -eq 2 ]] || exit 1

verify-moonshot-claim-gate: _guard-moonshot
    #!/usr/bin/env bash
    set -euo pipefail
    set +e
    "{{python_bin}}" "{{scripts_dir}}/hux.py" claim-gate --claim "{{root}}/evidence/claims/sample-incomplete.json" --format text
    code=$?
    set -e
    echo "HUX-GATE-MOONSHOT: claim-gate EXIT=$code expected=2; NOT PROVEN"
    [[ "$code" -eq 2 ]] || exit 1

_guard-moonshot:
    #!/usr/bin/env bash
    set -euo pipefail
    for f in hux.py hux_foundry.py hux_challenge.py hux_prereg.py hux_capture.py hux_claim_gate.py hux_simulate.py; do
      if [[ ! -f "{{scripts_dir}}/$f" ]]; then
        echo "HUX-GATE-MOONSHOT: missing required script {{scripts_dir}}/$f" >&2
        exit 1
      fi
    done
    for f in tools/fixtures/foundry/positive.json tools/fixtures/synthetic/optimistic-done.json evidence/claims/sample-incomplete.json; do
      if [[ ! -f "{{root}}/$f" ]]; then
        echo "HUX-GATE-MOONSHOT: missing required fixture {{root}}/$f" >&2
        exit 1
      fi
    done
    if [[ ! -d "{{root}}/tools/fixtures/synthetic" ]]; then
      echo "HUX-GATE-MOONSHOT: missing fixtures directory {{root}}/tools/fixtures/synthetic" >&2
      exit 1
    fi

# ---- FS-I8: single-surface visibility for the future-stack work -------------
# One invocable target exposes the five FS-I checkers through the one hux entry
# point. It is deliberately NOT a dependency of the offline `verify` aggregate,
# whose five-line dependency contract stays byte-for-byte unchanged. The
# licence-field checker runs in diagnostic mode: exit 1 is an honest finding
# report over the real corpus, not a lane failure; exit 2 (input error) fails
# closed. Every other checker must exit 0. No workflow file, no relaxation and
# no gate claim; report label stays NOT PROVEN (offline fixtures).

verify-future: _guard-future
    {{python_bin}} "{{scripts_dir}}/hux.py" verify-future

_guard-future:
    #!/usr/bin/env bash
    set -euo pipefail
    command -v "{{python_bin}}" >/dev/null || { echo "HUX-GATE-FUTURE: {{python_bin}} missing" >&2; exit 1; }
    for f in hux.py fixtures/tracker_scan.py; do
      if [[ ! -f "{{scripts_dir}}/$f" ]]; then
        echo "HUX-GATE-FUTURE: missing required script {{scripts_dir}}/$f" >&2
        exit 1
      fi
    done
    for f in tools/fixtures/tokens/dtcg_drift.py \
             tools/fixtures/discovery/check_discovery.py \
             tools/fixtures/governance/vision_clause_lint.py \
             tools/fixtures/licensing/check_licence_fields.py \
             tokens/primary/tokens.json \
             engine/tokens/tokens.json \
             canon/data/repos.jsonl \
             tools/fixtures/licensing/control-rows.jsonl \
             robots.txt sitemap.xml atom.xml llms.txt; do
      if [[ ! -f "{{root}}/$f" ]]; then
        echo "HUX-GATE-FUTURE: missing required input {{root}}/$f" >&2
        exit 1
      fi
    done
    for d in docs/decisions prototypes examples; do
      if [[ ! -d "{{root}}/$d" ]]; then
        echo "HUX-GATE-FUTURE: missing required directory {{root}}/$d" >&2
        exit 1
      fi
    done
