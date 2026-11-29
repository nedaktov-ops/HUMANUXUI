<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Slice 4 — component analysis: motion, immersion, budgeted feedback

**Status: NOT PROVEN — advisory evidence, not a gate.** No code was written, no
acceptance command below was run, no gate is claimed, no credential or git
operation was used. This document proposes work; it does not certify it.

**Source and method.** Candidate set is `evidence/github-slice-4.json` (139
repos). URLs used are exactly those in that file. Fourteen repo pages were
verified by webfetch (the assigned maximum was 15); one component (C-14) rests
on the slice summary alone and is marked accordingly. No capability is claimed
that was not either read on the repo page or read in the slice file. Competitors
that are paid, proprietary, AGPL/commercial dual-licensed, or analytics were
excluded (see §Excluded).

**Vision anchor (from `HUMANUXUI Vision.md`, the founding constant).** Every
"vision clause" below is a short application of: *"design for humans first …
modern open-source technology serving that goal — never the reverse"* and *"make
the impossible seem like magical … what's been done badly before has to be a
lesson that we have learned from."*

**Engine baseline read for the "our gap" column.**
`engine/tokens/tokens.json` already declares `motion.duration-fast: 120ms`,
`motion.duration-base: 240ms`, `motion.easing: cubic-bezier(0.2,0,0.2,1)`, and
a reduced-motion rest state (`0ms`, `none`, `linear`). It also declares a
`sound-budget` block (max-concurrent 1, 3 events/window, default silent, one
mute control) and `status.attention` tone policy. Runtime primitives exist at
`engine/js/primitives/` — notably `protected-attention.js` (attention delivered
only at cheap boundaries, excess silently *recorded*, never a covert nudge) and
`sound-budget.js` (silent by default, one `QUIET_EVERYTHING` control, caller-
supplied `now`, pure and deterministic). Both are pure, clock-free, DOM-free,
network-free, and stamped `NOT PROVEN`. Tests live at
`engine/tests/js/*.test.mjs` using `node:test`.

## Summary index

| ID | Repo (verified URL from slice 4) | Priority theme | Confidence |
| --- | --- | --- | --- |
| C-01 | https://github.com/mrdoob/three.js | WebGL/WebXR, frame-driven loop | High |
| C-02 | https://github.com/d3/d3-transition | Interruptible motion | High |
| C-03 | https://github.com/zingchart/zingtouch | Gesture lifecycle, forgiveness | High |
| C-04 | https://github.com/sunilanumolu/react-native-adaptive-haptics | Haptics, reduced-motion respect, pre-warm | High |
| C-05 | https://github.com/LChouRepo/MotionCalm | Motion sickness, asymmetric smoothing | High |
| C-06 | https://github.com/bvaughn/react-window | Render budget, fidelity degradation | High |
| C-07 | https://github.com/GoogleChrome/workbox | Local-first asset policy | Medium-high |
| C-08 | https://github.com/focus-trap/focus-trap | Focus handoff, attention protection | High |
| C-09 | https://github.com/sveltejs/svelte | Compile-time guarantees, small runtime | High |
| C-10 | https://github.com/tsparticles/tsparticles | Explicit pause control, opt-in heaviness | High |
| C-11 | https://github.com/adityareddy-dev/react-inp-blame | INP attribution, self-declared cost | High |
| C-12 | https://github.com/siddharthkp/bundlesize | Byte budget as an enforced number | Medium |
| C-13 | https://github.com/iamhosseindhv/notistack | Bounded queue for transient moments | High |
| C-14 | https://github.com/esthor/react-native-swipeable-list | One-shot mount affordance | Medium (slice summary only) |

---

## C-01 — three.js: one frame loop, capability-gated renderer

- **Repo URL:** https://github.com/mrdoob/three.js
- **What it does:** A MIT-licensed JavaScript 3D library. Verified from the repo
  page: WebGL and WebGPU renderers, SVG/CSS3D renderers as addons, an `examples`
  tree, and repository topics including `webgl`, `webgl2`, `webgpu`, `webxr`,
  `virtual-reality`, `augmented-reality` and `webaudio`. The README's canonical
  example drives motion with `renderer.setAnimationLoop(animate)` and passes a
  monotonic `time` into the animation function.
