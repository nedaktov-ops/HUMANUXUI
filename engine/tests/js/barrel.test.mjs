// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-07 gate: the default import path. Negative controls must never be
// reachable from the barrel; they are imported only by these gates.
//
// Updated 2026-11-29 (X-7 single-surface integrator): the barrel now exposes
// the real thirteen-primitive surface. The earlier eleven-name list was stale
// once mergeableState (X-2) and consentEffect (X-3) were integrated; this is a
// factual correction, not a gate change.

import test from 'node:test';
import assert from 'node:assert/strict';

import * as barrel from '../../js/index.js';

const PRIMITIVES = [
  'verifiedCompletion',
  'honestProgress',
  'symmetricConsent',
  'blamelessError',
  'adaptiveDepth',
  'protectedAttention',
  'soundBudget',
  'waitQuality',
  'recoveryGuarantee',
  'informationScent',
  'localeReadiness',
  'mergeableState',
  'consentEffect'
];

test('barrel exports exactly the thirteen primitives', () => {
  assert.equal(PRIMITIVES.length, 13);
  for (const name of PRIMITIVES) assert.equal(typeof barrel[name], 'function', name);
  assert.deepEqual(Object.keys(barrel).sort(), [...PRIMITIVES, 'CONTROL_ARMS'].sort());
});

test('barrel exposes only control-arm NAMES, never a control implementation', () => {
  assert.deepEqual(Object.keys(barrel.CONTROL_ARMS).sort(), [...PRIMITIVES].sort());
  assert.equal(Object.freeze(barrel.CONTROL_ARMS) === barrel.CONTROL_ARMS, true);
  assert.equal(Object.keys(barrel).some((name) => name.endsWith('Control')), false);
  for (const name of PRIMITIVES) {
    assert.equal(typeof barrel.CONTROL_ARMS[name], 'string');
  }
});

test('the two integrated controls keep their isolated negative-arm names', () => {
  assert.equal(barrel.CONTROL_ARMS.mergeableState, 'order-dependent-last-write-wins');
  assert.equal(barrel.CONTROL_ARMS.consentEffect, 'banner-only-without-withdrawal');
});
