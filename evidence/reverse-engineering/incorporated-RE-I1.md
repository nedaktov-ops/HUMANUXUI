<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Incorporation record RE-I1 — consent enforcement engineer

**Date:** 2026-11-29. **Agent:** CODE AGENT RE-I1 (custom recipe: consent enforcement engineer — "a behaviour must be blocked before consent, and an opt-out signal must be honoured as data, not decoration").

**Status:** `NOT PROVEN — advisory, not a validated outcome`. This records what was written and the exact output of the two acceptance commands. It is not a gate result, not a certification, not a human test and not a measurement claim. No git operation, credential, network call, corpus edit, baseline edit or edit to another agent's file was made.

## 1. Source components (mechanism studied, not code copied)

| Source URL | Role in this incorporation | Mechanism taken |
| --- | --- | --- |
| `https://github.com/orestbida/cookieconsent` | Reference consent-management gate (inspected by RE-3, `evidence/reverse-engineering/re-slice-3.md` §3.1) | Scripts are held unexecuted until an explicit grant; the gate is over *execution*, not over banner display. Refusal is a first-class path. |
| `https://github.com/EFForg/privacybadger` | Reference machine-readable opt-out signals (inspected by RE-3, `evidence/reverse-engineering/re-slice-3.md` §3.3) | Global Privacy Control and Do Not Track are emitted as data that downstream behaviours can honour; local rules record opt-outs and escalate when signals are ignored. |

Both URLs are cited in the headers of `engine/js/primitives/consent-gate.js` and `engine/js/primitives/dnt-signal.js`, and in `engine/evidence-bindings/consent-gate-dnt.json` (`mechanism_sources`). Neither package was installed, imported, downloaded or invoked in this task; the URLs are provenance citations for mechanisms, not fetched code.

## 2. Superior mechanism

A consent label is not a consent boundary. If a behaviour can mount, track or emit before a grant, then `accepted: false` in a state object is decoration. The adopted boundary is a **default-deny gate over behaviour ids**:

- `consentGate({ registered, decisions, categories })` returns `{ allowed, blocked, stamp }`; a behaviour enters `allowed` only when its single, declared category has an explicit `decisions[category] === true`;
- unset, `false`, non-boolean, undeclared, missing or ambiguous categories stay `blocked` — silence is never consent, and duplicate categories for one id fail closed;
- the function reads no state that survives a call, so a withdrawal (`false`) simply re-blocks on the next call; no adapter is invoked by the primitive itself;
- `dntSignal({ gpc, dnt, localRules })` returns `{ decision, honoured, sources, stamp }`; GPC/DNT (`true` or wire form `'1'`) and explicit caller-supplied local opt-out rules turn the decision into `opt-out`, `honoured: true`, and name the triggering source as data. Without signals the decision is `no-signal`. No browser global, DOM, network or clock is read at import or during a call.

The negative arms are deliberately wrong and isolated: `consentGateControl` allows every registered behaviour (ignoring decisions and categories), and `dntSignalControl` ignores every signal and local rule. Both are exported from their own primitive files only, are not re-exported by the barrel, and share no state with the default arms.

Deliberately out of scope for this agent: `engine/js/index.js`, `engine/js/runtime.js`, `engine/js/primitives/consent-effect.js`, `engine/evidence-map.json` and every other agent's file. The caller owns the decision to wire the gate into a runtime; this record does not claim that wiring exists.

## 3. Exact code changes

| Path | Action |
| --- | --- |
| `engine/js/primitives/consent-gate.js` | **Created.** Pure `consentGate({ registered, decisions, categories })` → `{ allowed, blocked, stamp }` with sorted, frozen, de-duplicated behaviour-id arrays and fail-closed category handling; isolated `consentGateControl` negative arm. Both URLs cited in the header. No DOM, network, storage, clock or import-time side effect. |
| `engine/js/primitives/dnt-signal.js` | **Created.** Pure `dntSignal({ gpc, dnt, localRules })` → `{ decision, honoured, sources, stamp }` with strict signal normalisation and sorted, frozen source tags; isolated `dntSignalControl` negative arm. Both URLs cited in the header. No network/DOM at import or call. |
| `engine/tests/js/consent-gate.test.mjs` | **Created.** Six `node:test` cases: all blocked before grant, per-category grant with no coerced truthy grant, withdrawal re-blocks with pure/independent calls, isolated control arm, fail-closed unknown/missing/ambiguous categories, determinism and malformed-input safety. |
| `engine/tests/js/dnt-signal.test.mjs` | **Created.** Five `node:test` cases: GPC honoured with named source, DNT wire form and combined signals, local opt-out rules honoured as data with order independence, isolated control arm, malformed-input safety and frozen results. |
| `engine/evidence-bindings/consent-gate-dnt.json` (+ `CC0-1.0` `.license` sidecar) | **Created.** Ten **VERIFIED** canon findings (`audit_verdict: CONFIRMED`, all evidence rows `resolves: true`), `confidence`, `replication_status`, `audit_verdict`, `last_verified` and `source_provenance` copied verbatim from `canon/data/findings.jsonl`: `P17-F13`, `P17-F14`, `P17-F15`, `P17-F16`, `P04-F25` for `consentGate`; `P17-F02`, `P17-F03`, `P17-F04`, `P17-F05`, `P17-F24` for `dntSignal`. Advisory only, no gate authority. |
| `evidence/reverse-engineering/incorporated-RE-I1.md` (+ `CC-BY-SA-4.0` `.license` sidecar) | **Created.** This record. |

