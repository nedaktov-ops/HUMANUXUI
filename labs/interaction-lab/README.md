<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-03-20261129 -->

# Interaction lab — NOT PROVEN — advisory, not a validated outcome

**UNVALIDATED — NOT A CLAIM.** This is a runnable product surface for inspecting the
seventeen advisory primitives. It is **not a measurement**, not a user study, not a
score, not a result and not a validated outcome. No human data is collected, no value
is recorded and nothing leaves the device.

## What it is

A single static page whose seventeen panels are mounted by the real runtime
(`engine/js/runtime.js`, `bootHux`) from declarative `data-hux-*` attributes. The lab
contains **no primitive logic of its own** — it delegates entirely to the engine's
barrel and DOM adapters. Every rendered state carries the engine's fixed stamp.

A separate, initially hidden region holds seventeen labelled negative-control
specimens. They use the engine's isolated control arms and are mounted **only** after a
person presses the visible *Enable the labelled negative-control arm* button. They are
deliberately worse examples, provided so a designer can see why the advisory arms are
shaped the way they are. They are never shown by default and never represent an outcome.

## Run it locally

There is no build step, no dependency install and no server requirement. Two options:

**Option A — open the file directly.** Open `index.html` in a modern browser that
supports ES modules. If your browser blocks module imports over `file://`, use Option B.

**Option B — any local static file server** (from the repository root, foreground, then
open the printed local address, e.g. `localhost:8000/labs/interaction-lab/index.html`):

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 -m http.server 8000
```

Press `Ctrl+C` to stop it. The server only serves local files; the page makes no
network request of its own.

**Check it without a browser** (offline, deterministic, zero dependencies, Node >= 20):

```sh
ROOT=/home/nedaktov/Desktop/HUMANUXUI
node --test "$ROOT/labs/interaction-lab/tests/lab.test.mjs"
```

The test uses a fake DOM: no real browser, clock, storage, network or analytics.

## How to operate it

- Tab to any control; all interactive elements are native buttons, checkboxes, textareas
  or focusable regions with visible focus rings.
- Each panel is keyboard operable and announces its state through a polite live region.
- The OS `prefers-reduced-motion` preference is respected; decorative motion is disabled.
- Press the control button to reveal and mount the labelled negative-control arm. Pressing
  it is the only way that arm appears.

## Files

| File | Role |
| --- | --- |
| `index.html` | Static declarative host: 17 default mounts, stamp, banner, hidden control region |
| `lab.js` | Imports `{ bootHux, STAMP }`, boots the default root, wires the explicit control toggle |
| `lab.css` | System-font styling, visible focus, reduced-motion handling |
| `tests/lab.test.mjs` | Fake-DOM test: 17 mounts, control-arm isolation, stamp, claim-token refusal |

## Limits (stated, not claimed)

- No participant, seat, session, baseline, after-value, effect size or sign-off exists here.
- GATE-1 is **NOT GREEN**; this artefact does not run, advance or green any gate.
- No "wow", 100×, accessible, validated, certified or conformance claim is made.
- The site is a demo host only; the lab is the surface, and it is unvalidated by construction.

Trace: HUX-BUILD-M-03-20261129 · NOT PROVEN — advisory, not a validated outcome.
