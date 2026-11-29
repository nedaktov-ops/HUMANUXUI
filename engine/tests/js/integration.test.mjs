// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Fleet 3 / I-1 integration gate: the public surface is the whole surface.
// Proves the default arms leave the barrel, every registered behaviour boots
// declaratively, every mounted Control arm is isolated behind control:true, and
// the original five behaviours are unchanged. Offline, deterministic; no real
// DOM, clock, network, storage or analytics. No claim is made beyond these checks.
//
// Updated 2026-11-29 (X-7): the eleven-name surface was stale once mergeableState
// (X-2) and consentEffect (X-3) were integrated. Their declarative names are
// `merge` and `consent-effect`; consentEffect carries its stamp in `export`, so
// the generic stamp assertion accepts that documented location.
// Updated again 2026-11-29 (RE-I7): the four incorporated reverse-engineering
// primitives join as the default arms `consent-gate`, `dnt-signal`, `delta` and
// `pairing`; the surface became seventeen. Updated again 2026-11-29: the composed
// single job (`oneJob`, data-hux="job") is the eighteenth default arm. Dated
// expectation fix, not a gate change.

import test from 'node:test';
import assert from 'node:assert/strict';

import * as barrel from '../../js/index.js';
import * as hux from '../../js/hux.js';
import { bootHux, STAMP } from '../../js/runtime.js';
import {
  mountVerifiedCompletion,
  mountHonestProgress,
  mountSymmetricConsent,
  mountBlamelessError,
  mountAdaptiveDepth,
  mountProtectedAttention,
  mountSoundBudget,
  mountWaitQuality,
  mountRecoveryGuarantee,
  mountInformationScent,
  mountLocaleReadiness,
  mountMergeableState,
  mountConsentEffect,
  mountConsentGate,
  mountDntSignal,
  mountDelta,
  mountPairing,
  mountOneJob
} from '../../js/adapters/dom.js';

import { verifiedCompletion } from '../../js/primitives/verified-completion.js';
import { honestProgress } from '../../js/primitives/honest-progress.js';
import { symmetricConsent } from '../../js/primitives/symmetric-consent.js';
import { blamelessError } from '../../js/primitives/blameless-error.js';
import { adaptiveDepth } from '../../js/primitives/adaptive-depth.js';
import { protectedAttention } from '../../js/primitives/protected-attention.js';
import { soundBudget } from '../../js/primitives/sound-budget.js';
import { waitQuality } from '../../js/primitives/wait-quality.js';
import { recoveryGuarantee } from '../../js/primitives/recovery-guarantee.js';
import { informationScent } from '../../js/primitives/information-scent.js';
import { localeReadiness } from '../../js/primitives/locale-readiness.js';
import { mergeableState } from '../../js/primitives/mergeable-state.js';
import { consentEffect } from '../../js/primitives/consent-effect.js';
import { consentGate } from '../../js/primitives/consent-gate.js';
import { dntSignal } from '../../js/primitives/dnt-signal.js';
import { encodeDelta } from '../../js/primitives/delta-encoding.js';
import { trustedPairing } from '../../js/primitives/trusted-pairing.js';

const ORIGINAL_FIVE = [
  'verifiedCompletion', 'honestProgress', 'symmetricConsent', 'blamelessError', 'adaptiveDepth'
];
const NEW_SIX = [
  'protectedAttention', 'soundBudget', 'waitQuality',
  'recoveryGuarantee', 'informationScent', 'localeReadiness'
];
// Added 2026-11-29 (X-7): two component primitives become part of the one
// public barrel and of the declarative runtime surface.
const INTEGRATED_TWO = ['mergeableState', 'consentEffect'];
// Added 2026-11-29 (RE-I7): four incorporated reverse-engineering default arms.
const RE_INTEGRATED_FOUR = ['consentGate', 'dntSignal', 'encodeDelta', 'trustedPairing'];
// Composed on 2026-11-29: one job, one verified result, one evidence card, one undo.
const COMPOSED_ONE = ['oneJob'];
const PRIMITIVES = [
  ...ORIGINAL_FIVE, ...NEW_SIX, ...INTEGRATED_TWO, ...RE_INTEGRATED_FOUR, ...COMPOSED_ONE
];
const BEHAVIOURS = [
  'completion', 'progress', 'consent', 'error', 'depth',
  'attention', 'sound', 'wait', 'recovery', 'scent', 'locale',
  'merge', 'consent-effect',
  'consent-gate', 'dnt-signal', 'delta', 'pairing', 'job'
];
const MOUNTS = [
  mountVerifiedCompletion, mountHonestProgress, mountSymmetricConsent,
  mountBlamelessError, mountAdaptiveDepth, mountProtectedAttention,
  mountSoundBudget, mountWaitQuality, mountRecoveryGuarantee,
  mountInformationScent, mountLocaleReadiness,
  mountMergeableState, mountConsentEffect,
  mountConsentGate, mountDntSignal, mountDelta, mountPairing, mountOneJob
];

