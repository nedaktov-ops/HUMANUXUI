// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: consentGate({ registered, decisions, categories }) ->
//   { allowed, blocked, stamp }.
//
// INCORPORATED MECHANISM (gate over execution, not over banner display):
//   https://github.com/orestbida/cookieconsent
// A registered behaviour stays blocked until its category is explicitly
// granted. A later `decisions[category] === false` re-blocks it on the next
// call. There is no implicit grant: unset, false, undeclared or ambiguous
// categories are blocked (fail closed). Only the gating idea is incorporated;
// no source code, hosted service, storage, clock, DOM or network is used.
//
// Inputs:
//   registered: array of behaviour ids (strings) or objects { id, category };
//   decisions:  map of category id -> true (grant) / false (withdraw);
//   categories: closed vocabulary of category ids (strings or { id } objects).
// `allowed` and `blocked` are sorted, de-duplicated arrays of behaviour ids.
// Pure and deterministic: no state survives a call, so withdrawal is simply
// the next call with the category decision changed.
//
// NOT PROVEN — advisory, not a validated outcome.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

function token(value) {
  return typeof value === 'string' && value.trim() !== ''
    ? value.trim()
    : null;
}

function idOf(item) {
  if (typeof item === 'string') return token(item);
  if (item === null || typeof item !== 'object') return null;
  return token(item.id);
}

// A closed category vocabulary: an undeclared category can never be granted.
function declaredCategories(categories) {
  const ids = new Set();
  if (!Array.isArray(categories)) return ids;
  for (const item of categories) {
    const id = idOf(item);
    if (id !== null) ids.add(id);
  }
  return ids;
}

// Group by behaviour id. Two different categories for one id are ambiguous,
// so the behaviour is blocked rather than quietly assigned one of them.
function behaviours(registered) {
  const grouped = new Map();
  if (!Array.isArray(registered)) return grouped;
  for (const item of registered) {
    const id = idOf(item);
    if (id === null) continue;
    const category = item !== null && typeof item === 'object'
      ? token(item.category)
      : null;
    if (!grouped.has(id)) grouped.set(id, new Set());
    grouped.get(id).add(category);
  }
  return grouped;
}

function grantedCategories(decisions, declared) {
  const granted = new Set();
  const source = decisions !== null && typeof decisions === 'object' ? decisions : {};
  for (const id of declared) {
    // Strict grant only; a missing key or any non-boolean is not consent.
    if (Object.prototype.hasOwnProperty.call(source, id) && source[id] === true) {
      granted.add(id);
    }
  }
  return granted;
}

/**
 * Gate registered behaviours on explicit, per-category consent.
 *
 * @param {object}  [options]
 * @param {Array}   [options.registered=[]]  behaviour ids or { id, category }
 * @param {object}  [options.decisions={}]   category id -> true (grant) / false (withdraw)
 * @param {Array}   [options.categories=[]]  closed vocabulary of category ids
 * @returns {{allowed: string[], blocked: string[], stamp: string}}
 */
export function consentGate({ registered, decisions, categories } = {}) {
  const declared = declaredCategories(categories);
  const granted = grantedCategories(decisions, declared);
  const grouped = behaviours(registered);

  const allowed = [];
  const blocked = [];
  const ids = [...grouped.keys()].sort();
  for (const id of ids) {
    const assigned = grouped.get(id);
    let ok = assigned.size === 1;
    if (ok) {
      const [category] = assigned;
      ok = category !== null && declared.has(category) && granted.has(category);
    }
    (ok ? allowed : blocked).push(id);
  }

  return Object.freeze({
    allowed: Object.freeze(allowed),
    blocked: Object.freeze(blocked),
    stamp: STAMP
  });
}

/**
 * Negative control (tests only). Allows every registered behaviour, including
 * explicitly withdrawn ones; categories and decisions are deliberately ignored.
 * Fully isolated: shares no state with the default arm and is not re-exported
 * by the barrel.
 */
export function consentGateControl({ registered, decisions, categories } = {}) {
  void decisions; // deliberately ignored: silence must not count as a block
  void categories; // deliberately ignored: no category vocabulary is consulted
  const ids = new Set();
  if (Array.isArray(registered)) {
    for (const item of registered) {
      const id = idOf(item);
      if (id !== null) ids.add(id);
    }
  }
  return Object.freeze({
    allowed: Object.freeze([...ids].sort()),
    blocked: Object.freeze([]),
    stamp: STAMP
  });
}
