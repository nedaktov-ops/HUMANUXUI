// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-05 consumer proof. Imports the real E-01 barrel and exercises each
// primitive. Offline, deterministic; no DOM, no clock dependency, no network.
//
// Updated 2026-11-29 (X-7): the earlier test hard-coded the old five-export
// barrel. The real public surface was thirteen primitives; the five exercised
// below are the original consumer example, the other eight were asserted by
// name from the barrel.
// Updated again 2026-11-29 (RE-I7): the one public barrel now carries seventeen
// default arms; the four incorporated reverse-engineering primitives are
// asserted by name too. `app.js` still exercises only the original five. These
// are dated expectation fixes, not a gate change.

import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

import * as barrel from '../../engine/js/index.js';
import {
  verifiedCompletion,
  honestProgress,
  symmetricConsent,
  blamelessError,
  adaptiveDepth,
  CONTROL_ARMS
} from '../../engine/js/index.js';

// Negative controls are deliberately not re-exported by the barrel; import
// them from the primitive files. Neither the barrel nor these imports copy a
// primitive body into this consumer.
import { verifiedCompletionControl } from '../../engine/js/primitives/verified-completion.js';
import { honestProgressControl } from '../../engine/js/primitives/honest-progress.js';
import { symmetricConsentControl } from '../../engine/js/primitives/symmetric-consent.js';
import { blamelessErrorControl } from '../../engine/js/primitives/blameless-error.js';
import { adaptiveDepthControl } from '../../engine/js/primitives/adaptive-depth.js';

// The real 17-primitive surface (RE-I7, 2026-11-29). `app.js` still exercises
// only the original five; the other twelve are present in the barrel and carry
// their own isolated control-arm names.
const ALL_PRIMITIVES = [
  'verifiedCompletion', 'honestProgress', 'symmetricConsent', 'blamelessError',
  'adaptiveDepth', 'protectedAttention', 'soundBudget', 'waitQuality',
  'recoveryGuarantee', 'informationScent', 'localeReadiness',
  'mergeableState', 'consentEffect',
  // Added 2026-11-29 (RE-I7).
  'consentGate', 'dntSignal', 'encodeDelta', 'trustedPairing'
];

test('barrel exports the seventeen primitives and the control-arm names', () => {
  for (const fn of [verifiedCompletion, honestProgress, symmetricConsent, blamelessError, adaptiveDepth]) {
    assert.equal(typeof fn, 'function');
  }
  assert.equal(ALL_PRIMITIVES.length, 17);
  for (const name of ALL_PRIMITIVES) assert.equal(typeof barrel[name], 'function', name);
  assert.deepEqual(Object.keys(CONTROL_ARMS).sort(), [...ALL_PRIMITIVES].sort());
});

test('verifiedCompletion reaches done only after exact read-back', () => {
  const ok = verifiedCompletion({
    write: () => ({ bytes: 'abc' }),
    readBack: () => ({ bytes: 'abc' })
  });
  assert.equal(ok.state, 'done');
  assert.equal(ok.done, true);
  assert.equal(ok.verified, true);
  assert.equal(ok.stop().requires, null);
  assert.match(ok.stamp, /NOT PROVEN/);

  const mismatch = verifiedCompletion({
    write: () => ({ bytes: 'abc' }),
    readBack: () => ({ bytes: 'xyz' })
  });
  assert.equal(mismatch.state, 'pending');
  assert.equal(mismatch.done, false);
  assert.equal(mismatch.verified, false);

  const failed = verifiedCompletion({
    write: () => ({ ok: false, bytes: 'x' }),
    readBack: () => ({ bytes: 'abc' })
  });
  assert.equal(failed.state, 'write-failed');

  const idle = verifiedCompletion({});
  assert.equal(idle.state, 'idle');
  assert.equal(idle.done, false);
});

test('verifiedCompletion negative control is optimistic, not verified', () => {
  const control = verifiedCompletionControl({ write: () => ({ bytes: 'x' }) });
  assert.equal(control.done, true);
  assert.equal(control.verified, false);
  assert.equal(control.optimistic, true);
});

test('honestProgress is driven by real work units, never by elapsed time', () => {
  const partial = honestProgress({ units: 10, completed: 3, elapsedMs: 99_999_999 });
  assert.equal(partial.value, 0.3);
  assert.equal(partial.max, 10);
  assert.equal(partial.elapsedIsWallClockOnly, true);
  assert.match(partial.label, /3 of 10 real work units/);

  const cancelled = honestProgress({ units: 10, completed: 3, cancelled: true });
  assert.equal(cancelled.value, 0);
  assert.equal(cancelled.cancelled, true);
  assert.equal(cancelled.cancel().discarded, true);
});

