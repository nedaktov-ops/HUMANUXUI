// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// HUMANUXUI Engine v0.1 — declarative, single-script runtime.
//
// Import-safe: no DOM access, no clock, no network, no analytics, no global
// mutable state. The consumer links tokens.css; this module never injects a
// stylesheet. `document` is resolved from globalThis only when bootHux() is
// CALLED, never at import time.
//
// One-import contract:
//   <script type="module">
//     import { bootHux } from './engine/js/hux.js';
//     bootHux();
//   </script>
// Every user-visible state rendered by the adapters carries the primitive's
// fixed stamp; the runtime also records it on each host as data-hux-stamp.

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
} from './adapters/dom.js';

export const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

const BEHAVIOURS = Object.freeze({
  completion: 'completion',
  progress: 'progress',
  consent: 'consent',
  error: 'error',
  depth: 'depth',
  attention: 'attention',
  sound: 'sound',
  wait: 'wait',
  recovery: 'recovery',
  scent: 'scent',
  locale: 'locale',
  // Added 2026-11-29 (X-7): two declarative behaviours for the component
  // primitives. The attribute value is the public spelling; data-hux-stamp and
  // the STAMP contract are applied unchanged by mount().
  merge: 'merge',
  'consent-effect': 'consent-effect',
  // RE-I7 (2026-11-29): four declarative behaviours for the incorporated
  // reverse-engineering primitives. The attribute value is the public spelling;
  // stamp and data-hux-control rules are applied unchanged by mount().
  'consent-gate': 'consent-gate',
  'dnt-signal': 'dnt-signal',
  delta: 'delta',
  pairing: 'pairing',
  // Composed single job (2026-11-29): one action, one verified result, one
  // evidence card and one verified undo.
  job: 'job'
});

const DEFAULT_MOUNTS = Object.freeze({
  completion: mountVerifiedCompletion,
  progress: mountHonestProgress,
  consent: mountSymmetricConsent,
  error: mountBlamelessError,
  depth: mountAdaptiveDepth,
  attention: mountProtectedAttention,
  sound: mountSoundBudget,
  wait: mountWaitQuality,
  recovery: mountRecoveryGuarantee,
  scent: mountInformationScent,
  locale: mountLocaleReadiness,
  merge: mountMergeableState,
  'consent-effect': mountConsentEffect,
  'consent-gate': mountConsentGate,
  'dnt-signal': mountDntSignal,
  delta: mountDelta,
  pairing: mountPairing,
  job: mountOneJob
});

// --- pure helpers (no DOM access) -------------------------------------------

function isRootLike(value) {
  return !!value && typeof value === 'object' && typeof value.querySelectorAll === 'function';
}

function camelCase(name) {
  return String(name)
    .replace(/^data-hux-/, '')
    .replace(/-([a-z0-9])/g, (_, c) => c.toUpperCase());
}

function asBool(value) {
  if (value === true) return true;
  if (value === undefined || value === null) return false;
  const s = String(value).trim().toLowerCase();
  return s === 'true' || s === '1' || s === '' || s === 'yes';
}

function asList(value) {
  if (Array.isArray(value)) return value.slice();
  if (value === undefined || value === null) return [];
  const s = String(value).trim();
  if (s === '') return [];
  if (s.startsWith('[')) {
    try {
      const parsed = JSON.parse(s);
      if (Array.isArray(parsed)) return parsed;
    } catch {
      // not JSON — fall through to the comma-separated form
    }
  }
  return s.split(',').map((x) => x.trim()).filter((x) => x.length > 0);
}

// A JSON object attribute (rules/budget/context/strings) or an already-parsed
// object passed as an option. Non-object input is ignored, never guessed at.
function asObject(value) {
  if (value !== null && typeof value === 'object' && !Array.isArray(value)) return { ...value };
  if (value === undefined || value === null) return undefined;
  const s = String(value).trim();
  if (s === '') return undefined;
  try {
    const parsed = JSON.parse(s);
    if (parsed !== null && typeof parsed === 'object' && !Array.isArray(parsed)) return parsed;
  } catch {
    // not JSON — leave the option unresolved
  }
  return undefined;
}

