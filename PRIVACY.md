<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-C1-N24-20261129 -->

# PRIVACY — zero analytics, zero user data

- **Status:** PROPOSED policy floor — owner/ratification slot
  `[NAMED HUMAN — to be confirmed]` for the final register wording. No person
  is invented by this recorder.
- **Recorder:** CODE AGENT FS-I5 (neglected item N-24). Custom recipe
  *honest-operations recorder*: no gate claim, no legal opinion, no synthetic
  evidence.
- **Date recorded:** 2026-11-29.
- **Sources:** `future-stack/research/fs-24.md` §4 stages 0–1 and §7;
  `docs/user-test/protocol.md`, `consent.md`, `reciprocity.md`;
  `scripts/hux_privacy.py`; `evidence/privacy-check.json`.

## One-sentence default

**HUMANUXUI ships zero analytics: no cookies, no identifiers, no session
recordings, no cross-site tracking and no third-party tracker scripts — the
only data in this repository is public research corpora, not user data.**

That sentence is the design commitment. If any future change makes it false,
the change is blocked pending a LINDDUN review, an ADR and a named human
ratification (see `docs/threat-models/README.md`).

## What is actually shipped

- The published site is a static MkDocs build (`mkdocs.yml`, `evidence/build-strict.md`).
- `labs/interaction-lab/`, `prototypes/` and `examples/` are static, advisory,
  no-network demos. Their own headers say `NOT PROVEN — advisory, not a validated outcome`.
- `engine/` is zero-runtime-dependency JS and Python stdlib; no network call at
  import, no telemetry, no credential.
- No analytics instance, no consent banner, no CDN script, no font CDN, no
  session replay, no heatmap, no `localStorage` identifier and no user account.

A consent banner would itself be a dark pattern while no non-essential script
exists, so none is deployed. Consent discipline lives in the research protocol
(`docs/user-test/`) and in the consent primitives, not in a tracking stack.

## Data inventory of the repository (no user data)

| Area | What it holds | Provenance / nature | User data? |
|---|---|---|---|
| `research/FINAL-REPORT.md` + `research/` | 1,566 public GitHub repository rows across 150 practices; verdicts, URLs, counts | Public repository metadata, sampled and certified 2026-11-28 | **No** |
| `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` | 627 findings, 625 unique DOIs, cited-author strings | Public bibliographic metadata, sampled and certified 2026-11-28 | **No** |
| `canon/data/findings.jsonl`, `canon/data/repos.jsonl`, `canon/canon.sqlite` | Rebuildable derived indexes of the two corpora (627 / 1,566 rows) | Generated from the public corpora by `scripts/canon_etl.py` | **No** |
| `engine/**`, `scripts/**`, `docs/**`, `justfile`, `mkdocs.yml` | Source, documentation, CLI, checks, decision records | Written in-repo; no runtime collection | **No** |
| `labs/**`, `prototypes/**`, `examples/**`, `tools/fixtures/**` | Static advisory primitives and bright/dark pattern fixtures | Local-only, no network, no persistence of visitor input | **No** |
| `evidence/**` | Hashes, manifests, audit outputs, sampled re-audit reports, watch output | Machine- and recorder-generated local artifacts | **No** |
| Git history | Public commit author name/email as supplied to the forge | Forge attribution metadata, not HUMANUXUI measurement; no private contact list is maintained | **No user-data category in this register** |

The project does not hold visitor IP addresses, device identifiers, cookie IDs,
session recordings, search histories, form responses, mailing lists or profiles.
Published author strings in the psychology corpus are cited public bibliographic
records, not a profile assembled about a person; no contact detail or behaviour
is attached to them.

## Article 30-style register

The register is held in git as plain Markdown:
**`privacy/processing-register.md`**. It uses Fideslang-style category
vocabulary (taxonomy only — the archived Ethyca Fides engine is deliberately
**not** adopted). Every row records no user-data categories, retention `N/A`
and no transfers. Final wording and any legal conclusion require qualified
privacy counsel; this document is compliance engineering, not a legal opinion.

## Enforcement (what exists, what does not)

- `scripts/fixtures/tracker_scan.py` — stdlib, offline scanner over shipped
  HTML/JS for known tracker domains; exit 0 clean / 1 hits / 2 input error.
  It makes **no** network call and reads no corpus byte.
- `scripts/hux_privacy.py` — offline no-egress source-text verifier;
  `evidence/privacy-check.json` is its recorded output.
- `scripts/hux_ledger.py` — counts without identifiers.
- `docs/user-test/{protocol,consent,reciprocity}.md` — opt-in human-outcome
  study protocol; no study has been run (0/5 sessions, `NOT RUN`).
- **Not present and not claimed:** CI enforcement of the tracker scan, an Art. 28
  processor register, DPIA, breach runbook or `privacy@` intake. Wiring these is
  a separate, human-owned task; this file does not assert they exist.

## What would change this posture (stop conditions)

Any of the following is a new purpose requiring a LINDDUN review, an ADR, an
updated register **before launch**, and named human ratification:

1. A third-party script, font CDN, support widget, video embed or analytics SDK.
2. Any cookie, `localStorage`/`indexedDB` identifier, cross-day or cross-site ID.
3. Session replay, heatmaps, keypress/scroll capture, or per-user funnels.
4. Free text, emails, names or user IDs placed in event properties.
5. User accounts, public user-generated content, moderation or ranking (DSA
   reassessment) or a mailing list.
6. A processor or non-adequate-jurisdiction transfer (SCCs + transfer impact
   assessment, or an adequate/EU provider).
7. A server or API that receives visitor data — noting fs-04 Stage 0 "no backend"
   is not overridden by any privacy document.

Until then: no banner, no trackers, no identifiers, no transfers.