No other file was created or modified. In particular `engine/js/index.js` was not edited: the barrel remains owned by the integration agent.

## 4. Acceptance output (captured verbatim)

Command 1 — `node --test engine/tests/js/consent-gate.test.mjs engine/tests/js/dnt-signal.test.mjs` (run from `/home/nedaktov/Desktop/HUMANUXUI`):

```text
✔ consentGate default: every behaviour is blocked before a grant (1.907399ms)
✔ consentGate grants only the explicitly granted category (2.014854ms)
✔ consentGate withdrawal re-blocks; calls are pure and independent (1.075763ms)
✔ consentGateControl allows everything and is isolated from the default (0.364727ms)
✔ consentGate fails closed on unknown, missing and ambiguous categories (0.209291ms)
✔ consentGate is deterministic across input order and safe on malformed input (0.374577ms)
✔ dntSignal default: GPC is honoured and named as a data source (1.766697ms)
✔ dntSignal default: DNT wire form and combined signals are deterministic (0.250006ms)
✔ dntSignal default: local opt-out rules are honoured as data (1.339222ms)
✔ dntSignalControl ignores every signal and is isolated from the default (0.358462ms)
✔ dntSignal is safe on malformed input and freezes its result (0.525465ms)
ℹ tests 11
ℹ suites 0
ℹ pass 11
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 85.57774
```

Command 2 — Python check that every binding ID is a VERIFIED canon finding and that all copied fields are verbatim:

```text
### ACCEPTANCE 2: python VERIFIED canon ID check
binding count: 10
OK P17-F13  verdict=CONFIRMED  confidence=HIGH  replication=SINGLE_STUDY  resolves=all  fields=verbatim
OK P17-F14  verdict=CONFIRMED  confidence=MEDIUM  replication=SINGLE_STUDY  resolves=all  fields=verbatim
OK P17-F15  verdict=CONFIRMED  confidence=MEDIUM  replication=SINGLE_STUDY  resolves=all  fields=verbatim
OK P17-F16  verdict=CONFIRMED  confidence=MEDIUM  replication=SINGLE_STUDY  resolves=all  fields=verbatim
OK P04-F25  verdict=CONFIRMED  confidence=MEDIUM  replication=SINGLE_STUDY  resolves=all  fields=verbatim
OK P17-F02  verdict=CONFIRMED  confidence=MEDIUM  replication=SINGLE_STUDY  resolves=all  fields=verbatim
OK P17-F03  verdict=CONFIRMED  confidence=MEDIUM  replication=SINGLE_STUDY  resolves=all  fields=verbatim
OK P17-F04  verdict=CONFIRMED  confidence=MEDIUM  replication=SINGLE_STUDY  resolves=all  fields=verbatim
OK P17-F05  verdict=CONFIRMED  confidence=HIGH  replication=SINGLE_STUDY  resolves=all  fields=verbatim
OK P17-F24  verdict=CONFIRMED  confidence=MEDIUM  replication=SINGLE_STUDY  resolves=all  fields=verbatim
ALL VERIFIED CANON IDS PRESENT AND FIELDS COPIED VERBATIM
```

## 5. Limit of this evidence

The eleven deterministic tests prove properties of these two implementations against their own specifications: default deny, explicit-grant gating, withdrawal re-blocking, signal-as-data decisions, control-arm divergence and malformed-input safety. They do **not** prove that a runtime calls the gate before mounting behaviours, that a browser emits GPC/DNT, that a third party honours any signal, or any human outcome. The binding findings are advisory samples and carry no gate authority. No impressiveness measurement or human test was run.

**NOT PROVEN — advisory, not a validated outcome**
