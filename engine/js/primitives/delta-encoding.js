// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: encodeDelta({ updates }) -> canonical wire string;
//           decodeDelta(str) -> canonical array of updates;
//           deltaEncodingControl({ updates }) -> order-dependent string (tests only).
// Mechanism sources (custom recipe RE-I3, wire-format engineer):
//   https://github.com/yjs/yjs          — updates are replay-safe, content-addressed
//                                         deltas; the wire form must be stable so a
//                                         retransmit is a no-op, not a new write.
//   https://github.com/syncthing/syncthing — explicit device identity; a peer is
//                                         named, not inferred from packet order.
// A merge claim is weak until the update format itself is deterministic and
// replayable. This module defines that wire format. It is pure: no clock, no
// random value, no DOM, no network, no global mutable state, no import I/O.
// No package from either repository is imported, installed or fetched; the URLs
// are provenance citations for the mechanism idea only.
// NOT PROVEN — advisory, not a validated outcome.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';
const VERSION = 'HUXDELTA1';
const CONTROL_VERSION = 'HUXDELTAC0';
const DECIMAL = /^(?:0|[1-9][0-9]*)$/;
const CHECKSUM = /^[0-9a-f]{8}$/;

function isRecord(value) {
  return value !== null && typeof value === 'object' && !Array.isArray(value);
}

// Strict, order-independent JSON encoding. Unlike JSON.stringify it rejects
// values that would otherwise be silently coerced (undefined, functions,
// symbols, bigints, NaN/Infinity, holes, cycles) and normalises -0 to 0.
// Object keys are sorted at every level; separators are fixed; no whitespace.
function canonicalJson(value, seen = new WeakSet(), depth = 0) {
  if (depth > 256) throw new TypeError('delta-encoding: value nesting too deep');
  if (value === null) return 'null';
  const kind = typeof value;
  if (kind === 'string') return JSON.stringify(value);
  if (kind === 'boolean') return value ? 'true' : 'false';
  if (kind === 'number') {
    if (!Number.isFinite(value)) throw new TypeError('delta-encoding: non-finite number');
    return Object.is(value, -0) ? '0' : JSON.stringify(value);
  }
  if (kind !== 'object') {
    throw new TypeError('delta-encoding: unsupported value type ' + kind);
  }
  if (seen.has(value)) throw new TypeError('delta-encoding: cyclic value');
  seen.add(value);
  let out;
  if (Array.isArray(value)) {
    const parts = [];
    for (const item of value) parts.push(canonicalJson(item, seen, depth + 1));
    out = '[' + parts.join(',') + ']';
  } else {
    const parts = [];
    for (const key of Object.keys(value).sort()) {
      parts.push(JSON.stringify(key) + ':' + canonicalJson(value[key], seen, depth + 1));
    }
    out = '{' + parts.join(',') + '}';
  }
  seen.delete(value);
  return out;
}

// Deterministic 32-bit FNV-1a over UTF-16 code units. Stdlib-free so the module
// stays import-safe in a browser as well as in Node. Detects truncation and
// tampering; it is a typo guard, not a cryptographic signature.
function fnv1a32(text) {
  let hash = 0x811c9dc5;
  for (let i = 0; i < text.length; i += 1) {
    hash ^= text.charCodeAt(i);
    hash = Math.imul(hash, 0x01000193) >>> 0;
  }
  return hash.toString(16).padStart(8, '0');
}

function exactKeys(value, expected) {
  const keys = Object.keys(value).sort();
  if (keys.length !== expected.length) return false;
  return keys.every((key, index) => key === expected[index]);
}

// The canonical delta has no implicit clock: every update must name its own
// version tag. This is what makes a replay byte-identical on every machine.
function normalizeUpdate(update) {
  if (!isRecord(update) || !exactKeys(update, ['key', 'tag', 'value'])) {
    throw new TypeError('delta-encoding: update must have exactly key, tag and value');
  }
  if (typeof update.key !== 'string') {
    throw new TypeError('delta-encoding: update.key must be a string');
  }
  const tag = update.tag;
  if (!isRecord(tag) || !exactKeys(tag, ['actor', 'counter'])) {
    throw new TypeError('delta-encoding: tag must have exactly actor and counter');
  }
  if (typeof tag.actor !== 'string') {
    throw new TypeError('delta-encoding: tag.actor must be a string');
  }
  if (!Number.isSafeInteger(tag.counter)) {
    throw new TypeError('delta-encoding: tag.counter must be a safe integer');
  }
  canonicalJson(update.value); // validate: throws on unencodable values
  return {
    key: update.key,
    tag: { counter: tag.counter, actor: tag.actor },
    value: update.value
  };
}

