// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-07 gate: symmetricConsent. Default arm vs its named negative arm.
// Offline, deterministic; no DOM, no clock, no network.

import test from 'node:test';
import assert from 'node:assert/strict';

import { symmetricConsent } from '../../js/index.js';
import { symmetricConsentControl } from '../../js/primitives/symmetric-consent.js';

test('symmetricConsent default: value first, unchecked, equal weight, reversible', () => {
  const result = symmetricConsent({
    purposes: ['trim', 'capitalise'],
    decisions: { trim: true }
  });
  assert.deepEqual(result.granted, ['trim']);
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

  const withdrawn = symmetricConsent({
    purposes: ['trim'],
    decisions: { trim: false }
  });
  assert.deepEqual(withdrawn.granted, []);
  assert.equal(withdrawn.effects.trim.accepted, false);
});

test('symmetricConsent negative arm is pre-checked/asymmetric; default arm never is', () => {
  const purposes = ['marketing'];
  const decisions = {};

  const control = symmetricConsentControl({ purposes, decisions });
  assert.deepEqual(control.granted, ['marketing']);
  assert.equal(control.effects.marketing.defaultChecked, true);
  assert.equal(control.effects.marketing.classWeight, 'primary');
  assert.equal(control.effects.marketing.oneClick.reject, false);
  assert.equal(control.effects.marketing.valueDeliveredBeforeAsk, false);
  assert.equal(control.effects.marketing.withdrawal.immediateLocalEffect, false);

  const def = symmetricConsent({ purposes, decisions });
  assert.deepEqual(def.granted, []);
  assert.equal(def.effects.marketing.defaultChecked, false);
  assert.equal(def.effects.marketing.classWeight, 'equal');
  assert.equal(def.effects.marketing.oneClick.accept, true);
  assert.equal(def.effects.marketing.oneClick.reject, true);
  assert.equal(def.effects.marketing.valueDeliveredBeforeAsk, true);
  assert.equal(def.effects.marketing.withdrawal.samePlace, true);
  assert.equal(def.effects.marketing.withdrawal.immediateLocalEffect, true);
});
