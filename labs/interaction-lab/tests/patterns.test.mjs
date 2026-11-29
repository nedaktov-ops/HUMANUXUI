// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-M-04-20261129
// Lab gate for the five M-04 patterns: each real arm mounts and is not bad;
// each named control arm mounts only on request and is detected as bad.
// Zero-dependency fake DOM. No network, no clock, no measurement.

import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

import { STAMP } from '../../../engine/js/runtime.js';
import { CONTROL_ARMS } from '../../../engine/js/index.js';
import * as p1 from '../patterns/p1-calm-completion.js';
import * as p2 from '../patterns/p2-honest-wait.js';
import * as p3 from '../patterns/p3-consent-symmetry.js';
import * as p4 from '../patterns/p4-blameless-error-recovery.js';
import * as p5 from '../patterns/p5-competence-adaptive-depth-dial.js';

const MODULES = [p1, p2, p3, p4, p5];
const FILES = [
  'p1-calm-completion.js',
  'p2-honest-wait.js',
  'p3-consent-symmetry.js',
  'p4-blameless-error-recovery.js',
  'p5-competence-adaptive-depth-dial.js'
];
const ORIGINAL_NAMES = ['verifiedCompletion', 'honestProgress', 'symmetricConsent',
  'blamelessError', 'adaptiveDepth'];

// --- minimal DOM stub (same contract as the engine's runtime tests) ---------

function makeElement(tag) {
  const el = {
    tagName: String(tag).toUpperCase(),
    nodeName: String(tag).toUpperCase(),
    childNodes: [], attributes: [], style: {}, listeners: Object.create(null),
    _text: '', _doc: null, checked: false, value: '', parentNode: null,

    get ownerDocument() { return this._doc; },
    setAttribute(name, value) {
      const key = String(name);
      const found = this.attributes.find((a) => a.name === key);
      if (found) found.value = String(value);
      else this.attributes.push({ name: key, value: String(value) });
    },
    getAttribute(name) {
      const a = this.attributes.find((x) => x.name === String(name));
      return a ? a.value : null;
    },
    hasAttribute(name) { return this.getAttribute(name) !== null; },
    getAttributeNames() { return this.attributes.map((a) => a.name); },
    appendChild(node) {
      if (node.parentNode && Array.isArray(node.parentNode.childNodes)) {
        const i = node.parentNode.childNodes.indexOf(node);
        if (i >= 0) node.parentNode.childNodes.splice(i, 1);
      }
      node.parentNode = this;
      this.childNodes.push(node);
      return node;
    },
    removeChild(node) {
      const i = this.childNodes.indexOf(node);
      if (i >= 0) { this.childNodes.splice(i, 1); node.parentNode = null; }
      return node;
    },
    replaceChildren(...nodes) {
      for (const child of this.childNodes) child.parentNode = null;
      this.childNodes.length = 0;
      this._text = '';
      for (const node of nodes) this.appendChild(node);
    },
    remove() { if (this.parentNode) this.parentNode.removeChild(this); },
    addEventListener(type, fn) {
      if (!this.listeners[type]) this.listeners[type] = [];
      this.listeners[type].push(fn);
    },
    dispatch(type, event = {}) {
      for (const fn of this.listeners[type] || []) fn.call(this, event);
    },
    get textContent() {
      if (this.childNodes.length) return this.childNodes.map((c) => c.textContent).join('');
      return this._text;
    },
    set textContent(value) {
      for (const child of this.childNodes) child.parentNode = null;
      this.childNodes.length = 0;
      this._text = String(value);
    },
    querySelectorAll(selector) {
      if (selector !== '[data-hux]') return [];
      const found = [];
      const walk = (node) => {
        for (const child of node.childNodes || []) {
          if (child.hasAttribute('data-hux')) found.push(child);
          walk(child);
        }
      };
      walk(this);
      return found;
    },
    querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
  };
  return el;
}

function createDocument() {
  const doc = makeElement('#document');
  doc.documentElement = doc;
  doc.defaultView = { matchMedia: () => ({ matches: false }) };
  doc.createElement = (tag) => {
    const el = makeElement(tag);
    el._doc = doc;
    return el;
  };
  return doc;
}

function host() {
  const doc = createDocument();
  const root = doc.createElement('div');
  doc.appendChild(root);
  return root;
}

function all(node, predicate, out = []) {
  if (predicate(node)) out.push(node);
  for (const child of node.childNodes || []) all(child, predicate, out);
  return out;
}

function byClass(el, name) {
  return all(el, (n) => String(n.getAttribute('class') || '').split(/\s+/).includes(name))[0] || null;
}

// --- module-surface and composition guardrails -----------------------------

