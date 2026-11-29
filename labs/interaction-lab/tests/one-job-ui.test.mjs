// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-A6-ONE-JOB-UI-20261129
// NOT PROVEN — advisory, not a validated outcome
//
// UI-surface gate for the one-job product surface. Proves the single-page shape
// (one labelled textarea, one primary Save and show proof button, one Undo
// button, one dedicated evidence region), zero network/egress, that the
// negative-control arms stay inert until an explicit click, that the five
// finding IDs really exist in canon, and that lab.js IMPORTS mountOneJob from
// the barrel rather than reimplementing oneJob. Zero-dependency fake DOM;
// no browser, clock, storage, network or analytics. NOT PROVEN.

import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const HERE = new URL('./', import.meta.url);
const htmlSrc = readFileSync(new URL('../index.html', HERE), 'utf8');
const jsSrc = readFileSync(new URL('../lab.js', HERE), 'utf8');
const cssSrc = readFileSync(new URL('../lab.css', HERE), 'utf8');
const canonSrc = readFileSync(new URL('../../../canon/data/findings.jsonl', HERE), 'utf8');

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';
// One canon ID per named finding F1–F5 (section (d) of IMPRESSIVE-TARGET.md).
const FIVE_IDS = ['P03-F22', 'P18-F06', 'P17-F07', 'P07-F20', 'P09-F11'];

// Forbidden tokens are assembled so this test file never itself contains a
// literal network call or claim string that a source grep could flag.
const FORBIDDEN = [
  'fet' + 'ch(', 'http' + 's://', 'http://', 'XMLHttp' + 'Request',
  'Web' + 'Socket', 'send' + 'Beacon', 'data' + 'Layer', 'g' + 'tag',
  'inner' + 'HTML', 'googletag' + 'manager', 'analy' + 'tics('
];

const sectionMatch = htmlSrc.match(/<section id="one-job"[\s\S]*?<\/section>/);
const sectionSrc = sectionMatch ? sectionMatch[0] : '';

// --- static surface checks ---------------------------------------------------

