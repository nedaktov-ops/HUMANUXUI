// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: consentEffect({ namespace, purposes, decisions, adapters }) ->
//   { granted, effects, revoked, export }.
//
// Consent-effect realist: "the user clicked accept" is not consent unless
// withdrawal actually removes state. Withdrawal therefore invokes the
// caller-supplied adapters.deleteNamespace(namespace) and
// adapters.stopBehaviours(), then produces a deterministic local export of
// what happened. No state removal, no consent claim.
//
// INCORPORATED MECHANISM (superior to banner-only consent):
//   https://github.com/fabiodalez-dev/FAZ-Cookie-Manager
// The source's superior mechanism is that it enforces consent *state*, not
// merely the display of a banner. Only the enforcement idea is incorporated:
// all effects are injected by the caller, so this primitive touches no storage,
// no global state, no clock and no network.
//
// NOT PROVEN — advisory, not a validated outcome.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';
const SOURCE_URL = 'https://github.com/fabiodalez-dev/FAZ-Cookie-Manager';

function namespaceText(namespace) {
  return typeof namespace === 'string' && namespace.trim() !== ''
    ? namespace.trim()
    : 'hux-consent';
}

// Canonical, sorted purpose ids: determinism does not depend on input order.
function purposeKeys(purposes) {
  if (!Array.isArray(purposes)) return [];
  const keys = [];
  const seen = new Set();
  for (const purpose of purposes) {
    const key = typeof purpose === 'string'
      ? purpose
      : (purpose !== null && typeof purpose === 'object' ? purpose.id : undefined);
    if (typeof key !== 'string' || key.trim() === '' || seen.has(key)) continue;
    seen.add(key);
    keys.push(key);
  }
  return keys.sort();
}

// Strict booleans only, mirroring symmetricConsent. Missing/malformed is unset.
function decisionOf(decisions, key) {
  if (decisions === null || typeof decisions !== 'object') return undefined;
  return decisions[key];
}

// Caller-supplied effect, invoked at most once. A throwing adapter is recorded
// as ok:false rather than escalating: the export must never claim an effect
// that did not happen, and malformed inputs must not crash the primitive.
function invoke(callback, ...args) {
  if (typeof callback !== 'function') return { invoked: false, ok: false };
  try {
    callback(...args);
    return { invoked: true, ok: true };
  } catch {
    return { invoked: true, ok: false };
  }
}

function withdrawalRecord({ requested, deletion, stop, uiHidden }) {
  return Object.freeze({
    requested,
    deleteNamespace: Object.freeze({
      invoked: deletion.invoked,
      ok: deletion.ok,
      namespace: deletion.namespace === undefined ? null : deletion.namespace
    }),
    stopBehaviours: Object.freeze({ invoked: stop.invoked, ok: stop.ok }),
    // A real withdrawal needs both effects to have actually succeeded.
    effective: requested && deletion.ok === true && stop.ok === true,
    uiHidden: uiHidden === true,
    stamp: STAMP
  });
}

function buildExport({ namespace, keys, decisions, granted, revoked, withdrawal }) {
  const decisionMap = Object.create(null);
  for (const key of keys) {
    const value = decisionOf(decisions, key);
    decisionMap[key] = value === true ? 'granted' : value === false ? 'withdrawn' : 'unset';
  }
  return Object.freeze({
    schema: 'consent-effect/v1',
    source: SOURCE_URL,
    namespace,
    purposes: Object.freeze(keys.slice()),
    decisions: Object.freeze(decisionMap),
    granted: Object.freeze(granted.slice()),
    revoked: Object.freeze(revoked.slice()),
    withdrawal: withdrawalRecord(withdrawal),
    stamp: STAMP
  });
}

/**
 * Consent whose withdrawal has a real, caller-injected local effect.
 *
 * @param {object}  [options]
 * @param {string}  [options.namespace='hux-consent']  namespace to delete
 * @param {Array}   [options.purposes=[]]  strings or objects with an `id`
 * @param {object}  [options.decisions={}]  purpose id -> true (grant) / false (withdraw)
 * @param {object}  [options.adapters={}]  caller-supplied effects, never storage imports:
 *   @param {Function} [options.adapters.deleteNamespace] called with (namespace)
 *   @param {Function} [options.adapters.stopBehaviours]   called with no arguments
 * @returns {{granted: string[], effects: object, revoked: string[], export: object}}
 */