// Numbers may arrive as attribute strings; the literal words true/false keep
// their boolean meaning (e.g. data-hux-useful-work="true", data-hux-recurring).
function asNumberish(value) {
  if (typeof value === 'boolean' || typeof value === 'number') return value;
  if (value === undefined || value === null) return undefined;
  const s = String(value).trim().toLowerCase();
  if (s === 'true') return true;
  if (s === 'false') return false;
  const n = Number(value);
  return Number.isFinite(n) ? n : undefined;
}

function pick(...values) {
  for (const value of values) {
    if (value !== undefined && value !== null) return value;
  }
  return undefined;
}

// Privacy-signal wire form: '1' and true are signals; a numeric 1 is NOT
// silently coerced into one. Keep the attribute literal for the strict arm.
function asSignal(value) {
  if (value === undefined || value === null || typeof value === 'boolean') return value;
  const s = String(value).trim();
  return s === '1' ? '1' : value;
}

function readAttributes(element) {
  const out = Object.create(null);
  const attrs = element.attributes;
  if (attrs && typeof attrs.length === 'number') {
    for (let i = 0; i < attrs.length; i++) {
      const attr = attrs[i];
      if (!attr) continue;
      const name = attr.name || attr.nodeName;
      if (typeof name !== 'string' || !name.startsWith('data-hux-')) continue;
      out[camelCase(name)] = attr.value !== undefined ? attr.value : '';
    }
  } else if (attrs && typeof attrs === 'object' && typeof element.getAttributeNames !== 'function') {
    for (const name of Object.keys(attrs)) {
      if (!name.startsWith('data-hux-')) continue;
      const raw = attrs[name];
      out[camelCase(name)] = raw && typeof raw === 'object' && 'value' in raw ? raw.value : raw;
    }
  } else if (typeof element.getAttributeNames === 'function') {
    for (const name of element.getAttributeNames()) {
      if (typeof name !== 'string' || !name.startsWith('data-hux-')) continue;
      out[camelCase(name)] = element.getAttribute(name) ?? '';
    }
  }
  return out;
}

function readBehaviour(element) {
  let raw = null;
  if (typeof element.getAttribute === 'function') raw = element.getAttribute('data-hux');
  if (raw === undefined || raw === null) {
    const attrs = readAttributes(element);
    raw = attrs.hux;
  }
  const value = raw === undefined || raw === null ? '' : String(raw).trim().toLowerCase();
  return Object.prototype.hasOwnProperty.call(BEHAVIOURS, value) ? value : null;
}

