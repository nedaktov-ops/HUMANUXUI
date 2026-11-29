<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Codeberg mirror — paste-ready proof template (GATE-0 #4)

> **Result: NOT PROVEN**
> **Gate affected:** GATE-0 #4 — Codeberg mirror. This gate stays open until the
> owner / `nedaktov-ops` performs the push in their own authenticated session
> and pastes the two raw outputs below. No agent pushes, and AI review is
> advisory only — never an approval.
>
> **Cost: 0.** Codeberg free tier; trade-off: one-way mirror, owner owns uptime
> and account, mirror state is provisional until a human acts. The primary
> remote remains GitHub (`https://github.com/nedaktov-ops/HUMANUXUI.git`).
> No credential is read, printed or stored by the preparation script; the URL is
> read only from the owner-supplied `CODEBERG_REMOTE` environment variable and
> any credential-like remote is refused for echoing.

## Preparation only (what exists today)

- Script: `scripts/mirror_codeberg.sh` — `--dry-run` prints the exact
  `git push --mirror` sequence without contacting a remote; `--verify` runs
  only read-only `git ls-remote "$CODEBERG_REMOTE"`.
- The script never pushes. A passing `bash -n` and a dry-run are **not** proof
  of a mirror; only the two raw outputs below can close GATE-0 #4.

## Two raw outputs required to close GATE-0 #4

Both blocks must be filled with actual pasted command output, exit code, date
and a named, non-author human actor. Until then this record remains
**Result: NOT PROVEN**.

### Output 1 — read-only preflight (`git ls-remote`)

- Command: `git ls-remote "$CODEBERG_REMOTE"`
- Purpose: prove the Codeberg remote is reachable and show its current refs
  **before** any push. Read-only; no credential echoed.
- Date / actor: `[NAMED HUMAN — to be confirmed / nedaktov-ops]`
- Exit code: `[not pasted]`
- Raw stdout/stderr (paste verbatim; redact any credential-like URL):

```text
[paste raw git ls-remote output here]
```

### Output 2 — mirror push commit (`git push --mirror`)

- Command: `git push --mirror "$CODEBERG_REMOTE"`
- Purpose: prove the mirror was actually performed by the owner and identify
  the exact commit now held on Codeberg.
- Date / actor: `[NAMED HUMAN — to be confirmed / nedaktov-ops]`
- Exit code: `[not pasted]`
- Mirror commit (SHA on Codeberg after push): `[not pasted]`
- Source commit (SHA on GitHub primary at push time): `[not pasted]`
- Raw stdout/stderr (paste verbatim; redact any credential-like URL):

```text
[paste raw git push --mirror output here]
```

## Closing condition

GATE-0 #4 may be called green only when: both raw blocks above are pasted with
exit codes, the mirrored commit SHA matches the source, the named non-author
human sign-off exists, and `nedaktov-ops` executed the formal check after human
confirmation. Until every condition holds, the result is **NOT PROVEN** and no
push is claimed by any agent.
