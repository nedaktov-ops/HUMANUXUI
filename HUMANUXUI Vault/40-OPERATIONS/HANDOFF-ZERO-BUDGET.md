<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# HANDOFF-ZERO-BUDGET — consolidated zero-budget handoff register (2026-11-29)

> **Recorder:** FIX AGENT ZB-F2 (*provenance recorder with a long memory* — writes records only; runs no gate, no git write, no credential access, and claims no gate green).
> **Authority:** `40-OPERATIONS/ZERO-BUDGET-PROOF.md` §2 (six-packet proof table, raw-output locations and acceptance commands); `40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md` §3.2 (packet roles) and §5.2 (D-015…D-020); gate truth copied verbatim from `40-OPERATIONS/GATE-STATUS.md`.
> **Rule:** evidence over assertion. Every status below stays **NOT PROVEN** until nedaktov-ops pastes raw command output **after human confirmation**. A stale number or a dangling pointer is an anti-evidence artefact; no person is invented and no gate is called green. PM/LM/IA remain `[NAMED HUMAN — to be confirmed]`.
> **Path shorthand:** `ROOT` = `/home/nedaktov/Desktop/HUMANUXUI`; `VAULT` = `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault`.
> **Pointer note:** per-packet handoff paths below are copied verbatim from `ZERO-BUDGET-PROOF.md` §2. They are the **designated** paste locations; at the time of writing `VAULT/30-EVIDENCE/reviews/handoffs/` does not exist and no raw output has been pasted. This consolidated register is the durable handoff record in `40-OPERATIONS/`; it does not assert the per-packet files exist.

---

## 1. One row per packet — ZB-A01 … ZB-A06

| Packet | Actor (role from plan §3.2 — no person invented) | Artefact (deliverable paths) | Raw-output location (from `ZERO-BUDGET-PROOF.md` §2) | Cost | Status |
| --- | --- | --- | --- | --- | --- |
| **ZB-A01** | Stdlib canon fundamentalist (code agent ZB-A01; writes files only — no gate, no git write, no credential) | `ROOT/scripts/canon_etl.py`; `ROOT/canon/data/findings.jsonl`; `ROOT/canon/data/repos.jsonl`; `ROOT/canon/canon.sqlite`; `ROOT/evidence/canon_manifest.sha256` | `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A01-handoff.md` | Cost: 0 | **NOT PROVEN** until raw output pasted |
| **ZB-A02** | Fail-closed entry-point maintainer (code agent ZB-A02; writes files only — no gate, no git write, no credential) | `ROOT/justfile` (`verify-live` + `_guard-live`); `ROOT/tests/verify_meta.bats` | `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A02-handoff.md` | Cost: 0 | **NOT PROVEN** until raw output pasted |
| **ZB-A03** | Local smoke auditor (code agent ZB-A03; writes files only — no gate, no git write, no credential) | `ROOT/scripts/axe_smoke.mjs`; `ROOT/evidence/axe-smoke.md` | `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A03-handoff.md` | Cost: 0 | **NOT PROVEN** until raw output pasted |
| **ZB-A04** | Reciprocity realist (code agent ZB-A04; writes files only — no gate, no git write, no credential) | `ROOT/docs/user-test/protocol.md`; `ROOT/docs/user-test/round-1-record.md`; `ROOT/docs/user-test/volunteer-call.md`; `ROOT/docs/user-test/consent.md`; `ROOT/docs/user-test/reciprocity.md` | `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A04-handoff.md` | Cost: 0 | **NOT PROVEN** until raw output pasted — volunteer sessions, unpaid, 0/5 run (RESULT: NOT PROVEN) |
| **ZB-A05** | Credential-free mirror preparer (code agent ZB-A05; writes files only — no gate, no git write, no credential) | `ROOT/scripts/mirror_codeberg.sh`; `ROOT/evidence/codeberg-mirror-template.md` | `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A05-handoff.md` | Cost: 0 | **NOT PROVEN** until raw output pasted — push not run by any agent |
| **ZB-A06** | Consolidated proof keeper (code agent ZB-A06; writes files only — no gate, no git write, no credential) | `VAULT/40-OPERATIONS/ZERO-BUDGET-PROOF.md`; `ROOT/README.md`; `ROOT/docs/start-here.md` | `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A06-handoff.md`; `ZERO-BUDGET-PROOF.md`; this register | Cost: 0 | **NOT PROVEN** until raw output pasted |

---

## 2. Acceptance-command pointers (verbatim from `ZERO-BUDGET-PROOF.md` §2)

- **ZB-A01:** `python3 $ROOT/scripts/canon_etl.py --root $ROOT --build && python3 $ROOT/scripts/canon_etl.py --root $ROOT --check`
- **ZB-A02:** `just --justfile $ROOT/justfile verify` ; `env -u HUX_CONTACT just --justfile $ROOT/justfile verify-live` ; `bats $ROOT/tests/verify_meta.bats`
- **ZB-A03:** `npm install --no-save --prefix /tmp/opencode/hux-axe axe-core@4.14.1` ; `node $ROOT/scripts/axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1`
- **ZB-A04:** `grep -Rin 'remuneration' $ROOT/docs/user-test/ && grep -Fq 'RESULT:' $ROOT/docs/user-test/round-1-record.md` (full banned-string and marker greps in plan §3.2)
- **ZB-A05:** `bash -n $ROOT/scripts/mirror_codeberg.sh` ; `env -u CODEBERG_REMOTE bash $ROOT/scripts/mirror_codeberg.sh --dry-run`
- **ZB-A06:** `grep -Fq 'sole build plan' $ROOT/README.md && grep -Fq 'fs-*.md are evidence' $ROOT/README.md`

A pointer is not pasted output. No Result above may be upgraded on the strength of a pointer alone.

---

## 3. Standing constraints

1. **Gate status copied verbatim, not re-assessed:** GATE-0 **NOT GREEN**; GATE-1 **NOT GREEN**; GATE-2 **NOT GREEN — 0/6**. Wave 2 stays closed. ZB packets contribute evidence; they do not by themselves turn a gate green.
2. **Zero cost by default** (ZB-3/ZB-6): no remuneration, no paid endpoint, no credential read, printed or stored.
3. **User test (ZB-A04):** five volunteer sessions, unpaid, not yet run (RESULT: NOT PROVEN) — no "accessible" conformance claim may be published.
4. **Open integrity item (plan §0 / FS-23 disposition in `GATE-STATUS.md`):** zero-rewrite claims are valid only against the baseline re-anchored at `4cedb0b`; the `fs-23.md` SPDX-ID correction was committed at `526ff39` with before/after hashes in `evidence/reuse-compliance.md`. No fresh zero-rewrite proof is stated from the pre-re-anchor baseline.

---

*End of register. No gate was run or claimed green; no git write, credential, corpus edit, spend or invented human name is present. Every status is pending until raw output is pasted by nedaktov-ops after human confirmation.*