function argsFor(behaviour, element, attrs, options) {
  const common = {
    root: element,
    control: asBool(options.control !== undefined ? options.control : attrs.control)
  };

  switch (behaviour) {
    case 'completion':
      return {
        ...common,
        write: pick(options.write, options.storage && options.storage.write),
        readBack: pick(options.readBack, options.storage && options.storage.readBack),
        onDone: pick(options.onDone)
      };
    case 'progress':
      return {
        ...common,
        units: attrs.units !== undefined ? Number(attrs.units) : options.units,
        report: pick(options.report)
      };
    case 'consent':
      return {
        ...common,
        purposes: asList(attrs.purposes !== undefined ? attrs.purposes : options.purposes),
        onDecision: pick(options.onDecision)
      };
    case 'error':
      return {
        ...common,
        condition: pick(options.condition, attrs.condition),
        nextAction: pick(options.nextAction, attrs.nextAction),
        input: pick(options.input, attrs.input)
      };
    case 'depth':
      return {
        ...common,
        demonstrated: asBool(
          options.demonstrated !== undefined ? options.demonstrated : attrs.demonstrated
        )
      };
    case 'attention':
      return {
        ...common,
        events: pick(options.events, asList(attrs.events)),
        boundaries: pick(options.boundaries, asList(attrs.boundaries)),
        rules: pick(options.rules, asObject(attrs.rules)),
        urgent: pick(options.urgent, asList(attrs.urgent))
      };
    case 'sound':
      return {
        ...common,
        signals: pick(options.signals, asList(attrs.signals)),
        budget: pick(options.budget, asObject(attrs.budget)),
        now: pick(options.now, asNumberish(attrs.now))
      };
    case 'wait':
      return {
        ...common,
        start: pick(options.start, asNumberish(attrs.start)),
        end: pick(options.end, asNumberish(attrs.end)),
        usefulWork: pick(options.usefulWork, asNumberish(attrs.usefulWork)),
        ratingCollected: asBool(
          options.ratingCollected !== undefined ? options.ratingCollected : attrs.ratingCollected
        )
      };
    case 'recovery':
      return {
        ...common,
        condition: pick(options.condition, attrs.condition),
        input: pick(options.input, attrs.input),
        actions: pick(options.actions, asList(attrs.actions)),
        recurring: pick(options.recurring, asNumberish(attrs.recurring))
      };
    case 'scent':
      return {
        ...common,
        labels: pick(options.labels, asList(attrs.labels)),
        targets: pick(options.targets, asList(attrs.targets)),
        context: pick(options.context, asObject(attrs.context))
      };
    case 'locale':
      return {
        ...common,
        css: pick(options.css, attrs.css),
        markup: pick(options.markup, attrs.markup),
        strings: pick(options.strings, asObject(attrs.strings)),
        locale: pick(options.locale, attrs.locale)
      };
    case 'merge':
      return {
        ...common,
        base: pick(options.base, asObject(attrs.base)),
        updates: pick(options.updates, asList(attrs.updates)),
        clock: pick(options.clock, asNumberish(attrs.clock))
      };
    case 'consent-effect':
      return {
        ...common,
        namespace: pick(options.namespace, attrs.namespace),
        purposes: asList(attrs.purposes !== undefined ? attrs.purposes : options.purposes),
        decisions: pick(options.decisions, asObject(attrs.decisions)),
        adapters: pick(options.adapters, options.withdrawalAdapters),
        onWithdraw: pick(options.onWithdraw)
      };
    case 'consent-gate':
      return {
        ...common,
        registered: pick(options.registered, asList(attrs.registered)),
        decisions: pick(options.decisions, asObject(attrs.decisions)),
        categories: pick(options.categories, asList(attrs.categories))
      };
    case 'dnt-signal':
      return {
        ...common,
        gpc: pick(options.gpc, asSignal(attrs.gpc)),
        dnt: pick(options.dnt, asSignal(attrs.dnt)),
        localRules: pick(options.localRules, asList(attrs.localRules))
      };
    case 'delta':
      return {
        ...common,
        updates: pick(options.updates, asList(attrs.updates))
      };
    case 'pairing':
      return {
        ...common,
        localId: pick(options.localId, attrs.localId),
        remoteId: pick(options.remoteId, attrs.remoteId),
        // A confirmation is either a plain token string or a JSON object.
        confirmation: pick(
          options.confirmation,
          attrs.confirmation !== undefined
            ? (asObject(attrs.confirmation) ?? attrs.confirmation)
            : undefined
        )
      };
    case 'job':
      return {
        ...common,
        write: pick(options.write, options.storage && options.storage.write),
        readBack: pick(options.readBack, options.storage && options.storage.readBack),
        note: pick(options.note, attrs.note),
        previous: pick(options.previous, attrs.previous),
        findings: pick(options.findings, asList(attrs.findings)),
        onDone: pick(options.onDone),
        onUndo: pick(options.onUndo)
      };
    default:
      return null;
  }
}

function snapshot(element) {
  const nodes = element.childNodes;
  return nodes && typeof nodes.length === 'number' ? Array.prototype.slice.call(nodes) : null;
}