- **Superior mechanism:** All motion is driven by **one animation loop with a
  supplied time value**, so movement is frame-rate independent and there is a
  single place to pause or tear down. Renderer choice is a declared capability
  (WebGL vs WebGPU, addon renderers) rather than an implicit global. WebXR and
  Web Audio live under the same capability surface, not in ad-hoc per-component
  code.
- **Our gap:** `tokens.json` has durations and easing but no runtime loop
  primitive, no frame-time contract, and no rule that a scene may only be
  mounted for a tech/gaming/software kind. `protected-attention.js` and
  `sound-budget.js` are pure precisely because they take `now` from the caller;
  the motion layer has no equivalent.
- **Concrete code task (proposed):** Add `engine/js/primitives/motion-loop.js`
  exporting a pure `motionLoop({ frames, now, reduced })` that returns a
  deterministic frame schedule (no `requestAnimationFrame` at import, no clock
  read) and a `reduced: true` path that returns the final state only. Add
  `engine/js/primitives/scene-gate.js` that refuses a scene/shader mount unless
  the caller supplies `kind` in `tech|gaming|software`. Add tests
  `engine/tests/js/motion-loop.test.mjs` and
  `engine/tests/js/scene-gate.test.mjs`. Wire both into the barrel at
  `engine/js/index.js` **only** after tests pass.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/motion-loop.test.mjs engine/tests/js/scene-gate.test.mjs`
- **Vision clause:** "Make the impossible seem like magical" — but the gate
  keeps technology serving the human goal, never a shader on a page that has no
  reason for one.
- **Confidence:** High for topics, renderers and `setAnimationLoop` with a
  `time` argument (read directly on the repo page). The specifics of the WebXR
  and Web Audio APIs were **not** inspected; only the declared topics are
  claimed.

## C-02 — d3-transition: retarget from the current state

- **Repo URL:** https://github.com/d3/d3-transition
- **What it does:** ISC-licensed animated transitions for D3 selections. The
  README's definition, verified: "A transition is a selection-like interface
  for animating changes to the DOM. Instead of applying changes
  instantaneously, transitions smoothly interpolate the DOM from its current
  state to the desired target state over a given duration."
- **Superior mechanism:** The starting point of an animation is the **current
  rendered state**, not a remembered origin. A repeated interaction therefore
  bends toward the new target instead of snapping back to frame zero. That is
  the whole trick behind interaction that feels responsive under rapid input.
- **Our gap:** Motion tokens say *how long* and *with what easing*, but nothing
  in `engine/js/primitives/` implements a retargetable transition, and nothing
  states what "reduced motion" does to an in-flight change (rest state exists as
  `0ms`/`none`, but there is no rule that reduced motion jumps to the *target*).
- **Concrete code task (proposed):** Add
  `engine/js/primitives/interruptible-transition.js` — a pure function taking
  `{ from, to, now, startedAt, duration, easing, reduced }` and returning
  `{ value, done, reason }`; when `reduced` is true it returns `to` immediately
  with `reason: 'reduced-motion-target-rest'`. Add
  `engine/tests/js/interruptible-transition.test.mjs` covering retarget
  mid-flight and both rest paths.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/interruptible-transition.test.mjs`
- **Vision clause:** "Challenge dogma … re-imagine the way we interact" — a
  control that answers *now*, without a snap-back, is the small detail that
  makes an interface feel alive.
- **Confidence:** High for the quoted definition (read on the repo page). The
  "no snap-back" consequence is a direct reading of "from its current state",
  not a separately verified API claim.

## C-03 — ZingTouch: gesture lifecycle and human forgiveness

