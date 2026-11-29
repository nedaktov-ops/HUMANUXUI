<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-C1-N24-20261129 -->

# Processing register — Article 30(1)–(5) style (zero user data)

- **Status:** PROPOSED register skeleton — **UNRATIFIED**. Owner slot:
  `[NAMED HUMAN — to be confirmed]`; final wording requires qualified privacy
  counsel. This is compliance engineering, **not a legal opinion**.
- **Recorder:** CODE AGENT FS-I5 (neglected item N-24); no gate run, no git
  write, no credential, no corpus edit, no invented person.
- **Date recorded:** 2026-11-29.
- **Vocabulary:** Fideslang-style categories (taxonomy only; the Ethyca Fides
  OSS platform was archived 2026-08-28 and is deliberately not adopted).
- **Companion document:** `PRIVACY.md`.

## Scope statement

HUMANUXUI is a public documentation and research repository with a static
site. It processes **no user data**: no visitor identifiers, no cookies, no
session recordings, no analytics events, no accounts, no surveys in production
and no contact lists. The only content is public research corpora and in-repo
source, documentation and evidence. Consequently every retention entry below
is `N/A (no user data retained)` and every transfer entry is `None`.

## Register rows

| Ref | Activity / purpose | Data categories (Fideslang-style) | Data subjects | Recipients | Transfers | Retention | Lawful basis | Security measures |
|---|---|---|---|---|---|---|---|---|
| REG-001 | Compile and publish the repository-link corpus (`research/FINAL-REPORT.md`, 1,566 rows) | Public repository metadata: URL, owner/repo string, licence identifier, verdict — **no user-data category** | None in scope (no site user or contributor record) | None — static publication | None | N/A (no user data retained) | Public-interest research / open documentation; no personal data processed | Local, version-controlled; checksum manifest; no egress from checks |
| REG-002 | Compile and publish the psychology corpus (`PSYCHOLOGY-FINAL-REPORT.md`, 627 findings / 625 DOIs) | Public bibliographic metadata: DOI, title, cited-author string, year — **no user-data category**; no contact detail or behaviour | None in scope | None — static publication | None | N/A (no user data retained) | Public-interest research; cited strings are public records, not assembled profiles | Local, version-controlled; sampled re-audit trail; no egress from checks |
| REG-003 | Maintain rebuildable derived indexes (`canon/data/*.jsonl`, `canon/canon.sqlite`) | Generated copies of REG-001/002 fields — **no user-data category** | None in scope | None | None | N/A (no user data retained) | Same as source corpora; byte-anchored rebuild | `scripts/canon_etl.py`, `scripts/manifest.py`, `evidence/baseline-current.sha256` |
| REG-004 | Serve the static site and advisory labs/prototypes | Requested static files only; no analytics, no cookies, no `localStorage` identifier, no server-side visitor record — **no user-data category** | None in scope | Hosting provider serves static files; receives no user data from HUMANUXUI | None | N/A (no user data retained) | No personal data processed by HUMANUXUI | Static build (`evidence/build-strict.md`); tracker scan in `scripts/fixtures/tracker_scan.py`; offline no-egress verifier |
| REG-005 | Verify evidence freshness and provenance (`evidence/**`, `scripts/watch.py`) | Corpus-derived counts, hashes, miss states from pinned fixture state — **no user-data category** | None in scope | None — local reports only | None | N/A (no user data retained) | Accountability / evidence integrity; register is evidence, not a gate | Stdlib, read-only, no egress; `--dry-run` renders but never dispatches |
| REG-006 | Contributor attribution via the public forge (informational, out of scope) | Forge-supplied public commit name/email; HUMANUXUI does not collect, copy into a register, or contact-list it — **no user-data category created by us** | None in scope of this register | Forge operator, under its own terms | None by HUMANUXUI | N/A (no HUMANUXUI-retained user data) | Forge's own processing; no lawful basis asserted by this document | No credential or token stored in-repo; no private email file |

## Controls and gaps (honest)

- **No transfer** is recorded because no processor receives user data. If a US
  CDN, support SaaS, email provider or AI service is added, a transfer entry,
  SCCs and a transfer impact assessment are required before launch.
- **No retention period** applies: there is no user data to retain or erase.
  This is not a claim about the host's own access logs, which HUMANUXUI does not
  receive or control.
- **No DPIA, breach runbook, 72-hour notification process or `privacy@` intake
  exists yet.** These become mandatory only if high-risk processing begins.
- **Not enforced in CI yet:** the tracker scan and register schema check are
  available as local tools; wiring them as blocking checks is a separate task.
- **Human-only:** ratification of this register, holder strings, and any legal
  conclusion are owner/counsel decisions. No agent may sign them.
