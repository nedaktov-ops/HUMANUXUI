<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-08-20261129 -->

# hux-engine-js

Importable ESM primitives for the HUMANUXUI Engine v0.1. Residue of the build:
install/import examples only. Not a demo, not a landing page, not an outcome.
Every user-visible result carries the fixed stamp:

`NOT PROVEN — advisory, not a validated outcome`

**UNVALIDATED — NOT A CLAIM.** This page documents the import path that already
runs. It records no measurement and makes no claim.

## Import

Relative import from a local checkout.

> **Updated 2026-11-29.** The former example in this section listed only the
> first five arms (`verifiedCompletion`, `honestProgress`, `symmetricConsent`,
> `blamelessError`, `adaptiveDepth`). That example was stale: the barrel now
> exposes **seventeen** default arms (the original five, eight added later, and
> four incorporated on 2026-11-29). Import the full set you need; the names
> below are the exact barrel exports.

```js
import {
  verifiedCompletion, honestProgress, symmetricConsent, blamelessError,
  adaptiveDepth, protectedAttention, soundBudget, waitQuality,
  recoveryGuarantee, informationScent, localeReadiness, mergeableState,
  consentEffect, consentGate, dntSignal, encodeDelta, trustedPairing,
  CONTROL_ARMS
} from './engine/js/index.js';
```

No build step, no dependencies, no network, no clock and no DOM access at
import. Adapters are supplied by the caller and are never invoked at import.
`CONTROL_ARMS` lists control **names only**; the control implementations live in
the individual primitive files.

### The one-import surface

For a page, import everything from the single entry point `hux.js`:

```js
import { bootHux, STAMP } from './engine/js/hux.js';
// hux.js re-exports the barrel, the DOM mount adapters, bootHux and STAMP.
bootHux();
```

## The seventeen primitives

Each row is one default (advisory) arm exported by `index.js`. The `data-hux`
column is the declarative behaviour value in `runtime.js`; the control column
is the `CONTROL_ARMS` name (test-only, never mounted by default).

| Primitive | `data-hux` | Advisory behaviour | `CONTROL_ARMS` name |
| --- | --- | --- | --- |
| `verifiedCompletion` | `completion` | Done only after a write matches its read-back. | `optimistic-done` |
| `honestProgress` | `progress` | Bar counts declared work units, never elapsed time. | `timer-driven` |
| `symmetricConsent` | `consent` | Value first; accept, reject and withdraw equal and co-located. | `asymmetric-consent` |
| `blamelessError` | `error` | Condition-based copy, a next action, preserved input; no person blame. | `person-blame` |
| `adaptiveDepth` | `depth` | Worked example first; annotations fade on demonstrated success. | `fixed-depth-no-fade` |
| `protectedAttention` | `attention` | Scheduled events respect boundaries; deferred items announced on demand. | `covert-silent-nudge` |
| `soundBudget` | `sound` | Bounded signal budget with a quiet-everything control. | `maximal-manipulative-sound` |
| `waitQuality` | `wait` | Objective latency plus a separate, retrospective rating prompt. | `fake-progress-early-rating` |
| `recoveryGuarantee` | `recovery` | Working actions and preserved input after failure; escalation stays human. | `person-blame-block-no-undo` |
| `informationScent` | `scent` | Advisory flags for vague labels and missing previews. | `vague-labels-no-preview` |
| `localeReadiness` | `locale` | Structural and logical-property checks; no locale hard-coded. | `hard-coded-locale` |
| `mergeableState` | `merge` | Deterministic tagged merge with reported conflicts. | `order-dependent-last-write-wins` |
| `consentEffect` | `consent-effect` | Withdrawal removes declared state through an injected local adapter. | `banner-only-without-withdrawal` |
| `consentGate` | `consent-gate` | Behaviours blocked until an explicit grant; withdraw restores the block. | `allow-all-without-grant` |
| `dntSignal` | `dnt-signal` | Honours GPC/DNT and local opt-out signals. | `ignore-all-opt-out-signals` |
| `encodeDelta` | `delta` | Canonical wire bytes with a byte-for-byte replay check. | `order-dependent-wire-bytes` |
| `trustedPairing` | `pairing` | Trust requires an explicit confirmation naming the remote id. | `auto-trust-without-confirmation` |

`decodeDelta` is the decoder companion of `encodeDelta`; it is reached by
importing `primitives/delta-encoding.js` directly, not from the barrel.

## Calls

Direct calls work without any DOM. These five worked examples are illustrative;
the other twelve arms follow the same "call the exported function with plain
arguments, read the returned result" shape.

```js
// Done only after a write succeeds AND a read-back returns the exact bytes.
const completion = verifiedCompletion({
  write: () => ({ bytes: 'abc' }),
  readBack: () => ({ bytes: 'abc' })
});
// completion.done === true; completion.stop() requires nothing further.

// Value is real units / declared total; elapsed time never drives the bar.
const progress = honestProgress({ units: 10, completed: 3, elapsedMs: 99999 });
// progress.value === 0.3; progress.max === 10.

// Value first; accept and reject have identical weight; one unchecked box
// per optional purpose; withdrawal in the same place, with local effect.
const consent = symmetricConsent({
  purposes: ['notes', 'sync'],
  decisions: { notes: true }
});
// consent.granted = ['notes']; consent.effects.sync.defaultChecked === false.

// Failure attributed to a changeable condition, never a person; input kept.
const error = blamelessError({
  condition: 'the save target is read-only',
  nextAction: 'choose a writable target',
  input: 'draft text'
});

// Worked example first; annotations fade on demonstrated success; user dial.
const depth = adaptiveDepth({ demonstrated: false, level: 2 });
// depth.depth === 2; depth.fade === 0.
```

