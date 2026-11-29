// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Consent-gate gate: consentGate / consentGateControl.
// Mechanism: block execution until an explicit per-category grant; withdrawal
// re-blocks. Offline, deterministic; no DOM, no clock, no network, no storage.
// The primitive is imported directly; the barrel is deliberately left untouched.

import test from 'node:test';
import assert from 'node:assert/strict';

import {
  consentGate,
  consentGateControl
} from '../../js/primitives/consent-gate.js';

const REGISTERED = [
  { id: 'pixel', category: 'analytics' },
  { id: 'beacon', category: 'analytics' },
  { id: 'personalise', category: 'preferences' },
  { id: 'render', category: 'essential' }
];
const CATEGORIES = ['analytics', 'preferences', 'essential'];

test('consentGate default: every behaviour is blocked before a grant', () => {
  const result = consentGate({
    registered: REGISTERED,
    decisions: {},
    categories: CATEGORIES
  });

  assert.deepEqual(result.allowed, []);
  assert.deepEqual(result.blocked, ['beacon', 'personalise', 'pixel', 'render']);
  assert.match(result.stamp, /NOT PROVEN/);
});

test('consentGate grants only the explicitly granted category', () => {
  const result = consentGate({
    registered: REGISTERED,
    decisions: { analytics: true },
    categories: CATEGORIES
  });

  assert.deepEqual(result.allowed, ['beacon', 'pixel']);
  assert.deepEqual(result.blocked, ['personalise', 'render']);

  const truthyButNotBoolean = consentGate({
    registered: REGISTERED,
    decisions: { analytics: 'true', preferences: 1 },
    categories: CATEGORIES
  });
  assert.deepEqual(truthyButNotBoolean.allowed, [], 'no implicit or coerced grant');
});

test('consentGate withdrawal re-blocks; calls are pure and independent', () => {
  const decisions = { analytics: true, preferences: true };
  const granted = consentGate({ registered: REGISTERED, decisions, categories: CATEGORIES });
  assert.deepEqual(granted.allowed, ['beacon', 'personalise', 'pixel']);

  const stillGranted = consentGate({ registered: REGISTERED, decisions, categories: CATEGORIES });
  assert.equal(JSON.stringify(granted), JSON.stringify(stillGranted));

  decisions.analytics = false; // withdrawal as data
  const withdrawn = consentGate({ registered: REGISTERED, decisions, categories: CATEGORIES });
  assert.deepEqual(withdrawn.allowed, ['personalise']);
  assert.deepEqual(withdrawn.blocked, ['beacon', 'pixel', 'render']);

  delete decisions.preferences; // unset is not consent either
  const unset = consentGate({ registered: REGISTERED, decisions, categories: CATEGORIES });
  assert.deepEqual(unset.allowed, []);

  assert.deepEqual(granted.allowed, ['beacon', 'personalise', 'pixel'], 'earlier result unchanged');
});

test('consentGateControl allows everything and is isolated from the default', () => {
  const decisions = { analytics: false, preferences: false, essential: false };
  const def = consentGate({ registered: REGISTERED, decisions, categories: CATEGORIES });
  const control = consentGateControl({
    registered: REGISTERED,
    decisions,
    categories: CATEGORIES
  });

  assert.deepEqual(def.allowed, []);
  assert.deepEqual(control.allowed, ['beacon', 'personalise', 'pixel', 'render']);
  assert.deepEqual(control.blocked, []);
  assert.match(control.stamp, /NOT PROVEN/);

  // The control ignores categories and decisions entirely, including unknown ones.
  const ignored = consentGateControl({
    registered: ['a', { id: 'b', category: 'not-declared' }],
    decisions: null,
    categories: 'not-an-array'
  });
  assert.deepEqual(ignored.allowed, ['a', 'b']);
  assert.deepEqual(def.blocked, ['beacon', 'personalise', 'pixel', 'render']);
});

test('consentGate fails closed on unknown, missing and ambiguous categories', () => {
  const result = consentGate({
    registered: [
      { id: 'unknown', category: 'tracking' },
      { id: 'missing' },
      { id: 'ambiguous', category: 'analytics' },
      { id: 'ambiguous', category: 'essential' },
      'bare-string'
    ],
    decisions: { analytics: true, essential: true, tracking: true },
    categories: CATEGORIES
  });

  assert.deepEqual(result.allowed, []);
  assert.deepEqual(result.blocked, ['ambiguous', 'bare-string', 'missing', 'unknown']);
});

test('consentGate is deterministic across input order and safe on malformed input', () => {
  const first = consentGate({ registered: REGISTERED, decisions: { analytics: true }, categories: CATEGORIES });
  const reordered = consentGate({
    registered: [...REGISTERED].reverse(),
    decisions: { analytics: true },
    categories: [...CATEGORIES].reverse()
  });
  assert.equal(JSON.stringify(first), JSON.stringify(reordered));

  assert.doesNotThrow(() => consentGate());
  assert.doesNotThrow(() => consentGateControl());
  const empty = consentGate();
  assert.deepEqual(empty.allowed, []);
  assert.deepEqual(empty.blocked, []);
  assert.equal(JSON.stringify(empty), JSON.stringify(consentGate()));

  const junk = consentGate({
    registered: [null, 7, {}, { id: '' }, { id: 'ok', category: 'c' }],
    decisions: null,
    categories: 'not-an-array'
  });
  assert.deepEqual(junk.blocked, ['ok']);
  assert.deepEqual(junk.allowed, []);

  assert.equal(Object.isFrozen(first), true);
  assert.equal(Object.isFrozen(first.allowed), true);
  assert.equal(Object.isFrozen(first.blocked), true);
});