- **Repo URL:** https://github.com/zingchart/zingtouch
- **What it does:** MIT, dependency-free JavaScript touch-gesture library.
  Verified: gestures `tap`, `swipe`, `distance`, `pan`, `rotate`; configurable
  sensitivity (`maxDelay`, `numInputs`, `tolerance`, `escapeVelocity`,
  `maxRestTime`, `threshold`); a `Region` construct with `start`/`move`/`end`
  lifecycle hooks for custom gestures; and `bindOnce`/`unbind`/`register`.
- **Superior mechanism:** Two ideas worth stealing. First, a **gesture is a
  lifecycle**, not a pile of listeners — `start`/`move`/`end` lets a gesture be
  composed and cancelled cleanly. Second, **forgiveness by geometry**: put the
  `Region` on the parent so a swipe that began on the target can end 10–50px
  outside it and still count. The README states the reason plainly: "humans
  aren't perfect." It also documents the pitfall — bind to a non-mutating
  ancestor and mutate the target in the callback.
- **Our gap:** `engine/js/adapters/dom.js` has no gesture lifecycle, no
  tolerance budget, and no concept of a protected region. A control that
  requires pixel-perfect release is a human-first failure.
- **Concrete code task (proposed):** Add
  `engine/js/primitives/gesture-lifecycle.js` — a pure recognizer that accepts
  `{ points, region, gesture, tolerance, escapeVelocity }` and returns
  `{ phase, recognized, reason }` with explicit `cancelled` handling; no DOM or
  listener registration at import. Add
  `engine/tests/js/gesture-lifecycle.test.mjs` including the "ends outside the
  bound target but inside the region" case and a mid-gesture mutation case.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/gesture-lifecycle.test.mjs`
- **Vision clause:** "A real understanding of what humans don't like to
  experience" — forgiving geometry is that understanding made executable.
- **Confidence:** High (lifecycle, options, Region forgiveness and the pitfall
  all read on the repo page).

## C-04 — react-native-adaptive-haptics: semantic feedback with an off switch

- **Repo URL:** https://github.com/sunilanumolu/react-native-adaptive-haptics
- **What it does:** MIT React Native haptics library. Verified from the README:
  semantic API (`impact('light')`, `success()`, `warning()`, `error()`,
  `selection()`) with the tagline "Write what you mean, not how to do it";
  `prepare()` pre-warms generators to remove ~5–15 ms cold-start latency;
  platform mapping to a manually tuned Android waveform fallback table;
  `.ahap` support; `getCapability()`; `supportsHaptics()`; a single
  `setEnabled(false)` in-app mute; and an Accessibility section stating it
  respects Reduce Motion, System Haptics and Vibration settings.
- **Superior mechanism:** A **semantic vocabulary plus a degrade matrix plus one
  kill switch.** The caller never names a hardware primitive; the library maps
  intent to the best local primitive, degrades iOS-only styles on Android with
  tuned (not guessed) timings, pre-warms before the moment of need, and exposes
  one explicit mute. Reduced motion suppresses custom patterns rather than
  merely shortening them.
- **Our gap:** `sound-budget.js` already has a single `QUIET_EVERYTHING` control,
  a default-silent channel and budget caps — the right shape. What is missing
  is a semantic event vocabulary shared by sound and haptics, a capability/
  degrade record, a pre-warm concept, and haptic tokens. The engine currently
  has no haptic budget block at all.
