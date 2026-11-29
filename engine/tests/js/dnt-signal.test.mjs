// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// DNT-signal gate: dntSignal / dntSignalControl.
// An opt-out signal is data that changes the decision, not decoration. Offline,
// deterministic; no DOM, no clock, no network, no browser global at import.
// The primitive is imported directly; the barrel is deliberately left untouched.

import test from 'node:test';
import assert from 'node:assert/strict';

import {
  dntSignal,
  dntSignalControl
} from '../../js/primitives/dnt-signal.js';

test('dntSignal default: GPC is honoured and named as a data source', () => {
  const result = dntSignal({ gpc: true, dnt: false, localRules: [] });

  assert.equal(result.honoured, true);
  assert.equal(result.decision, 'opt-out');
  assert.deepEqual(result.sources, ['GPC']);
  assert.match(result.stamp, /NOT PROVEN/);
});

test('dntSignal default: DNT wire form and combined signals are deterministic', () => {
  const dnt = dntSignal({ gpc: false, dnt: '1' });
  assert.equal(dnt.honoured, true);
  assert.deepEqual(dnt.sources, ['DNT']);

  const both = dntSignal({ gpc: '1', dnt: true });
  assert.equal(both.decision, 'opt-out');
  assert.deepEqual(both.sources, ['DNT', 'GPC']);

  const none = dntSignal({ gpc: '0', dnt: false });
  assert.equal(none.honoured, false);
  assert.equal(none.decision, 'no-signal');
  assert.deepEqual(none.sources, []);
});

test('dntSignal default: local opt-out rules are honoured as data', () => {
  const result = dntSignal({
    localRules: [
      { id: 'analytics', optOut: true },
      { id: 'ignored', optOut: false },
      { id: 'disabled', optOut: true, enabled: false },
      'opt-out',
      7,
      null
    ]
  });

  assert.equal(result.honoured, true);
  assert.equal(result.decision, 'opt-out');
  assert.deepEqual(result.sources, ['LOCAL', 'LOCAL:analytics']);

  const reordered = dntSignal({
    localRules: ['opt-out', { id: 'analytics', optOut: true }]
  });
  assert.equal(JSON.stringify(result), JSON.stringify(reordered));

  const noOptOut = dntSignal({ localRules: [{ id: 'ads', optOut: 1 }] });
  assert.equal(noOptOut.honoured, false, 'coerced values are not opt-out signals');
});

test('dntSignalControl ignores every signal and is isolated from the default', () => {
  const args = {
    gpc: true,
    dnt: '1',
    localRules: [{ id: 'analytics', optOut: true }, 'opt-out']
  };
  const def = dntSignal(args);
  const control = dntSignalControl(args);

  assert.equal(def.honoured, true);
  assert.equal(control.honoured, false);
  assert.equal(control.decision, 'no-signal');
  assert.deepEqual(control.sources, []);
  assert.match(control.stamp, /NOT PROVEN/);

  assert.equal(JSON.stringify(control), JSON.stringify(dntSignalControl({
    gpc: false,
    dnt: false,
    localRules: []
  })), 'control never depends on its arguments');
});

test('dntSignal is safe on malformed input and freezes its result', () => {
  assert.doesNotThrow(() => dntSignal());
  assert.doesNotThrow(() => dntSignalControl());
  const empty = dntSignal();
  assert.equal(empty.honoured, false);
  assert.deepEqual(empty.sources, []);
  assert.equal(JSON.stringify(empty), JSON.stringify(dntSignal()));

  const junk = dntSignal({
    gpc: { valueOf() { return true; } },
    dnt: 1,
    localRules: 'not-an-array'
  });
  assert.equal(junk.honoured, false, 'objects and numbers are not signals');
  assert.deepEqual(junk.sources, []);

  assert.equal(Object.isFrozen(empty), true);
  assert.equal(Object.isFrozen(empty.sources), true);
});
