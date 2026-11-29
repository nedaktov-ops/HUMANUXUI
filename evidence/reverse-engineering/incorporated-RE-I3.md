<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Incorporation record RE-I3 — wire-format engineer

**Date:** 2026-11-29. **Agent:** CODE AGENT RE-I3 (custom recipe: wire-format engineer — "a merge claim is weak until the update format itself is deterministic and replayable").

**Status:** `NOT PROVEN — advisory, not a validated outcome`. This records what was written and the exact output of the two acceptance commands. It is not a gate result, not a certification, not a human test and not a measurement claim. No git operation, credential, network call, corpus edit, canon edit, baseline edit or edit to another agent's file was made. `engine/js/index.js` was not edited.

## 1. Source components (mechanism studied, not code copied)

| Source URL | Role in this incorporation | Mechanism taken |
| --- | --- | --- |
| `https://github.com/yjs/yjs` | Reference CRDT update format | Updates are replay-safe, content-addressed deltas: retransmitting an update is a no-op, and the wire form must be stable enough that ordering on the wire never redefines the update. This record takes the requirement of a canonical, deterministic, replayable update encoding — not Yjs binary encoding itself. |
| `https://github.com/syncthing/syncthing` | Reference explicit device identity and pairing | A peer is named by an explicit device ID that must be added on both sides; discovery or packet arrival never implies trust. This record takes the rule that trust needs an explicit matching confirmation — not Syncthing's protocol or code. |

Both URLs are cited in the headers of `engine/js/primitives/delta-encoding.js` and `engine/js/primitives/trusted-pairing.js`, in `engine/evidence-bindings/delta-pairing.json`, and in the two test files. Neither package was installed, imported, downloaded or invoked. No network call was made in this task: the URLs are provenance citations for the mechanism idea only.

## 2. Superior mechanism

A deterministic merge is still weak if the *bytes carrying the updates* change with arrival order, or if a peer can become trusted merely by being seen. Two properties were made explicit:

**Canonical wire format.** `encodeDelta({ updates })` produces one string whose bytes depend only on the *set* of updates:

- a fixed version tag (`HUXDELTA1|`), an explicit record count, length-prefixed records with fixed separators, and a deterministic 32-bit FNV-1a checksum (a truncation/typo guard, not a signature);
- records use a strict canonical JSON encoder: object keys sorted at every level, no whitespace, and rejection (not coercion) of `undefined`, functions, symbols, bigints, `NaN`/`Infinity`, sparse arrays and cycles; `-0` is normalised to `0`;
- each update must name its own version tag `{ counter, actor }` — there is no implicit clock, so the same input gives the same bytes on every machine;
- records are content-addressed (duplicates encoded once) and lexicographically sorted, so arrival order is absent from the wire and a retry is byte-identical.

`decodeDelta(str)` fails closed — wrong type, wrong version tag, bad checksum, malformed count/length prefixes, trailing bytes, checksum-valid but non-canonical records, duplicates, out-of-order records and invalid update shapes all throw. It returns the canonical update array, and re-encoding that array reproduces the original string.

**Explicit pairing.** `trustedPairing({ localId, remoteId, confirmation })` trusts only when a nonempty, explicit confirmation names the exact remote device ID (a matching string, or a record with `remoteId` matching and optional `localId`/`approved`/`confirm` fields also matching or true). Matching is exact and case-sensitive: no trimming, no normalisation, no inference from silence. Missing, mismatched, unapproved, malformed, invalid-identity and self-pairing inputs all return `trusted: false` with a stable reason token; the confirmed remote ID is returned for inspection.

**Isolated controls.** `deltaEncodingControl` encodes in array order with no sorting, dedup, canonical values or checksum — its bytes flip when the input array is reversed. `trustedPairingControl` auto-trusts with no confirmation at all, or with a mismatched confirmation. Both are exported from their primitive files only, are marked (`order-dependent` / `auto_trust: true`), and are never re-exported by the integration barrel. The default arms never carry the control markers. The barrel is owned by another agent and was not touched here.

## 3. Exact change

