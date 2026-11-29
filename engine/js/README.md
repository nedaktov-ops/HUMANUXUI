<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# hux-engine-js

Importable ESM primitives for the HUMANUXUI Engine v0.1. Residue of the build:
install/import examples only. Not a demo, not a landing page, not a validated
outcome. Every user-visible result carries the fixed stamp:

`NOT PROVEN — advisory, not a validated outcome`

## Import

Relative import from a local checkout:

```js
import {
  verifiedCompletion,
  honestProgress,
  symmetricConsent,
  blamelessError,
  adaptiveDepth,
  CONTROL_ARMS
} from './engine/js/index.js';
```

No build step, no dependencies, no network, no clock and no DOM access at
import. Adapters are supplied by the caller and are never invoked at import.

## Calls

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

## Negative controls

Each primitive file also exports a `Control`-suffixed arm used only by tests.
Controls are deliberately absent from the barrel; `CONTROL_ARMS` lists their
names, not their implementations.

```js
import { verifiedCompletionControl } from './engine/js/primitives/verified-completion.js';
// Optimistic "done" with no read-back — test fixture only.
```

## Status

No gate is green by this document. `NOT PROVEN — advisory, not a validated outcome`.
