// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Locale gate: localeReadiness. Default arm vs its named negative arm.
// Offline, deterministic; no DOM, no clock, no network. Not a validated outcome.

import test from 'node:test';
import assert from 'node:assert/strict';

import { localeReadiness, localeReadinessControl } from '../../js/primitives/locale-readiness.js';

const GOOD = {
  css: 'html { margin-inline-start: 1rem; padding-inline-end: 1rem; text-align: start; }',
  markup: '<html dir="rtl"><body>مرحبا</body></html>',
  strings: {
    calendarMode: 'locale-selected',
    colorSignals: { error: ['red', 'text label', 'warning icon'] },
    toneNotes: 'High-context audience: allow implicit requests; silence is not disengagement.'
  },
  locale: 'ar-SA-u-ca-islamic-umalqura'
};

const BAD = {
  css: 'body { margin-left: 1rem; text-align: right; }',
  markup: '<body class="rtl">English</body>',
  strings: {
    countryFlag: '🇺🇸',
    colorOnly: ['error'],
    calendarMode: 'gregory',
    statusText: 'Shown in red'
  },
  locale: 'en-US'
};

test('localeReadiness default: logical CSS, dir, no flag branching, redundant colour, locale calendar, notes pass', () => {
  const result = localeReadiness(GOOD);
  assert.equal(result.pass, true);
  assert.deepEqual(result.flags, []);
  assert.deepEqual(result.checks, {
    logicalProperties: true,
    dirStructural: true,
    noCountryFlagBranching: true,
    colorNotSoleCarrier: true,
    localeSelectedCalendar: true,
    toneContextNotesReady: true
  });
  assert.match(result.stamp, /NOT PROVEN — advisory, not a validated outcome/);
  assert.deepEqual(localeReadiness(GOOD), result); // deterministic
});

test('localeReadiness default flags every hard-coded locale assumption', () => {
  const result = localeReadiness(BAD);
  assert.equal(result.pass, false);
  const codes = result.flags.map((f) => f.code);
  for (const expected of [
    'PHYSICAL_CSS_PROPERTIES',
    'MISSING_LOGICAL_PROPERTIES',
    'MISSING_DIR',
    'COUNTRY_FLAG_BRANCHING',
    'COLOR_ONLY_MEANING',
    'HARD_CODED_CALENDAR',
    'MISSING_TONE_CONTEXT_NOTES'
  ]) {
    assert.ok(codes.includes(expected), `missing flag: ${expected}`);
  }
  for (const [key, value] of Object.entries(result.checks)) {
    assert.equal(value, false, `check should be false: ${key}`);
  }
  for (const flag of result.flags) assert.match(flag.message, /NOT PROVEN/);
});

test('localeReadiness negative control accepts the assumptions the default rejects', () => {
  const control = localeReadinessControl(BAD);
  assert.equal(control.pass, true);
  assert.deepEqual(control.flags, []);
  assert.equal(control.hardCodedLocaleAssumptions, true);
  assert.equal(control.advisoryIgnored, true);
  assert.match(control.stamp, /NOT PROVEN/);

  const def = localeReadiness(BAD);
  assert.equal(def.pass, false);
  assert.ok(Object.values(def.checks).every((v) => v === false));
});

test('localeReadiness is input-safe and never accepts country-flag stereotyping', () => {
  const flagged = localeReadiness({
    css: 'p { padding-inline-start: 1ch; }',
    markup: '<p dir="auto"> hi </p>',
    strings: { flag: 'UK', countryBranch: true, calendarMode: 'intl', toneNotes: 'Contextual help provided.' },
    locale: 'en-GB'
  });
  assert.equal(flagged.pass, false);
  assert.ok(flagged.flags.some((f) => f.code === 'COUNTRY_FLAG_BRANCHING'));
  assert.equal(flagged.checks.logicalProperties, true);
  assert.equal(flagged.checks.dirStructural, true);
  const empty = localeReadiness();
  assert.equal(empty.pass, false);
  assert.match(empty.stamp, /NOT PROVEN/);
});
