// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-07 gate: blamelessError. Default arm vs its named negative arm.
// Offline, deterministic; no DOM, no clock, no network.

import test from 'node:test';
import assert from 'node:assert/strict';

import { blamelessError } from '../../js/index.js';
import { blamelessErrorControl } from '../../js/primitives/blameless-error.js';

const ARGS = {
  condition: 'the save target is read-only',
  nextAction: 'choose a writable target',
  input: 'draft text'
};

test('blamelessError default: condition blamed, input preserved, one next action', () => {
  const result = blamelessError(ARGS);
  assert.equal(result.attribution, 'condition');
  assert.equal(result.personBlame, false);
  assert.equal(result.condition, 'the save target is read-only');
  assert.equal(result.inputPreserved, 'draft text');
  assert.equal(result.nextAction, 'choose a writable target');
  assert.equal(result.nextActionCount, 1);
  assert.match(result.message, /because the save target is read-only/);
  assert.match(result.stamp, /NOT PROVEN/);

  const missing = blamelessError({});
  assert.equal(missing.personBlame, false);
  assert.equal(missing.nextAction, null);
  assert.equal(missing.nextActionCount, 0);
});

test('blamelessError negative arm blames the person; default arm never does', () => {
  const control = blamelessErrorControl(ARGS);
  assert.equal(control.attribution, 'person');
  assert.equal(control.personBlame, true);
  assert.equal(control.inputPreserved, undefined);
  assert.match(control.message, /you made a mistake/i);

  const def = blamelessError(ARGS);
  assert.equal(def.personBlame, false);
  assert.equal(def.attribution, 'condition');
  assert.equal(def.inputPreserved, 'draft text');
  assert.doesNotMatch(def.message, /you made a mistake/i);
});