// Sorted keys at every level: key < tag < value, actor < counter.
function recordString(update) {
  return '{"key":' + canonicalJson(update.key) +
    ',"tag":{"actor":' + canonicalJson(update.tag.actor) +
    ',"counter":' + canonicalJson(update.tag.counter) +
    '},"value":' + canonicalJson(update.value) + '}';
}

/**
 * Encode a set of updates into one canonical, replayable wire string.
 *
 * Layout: VERSION '|' count '|' (length ':' record '|')* checksum
 * Records are length-prefixed, so a `|` or `:` inside a value is unambiguous.
 * Records are deduplicated and sorted, so arrival order never appears on the
 * wire and retransmitting an update produces the identical string.
 */
export function encodeDelta(input) {
  if (!isRecord(input) || !Array.isArray(input.updates)) {
    throw new TypeError('delta-encoding: input must be { updates: [...] }');
  }
  const records = [];
  const seen = new Set();
  for (const update of input.updates) {
    const record = recordString(normalizeUpdate(update));
    if (seen.has(record)) continue; // content-addressed: a replay is a no-op
    seen.add(record);
    records.push(record);
  }
  records.sort(); // total order over the canonical record strings
  const body = records.map((record) => record.length + ':' + record).join('|');
  const payload = VERSION + '|' + records.length + '|' + body;
  return payload + '|' + fnv1a32(payload);
}

function fail(message) {
  throw new TypeError('delta-encoding: malformed delta — ' + message);
}

/**
 * Decode a wire string into its canonical update array.
 *
 * Fails closed (throws) on: wrong type, wrong version tag, bad or mismatched
 * checksum, malformed count/length prefixes, trailing bytes, non-canonical or
 * duplicate records, out-of-order records, and invalid update shapes.
 * The result is a fresh array; each element is { key, value, tag: { counter, actor } }.
 */
export function decodeDelta(str) {
  if (typeof str !== 'string' || str.length === 0) fail('expected a non-empty string');
  const cut = str.lastIndexOf('|');
  if (cut < 0) fail('missing checksum separator');
  const payload = str.slice(0, cut);
  const checksum = str.slice(cut + 1);
  if (!CHECKSUM.test(checksum)) fail('bad checksum syntax');
  if (fnv1a32(payload) !== checksum) fail('checksum mismatch');

  const prefix = VERSION + '|';
  if (!payload.startsWith(prefix)) fail('unsupported version tag');
  let pos = prefix.length;
  const countEnd = payload.indexOf('|', pos);
  if (countEnd < 0) fail('missing count separator');
  const countRaw = payload.slice(pos, countEnd);
  if (!DECIMAL.test(countRaw)) fail('bad count prefix');
  const count = Number(countRaw);
  if (!Number.isSafeInteger(count) || count > payload.length) fail('bad record count');
  pos = countEnd + 1;

  const raws = [];
  const rawSet = new Set();
  for (let index = 0; index < count; index += 1) {
    if (index > 0) {
      if (payload[pos] !== '|') fail('missing record separator');
      pos += 1;
    }
    const colon = payload.indexOf(':', pos);
    if (colon < 0) fail('missing length separator');
    const lengthRaw = payload.slice(pos, colon);
    if (!DECIMAL.test(lengthRaw)) fail('bad length prefix');
    const length = Number(lengthRaw);
    if (!Number.isSafeInteger(length) || length < 2 || length > payload.length) {
      fail('bad record length');
    }
    pos = colon + 1;
    const end = pos + length;
    if (end > payload.length) fail('record exceeds payload');
    const raw = payload.slice(pos, end);
    if (rawSet.has(raw)) fail('duplicate record');
    rawSet.add(raw);
    raws.push(raw);
    pos = end;
  }
  if (pos !== payload.length) fail('trailing bytes');

  const updates = [];
  for (const raw of raws) {
    let parsed;
    try {
      parsed = JSON.parse(raw);
    } catch {
      fail('invalid record JSON');
    }
    if (canonicalJson(parsed) !== raw) fail('non-canonical record');
    const update = normalizeUpdate(parsed);
    if (recordString(update) !== raw) fail('non-canonical record fields');
    if (updates.length > 0 && !(raws[updates.length - 1] < raw)) {
      fail('records out of order');
    }
    updates.push(update);
  }
  return updates;
}

/**
 * Isolated negative control (tests only). Encodes in array order, with no
 * sorting, deduplication, canonical values or checksum: the wire string flips
 * when the same updates arrive in a different order. Exported from this file
 * only; the integration barrel must not re-export it as the default arm.
 */
export function deltaEncodingControl(input) {
  const updates = isRecord(input) && Array.isArray(input.updates) ? input.updates : [];
  const body = updates.map((update) => {
    try {
      return JSON.stringify(update);
    } catch {
      return 'null';
    }
  }).join('|');
  return CONTROL_VERSION + '|' + body + '|order-dependent';
}
