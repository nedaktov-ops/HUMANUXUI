// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Wayfinding gate: informationScent. Default arm vs its named negative arm.
// Offline, deterministic; no DOM, no clock, no network. Not a validated outcome.

import test from 'node:test';
import assert from 'node:assert/strict';

import { informationScent, informationScentControl } from '../../js/primitives/information-scent.js';

const GOOD = {
  labels: [
    { text: 'Billing history', target: 'billing', preview: 'See past invoices and receipts' },
    { text: 'Account settings', target: 'settings', preview: 'Change email, password and preferences' }
  ],
  targets: ['billing', 'settings'],
  context: { primaryAction: 'Billing history' }
};

const BAD = {
  labels: [
    { text: 'Learn more', target: 'pricing', preview: 'More', salient: true },
    { text: 'Solutions', target: 'contact', salient: true },
    { text: 'Click here', target: 'ghost' }
  ],
  targets: ['pricing', 'contact'],
  context: { primaryAction: 'Checkout' }
};

test('informationScent default: concrete labels with previews and one salient element pass', () => {
  const result = informationScent(GOOD);
  assert.equal(result.pass, true);
  assert.deepEqual(result.flags, []);
  assert.deepEqual(result.counts, {
    labels: 2, vagueLabels: 0, missingPreviews: 0, salientElements: 1, multipleSalient: false
  });
  assert.match(result.stamp, /NOT PROVEN — advisory, not a validated outcome/);
  assert.deepEqual(informationScent(GOOD), result); // deterministic
});

test('informationScent default flags vague labels, missing previews and multiple salient elements', () => {
  const result = informationScent(BAD);
  assert.equal(result.pass, false);
  const codes = result.flags.map((f) => f.code);
  assert.ok(codes.includes('VAGUE_LABEL'));
  assert.ok(codes.includes('MISSING_DESTINATION_PREVIEW'));
  assert.ok(codes.includes('MULTIPLE_SALIENT_ELEMENTS'));
  assert.equal(result.counts.vagueLabels, 3);
  assert.equal(result.counts.missingPreviews, 3);
  assert.equal(result.counts.multipleSalient, true);
  assert.ok(result.counts.salientElements > 1);
  for (const flag of result.flags) assert.match(flag.message, /NOT PROVEN/);
});

test('informationScent negative control accepts every problem the default rejects', () => {
  const control = informationScentControl(BAD);
  assert.equal(control.pass, true);
  assert.deepEqual(control.flags, []);
  assert.equal(control.vagueLabelsAccepted, true);
  assert.equal(control.advisoryIgnored, true);
  assert.match(control.stamp, /NOT PROVEN/);

  const def = informationScent(BAD);
  assert.equal(def.pass, false);
  assert.ok(def.flags.length > 0);
});

test('informationScent is input-safe: no labels or empty input is deterministic', () => {
  const empty = informationScent();
  assert.equal(empty.pass, true);
  assert.equal(empty.counts.labels, 0);
  assert.match(empty.stamp, /NOT PROVEN/);
  const strings = informationScent({ labels: ['Learn more'] });
  assert.equal(strings.pass, false); // a bare vague label is still flagged
  assert.equal(strings.counts.vagueLabels, 1);
});
