// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-07 / DOM adapter gate. A minimal DOM stub proves the adapters bind the five
// primitives to elements and never reach a negative Control arm by default.
// Offline, deterministic; no real DOM, clock, network or storage.

import test from 'node:test';
import assert from 'node:assert/strict';

import {
  mountVerifiedCompletion,
  mountHonestProgress,
  mountSymmetricConsent,
  mountBlamelessError,
  mountAdaptiveDepth
} from '../../js/adapters/dom.js';

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

// --- Minimal DOM stub -------------------------------------------------------

class FakeElement {
  constructor(tag, doc) {
    this.tagName = String(tag).toUpperCase();
    this.ownerDocument = doc;
    this.attributes = Object.create(null);
    this.children = [];
    this.parentNode = null;
    this._text = '';
    this.listeners = Object.create(null);
    this.checked = false;
    this.value = '';
    this.style = {};
  }
  get className() { return this.getAttribute('class') || ''; }
  set className(v) { this.setAttribute('class', String(v)); }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return name in this.attributes ? this.attributes[name] : null; }
  hasAttribute(name) { return name in this.attributes; }
  appendChild(child) { child.parentNode = this; this.children.push(child); return child; }
  replaceChildren(...nodes) {
    this.children = [];
    this._text = '';
    for (const n of nodes) { n.parentNode = this; this.children.push(n); }
  }
  addEventListener(type, fn) { (this.listeners[type] ||= []).push(fn); }
  dispatch(type) { for (const fn of this.listeners[type] || []) fn({ type, target: this }); }
  get textContent() {
    return this._text + this.children.map((c) => c.textContent).join('');
  }
  set textContent(v) { this._text = String(v); this.children = []; }
}

function makeDom({ reduced = false } = {}) {
  const doc = {
    createElement(tag) { return new FakeElement(tag, doc); },
    defaultView: {
      matchMedia(query) {
        return { matches: reduced === true && /prefers-reduced-motion/.test(query) };
      }
    }
  };
  const root = new FakeElement('div', doc);
  return { doc, root };
}

function walk(el, out = []) { out.push(el); for (const c of el.children) walk(c, out); return out; }
function all(el, fn) { return walk(el).filter(fn); }
function first(el, fn) { return all(el, fn)[0]; }
function byTag(el, tag) { return all(el, (n) => n.tagName === tag.toUpperCase()); }
function byClass(el, cls) { return all(el, (n) => n.className.split(/\s+/).includes(cls)); }
function byAttr(el, name, value) {
  return all(el, (n) => (value === undefined ? n.hasAttribute(name) : n.getAttribute(name) === value));
}
function ownText(el) { return el._text; }

// --- Tests ------------------------------------------------------------------

test('import is DOM-free and every adapter mounts into the supplied root', () => {
  // Node has no global document; a module-scope DOM touch would have thrown.
  assert.equal(typeof globalThis.document, 'undefined');
  assert.equal(typeof globalThis.window, 'undefined');

  const mounts = [
    (root) => mountVerifiedCompletion({ root, write: () => ({ bytes: 'x' }), readBack: () => ({ bytes: 'x' }) }),
    (root) => mountHonestProgress({ root, units: 10, report: () => 5 }),
    (root) => mountSymmetricConsent({ root, purposes: ['notes'] }),
    (root) => mountBlamelessError({ root, condition: 'read-only', input: 'draft' }),
    (root) => mountAdaptiveDepth({ root, demonstrated: false })
  ];
  for (const mount of mounts) {
    const { root } = makeDom();
    const out = mount(root);
    assert.equal(root.children.length, 1, 'exactly one section mounted');
    assert.equal(root.children[0].tagName, 'SECTION', 'semantic section element');
    assert.ok(out.element.className.startsWith('hux '));
    assert.match(ownText(first(root.children[0], (n) => n.className.includes('hux-stamp'))), /NOT PROVEN/);
  }
});