- **Concrete code task (proposed):** Add
  `engine/js/primitives/feedback-vocabulary.js` — a pure map from intents
  (`selection`, `impact-light`, `success`, `warning`, `error`) to
  `{ channel, tone, reducedMotionAction, capabilityRequired }`, reusing the
  `quietEverything` contract from `sound-budget.js`. Add a `haptic-budget`
  block to `engine/tokens/tokens.json` (max-concurrent 1, default silent, one
  mute control) and regenerate `engine/tokens/tokens.css` with the existing
  renderer — never hand-edit the projection. Add
  `engine/tests/js/feedback-vocabulary.test.mjs`.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/feedback-vocabulary.test.mjs && just verify-tokens`
- **Vision clause:** "Design for humans first" — feedback you can mean, and
  silence you can demand with one control, is the opposite of a nudging machine.
- **Confidence:** High for every listed API and accessibility claim (read on the
  repo page). Caution recorded: the repo shows 1 star / 0 forks, so it is a
  pattern source, not a dependency to adopt.

## C-05 — MotionCalm: an intensity model with asymmetric smoothing

- **Repo URL:** https://github.com/LChouRepo/MotionCalm
- **What it does:** MIT Windows overlay that reduces motion sickness in
  first-person games. Verified from the README: dynamic field-of-view edge mask
  plus fixed reference dots; input from mouse/keyboard/controller and optional
  screen-motion detection; an **intensity model** where each source maps to
  0–1, the maximum wins, and the result is smoothed (~0.1 s to appear, ~0.5 s to
  fade); a click-through Direct3D 11 window that "presents only when something
  changes"; pure intensity logic in `src/model/`; no injection, no memory
  reading; 1–2% of one CPU core.
- **Superior mechanism:** Three transferable mechanisms. (1) Multiple motion
  signals collapse to **one bounded intensity by maximum-wins**, so competing
  sources cannot stack into a storm. (2) **Asymmetric attack/release** — fast
  onset, slow fade — matches how the eye actually recovers. (3)
  **render-on-change** rather than render-every-frame is a performance budget
  enforced by construction.
- **Our gap:** `tokens.json` defines one symmetric easing for everything and a
  reduced-motion rest of zero. There is no intensity primitive, no notion of
  attack vs release, and no "present only when changed" policy. `adaptive-depth.js`
  adjusts density/detail but does not model motion sickness as a failure mode.
- **Concrete code task (proposed):** Add
  `engine/js/primitives/motion-intensity.js` — pure `{ sources, now, attackMs,
  releaseMs } -> { intensity, changed, reason }`, maximum-wins, no clock at
  import, `changed: false` short-circuit. Add `motion.attack-ms: 100` and
  `motion.release-ms: 500` to `engine/tokens/tokens.json`, regenerate
  `tokens.css`, and add `engine/tests/js/motion-intensity.test.mjs` asserting
  the asymmetric curve and the no-change short circuit.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/motion-intensity.test.mjs && just verify-tokens`
- **Vision clause:** "What's been done badly before has to be a lesson" —
  treating cybersickness as a first-class failure is that lesson applied to
  motion design.
- **Confidence:** High for the mask, fixed reference, intensity model, timings,
  render-on-change and CPU figure (all read on the repo page). The repo is
  Windows/C++: **transfer the pattern, not the code**.

## C-06 — react-window: degrade fidelity while the user is moving

- **Repo URL:** https://github.com/bvaughn/react-window
- **What it does:** MIT React components for rendering large lists and grids.
  Verified from the README: only the visible slice renders; `overscanCount`
  renders extra rows to reduce edge flicker; `useIsScrolling` exists "to render
  simplified content in place of rows that are expensive to render"; dynamic
  row heights are measured with `ResizeObserver`; `defaultHeight`/`defaultSize`
  define initial render before measurement.
- **Superior mechanism:** The cost of a view is **decoupled from the size of the
  data**, and during active interaction the library deliberately renders less
  detail. `overscanCount` is a tunable flicker budget rather than an all-or-
  nothing choice. This is performance as a user-experience decision, not a
  benchmark score.
- **Our gap:** `tokens.json` has `density.level`, `density.gap`,
  `density.detail-visible` and `space.target-min`, but no runtime binding from
  "interaction in progress" to "simplified content." The engine has no render-
  cost contract.