// --- minimal DOM stub (same contract as the runtime gate) --------------------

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
      (this.listeners[type] ||= []).push(fn);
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

function createDocument({ reduced = false } = {}) {
  const doc = makeElement('#document');
  doc.documentElement = doc;
  doc.defaultView = {
    matchMedia(query) {
      return { matches: reduced === true && /prefers-reduced-motion/.test(query) };
    }
  };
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
function first(node, predicate) { return all(node, predicate)[0] || null; }
function hasClass(el, name) {
  return String(el && el.getAttribute ? el.getAttribute('class') || '' : '')
    .split(/\s+/).includes(name);
}

const COMMON_OPTIONS = {
  write: () => ({ bytes: 'ok' }),
  readBack: () => ({ bytes: 'ok' }),
  report: () => 3
};

// --- tests ------------------------------------------------------------------

test('barrel exports exactly all eighteen primitives and a frozen CONTROL_ARMS map', () => {
  assert.equal(globalThis.document, undefined, 'import is DOM-free');
  assert.equal(PRIMITIVES.length, 18);
  for (const name of PRIMITIVES) assert.equal(typeof barrel[name], 'function', `${name} is exported`);
  assert.deepEqual(Object.keys(barrel).sort(), [...PRIMITIVES, 'CONTROL_ARMS'].sort());

  assert.deepEqual(Object.keys(barrel.CONTROL_ARMS).sort(), [...PRIMITIVES].sort());
  assert.equal(Object.isFrozen(barrel.CONTROL_ARMS), true);
  for (const name of PRIMITIVES) assert.equal(typeof barrel.CONTROL_ARMS[name], 'string');
  assert.equal(Object.keys(barrel).some((name) => name.endsWith('Control')), false,
    'no Control implementation is reachable from the barrel');
});

test('original five barrel exports remain byte-identical references', () => {
  assert.equal(barrel.verifiedCompletion, verifiedCompletion);
  assert.equal(barrel.honestProgress, honestProgress);
  assert.equal(barrel.symmetricConsent, symmetricConsent);
  assert.equal(barrel.blamelessError, blamelessError);
  assert.equal(barrel.adaptiveDepth, adaptiveDepth);
  assert.equal(barrel.CONTROL_ARMS.verifiedCompletion, 'optimistic-done');
  assert.equal(barrel.CONTROL_ARMS.honestProgress, 'timer-driven');
  assert.equal(barrel.CONTROL_ARMS.symmetricConsent, 'asymmetric-consent');
  assert.equal(barrel.CONTROL_ARMS.blamelessError, 'person-blame');
  assert.equal(barrel.CONTROL_ARMS.adaptiveDepth, 'fixed-depth-no-fade');
});

test('hux.js one-import surface carries primitives, mounts, runtime and stamp', () => {
  for (const name of PRIMITIVES) assert.equal(typeof hux[name], 'function', `${name} via hux.js`);
  for (const fn of MOUNTS) assert.equal(typeof fn, 'function', 'mount via hux.js');
  assert.equal(hux.bootHux, bootHux);
  assert.equal(hux.STAMP, STAMP);
  assert.equal(hux.CONTROL_ARMS, barrel.CONTROL_ARMS);
});

test('all eighteen declarative boots mount, stamp, are idempotent and destroy cleanly', () => {
  const doc = createDocument();
  const hosts = {
    completion: host(doc, { 'data-hux': 'completion' }),
    progress: host(doc, { 'data-hux': 'progress', 'data-hux-units': '4' }),
    consent: host(doc, { 'data-hux': 'consent', 'data-hux-purposes': 'notes,sync' }),
    error: host(doc, { 'data-hux': 'error', 'data-hux-condition': 'read-only', 'data-hux-input': 'draft' }),
    depth: host(doc, { 'data-hux': 'depth', 'data-hux-demonstrated': 'false' }),
    attention: host(doc, { 'data-hux': 'attention' }),
    sound: host(doc, { 'data-hux': 'sound' }),
    wait: host(doc, { 'data-hux': 'wait' }),
    recovery: host(doc, { 'data-hux': 'recovery' }),
    scent: host(doc, { 'data-hux': 'scent' }),
    locale: host(doc, { 'data-hux': 'locale' }),
    merge: host(doc, {
      'data-hux': 'merge',
      'data-hux-base': '{"theme":"light"}',
      'data-hux-updates': '[{"key":"theme","value":"dark","tag":{"counter":2,"actor":"A"}}]'
    }),
    consentEffect: host(doc, { 'data-hux': 'consent-effect', 'data-hux-purposes': 'notes' }),
    // RE-I7 (2026-11-29): four incorporated behaviours.
    consentGate: host(doc, {
      'data-hux': 'consent-gate',
      'data-hux-registered': '[{"id":"notes","category":"productivity"}]',
      'data-hux-categories': 'productivity'
    }),
    dntSignal: host(doc, { 'data-hux': 'dnt-signal', 'data-hux-gpc': '1' }),
    delta: host(doc, {
      'data-hux': 'delta',
      'data-hux-updates': '[{"key":"k","value":1,"tag":{"actor":"A","counter":1}}]'
    }),
    pairing: host(doc, {
      'data-hux': 'pairing', 'data-hux-local-id': 'L1', 'data-hux-remote-id': 'R1'
    }),
    // Composed single job: the runtime passes the shared write/readBack through.
    job: host(doc, {
      'data-hux': 'job',
      'data-hux-note': 'typed note',
      'data-hux-previous': 'earlier note'
    })
  };
  for (const el of Object.values(hosts)) doc.appendChild(el);

  const handles = bootHux(doc, COMMON_OPTIONS);
  assert.equal(handles.handles.length, 18, 'one handle per data-hux element');
  assert.equal(handles.stamp, STAMP);
  const state = handles.state();
  for (const behaviour of BEHAVIOURS) {
    assert.equal(Array.isArray(state[behaviour]), true, `${behaviour} contributed state`);
    assert.equal(state[behaviour].length, 1);
    const result = state[behaviour][0];
    // consentEffect's primitive carries its stamp in `export`; every other
    // primitive carries it at the top level. Both are the primitive's own
    // STAMP literal, never a value invented by the adapter.
    const stamp = result && (result.stamp || (result.export && result.export.stamp));
    assert.equal(stamp, STAMP, `${behaviour} stamp`);
  }

  for (const [behaviour, el] of Object.entries(hosts)) {
    assert.equal(el.getAttribute('data-hux-stamp'), STAMP, `${behaviour} host stamped`);
    const wrapper = first(el, (n) => n.tagName === 'SECTION');
    assert.ok(wrapper, `${behaviour} mounted a section`);
    assert.equal(wrapper.getAttribute('data-control'), 'false', `${behaviour} default arm`);
    const stampNode = first(el, (n) => hasClass(n, 'hux-stamp'));
    assert.ok(stampNode, `${behaviour} renders a stamp line`);
    assert.match(stampNode.textContent, /NOT PROVEN/);
  }

  const counts = new Map(Object.values(hosts).map((el) => [el, el.childNodes.length]));
  handles.mount();
  assert.equal(handles.handles.length, 18, 'repeated mount() is idempotent');
  for (const el of Object.values(hosts)) assert.equal(el.childNodes.length, counts.get(el));

  handles.destroy();
  assert.equal(handles.handles.length, 0);
  for (const el of Object.values(hosts)) {
    assert.equal(el.childNodes.length, 1, 'original host content restored');
    assert.equal(el.childNodes[0].textContent, 'original content');
  }
});

test('six new behaviours parse data-hux-* options into their primitives', () => {
  const doc = createDocument();
  const attrs = {
    attention: {
      'data-hux-events': '[{"id":"a","boundary":"cheap"},{"id":"b","boundary":"work"}]',
      'data-hux-boundaries': 'cheap',
      'data-hux-rules': '{"maxPerBoundary":1,"respectResidue":true,"batchDeferred":true,"silenceExcess":true}',
      'data-hux-urgent': ''
    },
    sound: {
      'data-hux-signals': '[{"id":"s1","audible":true,"at":0}]',
      'data-hux-budget': '{}',
      'data-hux-now': '0'
    },
    wait: {
      'data-hux-start': '0',
      'data-hux-end': '100',
      'data-hux-useful-work': '3',
      'data-hux-rating-collected': 'true'
    },
    recovery: {
      'data-hux-condition': 'read-only target',
      'data-hux-input': 'draft',
      'data-hux-actions': 'retry,save',
      'data-hux-recurring': '2'
    },
    scent: {
      'data-hux-labels': '["Learn more"]',
      'data-hux-targets': '[]',
      'data-hux-context': '{}'
    },
    locale: {
      'data-hux-css': 'margin-left: 4px;',
      'data-hux-markup': '<div dir="rtl">content</div>',
      'data-hux-strings': '{}',
      'data-hux-locale': 'en'
    }
  };
  for (const [behaviour, map] of Object.entries(attrs)) {
    doc.appendChild(host(doc, { 'data-hux': behaviour, ...map }));
  }
  const handles = bootHux(doc);
  const state = handles.state();

  assert.deepEqual(state.attention[0].counts, { delivered: 1, deferred: 1, silent: 0 });
  assert.equal(state.sound[0].counts.audible, 1);
  assert.equal(state.wait[0].objective.completed, true);
  assert.equal(state.wait[0].objective.latencyMs, 100);
  assert.equal(state.wait[0].objective.usefulWorkUnits, 3);
  assert.equal(state.wait[0].ratingPrompt.ask().askedAfterCompletion, true);
  assert.equal(state.recovery[0].state, 'escalated');
  assert.equal(state.recovery[0].inputPreserved, 'draft');
  assert.equal(state.recovery[0].escalation.to, 'human');
  assert.equal(state.scent[0].counts.vagueLabels, 1);
  assert.equal(state.scent[0].pass, false);
  assert.equal(state.locale[0].checks.dirStructural, true);
  assert.equal(state.locale[0].checks.logicalProperties, false);
  handles.destroy();
});

test('every mounted Control arm is isolated behind control:true', () => {
  const negative = [
    ['completion', { 'data-hux-control': 'true' }, 'data-optimistic', 'true', COMMON_OPTIONS],
    ['progress', { 'data-hux-control': 'true', 'data-hux-units': '4' }, 'data-timer-driven', 'true', COMMON_OPTIONS],
    ['consent', { 'data-hux-control': 'true', 'data-hux-purposes': 'marketing' }, 'data-value-first', 'false', COMMON_OPTIONS, 'FIELDSET'],
    ['error', { 'data-hux-control': 'true', 'data-hux-input': 'draft' }, 'data-person-blame', 'true', COMMON_OPTIONS],
    ['depth', { 'data-hux-control': 'true', 'data-hux-demonstrated': 'true' }, 'data-motion', 'forced', COMMON_OPTIONS],
    ['attention', { 'data-hux-control': 'true' }, 'data-manipulation', 'true', undefined],
    ['sound', { 'data-hux-control': 'true' }, 'data-quiet-everything', 'false', undefined],
    ['wait', { 'data-hux-control': 'true', 'data-hux-end': '100', 'data-hux-rating-collected': 'true' }, 'data-fake-progress', 'true', undefined],
    ['recovery', { 'data-hux-control': 'true', 'data-hux-input': 'draft' }, 'data-input-lost', 'true', undefined],
    ['scent', { 'data-hux-control': 'true', 'data-hux-labels': '["Learn more"]' }, 'data-pass', 'true', undefined],
    ['locale', { 'data-hux-control': 'true', 'data-hux-css': 'margin-left: 4px;' }, 'data-pass', 'true', undefined],
    ['merge', {
      'data-hux-control': 'true',
      'data-hux-updates': '[{"key":"k","value":"v"}]'
    }, 'data-order-dependent', 'true', undefined],
    ['consent-effect', {
      'data-hux-control': 'true', 'data-hux-purposes': 'notes'
    }, 'data-value-first', 'false', undefined],
    // RE-I7 (2026-11-29): the four new negative arms are reachable only here.
    ['consent-gate', {
      'data-hux-control': 'true',
      'data-hux-registered': '[{"id":"notes","category":"productivity"}]',
      'data-hux-categories': 'productivity'
    }, 'data-allowed', '1', undefined],
    ['dnt-signal', {
      'data-hux-control': 'true', 'data-hux-gpc': '1'
    }, 'data-honoured', 'false', undefined],
    ['delta', {
      'data-hux-control': 'true',
      'data-hux-updates': '[{"key":"k","value":1,"tag":{"actor":"A","counter":1}}]'
    }, 'data-round-trip', 'false', undefined],
    ['pairing', {
      'data-hux-control': 'true', 'data-hux-local-id': 'L1', 'data-hux-remote-id': 'R1'
    }, 'data-trusted', 'true', undefined]
  ];
  for (const [behaviour, attrs, name, expected, options, tag = 'SECTION'] of negative) {
    const doc = createDocument();
    const el = host(doc, { 'data-hux': behaviour, ...attrs });
    doc.appendChild(el);
    const handles = bootHux(doc, options || {});
    const wrapper = first(el, (n) => n.tagName === 'SECTION');
    const target = tag === 'SECTION' ? wrapper : first(el, (n) => n.tagName === tag);
    assert.equal(wrapper.getAttribute('data-control'), 'true', `${behaviour} control gate`);
    assert.equal(target.getAttribute(name), expected, `${behaviour} reaches its negative arm`);
    assert.match(first(el, (n) => hasClass(n, 'hux-stamp')).textContent, /NOT PROVEN/);
    handles.destroy();
  }

  // The same inputs WITHOUT the gate stay on the honest arm.
  const honest = [
    ['scent', { 'data-hux-labels': '["Learn more"]' }, (s) => s.pass === false],
    ['locale', { 'data-hux-css': 'margin-left: 4px;' }, (s) => s.pass === false],
    ['wait', { 'data-hux-end': '100', 'data-hux-rating-collected': 'true' }, (s) => s.fakeProgress === false],
    ['recovery', { 'data-hux-input': 'draft' }, (s) => s.inputLost === false],
    ['attention', {}, (s) => s.manipulation === false && s.noSilentNudges === true],
    ['sound', {}, (s) => s.manipulation === false],
    ['merge', {}, (s) => s.order_dependent === undefined && s.conflicts.length === 0],
    ['consent-effect', { 'data-hux-purposes': 'notes' },
      (s) => s.effects.notes.withdrawal.effective === false],
    // RE-I7: the same inputs without the gate stay on the advisory arms.
    ['consent-gate', {
      'data-hux-registered': '[{"id":"notes","category":"productivity"}]',
      'data-hux-categories': 'productivity'
    }, (s) => s.blocked.length === 1],
    ['dnt-signal', { 'data-hux-gpc': '1' }, (s) => s.honoured === true],
    ['delta', {
      'data-hux-updates': '[{"key":"k","value":1,"tag":{"actor":"A","counter":1}}]'
    }, (s) => s.roundTrip === true],
    ['pairing', { 'data-hux-local-id': 'L1', 'data-hux-remote-id': 'R1' },
      (s) => s.trusted === false]
  ];
  for (const [behaviour, attrs, check] of honest) {
    const doc = createDocument();
    doc.appendChild(host(doc, { 'data-hux': behaviour, ...attrs }));
    const handles = bootHux(doc);
    assert.equal(check(handles.state()[behaviour][0]), true, `${behaviour} default arm honest`);
    handles.destroy();
  }
});

test('six new mounts are keyboard-operable, reduced-motion aware and stamped', () => {
  const specs = [
    ['protected-attention', mountProtectedAttention, {
      events: [{ id: 'a', boundary: 'cheap' }], boundaries: ['cheap']
    }],
    ['sound-budget', mountSoundBudget, {
      signals: [{ id: 's', audible: true, at: 0 }], budget: {}, now: 0
    }],
    ['wait-quality', mountWaitQuality, { start: 0, end: 10, usefulWork: 2, ratingCollected: false }],
    ['recovery-guarantee', mountRecoveryGuarantee, { condition: 'read-only', input: 'draft' }],
    ['information-scent', mountInformationScent, { labels: ['Learn more'], targets: [] }],
    ['locale-readiness', mountLocaleReadiness, { css: 'margin-inline-start: 4px;', markup: '<p dir="auto">x</p>' }]
  ];

  for (const [name, mount, args] of specs) {
    const doc = createDocument();
    const root = doc.createElement('div');
    const out = mount({ root, ...args });
    const wrapper = first(root, (n) => n.tagName === 'SECTION');
    assert.ok(wrapper && hasClass(wrapper, `hux-${name}`));
    assert.equal(wrapper.getAttribute('data-control'), 'false');
    assert.equal(wrapper.getAttribute('data-reduced-motion'), 'false');
    const buttons = all(root, (n) => n.tagName === 'BUTTON');
    assert.ok(buttons.length > 0, `${name} exposes a keyboard-operable button`);
    for (const button of buttons) assert.equal(button.getAttribute('type'), 'button');
    assert.match(first(root, (n) => hasClass(n, 'hux-stamp')).textContent, /NOT PROVEN/);
    assert.match(out.result.stamp, /NOT PROVEN/);
    buttons[0].dispatch('click');
    assert.match(root.textContent, /NOT PROVEN/, `${name} action keeps the stamp visible`);
  }

  for (const [name, mount, args] of specs) {
    const doc = createDocument({ reduced: true });
    const root = doc.createElement('div');
    mount({ root, ...args });
    const wrapper = first(root, (n) => n.tagName === 'SECTION');
    assert.equal(wrapper.getAttribute('data-reduced-motion'), 'true', `${name} honours reduced motion`);
    assert.equal(first(root, (n) => n.style && Object.keys(n.style).length > 0), null,
      `${name} sets no transition style under reduced motion`);
  }
});

test('new mounts delegate to the primitives instead of reimplementing them', () => {
  const cases = [
    [mountProtectedAttention, protectedAttention,
      { events: [{ id: 'a', boundary: 'cheap' }], boundaries: ['cheap'] }],
    [mountSoundBudget, soundBudget,
      { signals: [{ id: 's', audible: true, at: 0 }], budget: {}, now: 0 }],
    [mountInformationScent, informationScent, { labels: ['Learn more'], targets: [] }],
    [mountLocaleReadiness, localeReadiness, {
      css: 'margin-inline-start: 4px;', markup: '<p dir="auto">x</p>'
    }]
  ];
  for (const [mount, primitive, args] of cases) {
    const root = createDocument().createElement('div');
    const out = mount({ root, ...args });
    assert.deepEqual(out.result, primitive(args), 'mount result is exactly the primitive result');
  }

  const root = createDocument().createElement('div');
  const waitOut = mountWaitQuality({ root, start: 0, end: 10, usefulWork: 2, ratingCollected: true });
  const waitPure = waitQuality({ start: 0, end: 10, usefulWork: 2, ratingCollected: true });
  assert.deepEqual(waitOut.result.objective, waitPure.objective);
  assert.deepEqual(waitOut.result.retrospective, waitPure.retrospective);

  const root2 = createDocument().createElement('div');
  const recOut = mountRecoveryGuarantee({ root: root2, condition: 'read-only', input: 'draft' });
  const recPure = recoveryGuarantee({ condition: 'read-only', input: 'draft' });
  assert.equal(recOut.result.state, recPure.state);
  assert.equal(recOut.result.workingActionCount, recPure.workingActionCount);
  assert.equal(recOut.result.inputPreserved, 'draft');
});

test('original five behaviours are unchanged', () => {
  assert.equal(verifiedCompletion({ write: () => ({ bytes: 'x' }), readBack: () => ({ bytes: 'y' }) }).done, false);
  assert.equal(verifiedCompletion({ write: () => ({ bytes: 'x' }), readBack: () => ({ bytes: 'x' }) }).done, true);
  assert.match(honestProgress({ units: 10, completed: 4 }).label, /4 of 10 real work units/);
  const consent = symmetricConsent({ purposes: ['notes'], decisions: {} });
  assert.equal(consent.effects.notes.defaultChecked, false);
  assert.equal(consent.effects.notes.withdrawal.immediateLocalEffect, true);
  const error = blamelessError({ condition: 'read-only', input: 'draft' });
  assert.equal(error.personBlame, false);
  assert.equal(error.inputPreserved, 'draft');
  const depth = adaptiveDepth({ demonstrated: true });
  assert.equal(depth.fade, 1);
  assert.equal(depth.settings.motion, 'os-default');

  const root = createDocument().createElement('div');
  const done = mountVerifiedCompletion({
    root, write: () => ({ bytes: 'x' }), readBack: () => ({ bytes: 'x' })
  });
  assert.equal(done.result.done, true);
  assert.equal(done.element.getAttribute('data-optimistic'), 'false');
});
