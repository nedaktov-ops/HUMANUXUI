// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Runtime gate: one-import declarative boot, mapping of all five data-hux
// behaviours to their DOM mount adapters, destroy cleanup, import safety and
// call-time default root. Zero-dependency fake DOM; no network, no clock.

import test from 'node:test';
import assert from 'node:assert/strict';

// Modules are imported dynamically inside the first test so an active global
// document spy is present during their very first evaluation.
let runtime = null;

// --- minimal DOM stub -------------------------------------------------------

function makeElement(tag) {
  const el = {
    tagName: String(tag).toUpperCase(),
    nodeName: String(tag).toUpperCase(),
    childNodes: [],
    attributes: [],
    style: {},
    listeners: Object.create(null),
    _text: '',
    _doc: null,
    checked: false,
    value: '',
    parentNode: null,

    get ownerDocument() { return this._doc; },

    setAttribute(name, value) {
      const key = String(name);
      const existing = this.attributes.find((a) => a.name === key);
      if (existing) existing.value = String(value);
      else this.attributes.push({ name: key, value: String(value) });
    },
    getAttribute(name) {
      const attr = this.attributes.find((a) => a.name === String(name));
      return attr ? attr.value : null;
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
      if (i >= 0) {
        this.childNodes.splice(i, 1);
        node.parentNode = null;
      }
      return node;
    },
    replaceChildren(...nodes) {
      for (const child of this.childNodes) child.parentNode = null;
      this.childNodes.length = 0;
      this._text = '';
      for (const node of nodes) this.appendChild(node);
    },
    remove() {
      if (this.parentNode) this.parentNode.removeChild(this);
    },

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

function host(doc, attrs) {
  const el = doc.createElement('div');
  const original = doc.createElement('span');
  original.textContent = 'original content';
  el.appendChild(original);
  for (const [name, value] of Object.entries(attrs)) el.setAttribute(name, String(value));
  return el;
}

function all(node, predicate, out = []) {
  if (predicate(node)) out.push(node);
  for (const child of node.childNodes || []) all(child, predicate, out);
  return out;
}

function first(node, predicate) {
  return all(node, predicate)[0] || null;
}

function hasClass(el, name) {
  const value = el && typeof el.getAttribute === 'function' ? el.getAttribute('class') : '';
  return String(value || '').split(/\s+/).includes(name);
}

// --- tests ------------------------------------------------------------------

test('importing runtime.js and hux.js never touches the DOM', async () => {
  let accesses = 0;
  const spy = {
    querySelectorAll() { accesses++; return []; },
    createElement() { accesses++; return {}; },
    getElementsByTagName() { accesses++; return []; },
    addEventListener() { accesses++; }
  };
  Object.defineProperty(globalThis, 'document', {
    configurable: true,
    get() { accesses++; return spy; }
  });
  try {
    runtime = await import('../../js/runtime.js');
    const hux = await import('../../js/hux.js');
    assert.equal(accesses, 0, 'import must not read or call into document');
    assert.equal(typeof runtime.bootHux, 'function');
    assert.equal(typeof hux.bootHux, 'function');
    assert.equal(hux.bootHux, runtime.bootHux);
  } finally {
    delete globalThis.document;
  }
});

test('declarative boot mounts all five behaviours, is idempotent, and destroys cleanly', () => {
  const { bootHux, STAMP } = runtime;
  assert.equal(STAMP, 'NOT PROVEN — advisory, not a validated outcome');

  const doc = createDocument();
  const hosts = {
    completion: host(doc, { 'data-hux': 'completion' }),
    progress: host(doc, { 'data-hux': 'progress', 'data-hux-units': '4' }),
    consent: host(doc, { 'data-hux': 'consent', 'data-hux-purposes': 'notes,sync' }),
    error: host(doc, {
      'data-hux': 'error',
      'data-hux-condition': 'read-only target',
      'data-hux-next-action': 'choose a writable target',
      'data-hux-input': 'draft text'
    }),
    depth: host(doc, { 'data-hux': 'depth', 'data-hux-demonstrated': 'false' })
  };
  for (const el of Object.values(hosts)) doc.appendChild(el);

  const handles = bootHux(doc, {
    write: () => ({ bytes: 'ok' }),
    readBack: () => ({ bytes: 'ok' }),
    report: () => 3
  });

  assert.equal(handles.handles.length, 5, 'one handle per data-hux element');
  assert.equal(handles.state().completion[0].state, 'done');
  assert.equal(handles.state().completion[0].stamp, STAMP);

  // The stamp is present on every host and in every rendered state region.
  for (const [name, el] of Object.entries(hosts)) {
    assert.equal(el.getAttribute('data-hux-stamp'), STAMP, `${name} host carries stamp`);
    const stampNode = first(el, (n) => hasClass(n, 'hux-stamp'));
    assert.ok(stampNode, `${name} renders a stamp line`);
    assert.match(stampNode.textContent, /NOT PROVEN/);
  }

  // completion: verified only after matching write/read-back, no control arm.
  const doneWrap = first(hosts.completion, (n) => hasClass(n, 'hux-verified-completion'));
  assert.ok(doneWrap);
  assert.equal(doneWrap.getAttribute('data-state'), 'done');
  assert.equal(doneWrap.getAttribute('data-verified'), 'true');
  assert.equal(doneWrap.getAttribute('data-control'), 'false');

  // progress: value from real completed units / declared total, not elapsed time.
  const bar = first(hosts.progress, (n) => n.nodeName === 'PROGRESS');
  assert.ok(bar);
  assert.equal(bar.getAttribute('aria-valuemax'), '4');
  assert.equal(bar.getAttribute('aria-valuenow'), '0.75');
  const progressLabel = first(hosts.progress, (n) => hasClass(n, 'hux-state'));
  assert.match(progressLabel.textContent, /3 of 4 real work units/);
  assert.match(progressLabel.textContent, /NOT PROVEN/);

  // consent: two unchecked boxes, equal weight for accept and reject.
  const boxes = all(hosts.consent, (n) => n.nodeName === 'INPUT');
  assert.deepEqual(boxes.map((b) => b.getAttribute('data-purpose')), ['notes', 'sync']);
  assert.deepEqual(boxes.map((b) => b.checked), [false, false]);
  const accept = first(hosts.consent, (n) => n.getAttribute('data-decision') === 'accept');
  const reject = first(hosts.consent, (n) => n.getAttribute('data-decision') === 'reject');
  assert.equal(accept.getAttribute('data-weight'), 'equal');
  assert.equal(reject.getAttribute('data-weight'), 'equal');

  // error: condition-driven copy, input preserved, no person blame.
  const errorWrap = first(hosts.error, (n) => hasClass(n, 'hux-blameless-error'));
  assert.equal(errorWrap.getAttribute('data-person-blame'), 'false');
  const message = first(hosts.error, (n) => hasClass(n, 'hux-message'));
  assert.match(message.textContent, /read-only target/);
  assert.match(message.textContent, /NOT PROVEN/);
  const preserved = first(hosts.error, (n) => hasClass(n, 'hux-preserved-input'));
  assert.equal(preserved.value, 'draft text');

  // depth: worked example first, user dial applied, no control arm.
  const depthWrap = first(hosts.depth, (n) => hasClass(n, 'hux-adaptive-depth'));
  assert.equal(depthWrap.getAttribute('data-depth'), '1');
  const worked = first(hosts.depth, (n) => hasClass(n, 'hux-worked-example'));
  assert.equal(worked.getAttribute('data-worked-first'), 'true');

  // Repeated mount() must not bind twice.
  const before = hosts.completion.childNodes.length;
  handles.mount();
  assert.equal(handles.handles.length, 5);
  assert.equal(hosts.completion.childNodes.length, before);

  // destroy() removes the wrappers and restores the original host content.
  handles.destroy();
  assert.equal(handles.handles.length, 0);
  for (const el of Object.values(hosts)) {
    assert.equal(el.childNodes.length, 1, 'original child restored');
    assert.equal(el.childNodes[0].textContent, 'original content');
    assert.equal(first(el, (n) => hasClass(n, 'hux-stamp')), null, 'wrapper removed');
  }
});

test('bootHux() resolves the global document at call time, not at import', () => {
  const doc = createDocument();
  const el = host(doc, { 'data-hux': 'progress', 'data-hux-units': '2' });
  doc.appendChild(el);

  Object.defineProperty(globalThis, 'document', {
    configurable: true,
    writable: true,
    value: doc
  });
  let handles;
  try {
    handles = runtime.bootHux();
  } finally {
    delete globalThis.document;
  }
  assert.equal(handles.root, doc);
  assert.equal(handles.handles.length, 1);
  handles.destroy();
});
