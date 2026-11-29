<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# HUMANUXUI — Human UX/UI

HUMANUXUI brings together the best practices of the UX/UI industry so designers can use modern, open-source technology to build for **humans first** — better ways to interact with the internet, rather than interfaces tuned for machine data collection. Technology serves the human goal, never the reverse. This is not a recycling of existing recipes: the aim is work that is genuinely, measurably better than what came before.

> **Stage 0 — honest current state (2026-11-29).** A public repository exists at `github.com/nedaktov-ops/HUMANUXUI` with eight DCO-signed commits; code, an offline `just verify` gate, a labelled live resolver (`scripts/resolve_live.py`, `LIVE REGISTRY COMPARISON (not a certification gate)`) and a `mkdocs build --strict` result (`evidence/build-strict.md`, exit 0, 89 pages) are present. **CI wiring is still deferred** — no workflow exists and none is claimed. All gates remain **NOT GREEN** (`docs/start-here.md`; `HUMANUXUI Vault/40-OPERATIONS/GATE-STATUS.md`). The certification scores below are sampled judgements with date and sample size; unsampled rows are not re-audited. This README is not a deployment or certification claim.

> **Zero budget:** expenditure policy and the six-packet proof record are in [`HUMANUXUI Vault/40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md`](HUMANUXUI%20Vault/40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md) and [`ZERO-BUDGET-PROOF.md`](HUMANUXUI%20Vault/40-OPERATIONS/ZERO-BUDGET-PROOF.md). Cost is 0 by default; no gate is green without pasted raw output and a named non-author human sign-off.

## Forge

- **GitHub is the primary forge**, as the founding Vision specifies an open-source GitHub repository; GitHub Actions is the intended enforcement substrate once CI exists.
- **Codeberg is a git-level mirror only**, maintained with `git push --mirror` by an operator after human confirmation. It is not a second canonical source.
- Self-hosted **Forgejo** is the declared exit ramp. No remote, repository or tag exists yet; all of this is future state, not a claim.

## The three certified corpora

| Corpus | Files | Published result (sampled, 2026-11-29) |
| --- | ---: | --- |
| `research/` | 15 | 1,566 entries @ 96.4%, 0 FAIL |
| `psychology-research/` | 30 | 627 findings, 154-of-154 re-verified (≈473 unsampled) |
| `future-stack/` | 31 | 457 recommendations, 315 HIGH / 129 MEDIUM / 13 LOW; CERTIFIED after 22 conflicts closed |
| Root vision files | 2 | The founding constant; committed unchanged |

All 78 files above enter the first commit byte-for-byte unchanged (78-line SHA-256 manifest, clean before/after `diff`). Unsampled rows are not re-audited.

## Builder's entry point — read this before anything else

**The ADR is the sole build plan and `fs-*.md` are evidence.**

The sole authoritative build plan is `future-stack/reviews/RECONCILIATION-ADR.md` (v1.0). The files `future-stack/research/fs-01.md` … `fs-26.md` are **evidence, not instructions**; where any of them conflicts with the ADR, the ADR wins. Put plainly: the ADR is the sole build plan; fs-*.md are evidence, not a to-do list. Do not treat a research recommendation as a directive, and do not reopen the 22 closed conflicts.

## Stage map

- **Stage 0 — bootstrap (this stage):** governance text and provenance scaffolding only. Smallest reversible first commit.
- **Stage 1 — evidence gate (not built):** a single `just verify` command, offline-first verification with negative controls, and never "HTTP 200 means true".
- **Stage 2 — trigger-earned layers:** a docs publisher, an optional interactive island site, real-assistive-technology validation, measurement and agent access — each introduced only at its named trigger in the ADR, never on a schedule. No "wow" or 100× claim is made until it is measured.

## Licensing

| Class | Licence | Canonical text |
| --- | --- | --- |
| Code | `Apache-2.0 OR MIT` | `LICENSES/Apache-2.0.txt`, `LICENSES/MIT.txt` |
| Prose and documentation | `CC-BY-SA-4.0` | `LICENSES/CC-BY-SA-4.0.txt` |
| Data and corpora | `CC0-1.0` | `LICENSES/CC0-1.0.txt` |

Contributions use **DCO 1.1 sign-off**; there is **no CLA** and no copyright assignment. See [LICENSE](LICENSE) and [LICENSES/](LICENSES/). The 78 corpus files are committed unchanged and therefore untagged at Stage 0; REUSE tagging is a separately verified Stage-1 commit.

## Principles

Human-first, anti-surveillance, local control, reversible, and open source at every layer. When in doubt, return to [HUMANUXUI Vision.md](HUMANUXUI%20Vision.md); the tie-breaker in [governance/JOHARI-ANALYSIS.md](governance/JOHARI-ANALYSIS.md) is the option that is open, human-first and reversible — never the more fashionable one.

## Contributing, security and decisions

- [CONTRIBUTING.md](CONTRIBUTING.md) — DCO 1.1 sign-off, no CLA, approvals and ground rules.
- [SECURITY.md](SECURITY.md) — private disclosure, honest scope, no theatre.
- [AGENTS.md](AGENTS.md) — the single configuration for AI agents in this repository.
- [docs/decisions/](docs/decisions/) — MADR 4.0.0 decision records; authoritative over any chat or note.