test('mountVerifiedCompletion: done waits for verified read-back (default), optimistic only under control', () => {
  const seen = [];
  const mismatch = makeDom();
  const pending = mountVerifiedCompletion({
    root: mismatch.root,
    write: () => ({ bytes: 'payload' }),
    readBack: () => ({ bytes: 'corrupted' }),
    onDone: (r) => seen.push(r)
  });
  assert.equal(pending.result.state, 'pending');
  assert.equal(pending.result.verified, false);
  assert.equal(pending.element.getAttribute('data-verified'), 'false');
  assert.equal(pending.element.getAttribute('data-optimistic'), 'false');
  assert.match(ownText(byClass(mismatch.root, 'hux-state')[0]), /State: pending — NOT PROVEN/);
  assert.equal(seen.length, 0, 'onDone NOT called until read-back verifies');

  const match = makeDom();
  const done = mountVerifiedCompletion({
    root: match.root,
    write: () => ({ bytes: 'payload' }),
    readBack: () => ({ bytes: 'payload' }),
    onDone: (r) => seen.push(r)
  });
  assert.equal(done.result.verified, true);
  assert.equal(done.element.getAttribute('data-verified'), 'true');
  assert.match(ownText(byClass(match.root, 'hux-state')[0]), /State: done — NOT PROVEN/);
  assert.equal(seen.length, 1, 'onDone called only after verified read-back');
  assert.equal(byTag(match.root, 'button').length, 1, 'keyboard-operable stop control');

  const ctrl = makeDom();
  const optimistic = mountVerifiedCompletion({
    root: ctrl.root,
    write: () => ({ bytes: 'payload' }),
    readBack: () => ({ bytes: 'corrupted' }),
    onDone: () => {},
    control: true
  });
  assert.equal(optimistic.element.getAttribute('data-control'), 'true');
  assert.equal(optimistic.element.getAttribute('data-optimistic'), 'true');
  assert.equal(optimistic.result.done, true, 'control arm is optimistic by design');
});

test('mountHonestProgress: strings derive from report, never from time (default only)', () => {
  const four = makeDom();
  mountHonestProgress({ root: four.root, units: 10, report: () => 4, });
  const label4 = ownText(byClass(four.root, 'hux-state')[0]);
  assert.match(label4, /4 of 10 real work units — NOT PROVEN/);
  assert.equal(byTag(four.root, 'progress')[0].getAttribute('value'), '0.4');
  assert.equal(first(four.root, (n) => n.tagName === 'SECTION').getAttribute('data-timer-driven'), 'false');

  const seven = makeDom();
  mountHonestProgress({ root: seven.root, units: 10, report: () => 7 });
  const label7 = ownText(byClass(seven.root, 'hux-state')[0]);
  assert.match(label7, /7 of 10 real work units — NOT PROVEN/);
  assert.notEqual(label4, label7, 'label tracks report output');

  const ctrl = makeDom();
  mountHonestProgress({ root: ctrl.root, units: 10, report: () => 4, control: true });
  assert.match(ownText(byClass(ctrl.root, 'hux-state')[0]), /timer-driven — NOT PROVEN/);
  assert.equal(first(ctrl.root, (n) => n.tagName === 'SECTION').getAttribute('data-timer-driven'), 'true');
});