- **Concrete code task (proposed):** Add
  `engine/js/primitives/interaction-fidelity.js` — a pure reducer
  `{ scrolling, overscan, detailVisible } -> { renderDetail, rows }` that drops
  detail while interaction is active and restores it on `scrollend` or after a
  supplied idle delay. Bind the token `density.detail-visible` to its output.
  Add `engine/tests/js/interaction-fidelity.test.mjs`.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/interaction-fidelity.test.mjs && just verify-tokens`
- **Vision clause:** "Modern open-source technology serving that goal" —
  smoothness is not decoration; it is the difference between a tool and a
  fight.
- **Confidence:** High (all named APIs and their rationale read on the repo
  page).

## C-07 — Workbox: caching as a declared, reviewable policy

- **Repo URL:** https://github.com/GoogleChrome/workbox
- **What it does:** MIT JavaScript libraries for Progressive Web Apps. Verified:
  service-worker topics (`offline-first`, `service-worker`, `sw-precache`,
  `sw-toolbox`), and the README describes "tools and strategies for efficiently
  caching and serving web assets, managing service workers, and handling
  offline scenarios."
- **Superior mechanism:** Caching is a **named strategy chosen in configuration
  and reviewed like code**, not something that accretes in fetch handlers. The
  policy is visible, testable and changeable in one place.
- **Our gap:** `tokens.json` already states `font_policy: "System font stack
  only — no remote font, no asset fetch"` and an asset policy with no new icon
  or illustration family. Those are prose, not an enforceable decision. The
  engine has no asset-classification primitive.
- **Concrete code task (proposed):** Add `engine/js/primitives/asset-policy.js`
  — a pure classifier `{ url, origin, kind } -> { decision: 'local-first'|'denied', reason }`
  that denies remote fonts and remote icon families by default and records the
  decision. Add `engine/tests/js/asset-policy.test.mjs` covering a remote font,
  a remote icon, and a same-origin asset. **Do not add a service worker, CI
  workflow or lockfile** — Stage 0 forbids them.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/asset-policy.test.mjs`
- **Vision clause:** "Anti-surveillance, local-first" — a declared asset policy
  keeps the page honest about what it fetches.
- **Confidence:** Medium-high. The repository purpose and strategy framing are
  verified from the README and the slice summary; individual strategy names were
  **not** enumerated in the page read, so none are claimed here.

## C-08 — focus-trap: a stack for focus, with timed handoff

- **Repo URL:** https://github.com/focus-trap/focus-trap
- **What it does:** MIT vanilla-JS focus containment. Verified: `Tab`/
  `Shift+Tab` cycle inside the trap; outside clicks blocked; `Escape`
  deactivates; focus returns to the element focused before activation;
  `trapStack` enforces "only one focus trap can be listening at a time" and
  queues nested traps; `pause()`/`unpause()` for traps within traps;
  `checkCanFocusTrap` and `checkCanReturnFocus` accept promises so animated
  dialogs can gate when focus moves; `isolateSubtrees` applies `inert` or
  `aria-hidden` and restores prior state.
- **Superior mechanism:** Focus is a **shared stack with an explicit, promise-
  gated handoff**. Animation is not allowed to steal focus early — the code
  waits for a readiness promise before moving it. Return-to-opener is the
  default, so a closed surface never strands the user.
- **Our gap:** `protected-attention.js` budgets *messages* at cheap boundaries
  but says nothing about *focus*. There is no focus stack, no readiness gate for
  animated surfaces, and no return-to-opener rule.
- **Concrete code task (proposed):** Add
  `engine/js/primitives/focus-handoff.js` — a pure stack reducer
  `{ stack, action, ready, opener } -> { stack, target, reason }` where
  `ready === false` yields `reason: 'waiting-for-cheap-boundary'` and
  deactivation resolves to the stored opener. Add
  `engine/tests/js/focus-handoff.test.mjs` for nested traps, deferred handoff
  and return-to-opener.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/focus-handoff.test.mjs`
- **Vision clause:** "Protect finite attention" — the handoff is the moment a
  magical interaction either respects the person or hijacks them.
- **Confidence:** High (stack, promise gating, return focus and subtree
  isolation all read on the repo page).

## C-09 — Svelte: move guarantees to compile time, ship less runtime

