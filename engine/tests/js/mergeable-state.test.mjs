// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// X-2 gate: mergeableState (deterministic LWW merge) vs its isolated
// order-dependent negative arm. Offline, stdlib only; no DOM, no clock at
// import, no network. NOT PROVEN — advisory, not a validated outcome.
//
// Mechanism sources: https://github.com/automerge/automerge
//                    https://github.com/yjs/yjs

import test from 'node:test';
import assert from 'node:assert/strict';

import {
  mergeableState,
  mergeableStateControl
} from '../../js/primitives/mergeable-state.js';

const base = { theme: 'light', locale: 'en' };

const updates = [
  { key: 'theme', value: 'dark', tag: { counter: 2, actor: 'A' } },
  { key: 'theme', value: 'solar', tag: { counter: 3, actor: 'B' } },
  { key: 'locale', value: 'fr', tag: { counter: 1, actor: 'A' } },
  { key: 'density', value: 'compact', tag: { counter: 1, actor: 'C' } }
];

test('mergeableState: replay of the same updates is identical', () => {
  const first = mergeableState({ base, updates });
  const replay = mergeableState({ base, updates });

  assert.deepStrictEqual(replay, first);
  assert.deepStrictEqual(first.state, {
    theme: 'solar',
    locale: 'fr',
    density: 'compact'
  });
  assert.equal(first.applied, 4);
  assert.deepStrictEqual(first.conflicts, []);
  assert.match(first.stamp, /NOT PROVEN/);

  // A duplicated update inside the same batch is content-addressed: it does
  // not change the state and does not inflate `applied`.
  const withDuplicate = mergeableState({ base, updates: [...updates, updates[1]] });
  assert.deepStrictEqual(withDuplicate, first);

  // Feeding the produced state back as the base with the same updates replays
  // to the same state (idempotent settling).
  assert.deepStrictEqual(
    mergeableState({ base: first.state, updates }).state,
    first.state
  );
});

test('mergeableState: updates commute — arrival order does not change the result', () => {
  const forward = mergeableState({ base, updates });
  const backward = mergeableState({ base, updates: updates.slice().reverse() });
  const rotated = mergeableState({
    base,
    updates: [updates[2], updates[0], updates[3], updates[1]]
  });

  assert.deepStrictEqual(backward, forward);
  assert.deepStrictEqual(rotated, forward);
});

test('mergeableState: equal-counter concurrent writes are reported, not hidden', () => {
  const concurrent = [
    { key: 'theme', value: 'dark', tag: { counter: 5, actor: 'A' } },
    { key: 'theme', value: 'solar', tag: { counter: 5, actor: 'B' } },
    { key: 'theme', value: 'dark', tag: { counter: 5, actor: 'A' } }
  ];

  const merged = mergeableState({ base, updates: concurrent });
  const reversed = mergeableState({ base, updates: concurrent.slice().reverse() });

  assert.deepStrictEqual(reversed, merged);
  assert.equal(merged.state.theme, 'solar'); // actor 'B' > 'A': deterministic tie-break
  assert.equal(merged.applied, 2); // duplicate ignored
  assert.equal(merged.conflicts.length, 1);
  assert.equal(merged.conflicts[0].key, 'theme');
  assert.equal(merged.conflicts[0].reason, 'equal-counter-concurrent-writes');
  assert.equal(merged.conflicts[0].winner, 'solar');
  assert.equal(merged.conflicts[0].candidates.length, 2);
  assert.deepStrictEqual(
    merged.conflicts[0].candidates.map((c) => c.value).sort(),
    ['dark', 'solar']
  );

  // A strictly newer version resolves the register and clears the conflict.
  const resolved = mergeableState({
    base,
    updates: [...concurrent, { key: 'theme', value: 'system', tag: { counter: 6, actor: 'A' } }]
  });
  assert.equal(resolved.state.theme, 'system');
  assert.deepStrictEqual(resolved.conflicts, []);
});

test('mergeableStateControl: isolated order-dependent arm differs from the default', () => {
  const ordered = [
    { key: 'theme', value: 'light', tag: { counter: 9, actor: 'A' } },
    { key: 'theme', value: 'dark', tag: { counter: 1, actor: 'B' } }
  ];

  const def = mergeableState({ base, updates: ordered });
  const defReversed = mergeableState({ base, updates: ordered.slice().reverse() });
  const control = mergeableStateControl({ base, updates: ordered });
  const controlReversed = mergeableStateControl({
    base,
    updates: ordered.slice().reverse()
  });

  // Default follows the version tag and is order-independent.
  assert.equal(def.state.theme, 'light');
  assert.deepStrictEqual(def, defReversed);

  // Control follows array position and flips when the array is reversed.
  assert.equal(control.state.theme, 'dark');
  assert.equal(controlReversed.state.theme, 'light');
  assert.notStrictEqual(control.state.theme, def.state.theme);
  assert.equal(control.order_dependent, true);
  assert.deepStrictEqual(control.conflicts, []);
  assert.ok(!('order_dependent' in def));
  assert.match(control.stamp, /NOT PROVEN/);
});

test('mergeableState: malformed input is safe — no throw, empty result', () => {
  for (const input of [undefined, null, 42, 'nope', [], {}]) {
    const out = mergeableState(input);
    assert.deepStrictEqual(out, {
      state: {},
      applied: 0,
      conflicts: [],
      stamp: 'NOT PROVEN — advisory, not a validated outcome'
    });
    assert.deepStrictEqual(mergeableStateControl(input).state, {});
  }

  const dirty = mergeableState({
    base: null,
    updates: [
      null,
      undefined,
      7,
      'x',
      {},
      { value: 'missing-key' },
      { key: null, value: 'bad-key' },
      { key: {}, value: 'bad-key' },
      { key: 'kept', value: 'ok', tag: { counter: 1, actor: 'A' } }
    ]
  });
  assert.equal(dirty.applied, 1);
  assert.deepStrictEqual(dirty.state, { kept: 'ok' });
  assert.deepStrictEqual(dirty.conflicts, []);

  // Non-array `updates` is ignored rather than iterated.
  assert.equal(mergeableState({ updates: { key: 'x', value: 1 } }).applied, 0);

  // Circular values cannot throw during deterministic canonicalisation.
  const cycle = {};
  cycle.self = cycle;
  assert.doesNotThrow(() => mergeableState({
    updates: [{ key: 'cyclic', value: cycle, tag: { counter: 1, actor: 'A' } }]
  }));

  // Dangerous keys stay ordinary data keys; no prototype pollution.
  const proto = mergeableState({
    updates: [{ key: '__proto__', value: 'polluted', tag: { counter: 1, actor: 'A' } }]
  });
  assert.equal(Object.prototype.hasOwnProperty.call(proto.state, '__proto__'), true);
  assert.equal(proto.state.__proto__, 'polluted');
  assert.equal({}.polluted, undefined);
});

test('mergeableState: caller-supplied clock is lazy and never implicit', () => {
  let ticks = 0;
  const clock = () => {
    ticks += 1;
    return 100;
  };

  const tagged = mergeableState({ base, updates, clock });
  assert.equal(ticks, 0, 'tagged updates must not consult the clock');
  assert.deepStrictEqual(tagged, mergeableState({ base, updates }));

  // An untagged update consults the clock at most once per call.
  ticks = 0;
  const untagged = mergeableState({
    updates: [{ key: 'x', value: 1 }, { key: 'y', value: 2 }],
    clock
  });
  assert.equal(ticks, 1);
  assert.deepStrictEqual(untagged.state, { x: 1, y: 2 });
});
