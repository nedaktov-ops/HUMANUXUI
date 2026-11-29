// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: mergeableState({ base, updates, clock }) -> { state, applied, conflicts, stamp }.
// Mechanism sources (custom recipe X-2, deterministic merge):
//   https://github.com/automerge/automerge
//   https://github.com/yjs/yjs
// Each key is an LWW register carrying a version tag { counter, actor }. Winners
// are chosen by a total order over (counter, actor, canonical value), so updates
// commute, replay is a no-op, and no arrival order is encoded anywhere. Updates
// are content-addressed: a duplicate update is counted once in `applied`.
// No clock and no random value is read at import; the optional caller-supplied
// `clock` is consulted lazily, only for updates that omit a version tag.
// No global mutable state, no DOM, no network. Pure function of its arguments.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

// Stable serialisation used only for deterministic tie-breaks. The `seen` set
// is local to a single call, so it is not global mutable state; cycles are
// rendered as a fixed marker rather than throwing.
function canonical(value, seen = new WeakSet()) {
  if (value === undefined) return 'undefined';
  if (value === null) return 'null';
  const kind = typeof value;
  if (kind === 'string') return JSON.stringify(value);
  if (kind === 'number' || kind === 'boolean' || kind === 'bigint') {
    return kind + ':' + String(value);
  }
  if (kind === 'function' || kind === 'symbol') return kind + ':' + String(value);
  if (kind !== 'object') return String(value);
  if (seen.has(value)) return '#cycle';
  seen.add(value);
  let out;
  if (Array.isArray(value)) {
    const parts = [];
    for (const item of value) parts.push(canonical(item, seen));
    out = '[' + parts.join(',') + ']';
  } else {
    let keys;
    try {
      keys = Object.keys(value).sort();
    } catch {
      out = '{#uninspectable}';
      seen.delete(value);
      return out;
    }
    const parts = [];
    for (const key of keys) {
      let field;
      try {
        field = value[key];
      } catch {
        field = undefined;
      }
      parts.push(JSON.stringify(key) + ':' + canonical(field, seen));
    }
    out = '{' + parts.join(',') + '}';
  }
  seen.delete(value);
  return out;
}

function isRecord(value) {
  return value !== null && typeof value === 'object' && !Array.isArray(value);
}

function normalKey(key) {
  if (typeof key === 'string') return key;
  if (typeof key === 'number' && Number.isFinite(key)) return String(key);
  return null;
}

// A base value is an entry only when it explicitly carries a value and a tag
// marker; otherwise it is a raw value at the implicit base counter 0.
function isEntry(value) {
  return isRecord(value) &&
    Object.prototype.hasOwnProperty.call(value, 'value') &&
    ('tag' in value || 'counter' in value || 'version' in value);
}

function readClock(clock) {
  let raw;
  if (typeof clock === 'function') {
    try {
      raw = clock();
    } catch {
      raw = undefined;
    }
  } else if (isRecord(clock)) {
    raw = clock;
  } else if (typeof clock === 'number') {
    raw = clock;
  }
  const counter = isRecord(raw) ? raw.counter : raw;
  return Number.isFinite(counter) ? Math.trunc(counter) : 0;
}

function normalizeTag(tag, source, fallback) {
  let counter;
  let actor;
  if (isRecord(tag)) {
    counter = tag.counter !== undefined ? tag.counter : tag.n;
    actor = tag.actor !== undefined ? tag.actor : tag.by;
  } else if (tag !== undefined && tag !== null) {
    counter = tag;
  } else if (isRecord(source)) {
    counter = source.counter !== undefined
      ? source.counter
      : (source.version !== undefined ? source.version : source.n);
    actor = source.actor !== undefined ? source.actor : source.by;
  }
  if (!Number.isFinite(counter)) counter = fallback();
  if (typeof actor !== 'string') actor = '';
  return { counter: Math.trunc(counter), actor };
}

function setKey(target, key, value) {
  // defineProperty keeps keys such as "__proto__" as ordinary data keys.
  Object.defineProperty(target, key, {
    value,
    enumerable: true,
    writable: true,
    configurable: true
  });
}

