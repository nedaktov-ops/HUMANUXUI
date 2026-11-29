// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// RE-I3 gate: deterministic, replayable update wire format vs its isolated
// order-dependent negative arm. Offline, stdlib only; no DOM, clock, network,
// credential or import-time I/O. NOT PROVEN — advisory, not a validated outcome.
//
// Mechanism sources: https://github.com/yjs/yjs
//                    https://github.com/syncthing/syncthing

import test from 'node:test';
import assert from 'node:assert/strict';

import {
  encodeDelta,
  decodeDelta,
  deltaEncodingControl
} from '../../js/primitives/delta-encoding.js';

const nested = { z: 1, a: [2, { b: true, a: null }] };
const updates = [
  { key: 'theme', value: nested, tag: { counter: 2, actor: 'B' } },
  { key: 'locale', value: 'fr', tag: { counter: 1, actor: 'A' } },
  { key: 'theme', value: 'dark', tag: { counter: 1, actor: 'A' } },
  { key: 'density|odd: value', value: 'compact', tag: { counter: 3, actor: 'C' } }
];
const encoded = encodeDelta({ updates });

// Local copy of the wire checksum, used only to craft malformed-but-checksummed
// strings so that rejection is tested beyond the checksum layer.
function wire(payload) {
  let hash = 0x811c9dc5;
  for (let i = 0; i < payload.length; i += 1) {
    hash ^= payload.charCodeAt(i);
    hash = Math.imul(hash, 0x01000193) >>> 0;
  }
  return payload + '|' + hash.toString(16).padStart(8, '0');
}

const recA = '{"key":"a","tag":{"actor":"A","counter":1},"value":1}';
const recZ = '{"key":"z","tag":{"actor":"A","counter":1},"value":2}';

test('encodeDelta: one canonical string with version tag, sorted keys and stable separators', () => {
  assert.match(encoded, /^HUXDELTA1\|4\|/);
  assert.match(encoded, /\|[0-9a-f]{8}$/);
  assert.ok(encoded.includes(
    '{"key":"locale","tag":{"actor":"A","counter":1},"value":"fr"}'
  ));
  // Nested object keys are sorted, and a `|` or `:` inside a key stays inside
  // its length-prefixed record instead of breaking the frame.
  assert.ok(encoded.includes(
    '{"key":"density|odd: value","tag":{"actor":"C","counter":3},"value":"compact"}'
  ));
  assert.ok(encoded.includes('{"a":[2,{"a":null,"b":true}],"z":1}'));

  const empty = encodeDelta({ updates: [] });
  assert.match(empty, /^HUXDELTA1\|0\|\|[0-9a-f]{8}$/);
  assert.deepStrictEqual(decodeDelta(empty), []);
});

test('encodeDelta: arrival order and retries cannot change the wire bytes', () => {
  const reversed = encodeDelta({ updates: updates.slice().reverse() });
  const rotated = encodeDelta({ updates: [updates[2], updates[0], updates[3], updates[1]] });
  assert.equal(reversed, encoded);
  assert.equal(rotated, encoded);

  // Content-addressed replay: a duplicate update is encoded once.
  assert.equal(encodeDelta({ updates: [...updates, updates[1], updates[3]] }), encoded);
  assert.equal(encodeDelta({ updates: decodeDelta(encoded) }), encoded);
});

test('decodeDelta: round trip preserves every update and yields canonical order', () => {
  const decoded = decodeDelta(encoded);
  assert.ok(Array.isArray(decoded));
  assert.equal(decoded.length, 4);
  assert.deepStrictEqual(decoded.map((u) => u.key), [
    'density|odd: value', 'locale', 'theme', 'theme'
  ]);
  assert.deepStrictEqual(decoded[0].value, 'compact');
  assert.deepStrictEqual(decoded[1].value, 'fr');
  assert.deepStrictEqual(decoded[2], {
    key: 'theme', value: 'dark', tag: { counter: 1, actor: 'A' }
  });
  assert.deepStrictEqual(decoded[3], {
    key: 'theme', value: nested, tag: { counter: 2, actor: 'B' }
  });
  assert.deepStrictEqual(encodeDelta({ updates: decoded }), encoded);
});