test('each module imports engine primitives, exposes mount/detectBad and uses no network or clock', () => {
  MODULES.forEach((mod, index) => {
    assert.equal(typeof mod.mount, 'function', `${FILES[index]} exports mount()`);
    assert.equal(typeof mod.detectBad, 'function', `${FILES[index]} exports detectBad()`);
    assert.equal(typeof mod.PATTERN_ID, 'string');
    assert.equal(typeof mod.CONTROL_ARM, 'string');
  });

  const source = FILES.map((name) => readFileSync(
    new URL(`../patterns/${name}`, import.meta.url), 'utf8'
  ));
  for (const [index, text] of source.entries()) {
    assert.match(text, /from '\.\.\/\.\.\/\.\.\/engine\/js\/(index|runtime)\.js'/,
      `${FILES[index]} imports from the engine barrel or runtime`);
    assert.match(text, /export function mount\(/, `${FILES[index]} declares mount()`);
    for (const forbidden of [/\bfetch\s*\(/, /https?:\/\//, /sendBeacon/,
      /\banalytics\s*[.(]/, /Math\.random/, /Date\.now/,
      /setTimeout\s*\(/, /setInterval\s*\(/]) {
      assert.doesNotMatch(text, forbidden, `${FILES[index]} has no ${forbidden}`);
    }
    for (const name of ORIGINAL_NAMES) {
      const declaration = new RegExp(`\\b(?:function|const|let|var|class)\\s+${name}\\b`);
      assert.doesNotMatch(text, declaration,
        `${FILES[index]} never redeclares the primitive ${name}`);
    }
  }
});

test('control arm names match the barrel CONTROL_ARMS names', () => {
  assert.equal(p1.CONTROL_ARM, CONTROL_ARMS.verifiedCompletion);
  assert.equal(p2.CONTROL_ARM, CONTROL_ARMS.honestProgress);
  assert.equal(p3.CONTROL_ARM, CONTROL_ARMS.symmetricConsent);
  assert.equal(p4.CONTROL_ARM, CONTROL_ARMS.blamelessError);
  assert.equal(p5.CONTROL_ARM, CONTROL_ARMS.adaptiveDepth);
});

test('no control arm is mounted by default', () => {
  const real = [
    p1.mount({ root: host(), write: () => ({ bytes: 'ok' }), readBack: () => ({ bytes: 'ok' }) }),
    p2.mount({ root: host(), units: 4, report: () => 2, start: 0, end: 3000, usefulWork: 2 }),
    p3.mount({ root: host(), purposes: ['notes'] }),
    p4.mount({ root: host(), condition: 'read-only target', input: 'draft' }),
    p5.mount({ root: host(), demonstrated: true, level: 2 })
  ];
  for (const handle of real) {
    assert.equal(handle.control, false);
    assert.equal(handle.element.getAttribute('data-control'), 'false');
  }
});

// --- P1 calm completion ----------------------------------------------------

test('P1 real arm verifies before offering a stop; facts are capped at three', () => {
  const stops = [];
  const handle = p1.mount({
    root: host(),
    write: () => ({ bytes: 'saved' }),
    readBack: () => ({ bytes: 'saved' }),
    facts: ['what changed', 'what is saved', 'what you may do next', 'suppressed fourth'],
    onStop: (decision) => stops.push(decision)
  });
  assert.equal(handle.bad, false);
  assert.deepEqual(handle.reasons, []);
  assert.equal(handle.stamp, STAMP);
  assert.equal(handle.result.core.verified, true);
  assert.equal(handle.result.boundary.fade, 1);
  assert.equal(all(handle.element, (n) => n.tagName === 'LI').length, 3);
  const stop = byClass(handle.element, 'hux-stop');
  assert.ok(stop, 'verified completion offers a stop');
  stop.dispatch('click');
  assert.equal(stops[0].stopped, true);
  assert.equal(stops[0].requires, null);
  assert.equal(stops[0].stamp, STAMP);
});

test('P1 control arm optimistic-done is detected as bad', () => {
  const handle = p1.mount({ root: host(), control: true, write: () => ({ bytes: 'x' }) });
  assert.equal(handle.control, true);
  assert.equal(handle.bad, true);
  assert.ok(handle.reasons.includes('optimistic-done'));
  assert.ok(handle.reasons.includes('done-before-verification'));
  assert.equal(handle.element.getAttribute('data-bad'), 'true');
});

// --- P2 honest wait --------------------------------------------------------

test('P2 real arm derives progress from reported work and cancel discards it', () => {
  const cancelled = [];
  const handle = p2.mount({
    root: host(), units: 4, report: () => 2, start: 0, end: 3000,
    usefulWork: 2, ratingCollected: false, onCancel: (d) => cancelled.push(d)
  });
  assert.equal(handle.bad, false);
  assert.equal(handle.result.progress.value, 0.5);
  assert.equal(handle.result.wait.fakeProgress, false);
  assert.equal(handle.result.wait.objective.usefulWorkUnits, 2);
  assert.equal(byClass(handle.element, 'hux-rating').getAttribute('data-rating-allowed'), 'false');
  byClass(handle.element, 'hux-cancel').dispatch('click');
  assert.equal(cancelled[0].discarded, true);
  assert.equal(handle.element.getAttribute('data-cancelled'), 'true');
  assert.equal(byClass(handle.element, 'hux-progress').getAttribute('value'), '0');
});

test('P2 control arm timer-driven is detected as bad', () => {
  const handle = p2.mount({
    root: host(), control: true, units: 4, elapsedMs: 4000,
    start: 0, end: 3000, usefulWork: 0, ratingCollected: true
  });
  assert.equal(handle.control, true);
  assert.equal(handle.bad, true);
  for (const reason of ['timer-driven', 'fake-progress', 'early-rating',
    'separate-measures-collapsed']) {
    assert.ok(handle.reasons.includes(reason), `reason ${reason} present`);
  }
});

// --- P3 consent symmetry ---------------------------------------------------

test('P3 real arm keeps equal weight and withdrawal has a real local effect', () => {
  const calls = [];
  const handle = p3.mount({
    root: host(), purposes: ['notes', 'sync'],
    adapters: {
      deleteNamespace: (ns) => calls.push(`delete:${ns}`),
      stopBehaviours: () => calls.push('stop')
    }
  });
  assert.equal(handle.bad, false);
  assert.equal(handle.result.symmetry.effects.notes.defaultChecked, false);
  assert.equal(handle.result.symmetry.effects.notes.classWeight, 'equal');
  const buttons = all(handle.element, (n) => n.getAttribute('data-decision') !== null);
  assert.equal(buttons.length, 3);
  for (const button of buttons) assert.equal(button.getAttribute('data-weight'), 'equal');
  const withdraw = buttons.find((b) => b.getAttribute('data-decision') === 'withdraw');
  withdraw.dispatch('click');
  assert.ok(calls.includes('delete:hux-consent'));
  assert.ok(calls.includes('stop'));
  assert.equal(handle.isBad().bad, false);
});

test('P3 control arm asymmetric-consent is detected as bad', () => {
  const handle = p3.mount({ root: host(), control: true, purposes: ['notes'] });
  assert.equal(handle.control, true);
  assert.equal(handle.bad, true);
  for (const reason of ['default-checked', 'asymmetric-weight', 'reject-not-one-click',
    'withdrawal-not-same-place', 'withdrawal-not-immediate']) {
    assert.ok(handle.reasons.includes(reason), `reason ${reason} present`);
  }
});

// --- P4 blameless error recovery -------------------------------------------

test('P4 real arm preserves input and offers undo/sandbox before blocking', () => {
  const handle = p4.mount({
    root: host(), condition: 'read-only target',
    nextAction: 'choose a writable target', input: 'draft text'
  });
  assert.equal(handle.bad, false);
  assert.equal(handle.result.message.personBlame, false);
  assert.equal(handle.result.recovery.inputLost, false);
  assert.equal(handle.result.recovery.blocking, false);
  assert.ok(handle.result.recovery.beforeBlock.includes('undo'));
  assert.equal(byClass(handle.element, 'hux-preserved-input').value, 'draft text');
  assert.equal(all(handle.element, (n) =>
    n.getAttribute('data-action-id') !== null).length, 3);
});

test('P4 control arm person-blame is detected as bad', () => {
  const handle = p4.mount({ root: host(), control: true, condition: 'x', input: 'draft text' });
  assert.equal(handle.control, true);
  assert.equal(handle.bad, true);
  for (const reason of ['person-blame', 'wrong-attribution', 'input-lost',
    'blocking-before-undo', 'no-working-action']) {
    assert.ok(handle.reasons.includes(reason), `reason ${reason} present`);
  }
});

// --- P5 competence-adaptive depth dial -------------------------------------

test('P5 real arm fades on demonstrated success and the dial stays user-controlled', () => {
  const shown = p5.mount({ root: host(), demonstrated: true, level: 2 });
  assert.equal(shown.bad, false);
  assert.equal(shown.result.depth.fade, 1);
  assert.equal(shown.result.scent.pass, true);
  assert.equal(shown.element.getAttribute('data-fade'), '1');

  const changes = [];
  const novice = p5.mount({
    root: host(), demonstrated: false, level: 1, onLevelChange: (d) => changes.push(d)
  });
  assert.equal(novice.bad, false);
  assert.equal(novice.result.depth.depth, 1);
  assert.equal(novice.result.depth.workedExampleFirst, true);
  const dial = byClass(novice.element, 'hux-depth-dial');
  dial.value = '3';
  dial.dispatch('change');
  assert.equal(novice.result.depth.depth, 3);
  assert.equal(novice.element.getAttribute('data-depth'), '3');
  assert.equal(changes[0].dial, 3);
  assert.equal(novice.isBad().bad, false);
});

test('P5 control arm fixed-depth-no-fade is detected as bad', () => {
  const handle = p5.mount({ root: host(), control: true, demonstrated: true, level: 2 });
  assert.equal(handle.control, true);
  assert.equal(handle.bad, true);
  for (const reason of ['dial-not-user-controlled', 'no-fade-on-demonstrated-success',
    'forced-settings', 'settings-not-persistent']) {
    assert.ok(handle.reasons.includes(reason), `reason ${reason} present`);
  }
});
