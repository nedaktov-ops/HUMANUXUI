// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Attention-and-sound recipe: protectedAttention. Default arm vs its named
// negative arm. Offline, deterministic; no DOM, no clock, no network.

import test from 'node:test';
import assert from 'node:assert/strict';

import { protectedAttention } from '../../js/primitives/protected-attention.js';
import { protectedAttentionControl } from '../../js/primitives/protected-attention.js';

test('protectedAttention default: defers at protected boundaries, delivers cheaply, batches to next safe boundary', () => {
  const boundaries = [{ id: 'b1', cheap: false }, { id: 'b2', cheap: true }];
  const events = [
    { id: 'e1', boundary: 'b1' },
    { id: 'e2', boundary: 'b1' },
    { id: 'e3', boundary: 'b2' }
  ];
  const out = protectedAttention({ events, boundaries });

  assert.equal(out.schedule.length, 3);
  assert.deepEqual(out.schedule.map((a) => a.action), ['deferred', 'deferred', 'delivered']);
  assert.equal(out.schedule[0].reason, 'protected-boundary-attention-residue');
  assert.equal(out.schedule[0].deferTo, 'b2');
  assert.equal(out.schedule[2].tone, 'flat-or-falling');
  assert.equal(out.schedule[2].channel, 'explicit');
  assert.equal(out.boundaryPolicy, 'cheap-boundaries-only');
  assert.equal(out.manipulation, false);
  assert.equal(out.noSilentNudges, true);
  assert.match(out.stamp, /NOT PROVEN/);
  for (const a of out.schedule) assert.match(a.stamp, /NOT PROVEN/);
});

test('protectedAttention default: urgent breaks through, is announced explicitly and never silent', () => {
  const boundaries = [{ id: 'b1', cheap: false }];
  const out = protectedAttention({
    events: [{ id: 'fire', boundary: 'b1' }, { id: 'routine', boundary: 'b1' }],
    boundaries,
    urgent: ['fire']
  });
  const fire = out.schedule[0];
  assert.equal(fire.action, 'delivered');
  assert.equal(fire.urgent, true);
  assert.equal(fire.tone, 'rising');
  assert.equal(fire.silent, false);
  assert.equal(fire.announce, true);
  assert.equal(out.schedule[1].action, 'deferred');
  assert.equal(out.noSilentNudges, true);
  assert.equal(out.tonePolicy.urgent, 'rising-only-if-urgent');
  assert.equal(out.tonePolicy.routine, 'flat-or-falling');
});

test('protectedAttention default: per-boundary cap silences-and-records the excess (no silent nudges)', () => {
  const boundaries = [{ id: 'b2', cheap: true }];
  const events = [1, 2, 3, 4].map((n) => ({ id: `e${n}`, boundary: 'b2' }));
  const out = protectedAttention({ events, boundaries, rules: { maxPerBoundary: 3 } });

  assert.equal(out.counts.delivered, 3);
  assert.equal(out.counts.silent, 1);
  assert.equal(out.schedule[3].action, 'silent');
  assert.equal(out.schedule[3].silent, true);
  assert.equal(out.schedule[3].announce, false);
  assert.equal(out.schedule[3].visible, true);
  assert.equal(out.schedule[3].reason, 'per-boundary-cap-suppressed-and-recorded');
  assert.equal(out.silentNudges, 0);
  assert.equal(out.noSilentNudges, true);
});

test('protectedAttention default: unknown boundary protects attention; silenceExcess=false defers instead', () => {
  const defer = protectedAttention({ events: [{ id: 'x', boundary: 'unknown' }], boundaries: [] });
  assert.equal(defer.schedule[0].action, 'deferred');
  assert.equal(defer.schedule[0].deferTo, 'next-safe-boundary');

  const boundaries = [{ id: 'b2', cheap: true }];
  const events = [1, 2].map((n) => ({ id: `e${n}`, boundary: 'b2' }));
  const out = protectedAttention({ events, boundaries, rules: { maxPerBoundary: 1, silenceExcess: false } });
  assert.deepEqual(out.schedule.map((a) => a.action), ['delivered', 'deferred']);
  assert.equal(out.counts.silent, 0);
});

test('protectedAttention negative arm is covert/manipulative; default arm never is', () => {
  const events = [{ id: 'a', boundary: 'b1' }, { id: 'b', boundary: 'b2' }];
  const boundaries = [{ id: 'b1', cheap: false }, { id: 'b2', cheap: true }];
  const control = protectedAttentionControl({ events, boundaries, urgent: ['a'] });

  assert.equal(control.manipulation, true);
  assert.equal(control.respectsBoundaries, false);
  assert.equal(control.silentNudges, 2);
  assert.equal(control.noSilentNudges, false);
  for (const a of control.schedule) {
    assert.equal(a.action, 'delivered');
    assert.equal(a.channel, 'covert');
    assert.equal(a.tone, 'rising');
    assert.equal(a.silent, true);
    assert.equal(a.visible, false);
  }

  const def = protectedAttention({ events, boundaries, urgent: ['a'] });
  assert.equal(def.manipulation, false);
  assert.equal(def.noSilentNudges, true);
  assert.equal(def.schedule[1].visible, true);
});

test('protectedAttention negative cases: empty input and determinism', () => {
  const empty = protectedAttention();
  assert.deepEqual(empty.schedule, []);
  assert.deepEqual(empty.counts, { delivered: 0, deferred: 0, silent: 0 });
  assert.match(empty.stamp, /NOT PROVEN/);

  const args = {
    events: [{ id: 'one', boundary: 'x' }, { id: 'two', boundary: 'y' }],
    boundaries: [{ id: 'y', cheap: true }],
    urgent: ['one']
  };
  assert.deepEqual(protectedAttention(args), protectedAttention(args));
});
