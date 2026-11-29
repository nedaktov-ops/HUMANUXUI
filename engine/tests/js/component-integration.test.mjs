// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// X-7 single-surface integrator gate (2026-11-29). Proves that the two
// component primitives built by X-2/X-3 are reachable from the one public
// barrel and the one declarative runtime, that both new data-hux behaviours
// mount correctly, and that neither primitive body was copied into an adapter
// or a test. Offline, deterministic; zero-dependency fake DOM; no clock,
// network, storage or analytics. NOT PROVEN — advisory, not a gate.
//
// Updated 2026-11-29 (RE-I7): the barrel/runtime surface was seventeen
// primitives and seventeen control-arm names; the four incorporated reverse-
// engineering primitives joined it. Updated again 2026-11-29: the composed
// single job (`oneJob`) is the eighteenth default arm and control-arm name.
// Dated expectation fix, not a gate change.

import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

import * as barrel from '../../js/index.js';
import * as hux from '../../js/hux.js';
import { bootHux, STAMP } from '../../js/runtime.js';

const ROOT = new URL('../../', import.meta.url);
const indexSrc = readFileSync(new URL('js/index.js', ROOT), 'utf8');
const domSrc = readFileSync(new URL('js/adapters/dom.js', ROOT), 'utf8');

const EIGHTEEN = [
  'verifiedCompletion', 'honestProgress', 'symmetricConsent', 'blamelessError',
  'adaptiveDepth', 'protectedAttention', 'soundBudget', 'waitQuality',
  'recoveryGuarantee', 'informationScent', 'localeReadiness',
  'mergeableState', 'consentEffect',
  'consentGate', 'dntSignal', 'encodeDelta', 'trustedPairing',
  'oneJob'
];

const CONTROL_NAMES = {
  verifiedCompletion: 'optimistic-done',
  honestProgress: 'timer-driven',
  symmetricConsent: 'asymmetric-consent',
  blamelessError: 'person-blame',
  adaptiveDepth: 'fixed-depth-no-fade',
  protectedAttention: 'covert-silent-nudge',
  soundBudget: 'maximal-manipulative-sound',
  waitQuality: 'fake-progress-early-rating',
  recoveryGuarantee: 'person-blame-block-no-undo',
  informationScent: 'vague-labels-no-preview',
  localeReadiness: 'hard-coded-locale',
  mergeableState: 'order-dependent-last-write-wins',
  consentEffect: 'banner-only-without-withdrawal',
  consentGate: 'allow-all-without-grant',
  dntSignal: 'ignore-all-opt-out-signals',
  encodeDelta: 'order-dependent-wire-bytes',
  trustedPairing: 'auto-trust-without-confirmation',
  oneJob: 'optimistic-done'
};

// --- compact DOM stub (import-safe, no real document) ------------------------

function element(tag, doc = null) {
  const el = {
    tagName: String(tag).toUpperCase(),
    nodeName: String(tag).toUpperCase(),
    childNodes: [],
    attributes: [],
    style: {},
    listeners: Object.create(null),
    _text: '',
    checked: false,
    value: '',
    parentNode: null,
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
    getAttributeNames() { return this.attributes.map((a) => a.name); },
    appendChild(node) {
      if (node.parentNode) node.parentNode.removeChild(node);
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
      (this.listeners[type] ||= []).push(fn);
    },
    dispatch(type, event = {}) {
      for (const fn of this.listeners[type] || []) fn.call(this, event);
    },
    get textContent() {
      return this.childNodes.length
        ? this.childNodes.map((c) => c.textContent).join('')
        : this._text;
    },
    set textContent(value) {
      for (const child of this.childNodes) child.parentNode = null;
      this.childNodes.length = 0;
      this._text = String(value);
    },
    querySelectorAll(selector) {
      if (selector !== '[data-hux]') return [];
      const out = [];
      const walk = (node) => {
        for (const child of node.childNodes || []) {
          if (child.getAttribute('data-hux') !== null) out.push(child);
          walk(child);
        }
      };
      walk(this);
      return out;
    }
  };
  return el;
}

