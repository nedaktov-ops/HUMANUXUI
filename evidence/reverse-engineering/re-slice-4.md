<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Reverse engineering slice 4 — perceptual mechanism and performance cost

**Status: NOT PROVEN — advisory evidence, not a gate.** No engine code was
written, no acceptance command was run, no gate is claimed, no git operation or
credential was used. Every "integration task" below is a proposal only. A check
that cannot run is `NOT PROVEN`, never `PASS`.

**Source and method.** Candidate set is `evidence/research-slice-4.json`
(119 repos, slice 4). Candidate URLs are exactly those present in that file;
no repo was invented. Twenty repository pages were fetched by `webfetch`
(GitHub README/source pages), plus four raw source/doc files for exact
mechanism quotes and one normative MDN page. The full fetch log is at the end.
Four pages carried a material caveat and are labelled in place:
`TanStack/react-virtual` resolves to `TanStack/virtual`; `adobe/spectrum-css`
is read-only archived since 2026-10-13; `microsoft/MixedRealityToolkit-Unity`
is the legacy MRTK v2; `shuding/next-view-transitions` states its own scope
limit. No capability is claimed that was not read on a fetched page.

**What "reverse engineering" means here.** For each item: the *perceptual
mechanism* (what it does to attention, motion comfort, or expectation), the
*stated cost* (bytes, frames, CPU, battery), and the concrete gap in the four
engine files read for this pass — `engine/js/runtime.js`,
`engine/js/primitives/protected-attention.js`,
`engine/js/primitives/sound-budget.js`, `engine/tokens/tokens.css`. Visual
description is deliberately minimal; the unit of value is a mechanism plus
its measurable cost.

**Vision anchor (from `HUMANUXUI Vision.md`, the founding constant).** Each
vision clause is a short application of *"design for humans first … modern
open-source technology serving that goal — never the reverse"* and *"make the
impossible seem like magical … what's been done badly before has to be a
lesson that we have learned from."*

**Engine baseline read for the "gap" column.**
`engine/tokens/tokens.css` is a generated file (header: "generated — do not
hand-edit — regenerate with: python3 render_tokens.py --tokens tokens.json
--out tokens.css"); its `:root` declares `--motion-duration-fast: 120ms`,
`--motion-duration-base: 240ms`, `--motion-easing: cubic-bezier(0.2, 0, 0.2,
1)`, a `--sound-budget-*` family (max-concurrent 1, events-per-window 3,
default silent, mute-control 1, quiet-everything 1, visual-sync 1) and a
`@media (prefers-reduced-motion: reduce)` block that sets durations to `0ms`,
easing to `linear`, transition/animation to `none` — a *rest state*, with no
tone-down substitute and no live OS-preference subscription. Its source is
`engine/tokens/tokens.json` (regenerate through `engine/tokens/render_tokens.py`;
validate through `engine/tokens/validate_tokens.py`). `engine/js/runtime.js`
is a declarative, import-safe, clock-free mount dispatcher: `bootHux(root,
options)` resolves `document` only at call time, mounts `[data-hux]` elements
from a fixed `BEHAVIOURS` map and applies a fixed `STAMP`; it has no frame
loop, no media-query listener, no gesture/transition behaviour and no
self-declared budget. `engine/js/primitives/protected-attention.js` schedules
events at cheap boundaries with `maxPerBoundary: 3`, records suppressed excess
and never emits a silent nudge (`silentNudges === 0`, `manipulation: false`).
`engine/js/primitives/sound-budget.js` enforces one concurrent sound, three
routine sounds per 60 000 ms window, silent-by-default, caller-supplied `now`,
one `QUIET_EVERYTHING` control, `visualSync: true`; it is pure and deterministic.
`engine/js/primitives/adaptive-depth.js` declares `settings.motion: 'os-default'`
but does not read or subscribe to the OS preference. Tests live at
`engine/tests/js/*.test.mjs` using `node:test`.

## Summary index

| ID | Repo (URL from slice 4) | Priority theme | Confidence |
| --- | --- | --- | --- |
| R-01 | https://github.com/mdn/content | Reduced-motion API, tone-down substitute | High |
| R-02 | https://github.com/supunlakmal/hooks | Reduced-motion live listener, SSR-safe default | High |
| R-03 | https://github.com/d3/d3 | Timing/easing, interruptible interpolation | High |
| R-04 | https://github.com/joshwcomeau/react-flip-move | Frame budget, transform-only motion | High |
| R-05 | https://github.com/shuding/next-view-transitions | View-transition opt-in, scope honesty | Medium |
| R-06 | https://github.com/Tonejs/Tone.js | Sound-budget clock, gesture gating | High |
| R-07 | https://github.com/Tonejs/Tone.js | Concurrency = one voice | Medium-high |
| R-08 | https://github.com/ionic-team/capacitor-haptics | Haptics, graceful no-op | High |
| R-09 | https://github.com/shanuNanminda/native_haptics | Haptics amplitude envelope | Medium-high |
| R-10 | https://github.com/supunlakmal/hooks | Haptic budget, cancellation, battery cost | High |
| R-11 | https://github.com/regl-project/regl | Single frame loop, overhead removal | High |
| R-12 | https://github.com/potree/potree | Level of detail, point budget | Medium-high |
| R-13 | https://github.com/hiukim/mind-ar-js | WebGL/WebXR GPU + worker offload | Medium-high |
| R-14 | https://github.com/QwikDev/partytown | Main-thread budget (general offload only) | High |
| R-15 | https://github.com/tbranyen/hyperlist | Render budget, bounded DOM nodes | Medium-high |
| R-16 | https://github.com/ai/size-limit | Time-based budget on low-end device | High |
| R-17 | https://github.com/firefox-devtools/profiler | Frame timing evidence, AT testing | Medium |
| R-18 | https://github.com/adobe/spectrum-css | Token layering, context scoping | Medium |
| R-19 | https://github.com/De-Panther/Simple-WebXR-Teleporter | WebXR comfort, on-demand rendering | Medium |

---

## R-01 — MDN `prefers-reduced-motion`: replace the vestibular trigger, do not only stop it

- **Repo URL:** https://github.com/mdn/content
- **URL fetched:** https://github.com/mdn/content ; https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- **Mechanism / API:** `@media (prefers-reduced-motion: reduce)` with keywords
  `no-preference` (false) and `reduce` (true); `@media (prefers-reduced-motion)`
  is equivalent to `...: reduce`. The recommended pattern is *substitution*
  (scale pulse → opacity dissolve) with the reduced rule placed later in source
  order at equal specificity; `Sec-CH-Prefers-Reduced-Motion` is the related
  client hint. Perceptual mechanism: scaling/panning large objects is a
  vestibular trigger; an opacity-only substitute keeps feedback without the
  trigger. Cost: one extra at-rule and one extra keyframe set; no JS listener
  required for pure CSS.
- **Evidence quote:** "Animations such as scaling or panning large objects can
  be vestibular motion triggers." and "the animation on the box will tone down
  to the dissolve animation, which is a more muted animation that is not a
  vestibular motion trigger."
- **Gap in engine:** `engine/tokens/tokens.css` already has a reduced-motion
  rest state (`0ms`, `linear`, `none`) but no substitute animation and no
  vestibular-trigger taxonomy. `engine/js/runtime.js` has no notion of a
  motion-safe alternative; `adaptive-depth.js` only stores the string
  `'os-default'`.
- **Integration task (target path + code shape):** in
  `engine/tokens/tokens.json` add `motion.reduced-fallback: "opacity-only"`
  and `motion.vestibular-triggers: ["scale", "pan"]`; regenerate
  `engine/tokens/tokens.css` with `engine/tokens/render_tokens.py`, never
  hand-edit it. Shape:
  `@keyframes hux-dissolve { 0%{opacity:1} 50%{opacity:.3} 100%{opacity:1} }`
  plus a later-in-source `@media (prefers-reduced-motion: reduce)` block that
  swaps `animation: pulse ...` for `animation: hux-dissolve ...` and sets
  `--motion-reduced-fallback: opacity-only`. Add one determinism test at
  `engine/tests/js/runtime.test.mjs` asserting the generated CSS still has a
  `reduce` block (text check, not a browser claim).
- **Vision clause:** Honour the human body before the flourish; keep the
  feedback and remove only the trigger — the "100x improved" version of reduced
  motion is a substitute, not a blank page.
- **Confidence:** High (normative MDN source fetched; CSS behavior stable
  since January 2020 per the page).

## R-02 — `usePrefersReducedMotion`: live subscription plus SSR-safe default

- **Repo URL:** https://github.com/supunlakmal/hooks
- **URL fetched:** https://github.com/supunlakmal/hooks ;
  https://raw.githubusercontent.com/supunlakmal/hooks/main/docs/usePrefersReducedMotion.md
- **Mechanism / API:** `usePrefersReducedMotion()` calls
  `window.matchMedia('(prefers-reduced-motion: reduce)')`, initializes state
  synchronously from `matches`, attaches a `change` listener, removes it on
  unmount, and defaults to `false` outside a browser. Perceptual mechanism: the
  preference can change *while the page is open*, so motion policy is a live
  state, not a load-time constant. Cost: one `MediaQueryList` + one listener
  per consumer; SSR-compatible.
- **Evidence quote:** "The hook uses `window.matchMedia('(prefers-reduced-motion:
  reduce)')` to detect the user's preference." and "It adds a listener to the
  media query list to update the state if the user's preference changes while
  the component is mounted." / "In non-browser environments, it defaults to
  `false`."
