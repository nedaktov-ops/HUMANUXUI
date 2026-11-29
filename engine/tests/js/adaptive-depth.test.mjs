// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-07 gate: adaptiveDepth. Default arm vs its named negative arm.
// Offline, deterministic; no DOM, no clock, no network.

import test from 'node:test';
import assert from 'node:assert/strict';

import { adaptiveDepth } from '../../js/index.js';
import { adaptiveDepthControl } from '../../js/primitives/adaptive-depth.js';

test('adaptiveDepth default: worked example first, fades on demonstrated skill, user dial', () => {
  const novice = adaptiveDepth({ demonstrated: false, level: 2 });
  assert.equal(novice.depth, 2);
  assert.equal(novice.dial, 2);
  assert.equal(novice.fade, 0);
  assert.equal(novice.workedExampleFirst, true);
  assert.equal(novice.userControlledDial, true);
  assert.equal(novice.settings.motion, 'os-default');
  assert.equal(novice.settings.persistent, true);
  assert.match(novice.stamp, /NOT PROVEN/);

  const skilled = adaptiveDepth({ demonstrated: true, level: 2 });
  assert.equal(skilled.depth, 0);
  assert.equal(skilled.fade, 1);
  assert.equal(skilled.workedExampleFirst, false);
  assert.equal(skilled.dial, 2);
});

test('adaptiveDepth negative arm is fixed/no-fade; default arm never is', () => {
  const control = adaptiveDepthControl({ demonstrated: true, level: 0 });
  assert.equal(control.depth, 3);
  assert.equal(control.fade, 0);
  assert.equal(control.workedExampleFirst, false);
  assert.equal(control.userControlledDial, false);
  assert.equal(control.settings.motion, 'forced');
  assert.equal(control.settings.persistent, false);

  const def = adaptiveDepth({ demonstrated: true, level: 0 });
  assert.equal(def.depth, 0);
  assert.equal(def.fade, 1);
  assert.equal(def.userControlledDial, true);
  assert.equal(def.settings.motion, 'os-default');

  const dialHigh = adaptiveDepth({ demonstrated: false, level: 3 });
  assert.equal(dialHigh.depth, 3); // the dial is honoured, not fixed at 3
});
