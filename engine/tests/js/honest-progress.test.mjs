// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-07 gate: honestProgress. Default arm vs its named negative arm.
// Offline, deterministic; no DOM, no clock, no network.

import test from 'node:test';
import assert from 'node:assert/strict';

import { honestProgress } from '../../js/index.js';
import { honestProgressControl } from '../../js/primitives/honest-progress.js';

test('honestProgress default: value is real work units; cancel discards; time is wall-clock only', () => {
  const half = honestProgress({ units: 10, completed: 5, elapsedMs: 9_000_000 });
  assert.equal(half.value, 0.5);
  assert.equal(half.max, 10);
  assert.equal(half.cancelled, false);
  assert.equal(half.elapsedIsWallClockOnly, true);
  assert.match(half.label, /5 of 10 real work units/);
  assert.match(half.stamp, /NOT PROVEN/);

  const sameWork = honestProgress({ units: 10, completed: 5, elapsedMs: 1 });
  assert.equal(sameWork.value, half.value);

  const moreTime = honestProgress({ units: 10, completed: 0, elapsedMs: 99_999_999 });
  assert.equal(moreTime.value, 0);
  assert.equal(moreTime.done, undefined);

  const cancelled = honestProgress({ units: 10, completed: 5, cancelled: true });
  assert.equal(cancelled.value, 0);
  assert.equal(cancelled.cancelled, true);
  assert.equal(cancelled.cancel().discarded, true);
});

test('honestProgress negative arm is timer-driven; default arm is never timer-driven', () => {
  const control = honestProgressControl({ elapsedMs: 100, durationMs: 100 });
  assert.equal(control.value, 1);
  assert.equal(control.timerDriven, true);

  const def = honestProgress({ units: 100, completed: 0, elapsedMs: 100 });
  assert.equal(def.value, 0);
  assert.ok(!('timerDriven' in def));
  assert.equal(def.elapsedIsWallClockOnly, true);
});
