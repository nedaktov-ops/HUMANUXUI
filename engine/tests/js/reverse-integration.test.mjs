// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// RE-I7 single-surface integrator gate (2026-11-29). Proves that the four
// incorporated reverse-engineering primitives are reachable from the one public
// barrel and the one declarative runtime, that all four data-hux behaviours
// mount, and that every negative arm stays isolated behind data-hux-control.
// Offline, deterministic; zero-dependency fake DOM; no clock, network, storage
// or analytics. NOT PROVEN — advisory, not a gate.

import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

import * as barrel from '../../js/index.js';
import * as hux from '../../js/hux.js';
import { bootHux, STAMP } from '../../js/runtime.js';
import {
  decodeDelta,
  deltaEncodingControl
} from '../../js/primitives/delta-encoding.js';
import { consentGateControl } from '../../js/primitives/consent-gate.js';
import { dntSignalControl } from '../../js/primitives/dnt-signal.js';
import { trustedPairingControl } from '../../js/primitives/trusted-pairing.js';

const ROOT = new URL('../../', import.meta.url);
const indexSrc = readFileSync(new URL('js/index.js', ROOT), 'utf8');
const runtimeSrc = readFileSync(new URL('js/runtime.js', ROOT), 'utf8');
const domSrc = readFileSync(new URL('js/adapters/dom.js', ROOT), 'utf8');

const EIGHTEEN = [
  'verifiedCompletion', 'honestProgress', 'symmetricConsent', 'blamelessError',
  'adaptiveDepth', 'protectedAttention', 'soundBudget', 'waitQuality',
  'recoveryGuarantee', 'informationScent', 'localeReadiness',
  'mergeableState', 'consentEffect',
  'consentGate', 'dntSignal', 'encodeDelta', 'trustedPairing',
  'oneJob'
];

const NEW_FOUR = {
  consentGate: 'allow-all-without-grant',
  dntSignal: 'ignore-all-opt-out-signals',
  encodeDelta: 'order-dependent-wire-bytes',
  trustedPairing: 'auto-trust-without-confirmation'
};

const UPDATE = { key: 'k', value: 1, tag: { actor: 'A', counter: 1 } };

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
    addEventListener(type, fn) { (this.listeners[type] ||= []).push(fn); },
    dispatch(type) { for (const fn of this.listeners[type] || []) fn.call(this, {}); },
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