test('mountSymmetricConsent: value-first, unchecked, equal weight, reversible (default only)', () => {
  const seen = [];
  const d = makeDom();
  mountSymmetricConsent({ root: d.root, purposes: ['notes', 'sync'], onDecision: (x) => seen.push(x) });

  const boxes = byAttr(d.root, 'type', 'checkbox');
  assert.equal(boxes.length, 2);
  for (const box of boxes) {
    assert.equal(box.checked, false, 'one unchecked box per optional purpose');
    assert.equal(box.getAttribute('data-weight'), 'equal');
  }
  const accept = byAttr(d.root, 'data-decision', 'accept')[0];
  const reject = byAttr(d.root, 'data-decision', 'reject')[0];
  const withdraw = byAttr(d.root, 'data-decision', 'withdraw')[0];
  assert.equal(accept.className, reject.className, 'accept/reject identical class weight');
  assert.equal(accept.getAttribute('data-weight'), 'equal');
  assert.equal(reject.getAttribute('data-weight'), 'equal');
  assert.equal(withdraw.getAttribute('data-same-place'), 'true');
  const fieldset = byTag(d.root, 'fieldset')[0];
  assert.equal(fieldset.getAttribute('data-value-first'), 'true');
  assert.equal(fieldset.getAttribute('data-withdrawal-immediate'), 'true');

  accept.dispatch('click');
  assert.equal(seen.length, 1, 'decision reported on user action');
  assert.deepEqual(Object.values(seen[0].decisions), [true, true]);
  assert.deepEqual(seen[0].result.granted.sort(), ['notes', 'sync']);
  withdraw.dispatch('click');
  assert.deepEqual(Object.values(seen[1].decisions), [false, false], 'withdrawal is reversible in place');

  const ctrl = makeDom();
  mountSymmetricConsent({ root: ctrl.root, purposes: ['marketing'], control: true });
  assert.equal(byAttr(ctrl.root, 'type', 'checkbox')[0].checked, true, 'control arm is pre-checked');
  assert.equal(byTag(ctrl.root, 'fieldset')[0].getAttribute('data-value-first'), 'false');
  assert.notEqual(byAttr(ctrl.root, 'type', 'checkbox')[0].getAttribute('data-weight'), 'equal');
});

test('mountBlamelessError: condition blamed, input preserved (default only)', () => {
  const args = {
    condition: 'the save target is read-only',
    nextAction: 'choose a writable target',
    input: 'draft text'
  };
  const d = makeDom();
  mountBlamelessError({ root: d.root, ...args });
  const section = first(d.root, (n) => n.tagName === 'SECTION');
  assert.equal(section.getAttribute('role'), 'alert');
  assert.equal(section.getAttribute('aria-live'), 'assertive');
  assert.equal(section.getAttribute('data-person-blame'), 'false');
  assert.match(ownText(byClass(d.root, 'hux-message')[0]), /because the save target is read-only\.? — NOT PROVEN/);
  assert.doesNotMatch(d.root.textContent, /you made a mistake/i);
  assert.equal(byClass(d.root, 'hux-preserved-input')[0].value, 'draft text', 'input preserved verbatim');
  assert.equal(ownText(byClass(d.root, 'hux-next-action')[0]), 'choose a writable target');

  const ctrl = makeDom();
  mountBlamelessError({ root: ctrl.root, ...args, control: true });
  assert.equal(first(ctrl.root, (n) => n.tagName === 'SECTION').getAttribute('data-person-blame'), 'true');
  assert.match(ctrl.root.textContent, /you made a mistake/i);
  assert.equal(byClass(ctrl.root, 'hux-preserved-input')[0].value, '', 'control arm loses the input');
});

test('mountAdaptiveDepth: annotations fade on demonstrated skill; reduced motion honoured', () => {
  const skilled = makeDom();
  mountAdaptiveDepth({ root: skilled.root, demonstrated: true });
  const sSection = first(skilled.root, (n) => n.tagName === 'SECTION');
  assert.equal(sSection.getAttribute('data-fade'), '1');
  assert.equal(sSection.getAttribute('data-motion'), 'os-default');
  const faded = byClass(skilled.root, 'hux-annotations')[0];
  assert.ok(faded.className.includes('hux-faded'), 'annotation layer fades');
  assert.equal(faded.getAttribute('data-fade'), '1');
  assert.equal(faded.getAttribute('aria-hidden'), 'true');
  assert.equal(byClass(skilled.root, 'hux-worked-example')[0].getAttribute('data-worked-first'), 'false');

  const novice = makeDom();
  mountAdaptiveDepth({ root: novice.root, demonstrated: false });
  assert.equal(first(novice.root, (n) => n.tagName === 'SECTION').getAttribute('data-fade'), '0');
  const shown = byClass(novice.root, 'hux-annotations')[0];
  assert.ok(!shown.className.includes('hux-faded'));
  assert.equal(shown.getAttribute('aria-hidden'), 'false');
  assert.equal(byClass(novice.root, 'hux-worked-example')[0].getAttribute('data-worked-first'), 'true');

  const still = makeDom({ reduced: true });
  mountAdaptiveDepth({ root: still.root, demonstrated: false });
  assert.equal(first(still.root, (n) => n.tagName === 'SECTION').getAttribute('data-reduced-motion'), 'true');
  assert.equal(byClass(still.root, 'hux-annotations')[0].style.transition, undefined, 'no motion when reduced');

  const moving = makeDom({ reduced: false });
  mountAdaptiveDepth({ root: moving.root, demonstrated: false });
  assert.equal(first(moving.root, (n) => n.tagName === 'SECTION').getAttribute('data-reduced-motion'), 'false');
  assert.equal(typeof byClass(moving.root, 'hux-annotations')[0].style.transition, 'string');
});