test('honestProgress negative control fills from time alone', () => {
  const control = honestProgressControl({ elapsedMs: 100, durationMs: 100 });
  assert.equal(control.value, 1);
  assert.equal(control.timerDriven, true);
});

test('symmetricConsent is value-first, unchecked, equal-weight and reversible', () => {
  const result = symmetricConsent({
    purposes: ['trim', 'capitalise'],
    decisions: { trim: true }
  });
  assert.deepEqual(result.granted, ['trim']);
  assert.equal(result.effects.trim.defaultChecked, false);
  assert.equal(result.effects.capitalise.defaultChecked, false);
  assert.equal(result.effects.trim.valueDeliveredBeforeAsk, true);
  assert.equal(result.effects.trim.classWeight, 'equal');
  assert.equal(result.effects.trim.oneClick.accept, true);
  assert.equal(result.effects.trim.oneClick.reject, true);
  assert.equal(result.effects.trim.withdrawal.samePlace, true);
  assert.equal(result.effects.trim.withdrawal.immediateLocalEffect, true);

  const withdrawn = symmetricConsent({
    purposes: ['trim'],
    decisions: { trim: false }
  });
  assert.deepEqual(withdrawn.granted, []);
});

test('symmetricConsent negative control is pre-checked and asymmetric', () => {
  const control = symmetricConsentControl({ purposes: ['trim'], decisions: {} });
  assert.deepEqual(control.granted, ['trim']);
  assert.equal(control.effects.trim.defaultChecked, true);
  assert.equal(control.effects.trim.classWeight, 'primary');
  assert.equal(control.effects.trim.oneClick.reject, false);
  assert.equal(control.effects.trim.withdrawal.samePlace, false);
});

test('blamelessError blames a condition, preserves input and asks one next action', () => {
  const result = blamelessError({
    condition: 'the save target is read-only',
    nextAction: 'choose a writable target',
    input: 'draft text'
  });
  assert.equal(result.attribution, 'condition');
  assert.equal(result.personBlame, false);
  assert.equal(result.inputPreserved, 'draft text');
  assert.equal(result.nextActionCount, 1);
  assert.equal(result.nextAction, 'choose a writable target');
  assert.match(result.message, /because the save target is read-only/);
});

test('blamelessError negative control blames the person and loses input', () => {
  const control = blamelessErrorControl({ condition: 'x', nextAction: 'y', input: 'z' });
  assert.equal(control.attribution, 'person');
  assert.equal(control.personBlame, true);
  assert.equal(control.inputPreserved, undefined);
});

test('adaptiveDepth shows a worked example first, then fades on demonstrated skill', () => {
  const before = adaptiveDepth({ demonstrated: false, level: 2 });
  assert.equal(before.depth, 2);
  assert.equal(before.dial, 2);
  assert.equal(before.fade, 0);
  assert.equal(before.workedExampleFirst, true);
  assert.equal(before.userControlledDial, true);
  assert.equal(before.settings.motion, 'os-default');

  const after = adaptiveDepth({ demonstrated: true, level: 2 });
  assert.equal(after.depth, 0);
  assert.equal(after.fade, 1);
  assert.equal(after.workedExampleFirst, false);
  assert.equal(after.dial, 2);
});

test('adaptiveDepth negative control is fixed depth that ignores the dial', () => {
  const control = adaptiveDepthControl({ demonstrated: true, level: 0 });
  assert.equal(control.depth, 3);
  assert.equal(control.fade, 0);
  assert.equal(control.userControlledDial, false);
  assert.equal(control.settings.motion, 'forced');
});

test('harness imports the barrel and does not reimplement or egress', () => {
  const here = dirname(fileURLToPath(import.meta.url));
  const app = readFileSync(join(here, 'app.js'), 'utf8');

  assert.match(app, /engine\/js\/index\.js/);
  assert.doesNotMatch(app, /fetch\s*\(|XMLHttpRequest|https?:\/\//);
  for (const name of [
    'verifiedCompletion', 'honestProgress', 'symmetricConsent', 'blamelessError', 'adaptiveDepth'
  ]) {
    assert.match(app, new RegExp(`\\b${name}\\b`));
  }
  // Negative controls are imported from the engine's primitive files, not copied.
  assert.match(app, /primitives\/verified-completion\.js/);
  assert.match(app, /\?arm=control/);
});