- **Repo URL:** https://github.com/sveltejs/svelte
- **What it does:** MIT compiler. Verified from the README: "a compiler that
  takes your declarative components and converts them into efficient JavaScript
  that surgically updates the DOM." The slice file additionally records a
  compile-time a11y-warning advantage and a small runtime; the repo page shows a
  `benchmarking/` tree and a `performance-investigation` agent skill.
- **Superior mechanism:** **Prevent the mistake before it ships.** Work and
  checks move to build time, the runtime stays small, and DOM updates are
  surgical rather than whole-tree. Less runtime code means less that can block
  an interaction.
- **Our gap:** `engine/tokens/validate_tokens.py` validates token shape, but
  nothing asserts the *behavioural* invariants the tokens promise: reduced
  motion must be a rest state, no declared loop may exceed 5 s, and no primitive
  may touch the DOM at import time. `barrel.test.mjs` exists but does not assert
  those rules.
- **Concrete code task (proposed):** Extend
  `engine/tokens/validate_tokens.py` to assert
  `motion.reduced.duration-* == 0ms`, `transition == none`, `animation == none`,
  and that any `motion.max-loop-ms` is ≤ 5000. Extend
  `engine/tests/js/barrel.test.mjs` to fail if any module in
  `engine/js/primitives/` references `document` or `window` at top level.
- **Acceptance command (proposed, not run here):**
  `just verify-tokens && node --test engine/tests/js/barrel.test.mjs`
- **Vision clause:** "Never make the same mistakes again" — a check that runs
  before the page exists is worth more than a fix after release.
- **Confidence:** High for the compiler/surgical-DOM characterisation (README)
  and for the existence of a benchmarking tree (repo page). The a11y-warning
  claim comes from the slice's own mechanism note, not the README read here.

## C-10 — tsParticles: a real pause control and opt-in heaviness

- **Repo URL:** https://github.com/tsparticles/tsparticles
- **What it does:** MIT TypeScript particle/confetti/fireworks engine. Verified:
  modular packages (`@tsparticles/engine`, `@tsparticles/slim`, `@tsparticles/all`),
  presets, and runtime `container.play()` / `container.pause()` where the README
  explicitly says "these methods don't change the config so you're safe with all
  your configurations." It also lists a pitfall: "starting with very high
  particle counts before checking FPS."
- **Superior mechanism:** **Pause is a first-class operation that preserves
  configuration**, so a user can stop motion without losing their place. Heavy
  effects are modular and opt-in (`slim` by default), and the documentation
  treats FPS as an input to the design, not an afterthought.
- **Our gap:** There is no pause/resume contract anywhere in `engine/js/primitives/`,
  and no token declaring a maximum loop duration or requiring a pause control
  for anything longer than 5 s. This is the clearest missing piece for the
  "card loops with a pause control" requirement.
- **Concrete code task (proposed):** Add `engine/js/primitives/loop-control.js`
  — pure `{ state, action, elapsedMs, maxMs } -> { state, visible, pauseRequired, reason }`
  with states `running|paused|stopped`, where `pauseRequired` becomes true at
  `maxMs` and `stopped` renders the final rest state. Add `motion.max-loop-ms:
  5000` and `motion.loop-pause-control: 1` to `tokens.json`, regenerate
  `tokens.css`, and add `engine/tests/js/loop-control.test.mjs`. **Default to
  no looping at all** — confetti is not the vision.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/loop-control.test.mjs && just verify-tokens`
- **Vision clause:** "Design for humans first" — a person can always stop the
  motion; nothing stays hidden in the reduced-motion rest state.
- **Confidence:** High for modular packages, play/pause semantics and the FPS
  pitfall (read on the repo page).

## C-11 — react-inp-blame: attribute the delay to the right phase

- **Repo URL:** https://github.com/adityareddy-dev/react-inp-blame
- **What it does:** MIT interaction-attribution tool. Verified: joins browser
  Event Timing and Long Animation Frames to the React fiber tree; the badge
  splits a 400 ms click into ~399 ms in the handler versus a render that landed
  after the screen updated (so INP did not count it); development-only by
  default with explicit production opt-in; badge/panel loaded via `import()`
  only when shown; `target.label` never reads a form field's value; and the
  README publishes its own bundle-cost and per-interaction overhead tables.
- **Superior mechanism:** **Phase attribution plus honest self-cost.** You fix
  the handler when the handler is the problem, instead of optimising a render
  that happened too late to matter. The tool declares what it costs, loads its
  UI lazily, and refuses to read personal data into labels.
- **Our gap:** `honest-progress.js` and `wait-quality.js` model *perceived*
  waiting; nothing records measured interaction cost. `protected-attention.js`
  and `sound-budget.js` are explicitly "recorded, never covert" — that same
  principle has not been extended to performance.
- **Concrete code task (proposed):** Add
  `engine/js/primitives/interaction-cost.js` — a pure reducer accepting measured
  phase durations `{ handlerMs, renderMs, lateRenderMs }` and a `devOnly` flag,
  returning a verdict naming the dominant phase and `recorded: true`; no DOM,
  no clock, no network, no egress. Add an evidence binding at
  `engine/evidence-bindings/interaction-cost.json` and a test at
  `engine/tests/js/interaction-cost.test.mjs`. **Do not adopt the Sentry/OTel/
  GA4 egress paths** documented by that repo.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/interaction-cost.test.mjs`
