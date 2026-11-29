// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Hard-moment gate: waitQuality. Objective latency is measured separately from
// the retrospective rating; a rating is asked only after completion.
// Offline, deterministic; no DOM, no clock, no network.
// The primitive is imported directly: the barrel is deliberately left untouched.

import test from 'node:test';
import assert from 'node:assert/strict';

import { waitQuality } from '../../js/primitives/wait-quality.js';
import { waitQualityControl } from '../../js/primitives/wait-quality.js';

const ARGS = { start: 1000, end: 17500, usefulWork: 3, ratingCollected: true };

// Method closures are recreated per call; determinism applies to data outputs.
const dataOnly = (value) => JSON.parse(
  JSON.stringify(value, (_key, v) => (typeof v === 'function' ? undefined : v))
);

test('waitQuality default: objective latency and retrospective rating are separate records', () => {
  const result = waitQuality(ARGS);
  assert.equal(result.objective.latencyMs, 16500);
  assert.equal(result.objective.completed, true);
  assert.equal(result.objective.usefulWorkUnits, 3);
  assert.equal(result.objective.measuredFrom, 'caller-supplied timestamps');
  assert.equal(result.retrospective.ratingValue, null);
  assert.equal(result.retrospective.earlyRating, false);
  assert.equal(result.separateMeasures, true);
  assert.equal(result.fakeProgress, false);
  assert.match(result.stamp, /NOT PROVEN/);
  assert.ok(!('latencyMs' in result.retrospective));
  assert.ok(!('ratingCollected' in result.objective));

  // Useful work never changes the objective measurement.
  const noWork = waitQuality({ ...ARGS, usefulWork: 0 });
  assert.equal(noWork.objective.latencyMs, result.objective.latencyMs);
});

test('waitQuality default: rating is asked only after completion', () => {
  const done = waitQuality(ARGS);
  assert.equal(done.retrospective.ratingCollected, true);
  assert.equal(done.retrospective.askedAfterCompletion, true);
  assert.equal(done.ratingPrompt.askedOnlyAfterCompletion, true);
  const asked = done.ratingPrompt.ask();
  assert.equal(asked.allowed, true);
  assert.equal(asked.asked, true);
  assert.equal(asked.askedAfterCompletion, true);
  assert.equal(asked.reason, null);

  // No terminal timestamp = not complete, so an attempted rating is early.
  const pending = waitQuality({ start: 1000, end: null, usefulWork: 1, ratingCollected: true });
  assert.equal(pending.objective.completed, false);
  assert.equal(pending.objective.latencyMs, null);
  assert.equal(pending.retrospective.earlyRating, true);
  assert.equal(pending.retrospective.askedAfterCompletion, false);
  const blockedAsk = pending.ratingPrompt.ask();
  assert.equal(blockedAsk.allowed, false);
  assert.equal(blockedAsk.asked, false);
  assert.match(blockedAsk.reason, /after completion/);
});

test('waitQuality is deterministic and rejects malformed inputs safely', () => {
  assert.deepEqual(dataOnly(waitQuality(ARGS)), dataOnly(waitQuality(ARGS)));
  const bad = waitQuality({ start: 'n/a', end: 5000, ratingCollected: 'yes' });
  assert.equal(bad.objective.latencyMs, null);
  assert.equal(bad.objective.completed, false);
  assert.equal(bad.retrospective.ratingCollected, false);
  assert.equal(bad.retrospective.earlyRating, false);
  assert.equal(waitQuality({ start: 10, end: 10 }).objective.latencyMs, 0);
});

test('waitQuality negative arm fakes progress and asks early; default does neither', () => {
  const control = waitQualityControl({ ...ARGS, ratingCollected: true });
  assert.equal(control.fakeProgress, true);
  assert.equal(control.progressValue, 1);
  assert.equal(control.separateMeasures, false);
  assert.equal(control.retrospective.earlyRating, true);
  assert.equal(control.retrospective.askedAfterCompletion, false);
  assert.equal(control.ratingPrompt.askedOnlyAfterCompletion, false);
  assert.equal(control.ratingPrompt.ask().asked, true);

  const def = waitQuality(ARGS);
  assert.equal(def.fakeProgress, false);
  assert.equal(def.separateMeasures, true);
  assert.equal(def.retrospective.earlyRating, false);
  assert.equal(def.retrospective.askedAfterCompletion, true);
  assert.ok(!('progressValue' in def));
});
