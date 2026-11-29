<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Incorporation record X-6 — durable-offline packager

**Date:** 2026-11-29. **Status:** `NOT PROVEN — advisory incorporation evidence`.
This is a record of what was actually written and what was actually run. It is
not a gate result, not a conformance claim and not a measurement claim. No git
operation, credential, network call, corpus edit or other agent's file is part
of this work.

## 1. Source components (URLs cited verbatim)

| Role | Source URL | Mechanism incorporated |
| --- | --- | --- |
| Offline packager | `https://github.com/vite-pwa/vite-plugin-pwa` | Generated manifest + offline service worker |
| Energy vocabulary | `https://github.com/green-software-foundation/if` | Transparent, parameterised energy estimation vocabulary |

Both URLs appear in the header docstring of **both** new scripts and are
guarded by `ProvenanceTest.test_both_source_urls_cited_in_both_script_headers`.
These are the same two candidates as rows C8-01 and C8-04 of
`evidence/component-analysis/slice-8.md`; the mechanisms quoted there are the
ones adopted here. No code was vendored from either repository: no npm package,
no Vite plugin, no Workbox runtime and no `if-run` pipeline is present.

## 2. Mechanisms, adopted and declined

### 2.1 vite-plugin-pwa → `scripts/hux_pwa.py`

- **Adopted:** offline support is a *build artifact generated from one declared
  input*, not a hope that an HTTP cache helps. A manifest and a service worker
  are emitted together, from the same ordered list of local pages.
- **Adopted:** the "what changed" fact is explicit — the worker owns a named,
  versioned cache (`hux-offline-v1`) and removes stale caches on activation
  instead of silently swapping bytes under the reader.
- **Declined, with trade-off:** Workbox, the npm/Vite toolchain, precaching of
  non-HTML assets, and the "new content available" refresh prompt. We accept a
  narrower shell (HTML pages only) to keep the generator stdlib-only, auditable
  and free of dependencies. This is not installability-by-checked-box: no
  icons are emitted, so the manifest is not claimed to be an app-store-grade
  PWA manifest.
- **Hardened beyond the source:** the worker is *cache-only*. Its fetch handler
  responds from the precache for local paths and returns without `respondWith`
  for everything else — there is no network fallback, no remote URL, no
  analytics/telemetry surface and no cross-origin handling. Precache entries are
  validated relative POSIX paths; symlinks are skipped so a link cannot pull a
  file from outside `--site-dir`. Sorted input, fixed identity strings and no
  timestamps make the output byte-deterministic.
- **Status vocabulary:** the stamp
  `NOT PROVEN — generated offline shell, not a verified PWA` is embedded in
  both generated artifacts and on every report line. Generation is not
  verification: no browser was driven and no offline reload was observed.

### 2.2 Impact Framework (`if`) → `scripts/hux_energy.py`

- **Adopted:** a number travels with its *model name, model version and named
  parameters*, so two figures are comparable only within the same model. The
  JSON envelope carries `model`, `parameters`, `input`, `result` and an explicit
  `estimate_not_measurement: true`.
- **Adopted:** the input unit and the output units are named in the field names
  themselves (`J_PER_BYTE_joules_per_byte`, `G_CO2E_PER_KWH_grams_per_kwh`,
  `energy_j`, `energy_wh`, `co2e_g`), following the "a carbon number is
  meaningless without its dimensions" lesson.
- **Declined, with trade-off:** no YAML manifest reader, no plugin pipeline, no
  localhost API server and no hosted endpoint. A byte count plus two overridable
  declared assumptions is a deliberately first-order proxy. It cannot account
  for device class, network path, render cost or cache hits, and the defaults
  are **not calibrated for this project**.
- **Hardened beyond the source:** the stamp
  `NOT PROVEN — estimate, not measurement; advisory, not a gate` appears in
  every output and error path. Nothing here becomes a pass/fail gate and no
  figure may be reported as measured.

## 3. Changes actually made