function documentStub() {
  const doc = element('#document');
  doc.documentElement = doc;
  doc.defaultView = { matchMedia: () => ({ matches: false }) };
  doc.createElement = (tag) => element(tag, doc);
  return doc;
}

function host(doc, attrs) {
  const el = doc.createElement('div');
  for (const [name, value] of Object.entries(attrs)) el.setAttribute(name, String(value));
  el.appendChild(doc.createElement('span'));
  el.childNodes[0].textContent = 'original content';
  return el;
}

function find(node, predicate, out = []) {
  if (predicate(node)) out.push(node);
  for (const child of node.childNodes || []) find(child, predicate, out);
  return out;
}

function byClass(node, name) {
  return find(node, (n) => String(n.getAttribute('class') || '').split(/\s+/).includes(name));
}

// --- tests ------------------------------------------------------------------

test('one barrel: 18 primitives, 18 frozen control-arm names, no control bodies', () => {
  assert.equal(globalThis.document, undefined, 'import is DOM-free');
  assert.equal(EIGHTEEN.length, 18);
  assert.equal(Object.keys(barrel).length, 19);
  for (const name of EIGHTEEN) assert.equal(typeof barrel[name], 'function', name);
  assert.deepEqual(Object.keys(barrel).sort(), [...EIGHTEEN, 'CONTROL_ARMS'].sort());

  const arms = barrel.CONTROL_ARMS;
  assert.equal(Object.isFrozen(arms), true);
  assert.deepEqual(arms, CONTROL_NAMES);
  assert.equal(Object.keys(arms).length, 18);
  assert.equal(Object.keys(barrel).some((name) => name.endsWith('Control')), false,
    'no negative control is reachable from the barrel');
});

test('the one-import surface carries both new primitives, mounts and runtime', () => {
  assert.equal(hux.mergeableState, barrel.mergeableState);
  assert.equal(hux.consentEffect, barrel.consentEffect);
  assert.equal(hux.CONTROL_ARMS, barrel.CONTROL_ARMS);
  assert.equal(typeof hux.mountMergeableState, 'function');
  assert.equal(typeof hux.mountConsentEffect, 'function');
  // RE-I7 (2026-11-29): four more default arms and declarative mounts.
  for (const name of ['consentGate', 'dntSignal', 'encodeDelta', 'trustedPairing']) {
    assert.equal(hux[name], barrel[name], `${name} via the one-import surface`);
  }
  for (const name of ['mountConsentGate', 'mountDntSignal', 'mountDelta', 'mountPairing']) {
    assert.equal(typeof hux[name], 'function', `${name} via the one-import surface`);
  }
  assert.equal(hux.bootHux, bootHux);
  assert.equal(hux.STAMP, STAMP);
});

