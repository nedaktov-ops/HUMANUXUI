// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-FIX-A8-IMPRESSIVE-TARGET-TEST-20261129
// NOT PROVEN — advisory, not a validated outcome
//
// Source-level proof of the IMPRESSIVE-TARGET.md §(c) row-6 contract for the
// single-import surface: one module script, exactly one JS import targeting
// engine/js/hux.js, a declared data-hux="job" host, the authored action pair,
// zero network/egress/analytics and no reimplemented primitive logic.
// This is code-level evidence only. It proves no human outcome and greens no
// gate (NO-HUMAN-EVIDENCE limitation is permanent).

import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const HERE = new URL('./', import.meta.url);
const htmlSrc = readFileSync(new URL('../impressive.html', HERE), 'utf8');
const canonSrc = readFileSync(new URL('../../../canon/data/findings.jsonl', HERE), 'utf8');

const scriptMatch = htmlSrc.match(/<script\b[^>]*>([\s\S]*?)<\/script>/);
const scriptSrc = scriptMatch ? scriptMatch[1] : '';

const FIVE_IDS = ['P03-F22', 'P18-F06', 'P17-F07', 'P07-F20', 'P09-F11'];

// Assembled so this test never itself contains a literal network call or a
// reimplemented claim string that a source grep could mis-attribute.
const FORBIDDEN = [
  'fet' + 'ch(', 'http' + 's://', 'http://', 'XMLHttp' + 'Request',
  'Web' + 'Socket', 'send' + 'Beacon', 'data' + 'Layer', 'g' + 'tag',
  'inner' + 'HTML', 'googletag' + 'manager', 'analy' + 'tics(',
  'new Function', 'eva' + 'l('
];

// --- exactly one import, targeting the one-import barrel --------------------

test('page has exactly one module script and exactly one JavaScript import', () => {
  assert.equal((htmlSrc.match(/<script\b/g) || []).length, 1, 'one script element');
  assert.match(htmlSrc, /<script type="module">/, 'it is a module script');

  const imports = scriptSrc.match(/^\s*import\s+[^\n]*\sfrom\s*['"][^'"]+['"]\s*;?/gm) || [];
  assert.equal(imports.length, 1, 'exactly one import statement');
  const specifiers = scriptSrc.match(/\bfrom\s*['"]([^'"]+)['"]/g) || [];
  assert.equal(specifiers.length, 1, 'exactly one module specifier');
});

