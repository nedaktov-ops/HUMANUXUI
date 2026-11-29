<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-N21-RUNTIME-PINS-20261129 -->

# Runtime pins record (N-21) — observed vs declared

**Status:** `NOT PROVEN — adopt-time record, not an assertion`.
This file **records** local observations and the targets declared in the
future-stack research. It does **not** install, enforce or lock anything.
No `mise.toml`, `mise.lock`, root `package.json`, lockfile, devcontainer or CI
OS matrix was created by this task; those remain adoption work. Nothing here
is a gate claim.

## 1. Observed local tool versions (read-only)

Command run (read-only; `just doctor` only prints versions):

```console
$ just doctor
doctor: python=Python 3.12.15 bats=Bats 1.14.0 just=just 1.59.0
```

Exit status: `0` (no warning line emitted; the `just` version matches the
pinned value checked in the justfile recipe).

## 2. Declared targets (from fs-02, fs-05, fs-21 and C-1 N-21)

| Tool | Observed locally | Declared target / adoption value | Source |
| --- | --- | --- | --- |
| Python | 3.12.15 | 3.12 as the observed baseline; 3.15 named as a future target | fs-02 §SUP r15; C-1 N-21 |
| Bats (bats-core) | 1.14.0 | 1.14.0 (stable, 2026-07-21) | fs-05 r14; C-1 N-21 |
| just | 1.59.0 | 1.59.0 (stable, 2026-10-15, CC0-1.0) | fs-05 r5; fs-21 r7 |
| Node.js | not observed locally (no `node --version` recorded) | 26.13.1, Active LTS "Lithium"; Node 20 retired | fs-21 r1 / retire list; C-1 N-21 |
| mise | not present (no `mise.toml` / `mise.lock`) | 2026.11.14 at research time; adopt with checksummed lock | fs-21 r4; fs-05 r6 |
| Nix | not present | **watch-only**, never a mandatory gate | fs-21 r19 |
| Bazel | not present | **watch-only** (9.x LTS only if ever needed; 10 is pre-release) | fs-21 r18 |

## 3. Honesty statement

- These are **adopt-time values**, not asserted pins. A contributor in a fresh
  clone is not currently held to them by any config file; `just doctor` only
  reports and warns.
- Every version in the research tables was a 2026-11-29 snapshot. Re-verify at
  adoption time before writing it into a lockfile; do not carry a stale number
  forward as "current".
- `node` was deliberately **not** probed here: no Node target is installed in
  this workspace, and recording an invented version would be a false claim.
- No Nix, Bazel, self-hosted runner, paid IDE or floating `latest` tag was
  introduced by this record.
