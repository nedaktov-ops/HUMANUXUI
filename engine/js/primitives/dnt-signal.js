// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: dntSignal({ gpc, dnt, localRules }) ->
//   { decision, honoured, sources, stamp }.
//
// INCORPORATED MECHANISM (opt-out as machine-readable data, not decoration):
//   https://github.com/EFForg/privacybadger
// Global Privacy Control and Do Not Track are read as data that changes the
// decision: when a signal is present the decision is `opt-out` and `honoured`
// is true, and the triggering source is named in `sources`. Nothing is sent,
// emitted, stored or read from a browser; no DOM, clock, network or global
// state exists here. Only the signal-honouring idea is incorporated.
//
// Inputs:
//   gpc:        true or the string '1' means a Global Privacy Control signal;
//   dnt:        true or the string '1' means a Do Not Track signal;
//   localRules: caller-supplied data, an array of either the string 'opt-out'
//               or objects { id, optOut: true, enabled?: boolean }. A rule
//               counts only with strict `optOut === true` and `enabled !== false`;
//               other entries are ignored, never treated as a grant.
// `sources` is a sorted, de-duplicated list of 'GPC', 'DNT' and 'LOCAL:<id>'
// tags; it is empty when no opt-out signal was supplied.
//
// NOT PROVEN — advisory, not a validated outcome.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

// Strict normalisation: '1' is the wire form of a privacy signal; any other
// value (including 'yes', 1, objects and arrays) is not a signal here.
function signalOn(value) {
  return value === true || (typeof value === 'string' && value.trim() === '1');
}

function ruleToken(value) {
  return typeof value === 'string' && value.trim() !== ''
    ? value.trim()
    : null;
}

function localOptOuts(localRules) {
  const sources = new Set();
  if (!Array.isArray(localRules)) return sources;
  for (const rule of localRules) {
    if (typeof rule === 'string' && rule.trim().toLowerCase() === 'opt-out') {
      sources.add('LOCAL');
      continue;
    }
    if (rule === null || typeof rule !== 'object') continue;
    if (rule.optOut !== true || rule.enabled === false) continue;
    const id = ruleToken(rule.id);
    sources.add(id === null ? 'LOCAL' : `LOCAL:${id}`);
  }
  return sources;
}

/**
 * Decide whether a supplied opt-out signal is honoured, deterministically.
 *
 * @param {object}  [options]
 * @param {boolean|string} [options.gpc] true or '1' for Global Privacy Control
 * @param {boolean|string} [options.dnt] true or '1' for Do Not Track
 * @param {Array}   [options.localRules=[]] caller-supplied local opt-out data
 * @returns {{decision: string, honoured: boolean, sources: string[], stamp: string}}
 */
export function dntSignal({ gpc, dnt, localRules } = {}) {
  const sources = localOptOuts(localRules);
  if (signalOn(gpc)) sources.add('GPC');
  if (signalOn(dnt)) sources.add('DNT');

  const ordered = Object.freeze([...sources].sort());
  const honoured = ordered.length > 0;
  return Object.freeze({
    decision: honoured ? 'opt-out' : 'no-signal',
    honoured,
    sources: ordered,
    stamp: STAMP
  });
}

/**
 * Negative control (tests only). Ignores every signal and every local rule,
 * always reporting `no-signal` / `honoured: false`. Fully isolated: shares no
 * state with the default arm and is not re-exported by the barrel.
 */
export function dntSignalControl({ gpc, dnt, localRules } = {}) {
  void gpc; // deliberately ignored
  void dnt; // deliberately ignored
  void localRules; // deliberately ignored
  return Object.freeze({
    decision: 'no-signal',
    honoured: false,
    sources: Object.freeze([]),
    stamp: STAMP
  });
}