test('the single import targets engine/js/hux.js and names only bootHux and STAMP', () => {
  assert.match(scriptSrc,
    /import\s*\{\s*bootHux\s*,\s*STAMP\s*\}\s*from\s*['"]\.\.\/\.\.\/engine\/js\/hux\.js['"]/,
    'the only import is { bootHux, STAMP } from ../../engine/js/hux.js');
  assert.equal(/from ['"][^'"]*runtime\.js['"]/.test(scriptSrc), false,
    'no second import from runtime.js');
  assert.equal(/import\s+\*\s+as/.test(scriptSrc), false, 'no namespace import');
  assert.equal(/import\s+[A-Za-z_$]/.test(scriptSrc), false, 'no default import');
  assert.equal(/from ['"][^'"]*one-job\.js['"]/.test(scriptSrc), false,
    'no direct primitive import');
});

// --- declared surface: job host, one textarea, one Save, one Undo, evidence --

test('data-hux="job" is declared once and is the only mounted host', () => {
  // Ignore prose/code-sample mentions; only real element attributes count.
  const hostSrc = htmlSrc
    .replace(/<script\b[\s\S]*?<\/script>/, '')
    .replace(/<code>[\s\S]*?<\/code>/g, '');
  const hosts = [...hostSrc.matchAll(/\bdata-hux="([^"]+)"/g)].map((m) => m[1]);
  assert.deepEqual(hosts, ['job'], 'the one declarative host is the composed job');
});

test('the page has one labelled notes textarea, one Save button, one Undo button and one evidence region', () => {
  assert.equal((htmlSrc.match(/<textarea\b/g) || []).length, 1, 'exactly one textarea');
  assert.match(htmlSrc, /<label[^>]*for="impressive-note"[^>]*>Your note<\/label>/,
    'the textarea has a real visible label');
  assert.match(htmlSrc, /id="impressive-note"[\s\S]*?data-hux-note/, 'notes host is declared');

  assert.equal((htmlSrc.match(/<button\b/g) || []).length, 2, 'exactly two authored buttons');
  assert.match(htmlSrc,
    /<button[^>]*id="impressive-save"[^>]*>Save and show proof<\/button>/,
    'exactly one Save and show proof button');
  assert.match(htmlSrc, /<button[^>]*id="impressive-undo"[^>]*>Undo<\/button>/,
    'exactly one Undo button');

  assert.match(htmlSrc, /<div\b[^>]*id="impressive-evidence"[\s\S]*?<\/div>/,
    'the evidence region exists and is empty');
  assert.match(htmlSrc, /id="impressive-evidence"[\s\S]*?role="region"/,
    'evidence region has an explicit role');
  assert.match(htmlSrc, /id="impressive-evidence"[\s\S]*?aria-live="polite"/,
    'the mounted evidence is announced');
  assert.match(htmlSrc, /id="impressive-evidence"[\s\S]*?data-hux="job"/,
    'the evidence region is the runtime-mounted job host');
  assert.match(htmlSrc,
    /<div[\s\S]*?id="impressive-evidence"[\s\S]*?data-hux="job"\s*><\/div>/,
    'no hand-written evidence content: the region is empty until mounted');
});

test('the wiring uses the imported runtime and the primitive result, not a local copy', () => {
  assert.match(scriptSrc, /bootHux\(document,/, 'the declared host is booted by bootHux');
  assert.match(scriptSrc, /findings:\s*FINDINGS/, 'findings are passed to the runtime');
  assert.match(scriptSrc, /result\.done === true/, 'the primitive verdict decides the outcome');
  assert.match(scriptSrc, /result\.evidence\.statement/,
    'the privacy statement comes from the primitive record');
  assert.match(scriptSrc, /result\.undo\(\)/, 'undo is the primitive undo');
  assert.match(scriptSrc, /stampEl\.textContent = STAMP/, 'the visible stamp is the imported literal');
});

// --- no network, no egress, no analytics, no reimplemented primitives -------

test('page and script are offline and local: no network, egress or analytics', () => {
  for (const token of FORBIDDEN) {
    assert.equal(htmlSrc.includes(token), false, `impressive.html: no ${token}`);
    assert.equal(scriptSrc.includes(token), false, `script: no ${token}`);
  }
  const refs = [...htmlSrc.matchAll(/(?:href|src)="([^"]+)"/g)].map((m) => m[1]);
  assert.ok(refs.length >= 2, 'local stylesheet references are present');
  for (const ref of refs) {
    assert.equal(/^(\.\/|\.\.\/|#)/.test(ref), true, `local reference only: ${ref}`);
  }
  assert.equal(refs.includes('../../engine/tokens/tokens.css'), true, 'engine tokens are local');
  assert.equal(refs.includes('./lab.css'), true, 'lab styles are local');
});

test('the page contains no reimplemented primitive logic', () => {
  for (const token of [
    'function oneJob', 'const oneJob', 'oneJob(', 'exactBytes', 'verdict',
    'PROOF_STATEMENT', 'const STAMP', 'STAMP =', 'written.ok', 'readBack() ==='
  ]) {
    assert.equal(scriptSrc.includes(token), false, `script does not reimplement: ${token}`);
  }
  assert.equal(/data-hux-control/.test(htmlSrc), false,
    'no negative-control arm is mounted on this surface');
});

// --- visible honesty markers and real canon data ---------------------------

test('UNVALIDATED banner and fixed NOT PROVEN stamp are visible', () => {
  assert.match(htmlSrc, /UNVALIDATED — NOT A CLAIM/, 'unvalidated banner is visible');
  assert.ok((htmlSrc.match(/NOT PROVEN — advisory, not a validated outcome/g) || []).length >= 1,
    'the fixed disclaimer is visible in the markup');
});

test('the five canon finding IDs are real, HIGH-confidence and passed as data', () => {
  const findings = canonSrc.split(/\r?\n/).filter((line) => line.trim() !== '')
    .map((line) => {
      try { return JSON.parse(line); } catch { return null; }
    })
    .filter((entry) => entry !== null && typeof entry.id === 'string');
  const byId = new Map(findings.map((entry) => [entry.id, entry]));
  assert.equal(FIVE_IDS.length, 5, 'five IDs, one per named finding');
  for (const id of FIVE_IDS) {
    assert.ok(byId.has(id), `${id} exists in canon/data/findings.jsonl`);
    assert.equal(byId.get(id).confidence, 'HIGH', `${id} confidence is HIGH`);
    assert.ok(scriptSrc.includes(id), `${id} is passed to the runtime`);
  }
  const block = scriptSrc.match(/FINDINGS = \[([^\]]*)\]/);
  assert.ok(block, 'the findings literal exists in the page');
  const idsInPage = [...block[1].matchAll(/'([A-Z]\d{2}-F\d{2})'/g)].map((m) => m[1]);
  assert.deepEqual(idsInPage, FIVE_IDS, 'exactly five IDs are passed, in order');
});
