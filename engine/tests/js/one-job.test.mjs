// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Single-job composer gate (2026-11-29). Proves the composed job is marked done
// only after an exact read-back, that the evidence card names the exact finding
// IDs, that undo restores the previous bytes and verifies them, that the
// optimistic control stays isolated in its primitive file, and that malformed
// input fails closed. Offline, deterministic, zero-dependency fake DOM; no
// clock, network, storage or analytics. NOT PROVEN — advisory, not a gate.

import test from 'node:test';
import assert from 'node:assert/strict';

import * as barrel from '../../js/index.js';
import * as hux from '../../js/hux.js';
import { oneJob, oneJobControl } from '../../js/primitives/one-job.js';
import { mountOneJob } from '../../js/adapters/dom.js';

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';
const PROOF = 'saved and read back on this device — no account, no network, no tracking';

const FINDINGS = Object.freeze([
  { id: 'P03-F22', confidence: 'HIGH' },
  { id: 'P18-F06', confidence: 'HIGH' },
  { id: 'P17-F07', confidence: 'HIGH' },
  { id: 'P07-F20', confidence: 'HIGH' },
  { id: 'P09-F11', confidence: 'HIGH' }
]);

// Local in-memory adapter with an inspectable current value. write() accepts
// the value to persist so undo() can restore the same backend byte-for-byte.
function store(initial) {
  const handle = { backend: 'memory' };
  let value = initial;
  handle.write = (next) => { value = next; return { ok: true, bytes: value }; };
  handle.readBack = () => ({ ok: true, bytes: value });
  handle.write.backend = 'memory';
  handle.readBack.backend = 'memory';
  handle.peek = () => value;
  return handle;
}

// --- tests ------------------------------------------------------------------

test('import is DOM-free; oneJob is the only new barrel arm and no control leaks', () => {
  assert.equal(globalThis.document, undefined, 'import touches no DOM');
  assert.equal(barrel.oneJob, oneJob, 'barrel exposes the composed arm');
  assert.equal(hux.oneJob, oneJob, 'the one-import surface carries it');
  assert.equal(typeof hux.mountOneJob, 'function');
  assert.equal('oneJobControl' in barrel, false, 'optimistic control is not in the barrel');
  assert.equal(Object.keys(barrel).some((name) => name.endsWith('Control')), false);
  assert.equal(barrel.CONTROL_ARMS.oneJob, 'optimistic-done', 'control is a NAME only');
  // The older negative arms are still names only, never implementations.
  assert.equal(barrel.CONTROL_ARMS.verifiedCompletion, 'optimistic-done');
  assert.equal(barrel.CONTROL_ARMS.honestProgress, 'timer-driven');
  assert.equal('verifiedCompletionControl' in barrel, false);
  assert.equal('honestProgressControl' in barrel, false);
});

test('done is true only after an exact read-back comparison', () => {
  const good = store('old note');
  const ok = oneJob({
    write: good.write, readBack: good.readBack,
    note: 'new note', previous: 'old note', findings: FINDINGS
  });
  assert.equal(ok.done, true);
  assert.deepEqual(Object.keys(ok).sort(),
    ['done', 'evidence', 'quotedNote', 'stamp', 'undo'].sort(),
    'the result requires no extra step');

  const mismatch = store('old note');
  mismatch.readBack = () => ({ ok: true, bytes: 'a different note' });
  const bad = oneJob({
    write: mismatch.write, readBack: mismatch.readBack,
    note: 'new note', previous: 'old note', findings: FINDINGS
  });
  assert.equal(bad.done, false, 'a read-back mismatch never says done');
  assert.equal(bad.evidence.statement, null, 'the proof statement is withheld on failure');
  assert.equal(bad.evidence.verdict, 'not-verified');

  const refused = {
    backend: 'memory', write: () => false, readBack: () => ({ bytes: 'new note' })
  };
  assert.equal(oneJob({
    write: refused.write, readBack: refused.readBack, note: 'new note', findings: FINDINGS
  }).done, false, 'a refused write never says done');

  const noReadBack = store('old note');
  assert.equal(oneJob({ write: noReadBack.write, note: 'new note' }).done, false,
    'no read-back adapter means no done');
});

