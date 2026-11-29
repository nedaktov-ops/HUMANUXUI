// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-07 gate: the default import path. Negative controls must never be
// reachable from the barrel; they are imported only by these gates.
//
// Updated 2026-11-29 (RE-I7 single-surface integrator): the thirteen-name list
// was stale once the four incorporated reverse-engineering primitives joined
// the one public barrel. Updated again 2026-11-29: the composed single job
// (`oneJob`) is the eighteenth default arm. The real surface is eighteen default
// arms and eighteen control-arm NAMES; `decodeDelta`, `oneJobControl` and the
// other Control arms are reached from primitive files, never from here. This is
// a dated expectation fix, not a gate change.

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
  'consentEffect',
  // Added 2026-11-29 (RE-I7).
  'consentGate',
  'dntSignal',
  'encodeDelta',
  'trustedPairing',
  // Composed single job (2026-11-29).
  'oneJob'
];

test('barrel exports exactly the eighteen primitives', () => {
  assert.equal(PRIMITIVES.length, 18);
  for (const name of PRIMITIVES) assert.equal(typeof barrel[name], 'function', name);
  assert.deepEqual(Object.keys(barrel).sort(), [...PRIMITIVES, 'CONTROL_ARMS'].sort());
  assert.equal('decodeDelta' in barrel, false, 'the decoder companion stays in its primitive file');
  assert.equal('oneJobControl' in barrel, false, 'the optimistic single-job control stays isolated');
});

test('barrel exposes only control-arm NAMES, never a control implementation', () => {
  assert.deepEqual(Object.keys(barrel.CONTROL_ARMS).sort(), [...PRIMITIVES].sort());
  assert.equal(Object.freeze(barrel.CONTROL_ARMS) === barrel.CONTROL_ARMS, true);
  assert.equal(Object.keys(barrel).some((name) => name.endsWith('Control')), false);
  for (const name of PRIMITIVES) {
    assert.equal(typeof barrel.CONTROL_ARMS[name], 'string');
  }
});

test('the incorporated controls keep their isolated negative-arm names', () => {
  assert.equal(barrel.CONTROL_ARMS.mergeableState, 'order-dependent-last-write-wins');
  assert.equal(barrel.CONTROL_ARMS.consentEffect, 'banner-only-without-withdrawal');
  // RE-I7 (2026-11-29).
  assert.equal(barrel.CONTROL_ARMS.consentGate, 'allow-all-without-grant');
  assert.equal(barrel.CONTROL_ARMS.dntSignal, 'ignore-all-opt-out-signals');
  assert.equal(barrel.CONTROL_ARMS.encodeDelta, 'order-dependent-wire-bytes');
  assert.equal(barrel.CONTROL_ARMS.trustedPairing, 'auto-trust-without-confirmation');
  // Composed single job: the name is here; its implementation is not.
  assert.equal(barrel.CONTROL_ARMS.oneJob, 'optimistic-done');
});
