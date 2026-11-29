<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-08-20261129 -->

# Run the interaction lab locally

> **UNVALIDATED PROTOTYPE — NOT A CLAIM.** `NOT PROVEN — advisory, not a validated outcome`.
> **No measurement, no validated claim.** The lab is a static inspection surface, not a
> study, a score or a result. No human data is collected and nothing leaves the device.

After this guide you can open the interaction lab on this machine, see all seventeen
advisory primitive panels mounted by the real runtime, and reveal the labelled
negative-control arm on purpose. Every command below is foreground, offline and
deterministic. No external URL, CDN, analytics, dependency install or build step
is involved.

## What the lab demonstrates

`labs/interaction-lab/index.html` is a single static host. Its seventeen panels are
mounted by the engine's real `bootHux()` runtime from declarative `data-hux-*`
attributes; the lab contains **no primitive logic of its own**. It delegates to the
engine barrel and DOM adapters, and every rendered state carries the fixed stamp
`NOT PROVEN — advisory, not a validated outcome`.

Each panel shows one advisory behaviour: verified completion, honest progress,
symmetric consent, blameless error, adaptive depth, protected attention, sound
budget, wait quality, recovery guarantee, information scent, locale readiness,
mergeable state, consent effect, consent gate, DNT signal, delta encoding and
trusted pairing (see the [engine import surface](../../engine/js/README.md) for the
seventeen names and their control arms).

A separate, initially hidden region holds seventeen labelled negative-control
specimens. They use the engine's isolated control arms and are mounted **only**
after a person explicitly asks for them. They are deliberately worse examples,
shown so you can see why the advisory arms are shaped the way they are. They are
never shown by default and are not outcomes.

## Run it locally

There is no build step, no dependency install and no server requirement.

**Option A — open the file directly.** Open `labs/interaction-lab/index.html` in a
modern browser that supports ES modules. If your browser blocks module imports
over `file://`, use Option B.

**Option B — a local static file server.** From the repository root, in the
foreground:

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 -m http.server 8000
```

The server prints a local address; open it in your browser and append
`labs/interaction-lab/index.html` to reach the lab. Press `Ctrl+C` to stop the
server. It serves only local files; the page makes no network request of its own.

**Check it without a browser** (offline, deterministic, zero dependencies, Node >= 20):

```sh
ROOT=/home/nedaktov/Desktop/HUMANUXUI
node --test "$ROOT/labs/interaction-lab/tests/lab.test.mjs"
```

The test uses a fake DOM: no real browser, clock, storage, network or analytics.
It asserts that all seventeen arms mount, that each control arm stays absent
until explicitly enabled, and that no rendered result carries a banned claim token.

## Switch the labelled negative-control arm

1. Load the lab and find the section titled **"Labelled negative-control arm
   (explicit action only)"**. It is hidden on first load, so it is invisible
   until you take this action.
2. Press the button **"Enable the labelled negative-control arm"**.
   `labs/interaction-lab/lab.js` first reveals the hidden `#control-zone` region,
   then calls `bootHux(controlZone)` to mount its hosts. The button becomes
   disabled and the status line reports that the arm was mounted by explicit
   action.
3. Compare the control specimens with their advisory counterparts above. The
   control arms are the labelled failures (for example `optimistic-done` for
   completion or `timer-driven` for progress). A user action anywhere in the lab
   always re-runs the **default** arm, never a control arm.

If you build your own host, the equivalent declaration is to add
`data-hux-control="true"` to a `[data-hux]` element. Absent or false, the
advisory arm mounts; only the literal `true` (also `1`, `yes` or an empty value)
selects the control. `bootHux` writes `data-hux-stamp` from `STAMP` on every
mounted host, control or default.

## Limits — stated, not claimed

- **No measurement, no validated claim.** There is no participant, seat, session,
  baseline, after-value, effect size, sample or sign-off here. Nothing is scored
  and no outcome is reported.
- GATE-1 is **NOT GREEN**. This artefact does not run, advance or green any gate.
- No "wow", 100× or conformance claim is made. No page here claims to be accessible.
- The site is a demo host only; the lab is the surface, and it is `UNVALIDATED — NOT A CLAIM`
  by construction.

Trace: HUX-BUILD-M-08-20261129 · `NOT PROVEN — advisory, not a validated outcome`.