| Path | Action |
| --- | --- |
| `engine/js/primitives/delta-encoding.js` | **Created.** Pure `encodeDelta({ updates }) → canonical string`, `decodeDelta(str) → canonical update array`, and isolated `deltaEncodingControl` negative arm. No clock, random, DOM, network, credential or import-time I/O. |
| `engine/js/primitives/trusted-pairing.js` | **Created.** Pure `trustedPairing({ localId, remoteId, confirmation }) → verdict` with a closed set of reason tokens, and isolated `trustedPairingControl` auto-trust negative arm. |
| `engine/tests/js/delta-encoding.test.mjs` | **Created.** Six `node:test` gates: canonical format (version tag, sorted keys, stable separators, length framing), order/retry invariance, decode round trip, control divergence, malformed-input rejection (including checksum-valid tampering), and encode rejection of unencodable or untagged updates. |
| `engine/tests/js/trusted-pairing.test.mjs` | **Created.** Four `node:test` gates: explicit matching confirmation (string and object forms), control auto-trust divergence, missing/mismatched/unapproved denial, and invalid-identity or malformed-input fail-closed. |
| `engine/evidence-bindings/delta-pairing.json` (+ `.license` sidecar) | **Created.** Seven **VERIFIED** canon findings (`audit_verdict: CONFIRMED`, all evidence rows `resolves: true`), with `confidence`, `replication_status`, `audit_verdict`, `last_verified` and `source_provenance` copied verbatim from `canon/data/findings.jsonl`: `P17-F17`, `P09-F07`, `P24-F10` (wire format) and `P17-F09`, `P17-F13`, `P17-F14`, `P17-F05` (pairing). Advisory only, no gate authority. |
| `evidence/reverse-engineering/incorporated-RE-I3.md` (+ `.license` sidecar) | **Created.** This record. |

Files deliberately **not** edited: `engine/js/index.js`, `engine/evidence-map.json`, canon data, the 78 corpus files, and every other agent's file.

### Sidecar

Per this repository's REUSE convention the two new non-code artefacts carry two-line `.license` sidecars: `engine/evidence-bindings/delta-pairing.json.license` (`Apache-2.0 OR MIT`) and `evidence/reverse-engineering/incorporated-RE-I3.md.license` (`CC-BY-SA-4.0`). The four new JS/MJS files carry inline SPDX headers, matching the neighbouring primitives and tests.

## 4. Acceptance output (captured verbatim)

Command 1 — `node --test engine/tests/js/delta-encoding.test.mjs engine/tests/js/trusted-pairing.test.mjs` (run from `/home/nedaktov/Desktop/HUMANUXUI`):

```text
### ACCEPTANCE 1: node --test (both suites)
✔ encodeDelta: one canonical string with version tag, sorted keys and stable separators (2.870651ms)
✔ encodeDelta: arrival order and retries cannot change the wire bytes (0.916829ms)
✔ decodeDelta: round trip preserves every update and yields canonical order (0.496632ms)
✔ deltaEncodingControl: isolated order-dependent arm differs from the default (0.407725ms)
✔ decodeDelta: malformed input is rejected, never silently accepted (1.121069ms)
✔ encodeDelta: unencodable or untagged updates are rejected, not coerced (0.455615ms)
✔ trustedPairing: explicit matching confirmation is required and reported (1.675213ms)
✔ trustedPairingControl: isolated auto-trust arm differs from the default (0.392263ms)
✔ trustedPairing: missing, mismatched or unapproved confirmation denies trust (1.162811ms)
✔ trustedPairing: invalid identities and malformed input fail closed (0.43271ms)
ℹ tests 10
ℹ suites 0
ℹ pass 10
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 70.125982
```

Command 2 — Python check that every binding ID is a VERIFIED canon finding and that all copied fields are verbatim:

```text
### ACCEPTANCE 2: python VERIFIED canon ID check
binding count: 7
OK P17-F17   verdict=CONFIRMED confidence=MEDIUM replication=REPLICATED        resolves=all  fields=verbatim
OK P09-F07   verdict=CONFIRMED confidence=MEDIUM replication=SINGLE_STUDY      resolves=all  fields=verbatim
OK P24-F10   verdict=CONFIRMED confidence=MEDIUM replication=SINGLE_STUDY      resolves=all  fields=verbatim
OK P17-F09   verdict=CONFIRMED confidence=HIGH   replication=SINGLE_STUDY      resolves=all  fields=verbatim
OK P17-F13   verdict=CONFIRMED confidence=HIGH   replication=SINGLE_STUDY      resolves=all  fields=verbatim
OK P17-F14   verdict=CONFIRMED confidence=MEDIUM replication=SINGLE_STUDY      resolves=all  fields=verbatim
OK P17-F05   verdict=CONFIRMED confidence=HIGH   replication=SINGLE_STUDY      resolves=all  fields=verbatim
ALL VERIFIED CANON IDS PRESENT AND FIELDS COPIED VERBATIM
```

## 5. Limit of this evidence

Ten deterministic tests prove properties of these implementations against their own specifications: canonical bytes, replay invariance, round-trip ordering, strict decode, order/auto-trust control divergence and fail-closed handling of malformed input. They do **not** prove interoperability with Yjs or Syncthing, cryptographic authenticity of the checksum, real device-pairing security, network behaviour, or any human outcome. The binding findings are advisory samples and carry no gate authority. No impressiveness measurement or human test was run.

**NOT PROVEN — advisory, not a validated outcome**
