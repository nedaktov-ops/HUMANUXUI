// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Local-first storage adapter for the HUMANUXUI engine.
//
// CONTRACT CHOICE — SYNCHRONOUS.
// primitives/verified-completion.js calls write() then readBack() inline and
// compares their returned bytes with exactBytes(). unwrap() treats any object
// without a `bytes` key as opaque bytes; a Promise would therefore be compared
// as `{}` and could produce a false `done`. This adapter is deliberately
// synchronous so it cannot hand a Promise to that primitive.
//
// CONSEQUENCE (documented, not papered over): a real browser IndexedDB is
// asynchronous and cannot be awaited inside a synchronous call. It is used
// only when the injected driver offers a synchronous bridge:
//   indexedDB.syncStore(namespace) -> { get(k), set(k, v), remove(k) }
// Without that bridge it is NOT "available" here and the adapter falls
// through to localStorage, then to an in-process Map. No remote transport,
// cloud sync or telemetry is used anywhere in this file.
//
// Binding for the primitive (the caller supplies the key and value):
//   const s = createStorage();
//   verifiedCompletion({
//     write:    () => s.write('answer', payload),
//     readBack: () => s.readBack('answer')
//   });
//
// Values must be JSON-serialisable; `undefined` is not a storable value.

const BACKENDS = Object.freeze(['indexeddb', 'localstorage', 'memory']);

// Deterministic backend order: the preferred name moves to the front, memory
// stays available as the final resort. Unknown preferences are ignored.
function backendOrder(prefer) {
  const wanted = typeof prefer === 'string' ? prefer.toLowerCase() : '';
  if (!BACKENDS.includes(wanted)) return [...BACKENDS];
  return [wanted, ...BACKENDS.filter((name) => name !== wanted)];
}

function memoryDriver() {
  const map = new Map();
  return {
    name: 'memory',
    get(k) {
      return map.has(k) ? map.get(k) : undefined;
    },
    set(k, v) {
      map.set(k, v);
    },
    remove(k) {
      map.delete(k);
    }
  };
}

function localStorageDriver(store) {
  if (!store || typeof store.getItem !== 'function' ||
      typeof store.setItem !== 'function' || typeof store.removeItem !== 'function') {
    return null;
  }
  return {
    name: 'localStorage',
    get(k) {
      const raw = store.getItem(k);
      return raw === null ? undefined : raw;
    },
    set(k, v) {
      store.setItem(k, v);
    },
    remove(k) {
      store.removeItem(k);
    }
  };
}

function indexedDbDriver(indexedDB, namespace) {
  if (!indexedDB || typeof indexedDB.syncStore !== 'function') return null;
  let store;
  try {
    store = indexedDB.syncStore(namespace);
  } catch {
    return null;
  }
  if (!store || typeof store.get !== 'function' ||
      typeof store.set !== 'function' || typeof store.remove !== 'function') {
    return null;
  }
  return {
    name: 'indexeddb',
    get(k) {
      return store.get(k);
    },
    set(k, v) {
      store.set(k, v);
    },
    remove(k) {
      store.remove(k);
    }
  };
}

function serialize(value) {
  return JSON.stringify({ hux: 1, value });
}

function deserialize(raw) {
  const parsed = JSON.parse(raw);
  if (!parsed || typeof parsed !== 'object' || parsed.hux !== 1 ||
      !('value' in parsed)) {
    throw new TypeError('storage: corrupt payload');
  }
  return parsed.value;
}

/**
 * Create an isolated, on-device key/value store.
 *
 * @param {object}  [options]
 * @param {string}  [options.namespace='hux']  key prefix; isolates instances
 * @param {string}  [options.prefer='indexeddb'] first backend to try
 * @param {object}  [options.indexedDB]  injection point (defaults to global)
 * @param {object}  [options.localStorage] injection point (defaults to global)
 * @returns {{backend: string, namespace: string, write: Function,
 *            readBack: Function, clear: Function}} frozen handle
 */
export function createStorage({
  namespace = 'hux',
  prefer = 'indexeddb',
  indexedDB = globalThis.indexedDB,
  localStorage = globalThis.localStorage
} = {}) {
  if (typeof namespace !== 'string' || namespace.length === 0) {
    throw new TypeError('storage: namespace must be a non-empty string');
  }

  const factories = new Map([
    ['indexeddb', () => indexedDbDriver(indexedDB, namespace)],
    ['localstorage', () => localStorageDriver(localStorage)],
    ['memory', () => memoryDriver()]
  ]);

  let active = null;
  for (const name of backendOrder(prefer)) {
    try {
      active = factories.get(name)();
    } catch {
      active = null;
    }
    if (active) break;
  }
  if (!active) active = memoryDriver();

  // Instance-local bookkeeping: no module-level mutable state is shared.
  const owned = new Set();
  const physicalKey = (key) => JSON.stringify([namespace, key]);

  function write(key, value) {
    if (typeof key !== 'string') {
      throw new TypeError('storage: key must be a string');
    }
    if (value === undefined) {
      throw new TypeError('storage: undefined is not a storable value');
    }
    const physical = physicalKey(key);
    active.set(physical, serialize(value));
    owned.add(physical);
    return value;
  }

  function readBack(key) {
    if (typeof key !== 'string') {
      throw new TypeError('storage: key must be a string');
    }
    const raw = active.get(physicalKey(key));
    return raw === undefined ? undefined : deserialize(raw);
  }

  function clear() {
    for (const physical of owned) active.remove(physical);
    owned.clear();
  }

  return Object.freeze({
    backend: active.name,
    namespace,
    write,
    readBack,
    clear
  });
}
