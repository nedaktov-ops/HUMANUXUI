<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-GOV-FS-I4-ADR-0003-20261129 -->

# ADR-0003: Vision clause index V1–V9 — working index, not a decision

- **Status:** ACCEPTED — owner ratification recorded 2026-11-29 (signed slot below).
- **Template:** MADR 4.0.0
- **Scope:** collects the two V1–V9 mappings already present in the tree so an owner can choose. It resolves neither conflict and approves nothing.
- **Owner:** Ned Aktov — signed slot below. An agent's reading of the vision is evidence, not an owner decision.
- **Authority:** the founding text is `HUMANUXUI Vision.md` (verbatim). Every `Vn` mapping below is a **working address**, not founder wording.

**Owner ratification (signed slot):** Ned Aktov — 2026-11-29. Recorded as supplied by the owner ("Ratify everything", `40-OPERATIONS/OWNER-DECISIONS-2026-11-29.md` §1 row 6). Documentary ratification only: it is not human evidence and it advances no gate.

**Ratification addendum (2026-11-29):** the body below is preserved verbatim as the advisory record as written, including the stated V4/V5/V9 conflict and both candidate indexes. Sentences that describe the slot as empty or the status as UNRATIFIED describe that original record; the signed slot and status above are the owner's dated ratification. The lint check documented below is a structural check, **not** ratification of V1–V9 and **not** human validation.

> **Report label:** NOT PROVEN — advisory index, not a gate. V1–V9 and the canon vocabulary remain **UNRATIFIED** for the purposes of this record.

## Status

**ACCEPTED — owner ratification recorded.** Version 1.0 · 2026-11-29.

`future-stack/research/fs-22.md:30` calls its V1–V9 table "a close reading of `HUMANUXUI Vision.md` by this researcher, not an initiator-authored numbering" and says a ratifying ADR is required. `canon/VOCABULARY.md` §1 carries a **different** V1–V9 mapping and labels it "(ratified)" while citing `RECONCILIATION-ADR.md` §3A. No signed owner decision resolving the two is present in `docs/decisions/` — the two existing records are `ADR-0000.md` (Stage-0 bootstrap) and `0001-licensing.md` (licensing architecture), neither of which addresses the clause index.

This ADR therefore records both mappings side by side and leaves the decision open. It does **not** edit `canon/VOCABULARY.md` and does **not** treat that file's self-label as an owner decision.

## Context and Problem Statement

ADR governance needs stable addresses for the founding clauses so a decision driver can cite one verbatim (fs-22 §"The exact ADR template": `vision-clauses: [V4, V6, V9]`). Two incompatible addresses already exist in the repository:

| Source | What it is | Owner decision on file? |
| --- | --- | --- |
| `future-stack/research/fs-22.md` §"Vision clause index (HUMANUXUI-local, proposed V1–V9)" | Researcher's close reading with verbatim anchors | No — the report itself asks for a ratifying ADR |
| `canon/VOCABULARY.md` §1 "Vision-clause index V1–V9" | Working mapping keyed to strategy-bible section numbers; self-labelled "(ratified)" | No signed slot in `docs/decisions/`; the label is a file claim, not a recorded owner act |

A third fact matters: `canon/VOCABULARY.md` §1.1 warns that schema `vision_clauses` values are a **closed seven-token enum** and that "Nothing in a record may use a `Vn` string as a `vision_clauses` value." The two `Vn` tables are therefore an index for humans, not record data.

## Decision Drivers

- **Vision V4 (Index A, UNRATIFIED):** "the most important emphasis is that the outcomes of those designs are designed for humans" — the index must serve that reading, not replace it.
- **fs-22 §Do not use:** "Deleting rejected ADRs" and "recycled stacks" — both candidate indexes are preserved rather than one being silently erased.
- **fs-22 §Honesty notes:** "V1–V9 clause IDs are my numbering of the founder's prose, not the founder's. They must be ratified in ADR-0001; an unratified index is a governance liability, not an asset."
- **Custom recipe for this packet:** open owner slots stay open; never record a decision the owner has not made.

## Considered Options

* **Index A** — fs-22 verbatim-anchor mapping (below)
* **Index B** — `canon/VOCABULARY.md` §1 strategy-bible mapping (below)
* **Single merged index** — one table reconciled by an agent (not available; no owner choice)

## Index A — `fs-22.md` working mapping (researcher's reading)

Quotes are verbatim substrings of `HUMANUXUI Vision.md`; governance meanings are the researcher's, not the owner's.