export function consentEffect({ namespace, purposes, decisions, adapters } = {}) {
  const ns = namespaceText(namespace);
  const keys = purposeKeys(purposes);
  const adaptersObj = adapters !== null && typeof adapters === 'object' ? adapters : {};

  const granted = [];
  const revoked = [];
  for (const key of keys) {
    const value = decisionOf(decisions, key);
    if (value === true) granted.push(key);
    else if (value === false) revoked.push(key);
  }

  // Real effect first: delete stored state, then stop dependent behaviours.
  // Nothing is deleted or stopped unless a purpose was actually withdrawn.
  const requested = revoked.length > 0;
  const deletion = requested
    ? invoke(adaptersObj.deleteNamespace, ns)
    : { invoked: false, ok: false };
  if (requested) deletion.namespace = ns;
  const stop = requested
    ? invoke(adaptersObj.stopBehaviours)
    : { invoked: false, ok: false };

  const effective = requested && deletion.ok === true && stop.ok === true;

  const effects = Object.create(null);
  for (const key of keys) {
    const value = decisionOf(decisions, key);
    const accepted = value === true;
    const withdrawn = value === false;
    effects[key] = Object.freeze({
      purpose: key,
      decision: accepted ? 'granted' : withdrawn ? 'withdrawn' : 'unset',
      accepted,
      withdrawn,
      // Symmetric defaults inherited from symmetricConsent: value first,
      // unchecked optional purposes, equal weight, one-click either way.
      defaultChecked: false,
      valueDeliveredBeforeAsk: true,
      classWeight: 'equal',
      oneClick: Object.freeze({ accept: true, reject: true }),
      withdrawal: Object.freeze({
        samePlace: true,
        immediateLocalEffect: true,
        removesState: withdrawn ? deletion.ok === true : false,
        stopsBehaviours: withdrawn ? stop.ok === true : false,
        effective: withdrawn ? effective : false,
        namespace: ns
      }),
      stamp: STAMP
    });
  }

  return Object.freeze({
    granted: Object.freeze(granted),
    effects: Object.freeze(effects),
    revoked: Object.freeze(revoked),
    export: buildExport({
      namespace: ns,
      keys,
      decisions,
      granted,
      revoked,
      withdrawal: { requested, deletion, stop, uiHidden: false }
    })
  });
}

/**
 * Negative control (tests only). Withdrawal only hides the UI: the banner
 * disappears, but no namespace is deleted, no behaviour is stopped and no
 * state effect is exported. Clicking accept counts as consent by default.
 * Fully isolated: ignores `adapters` and shares no state with the default arm.
 */
export function consentEffectControl({ namespace, purposes, decisions, adapters } = {}) {
  void adapters; // deliberately ignored: the control must not call injected effects
  const ns = namespaceText(namespace);
  const keys = purposeKeys(purposes);

  const granted = [];
  const revoked = [];
  for (const key of keys) {
    const value = decisionOf(decisions, key);
    if (value !== false) granted.push(key);
    else revoked.push(key);
  }
  const requested = revoked.length > 0;

  const effects = Object.create(null);
  for (const key of keys) {
    const value = decisionOf(decisions, key);
    const accepted = value !== false;
    const withdrawn = value === false;
    effects[key] = Object.freeze({
      purpose: key,
      decision: accepted ? 'granted' : 'withdrawn',
      accepted,
      withdrawn,
      defaultChecked: true,
      valueDeliveredBeforeAsk: false,
      classWeight: accepted ? 'primary' : 'muted',
      oneClick: Object.freeze({ accept: true, reject: false }),
      withdrawal: Object.freeze({
        samePlace: false,
        immediateLocalEffect: false,
        removesState: false,
        stopsBehaviours: false,
        effective: false,
        uiHidden: requested,
        namespace: ns
      }),
      stamp: STAMP
    });
  }

  return Object.freeze({
    granted: Object.freeze(granted),
    effects: Object.freeze(effects),
    revoked: Object.freeze(revoked),
    export: buildExport({
      namespace: ns,
      keys,
      decisions,
      granted,
      revoked,
      withdrawal: {
        requested,
        deletion: { invoked: false, ok: false },
        stop: { invoked: false, ok: false },
        uiHidden: true
      }
    })
  });
}