test('no primitive was copied: barrel and adapters import, delegation is by identity', () => {
  assert.match(indexSrc, /export \{ mergeableState \} from '\.\/primitives\/mergeable-state\.js'/);
  assert.match(indexSrc, /export \{ consentEffect \} from '\.\/primitives\/consent-effect\.js'/);
  assert.match(domSrc, /mergeableStateControl \} from '\.\.\/primitives\/mergeable-state\.js'/);
  assert.match(domSrc, /consentEffectControl \} from '\.\.\/primitives\/consent-effect\.js'/);

  // The mounts call the imported primitives; they do not define a local copy.
  assert.equal((domSrc.match(/function mergeableState\s*\(/g) || []).length, 0);
  assert.equal((domSrc.match(/function consentEffect\s*\(/g) || []).length, 0);
  assert.equal((domSrc.match(/function rank\s*\(/g) || []).length, 0);
  assert.equal((domSrc.match(/function purposeKeys\s*\(/g) || []).length, 0);

  const doc = documentStub();
  const mergeRoot = doc.createElement('div');
  const mergeArgs = {
    base: { theme: 'light' },
    updates: [{ key: 'theme', value: 'dark', tag: { counter: 2, actor: 'A' } }]
  };
  assert.deepEqual(hux.mountMergeableState({ root: mergeRoot, ...mergeArgs }).result,
    barrel.mergeableState(mergeArgs), 'merge mount result is the primitive result');

  const consentRoot = doc.createElement('div');
  const consentArgs = { namespace: 'ns', purposes: ['notes'], decisions: {} };
  assert.deepEqual(
    JSON.parse(JSON.stringify(hux.mountConsentEffect({ root: consentRoot, ...consentArgs }).result)),
    JSON.parse(JSON.stringify(barrel.consentEffect(consentArgs))),
    'consent-effect mount result is the primitive result'
  );
});

test('data-hux="merge" boots declaratively: deterministic state, stamp, reduced motion', () => {
  const doc = documentStub();
  const hostEl = host(doc, {
    'data-hux': 'merge',
    'data-hux-base': '{"theme":"light"}',
    'data-hux-updates': '[{"key":"theme","value":"dark","tag":{"counter":2,"actor":"A"}}]'
  });
  doc.appendChild(hostEl);

  const handles = bootHux(doc);
  assert.equal(handles.handles.length, 1);
  assert.equal(hostEl.getAttribute('data-hux-stamp'), STAMP);
  const state = handles.state().merge[0];
  assert.deepEqual(state.state, { theme: 'dark' });
  assert.equal(state.applied, 1);
  assert.deepEqual(state.conflicts, []);
  assert.equal(state.stamp, STAMP);

  const wrap = find(hostEl, (n) => n.tagName === 'SECTION')[0];
  assert.ok(wrap);
  assert.equal(wrap.getAttribute('data-control'), 'false');
  assert.equal(wrap.getAttribute('data-order-dependent'), 'false');
  assert.equal(wrap.getAttribute('data-applied'), '1');
  assert.equal(wrap.getAttribute('data-reduced-motion'), 'false');
  assert.equal(find(hostEl, (n) => byClass(n, 'hux-stamp').length > 0).length > 0, true);
  assert.match(byClass(hostEl, 'hux-stamp')[0].textContent, /NOT PROVEN/);

  const buttons = find(hostEl, (n) => n.tagName === 'BUTTON');
  assert.equal(buttons.length > 0, true, 'keyboard-operable replay control present');
  for (const button of buttons) assert.equal(button.getAttribute('type'), 'button');
  buttons[0].dispatch('click');
  assert.match(byClass(hostEl, 'hux-stamp')[0].textContent, /NOT PROVEN/,
    'advisory replay keeps the stamp visible');

  handles.destroy();
  assert.equal(handles.handles.length, 0);
  assert.equal(hostEl.childNodes.length, 1);
  assert.equal(hostEl.childNodes[0].textContent, 'original content');
});

test('data-hux="consent-effect" boots: withdrawal invokes real effects, grant does not', () => {
  const doc = documentStub();
  const hostEl = host(doc, {
    'data-hux': 'consent-effect',
    'data-hux-namespace': 'notes-store',
    'data-hux-purposes': 'notes,sync'
  });
  doc.appendChild(hostEl);

  const calls = { deleteNamespace: [], stopBehaviours: 0 };
  const handles = bootHux(doc, {
    adapters: {
      deleteNamespace: (ns) => calls.deleteNamespace.push(ns),
      stopBehaviours: () => { calls.stopBehaviours += 1; }
    }
  });
  assert.equal(handles.handles.length, 1);
  assert.equal(hostEl.getAttribute('data-hux-stamp'), STAMP);
  assert.deepEqual(calls, { deleteNamespace: [], stopBehaviours: 0 },
    'a default grant never deletes state or stops behaviours');

  const state = handles.state()['consent-effect'][0];
  assert.deepEqual(state.granted, []);
  assert.equal(state.export.stamp, STAMP);
  assert.equal(state.export.withdrawal.effective, false);

  const wrap = find(hostEl, (n) => n.tagName === 'SECTION')[0];
  const fieldset = find(hostEl, (n) => n.tagName === 'FIELDSET')[0];
  assert.ok(wrap && fieldset);
  assert.equal(wrap.getAttribute('data-control'), 'false');
  assert.equal(wrap.getAttribute('data-value-first'), 'true');
  assert.equal(wrap.getAttribute('data-withdrawal-effective'), 'false');
  assert.equal(wrap.getAttribute('data-reduced-motion'), 'false');
  assert.match(byClass(hostEl, 'hux-stamp')[0].textContent, /NOT PROVEN/);

  const boxes = find(hostEl, (n) => n.tagName === 'INPUT');
  assert.deepEqual(boxes.map((b) => b.getAttribute('data-purpose')), ['notes', 'sync']);
  assert.deepEqual(boxes.map((b) => b.checked), [false, false]);
  for (const button of find(hostEl, (n) => n.tagName === 'BUTTON')) {
    assert.equal(button.getAttribute('type'), 'button');
  }

  const withdraw = find(hostEl, (n) => n.getAttribute('data-decision') === 'withdraw')[0];
  withdraw.dispatch('click');
  assert.deepEqual(calls.deleteNamespace, ['notes-store'],
    'withdrawal deletes the declared namespace through the injected adapter');
  assert.equal(calls.stopBehaviours, 1, 'withdrawal stops behaviours exactly once');
  assert.equal(find(hostEl, (n) => n.tagName === 'SECTION')[0]
    .getAttribute('data-withdrawal-effective'), 'true');
  assert.match(byClass(hostEl, 'hux-stamp')[0].textContent, /NOT PROVEN/,
    'withdrawal keeps the stamp visible');
  assert.equal(handles.state()['consent-effect'][0].export.withdrawal.effective, true);

  handles.destroy();
  assert.equal(hostEl.childNodes.length, 1);
  assert.equal(hostEl.childNodes[0].textContent, 'original content');
});

test('both new control arms stay behind data-hux-control and never leak', () => {
  const doc = documentStub();
  const mergeHost = host(doc, {
    'data-hux': 'merge', 'data-hux-control': 'true',
    'data-hux-updates': '[{"key":"k","value":"v"}]'
  });
  const consentHost = host(doc, {
    'data-hux': 'consent-effect', 'data-hux-control': 'true', 'data-hux-purposes': 'notes'
  });
  doc.appendChild(mergeHost);
  doc.appendChild(consentHost);

  const calls = { deleteNamespace: 0, stopBehaviours: 0 };
  const handles = bootHux(doc, {
    adapters: {
      deleteNamespace: () => { calls.deleteNamespace += 1; },
      stopBehaviours: () => { calls.stopBehaviours += 1; }
    }
  });
  assert.equal(handles.handles.length, 2);
  const mergeWrap = find(mergeHost, (n) => n.tagName === 'SECTION')[0];
  const consentWrap = find(consentHost, (n) => n.tagName === 'SECTION')[0];
  assert.equal(mergeWrap.getAttribute('data-control'), 'true');
  assert.equal(mergeWrap.getAttribute('data-order-dependent'), 'true');
  assert.equal(consentWrap.getAttribute('data-control'), 'true');
  assert.equal(consentWrap.getAttribute('data-value-first'), 'false');

  find(consentHost, (n) => n.getAttribute('data-decision') === 'withdraw')[0].dispatch('click');
  assert.deepEqual(calls, { deleteNamespace: 0, stopBehaviours: 0 },
    'the negative arm ignores injected withdrawal effects');
  assert.equal(consentWrap.getAttribute('data-withdrawal-effective'), 'false');

  assert.match(byClass(mergeHost, 'hux-stamp')[0].textContent, /NOT PROVEN/);
  assert.match(byClass(consentHost, 'hux-stamp')[0].textContent, /NOT PROVEN/);
  handles.destroy();
});
