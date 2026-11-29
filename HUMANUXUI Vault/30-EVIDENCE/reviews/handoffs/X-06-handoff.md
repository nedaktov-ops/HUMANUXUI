<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# X-06 handoff — durable-offline packager and energy vocabulary

> **Agent ID:** CODE AGENT X-6 (custom recipe: durable-offline packager). **Recorder:** CODE AGENT X-7 (single-surface integrator;
> read-only re-run, no gate, no git, no credential).
> **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate.
> **Gates unchanged:** GATE-1 NOT GREEN / GATE-2 blocked (0/6).
> **SPDX-clean:** every file added or edited by this agent passes
> `python3 -m reuse lint-file <file>` with exit 0; this handoff carries the
> two-line SPDX header on its first lines. Whole-project `reuse lint` is exit 1
> for pre-existing gaps outside this work.

---

## 1. Deliverables (named files only)

- `scripts/hux_pwa.py` — generates a manifest and a cache-only, versioned service worker from local HTML pages only.
- `scripts/hux_energy.py` — parameterised, declared-model byte-count estimate that refuses to call itself a measurement.
- `engine/tests/python/test_pwa_energy.py` — ten unittest gates.
- `evidence/component-analysis/incorporated-X6.md` — incorporation record (source URLs `https://github.com/vite-pwa/vite-plugin-pwa`, `https://github.com/green-software-foundation/if`).
- Invocable from `hux verify` (with a tiny /tmp/opencode fixture) and from `just verify-pwa` / `just verify-energy` by X-7.

## 2. Acceptance commands and raw output (read-only re-run, 2026-11-29)

The blocks below are the unedited stdout/stderr of commands actually run in the
project root. No output was reconstructed or invented; the exit codes were
observed. The PWA excerpt is the exact stdout captured during the X-7 `hux verify` re-run.

```
$ python3 -m unittest discover -s engine/tests/python -p 'test_pwa_energy.py'
..........
----------------------------------------------------------------------
Ran 10 tests in 1.130s

OK
EXIT=0

$ python3 scripts/hux_energy.py --bytes 1024
NOT PROVEN — estimate, not measurement; advisory, not a gate
[hux energy] estimate, not measurement; no meter was read
[hux energy] model=hux.byte-energy.linear version=1.0.0
[hux energy] bytes=1024
[hux energy] J_PER_BYTE=5e-09 G_CO2E_PER_KWH=494
[hux energy] energy_j=5.12e-06 energy_wh=1.422e-09 co2e_g=7.03e-10
[hux energy] comparable only within this model name and version
NOT PROVEN — estimate, not measurement; advisory, not a gate
EXIT=0

$ python3 scripts/hux_pwa.py --site-dir /tmp/opencode/hux-pwa-fixture --out /tmp/opencode/hux-pwa-out
NOT PROVEN — generated offline shell, not a verified PWA
[hux pwa] site_dir=/tmp/opencode/hux-pwa-fixture out=/tmp/opencode/hux-pwa-out
[hux pwa] precached 1 local page(s):
[hux pwa]   index.html
[hux pwa] wrote /tmp/opencode/hux-pwa-out/manifest.webmanifest
[hux pwa] wrote /tmp/opencode/hux-pwa-out/sw.js
[hux pwa] cache-only worker: no network fallback, no remote URL
NOT PROVEN — generated offline shell, not a verified PWA
EXIT=0

```

## 3. Honest limits

These are offline deterministic implementation checks, not human-outcome,
conformance, accessibility, energy-measurement or gate evidence. No gate was
advanced, no corpus/canon file was edited, no credential or git write was made,
and no dependency or hosted service was introduced. Approval stays with the
human owner. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of X-06-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
