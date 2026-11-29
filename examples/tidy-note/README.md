<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# E-05 — tidy-note local consumer harness

A deliberately tiny consumer of the E-01 engine. Its only job is to prove that
a third party can **import** the published barrel and call the five primitives.
It is not the product, not a demo page, and not a marketing surface. Every value
shown carries the engine's own `NOT PROVEN — advisory, not a validated outcome`
stamp. No user testing or human validation has been run.

## What is here

| File | Role |
| --- | --- |
| `app.js` | The harness logic. Imports the barrel from `../../engine/js/index.js`; never copies a primitive body. |
| `index.html` | The harness markup only. Links `../../engine/tokens/tokens.css` relatively; no other stylesheet. |
| `example.test.mjs` | `node:test` proof of the imports and of each primitive's behaviour. |
| `README.md` | This residue note. |

## Run the proof

From any directory with Node 20 or later, no install and no network:

```sh
node --test examples/tidy-note/example.test.mjs
```

The test imports the real barrel plus the five `*Control` functions from the
engine's primitive files and asserts, among other things, that the default arm
is never the optimistic/person-blaming/timer-driven behaviour.

## Open the harness locally

ES-module imports require an HTTP origin, so serve the repository root with a
local static file server (nothing leaves the machine):

```sh
cd ROOT && python3 -m http.server 8000
# then open http://localhost:8000/examples/tidy-note/index.html
```

Open `?arm=control` to see the negative controls, each labelled with its
control-arm name. The controls are engine code imported directly from the
primitive files and are loaded only in that arm; they never appear in the
default arm and are not a product feature.

## How the primitives are exercised

- **`verifiedCompletion`** — the harness supplies an in-memory adapter. A save
  is "done" only when the write succeeds and a read-back returns the exact
  bytes. A "simulate a read-back mismatch" toggle drives the failure path.
- **`honestProgress`** — the bar is `applied work units / declared total`. A
  large `elapsedMs` is passed in and ignored by the primitive.
- **`symmetricConsent`** — two optional tidies (`trim`, `capitalise`) are
  unchecked by default; the note text is present before the ask; accept and
  reject are equal-weight; withdrawal is in the same place with a local effect.
- **`blamelessError`** — a failed save is attributed to the read-back condition,
  preserves the original note, and offers one next action.
- **`adaptiveDepth`** — a worked example is shown before any success; the
  detail dial (0–3) is user-controlled; annotations fade once a verified save
  has been demonstrated.

## Constraints honoured

No network calls, no CDN, no font or analytics egress, no external stylesheet.
There is no persistence outside the caller-supplied in-memory adapter — no
local or session storage. The harness reimplements none of the primitive
logic; it only supplies adapters and renders the results it gets back. The HTML
is the harness, not the deliverable product, and makes no claim of user
validation.
