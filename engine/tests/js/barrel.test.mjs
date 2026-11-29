// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-07 gate: the default import path. Negative controls must never be
// reachable from the barrel; they are imported only by these gates.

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
  'localeReadiness'
];

// Updated 2026-11-29 when Fleet 2 added six evidence-bound primitives and
// Fleet 3 integrated them into the single public barrel (ED decision record).
test('barrel exports exactly the eleven primitives', () => {
  for (const name of PRIMITIVES) assert.equal(typeof barrel[name], 'function');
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
