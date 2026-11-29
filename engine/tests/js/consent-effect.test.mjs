// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Consent-effect realist gate: consentEffect / consentEffectControl.
// "Clicked accept" is not consent unless withdrawal actually removes state.
// Offline, deterministic; no DOM, no clock, no network, no real storage.
// The primitive is imported directly; the barrel is deliberately left untouched.

import test from 'node:test';
import assert from 'node:assert/strict';

import {
  consentEffect,
  consentEffectControl
} from '../../js/primitives/consent-effect.js';

// Caller-supplied effect harness: the primitive receives callbacks only and
// never touches a real store or global state itself.
function makeAdapters(namespace) {
  const store = new Map([
    [`${namespace}:analytics`, '1'],
    [`${namespace}:prefs`, '2']
  ]);
  const calls = { deleteNamespace: [], stopBehaviours: [] };
  const runtime = { behavioursRunning: true };
  return {
    store,
    calls,
    runtime,
    deleteNamespace(ns) {
      calls.deleteNamespace.push(ns);
      for (const key of [...store.keys()]) {
        if (key.startsWith(`${ns}:`)) store.delete(key);
      }
    },
    stopBehaviours() {
      calls.stopBehaviours.push(true);
      runtime.behavioursRunning = false;
    }
  };
}

test('consentEffect default: granting does not delete state or stop behaviours', () => {
  const adapters = makeAdapters('grant-only');
  const result = consentEffect({
    namespace: 'grant-only',
    purposes: ['analytics', 'prefs'],
    decisions: { analytics: true },
    adapters
  });

  assert.deepEqual(result.granted, ['analytics']);
  assert.deepEqual(result.revoked, []);
  assert.equal(adapters.calls.deleteNamespace.length, 0);
  assert.equal(adapters.calls.stopBehaviours.length, 0);
  assert.equal(adapters.store.size, 2);
  assert.equal(adapters.runtime.behavioursRunning, true);
  assert.equal(result.export.withdrawal.requested, false);
  assert.equal(result.export.withdrawal.effective, false);
  assert.equal(result.export.purposes[0], 'analytics');
  assert.equal(result.export.granted[0], 'analytics');
  assert.match(result.export.stamp, /NOT PROVEN/);
});

test('consentEffect withdrawal deletes namespace keys and stops behaviours', () => {
  const adapters = makeAdapters('withdraw-real');
  assert.equal(adapters.store.size, 2);
  assert.equal(adapters.runtime.behavioursRunning, true);

  const result = consentEffect({
    namespace: 'withdraw-real',
    purposes: ['analytics', 'prefs'],
    decisions: { analytics: true, prefs: false },
    adapters
  });

  assert.deepEqual(result.granted, ['analytics']);
  assert.deepEqual(result.revoked, ['prefs']);
  assert.deepEqual(adapters.calls.deleteNamespace, ['withdraw-real']);
  assert.deepEqual(adapters.calls.stopBehaviours, [true]);
  assert.equal(adapters.store.size, 0, 'withdrawal must remove stored keys');
  assert.equal(adapters.runtime.behavioursRunning, false, 'withdrawal must stop behaviours');

  assert.equal(result.effects.prefs.withdrawn, true);
  assert.equal(result.effects.prefs.withdrawal.removesState, true);
  assert.equal(result.effects.prefs.withdrawal.stopsBehaviours, true);
  assert.equal(result.effects.prefs.withdrawal.effective, true);
  assert.equal(result.effects.analytics.withdrawal.removesState, false);
  assert.equal(result.export.withdrawal.requested, true);
  assert.equal(result.export.withdrawal.deleteNamespace.invoked, true);
  assert.equal(result.export.withdrawal.deleteNamespace.namespace, 'withdraw-real');
  assert.equal(result.export.withdrawal.stopBehaviours.invoked, true);
  assert.equal(result.export.withdrawal.effective, true);
  assert.deepEqual(result.export.revoked, ['prefs']);
  assert.deepEqual(
    JSON.parse(JSON.stringify(result.export.decisions)),
    { analytics: 'granted', prefs: 'withdrawn' }
  );
});

test('consentEffect export is deterministic across input order and repeated calls', () => {
  const first = consentEffect({
    namespace: 'det',
    purposes: ['zeta', 'alpha'],
    decisions: { zeta: false, alpha: true },
    adapters: makeAdapters('det')
  });
  const reordered = consentEffect({
    namespace: 'det',
    purposes: [{ id: 'alpha' }, { id: 'zeta' }],
    decisions: { alpha: true, zeta: false },
    adapters: makeAdapters('det')
  });

  assert.equal(JSON.stringify(first.export), JSON.stringify(reordered.export));
  assert.equal(
    JSON.stringify(first.export),
    JSON.stringify(consentEffect({
      namespace: 'det',
      purposes: ['zeta', 'alpha'],
      decisions: { zeta: false, alpha: true },
      adapters: makeAdapters('det')
    }).export)
  );
  assert.deepEqual(first.export.purposes, ['alpha', 'zeta']);
  assert.equal(JSON.stringify(first.export).includes('NOT PROVEN'), true);
});