test('the evidence card names the exact finding IDs and the fixed statement', () => {
  const s = store('');
  const result = oneJob({
    write: s.write, readBack: s.readBack,
    note: 'exact note — keep me', previous: '', findings: FINDINGS,
  });
  const evidence = result.evidence;
  assert.equal(result.quotedNote, 'exact note — keep me', 'the note is quoted verbatim');
  assert.deepEqual([...evidence.findingIds], ['P03-F22', 'P18-F06', 'P17-F07', 'P07-F20', 'P09-F11']);
  assert.deepEqual({ ...evidence.confidences }, {
    'P03-F22': 'HIGH', 'P18-F06': 'HIGH', 'P17-F07': 'HIGH', 'P07-F20': 'HIGH', 'P09-F11': 'HIGH'
  });
  assert.equal(evidence.statement, PROOF);
  assert.equal(evidence.backend, 'memory');
  assert.equal(evidence.verdict, 'verified');
  assert.equal(evidence.exactMatch, true);
  assert.equal(evidence.stamp, STAMP);
  assert.equal(result.stamp, STAMP);
  assert.deepEqual(evidence.findings.map((f) => `${f.id}:${f.confidence}`),
    FINDINGS.map((f) => `${f.id}:${f.confidence}`));
});

test('undo restores the previous bytes through the same backend and verifies them', () => {
  const s = store('old note');
  const result = oneJob({
    write: s.write, readBack: s.readBack,
    note: 'new note', previous: 'old note', findings: FINDINGS
  });
  assert.equal(s.peek(), 'new note');
  const report = result.undo();
  assert.equal(s.peek(), 'old note', 'the stored state — not just a label — changed back');
  assert.equal(report.undone, true);
  assert.equal(report.exact, true);
  assert.equal(report.restored, 'old note');
  assert.equal(report.backend, 'memory');
  assert.equal(report.stamp, STAMP);
});

test('a lossy or refused restore is never reported as an exact match', () => {
  const lossy = {
    backend: 'memory',
    write: (value) => {
      // Store a truncated copy: reading it back matches write(), not previous.
      const saved = typeof value === 'string' ? value.slice(0, 3) : value;
      lossy.current = saved;
      return { ok: true, bytes: saved };
    },
    readBack: () => ({ ok: true, bytes: lossy.current })
  };
  const result = oneJob({
    write: lossy.write, readBack: lossy.readBack,
    note: 'new note', previous: 'old note', findings: FINDINGS
  });
  const report = result.undo();
  assert.equal(report.exact, false, 'comparison is against previous, not write() output');

  const refused = oneJob({
    write: () => false, readBack: () => ({ bytes: 'old note' }),
    note: 'new note', previous: 'old note'
  });
  assert.equal(refused.undo().undone, false);
  assert.equal(refused.undo().exact, false);
});

test('the optimistic control is detectable and never becomes the default arm', () => {
  const s = store('old note');
  const args = {
    write: s.write,
    readBack: () => ({ ok: true, bytes: 'not the note' }),
    note: 'new note', previous: 'old note', findings: FINDINGS
  };
  assert.equal(oneJob(args).done, false, 'default arm detects the mismatch');
  const control = oneJobControl(args);
  assert.equal(control.done, true, 'the control claims done regardless');
  assert.equal(control.optimistic, true, 'the control announces its bad arm');
  assert.equal(control.undo().optimistic, true, 'its undo is fake too');
  assert.equal(Object.prototype.hasOwnProperty.call(control, 'verified'), false);
});

test('malformed input fails closed instead of throwing or inventing proof', () => {
  const empty = oneJob();
  assert.equal(empty.done, false);
  assert.equal(empty.quotedNote, '');
  assert.deepEqual([...empty.evidence.findingIds], []);
  assert.equal(empty.evidence.statement, null);
  assert.equal(empty.undo().exact, false);

  const hostile = oneJob({
    write: () => { throw new Error('local store refused the write'); },
    readBack: () => { throw new Error('read failed'); },
    note: { not: 'a string' },
    previous: 'old note',
    findings: 'not-an-array'
  });
  assert.equal(hostile.done, false);
  assert.equal(hostile.evidence.written, false);
  assert.deepEqual([...hostile.evidence.findingIds], []);

  const partial = oneJob({
    write: () => ({ ok: true, bytes: 1 }),
    readBack: () => ({ ok: true, bytes: '1' }),
    note: 42,
    findings: ['P03-F22', null, 7, { confidence: 'HIGH' }]
  });
  assert.equal(partial.done, false, 'type coercion cannot fake a match');
  assert.equal(partial.quotedNote, '42');
  assert.deepEqual([...partial.evidence.findingIds], ['P03-F22']);
  assert.equal(partial.undo().exact, false);
});

// --- compact DOM stub (call time only; no global document at import) ---------

