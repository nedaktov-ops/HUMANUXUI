<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-C1-N10-20261129 -->

# Threat models — STRIDE + LINDDUN (non-goals and stop conditions)

- **Status:** PROPOSED system model and **UNRATIFIED** non-goals. Advisory;
  not a gate, not an audit, not a security or privacy certification.
- **Owner slot:** `[NAMED HUMAN — to be confirmed]` for ratification. No person
  is invented by this recorder.
- **Recorder:** CODE AGENT FS-I5 (neglected item N-10). Custom recipe
  *honest-operations recorder*: publish real output or an explicit
  `UNAVAILABLE`, never a fabricated model or tool result.
- **Date recorded:** 2026-11-29.
- **Sources:** `future-stack/research/fs-10.md` §2 rows 1–3, §5 stages 0–1, §7;
  `future-stack/research/fs-24.md` §7; `SECURITY.md`, `PRIVACY.md`,
  `docs/user-test/`.

## Tool status (explicit, not an observation)

`UNAVAILABLE` — no OWASP Threat Dragon JSON model and no LINDDUN GO workshop
record were produced by this recorder. Threat Dragon v2.6.2 is the *recommended*
tool in fs-10, but recommending is not running: no desktop app, no cloud sync,
no account and no model file were created here. This document is the plain
Markdown system model and narrative that such a tool would later import; it is
not a claim that a workshop happened. AI review is advisory only and is never
an approval.

## System model (what actually exists)

```text
  [public corpora: research/, psychology-research/]
                 |  (sampled, dated 2026-11-28; no user data)
                 v
  [canon/ derived JSONL + SQLite]  <-- scripts/canon_etl.py, manifest.py
                 |
                 v
  [static site: mkdocs.yml, docs/, evidence/]   [advisory demos: labs/,
                 |                               prototypes/, examples/]
                 v                                    v
           static HTTP serve                  local-only DOM adapters
           (no server-side processing)         (no fetch, no storage, no clock)
```

Trust boundaries: the public forge (source of truth for contributions), the
static host (serves bytes only), the reader's browser (runs only the shipped
zero-dependency JS), and the local maintainer machine (runs stdlib checks).
There is **no account, no API, no database write path at runtime, no analytics
endpoint and no user-data store**. Threat models cover the project's own code
and demo apps only — never an end user's browsing or design data.

## STRIDE — security threats (with mitigations that exist or are proposed)

| Category | Threat to this system | Mitigation | Status |
|---|---|---|---|
| **S**poofing | Impersonated commit author or a fake "certified" badge | Forge identity + DCO; signed tags proposed (fs-25 rec. 14); badge must state date and sample size | PARTIAL — signing proposed, not proven here |
| **T**ampering | Corpus row or manifest silently edited | `scripts/manifest.py` byte anchor, `evidence/baseline-current.sha256`, negative controls E1/E2/E3, independent re-auditor rule | PARTIAL — controls exist; re-auditor sign-off outstanding |
| **R**epudiation | "Correction applied" used as proof of truth | Fail-closed four-verdict comparator; no self-certification; re-audit by a different agent | PARTIAL — policy recorded, named sign-off open |
| **I**nformation disclosure | Leaked credential, or contributor data exposed publicly | No secrets in-repo; private vulnerability reporting; no user data held | PARTIAL — `SECURITY.md` exists; PVR not verified here |
| **D**enial of service | Rate limits / throttling read as link rot; CI job flooded | Offline fixtures, caches and backoff proposed; no live sweep by this recorder | PROPOSED |
| **E**levation of privilege | Unpinned action or excessive workflow permission | SHA-pinned actions and `permissions: {}` proposed (advisory security workflow, fs-09 N-09) | NOT PRESENT — no such workflow created here |

## LINDDUN — privacy threats, all treated as **non-goals**

LINDDUN = Linking, Identifying, Non-repudiation, Detecting, Data disclosure,
Unawareness, Non-compliance. It is a free, unversioned method (confidence LOW in
fs-10); no version to pin, no workshop run here. Applied to a system that holds
no user data, each category is closed by design, not by a control:

| LINDDUN category | Why it is a non-goal here | What would reopen it |
|---|---|---|
| **L**inking | No session, cookie, cross-site ID or per-user event exists to link | Adding an identifier or joining survey answers to visits |
| **I**dentifying | No account, profile, email list or visitor record is held | Accounts, forms collecting emails, `CONTRIBUTORS` with private addresses |
| **N**on-repudiation (privacy sense) | No log of individual visitor actions is kept | Per-user audit trails of behaviour |
| **D**etecting | No observation of a person's activity — pages are counted in aggregate at most, and today not at all | Session replay, heatmaps, keypress/scroll capture |
| **D**ata disclosure | No user data is transferred to any recipient or processor | A CDN/SaaS/API receiving visitor or contributor data |
| **U**nawareness | No hidden processing to be unaware of; the register and PRIVACY.md state the floor | A script added without a register entry or notice |
| **N**on-compliance | No user-data purpose, so no lawful basis, retention or DPIA is triggered by the current system | Any new purpose — DPIA, lawful basis, retention and notice required before launch |

## "What would make this a data collector?" — stop conditions

These are the explicit non-goals from fs-10 Stage 1 and fs-24 §7. **Any one of
them is a hard stop**: freeze the change, write an incident/stop note, run a
LINDDUN review, open an ADR, update `PRIVACY.md` and
`privacy/processing-register.md` before launch, and obtain named human
ratification. No agent may decide these alone.

1. Any third-party script, analytics SDK, tracker domain, font CDN, video embed
   or support widget in shipped HTML/JS (`scripts/fixtures/tracker_scan.py`
   would exit 1).
2. Any cookie, `localStorage`/`indexedDB` identifier, daily salt, cross-day or
   cross-site ID, or device fingerprint.
3. Session replay, heatmaps, scroll/keypress recording, or per-user funnels.
4. Free text, emails, names or user IDs in analytics properties or event data.
5. User accounts, public user-generated content, moderation, ranking or a
   mailing list (also triggers a DSA reassessment).
6. A backend, API or server that receives visitor data (fs-04 Stage 0 "no
   backend" is **not** overridden here).
7. A processor or non-adequate-jurisdiction transfer (Art. 28 DPA, SCCs and a
   transfer impact assessment required).
8. A "security" or "measurement" justification that quietly auto-corrects a
   corpus row or changes a contribution claim without an independent
   re-auditor's sign-off.

## Related checklist (not created here)

fs-10 N-10 also calls for a one-page **OWASP ASVS 5.0 Level 1** checklist in the
PR template, paired with the contribution-gate item N-07. That file belongs to
another work item and was **not** written by this recorder; no claim is made
that it exists. ASVS L1 is recorded here as a proposed input only.

## Honesty notes

- No STRIDE or LINDDUN workshop was run; this is a documentary model, and the
  Threat Dragon artifact is `UNAVAILABLE`, not silently substituted.
- The presence of a scanner or a policy statement is **not** evidence that a
  control is enforced; the tracker scan and register check are local tools, not
  a CI gate.
- Anti-surveillance claims are design commitments, not audited facts. They hold
  only while the stop conditions above remain untriggered.
- No gate is advanced by this document: GATE-1 remains NOT GREEN and GATE-2
  blocked (0/6). No "validated", "accessible" or green claim is made.