function restore(element, saved, wrapper) {
  try {
    if (wrapper && typeof wrapper.remove === 'function') wrapper.remove();
    else if (wrapper && typeof element.removeChild === 'function') element.removeChild(wrapper);
  } catch {
    // A host may already have been cleared by the consumer; nothing to remove.
  }
  if (saved) {
    try {
      if (typeof element.replaceChildren === 'function') element.replaceChildren(...saved);
      else if ('textContent' in element) {
        element.textContent = '';
        for (const node of saved) {
          if (typeof element.appendChild === 'function') element.appendChild(node);
        }
      }
    } catch {
      // Best-effort teardown; never throw from destroy().
    }
  }
}

// --- public entry -----------------------------------------------------------

/**
 * Boot the toolkit declaratively from a root's `[data-hux]` elements.
 *
 * `bootHux(root)` — root may be a Document or Element with querySelectorAll.
 * `bootHux()`     — resolves globalThis.document at CALL time (not at import).
 * `bootHux({ root, adapters, write, readBack, report, onDone, onDecision,
 *            storage, control, emit })` — injectable I/O adapters and hooks;
 *   every injected value is optional and stays local (no network, no analytics).
 *
 * Returns the handles object: `{ mount(), destroy(), state(), handles, stamp }`.
 */
export function bootHux(root, options = {}) {
  let opts = options;
  let target = root;

  if (!isRootLike(root) && root !== undefined && root !== null && typeof root === 'object') {
    opts = Object.assign({}, root, options);
    target = opts.root;
  }

  if (target === undefined || target === null) {
    // Resolved at call time only. There is deliberately no module-scope
    // reference to the global document.
    target = globalThis.document;
  }

  if (!isRootLike(target)) {
    throw new TypeError('bootHux requires a root with querySelectorAll');
  }

  const mounts = Object.assign({}, DEFAULT_MOUNTS, opts.adapters || {});
  const emit = typeof opts.emit === 'function' ? opts.emit : null;
  const mounted = [];
  const seen = [];

  function mount() {
    const found = target.querySelectorAll('[data-hux]');
    const elements = found && typeof found.length === 'number'
      ? Array.prototype.slice.call(found)
      : [];

    for (const element of elements) {
      if (seen.includes(element)) continue;
      const behaviour = readBehaviour(element);
      const mountFn = behaviour ? mounts[behaviour] : null;
      if (typeof mountFn !== 'function') continue;

      const attrs = readAttributes(element);
      const args = argsFor(behaviour, element, attrs, opts);
      if (!args) continue;

      if (typeof element.setAttribute === 'function') {
        element.setAttribute('data-hux-stamp', STAMP);
      }
      const saved = snapshot(element);
      let handle;
      try {
        handle = mountFn(args);
      } catch (error) {
        if (emit) emit({ type: 'mount-error', behaviour, element, error });
        else throw error;
        continue;
      }

      seen.push(element);
      mounted.push({ behaviour, element, handle, saved });
      if (emit) emit({ type: 'mount', behaviour, element, result: handle && handle.result });
    }
    return api;
  }

  function destroy() {
    for (let i = mounted.length - 1; i >= 0; i--) {
      const record = mounted[i];
      restore(record.element, record.saved, record.handle && record.handle.element);
      if (emit) emit({ type: 'destroy', behaviour: record.behaviour, element: record.element });
    }
    mounted.length = 0;
    seen.length = 0;
    return api;
  }

  function state() {
    const out = Object.create(null);
    for (const record of mounted) {
      if (!out[record.behaviour]) out[record.behaviour] = [];
      out[record.behaviour].push(record.handle && record.handle.result
        ? record.handle.result
        : null);
    }
    return out;
  }

  const api = {
    mount,
    destroy,
    state,
    handles: mounted,
    stamp: STAMP,
    root: target
  };

  mount();
  return api;
}
