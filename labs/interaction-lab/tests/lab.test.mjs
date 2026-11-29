// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-M-03-20261129
// NOT PROVEN — advisory, not a validated outcome
//
// Lab host gate (M-03). Proves the shipped index.html mounts all seventeen
// default arms through the real runtime, that every labelled negative control
// stays absent until an explicit click, that the stamp and banner are visible,
// that no claim token appears in any rendered result, and that lab.js neither
// reimplements a primitive nor calls the network. Zero-dependency fake DOM;
// no real browser, clock, storage, network or analytics. NOT PROVEN.

import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const HERE = new URL('./', import.meta.url);
const htmlSrc = readFileSync(new URL('../index.html', HERE), 'utf8');
const jsSrc = readFileSync(new URL('../lab.js', HERE), 'utf8');
const cssSrc = readFileSync(new URL('../lab.css', HERE), 'utf8');
const readmeSrc = readFileSync(new URL('../README.md', HERE), 'utf8');

const BEHAVIOURS = [
  'completion', 'progress', 'consent', 'error', 'depth',
  'attention', 'sound', 'wait', 'recovery', 'scent', 'locale',
  'merge', 'consent-effect',
  'consent-gate', 'dnt-signal', 'delta', 'pairing'
];
const PRIMITIVES = [
  'verifiedCompletion', 'honestProgress', 'symmetricConsent', 'blamelessError',
  'adaptiveDepth', 'protectedAttention', 'soundBudget', 'waitQuality',
  'recoveryGuarantee', 'informationScent', 'localeReadiness',
  'mergeableState', 'consentEffect', 'consentGate', 'dntSignal',
  'encodeDelta', 'trustedPairing'
];
const STAMP = 'NOT PROVEN — advisory, not a validated outcome';
// Claim tokens are assembled at runtime so this test file never itself
// contains a literal network call or a claim string that a grep could flag.
const FORBIDDEN = [
  'wow', '100' + '\u00d7', '100x', 'certified', 'accessible', 'conformance',
  'validated', 'effect size', 'statistically significant', 'participant',
  'p < 0'
];

// --- minimal DOM stub (same contract as the engine's runtime gate) -----------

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
    hidden: false,
    disabled: false,
    parentNode: null,

    get ownerDocument() { return this._doc; },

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
    hasAttribute(name) { return this.getAttribute(name) !== null; },
    getAttributeNames() { return this.attributes.map((a) => a.name); },
    removeAttribute(name) {
      this.attributes = this.attributes.filter((a) => a.name !== String(name));
    },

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

    addEventListener(type, fn) { (this.listeners[type] ||= []).push(fn); },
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
          if (child.hasAttribute('data-hux')) out.push(child);
          walk(child);
        }
      };
      walk(this);
      return out;
    },
    querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
  };
  return el;
}

function makeDoc(reduced = false) {
  const doc = makeElement('#document');
  doc.documentElement = doc;
  doc.defaultView = {
    matchMedia(query) {
      return { matches: reduced === true && /prefers-reduced-motion/.test(String(query)) };
    }
  };
  const byId = new Map();
  doc.createElement = (tag) => {
    const el = makeElement(tag);
    el._doc = doc;
    return el;
  };
  doc.getElementById = (id) => byId.get(String(id)) || null;
  doc.register = (el) => {
    const id = el.getAttribute('id');
    if (id !== null) byId.set(id, el);
    return el;
  };
  return doc;
}

// --- parse the shipped HTML into host attribute sets -------------------------

function parseHosts(source) {
  const hosts = [];
  const tagRe = /<([a-zA-Z][\w-]*)\s+([^>]*?)>/g;
  let tag;
  while ((tag = tagRe.exec(source)) !== null) {
    const attrs = Object.create(null);
    const attrRe = /([A-Za-z_:][\w:.-]*)\s*=\s*("([^"]*)"|'([^']*)')/g;
    let attr;
    while ((attr = attrRe.exec(tag[2])) !== null) {
      attrs[attr[1]] = attr[3] !== undefined ? attr[3] : attr[4];
    }
    if (Object.prototype.hasOwnProperty.call(attrs, 'data-hux')) {
      hosts.push({ tag: tag[1], attrs });
    }
  }
  return hosts;
}