| Path | Change |
| --- | --- |
| `scripts/hux_pwa.py` | New, stdlib-only. `pwa --site-dir DIR --out DIR` writes `manifest.webmanifest` + `sw.js`. Exit 0 / 2. |
| `scripts/hux_energy.py` | New, stdlib-only. `energy --bytes N [--format json\|text]` with `--j-per-byte` / `--g-co2e-per-kwh` overrides. Exit 0 / 2. |
| `engine/tests/python/test_pwa_energy.py` | New, 10 `unittest` cases: provenance, local-only artifacts, determinism, symlink exclusion, bad-input exits, estimate semantics, linearity, parameter transport. |
| `evidence/component-analysis/incorporated-X6.md` | This record. |
| `evidence/component-analysis/incorporated-X6.md.license` | REUSE sidecar for this record. |

Deliberately **not** changed: `scripts/hux.py` (another agent's entry point),
`mkdocs.yml`, `engine/tokens/tokens.css`, the certified corpus, `justfile`, and
any git index. Both new scripts accept an optional leading `pwa` / `energy`
token so they read as `hux pwa ...` / `hux energy ...` without touching
`hux.py`; wiring them into that aggregate is a separate, human-approved change.

## 4. Acceptance — commands and captured output

Fixture: a temporary directory under `/tmp/opencode` holding exactly two local
HTML pages (`index.html`, `docs/start-here/index.html`) plus a `notes.txt` that
must not be precached. Fixture removed after the run.

```
===== 1) python3 scripts/hux_pwa.py pwa --site-dir SITE --out OUT =====
NOT PROVEN — generated offline shell, not a verified PWA
[hux pwa] site_dir=/tmp/opencode/hux-x6-accept-XAwMA3/site out=/tmp/opencode/hux-x6-accept-XAwMA3/out
[hux pwa] precached 2 local page(s):
[hux pwa]   docs/start-here/index.html
[hux pwa]   index.html
[hux pwa] wrote /tmp/opencode/hux-x6-accept-XAwMA3/out/manifest.webmanifest
[hux pwa] wrote /tmp/opencode/hux-x6-accept-XAwMA3/out/sw.js
[hux pwa] cache-only worker: no network fallback, no remote URL
NOT PROVEN — generated offline shell, not a verified PWA
EXIT=0

===== 2) cat OUT/manifest.webmanifest (excerpt) =====
{
  "background_color": "#f7f7f5",
  "description": "Local, offline-first reading of the evidence corpus.",
  "display": "standalone",
  "lang": "en",
  "name": "HUMANUXUI offline corpus",
  "scope": "./",
  "short_name": "HUX offline",
  "start_url": "./",
  "theme_color": "#1f5f8b",
  "x-hux-generator": "hux_pwa.py",
  "x-hux-precache-count": 2,
  "x-hux-status": "NOT PROVEN — generated offline shell, not a verified PWA"
}

===== 3) OUT/sw.js (precache + fetch handler) =====
var CACHE = 'hux-offline-v1';
var PRECACHE = [
  "docs/start-here/index.html",
  "index.html"
];
...
self.addEventListener('fetch', function (event) {
  var url = new URL(event.request.url);
  if (url.origin !== self.location.origin) { return; }
  var parts = url.pathname.split('/').filter(Boolean);
  var key = parts.join('/') || 'index.html';
  if (PRECACHE.indexOf(key) === -1
      && PRECACHE.indexOf(key + '/index.html') !== -1) {
    key = key + '/index.html';
  }
  if (PRECACHE.indexOf(key) === -1) { return; }
  event.respondWith(
    caches.match(new Request(key)).then(function (cached) {
      return cached || new Response('', { status: 503 });
    })
  );
});

===== 4) python3 scripts/hux_energy.py energy --bytes 2048 --format json (result envelope) =====
{
  "banner": "NOT PROVEN — estimate, not measurement; advisory, not a gate",
  "command": "hux energy",
  "estimate_not_measurement": true,
  "input": { "bytes": 2048 },
  "model": {
    "form": "E_j = bytes * J_PER_BYTE; E_wh = E_j / 3600; M_g = E_wh / 1000 * G_CO2E_PER_KWH",
    "name": "hux.byte-energy.linear",
    "status": "first-order proxy, uncalibrated for this project",
    "version": "1.0.0"
  },
  "parameters": {
    "G_CO2E_PER_KWH_grams_per_kwh": 494.0,
    "J_PER_BYTE_joules_per_byte": 5e-09
  },
  "result": { "co2e_g": 1.405e-09, "energy_j": 1.024e-05, "energy_wh": 2.844e-09 }
}
EXIT=0

===== 5) python3 scripts/hux_energy.py energy --bytes 2048 (text, after cosmetic fix) =====
NOT PROVEN — estimate, not measurement; advisory, not a gate
[hux energy] estimate, not measurement; no meter was read
[hux energy] model=hux.byte-energy.linear version=1.0.0
[hux energy] bytes=2048
[hux energy] J_PER_BYTE=5e-09 G_CO2E_PER_KWH=494
[hux energy] energy_j=1.024e-05 energy_wh=2.844e-09 co2e_g=1.405e-09
[hux energy] comparable only within this model name and version
NOT PROVEN — estimate, not measurement; advisory, not a gate
EXIT=0

===== 6) bad inputs (expect EXIT=2 + stamp) =====
ERROR: site dir is not a directory: /tmp/opencode/hux-x6-accept-XAwMA3/nope
NOT PROVEN — generated offline shell, not a verified PWA
EXIT=2
ERROR: argument --bytes: must be a non-negative integer
NOT PROVEN — estimate, not measurement; advisory, not a gate
EXIT=2

===== 7) forbidden-pattern scan of generated artifacts =====
grep -nE 'https?://|//|fetch\(|gtag|googletagmanager|analytics|tracking|telemetry|sendBeacon' OUT/manifest.webmanifest OUT/sw.js
NO FORBIDDEN PATTERNS FOUND (grep exit=1)

===== 8) determinism: sha256 of two runs =====
040dfc0546cf8d50d2dcbfbcfa02bb752a04a262aa8c46a7e30759a106ff4d49  out/manifest.webmanifest
040dfc0546cf8d50d2dcbfbcfa02bb752a04a262aa8c46a7e30759a106ff4d49  outb/manifest.webmanifest
80e4dcbd9a4b0d2e335b0cc496c5ec7cf9523b96da1ec70b1a0fbdc58921ee6e  out/sw.js
80e4dcbd9a4b0d2e335b0cc496c5ec7cf9523b96da1ec70b1a0fbdc58921ee6e  outb/sw.js

===== 9) python3 -m unittest discover -s engine/tests/python -p 'test_pwa_energy.py' -v =====
test_bad_input_exits_2_with_stamp (test_pwa_energy.EnergyEstimateTest.test_bad_input_exits_2_with_stamp) ... ok
test_deterministic_and_linear_in_bytes (test_pwa_energy.EnergyEstimateTest.test_deterministic_and_linear_in_bytes) ... ok
test_json_envelope_is_estimate_not_measurement (test_pwa_energy.EnergyEstimateTest.test_json_envelope_is_estimate_not_measurement) ... ok
test_parameters_travel_with_the_number (test_pwa_energy.EnergyEstimateTest.test_parameters_travel_with_the_number) ... ok
test_text_output_carries_explicit_denial (test_pwa_energy.EnergyEstimateTest.test_text_output_carries_explicit_denial) ... ok
test_both_source_urls_cited_in_both_script_headers (test_pwa_energy.ProvenanceTest.test_both_source_urls_cited_in_both_script_headers) ... ok
test_bad_input_exits_2_with_stamp (test_pwa_energy.PwaArtifactTest.test_bad_input_exits_2_with_stamp) ... ok
test_generates_stamped_local_only_artifacts (test_pwa_energy.PwaArtifactTest.test_generates_stamped_local_only_artifacts) ... ok
test_only_local_pages_are_precached (test_pwa_energy.PwaArtifactTest.test_only_local_pages_are_precached) ... ok
test_output_is_byte_deterministic (test_pwa_energy.PwaArtifactTest.test_output_is_byte_deterministic) ... ok
----------------------------------------------------------------------
Ran 10 tests in 1.173s
OK
EXIT=0

===== 10) python3 -m py_compile (three new scripts) =====
py_compile EXIT=0
```

## 5. What this evidence does not prove

- No browser was launched: the worker's offline behaviour is generated code and
  a static assertion set, not an observed offline reload. The generated shell
  is NOT PROVEN to work in any specific browser.
- No meter, power analyser or hosted impact service was consulted: every energy
  figure is a declared calculation. Calling it a measurement would be a lie.
- No site build was changed: `mkdocs.yml` still has no manifest or worker. These
  artifacts are opt-in outputs of a new command, not part of the published site
  until a human approves that wiring.

NOT PROVEN — advisory incorporation evidence, not a gate.
