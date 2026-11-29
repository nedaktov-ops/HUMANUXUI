#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# mirror_codeberg.sh — credential-free Codeberg mirror PREPARATION only.
#
# This script NEVER performs a push. It never reads, prints or stores a
# credential. The remote URL is taken ONLY from the owner-supplied
# CODEBERG_REMOTE environment variable; nothing is hard-coded here.
#
#   --dry-run  print the exact `git push --mirror` sequence, contact nothing.
#              Exit 3 when CODEBERG_REMOTE is unset or empty.
#   --verify   run ONLY the read-only `git ls-remote "$CODEBERG_REMOTE"`.
#
# Codeberg free tier: Cost: 0. Primary remote remains GitHub.
# GATE-0 #4 stays NOT PROVEN until the owner / nedaktov-ops performs the
# push in their own authenticated session and pastes the raw output.

set -euo pipefail

usage() {
	printf '%s\n' \
		'Usage: mirror_codeberg.sh --dry-run | --verify' \
		'  --dry-run  print the exact git push --mirror sequence; no remote is contacted.' \
		'  --verify   read-only git ls-remote against CODEBERG_REMOTE; no push.' \
		'The remote URL is read only from the CODEBERG_REMOTE environment variable.' \
		'This script never pushes and never echoes a credential-like remote.'
}

# Exit 3 without printing any URL. Called before any remote value is used.
fail_unset() {
	printf '%s\n' \
		'ERROR: CODEBERG_REMOTE is unset or empty.' \
		'Supply a credential-free remote URL in the owner session; no URL is printed here.' >&2
	exit 3
}

# Return 0 when the value looks credential-bearing. Nothing is printed here.
credential_like() {
	value=$1
	# Any userinfo/token before '@' in a scheme URL (e.g. https://user:pass@host).
	if printf '%s' "$value" | grep -Eq '^[^[:space:]]+://[^/@[:space:]]+@'; then
		return 0
	fi
	# Credential-bearing query/fragment fields.
	if printf '%s' "$value" | grep -Eiq '(token|password|passwd|pwd|secret|api[_-]?key|access[_-]?key)[[:space:]]*[=:]'; then
		return 0
	fi
	# Known secret token shapes and embedded private keys.
	if printf '%s' "$value" | grep -Eq '(gh[pousr]_[A-Za-z0-9]{16,}|github_pat_[A-Za-z0-9_]{20,}|glpat-[A-Za-z0-9_-]{16,}|xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)'; then
		return 0
	fi
	return 1
}

mode=""
while [ "$#" -gt 0 ]; do
	case "$1" in
	--dry-run) mode="dry-run" ;;
	--verify) mode="verify" ;;
	-h | --help)
		usage
		exit 0
		;;
	*)
		printf '%s\n' 'ERROR: unknown argument (not echoed).' >&2
		usage >&2
		exit 2
		;;
	esac
	shift
done

if [ -z "$mode" ]; then
	usage >&2
	exit 2
fi

# The URL exists only in the owner-supplied environment, never in this file.
if [ -z "${CODEBERG_REMOTE:-}" ]; then
	fail_unset
fi
remote="$CODEBERG_REMOTE"

if credential_like "$remote"; then
	credential_flag=1
else
	credential_flag=0
fi

if [ "$mode" = "dry-run" ]; then
	# Print a paste-ready sequence. The command keeps "$CODEBERG_REMOTE" as a
	# literal variable reference, so the value is never echoed by this line.
	printf '%s\n' \
		'# Codeberg mirror — DRY RUN ONLY. Nothing executed; no remote contacted.' \
		'# Run this manually in your own authenticated session (owner / nedaktov-ops).'
	if [ "$credential_flag" -eq 1 ]; then
		printf '%s\n' '# Remote: <REDACTED — credential-like pattern detected; value not echoed>'
	else
		printf '# Remote: %s\n' "$remote"
	fi
	printf '%s\n' \
		'git ls-remote "$CODEBERG_REMOTE"       # read-only preflight (owner)' \
		'git push --mirror "$CODEBERG_REMOTE"   # mirror push (owner only, never this script)'
	printf '%s\n' '# END DRY RUN — no push performed, no credential read or stored.'
	exit 0
fi

if [ "$mode" = "verify" ]; then
	# Read-only. Deliberately do NOT print the URL (credential-safe).
	printf '%s\n' 'VERIFY: read-only git ls-remote against CODEBERG_REMOTE (URL not echoed).' >&2
	git ls-remote "$remote"
	printf '%s\n' 'VERIFY: ls-remote completed (no push performed).' >&2
	exit 0
fi

usage >&2
exit 2