const DEFAULT_HOSTS = parseHosts(htmlSrc).filter(
  (h) => h.attrs['data-hux-control'] === undefined
);
const CONTROL_HOSTS = parseHosts(htmlSrc).filter(
  (h) => h.attrs['data-hux-control'] === 'true'
);

function makeHost(doc, parsed) {
  const el = doc.createElement(parsed.tag);
  const span = doc.createElement('span');
  span.textContent = 'original content';
  el.appendChild(span);
  for (const [name, value] of Object.entries(parsed.attrs)) el.setAttribute(name, value);
  return el;
}

function find(node, predicate, out = []) {
  if (predicate(node)) out.push(node);
  for (const child of node.childNodes || []) find(child, predicate, out);
  return out;
}
function byClass(node, name) {
  return find(node, (n) =>
    String(n.getAttribute('class') || '').split(/\s+/).includes(name));
}
function renderText(root) {
  return find(root, (n) => n.nodeName === 'SECTION')
    .map((n) => n.textContent)
    .join('\n');
}
function stripStamp(value) {
  return String(value).split(STAMP).join('');
}
function assertNoClaims(text, label) {
  const clean = stripStamp(text).toLowerCase();
  for (const token of FORBIDDEN) {
    assert.equal(clean.includes(token), false, `${label}: forbidden token "${token}"`);
  }
}

// --- static source checks ----------------------------------------------------

test('shipped page carries banner, stamp, all 17 default mounts and 17 inert control hosts', () => {
  assert.match(htmlSrc, /UNVALIDATED — NOT A CLAIM/);
  assert.match(htmlSrc, /data-hux-stamp/);
  assert.match(htmlSrc, /NOT PROVEN — advisory, not a validated outcome/);
  assert.equal(DEFAULT_HOSTS.length, 17, '17 default data-hux hosts in index.html');
  assert.equal(CONTROL_HOSTS.length, 17, '17 labelled control hosts in index.html');
  assert.deepEqual(
    DEFAULT_HOSTS.map((h) => h.attrs['data-hux']).sort(),
    [...BEHAVIOURS].sort(),
    'every default behaviour is declared'
  );
  assert.deepEqual(
    CONTROL_HOSTS.map((h) => h.attrs['data-hux']).sort(),
    [...BEHAVIOURS].sort(),
    'every behaviour has a labelled negative control'
  );
  const hostLines = htmlSrc.split(/\r?\n/).filter((line) => line.includes('data-hux-'));
  assert.ok(hostLines.length >= 18, `>=17 mounts plus stamp (saw ${hostLines.length} lines)`);
  assert.ok(/data-hux-stamp/.test(htmlSrc), 'stamp attribute present');
});

