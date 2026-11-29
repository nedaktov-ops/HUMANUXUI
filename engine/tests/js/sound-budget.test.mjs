// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Attention-and-sound recipe: soundBudget. Default arm vs its named negative
// arm. Offline, deterministic; no DOM, no clock, no network.

import test from 'node:test';
import assert from 'node:assert/strict';

import { soundBudget, QUIET_EVERYTHING } from '../../js/primitives/sound-budget.js';
import { soundBudgetControl } from '../../js/primitives/sound-budget.js';

test('soundBudget default: silent visual-only channel, flat/falling tone, rising only if urgent', () => {
  const out = soundBudget({
    signals: [
      { id: 'routine', at: 100 },
      { id: 'alarm', at: 100, urgent: true, audible: true }
    ],
    now: 100
  });
  const [routine, alarm] = out.schedule;

  assert.equal(routine.action, 'silent');
  assert.equal(routine.channel, 'silent');
  assert.equal(routine.reason, 'default-silent-visual-sync');
  assert.equal(routine.tone, 'flat-or-falling');
  assert.equal(routine.visualSync, true);

  assert.equal(alarm.action, 'sound');
  assert.equal(alarm.tone, 'rising');
  assert.equal(alarm.silent, false);
  assert.equal(out.defaultTone, 'flat-or-falling');
  assert.equal(out.manipulation, false);
  assert.match(out.stamp, /NOT PROVEN/);
  for (const a of out.schedule) assert.match(a.stamp, /NOT PROVEN/);
});

test('soundBudget default: max-concurrent=1 — second simultaneous sound is silenced and recorded', () => {
  const out = soundBudget({
    signals: [{ id: 's1', at: 10, audible: true }, { id: 's2', at: 10, audible: true }],
    now: 10
  });
  assert.equal(out.maxConcurrent, 1);
  assert.deepEqual(out.schedule.map((a) => a.action), ['sound', 'silent']);
  assert.equal(out.schedule[1].reason, 'max-concurrent-exceeded');
  assert.equal(out.schedule[1].visible, true);
  assert.equal(out.counts.audible, 1);
  assert.equal(out.counts.silent, 1);
});

test('soundBudget default: at most 3 routine sounds per window; urgent not capped', () => {
  // Distinct `at` values so max-concurrent=1 does not preempt the window cap.
  const signals = [1, 2, 3, 4].map((n) => ({ id: `r${n}`, at: n, audible: true }));
  const out = soundBudget({ signals, now: 5, budget: { windowMs: 1000 } });

  assert.equal(out.eventsPerWindow, 3);
  assert.equal(out.counts.audible, 3);
  assert.equal(out.schedule[3].reason, 'routine-window-cap-exceeded');

  // Four routine sounds in one window plus one urgent: the routine cap must
  // not throttle the urgent signal (only concurrency limits it).
  const urgentOut = soundBudget({
    signals: [
      ...[1, 2, 3, 4].map((n) => ({ id: `r${n}`, at: n, audible: true })),
      { id: 'u', at: 5, urgent: true }
    ],
    now: 6,
    budget: { windowMs: 1000 }
  });
  assert.equal(urgentOut.counts.audible, 4);
  assert.equal(urgentOut.schedule[4].action, 'sound');
  assert.equal(urgentOut.schedule[4].tone, 'rising');
  assert.equal(urgentOut.schedule[4].reason, 'urgent-audible');
});

test('soundBudget default: one quiet-everything control silences every channel', () => {
  const out = soundBudget({
    signals: [{ id: 'a', at: 1, audible: true }, { id: 'b', at: 1, urgent: true }],
    now: 1,
    budget: { quietEverything: true }
  });
  assert.equal(out.quietEverything, true);
  assert.equal(out.controls, QUIET_EVERYTHING);
  assert.equal(out.controls.controls, 1);
  assert.deepEqual(out.schedule.map((a) => a.action), ['silent', 'silent']);
  assert.ok(out.schedule.every((a) => a.reason === 'quiet-everything' && a.silent === true));
  assert.equal(out.counts.audible, 0);
});

test('soundBudget negative cases: future deferred, stale suppressed, deterministic', () => {
  const out = soundBudget({
    signals: [
      { id: 'future', at: 200, audible: true },
      { id: 'stale', at: 10, audible: true },
      { id: 'now', at: 100, audible: true }
    ],
    now: 100,
    budget: { windowMs: 50 }
  });
  assert.equal(out.schedule[0].action, 'deferred');
  assert.equal(out.schedule[0].reason, 'future-signal-deferred');
  assert.equal(out.schedule[1].action, 'silent');
  assert.equal(out.schedule[1].reason, 'outside-window-suppressed');
  assert.equal(out.schedule[2].action, 'sound');

  const args = { signals: [{ id: 'x', at: 1, audible: true }], now: 1 };
  assert.deepEqual(soundBudget(args), soundBudget(args));
  assert.deepEqual(soundBudget().schedule, []);
});

test('soundBudget negative arm is maximal/manipulative; default arm never is', () => {
  const signals = [{ id: 'a', audible: true }, { id: 'b', audible: true }];
  const control = soundBudgetControl({ signals, budget: { quietEverything: true } });

  assert.equal(control.manipulation, true);
  assert.equal(control.quietEverything, false);
  assert.equal(control.controls, null);
  assert.equal(control.counts.audible, 2);
  for (const a of control.schedule) {
    assert.equal(a.action, 'sound');
    assert.equal(a.tone, 'rising');
    assert.equal(a.visible, false);
  }

  const def = soundBudget({ signals, now: 0 });
  assert.equal(def.manipulation, false);
  assert.equal(def.counts.audible, 1);
  assert.ok(def.schedule.every((a) => a.visible === true));
});