- **Gap in engine:** `engine/js/runtime.js` resolves `document` at call time but
  never subscribes to media changes; a mount is one-shot with
  `mount()/destroy()`, so a mid-session OS change is invisible.
  `engine/tokens/tokens.css` is static CSS (browser handles the change) but has
  no JS-facing value for primitives to read. `protected-attention.js` and
  `sound-budget.js` have no motion-policy input.
- **Integration task (target path + code shape):** keep the pure primitive
  clock-free; put the DOM subscription in the adapter. Add to
  `engine/js/adapters/dom.js`:
  `export function mountReducedMotion({root, onChange}) { const mq = globalThis.matchMedia?.('(prefers-reduced-motion: reduce)'); ... addEventListener('change', update) ... return {element: root, destroy(){...}, result: { reduced: !!mq?.matches }}; }`
  then add `'motion': 'motion'` to `BEHAVIOURS` and `DEFAULT_MOUNTS` in
  `engine/js/runtime.js` and a `case 'motion'` branch in `argsFor()`. Test at
  `engine/tests/js/dom-adapters.test.mjs` with an injected fake `matchMedia`.
- **Vision clause:** A user's accessibility choice is a continuing conversation,
  not a one-time form field; the system listens.
- **Confidence:** High (raw hook doc fetched; the API is standard `matchMedia`).

## R-03 — d3 easing: time distortion as the control surface

- **Repo URL:** https://github.com/d3/d3
- **URL fetched:** https://github.com/d3/d3 ;
  https://raw.githubusercontent.com/d3/d3-ease/main/README.md ;
  https://raw.githubusercontent.com/d3/d3-transition/main/README.md
- **Mechanism / API:** `d3-ease` treats easing as "distorting time" (slow-in,
  slow-out); `d3-transition` exposes a selection-like interface that
  "smoothly interpolate[s] the DOM from its current state to the desired target
  state over a given duration". Perceptual mechanism: the *shape* of time, not
  just its length, carries the sense of plausibility; interruption means
  interpolation starts from the current state, not the last intended one.
  Cost: a curve function per transition and one interpolation step per frame.
- **Evidence quote:** "Easing is a method of distorting time to control apparent
  motion in animation." / "transitions smoothly interpolate the DOM from its
  current state to the desired target state over a given duration."