test('deltaEncodingControl: isolated order-dependent arm differs from the default', () => {
  const forward = deltaEncodingControl({ updates });
  const backward = deltaEncodingControl({ updates: updates.slice().reverse() });
  assert.match(forward, /^HUXDELTAC0\|/);
  assert.match(forward, /\|order-dependent$/);
  assert.notEqual(backward, forward); // array position decides on the wire
  assert.equal(forward, deltaEncodingControl({ updates })); // still pure per input
  assert.equal(encoded, encodeDelta({ updates })); // default is unaffected
  assert.equal(encoded.includes('order-dependent'), false);
  assert.equal(deltaEncodingControl({}), 'HUXDELTAC0||order-dependent');
});

test('decodeDelta: malformed input is rejected, never silently accepted', () => {
  assert.throws(() => decodeDelta(''), /non-empty string/);
  assert.throws(() => decodeDelta(null), /non-empty string/);
  assert.throws(() => decodeDelta(42), /non-empty string/);
  assert.throws(() => decodeDelta(wire('HUXDELTA2|0|')), /version tag/);
  assert.throws(() => decodeDelta('HUXDELTA1|0||nope'), /checksum syntax/);
  assert.throws(() => decodeDelta(encoded.slice(0, -5)), /checksum/);

  const flipped = encoded.slice(0, -1) + (encoded.at(-1) === '0' ? '1' : '0');
  assert.throws(() => decodeDelta(flipped), /checksum mismatch/);
  assert.throws(() => decodeDelta(wire('HUXDELTA1|01|')), /bad count prefix/);
  assert.throws(() => decodeDelta(wire('HUXDELTA1|0|junk')), /trailing bytes/);
  assert.throws(() => decodeDelta(wire('HUXDELTA1|1|999:' + recA)), /bad record length/);
  assert.throws(() => decodeDelta(wire('HUXDELTA1|1|04:' + recA)), /bad length prefix/);

  // Checksum-valid but non-canonical bodies still fail closed.
  const scrambled = '{"value":1,"key":"a","tag":{"actor":"A","counter":1}}';
  assert.throws(
    () => decodeDelta(wire('HUXDELTA1|1|' + scrambled.length + ':' + scrambled)),
    /non-canonical/
  );
  assert.throws(
    () => decodeDelta(wire('HUXDELTA1|2|' + recZ.length + ':' + recZ + '|' + recA.length + ':' + recA)),
    /out of order/
  );
  assert.throws(
    () => decodeDelta(wire('HUXDELTA1|2|' + recA.length + ':' + recA + '|' + recA.length + ':' + recA)),
    /duplicate/
  );
  const badTag = '{"key":"a","tag":{"actor":"A","counter":"1"},"value":1}';
  assert.throws(
    () => decodeDelta(wire('HUXDELTA1|1|' + badTag.length + ':' + badTag)),
    /safe integer/
  );
});

test('encodeDelta: unencodable or untagged updates are rejected, not coerced', () => {
  for (const input of [undefined, null, 42, 'x', [], {}, { updates: null }]) {
    assert.throws(() => encodeDelta(input), /must be \{ updates/);
  }
  const badUpdates = [
    null,
    { key: 'x', value: 1 },                                   // no tag
    { key: 'x', value: 1, tag: { counter: 1.5, actor: 'A' } },
    { key: 'x', value: 1, tag: { counter: 1, actor: 7 } },
    { key: 7, value: 1, tag: { counter: 1, actor: 'A' } },
    { key: 'x', value: undefined, tag: { counter: 1, actor: 'A' } },
    { key: 'x', value: NaN, tag: { counter: 1, actor: 'A' } },
    { key: 'x', value: () => 1, tag: { counter: 1, actor: 'A' } },
    { key: 'x', value: 1, extra: true, tag: { counter: 1, actor: 'A' } }
  ];
  for (const update of badUpdates) {
    assert.throws(() => encodeDelta({ updates: [update] }));
  }
  const cyclic = { key: 'x', tag: { counter: 1, actor: 'A' } };
  cyclic.value = cyclic;
  assert.throws(() => encodeDelta({ updates: [cyclic] }), /cyclic value/);
});