function documentStub(reduced = false) {
  const doc = element('#document');
  doc.defaultView = { matchMedia: () => ({ matches: reduced }) };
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

const NEW_HOSTS = {
  'consent-gate': {
    'data-hux-registered': '[{"id":"notes","category":"productivity"}]',
    'data-hux-categories': 'productivity'
  },
  'dnt-signal': { 'data-hux-gpc': '1' },
  delta: { 'data-hux-updates': JSON.stringify([UPDATE]) },
  pairing: { 'data-hux-local-id': 'L1', 'data-hux-remote-id': 'R1' }
};

// --- tests ------------------------------------------------------------------

test('one barrel: 18 default arms, 18 frozen control-arm names, no control bodies', () => {
  assert.equal(globalThis.document, undefined, 'import is DOM-free');
  assert.equal(EIGHTEEN.length, 18);
  assert.deepEqual(Object.keys(barrel).sort(), [...EIGHTEEN, 'CONTROL_ARMS'].sort());
  for (const name of EIGHTEEN) assert.equal(typeof barrel[name], 'function', name);
  assert.equal(Object.isFrozen(barrel.CONTROL_ARMS), true);
  assert.equal(Object.keys(barrel.CONTROL_ARMS).length, 18);
  for (const [name, arm] of Object.entries(NEW_FOUR)) {
    assert.equal(barrel.CONTROL_ARMS[name], arm, `${name} control name`);
  }
  assert.equal(Object.keys(barrel).some((name) => name.endsWith('Control')), false);
  assert.equal('decodeDelta' in barrel, false, 'decoder companion stays in its primitive file');
  for (const name of ['mountConsentGate', 'mountDntSignal', 'mountDelta', 'mountPairing']) {
    assert.equal(typeof hux[name], 'function', `${name} via the one-import surface`);
  }
  assert.equal(hux.CONTROL_ARMS, barrel.CONTROL_ARMS);
});

test('all four declarative mounts boot with stamps, keyboard controls and reduced motion', () => {
  const doc = documentStub();
  const hosts = Object.create(null);
  for (const [behaviour, attrs] of Object.entries(NEW_HOSTS)) {
    hosts[behaviour] = host(doc, { 'data-hux': behaviour, ...attrs });
    doc.appendChild(hosts[behaviour]);
  }

  const handles = bootHux(doc);
  assert.equal(handles.handles.length, 4);
  const state = handles.state();
  assert.deepEqual(state['consent-gate'][0].allowed, []);
  assert.deepEqual(state['consent-gate'][0].blocked, ['notes']);
  assert.equal(state['dnt-signal'][0].decision, 'opt-out');
  assert.deepEqual(state['dnt-signal'][0].sources, ['GPC']);
  assert.equal(state.delta[0].roundTrip, true);
  assert.equal(state.delta[0].wire, barrel.encodeDelta({ updates: [UPDATE] }));
  assert.equal(state.pairing[0].trusted, false);
  assert.equal(state.pairing[0].reason, 'missing-confirmation');

  for (const [behaviour, el] of Object.entries(hosts)) {
    assert.equal(el.getAttribute('data-hux-stamp'), STAMP, `${behaviour} host stamped`);
    const wrap = find(el, (n) => n.tagName === 'SECTION')[0];
    assert.ok(wrap, `${behaviour} mounted a section`);
    assert.equal(wrap.getAttribute('data-control'), 'false', `${behaviour} default arm`);
    assert.equal(wrap.getAttribute('data-reduced-motion'), 'false');
    assert.match(byClass(el, 'hux-stamp')[0].textContent, /NOT PROVEN/);
    for (const button of find(el, (n) => n.tagName === 'BUTTON')) {
      assert.equal(button.getAttribute('type'), 'button', `${behaviour} keyboard-operable`);
    }
  }

  // A user action re-runs the default arm and keeps the stamp visible.
  find(hosts['consent-gate'], (n) => n.getAttribute('data-decision') === 'grant')[0].dispatch('click');
  assert.deepEqual(handles.state()['consent-gate'][0].allowed, ['notes']);
  find(hosts.pairing, (n) => n.getAttribute('data-decision') === 'confirm-pairing')[0].dispatch('click');
  assert.equal(handles.state().pairing[0].trusted, true);
  for (const el of Object.values(hosts)) assert.match(el.textContent, /NOT PROVEN/);

  handles.destroy();
  assert.equal(handles.handles.length, 0);
  for (const el of Object.values(hosts)) {
    assert.equal(el.childNodes.length, 1, `${el.getAttribute('data-hux')} host restored`);
    assert.equal(el.childNodes[0].textContent, 'original content');
  }
});

test('reduced-motion preference is recorded and no transition style is set', () => {
  const doc = documentStub(true);
  const hosts = Object.entries(NEW_HOSTS).map(([behaviour, attrs]) => {
    const el = host(doc, { 'data-hux': behaviour, ...attrs });
    doc.appendChild(el);
    return el;
  });
  const handles = bootHux(doc);
  for (const el of hosts) {
    const wrap = find(el, (n) => n.tagName === 'SECTION')[0];
    assert.equal(wrap.getAttribute('data-reduced-motion'), 'true');
    assert.equal(find(el, (n) => n.style && Object.keys(n.style).length > 0).length, 0);
  }
  handles.destroy();
});

test('each negative arm is isolated behind data-hux-control and user actions stay default', () => {
  const doc = documentStub();
  const controls = Object.create(null);
  for (const [behaviour, attrs] of Object.entries(NEW_HOSTS)) {
    controls[behaviour] = host(doc, {
      'data-hux': behaviour, 'data-hux-control': 'true', ...attrs
    });
    doc.appendChild(controls[behaviour]);
  }
  const handles = bootHux(doc);
  assert.equal(handles.handles.length, 4);
  const state = handles.state();
  assert.deepEqual(state['consent-gate'][0].blocked, [], 'control allows everything');
  assert.equal(state['dnt-signal'][0].honoured, false, 'control ignores the GPC signal');
  assert.equal(state.delta[0].wire, deltaEncodingControl({ updates: [UPDATE] }));
  assert.equal(state.delta[0].roundTrip, false);
  assert.equal(state.pairing[0].auto_trust, true);

  for (const [behaviour, el] of Object.entries(controls)) {
    const wrap = find(el, (n) => n.tagName === 'SECTION')[0];
    assert.equal(wrap.getAttribute('data-control'), 'true', `${behaviour} control gate`);
    assert.match(byClass(el, 'hux-stamp')[0].textContent, /NOT PROVEN/);
  }

  // A control mount never silently upgrades into a negative arm via UI.
  find(controls['consent-gate'], (n) => n.getAttribute('data-decision') === 'withdraw')[0].dispatch('click');
  assert.deepEqual(handles.state()['consent-gate'][0].blocked, []);
  find(controls['dnt-signal'], (n) => n.getAttribute('data-signal') === 'dnt')[0].dispatch('click');
  assert.equal(handles.state()['dnt-signal'][0].honoured, false);
  find(controls.delta, (n) => n.getAttribute('class') === 'hux-replay')[0].dispatch('click');
  assert.equal(handles.state().delta[0].wire, barrel.encodeDelta({ updates: [UPDATE] }),
    'replay uses the default canonical encoder, never the order-dependent arm');
  assert.deepEqual(decodeDelta(handles.state().delta[0].wire), [UPDATE]);
  handles.destroy();
});

test('no primitive was copied: barrel, adapters and controls delegate by identity', () => {
  assert.match(indexSrc, /export \{ consentGate \} from '\.\/primitives\/consent-gate\.js'/);
  assert.match(indexSrc, /export \{ dntSignal \} from '\.\/primitives\/dnt-signal\.js'/);
  assert.match(indexSrc, /export \{ encodeDelta \} from '\.\/primitives\/delta-encoding\.js'/);
  assert.match(indexSrc, /export \{ trustedPairing \} from '\.\/primitives\/trusted-pairing\.js'/);
  assert.match(runtimeSrc, /'consent-gate': mountConsentGate/);
  assert.match(runtimeSrc, /'dnt-signal': mountDntSignal/);
  assert.match(runtimeSrc, /delta: mountDelta/);
  assert.match(runtimeSrc, /pairing: mountPairing/);
  for (const control of [
    'consentGateControl', 'dntSignalControl', 'deltaEncodingControl', 'trustedPairingControl'
  ]) {
    assert.match(
      domSrc,
      new RegExp("import \\{[^}]*" + control + "[^}]*\\} from '\\.\\./primitives/"),
      `${control} imported from its primitive file`
    );
  }
  // No decision logic was reimplemented in the adapter.
  assert.equal((domSrc.match(/function consentGate\s*\(/g) || []).length, 0);
  assert.equal((domSrc.match(/function dntSignal\s*\(/g) || []).length, 0);
  assert.equal((domSrc.match(/function trustedPairing\s*\(/g) || []).length, 0);

  const doc = documentStub();
  const args = {
    registered: [{ id: 'notes', category: 'productivity' }],
    decisions: { productivity: true },
    categories: ['productivity']
  };
  const gateRoot = doc.createElement('div');
  assert.deepEqual(hux.mountConsentGate({ root: gateRoot, ...args }).result,
    barrel.consentGate(args), 'gate mount result is the primitive result');
  const signalArgs = { gpc: '1', dnt: false };
  const signalRoot = doc.createElement('div');
  assert.deepEqual(JSON.parse(JSON.stringify(hux.mountDntSignal({ root: signalRoot, ...signalArgs }).result)),
    JSON.parse(JSON.stringify(barrel.dntSignal(signalArgs))), 'signal mount is the primitive result');
  const controlResult = consentGateControl(args);
  assert.deepEqual(controlResult.blocked, []);
  assert.equal(dntSignalControl(signalArgs).honoured, false);
  assert.equal(trustedPairingControl({ localId: 'L1', remoteId: 'R1' }).auto_trust, true);
});