- **Gap in engine:** `engine/tokens/tokens.css` has a single
  `--motion-easing: cubic-bezier(0.2, 0, 0.2, 1)` and reduced `linear`;
  `engine/js/runtime.js` has no interruptible transition state, no "current
  state" snapshot beyond `snapshot()/restore()` used by `destroy()`.
  `protected-attention.js` has `tone` policies but no time-shape policy.
- **Integration task (target path + code shape):** add a pure
  `engine/js/primitives/easing-policy.js` (no DOM, no clock):
  `easingPolicy({duration, easing, reduced}) -> {duration: reduced ? 0 : duration, easing: reduced ? 'linear' : easing, interruptible: true, stamp: STAMP}`
  with an `easingPolicyControl` that forces long rising curves (negative
  control, never exported from the barrel). Wire the reduced flag from R-02
  through `engine/js/runtime.js` `argsFor()` into a new `motion` behaviour. Test
  at `engine/tests/js/easing-policy.test.mjs`.
- **Vision clause:** Time is a design material; spend it where it communicates
  state, never where it delays a human.
- **Confidence:** High (two raw READMEs plus repo page fetched).

## R-04 — FLIP: transform-only, and the measured cost of `will-change`

- **Repo URL:** https://github.com/joshwcomeau/react-flip-move
- **URL fetched:** https://github.com/joshwcomeau/react-flip-move
- **Mechanism / API:** FLIP (First-Last-Invert-Play): measure old and new
  positions, invert with `transform: translate`, play with hardware-accelerated
  CSS transforms. Perceptual mechanism: a reorder reads as continuous motion
  instead of removal+insertion. Cost claim is explicit: "60+ FPS hardware-
  accelerated CSS transforms", gzipped "<5kb"; the author measured `will-change`
  at "~0.5ms on a 24-item shuffle" and deliberately did not use it.
- **Evidence quote:** "Exclusive use of hardware-accelerated CSS properties
  (`transform: translate`) instead of positioning properties (`top`, `left`)."
  and "Applying `will-change` too willy-nilly, though, can have an adverse
  effect on mobile browsers, so I have opted to not use it at all."
- **Gap in engine:** `engine/tokens/tokens.css` defines duration/easing but no
  property allow-list and no `will-change` restraint; `engine/js/runtime.js`
  applies `data-hux-stamp` by `setAttribute` but does not constrain what a mount
  may animate. No frame-budget record exists anywhere in the engine.
- **Integration task (target path + code shape):** add to `tokens.json`
  `motion.movable-properties: ["transform","opacity"]`,
  `motion.forced-layer-promotion: false`, `frame-budget.budget-ms: 16.7`;
  regenerate `tokens.css`. Add `engine/js/primitives/frame-budget.js`:
  `frameBudget({elapsedMs, budgetMs, reduced}) -> {decision:'render'|'defer'|'skip', visualSync:true, stamp:STAMP}`
  — deferral, never silent suppression (mirrors `protected-attention.js`'s
  "silent entry, never a silent nudge"). Test at
  `engine/tests/js/frame-budget.test.mjs`.
- **Vision clause:** Smooth is a property of what you animate, not of how much
  you animate; do not buy 0.5 ms by forcing layers on every device.
- **Confidence:** High (repo README fetched; numbers quoted from it, not
  re-measured here).

## R-05 — View Transitions: snapshot-and-morph with an honest scope limit

- **Repo URL:** https://github.com/shuding/next-view-transitions
- **URL fetched:** https://github.com/shuding/next-view-transitions
- **Mechanism / API:** `<ViewTransitions>` wrapper + `<Link>` /
  `useTransitionRouter()` to trigger the CSS View Transitions API on route
  changes. Perceptual mechanism: a single browser-managed snapshot morph makes
  navigation feel continuous without per-element JS animation. Cost: the repo
  itself warns that concurrent rendering, Suspense and streaming are *not*
  covered — a scope boundary, not a performance number.
- **Evidence quote:** "Use CSS View Transitions API in Next.js App Router." and
  "This library is aimed at basic use cases of View Transitions and Next.js App
  Router. With more complex applications and use cases like concurrent
  rendering, Suspense and streaming, new primitives and APIs still need to be
  developed into the core of React and Next.js in the future".
- **Gap in engine:** `engine/js/runtime.js` has no route/navigation hook and no
  capability check; `engine/tokens/tokens.css` has no transition-scope token;
  `adaptive-depth.js` cannot express "one continuous change without a scene".
- **Integration task (target path + code shape):** optional, gated primitive in
  `engine/js/primitives/transition-scope.js`:
  `transitionScope({supported, reduced, concurrent}) -> {mode: reduced ? 'none' : (supported && !concurrent ? 'view-transition' : 'instant'), declaredScope: 'basic-only', stamp:STAMP}`
  and one `case 'transition'` in `engine/js/runtime.js` `BEHAVIOURS`/
  `argsFor()` that refuses `concurrent` inputs rather than guessing. Test at
  `engine/tests/js/transition-scope.test.mjs`.
- **Vision clause:** Borrow the magic only where it is proven; publish the
  boundary next to the feature so no human is surprised by it.
- **Confidence:** Medium (README fetched; browser support and reduced-motion
  interaction not measured here; repo declares its own limit).

## R-06 — Tone.js Transport: sample-accurate time instead of JS callback time

- **Repo URL:** https://github.com/Tonejs/Tone.js
- **URL fetched:** https://github.com/Tonejs/Tone.js
- **Mechanism / API:** `Tone.now()` reads `AudioContext` time; `Tone.getTransport()`
  is a start/stop/loop-able timekeeper; `Tone.Loop((time) => ...)` passes the
  sample-accurate event time into the callback; `Tone.start()` is gesture-gated;
  signals use `rampTo`. Perceptual mechanism: audio that is coupled to an
  explicit clock does not jitter against visual feedback. Cost: an
  `AudioContext`, one loop scheduler, and a mandatory user gesture before any
  sound.
- **Evidence quote:** "Since Javascript callbacks are **not precisely timed**,
  the sample-accurate time of the event is passed into the callback function.
  **Use this time value to schedule the events**." and "Browsers will not play
  *any* audio until a user clicks something".