function element(tag, doc = null) {
  const el = {
    tagName: String(tag).toUpperCase(),
    childNodes: [],
    attributes: [],
    style: {},
    listeners: Object.create(null),
    _text: '',
    ownerDocument: doc,
    setAttribute(name, value) {
      const key = String(name);
      const found = this.attributes.find((a) => a.name === key);
      if (found) found.value = String(value);
      else this.attributes.push({ name: key, value: String(value) });
    },
    getAttribute(name) {
      const found = this.attributes.find((a) => a.name === String(name));
      return found ? found.value : null;
    },
    appendChild(node) { this.childNodes.push(node); return node; },
    replaceChildren(...nodes) { this.childNodes = [...nodes]; this._text = ''; },
    addEventListener(type, fn) { (this.listeners[type] ||= []).push(fn); },
    dispatch(type) { for (const fn of this.listeners[type] || []) fn.call(this); },
    get textContent() {
      return this.childNodes.length
        ? this.childNodes.map((c) => c.textContent).join('')
        : this._text;
    },
    set textContent(value) {
      this.childNodes = [];
      this._text = String(value);
    }
  };
  return el;
}

function byClass(node, name, out = []) {
  if (String(node.getAttribute('class') || '').split(/\s+/).includes(name)) out.push(node);
  for (const child of node.childNodes) byClass(child, name, out);
  return out;
}

function byTag(node, tag, out = []) {
  if (node.tagName === tag) out.push(node);
  for (const child of node.childNodes) byTag(child, tag, out);
  return out;
}

test('mountOneJob renders the ending, evidence, undo and a keyboard/live region', () => {
  const doc = element('#document');
  doc.defaultView = { matchMedia: () => ({ matches: false }) };
  doc.createElement = (tag) => element(tag, doc);
  const root = doc.createElement('div');
  const s = store('old note');
  const seen = [];
  const mounted = mountOneJob({
    root, write: s.write, readBack: s.readBack,
    note: 'new note', previous: 'old note', findings: FINDINGS,
    onDone: (r) => seen.push(['done', r.done]),
    onUndo: (r) => seen.push(['undo', r.exact])
  });

  const section = byTag(root, 'SECTION')[0];
  assert.ok(section, 'mounted a calm section');
  assert.equal(section.getAttribute('data-done'), 'true');
  assert.equal(section.getAttribute('data-control'), 'false');
  assert.equal(section.getAttribute('data-backend'), 'memory');
  assert.equal(byClass(root, 'hux-job-heading')[0].textContent, 'Done — verified');
  assert.equal(byClass(root, 'hux-job-note')[0].textContent, 'new note');
  assert.equal(byClass(root, 'hux-job-statement')[0].textContent, PROOF);
  assert.equal(byClass(root, 'hux-job-statement')[0].getAttribute('aria-live'), 'polite');

  const rows = byClass(root, 'hux-finding');
  assert.deepEqual(rows.map((r) => r.textContent), FINDINGS.map((f) => `${f.id} (${f.confidence})`));
  assert.match(byClass(root, 'hux-stamp')[0].textContent, /NOT PROVEN/);

  const buttons = byTag(root, 'BUTTON');
  assert.deepEqual(buttons.map((b) => b.textContent), ['Save and show proof', 'Undo']);
  for (const button of buttons) assert.equal(button.getAttribute('type'), 'button');
  assert.deepEqual(seen, [], 'no hook fires at mount');

  buttons[1].dispatch('click'); // Undo
  assert.equal(s.peek(), 'old note');
  assert.equal(section.getAttribute('data-undo-exact'), 'true');
  assert.match(byClass(root, 'hux-undo-status')[0].textContent, /restored and read back — exact match/);
  assert.deepEqual(seen, [['undo', true]]);
  assert.equal(mounted.result.done, true, 'the handle stays live');
});

test('data-hux="job" boots declaratively with a reduced-motion aware card', () => {
  const doc = element('#document');
  doc.defaultView = { matchMedia: () => ({ matches: true }) };
  doc.createElement = (tag) => element(tag, doc);
  const host = doc.createElement('div');
  host.setAttribute('data-hux', 'job');
  host.setAttribute('data-hux-note', 'typed here');
  host.setAttribute('data-hux-previous', 'earlier text');
  const s = store('earlier text');
  doc.appendChild(host);
  doc.querySelectorAll = () => [host];

  const handles = hux.bootHux(doc, { write: s.write, readBack: s.readBack });
  assert.equal(handles.handles.length, 1);
  assert.equal(host.getAttribute('data-hux-stamp'), STAMP);
  assert.equal(handles.state().job.length, 1);
  assert.equal(byClass(host, 'hux-job-note')[0].textContent, 'typed here');
  assert.equal(byTag(host, 'SECTION')[0].getAttribute('data-reduced-motion'), 'true');
  handles.destroy();
});