- **Vision clause:** "Evidence over assertion" applied to interaction — the
  system tells you where the time actually went.
- **Confidence:** High for phase attribution, lazy UI, privacy-safe labels,
  dev-only default and published cost tables (all read on the repo page).

## C-12 — bundlesize: the budget is a number in the repo

- **Repo URL:** https://github.com/siddharthkp/bundlesize
- **What it does:** From the slice file (not webfetched): "Simple CI check that
  fails when a built bundle grows past a configured limit." The slice's own
  mechanism note records npm `0.18.2`, last published 2024-03-15, not formally
  archived, and recommends `size-limit` 14.3.0 instead.
- **Superior mechanism:** A budget that **fails automatically when exceeded** is
  a decision; a budget in a document is a wish. The tool is deliberately small
  and binary — over the number or under it.
- **Our gap:** The engine enforces attention and sound budgets in code and
  tokens, but has no byte budget for `engine/js/` or the generated
  `engine/tokens/tokens.css`. A four-token motion system can quietly become a
  large one.
- **Concrete code task (proposed, post-unfreeze):** Add a standalone checker at
  `scripts/check-engine-budget.sh` with declared KB ceilings for
  `engine/js/primitives/` and `engine/tokens/tokens.css`, and invoke it from the
  existing `verify-tokens` recipe in `justfile`. **No CI workflow and no
  lockfile at Stage 0** (AGENTS.md §3). Do not adopt the stale package itself;
  adopt the budget shape.
- **Acceptance command (proposed, not run here):**
  `bash scripts/check-engine-budget.sh && just verify-tokens`
- **Vision clause:** "What's been done well before needs to be 100x improved" —
  take the enforced-number idea, drop the abandoned implementation.
- **Confidence:** Medium. Repo identity and mechanism come from the slice file;
  the staleness warning is the slice's own note; no webfetch was spent on this
  repo.

## C-13 — notistack: one queue owns the transient moment

- **Repo URL:** https://github.com/iamhosseindhv/notistack
- **What it does:** MIT React snackbar library. Verified: a `SnackbarProvider`
  owns display; `enqueueSnackbar` / `closeSnackbar` (also via `useSnackbar`);
  snackbars can be stacked and queued with "smooth transitions"; v3.x is
  standalone with no Material-UI peer dependency.
- **Superior mechanism:** A transient message is **not** owned by the component
  that fires it. One provider queues, bounds, orders and closes them, so a
  burst of events cannot turn into a pile of simultaneous animations. The
  transition is applied to a managed surface, not improvised per call site.
- **Our gap:** `protected-attention.js` already decides `delivered | deferred |
  silent` with a per-boundary cap, but there is no consumer that holds the
  deferred items and no explicit close. The attention budget currently ends at
  a decision rather than a queue.
