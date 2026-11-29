<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# E-01 handoff — JS core module with five interaction primitives

> **Agent ID:** E-01 (*Importable Primitive Minimalizer*). **Packet:** `ENGINE-BUILD-PLAN.md` §E-01.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT E-F2 (Architect; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`; `JS=$ROOT/engine/js`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate; **GATE-1 NOT GREEN / GATE-2 blocked**.
> Observed runtime: Node **v24.22.3** / Python **3.12.15** (reported, not asserted against the pinned
> 26.13.1 / 3.15.2 targets). No gate advanced; no "wow"/validated/certified/accessible claim.

---

## 1. Deliverables (named files only)

- `$JS/index.js` — ESM barrel exporting `verifiedCompletion`, `honestProgress`, `symmetricConsent`,
  `blamelessError`, `adaptiveDepth` and `CONTROL_ARMS`.
- `$JS/primitives/verified-completion.js`, `honest-progress.js`, `symmetric-consent.js`,
  `blameless-error.js`, `adaptive-depth.js` — one named core export plus a `*Control` negative arm
  per primitive; control arms are named exports of the primitive files, not re-exported by the barrel.
- `$JS/package.json` — `hux-engine-js`, `0.1.0`, `"type": "module"`, `Apache-2.0 OR MIT`,
  `exports` map, zero `dependencies` / `devDependencies`, `engines.node: ">=20"`, `"private": true`.
- `$JS/README.md` — residue (import examples only, not a landing page).

No corpus/canon file, no other agent's file, no git state and no credential was touched.

## 2. Exact acceptance commands and raw output (read-only re-run by this recorder, 2026-11-29)

Verbatim commands from `ENGINE-BUILD-PLAN.md` §E-01 lines 148–152. Raw output below was obtained by
this recorder re-running each command; nothing is copied from an author handoff.

```
$ test -f "$JS/index.js" && test -f "$JS/package.json"
(no output)
E01_C1_EXIT=0
```

```
$ grep -rEn '\b(window|document|fetch|XMLHttpRequest|localStorage)\b' "$JS/primitives" && exit 1 || true
(no output — import-time DOM/network tokens absent)
E01_GREP_RAW_EXIT=1
E01_C2_WRAPPED_EXIT=0
```

`E01_GREP_RAW_EXIT=1` is the raw grep result (no match, as required); `E01_C2_WRAPPED_EXIT=0`
is the plan's `&& exit 1 || true` wrapper, which passes when there is no match.

```
$ node --input-type=module -e 'import("*").catch(()=>{}); import(process.argv[1]).then(m=>{const k=["verifiedCompletion","honestProgress","symmetricConsent","blamelessError","adaptiveDepth"]; const miss=k.filter(x=>!(x in m)); if(miss.length){console.error("missing",miss);process.exit(1)} console.log("E-01 imports OK:",k.join(","))})' "file://$JS/index.js"
E-01 imports OK: verifiedCompletion,honestProgress,symmetricConsent,blamelessError,adaptiveDepth
E01_C3_EXIT=0
```

All three acceptance commands exit 0 in their documented form. This is implementation evidence only:
no import is claimed to work on the unobserved pinned Node 26.13.1, and no user outcome is claimed.

## 3. Verdicts — file-backed, dated 2026-11-29 (transcribed from the 40-OPERATIONS reports)

- **Supervisor (value / V1–V9), 2026-11-29: ON_TRACK (value score HIGH).**
  Transcribed from `40-OPERATIONS/SUPERVISOR-ENGINE.md` §3: "Five real pure ESM primitives, no
  DOM/clock/network/global mutable state at import; control arms exported only from primitive files,
  barrel exposes frozen *names* only. Actual code, not a page. No E-01 handoff file exists (see A1)."
  This handoff now files the missing raw output, closing the E-01 part of gap A1. No OFF-VISION
  element was found (§4 OFF-VISION list empty of substantive violations).
- **Reviewer (correctness / coherence), 2026-11-29: NEEDS WORK at programme level; no E-01-specific
  defect raised.** Transcribed from `40-OPERATIONS/REVIEWER-ENGINE.md` §1/§2: functional core sound,
  primitives deterministic (byte-identical JSON on repeated identical input, `DETERMINISM_EXIT=0`),
  barrel exports five functions plus a frozen `CONTROL_ARMS` name set only, `*Control` implementations
  are not re-exported by `index.js`; no DOM/network/clock in primitives. Programme NEEDS WORK rests on
  D1–D4 (packaging metadata, handoff protocol), not on this packet.
- **Architect (single live default): no §6 amendment required.** No signature, path, version or
  `verify` aggregate change was made by E-01; the one live default remains unchanged. The
  `engines.node: ">=20"` compatibility floor is recorded, with pinned target 26.13.1, in
  `40-OPERATIONS/ENGINE-DECISIONS.md` (ED-04).

## 4. Honest limits / hand-on

- Determinism and control-arm separation are evidenced at the code level; no browser rendering,
  measured outcome or human validation is claimed.
- Botched or partial import would exit non-zero; the barrel import above is the whole proof.
- Human sign-off and any gate decision stay with `nedaktov-ops` after human confirmation.
  **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of E-01-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