- **Gap in engine:** `engine/js/primitives/sound-budget.js` accepts a plain
  numeric `now` and `windowMs: 60000`; it has no clock object, no gesture gate,
  no ramp notion. `engine/js/runtime.js` is import-safe and clock-free by design
  — so the clock must stay injected, never read at import.
- **Integration task (target path + code shape):** extend `soundBudget`'s
  options with an injected `clock` and `gesture` field (both caller-supplied,
  default `null`):
  `soundBudget({signals, budget, now, clock, gesture})` — when `gesture !== true`
  and any signal wants sound, emit `{action:'deferred', reason:'awaiting-user-gesture'}`;
  use `clock?.now ?? now` for window math; never call `Date.now()` internally.
  Add `sound-budget.clock: "injected"` and `sound-budget.gesture-required: 1` to
  `tokens.json` and regenerate `tokens.css`. Extend
  `engine/tests/js/sound-budget.test.mjs` with a fake clock.
- **Vision clause:** Sound must arrive exactly when the human expects it, and
  never before they have asked for audio at all.
- **Confidence:** High (repo README fetched; Web Audio timing contract is the
  README's own wording).

## R-07 — Monophony as a budget primitive: one voice, explicit allocation

- **Repo URL:** https://github.com/Tonejs/Tone.js
- **URL fetched:** https://github.com/Tonejs/Tone.js
- **Mechanism / API:** monophonic synths play one note at a time; `Tone.PolySynth`
  wraps a monophonic synth and "automatically handles the note allocation".
  Perceptual mechanism: a single voice prevents overlapping signals from
  becoming an unreadable tone stack; polyphony is a deliberate opt-in with an
  allocation record. Cost: one synth node per voice when polyphony is chosen.
- **Evidence quote:** "All of these instruments are **monophonic** (single
  voice) which means that they can only play one note at a time." and
  "`Tone.PolySynth` … automatically handles the note allocation".
- **Gap in engine:** `sound-budget.js` already sets `maxConcurrent: 1` but its
  `schedule` records only `reason`, not *which* slot/voice was allocated, so a
  consumer cannot show or audit the allocation. `protected-attention.js` has
  `channel: 'explicit'` but no channel-slot id.
- **Integration task (target path + code shape):** in
  `engine/js/primitives/sound-budget.js`, when a signal is admitted add
  `voice: 1` (or the allocated slot index for `maxConcurrent > 1`) and
  `releasedAt: at + durationMs` to the emitted action; when capped, emit
  `voice: null` with the existing `reason`. Keep `counts` and the negative
  control unchanged. Add a test in `engine/tests/js/sound-budget.test.mjs`
  asserting `audible.every(a => a.voice !== null)` and `silent.every(a => a.voice === null)`.
- **Vision clause:** Make the limited resource visible; a human can forgive a
  budget they can see, not one that silently eats their signal.