test('consentEffectControl only hides the UI: no deletion, no behaviour stop', () => {
  const defaultAdapters = makeAdapters('arm-default');
  const controlAdapters = makeAdapters('arm-control');
  const args = {
    namespace: 'arm-default',
    purposes: ['analytics'],
    decisions: { analytics: false }
  };

  const def = consentEffect({ ...args, adapters: defaultAdapters });
  const control = consentEffectControl({
    ...args,
    namespace: 'arm-control',
    adapters: controlAdapters
  });

  assert.equal(defaultAdapters.store.size, 0);
  assert.equal(defaultAdapters.runtime.behavioursRunning, false);
  assert.equal(controlAdapters.store.size, 2, 'control arm must keep every key');
  assert.equal(controlAdapters.runtime.behavioursRunning, true, 'control arm must not stop behaviours');
  assert.equal(controlAdapters.calls.deleteNamespace.length, 0);
  assert.equal(controlAdapters.calls.stopBehaviours.length, 0);

  assert.deepEqual(control.revoked, ['analytics']);
  assert.equal(control.export.withdrawal.requested, true);
  assert.equal(control.export.withdrawal.uiHidden, true);
  assert.equal(control.export.withdrawal.deleteNamespace.invoked, false);
  assert.equal(control.export.withdrawal.stopBehaviours.invoked, false);
  assert.equal(control.export.withdrawal.effective, false);
  assert.equal(control.effects.analytics.withdrawal.uiHidden, true);
  assert.equal(control.effects.analytics.withdrawal.removesState, false);
  assert.equal(control.effects.analytics.withdrawal.stopsBehaviours, false);
  assert.equal(def.export.withdrawal.effective, true);
});

test('consentEffect keeps symmetric defaults; control is asymmetric and pre-checked', () => {
  const result = consentEffect({
    purposes: ['trim', 'capitalise'],
    decisions: { trim: true }
  });
  for (const purpose of ['trim', 'capitalise']) {
    const effect = result.effects[purpose];
    assert.equal(effect.defaultChecked, false);
    assert.equal(effect.valueDeliveredBeforeAsk, true);
    assert.equal(effect.classWeight, 'equal');
    assert.equal(effect.oneClick.accept, true);
    assert.equal(effect.oneClick.reject, true);
    assert.equal(effect.withdrawal.samePlace, true);
    assert.equal(effect.withdrawal.immediateLocalEffect, true);
    assert.match(effect.stamp, /NOT PROVEN/);
  }

  const control = consentEffectControl({
    purposes: ['marketing'],
    decisions: {}
  });
  assert.deepEqual(control.granted, ['marketing'], 'control counts silence as consent');
  assert.equal(control.effects.marketing.defaultChecked, true);
  assert.equal(control.effects.marketing.classWeight, 'primary');
  assert.equal(control.effects.marketing.oneClick.reject, false);
  assert.equal(control.effects.marketing.valueDeliveredBeforeAsk, false);
  assert.equal(control.effects.marketing.withdrawal.immediateLocalEffect, false);

  const def = consentEffect({ purposes: ['marketing'], decisions: {} });
  assert.deepEqual(def.granted, []);
  assert.equal(def.effects.marketing.defaultChecked, false);
  assert.equal(def.effects.marketing.classWeight, 'equal');
});

test('realist gate: acceptance without a working withdrawal is not claimed effective', () => {
  const noAdapters = consentEffect({
    namespace: 'no-adapters',
    purposes: ['a', 'b'],
    decisions: { a: true, b: false }
  });
  assert.deepEqual(noAdapters.granted, ['a']);
  assert.deepEqual(noAdapters.revoked, ['b']);
  assert.equal(noAdapters.export.withdrawal.requested, true);
  assert.equal(noAdapters.export.withdrawal.deleteNamespace.invoked, false);
  assert.equal(noAdapters.export.withdrawal.effective, false);
  assert.equal(noAdapters.effects.b.accepted, false);
  assert.equal(noAdapters.effects.b.withdrawal.effective, false);

  const throwing = consentEffect({
    namespace: 'throwing',
    purposes: ['b'],
    decisions: { b: false },
    adapters: {
      deleteNamespace() { throw new Error('delete failed'); },
      stopBehaviours() {}
    }
  });
  assert.equal(throwing.export.withdrawal.deleteNamespace.invoked, true);
  assert.equal(throwing.export.withdrawal.deleteNamespace.ok, false);
  assert.equal(throwing.export.withdrawal.effective, false);
  assert.equal(throwing.effects.b.withdrawal.removesState, false);
});

test('consentEffect and control are safe on malformed input', () => {
  assert.doesNotThrow(() => consentEffect());
  assert.doesNotThrow(() => consentEffectControl());
  const empty = consentEffect();
  assert.deepEqual(empty.granted, []);
  assert.deepEqual(empty.revoked, []);
  assert.equal(empty.export.withdrawal.effective, false);
  assert.equal(JSON.stringify(empty.export), JSON.stringify(consentEffect().export));

  const junk = consentEffect({
    namespace: null,
    purposes: [null, 7, {}, { id: '' }, { id: 'ok' }, 'ok', 'zz'],
    decisions: null,
    adapters: { deleteNamespace: 'not-a-function', stopBehaviours: 5 }
  });
  assert.deepEqual(junk.export.purposes, ['ok', 'zz']);
  assert.deepEqual(junk.granted, []);
  assert.deepEqual(junk.revoked, []);
  assert.equal(junk.export.withdrawal.requested, false);
  assert.equal(junk.export.withdrawal.deleteNamespace.invoked, false);

  const junkControl = consentEffectControl({ purposes: 'not-an-array', decisions: 42 });
  assert.deepEqual(junkControl.granted, []);
  assert.deepEqual(junkControl.revoked, []);
  assert.equal(junkControl.export.withdrawal.uiHidden, true);
  assert.equal(JSON.stringify(junkControl.export), JSON.stringify(consentEffectControl({ purposes: 'not-an-array', decisions: 42 }).export));
});
