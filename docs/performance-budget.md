<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-I7-N19-PERF-BUDGET-20261129 -->

# Performance budget — declared ceilings, not measurements

> **NOT PROVEN — `NOT PROVEN — estimate, not measurement; advisory, not a gate`**.
> Every number in this file is either a **declared input assumption** or an output of
> the existing `hux.byte-energy.linear` model in `scripts/hux_energy.py`. No meter,
> no Lighthouse run, no field/RUM data, no CO2.js and no CI carbon gate was run or
> added. This file does not advance GATE-0/1/2.

## Why this file looks the way it does

`future-stack/research/fs-19.md` rejects "aspirational budgets" and unmeasured
"fast enough" claims: a budget that is not tied to a re-runnable command is a wish.
This tree has no field instrumentation and no lab-tool install (no `web-vitals`,
no Lighthouse CI, no Plausible, no Vercel Speed Insights, no GA4 — fs-19 flags the
last two as visitor-data collectors). The only performance-adjacent instrument that
exists here is `scripts/hux_energy.py`, which is explicit that it is a parameterised
**estimate, not a measurement**. So this document declares ceilings and shows the
commands that produce estimates; it does not claim those ceilings were met.

## 1. The energy model (declared, not calibrated)

`hux_energy.py` carries the model vocabulary in its output; both parameters are
illustrative defaults, overridable on the command line, uncalibrated for this
project:

| Model field | Declared value | Status |
| --- | --- | --- |
| `model.name` / `version` | `hux.byte-energy.linear` / `1.0.0` | fixed in source |
| `form` | `E_j = bytes * J_PER_BYTE; E_wh = E_j / 3600; M_g = E_wh / 1000 * G_CO2E_PER_KWH` | declared first-order proxy |
| `J_PER_BYTE` | `5e-9` joules per transferred byte | illustrative assumption, not measured |
| `G_CO2E_PER_KWH` | `494.0` grams CO2e per kWh | illustrative assumption, not measured |
| `estimate_not_measurement` | `true` | emitted on every success envelope |

## 2. Declared ceilings (inputs to the model, not observations)

| Budget item | Declared ceiling | Rationale / status |
| --- | ---: | --- |
| Transfer envelope for one evidence artefact | **65,536 bytes** | Declared input cap for a single page/artefact estimate; not the measured weight of any page. |
| Energy at that cap | **0.00032768 J** (`3.2768e-4 J`) | Output of the declared model at 65,536 bytes; computed, not metered. |
| CO2e at that cap | **4.4965e-08 g CO2e** | Same estimate at the declared 494 g/kWh grid factor; not a carbon accounting result. |
| Sound budget (`engine/tokens/tokens.json`) | `max-concurrent: 1`, `events-per-window: 3`, `default: silent` | Declared design-token ceilings; advisory semantics, not acoustic measurements. |
| CWV reference thresholds (fs-19 §4 Stage 1) | LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1, TTFB ≤ 800 ms | Recorded as *reference values only*. No tool in this tree measures them; this file claims none of them. |

The 65,536-byte ceiling and the two derived numbers are a **proposed budget for
comparison within `hux.byte-energy.linear` 1.0.0 only**. SWDM/CO2.js numbers from
other models are not comparable, and fs-19 warns that v3→v4 carbon estimates cannot
be compared without re-baselining. No offset narrative is used anywhere here.

## 3. Reproduce every number above

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 scripts/hux_energy.py energy --bytes 65536 --format json
```

That envelope reports `energy_j=0.00032768`, `energy_wh=9.1022e-08`,
`co2e_g=4.4965e-08`, the model name/version, both parameters, and the stamp
`NOT PROVEN — estimate, not measurement; advisory, not a gate` twice. To price a
real file by byte count instead of the declared cap:

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
BYTES=$(wc -c < evidence/live-audit-36.md)
python3 scripts/hux_energy.py energy --bytes "$BYTES" --format json
```

`evidence/live-audit-36.md` is 5,990 bytes at the time of writing; the estimate is
`2.995e-05 J` / `4.11e-09 g CO2e`. Recompute rather than trusting the remembered
figure. The short text form (and the `just` alias) print the same stamp:

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 scripts/hux_energy.py energy --bytes 1024
just verify-energy
```

The leading `energy` token is accepted by `hux_energy.py` so the command reads as
`hux energy ...`; `hux.py` itself does **not** have an `energy` subcommand.

## 4. Reproduce the token ceilings

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
grep -nA3 '"sound-budget"' engine/tokens/tokens.json | head -12
python3 engine/tokens/validate_tokens.py --tokens engine/tokens/tokens.json --css engine/tokens/tokens.css
```

`validate_tokens.py` is an **advisory structural checker** over
`engine/tokens/tokens.json` and its generated `engine/tokens/tokens.css` (7/7 checks
at the time of writing, including "CSS byte-identical to a fresh render"). It does
not measure rendering, sound, attention or human outcomes, and its own stamp says
`NOT PROVEN — advisory, not a conformance claim`.

## Explicit non-claims

- **Not a measurement.** No page was timed, no device was metered, no grid intensity
  was observed, no visitor was sampled. A byte count alone cannot tell you the energy
  a device actually used (device class, network path, render cost and caching matter).
- **Not a gate.** Nothing here fails or passes a build. No CI carbon gate, no LHCI
  assertion and no RUM beacon was added; fs-19's "make budgets enforceable in CI"
  remains a future, human-authorised step that requires tooling this tree does not have.
- **No new vendor choice.** No analytics, no third-party font/CDN, no hosted carbon
  service and no paid tier is introduced by this document.
- **Comparability is bounded.** Numbers are meaningful only inside
  `hux.byte-energy.linear` 1.0.0 with the parameters printed beside them.

*End of budget — `NOT PROVEN — estimate, not measurement; advisory, not a gate`.*