test('one-job section exists with one labelled text box, one primary button, one Undo and one evidence region', () => {
  assert.ok(sectionMatch, 'the one-job section is present in index.html');
  assert.match(sectionSrc, /One job — Save and show proof/);

  assert.equal((sectionSrc.match(/<textarea\b/g) || []).length, 1, 'exactly one textarea');
  assert.match(sectionSrc, /<label[^>]*for="one-job-note"[^>]*>Your note<\/label>/,
    'the textarea has a real visible label');
  assert.match(sectionSrc, /id="one-job-note"/);

  assert.equal((sectionSrc.match(/<button\b/g) || []).length, 2, 'exactly two buttons');
  assert.match(sectionSrc, /<button[^>]*id="one-job-save"[^>]*class="[^"]*one-job-save[^"]*"[^>]*>Save and show proof<\/button>/,
    'exactly one primary Save and show proof button');
  assert.match(sectionSrc, /<button[^>]*id="one-job-undo"[^>]*>Undo<\/button>/,
    'exactly one Undo button');

  assert.match(sectionSrc, /id="one-job-evidence"/, 'dedicated evidence region');
  assert.match(sectionSrc, /role="region"/);
  assert.match(sectionSrc, /aria-live="polite"/);
  assert.match(sectionSrc, /NOT PROVEN — advisory, not a validated outcome/);
  assert.match(sectionSrc, /no account, no network, no tracking/);

  // The target surface does not add a host to the runtime's 17 + 17 host set.
  assert.equal(/data-hux="/.test(sectionSrc), false, 'no data-hux host in the one-job section');
  const hosts = [...htmlSrc.matchAll(/\bdata-hux="([^"]+)"/g)].map((m) => m[1]);
  assert.equal(hosts.length, 34, '17 default arms and 17 labelled controls unchanged');
  assert.equal(hosts.includes('job'), false, 'no auto-mounted job host');
  assert.match(htmlSrc, /UNVALIDATED — NOT A CLAIM/, 'banner retained');
  assert.match(htmlSrc, /data-hux-stamp/, 'stamp host retained');
  assert.match(htmlSrc, /<script type="module" src="\.\/lab\.js">/, 'single local script');
});

test('page, script and styles are offline and local: no network, egress or analytics', () => {
  for (const [label, source] of [
    ['index.html', htmlSrc], ['lab.js', jsSrc], ['lab.css', cssSrc]
  ]) {
    for (const token of FORBIDDEN) {
      assert.equal(source.includes(token), false, `${label}: no ${token}`);
    }
  }
  const refs = [...htmlSrc.matchAll(/(?:href|src)="([^"]+)"/g)].map((m) => m[1]);
  for (const ref of refs) {
    assert.equal(/^(\.\/|\.\.\/|#)/.test(ref), true, `local reference only: ${ref}`);
  }
  assert.match(htmlSrc, /href="\.\.\/\.\.\/engine\/tokens\/tokens\.css"/);
  assert.match(htmlSrc, /href="\.\/lab\.css"/);
  assert.match(cssSrc, /system-ui/, 'system fonts only');
  assert.match(cssSrc, /prefers-reduced-motion: reduce/, 'OS motion preference honoured');
  assert.match(cssSrc, /:focus-visible/, 'keyboard-visible focus');
  assert.match(cssSrc, /\.one-job-evidence:empty \{ display: none; \}/,
    'evidence region is visually inert until it has content');
  assert.match(cssSrc, /\.hux-evidence-card/, 'calm result card styled');
});

test('lab.js imports the one-job adapter from the barrel and never reimplements oneJob', () => {
  assert.match(jsSrc,
    /import \* as oneJobBarrel from ['"]\.\.\/\.\.\/engine\/js\/hux\.js['"]/,
    'the adapter is imported from the public barrel');
  assert.match(jsSrc, /const\s*\{\s*mountOneJob\s*\}\s*=\s*oneJobBarrel/,
    'mountOneJob is resolved from that import');
  assert.match(jsSrc, /mountJobSurface\(document\)/, 'the surface is mounted at load');
  assert.equal(/\bfunction\s+oneJob\s*\(/.test(jsSrc), false, 'oneJob is not redeclared');
  assert.equal(/\b(?:const|let|var|class)\s+oneJob\b/.test(jsSrc), false,
    'oneJob is not redefined');
  assert.equal(/from ['"][^'"]*one-job\.js['"]/.test(jsSrc), false,
    'no second primitive import path');
  assert.match(jsSrc, /makeLocalNoteStore/, 'caller-supplied local adapter');
  assert.match(jsSrc, /write:\s*writeNote/, 'local write injected');
  assert.match(jsSrc, /readBack:\s*readNote/, 'local readBack injected');
  assert.match(jsSrc, /writeNote\.backend\s*=\s*store\.backend/, 'backend is declared on the adapter');
  assert.match(jsSrc, /findings:\s*\[\.\.\.JOB_FINDINGS\]/, 'five findings reach the adapter');
});

test('the five chosen IDs are real canon findings with the stated confidence', () => {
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
    assert.ok(jsSrc.includes(id), `${id} is passed by the UI`);
  }
  const block = jsSrc.match(/JOB_FINDINGS = Object\.freeze\(\[([\s\S]*?)\]\)/);
  assert.ok(block, 'the findings array exists in lab.js');
  const idsInJs = [...block[1].matchAll(/'([A-Z]\d{2}-F\d{2})'/g)].map((m) => m[1]);
  assert.deepEqual(idsInJs, FIVE_IDS, 'exactly five findings are passed, in order');
});

test('negative-control arms are inert until the explicit enable click', () => {
  const controlAt = htmlSrc.indexOf('id="control-zone"');
  assert.ok(controlAt !== -1, 'control zone present');
  assert.match(htmlSrc.slice(controlAt, controlAt + 160), /\bhidden\b/,
    'control region starts hidden');
  const controlMarks = [...htmlSrc.matchAll(/data-hux-control="true"/g)].map((m) => m.index);
  assert.equal(controlMarks.length, 17, '17 labelled negative controls');
  for (const at of controlMarks) {
    assert.ok(at > controlAt, 'every negative control sits inside the hidden zone');
  }
  assert.equal(/data-hux-control/.test(sectionSrc), false,
    'the one-job section mounts no negative control');

  const fnAt = jsSrc.indexOf('function enableControlArm');
  const bootAt = jsSrc.indexOf('bootHux(controlZone)');
  assert.ok(fnAt !== -1 && bootAt > fnAt, 'control boot is inside the click handler, not at load');
  assert.equal(/\.click\(\)|dispatch\(['"]click['"]/.test(jsSrc), false,
    'no synthetic auto-click fires any control');
});

// --- dynamic wiring: actions happen only on an explicit click ----------------

function fakeElement(id) {
  return {
    id,
    _text: '',
    value: '',
    listeners: Object.create(null),
    attributes: Object.create(null),
    get textContent() { return this._text; },
    set textContent(value) { this._text = String(value); },
    setAttribute(name, value) { this.attributes[String(name)] = String(value); },
    getAttribute(name) {
      return Object.prototype.hasOwnProperty.call(this.attributes, String(name))
        ? this.attributes[String(name)] : null;
    },
    addEventListener(type, fn) { (this.listeners[type] ||= []).push(fn); },
    dispatch(type, event = {}) {
      for (const fn of this.listeners[type] || []) fn.call(this, event);
    }
  };
}

function fakeDoc() {
  const ids = [
    'one-job', 'one-job-note', 'one-job-save', 'one-job-undo',
    'one-job-status', 'one-job-evidence'
  ];
  const map = new Map(ids.map((id) => [id, fakeElement(id)]));
  return { map, getElementById: (id) => map.get(String(id)) || null };
}

test('one-job wiring stays inert until the Save click and restores on Undo', async () => {
  // lab.js resolves its lab hosts from globalThis.document at load. Supply a
  // minimal boot document with only the lab root and no one-job host: the
  // surface under test is mounted explicitly below with a stub adapter.
  const bootRoot = { querySelectorAll: () => [] };
  Object.defineProperty(globalThis, 'document', {
    configurable: true,
    writable: true,
    value: { getElementById: (id) => (id === 'lab-root' ? bootRoot : null) }
  });
  let lab;
  try {
    lab = await import('../lab.js');
  } finally {
    delete globalThis.document;
  }
  assert.equal(typeof lab.mountJobSurface, 'function');
  assert.equal(typeof lab.makeLocalNoteStore, 'function');

  const calls = [];
  // Stand-in for the imported adapter with the documented oneJob API. It
  // renders only when the authored buttons are clicked; no clock, no network.
  function stubMount(options) {
    calls.push(options);
    options.root.textContent =
      `Done — verified — ${options.note} — ${options.findings.join(', ')} — ${STAMP}`;
    return {
      element: options.root,
      result: {
        done: true,
        evidence: { statement: 'saved and read back on this device' },
        undo: () => ({ exact: true, restored: options.previous, stamp: STAMP })
      }
    };
  }

  const doc = fakeDoc();
  const handle = lab.mountJobSurface(doc, stubMount);
  assert.ok(handle, 'the surface is wired');
  const noteEl = doc.map.get('one-job-note');
  const saveEl = doc.map.get('one-job-save');
  const undoEl = doc.map.get('one-job-undo');
  const statusEl = doc.map.get('one-job-status');
  const evidenceEl = doc.map.get('one-job-evidence');

  // Inert until an explicit click: no adapter call, no evidence, no claim.
  assert.equal(calls.length, 0, 'the adapter is not called at load');
  assert.equal(evidenceEl.textContent, '', 'evidence region empty before the click');
  assert.equal(statusEl.textContent, '', 'no status claim before the click');

  const probeStore = lab.makeLocalNoteStore();
  assert.equal(probeStore.write('probe'), 'probe');
  assert.equal(probeStore.readBack(), 'probe', 'local adapter round-trips exact bytes');

  noteEl.value = 'remember the milk';
  saveEl.dispatch('click');
  assert.equal(calls.length, 1, 'one adapter call for one explicit Save click');
  const opts = calls[0];
  assert.equal(opts.root, evidenceEl, 'the evidence region is the adapter host');
  assert.equal(typeof opts.write, 'function', 'caller-supplied write is injected');
  assert.equal(typeof opts.readBack, 'function', 'caller-supplied readBack is injected');
  assert.equal(opts.write.backend, 'memory', 'in-memory local backend');
  assert.equal(opts.previous, '', 'no earlier note on the first save');
  assert.equal(opts.note, 'remember the milk', 'the typed text is what gets saved');
  assert.deepEqual(opts.findings, FIVE_IDS, 'five canon IDs reach the adapter');
  assert.equal(opts.write(opts.note), 'remember the milk');
  assert.equal(opts.readBack(), 'remember the milk', 'saved value reads back byte-for-byte');
  assert.match(evidenceEl.textContent, /Done — verified/);
  assert.match(evidenceEl.textContent, /remember the milk/);
  for (const id of FIVE_IDS) {
    assert.ok(evidenceEl.textContent.includes(id), `${id} shown in evidence`);
  }
  assert.match(statusEl.textContent, /saved and read back on this device/);

  undoEl.dispatch('click');
  assert.equal(calls.length, 1, 'Undo calls the imported undo, not a second mount');
  assert.equal(evidenceEl.getAttribute('data-undo-exact'), 'true', 'real exact restore recorded');
  assert.equal(noteEl.value, '', 'the text box shows the previous note again');
  assert.match(statusEl.textContent, /restored and read back — exact match/);
});
