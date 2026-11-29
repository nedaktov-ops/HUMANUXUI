// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: oneJob({ write, readBack, note, previous, findings }).
// A single-job composer: one action, one verified result, one evidence card and
// one undo. `done` is true ONLY after the write succeeds AND a read-back returns
// the exact bytes. Pure and deterministic: no clock, no network, no DOM and no
// module-level mutable state. Adapters are supplied by the caller.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';
const PROOF_STATEMENT = 'saved and read back on this device — no account, no network, no tracking';

// Exact-byte parity, mirroring verified-completion: primitives compare by
// identity, objects by their JSON form. No coercion that could hide a mismatch.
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

// Accept either a bare value or the storage adapter's { ok, bytes } envelope.
function unwrap(result) {
  if (result !== null && typeof result === 'object' && 'bytes' in result) {
    return { ok: result.ok !== false, bytes: result.bytes };
  }
  return { ok: result !== false && result !== null && result !== undefined, bytes: result };
}

// Malformed or throwing adapters fail closed; they never produce a false "done".
function attempt(fn, arg) {
  if (typeof fn !== 'function') return { ok: false, bytes: undefined };
  try {
    return unwrap(fn(arg));
  } catch {
    return { ok: false, bytes: undefined };
  }
}

function asText(value) {
  if (typeof value === 'string') return value;
  if (value === undefined || value === null) return '';
  return String(value);
}

function findingId(entry) {
  if (typeof entry === 'string') return entry;
  if (entry !== null && typeof entry === 'object') {
    const id = entry.id !== undefined ? entry.id
      : (entry.canonId !== undefined ? entry.canonId : entry.findingId);
    return typeof id === 'string' ? id : null;
  }
  return null;
}

// Keep the exact IDs supplied, in order. Confidence labels are copied as given
// and never invented; a finding without a usable ID is not reported.
function normalizeFindings(findings) {
  const list = Array.isArray(findings) ? findings : [];
  const ids = [];
  const details = [];
  const confidences = Object.create(null);
  for (const entry of list) {
    const id = findingId(entry);
    if (id === null) continue;
    const label = entry !== null && typeof entry === 'object'
      && typeof entry.confidence === 'string' && entry.confidence.trim() !== ''
      ? entry.confidence.trim()
      : null;
    ids.push(id);
    details.push(label === null ? { id, confidence: null } : { id, confidence: label });
    if (label !== null) confidences[id] = label;
  }
  return { ids, details, confidences };
}

function backendOf(write, readBack) {
  for (const fn of [write, readBack]) {
    if (fn && typeof fn.backend === 'string' && fn.backend !== '') return fn.backend;
  }
  return 'injected';
}

/**
 * Compose the one job. Returns { done, quotedNote, evidence, stamp, undo }.
 * `undo()` restores `previous` through the same write adapter, reads it back and
 * reports `exact: true` only when the stored bytes equal `previous` exactly.
 */
export function oneJob({ write, readBack, note, previous, findings } = {}) {
  const quotedNote = asText(note);
  const found = normalizeFindings(findings);
  const backend = backendOf(write, readBack);

  const written = attempt(write, quotedNote);
  const read = written.ok ? attempt(readBack) : { ok: false, bytes: undefined };
  const done = written.ok && read.ok && exactBytes(written.bytes, read.bytes);

  function undo() {
    const restored = attempt(write, previous);
    const after = restored.ok ? attempt(readBack) : { ok: false, bytes: undefined };
    // Compare the stored value with the ORIGINAL previous value, not with what
    // write() reported, so a lossy write cannot pass as a verified restore.
    const exact = restored.ok && after.ok && exactBytes(previous, after.bytes);
    return {
      undone: restored.ok,
      restored: restored.ok ? previous : undefined,
      exact,
      backend,
      stamp: STAMP
    };
  }

  const evidence = Object.freeze({
    verdict: done ? 'verified' : 'not-verified',
    backend,
    findingIds: Object.freeze(found.ids.slice()),
    findings: Object.freeze(found.details.map((item) => Object.freeze({ ...item }))),
    confidences: Object.freeze({ ...found.confidences }),
    // The privacy/verification statement is only truthful once read-back has
    // matched; on failure it is withheld rather than shown as a false claim.
    statement: done ? PROOF_STATEMENT : null,
    written: written.ok,
    readBack: read.ok,
    exactMatch: done,
    stamp: STAMP
  });

  return Object.freeze({ done, quotedNote, evidence, stamp: STAMP, undo });
}

// Negative control (tests only). Optimistic "done": writes, then claims success
// WITHOUT any read-back comparison, and offers a fake undo. It is isolated in
// this primitive file and is never exported from the barrel or mounted by
// default. A caller comparing it with oneJob() can detect the bad arm.
export function oneJobControl({ write, note, previous, findings } = {}) {
  const quotedNote = asText(note);
  const found = normalizeFindings(findings);
  const backend = backendOf(write, undefined);
  if (typeof write === 'function') {
    try { write(quotedNote); } catch { /* the control stays optimistic regardless */ }
  }
  return Object.freeze({
    done: true,
    optimistic: true,
    quotedNote,
    evidence: Object.freeze({
      verdict: 'verified',
      backend,
      findingIds: Object.freeze(found.ids.slice()),
      confidences: Object.freeze({ ...found.confidences }),
      statement: PROOF_STATEMENT,
      optimistic: true,
      stamp: STAMP
    }),
    stamp: STAMP,
    undo: Object.assign(
      () => ({ undone: true, restored: previous, exact: true, optimistic: true, stamp: STAMP }),
      { optimistic: true }
    )
  });
}
