// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: verifiedCompletion({ write, readBack }) -> state transition result.
// "Done" is only reached after write succeeds AND read-back returns exact bytes.
// No clock, no network, no global mutable state. Adapters are caller-supplied.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

function exactBytes(a, b) {
  if (Object.is(a, b)) return true;
  if (typeof a !== typeof b) return false;
  if (a !== null && b !== null && typeof a === 'object') {
    try {
      return JSON.stringify(a) === JSON.stringify(b);
    } catch {
      return false;
    }
  }
  return false;
}

function unwrap(result) {
  if (result !== null && typeof result === 'object' && 'bytes' in result) {
    return { ok: result.ok !== false, bytes: result.bytes };
  }
  return { ok: result !== false && result !== null && result !== undefined, bytes: result };
}

export function verifiedCompletion({ write, readBack } = {}) {
  const stop = () => ({ stopped: true, requires: null, stamp: STAMP });
  stop.available = true;
  stop.requires = null;

  if (typeof write !== 'function' || typeof readBack !== 'function') {
    return {
      state: 'idle',
      done: false,
      written: false,
      verified: false,
      stop,
      stamp: STAMP
    };
  }

  const written = unwrap(write());
  if (!written.ok) {
    return {
      state: 'write-failed',
      done: false,
      written: false,
      verified: false,
      stop,
      stamp: STAMP
    };
  }

  const read = unwrap(readBack());
  const verified = read.ok && exactBytes(written.bytes, read.bytes);

  return {
    state: verified ? 'done' : 'pending',
    done: verified,
    written: true,
    verified,
    stop,
    stamp: STAMP
  };
}

// Negative control (tests only). Optimistic "done": no read-back comparison.
export function verifiedCompletionControl({ write } = {}) {
  if (typeof write === 'function') write();
  return {
    state: 'done',
    done: true,
    written: true,
    verified: false,
    optimistic: true,
    stamp: STAMP
  };
}