## Declarative use: `bootHux()` and `data-hux-*`

`bootHux()` mounts every `[data-hux]` host under a root. There is no DOM access
at import; `document` is resolved only when the function is called.

```js
// Mount every [data-hux] element in the document.
bootHux();

// Or scope it to one root element.
const api = bootHux(document.getElementById('lab-root'));

// api = { mount(), destroy(), state(), handles, stamp, root }
// api.stamp === STAMP; api.state() groups each mounted result by behaviour.
```

Forms (all local; no network, storage, clock or analytics is started):

```js
bootHux(root, options);
bootHux({ root, adapters, write, readBack, report, onDone, onDecision,
          storage, control, emit });
bootHux();                       // resolves globalThis.document at call time
```

- `root` may be a `Document` or any element with `querySelectorAll`. If no root
  resolves, `bootHux` throws `TypeError('bootHux requires a root with querySelectorAll')`.
- `options.adapters` overrides mount functions by behaviour name. Every other
  option (`write`, `readBack`, `report`, `onDone`, `onDecision`, `storage`,
  `control`, `emit`) is an optional, caller-supplied hook.
- `emit` receives `mount`, `mount-error` and `destroy` events. Without `emit`, a
  mount error is thrown.
- `destroy()` restores each host's original children; `mount()` is idempotent
  per element.

### Attributes

| Attribute | Meaning |
| --- | --- |
| `data-hux="<behaviour>"` | Selects one of the seventeen behaviours in the table above. An unknown value is skipped. |
| `data-hux-control="true"` | Mounts that behaviour's labelled negative-control arm. Absent/false by default. Also accepts `1`, `yes` or an empty value. |
| `data-hux-stamp` | Written by the runtime from `STAMP` on every mounted host. Do not set it by hand. |
| `data-hux-<option>` | Supplies a primitive argument; the suffix is camel-cased (`data-hux-useful-work` → `usefulWork`). |

Value parsing is deliberately narrow: comma lists and JSON arrays become lists
(`data-hux-purposes`, `data-hux-events`, `data-hux-labels`, `data-hux-updates`,
`data-hux-actions`, `data-hux-boundaries`, `data-hux-registered`,
`data-hux-categories`, `data-hux-urgent`, `data-hux-signals`); JSON objects
become objects (`data-hux-rules`, `data-hux-budget`, `data-hux-context`,
`data-hux-strings`, `data-hux-decisions`, `data-hux-base`, `data-hux-confirmation`);
numbers parse from attribute strings while the literal words `true`/`false`
keep their meaning (`data-hux-useful-work`, `data-hux-start`, `data-hux-end`,
`data-hux-now`, `data-hux-clock`, `data-hux-recurring`). `data-hux-gpc` and
`data-hux-dnt` keep the literal signal form `1`. Unparseable values are ignored,
never guessed at. Caller-supplied options take precedence over attributes.

## Adapters

- `adapters/dom.js` exports one `mount*` function per behaviour (for example
  `mountVerifiedCompletion`, `mountSymmetricConsent`, `mountDelta`). Each
  imports the default arm from `index.js` and the matching control arm from its
  primitive file. A control arm is invoked **only** when `control: true` is
  passed. All rendering is semantic HTML via `textContent`; the adapter does
  not reimplement primitive logic, start a network request, read a clock or
  touch storage.
- `adapters/storage.js` exports `createStorage()` (contract below). It is
  optional: pass it through `bootHux({ storage })` or call it directly and hand
  `write`/`readBack` to `verifiedCompletion`.

## Storage contract

`createStorage()` is an isolated, **on-device, synchronous** key/value store.
It is synchronous because `verifiedCompletion` calls `write()` then `readBack()`
inline and compares the returned bytes; a Promise would compare as `{}` and
could yield a false "done".

```js
import { createStorage } from './engine/js/adapters/storage.js';
import { verifiedCompletion } from './engine/js/index.js';

const s = createStorage();                    // { backend, namespace, write, readBack, clear }
verifiedCompletion({
  write:    () => s.write('answer', payload),
  readBack: () => s.readBack('answer')
});
```

- `createStorage({ namespace = 'hux', prefer = 'indexeddb', indexedDB, localStorage })`.
  `namespace` must be a non-empty string; it prefixes every physical key.
- Backend order is deterministic: `indexeddb` (only when the injected driver
  offers `indexedDB.syncStore(namespace)` → `{ get(k), set(k, v), remove(k) }`),
  then `localStorage`, then an in-process `Map`. An unknown `prefer` is ignored;
  memory is always the final resort. `s.backend` reports which one won.
- `write(key, value)` throws on a non-string key or `undefined`; values must be
  JSON-serialisable. `readBack(key)` returns the value or `undefined`.
  `clear()` removes only keys this instance wrote.
- The stored envelope is `{ hux: 1, value }`; a corrupt payload throws
  `TypeError('storage: corrupt payload')`.
- No remote transport, cloud sync or telemetry is used. Nothing leaves the
  device.

## Negative controls

Each primitive file also exports a `Control`-suffixed arm used only by tests.
Controls are deliberately absent from the barrel; `CONTROL_ARMS` lists their
names, not their implementations. They are mounted only when
`data-hux-control="true"` (or `control: true`) is explicitly set.

```js
import { verifiedCompletionControl } from './engine/js/primitives/verified-completion.js';
// Optimistic "done" with no read-back — test fixture only.
```

## Status

No gate is green by this document. `NOT PROVEN — advisory, not a validated outcome`.