- **Concrete code task (proposed):** Add
  `engine/js/primitives/attention-queue.js` — a pure bounded queue that takes
  `protectedAttention(...).schedule`, holds `deferred` items, exposes
  `drain(boundary)` and explicit `close(id)`, and emits a visible record for
  every silent entry. Add `engine/tests/js/attention-queue.test.mjs` covering
  cap overflow, replay at the next cheap boundary, and no silent nudge.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/attention-queue.test.mjs engine/tests/js/protected-attention.test.mjs`
- **Vision clause:** "Protect finite attention" — a queue is how a system keeps
  a promise it deferred, instead of quietly dropping it.
- **Confidence:** High for the provider/queue/stack/close model and standalone
  v3 (read on the repo page). Only the *pattern* is proposed; the React library
  is not a dependency.

## C-14 — swipeable-list: a one-shot affordance on mount

- **Repo URL:** https://github.com/esthor/react-native-swipeable-list
- **What it does:** From the slice summary only (not webfetched): "A swipeable
  FlatList with quick actions and an option to bounce the first row on mount."
- **Superior mechanism:** A **single, optional, one-shot hint** on first mount
  teaches that a row is swipeable, then stops. It is a dealt moment with a
  natural end — the opposite of a perpetual animation asking for attention.
- **Our gap:** The motion tokens have no concept of a one-shot affordance or a
  mount-only budget; `protected-attention.js` has a single-event emphasis rule
  for `status.attention` but no mount-hint primitive.
- **Concrete code task (proposed):** Add
  `engine/js/primitives/mount-hint.js` — a pure function
  `{ seen, reduced, maxOccurrences } -> { show, remaining, reason }` that
  permits at most one hint per surface, returns `show: false` under reduced
  motion, and records the decision. Add
  `engine/tests/js/mount-hint.test.mjs`. Never wire it to a carousel.
- **Acceptance command (proposed, not run here):**
  `node --test engine/tests/js/mount-hint.test.mjs`
- **Vision clause:** "Elegant, intelligent, creative, unseen-before solutions" —
  teach the gesture once, then get out of the way.
- **Confidence:** Medium — grounded strictly in the slice summary; the repo
  page was not fetched (14 of the allowed 15 fetches were used elsewhere). No
  API beyond that summary sentence is claimed.

---

## Excluded (and why)

| Repo / class | Reason |
| --- | --- |
| https://github.com/shipshapecode/shepherd | Verified on its repo page as dual-licensed **AGPL-3.0 + Commercial** ("commercial license required for commercial products"). AGPL-by-default is a stop-and-ask trap under `AGENTS.md` §7 and outside "open source at every layer". |
| https://github.com/matomo-org/matomo , https://github.com/milesmcc/shynet | Analytics — explicitly out of scope for this assignment and a banned class in `AGENTS.md` §7 for the hosted/surveillance variants. |
| `npm` `bundlesize` package itself | Stale per the slice's own note; the **budget pattern** is promoted (C-12), the dependency is not. |
| Any shader/scene for a non-tech page | Forbidden by the motion brief; C-01's code task includes an explicit kind gate. |
| Carousels, tilt, scroll-linked motion | Not promoted; no component above proposes one. |

## Cross-cutting acceptance set for the proposed work

These are the checks the proposed primitives **must satisfy**; none has been
run by this analyst, so all remain `NOT PROVEN`:

- `node --test engine/tests/js/*.test.mjs` — every new primitive has a default
  arm and, where manipulation is conceivable, a named negative control.
- `just verify-tokens` — reduced-motion rest stays `0ms` / `none` / `linear`;
  the generated `tokens.css` matches `tokens.json`.
- `just verify` — the repository gate, run by a human after review; **not**
  claimed here.
- Invariance all new primitives must share: no clock read at import, no DOM at
  import, no network, no global mutable state, and a `NOT PROVEN` stamp.
- Loops: nothing runs past 5 s without a pause control; reduced motion leaves
  nothing hidden.
