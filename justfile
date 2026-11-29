# HUMANUXUI — the one command surface (packet W1-A06).
#
# Recipe: entry-point minimalizer. One command (`just verify`), five targets,
# no hidden workflow file. If a corrupted fixture still goes green, the entry
# point is a liar — so every target propagates its exit code and there is no
# skip flag, no `|| true`, and no cached false green.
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
#   verify           -> recipe `verify` (aggregate)
# just 1.59 grammar reserves ':' for module paths and rejects ':' in a recipe
# name; a module named `verify` also cannot coexist with a `verify` recipe.
# The hyphenated spellings are therefore the real, invocable just targets and
# carry identical semantics. No hidden workflow file or extra module file is
# introduced (deliverables = this justfile + tests/verify_meta.bats only).
#
# The four verify scripts are the read-only deliverables of W1-A05:
#   scripts/verify_structure.py, scripts/compare_metadata.py,
#   scripts/controls.py, scripts/spotcheck.py
# This file never edits them, the corpus, or any other agent's file.

set shell := ["bash", "-euo", "pipefail", "-c"]
# No `set working-directory`: just 1.59 requires a constant there, and every
# command below uses absolute paths derived from `justfile_directory()`, so the
# gate works from any cwd (self-hosted runner portable).

root        := justfile_directory()
scripts_dir := env_var_or_default("HUX_SCRIPTS_DIR", root + "/scripts")
python_bin  := env_var_or_default("PYTHON", "python3")
bats_bin    := env_var_or_default("BATS", "bats")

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

# Early, fail-closed tool/script check for a self-hosted runner. A missing
# script or tool is a hard non-zero, never a skipped check.
doctor:
    #!/usr/bin/env bash
    set -euo pipefail
    command -v "{{python_bin}}" >/dev/null || { echo "doctor: {{python_bin}} missing" >&2; exit 1; }
    command -v "{{bats_bin}}"   >/dev/null || { echo "doctor: {{bats_bin}} missing" >&2; exit 1; }
    command -v just             >/dev/null || { echo "doctor: just missing" >&2; exit 1; }
    just --version | grep -q '^just 1\.59\.0' \
      || echo "doctor: WARNING just is not 1.59.0 (pinned value)" >&2
    echo "doctor: python=$({{python_bin}} --version 2>&1) bats=$({{bats_bin}} --version) just=$(just --version)"

# Internal guard: every gate input must exist. Not a skip flag — the absence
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