| ID | Founding clause (verbatim anchor) | Governance meaning (researcher's) |
| --- | --- | --- |
| **V1** | "bring together best case practices in the industry regarding UX and UI" | Evidence required: cite the practice and why it is best. |
| **V2** | "most of the internet is switching towards making websites, social media platforms, apps, and everything in between optimised for AI to collect and use data" | Anti-surveillance test: does the choice add to the data-collection machinery? |
| **V3** | "an open source GitHub repo that is helping designers bring the newest technologies and open source tools" | Open licence, foundation/multi-party governance, no paid-only runtime. |
| **V4** | "the most important emphasis is that the outcomes of those designs are designed for humans" | Primary acceptance criterion; outweighs novelty. |
| **V5** | "No recipes being re-used and recycled" | Must name what is *new* here, not just which stack was copied. |
| **V6** | "What's been done well before needs to be 100x improved. What's been done badly before has to be a lesson that we have learned from and we don't make the same mistakes again" | Every ADR must name the prior mistake being avoided. |
| **V7** | "elegant, intelligent, creative, unseen-before solutions" | Craft/dignity criterion; complexity must be justified. |
| **V8** | "challenge dogma and standards by switching things to a new dimension" | Deviation is allowed if argued; conformity is never the rationale by itself. |
| **V9** | "design for humans first, with modern open-source technology serving that goal — never the reverse" | Tie-breaker for conflicts between V3/V8 and V4. |

## Index B — `canon/VOCABULARY.md` §1 working mapping

Recorded verbatim as a candidate; the source line column refers to `HUMANUXUI-STRATEGY-BIBLE.md` as cited by that file.

| ID | Clause (as recorded) | Source line |
| --- | --- | --- |
| V1 | Humans first; technology is the servant | Vision 14, 26 |
| V2 | Open-source GitHub repo for designers | Vision 14 |
| V3 | Newest technology and tools, genuinely open | Vision 14, stack spec |
| V4 | Out-of-the-box; no recycled recipes | Vision 16 |
| V5 | "Holy shit this is impressive" | Vision 16 |
| V6 | Re-imagine interaction; make the impossible magical | Vision 16–18 |
| V7 | 100x improve what was good | Vision 16 |
| V8 | Never repeat what was bad; learn from it | Vision 16 |
| V9 | Understand disliked experience; challenge dogma | Vision 18, 20 |

**Conflict, stated plainly:** V4 means "outcomes designed for humans" in Index A and "no recycled recipes" in Index B; V5 means "no recycled recipes" in A and "holy shit this is impressive" in B; V9 means "humans first tie-breaker" in A and "understand disliked experience / challenge dogma" in B. A driver citing "V4" is therefore ambiguous until the owner chooses. This ADR does not choose.

## Decision Outcome

**No decision recorded.** The as-is working state is: both indexes are available for reading, neither is approved, and the signed slot in this record is empty. A future owner decision must appear as a signed entry in a **new** ADR that names the chosen index (or a new one) and states which existing ADRs must be re-checked. This record is not rewritten to pretend that happened.

### Consequences

* Good, because an agent can no longer cite "V4" as if it had one stable meaning; the ambiguity is visible where governance is read.
* Good, because both mappings are preserved, so no researcher's or file's wording is deleted by this cleanup.
* Bad, because vision traceability in ADRs is weaker than fs-22 recommended until the owner decides: a `vision-clauses` front-matter key cannot yet be validated against one authoritative index.
* Bad, because `canon/VOCABULARY.md` §1 currently calls its mapping "(ratified)" while this record calls the same area UNRATIFIED. That contradiction is recorded in `evidence/governance-status.md`; it is **not** resolved here and `canon/VOCABULARY.md` is not edited.
* Neutral, because the closed seven-token `vision_clauses` enum in the finding schema is untouched by either index; no `Vn` string enters record data.

### Confirmation

Read-only checks a future gate may run (none executed by this recorder):

```
grep -nF 'ratification (signed slot):** EMPTY' docs/decisions/0002-stack-runtime.md docs/decisions/0003-vision-clause-index.md
python3 tools/fixtures/governance/vision_clause_lint.py --root /home/nedaktov/Desktop/HUMANUXUI --format text
```

The second command passes only in the sense defined by the checker: no ADR in `docs/decisions/` claims an owner ratification without a signed slot. A passing lint is **not** ratification of V1–V9.

## Pros and Cons of the Options

### Index A — fs-22 verbatim-anchor mapping

* Good, because every anchor is a verbatim substring of the founding document, so a reviewer can check it without an intermediate file.
* Good, because the governance meanings were written for ADR decision drivers.
* Bad, because the numbering is explicitly the researcher's, not the initiator's.
* Neutral, because it is already the mapping quoted by fs-22 and by this ADR's drivers.

### Index B — `canon/VOCABULARY.md` §1 mapping

* Good, because it is keyed to the strategy bible's section numbers and already paired with a schema crosswalk (§1.1).
* Bad, because it conflicts with Index A on V4/V5/V9 and its "(ratified)" label has no signed owner slot in `docs/decisions/`.
* Neutral, because it is a working index in a file this packet is forbidden to edit.

## Alternatives (displaced — preserved, not live)

1. **Displaced — treat Index A as adopted because fs-22 proposed it first.** Preserved as a candidate; not live, because the researcher explicitly said the numbering is not the founder's.
2. **Displaced — treat Index B as adopted because `canon/VOCABULARY.md` labels it "(ratified)".** Preserved as a candidate; not live, because no signed owner act is on file in `docs/decisions/`.
3. **Displaced — agent-merged single index.** Would silently resolve V4/V5/V9 by invention; rejected by the custom recipe for this packet.
4. **Displaced — no index at all.** Would leave ADR vision traceability unaddressable; rejected as worse than an explicitly unratified working index.

## More Information

- Founder text: `HUMANUXUI Vision.md` (canonical, human-readable; "when in doubt, return to this document").
- Research basis: `future-stack/research/fs-22.md` §"Vision clause index", §"The exact ADR template", §"Do not use", §"Honesty notes".
- Vocabulary conflict record: `evidence/governance-status.md` (this packet).
- Recheck trigger: any owner decision on the clause index, or any amendment to `HUMANUXUI Vision.md`, opens a new ADR with `supersedes: ADR-0003`.
