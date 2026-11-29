// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Storage adapter gates. All backends are injected fakes: no device store is
// touched, no remote transport exists, and nothing is shared between tests.

import test from 'node:test';
import assert from 'node:assert/strict';

import { createStorage } from '../../js/adapters/storage.js';
import { verifiedCompletion } from '../../js/primitives/verified-completion.js';

function fakeIndexedDB() {
  const stores = new Map();
  const calls = { opened: 0, get: 0, set: 0, remove: 0 };
  return {
    calls,
    syncStore(namespace) {
      calls.opened += 1;
      if (!stores.has(namespace)) stores.set(namespace, new Map());
      const bucket = stores.get(namespace);
      return {
        get(k) {
          calls.get += 1;
          return bucket.get(k);
        },
        set(k, v) {
          calls.set += 1;
          bucket.set(k, v);
        },
        remove(k) {
          calls.remove += 1;
          bucket.delete(k);
        }
      };
    },
    bucket(namespace) {
      return stores.get(namespace);
    }
  };
}

function fakeLocalStorage() {
  const map = new Map();
  const calls = { get: 0, set: 0, remove: 0 };
  return {
    calls,
    getItem(k) {
      calls.get += 1;
      return map.has(k) ? map.get(k) : null;
    },
    setItem(k, v) {
      calls.set += 1;
      map.set(k, String(v));
    },
    removeItem(k) {
      calls.remove += 1;
      map.delete(k);
    }
  };
}

test('write -> readBack round trip prefers IndexedDB and returns exact bytes', () => {
  const idb = fakeIndexedDB();
  const ls = fakeLocalStorage();
  const s = createStorage({ indexedDB: idb, localStorage: ls });

  assert.equal(s.backend, 'indexeddb');
  assert.equal(s.namespace, 'hux');
  assert.equal(Object.isFrozen(s), true);

  const payload = { ok: true, n: 42, tags: ['a', 'b'] };
  assert.deepEqual(s.write('answer', payload), payload);
  assert.deepEqual(s.readBack('answer'), payload);
  assert.equal(idb.calls.set, 1);
  assert.equal(ls.calls.set, 0);

  assert.equal(s.readBack('missing'), undefined);
  s.clear();
  assert.equal(s.readBack('answer'), undefined);
  assert.equal(idb.calls.remove, 1);
});

test('namespaces isolate bytes across instances sharing one driver', () => {
  const idb = fakeIndexedDB();
  const ls = fakeLocalStorage();
  const alice = createStorage({ namespace: 'alice', indexedDB: idb, localStorage: ls });
  const bob = createStorage({ namespace: 'bob', indexedDB: idb, localStorage: ls });

  alice.write('shared', { who: 'A' });
  bob.write('shared', { who: 'B' });

  assert.deepEqual(alice.readBack('shared'), { who: 'A' });
  assert.deepEqual(bob.readBack('shared'), { who: 'B' });
  assert.equal(idb.bucket('alice').size, 1);
  assert.equal(idb.bucket('bob').size, 1);

  alice.clear();
  assert.equal(alice.readBack('shared'), undefined);
  assert.deepEqual(bob.readBack('shared'), { who: 'B' });
});

test('fallback order is IndexedDB, then localStorage, then memory', () => {
  const idb = fakeIndexedDB();
  const ls = fakeLocalStorage();

  const first = createStorage({ indexedDB: idb, localStorage: ls });
  assert.equal(first.backend, 'indexeddb');

  const second = createStorage({ indexedDB: null, localStorage: ls });
  assert.equal(second.backend, 'localStorage');
  second.write('x', [1, 2, 3]);
  assert.deepEqual(second.readBack('x'), [1, 2, 3]);
  assert.equal(idb.calls.set, 0);
  assert.equal(ls.calls.set, 1);

  const third = createStorage({ indexedDB: null, localStorage: null });
  assert.equal(third.backend, 'memory');
  third.write('x', 'in-process');
  assert.equal(third.readBack('x'), 'in-process');
});

test('prefer reorders backends; an unknown preference is ignored', () => {
  const idb = fakeIndexedDB();
  const ls = fakeLocalStorage();

  assert.equal(createStorage({ prefer: 'localstorage', indexedDB: idb, localStorage: ls }).backend, 'localStorage');
  assert.equal(createStorage({ prefer: 'memory', indexedDB: idb, localStorage: ls }).backend, 'memory');
  assert.equal(createStorage({ prefer: 'nonsense', indexedDB: idb, localStorage: ls }).backend, 'indexeddb');
});

test('async-only drivers are not treated as available by the sync contract', () => {
  const asyncOnly = { open() { return {}; } };
  const ls = fakeLocalStorage();
  const s = createStorage({ indexedDB: asyncOnly, localStorage: ls });
  assert.equal(s.backend, 'localStorage');
  s.write('k', 'safe');
  assert.equal(s.readBack('k'), 'safe');
});

test('failure path: both durable backends unavailable still round-trips in memory, isolated', () => {
  const s = createStorage({ indexedDB: null, localStorage: null });
  assert.equal(s.backend, 'memory');
  assert.doesNotThrow(() => s.write('k', { a: 1 }));
  assert.deepEqual(s.readBack('k'), { a: 1 });

  const other = createStorage({ indexedDB: null, localStorage: null });
  assert.equal(other.readBack('k'), undefined);

  s.clear();
  assert.equal(s.readBack('k'), undefined);
});

test('pair satisfies the synchronous verifiedCompletion contract without a false done', () => {
  const s = createStorage({ indexedDB: fakeIndexedDB(), localStorage: fakeLocalStorage() });
  const payload = 'bytes-42';

  const good = verifiedCompletion({
    write: () => s.write('k', payload),
    readBack: () => s.readBack('k')
  });
  assert.equal(good.state, 'done');
  assert.equal(good.done, true);
  assert.equal(good.verified, true);
  assert.ok(!('optimistic' in good));

  const mismatch = verifiedCompletion({
    write: () => s.write('other', 'different'),
    readBack: () => s.readBack('k')
  });
  assert.equal(mismatch.state, 'pending');
  assert.equal(mismatch.done, false);
  assert.equal(mismatch.verified, false);

  const absent = verifiedCompletion({
    write: () => s.write('nothing', 'x'),
    readBack: () => s.readBack('never-written')
  });
  assert.equal(absent.done, false);
});

test('invalid inputs and corrupt payloads fail loudly instead of silently passing', () => {
  const s = createStorage({ indexedDB: fakeIndexedDB(), localStorage: fakeLocalStorage() });
  assert.throws(() => s.write('k', undefined), TypeError);
  assert.throws(() => s.write(7, 'v'), TypeError);
  assert.throws(() => s.readBack(7), TypeError);
  assert.throws(() => createStorage({ namespace: '' }), TypeError);

  const ls = fakeLocalStorage();
  const raw = createStorage({ indexedDB: null, localStorage: ls });
  raw.write('damaged', 'before');
  // Corrupt the only stored value through the same physical key shape.
  const key = JSON.stringify(['hux', 'damaged']);
  ls.setItem(key, '{"hux":1,"value":"tampered"}');
  assert.equal(raw.readBack('damaged'), 'tampered');
  ls.setItem(key, 'not-json');
  assert.throws(() => raw.readBack('damaged'), SyntaxError);
});