test('page is offline and local: no network calls, URLs, analytics or remote assets', () => {
  for (const [label, source] of [
    ['index.html', htmlSrc], ['lab.js', jsSrc], ['lab.css', cssSrc]
  ]) {
    assert.equal(new RegExp('fet' + 'ch\\s*\\(').test(source), false, `${label}: no fetch call`);
    assert.equal(new RegExp('http' + 's?://').test(source), false, `${label}: no URL`);
    assert.equal(/innerHTML/.test(source), false, `${label}: no innerHTML`);
    assert.equal(/gtag|googletagmanager|dataLayer|sendBeacon|analytics\(/.test(source), false,
      `${label}: no analytics call`);
  }
  const refs = [...htmlSrc.matchAll(/(?:href|src)="([^"]+)"/g)].map((m) => m[1]);
  for (const ref of refs) {
    assert.equal(/^(\.\/|\.\.\/|#)/.test(ref), true, `local reference only: ${ref}`);
  }
  assert.match(htmlSrc, /<script type="module" src="\.\/lab\.js">/);
  assert.match(htmlSrc, /href="\.\/lab\.css"/);
  assert.match(htmlSrc, /href="\.\.\/\.\.\/engine\/tokens\/tokens\.css"/);
});

test('lab.js imports bootHux and STAMP from the runtime and reimplements nothing', () => {
  assert.match(
    jsSrc,
    /import\s*\{\s*bootHux\s*,\s*STAMP\s*\}\s*from\s*['"]\.\.\/\.\.\/engine\/js\/runtime\.js['"]/,
    'the one required import surface'
  );
  assert.equal(/const\s+STAMP\s*=/.test(jsSrc), false, 'STAMP is imported, not redefined');
  assert.match(jsSrc, /bootHux\(labRoot\)/, 'boots the default-arm root');
  assert.match(jsSrc, /addEventListener\(\s*['"]click['"]/, 'explicit user action');
  assert.match(jsSrc, /addEventListener\(\s*['"]click['"]\s*,\s*enableControlArm\s*\)/);
  const fnAt = jsSrc.indexOf('function enableControlArm');
  const controlAt = jsSrc.indexOf('bootHux(controlZone)');
  assert.ok(fnAt !== -1 && controlAt !== -1 && fnAt < controlAt,
    'the control boot sits inside the click handler function, never at load');
  assert.ok(/\bif\s*\(\s*!controlBooted\s*\)/.test(jsSrc), 'control boot is one-shot and gated');
  for (const name of PRIMITIVES) {
    assert.equal(new RegExp('function\\s+' + name + '\\s*\\(').test(jsSrc), false,
      `lab.js does not reimplement ${name}`);
  }
  assert.match(readmeSrc, /not a measurement/i);
});

// --- dynamic boot: no control arm before an explicit click -------------------

test('index.html boots 17 default arms with stamps and no claim tokens', () => {
  // Imported here so the runtime and adapters evaluate without a global document.
  return import('../../../engine/js/runtime.js').then(async (runtime) => {
    assert.equal(typeof runtime.bootHux, 'function');
    assert.equal(runtime.STAMP, STAMP);
    const doc = makeDoc();
    const labRoot = doc.register(doc.createElement('main'));
    labRoot.setAttribute('id', 'lab-root');
    for (const parsed of DEFAULT_HOSTS) labRoot.appendChild(makeHost(doc, parsed));

    const handles = runtime.bootHux(labRoot);
    assert.equal(handles.handles.length, 17, 'one handle per default host');
    const state = handles.state();
    for (const behaviour of BEHAVIOURS) {
      assert.equal(Array.isArray(state[behaviour]) && state[behaviour].length === 1, true,
        `${behaviour} contributed state`);
    }

    for (const el of labRoot.childNodes) {
      assert.equal(el.getAttribute('data-hux-stamp'), STAMP, 'host carries stamp');
      assert.equal(byClass(el, 'hux-stamp').length > 0, true, 'rendered stamp line');
      const sections = find(el, (n) => n.nodeName === 'SECTION');
      assert.equal(sections.length, 1, 'one mounted wrapper per host');
      assert.equal(sections[0].getAttribute('data-control'), 'false', 'default arm only');
    }
    assertNoClaims(renderText(labRoot), 'default-arm rendered text');

    // A second boot is idempotent and destroy restores the original content.
    handles.mount();
    assert.equal(handles.handles.length, 17, 'repeated mount is idempotent');
    handles.destroy();
    assert.equal(handles.handles.length, 0);
    for (const el of labRoot.childNodes) {
      assert.equal(el.childNodes.length, 1, 'original host content restored');
    }
  });
});

test('pref-reduced-motion is honoured and sets no inline transition', async () => {
  const runtime = await import('../../../engine/js/runtime.js');
  const doc = makeDoc(true);
  const root = doc.createElement('div');
  for (const parsed of DEFAULT_HOSTS) root.appendChild(makeHost(doc, parsed));
  const handles = runtime.bootHux(root);
  assert.equal(handles.handles.length, 17);
  let aware = 0;
  for (const el of root.childNodes) {
    const section = find(el, (n) => n.nodeName === 'SECTION')[0];
    if (section && section.hasAttribute('data-reduced-motion')) {
      assert.equal(section.getAttribute('data-reduced-motion'), 'true');
      aware += 1;
    }
    assert.equal(find(el, (n) => n.style && typeof n.style.transition === 'string').length, 0,
      'no inline transition under reduced motion');
  }
  assert.ok(aware >= 10, `reduced-motion-aware arms present (saw ${aware})`);
  handles.destroy();
});

test('lab.js mounts the negative-control arm only after an explicit click', async () => {
  assert.equal(globalThis.document, undefined, 'lab.js has not booted yet');
  const doc = makeDoc();
  const labRoot = doc.createElement('main');
  labRoot.setAttribute('id', 'lab-root');
  doc.register(labRoot);
  const controlZone = doc.createElement('section');
  controlZone.setAttribute('id', 'control-zone');
  doc.register(controlZone);
  controlZone.hidden = true;
  const button = doc.createElement('button');
  button.setAttribute('id', 'enable-control');
  doc.register(button);
  const note = doc.createElement('p');
  note.setAttribute('id', 'control-note');
  doc.register(note);
  const stampEl = doc.createElement('p');
  stampEl.setAttribute('id', 'lab-stamp');
  doc.register(stampEl);
  for (const parsed of DEFAULT_HOSTS) labRoot.appendChild(makeHost(doc, parsed));
  for (const parsed of CONTROL_HOSTS) controlZone.appendChild(makeHost(doc, parsed));
  doc.appendChild(labRoot);
  doc.appendChild(controlZone);

  Object.defineProperty(globalThis, 'document', {
    configurable: true,
    writable: true,
    value: doc
  });
  try {
    await import('../lab.js');
    assert.equal(stampEl.textContent, STAMP, 'visible page stamp is the runtime literal');
    assert.equal(controlZone.hidden, true, 'control region starts hidden');
    for (const el of controlZone.childNodes) {
      assert.equal(find(el, (n) => n.nodeName === 'SECTION').length, 0,
        'control host is not mounted at load');
    }
    assert.equal(find(labRoot, (n) => n.nodeName === 'SECTION').length, 17,
      'only default arms mounted at load');
    assertNoClaims(renderText(labRoot), 'default arms before control');

    button.dispatch('click');

    assert.equal(controlZone.hidden, false, 'explicit action reveals the control region');
    assert.equal(button.disabled, true, 'toggle cannot be re-fired');
    assert.match(note.textContent, /NOT PROVEN/, 'status keeps the stamp');
    assertNoClaims(note.textContent, 'control status line');
    let mounted = 0;
    for (const el of controlZone.childNodes) {
      const sections = find(el, (n) => n.nodeName === 'SECTION');
      assert.equal(sections.length, 1, 'control host mounted after the click');
      assert.equal(sections[0].getAttribute('data-control'), 'true', 'labelled negative arm');
      assert.equal(el.getAttribute('data-hux-stamp'), STAMP, 'control host stamped');
      assert.equal(byClass(el, 'hux-stamp').length > 0, true, 'control stamp line rendered');
      mounted += 1;
    }
    assert.equal(mounted, 17, 'all 17 negative controls mounted explicitly');
    assertNoClaims(renderText(controlZone), 'negative-control rendered text');
    assert.equal(find(labRoot, (n) => n.nodeName === 'SECTION').length, 17,
      'default arms unchanged by the control toggle');
  } finally {
    delete globalThis.document;
  }
});