- **Confidence:** Medium-high (README's monophony/polyphony claim fetched; the
  slot field is our inference, not the repo's API).

## R-08 — Capacitor Haptics: semantic feedback with a guaranteed no-op

- **Repo URL:** https://github.com/ionic-team/capacitor-haptics
- **URL fetched:** https://github.com/ionic-team/capacitor-haptics
- **Mechanism / API:** one cross-platform API: `impact({style: Heavy|Medium|Light})`,
  `notification({type: Success|Warning|Error})`, `vibrate({duration})`,
  `selectionStart/Changed/End()`. Perceptual mechanism: haptics are semantic
  (collision mass, notification type, selection lifecycle), not raw motor
  commands. Cost: on unsupported hardware the promise resolves without
  action — a declared no-op, so no fallback noise and no error path.
- **Evidence quote:** "The Haptics API provides physical feedback to the user
  through touch or vibration." and "On devices that don't have Taptic Engine or
  Vibrator, the API calls will resolve without performing any action."
- **Gap in engine:** no haptics primitive exists. `sound-budget.js` budgets only
  audio channels; `protected-attention.js` treats notification urgency as
  visual/tone; `engine/js/runtime.js` has no `haptic` behaviour; `tokens.css`
  has `--sound-budget-*` but no haptic budget.
- **Integration task (target path + code shape):** create
  `engine/js/primitives/haptic-budget.js` (pure, deterministic):
  `hapticBudget({events, budget, now}) -> {schedule, delivered, suppressed, counts, unsupportedNoOp:true, stamp:STAMP}`
  with defaults `{maxPerWindow: 3, windowMs: 60000, defaultImpact:'Light',
  notificationTypes:['Success','Warning','Error']}` and the same
  "recorded, never covert" rule as `protected-attention.js`. Add
  `haptic-budget.*` tokens in `tokens.json`, regenerate `tokens.css`, add
  `case 'haptic'` to `engine/js/runtime.js` and tests at
  `engine/tests/js/haptic-budget.test.mjs`. The DOM adapter must treat a missing
  vibration API as a no-op, never a thrown error.
- **Vision clause:** Touch feedback should mean something and stay silent when
  the device cannot deliver it — no vibration theatre, no fake affordance.
- **Confidence:** High (README fetched; API surface quoted verbatim).

## R-09 — Amplitude-pattern haptics: shape, not just duration

- **Repo URL:** https://github.com/shanuNanminda/native_haptics
- **URL fetched:** https://github.com/shanuNanminda/native_haptics
- **Mechanism / API:** `vibratePattern({pattern:[0,100,50,200],
  amplitudes:[0,255,0,128], repeat:false})` on Android API 26+, plus iOS/
  Android impact, selection and notification feedback. Perceptual mechanism:
  separate *timing* and *amplitude* arrays let a pattern encode emphasis
  without extra events; `repeat:false` prevents an unintended loop. Cost: a
  native bridge call per pattern and battery draw proportional to total on-time.
- **Evidence quote:** "Custom haptic patterns for Android (API 26+)" and the
  example `await haptics.vibratePattern(pattern: [0, 100, 50, 200],
  amplitudes: [0, 255, 0, 128], repeat: false);`
- **Gap in engine:** `sound-budget.js` has a `tone` policy (`flat-or-falling`,
  `rising`) but no amplitude envelope; `protected-attention.js` has a `tonePolicy`
  but no intensity field; `tokens.css` has no haptic amplitude token.
- **Integration task (target path + code shape):** in the new
  `engine/js/primitives/haptic-budget.js`, accept `envelope: {pattern:number[],
  amplitudes:number[], repeat:boolean}`, validate `amplitudes.length ===
  pattern.length` and clamp each amplitude to `0..255`; reject `repeat:true`
  unless `budget.allowRepeat === true`; emit `totalOnMs` for the budget window.
  Add tokens `haptic-budget.max-on-ms-per-window` in `tokens.json` and a test at
  `engine/tests/js/haptic-budget.test.mjs` for mismatched arrays and repeats.
- **Vision clause:** Give the sense of touch a grammar with emphasis and an end,
  rather than a buzz that never stops.
- **Confidence:** Medium-high (README fetched; the amplitude API is its own
  example; engine adaptation is our design).

## R-10 — Vibration cost: support check, cancel, and battery as a first-class budget

- **Repo URL:** https://github.com/supunlakmal/hooks
- **URL fetched:** https://raw.githubusercontent.com/supunlakmal/hooks/main/docs/useVibration.md
- **Mechanism / API:** `useVibration()` returns `{isSupported, vibrate(pattern),
  cancelVibration()}`; `pattern` is a number (ms) or alternating on/off array.
  Perceptual mechanism: an explicit cancel makes ongoing feedback revocable —
  the touch analogue of the sound budget's `QUIET_EVERYTHING` control. Cost is
  stated by the source: unsupported on many desktops, silent mode may block it,
  excessive use annoys users and drains battery.
- **Evidence quote:** "Excessive use of vibration can be annoying to users and
  drain battery." and "Support for the Vibration API varies across browsers and
  devices (especially desktops)."
- **Gap in engine:** `sound-budget.js` exports `QUIET_EVERYTHING` with
  `effect: 'silence-all-signal-channels'` but there is no equivalent cancel for
  haptics and no energy/cost field. `engine/js/runtime.js` `destroy()` restores
  DOM but cannot cancel an in-flight device effect.
- **Integration task (target path + code shape):** add
  `export const CANCEL_ALL_HAPTICS = Object.freeze({id:'cancel-all-haptics', controls:1, effect:'stop-active-pattern', visibleRecord:true, stamp:STAMP})`
  to `engine/js/primitives/haptic-budget.js`, include it in the returned
  `controls`, and make `engine/js/runtime.js` call the adapter's cancel hook
  from `destroy()` when a `haptic` mount is present. Add `haptic-budget.default:
  "silent"` to `tokens.json`; test cancel-on-destroy at
  `engine/tests/js/haptic-budget.test.mjs`.
- **Vision clause:** The human always has an off switch, and the system admits
  its energy cost in public.
- **Confidence:** High (raw doc fetched; warning quoted verbatim).

## R-11 — regl: one frame loop, shared state removed, overhead compiled away

- **Repo URL:** https://github.com/regl-project/regl
- **URL fetched:** https://github.com/regl-project/regl
- **Mechanism / API:** two abstractions — *resources* (GPU-resident handles) and
  *commands* (complete WebGL state for one draw). `regl.frame(({time}) => ...)`
  wraps `requestAnimationFrame` and handles viewport changes; commands are
  compiled into optimized JS by partial evaluation. Perceptual mechanism: one
  authoritative frame callback keeps motion synchronized instead of many
  competing timers. Cost: the library documents continuous benchmarks, >30 000
  unit tests, and zero dependencies; development-mode validation is stripped
  from production bundles.
- **Evidence quote:** "`regl.frame()` wraps requestAnimationFrame and also
  handles viewport changes" and "`regl` uses dynamic code generation and partial
  evaluation to remove almost all overhead."
- **Gap in engine:** `engine/js/runtime.js` has no frame loop (import-safe,
  call-time `document` only) and no notion of a frame budget; `tokens.css` has
  durations but no `frame-ms`; `sound-budget.js` has a time window but no
  per-frame decision. Nothing coordinates multiple mounts into one frame.
- **Integration task (target path + code shape):** create a pure
  `engine/js/primitives/frame-budget.js` (as in R-04) returning
  `{decision, visualSync, budgetMs, stamp}`, and add a single adapter-level
  `mountFrameLoop({tick, budgetMs})` in `engine/js/adapters/dom.js` that uses one
  `requestAnimationFrame` loop with cleanup. `engine/js/runtime.js` gets one
  optional `frame` option, never an import-time clock. Test the pure primitive
  at `engine/tests/js/frame-budget.test.mjs` and the adapter at
  `engine/tests/js/dom-adapters.test.mjs` with an injected fake rAF.
- **Vision clause:** One heartbeat for the page; every effect borrows the same
  clock instead of shouting over the others.
- **Confidence:** High (README fetched; mechanism is the README's own text).

## R-12 — Potree: level of detail as an explicit point budget

- **Repo URL:** https://github.com/potree/potree
- **URL fetched:** https://github.com/potree/potree
- **Mechanism / API:** WebGL point-cloud renderer with an out-of-core octree and
  level-of-detail selection; examples include a scene of 18 billion points.
  Perceptual mechanism: instead of dropping detail unpredictably, the viewer
  chooses a bounded subset by distance/item budget so the scene remains legible.
  Cost: octree generation is a separate offline step (`PotreeConverter`) and the
  renderer streams only the needed nodes.
- **Evidence quote:** "Potree is a free open-source WebGL based point cloud
  renderer for large point clouds." and "Fast Out-of-Core Octree Generation for
  Massive Point Clouds"; example label "CA13 (18 billion Points)".
- **Gap in engine:** `engine/js/primitives/adaptive-depth.js` has a user-controlled
  `dial` (0–3) but no item budget or LOD contract; `engine/js/runtime.js` mounts
  all matching nodes with no cap; `tokens.css` has `density-level` and
  `density-detail-visible` but no max-node count.
- **Integration task (target path + code shape):** add
  `density.max-visible-nodes` to `tokens.json` and regenerate `tokens.css`;
  create `engine/js/primitives/detail-budget.js`:
  `detailBudget({items, dial, maxVisible, reduced}) -> {visible: items.slice(0, cap), deferred: [...], dial, visualSync:true, stamp:STAMP}`
  with `cap = reduced ? Math.min(maxVisible, dial) : maxVisible`, always
  returning a visible record for deferred items (same discipline as
  `protected-attention.js`). Wire into `adaptive-depth.js` as an optional input
  and test at `engine/tests/js/adaptive-depth.test.mjs`.
- **Vision clause:** When there is too much to show, choose what to show and
  say what was deferred — never hide the omission from the human.
- **Confidence:** Medium-high (repo README fetched; LOD mechanism is inferred
  from the octree/point-budget description, not from source lines read here).

## R-13 — mind-ar-js: GPU/WebGL plus a worker as a declared performance bargain

- **Repo URL:** https://github.com/hiukim/mind-ar-js
- **URL fetched:** https://github.com/hiukim/mind-ar-js
- **Mechanism / API:** browser AR using TensorFlow.js's WebGL backend and a web
  worker; tracking/detection written as custom TFJS ops "like shaders program";
  image and face tracking. Perceptual mechanism: perception work is off the main
  thread and on the GPU so the render loop stays responsive. Cost is stated
  honestly: the development build is ">10Mb" and the README links a hosted
  platform/course (excluded here — see Excluded).
- **Evidence quote:** "Utilize gpu (through webgl) and web worker for performance"
  and "The core detection and tracking algorithm is written with custom
  operations in tensorflowjs. They are like shaders program." / "the development
  build of MindAR is not small (>10Mb)".
- **Gap in engine:** `engine/js/runtime.js` performs all mounts synchronously on
  the main thread with no offload or deferral gate; `sound-budget.js` and
  `protected-attention.js` have no cost field; `tokens.css` has no byte or
  offload threshold.
- **Integration task (target path + code shape):** add
  `budget.offload-threshold-ms` and `budget.max-added-bytes` to `tokens.json`
  (regenerate `tokens.css`); extend `engine/js/runtime.js`'s `bootHux()` options
  with `offload` and a pure `shouldOffload({estimatedMs, addedBytes, budget})`
  helper in `engine/js/primitives/frame-budget.js` returning
  `{offload:boolean, reason, stamp:STAMP}`; non-critical mounts may be deferred
  via `requestIdleCallback` in the adapter, never silently dropped. Test at
  `engine/tests/js/runtime.test.mjs` with an injected idle scheduler.
- **Vision clause:** Immersive work must declare its weight before it asks the
  human's device to carry it.
- **Confidence:** Medium-high (README fetched; engine adaptation is our design,
  not an AR feature port).

## R-14 — Partytown: main-thread budget as a stated philosophy

- **Repo URL:** https://github.com/QwikDev/partytown
- **URL fetched:** https://github.com/QwikDev/partytown
- **Mechanism / API:** lazy-loaded library that relocates resource-intensive
  third-party scripts into a web worker; sync communication bridge back to the
  DOM. Perceptual mechanism: the main thread is reserved for the user's own
  interaction code so input and animation do not queue behind unrelated work.
  Cost: worker + bridge complexity, and the repo warns it is "not guaranteed to
  work in every scenario". **Scope note:** the repo's topic list includes
  `analytics`; that use case is explicitly excluded here. Only the generic
  main-thread-offload mechanism is considered.
- **Evidence quote:** "Partytown is a lazy-loaded library to help relocate
  resource intensive scripts into a web worker, and off of the main thread." and
  "The philosophy is that the main thread should be dedicated to your code".
- **Gap in engine:** `engine/js/runtime.js` is import-safe but mounts every
  `[data-hux]` node in one main-thread pass at boot; there is no `critical`
  flag, no idle/worker deferral and no documented trade-off.
- **Integration task (target path + code shape):** add an optional `critical`
  attribute read in `readAttributes()`/`argsFor()` of `engine/js/runtime.js`
  (`data-hux-critical="true"` defaults critical); non-critical behaviours are
  queued behind an injected `scheduleIdle` adapter function and emit
  `emit({type:'deferral', behaviour, reason:'non-critical-offload'})`, with a
  visible record. Add `budget.main-thread-critical-only: 1` to `tokens.json`;
  test deferral + `destroy()` at `engine/tests/js/runtime.test.mjs`.
- **Vision clause:** The human's input owns the main thread; background work
  waits its turn and says when it did.
- **Confidence:** High (README fetched; the analytics topic is excluded, not
  relied on).

## R-15 — HyperList: a hard bound on rendered nodes

- **Repo URL:** https://github.com/tbranyen/hyperlist
- **URL fetched:** https://github.com/tbranyen/hyperlist
- **Mechanism / API:** virtual scroller with `itemHeight`, `total` and
  `generate(index)`; maps an index to a Y position and renders only visible
  rows; `afterRender` hook; `reverse` for chat/notifications. Perceptual
  mechanism: scroll position stays truthful while DOM size stays constant.
  Cost is explicit: "zero dependencies and well under 300 lines of code sans
  comments"; demo "2 Million Rows" warns data generation may take a minute.
- **Evidence quote:** "With zero dependencies and well under 300 lines of code
  sans comments, it is easy to understand and use." and "Wire up the data to the
  index. The index is then mapped to a Y position in the container."
- **Gap in engine:** `engine/js/runtime.js` mounts all matching nodes with no
  cap; `protected-attention.js` bounds *events per boundary* but not DOM nodes;
  `tokens.css` has `density-row-min` but no max-node budget.
- **Integration task (target path + code shape):** create
  `engine/js/primitives/render-budget.js`:
  `renderBudget({total, viewportRows, overscan, maxNodes}) -> {range:[start,end], rendered: Math.min(total, maxNodes), deferredCount, stamp:STAMP}`
  — pure, no DOM; the adapter supplies `afterRender` as an observable hook (not
  a scroll-linked animation). Add `frame-budget.max-nodes` to `tokens.json`,
  regenerate `tokens.css`, test at `engine/tests/js/render-budget.test.mjs`.
- **Vision clause:** A million records should cost the same as ten to the
  machine and to the attention of the person reading them.
- **Confidence:** Medium-high (README fetched; this is a mechanism transfer,
  not a port of the library).

## R-16 — size-limit: express cost as execution time on a cheap device

- **Repo URL:** https://github.com/ai/size-limit
- **URL fetched:** https://github.com/ai/size-limit
- **Mechanism / API:** CI budget tool with `file`, `webpack`, `time` plugins;
  the time plugin compares local machine performance to a low-priced Android
  device to derive a CPU-throttling rate, then runs headless Chrome to measure
  compile+execute time; limits accept `500 ms` as well as bytes. Perceptual
  mechanism: the budget is expressed in the unit a human waits in, not in kB.
  Cost claim: "Calculations include all dependencies and polyfills".
- **Evidence quote:** "Can calculate **the time** it would take a browser to
  download and **execute** your JS. Time is a much more accurate and
  understandable metric compared to the size in bytes." and "the `time` plugin
  compares the current machine performance with that of a low-priced Android
  devices to calculate the CPU throttling rate".
- **Gap in engine:** no budget is self-declared anywhere in the four files;
  `tokens.css` has durations but no *limit*; `engine/js/runtime.js` emits a
  `mount` event but never records cost; `sound-budget.js` is the only primitive
  with a cap and it caps events, not time.
- **Integration task (target path + code shape):** add a `budget` block to
  `engine/tokens/tokens.json` (`frame-ms: 16.7`, `mount-ms: 50`,
  `haptic-on-ms-per-window: 600`, `added-bytes: 15000`) and regenerate
  `tokens.css`. Add a pure `engine/js/primitives/cost-budget.js`:
  `costBudget({measured, limit, unit}) -> {within:boolean, overBy, stamp:STAMP}`
  and tests at `engine/tests/js/cost-budget.test.mjs`. This is a *declaration*
  of limits, not a claim that the limits are met — any unmeasured value stays
  `NOT PROVEN`.
- **Vision clause:** A budget is a promise to the human's device; publish it as
  a number, then let evidence — not optimism — decide whether it is kept.
- **Confidence:** High (README fetched; exact plugin mechanism quoted).

## R-17 — Firefox Profiler: frame evidence and assistive-technology testing

- **Repo URL:** https://github.com/firefox-devtools/profiler
- **URL fetched:** https://github.com/firefox-devtools/profiler
- **Mechanism / API:** client-side web app that visualizes Gecko/JSON performance
  profiles; React + Redux, entirely client-side; explicit assistive-technology
  test matrix. Perceptual mechanism: frame cost becomes an inspectable artifact
  rather than a feeling; accessibility is verified with real screen readers.
  Cost: the profiler itself is a large app (MPL-2.0, 11 456 commits at fetch) —
  it is a *development* tool, not a runtime dependency to ship.
- **Evidence quote:** "The interface is a web application built using React and
  Redux and runs entirely client-side." and "The Profiler was tested with recent
  versions of the following assistive technology: NVDA … VoiceOver … Orca".
- **Gap in engine:** `engine/evidence-bindings/` has JSON bindings for
  attention/sound/consent/etc. but none for frame or haptic budgets;
  `engine/js/runtime.js` emits mount events but no timing evidence;
  `tokens.css` cannot carry measured results.
- **Integration task (target path + code shape):** add
  `engine/evidence-bindings/frame-budget.json` following the existing binding
  shape (`version`, `label: "NOT PROVEN — advisory evidence, not a gate"`,
  `primitives`, `bindings`), map `frameBudget` and `costBudget` to engine/tests,
  and add a test at `engine/tests/python/test_evidence_map.py`-style validation
  (actually extend `engine/tests/js/frame-budget.test.mjs` with synthetic
  elapsed values). No browser profile is claimed here.
- **Vision clause:** Evidence is a courtesy to the human who has to trust the
  system; include the people using screen readers in that trust.
- **Confidence:** Medium (README fetched; this is an evidence-process proposal,
  not a profiler integration).

## R-18 — Spectrum CSS: context-scoped custom properties (and an archived warning)

- **Repo URL:** https://github.com/adobe/spectrum-css
- **URL fetched:** https://github.com/adobe/spectrum-css
- **Mechanism / API:** token-driven CSS custom properties with context classes
  (`.spectrum`, `.spectrum--light`/`--dark`, `.spectrum--medium`/`--large`) that
  can be nested because custom properties honor the cascade; component-specific
  `--mod` overrides. Perceptual mechanism: theme/scale changes are local to a
  context, so a dark or large-touch island does not force a global rewrite.
  Cost: shipped as individually versioned component packages; the repo itself
  reports lower bundle sizes from this approach. **Warning:** the repo is
  archived and read-only since 2026-10-13 — take the *pattern*, not the dependency.
- **Evidence quote:** "The preferred method of using Spectrum CSS relies on
  custom properties to swap out variables for different themes and contexts."
  and "Because CSS custom properties honor the cascading nature of CSS, you can
  infinitely nest different contexts."
- **Gap in engine:** `engine/tokens/tokens.css` puts everything on `:root` with
  one `@media (prefers-reduced-motion: reduce)` override; there is no scoped
  context for a sub-tree that needs different motion/sound policy, and
  `engine/js/runtime.js` has no per-host policy attribute.
- **Integration task (target path + code shape):** in the generated
  `engine/tokens/tokens.css` (via `tokens.json` + `render_tokens.py`) add a
  `[data-hux-motion="calm"]` context block that overrides
  `--motion-duration-*`, `--motion-easing` and `--motion-reduced-fallback` only
  inside that sub-tree; keep the global reduced-motion block as the outer
  default. `engine/js/runtime.js` already writes `data-hux-stamp`, so a second
  declarative attribute can be read in `readAttributes()` without changing
  `BEHAVIOURS`. Test cascade scoping at `engine/tests/js/runtime.test.mjs`
  (text-level assertion on generated CSS only).
- **Vision clause:** Let a quiet corner stay quiet even when the rest of the
  page is loud — respect is local, not a global switch.
- **Confidence:** Medium (README fetched; pattern transfer only; archived repo
  is not adopted).

## R-19 — Simple WebXR Teleporter: render a preview only while the input is held

- **Repo URL:** https://github.com/De-Panther/Simple-WebXR-Teleporter
- **URL fetched:** https://github.com/De-Panther/Simple-WebXR-Teleporter
- **Mechanism / API:** `VRTeleporter.ToggleDisplay(true)` starts the arc preview
  and updates its path/ground position every fixed update; `Teleport()` moves the
  body on release; `ToggleDisplay(false)` "will turn off renderer and stop
  updating path and ground position". Perceptual mechanism: continuous motion
  exists only for the duration of an intentional input, and the destination is
  committed explicitly on release — a comfort pattern for vestibular-sensitive
  users. Cost: one line renderer + ground check per fixed update while held, and
  zero work otherwise; the repo is a small MIT script with no plug-in
  dependencies (the Unity Asset Store link is excluded — see Excluded).
- **Evidence quote:** "Once `ToggleDisplay(true)` is called, VRTeleporter
  automatically update it's arc path on every fixed update." and "Calling
  `ToggleDisplay(false)` will turn off renderer and stop updating path and ground
  position."
- **Gap in engine:** `engine/js/runtime.js` mounts once at boot and has no
  active/idle gate for an effect; `engine/tokens/tokens.css` has durations but
  no "preview only while held" contract; `sound-budget.js` and
  `protected-attention.js` both record decisions but neither exposes a stop
  signal for an in-progress preview.
- **Integration task (target path + code shape):** create a pure
  `engine/js/primitives/active-preview.js`:
  `activePreview({held, committed, reduced}) -> {render: held && !committed && !reduced, commitOnRelease: !committed && held, visibleRecord:true, stamp:STAMP}`
  and wire it to `engine/js/primitives/frame-budget.js` so a non-rendering
  preview consumes no frame budget. Expose a `case 'preview'` in
  `engine/js/runtime.js` whose adapter calls the stop hook on `destroy()`. Test
  at `engine/tests/js/active-preview.test.mjs`. No scene/shader is added to any
  non-XR kind.
- **Vision clause:** Look only while the human is choosing; stop the moment the
  choice is made — anticipation is a courtesy, not a permanent animation.
- **Confidence:** Medium (README fetched; comfort intent is inferred from the
  display/stop lifecycle, not measured here).

---

## Not integrated (deliberate exclusions)

- Analytics/proprietary/paid: `plausible/analytics`, `offen/offen`,
  `kiprotect/klaro`, and the analytics topic/use case of `QwikDev/partytown`
  and `hiukim/mind-ar-js` hosted offerings. Excluded per task scope and the
  AGENTS.md ban on hosted/per-user analytics and proprietary SaaS paths.
- `TanStack/react-virtual` (fetched; resolves to `TanStack/virtual`): its
  headline "Smooth 60FPS scrolling with sticky items" is scroll-adjacent; this
  track does not adopt scroll-linked motion, so only the bounded-DOM idea from
  R-15 is retained.
- `microsoft/MixedRealityToolkit-Unity` (fetched; legacy MRTK v2): broad XR
  toolkit with eye-tracking heat maps — a telemetry-shaped feature excluded on
  anti-surveillance grounds. Its "Optimize Window … performance optimizations"
  idea is already represented by R-16.
- `adobe/spectrum-css` is used as a pattern only (R-18); the archived dependency
  itself is not adopted.
- No shader or immersive scene is proposed for a non-tech/non-XR kind. WebGL/
  XR findings here are confined to R-11–R-13 and to budget primitives, not to a
  new scene in the engine.

## Fetch log (exact URLs used)

GitHub repo pages fetched (20 distinct pages):
`https://github.com/shuding/next-view-transitions`,
`https://github.com/joshwcomeau/react-flip-move`,
`https://github.com/Tonejs/Tone.js`, `https://github.com/regl-project/regl`,
`https://github.com/De-Panther/Simple-WebXR-Teleporter`,
`https://github.com/ionic-team/capacitor-haptics`,
`https://github.com/potree/potree`, `https://github.com/QwikDev/partytown`,
`https://github.com/tbranyen/hyperlist`,
`https://github.com/TanStack/react-virtual` (resolved to `TanStack/virtual`),
`https://github.com/hiukim/mind-ar-js`,
`https://github.com/firefox-devtools/profiler`, `https://github.com/ai/size-limit`,
`https://github.com/shanuNanminda/native_haptics`,
`https://github.com/mdn/content`, `https://github.com/d3/d3`,
`https://github.com/adobe/spectrum-css`,
`https://github.com/microsoft/MixedRealityToolkit-Unity`,
`https://github.com/felipe-software/react-native-back-gesture`,
`https://github.com/supunlakmal/hooks`.

Raw source/docs fetched:
`https://raw.githubusercontent.com/supunlakmal/hooks/main/docs/usePrefersReducedMotion.md`,
`https://raw.githubusercontent.com/supunlakmal/hooks/main/docs/useVibration.md`,
`https://raw.githubusercontent.com/d3/d3-ease/main/README.md`,
`https://raw.githubusercontent.com/d3/d3-transition/main/README.md`.

Normative page fetched:
`https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion`.

One additional repo page, `https://github.com/felipe-software/react-native-back-gesture`,
was fetched but produced no innovation entry after review: its mechanism
(`useBackGesture({enabled,onBack}) -> {progress, edge}`, with an explicit
"Android 13 and older | No animation; `onBack` still runs" tier) is a direct-
manipulation gesture, not a reduced-motion or frame-budget mechanism, and no
safe integration target exists in the four engine files without adding a new
gesture domain. It is recorded here as fetched-and-not-used rather than
silently dropped.