function parseUpdate(update, fallback) {
  if (!isRecord(update)) return null;
  const key = normalKey(update.key);
  if (key === null || !Object.prototype.hasOwnProperty.call(update, 'value')) return null;
  const value = update.value;
  const canon = canonical(value);
  const tag = normalizeTag(
    update.tag !== undefined ? update.tag : update.version,
    update,
    fallback
  );
  return { key, value, canon, tag };
}

// Total order: higher counter wins; on a tie the lexicographically greater
// actor wins; on a full tag tie the greater canonical value wins. Returning 0
// means genuinely identical writes, which are deduplicated before ranking.
function rank(a, b) {
  if (a.tag.counter !== b.tag.counter) return a.tag.counter - b.tag.counter;
  if (a.tag.actor !== b.tag.actor) return a.tag.actor < b.tag.actor ? -1 : 1;
  if (a.canon !== b.canon) return a.canon < b.canon ? -1 : 1;
  return 0;
}

function identity(candidate) {
  return candidate.key + '\u0000' + candidate.tag.counter + '\u0000' +
    candidate.tag.actor + '\u0000' + candidate.canon;
}

export function mergeableState(input = {}) {
  const { base, updates, clock } = isRecord(input) ? input : {};
  const result = { state: {}, applied: 0, conflicts: [], stamp: STAMP };

  let defaultRead = false;
  let defaultCounter = 0;
  const fallback = () => {
    if (!defaultRead) {
      defaultRead = true;
      defaultCounter = readClock(clock);
    }
    return defaultCounter;
  };

  const candidates = new Map();
  const seen = new Set();
  const add = (candidate) => {
    const id = identity(candidate);
    if (seen.has(id)) return false;
    seen.add(id);
    if (!candidates.has(candidate.key)) candidates.set(candidate.key, []);
    candidates.get(candidate.key).push(candidate);
    return true;
  };

  if (isRecord(base)) {
    for (const key of Object.keys(base)) {
      const normal = normalKey(key);
      if (normal === null) continue;
      const raw = base[key];
      const entry = isEntry(raw) ? raw : { value: raw };
      const tag = isEntry(raw)
        ? normalizeTag(entry.tag, entry, fallback)
        : { counter: 0, actor: '' };
      add({
        key: normal,
        value: entry.value,
        canon: canonical(entry.value),
        tag
      });
    }
  }

  if (Array.isArray(updates)) {
    for (const update of updates) {
      const parsed = parseUpdate(update, fallback);
      if (parsed === null) continue;
      if (add(parsed)) result.applied += 1;
    }
  }

  const keys = [...candidates.keys()].sort();
  for (const key of keys) {
    const ordered = candidates.get(key).slice().sort((a, b) => rank(b, a));
    const winner = ordered[0];
    setKey(result.state, key, winner.value);

    // A conflict is more than one distinct write at the winning counter. The
    // total order still picks one winner, but the tie is reported, silently
    // neither discarded nor order-dependent.
    const concurrent = ordered.filter((candidate) =>
      candidate.tag.counter === winner.tag.counter
    );
    if (concurrent.length > 1) {
      result.conflicts.push({
        key,
        reason: 'equal-counter-concurrent-writes',
        candidates: concurrent.map((candidate) => ({
          value: candidate.value,
          tag: { counter: candidate.tag.counter, actor: candidate.tag.actor }
        })),
        winner: winner.value
      });
    }
  }

  return result;
}

// Isolated negative control (tests only). Plain order-dependent last-write-wins:
// array position decides, version tags are ignored and conflicts are invisible.
// Exported separately; the integration barrel must not re-export it as the
// default arm.
export function mergeableStateControl(input = {}) {
  const { base, updates } = isRecord(input) ? input : {};
  const state = {};
  if (isRecord(base)) {
    for (const key of Object.keys(base)) {
      const normal = normalKey(key);
      if (normal === null) continue;
      const raw = base[key];
      setKey(state, normal, isEntry(raw) ? raw.value : raw);
    }
  }
  let applied = 0;
  if (Array.isArray(updates)) {
    for (const update of updates) {
      const parsed = parseUpdate(update, () => 0);
      if (parsed === null) continue;
      setKey(state, parsed.key, parsed.value);
      applied += 1;
    }
  }
  return {
    state,
    applied,
    conflicts: [],
    stamp: STAMP,
    order_dependent: true
  };
}