test('default path NEVER reaches a control arm; control:true is the only gate', () => {
  // Inputs that would favour every anti-pattern, mounted WITHOUT control:true.
  const cases = [
    {
      mount: (root) => mountVerifiedCompletion({ root, write: () => ({ bytes: 'x' }), readBack: () => ({ bytes: 'y' }) }),
      check: (root) => assert.equal(first(root, (n) => n.tagName === 'SECTION').getAttribute('data-optimistic'), 'false')
    },
    {
      mount: (root) => mountHonestProgress({ root, units: 10, report: () => 4 }),
      check: (root) => assert.equal(first(root, (n) => n.tagName === 'SECTION').getAttribute('data-timer-driven'), 'false')
    },
    {
      mount: (root) => mountSymmetricConsent({ root, purposes: ['marketing'] }),
      check: (root) => {
        assert.equal(byTag(root, 'fieldset')[0].getAttribute('data-value-first'), 'true');
        assert.equal(byAttr(root, 'type', 'checkbox')[0].checked, false);
      }
    },
    {
      mount: (root) => mountBlamelessError({ root, condition: 'c', nextAction: 'n', input: 'keep-me' }),
      check: (root) => {
        assert.equal(first(root, (n) => n.tagName === 'SECTION').getAttribute('data-person-blame'), 'false');
        assert.equal(byClass(root, 'hux-preserved-input')[0].value, 'keep-me');
      }
    },
    {
      mount: (root) => mountAdaptiveDepth({ root, demonstrated: true }),
      check: (root) => assert.equal(first(root, (n) => n.tagName === 'SECTION').getAttribute('data-motion'), 'os-default')
    }
  ];

  for (const { mount, check } of cases) {
    const d = makeDom();
    mount(d.root);
    const section = first(d.root, (n) => n.tagName === 'SECTION');
    assert.equal(section.getAttribute('data-control'), 'false', 'default arm selected');
    check(d.root);
    assert.match(ownText(byClass(d.root, 'hux-stamp')[0]), /NOT PROVEN/);
  }

  // With control:true the same arms flip to their named negative markers.
  const flips = [
    [(root) => mountVerifiedCompletion({ root, write: () => ({ bytes: 'x' }), control: true }), 'data-optimistic', 'true'],
    [(root) => mountHonestProgress({ root, units: 10, report: () => 4, control: true }), 'data-timer-driven', 'true'],
    [(root) => mountBlamelessError({ root, condition: 'c', input: 'i', control: true }), 'data-person-blame', 'true'],
    [(root) => mountAdaptiveDepth({ root, demonstrated: true, control: true }), 'data-motion', 'forced']
  ];
  for (const [mount, attr, expected] of flips) {
    const d = makeDom();
    mount(d.root);
    const section = first(d.root, (n) => n.tagName === 'SECTION');
    assert.equal(section.getAttribute('data-control'), 'true');
    assert.equal(section.getAttribute(attr), expected, `control arm reached only via control:true (${attr})`);
  }
});
