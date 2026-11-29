// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-M-03-20261129
// NOT PROVEN — advisory, not a validated outcome
//
// Zero-dependency declarative host. The only imports are the runtime's
// bootHux and its fixed STAMP; every primitive body stays in the engine and is
// reached through data-hux-* attributes. No fetch, no network, no analytics,
// no storage, no clock, no build step, no framework. The single DOM change
// authored here is revealing the control region and updating a status line
// with textContent; all result rendering is done by the runtime's adapters.

import { bootHux, STAMP } from '../../engine/js/runtime.js';
// The one-job adapter is imported from the same public barrel as the primitive.
// Namespace form keeps this page import-safe while the adapter is being added;
// mountOneJob is still resolved from that one barrel, never reimplemented here.
import * as oneJobBarrel from '../../engine/js/hux.js';

const { mountOneJob } = oneJobBarrel;

// Five real canon findings, one per named finding F1–F5, all HIGH confidence.
// IDs are verified against canon/data/findings.jsonl by one-job-ui.test.mjs.
// No file read, network call or identifier occurs here: these are literals.
const JOB_FINDINGS = Object.freeze([
  'P03-F22', // F1 — peak-end rule / duration neglect
  'P18-F06', // F2 — feedback intervention theory
  'P17-F07', // F3 — affect heuristic
  'P07-F20', // F4 — dark patterns at scale
  'P09-F11'  // F5 — expertise reversal effect
]);

const labRoot = document.getElementById('lab-root');
const controlZone = document.getElementById('control-zone');
const controlButton = document.getElementById('enable-control');
const controlNote = document.getElementById('control-note');
const labStamp = document.getElementById('lab-stamp');

// The visible page stamp is the runtime's own fixed literal, never a variant.
if (labStamp) labStamp.textContent = STAMP;

// The one boot call. Restricting the root to the default-arm section is what
// keeps every labelled negative control absent until a person asks for it.
const lab = bootHux(labRoot);

// A caller-supplied, in-memory local adapter. Synchronous, instance-local,
// no clock, no identifier, no transport. It satisfies the primitive's
// write/readBack pair; nothing leaves this page instance.
export function makeLocalNoteStore() {
  let stored;
  return Object.freeze({
    backend: 'memory',
    write(value) {
      stored = value;
      return value;
    },
    readBack() {
      return stored;
    }
  });
}

// Wire the authored one-job controls to the imported adapter. The adapter owns
// the proof; this function only reads the text box, keeps the previous value and
// renders into the dedicated evidence region. Nothing is written at load — every
// write is caused by an explicit Save or Undo click. `mount` is injectable so
// the wiring can be proven without depending on the adapter's internals.
export function mountJobSurface(doc, mount = mountOneJob) {
  if (!doc || typeof doc.getElementById !== 'function') return null;
  const section = doc.getElementById('one-job');
  const noteEl = doc.getElementById('one-job-note');
  const saveEl = doc.getElementById('one-job-save');
  const undoEl = doc.getElementById('one-job-undo');
  const statusEl = doc.getElementById('one-job-status');
  const evidenceEl = doc.getElementById('one-job-evidence');
  if (!section || !noteEl || !saveEl || !undoEl || !evidenceEl || typeof mount !== 'function') {
    return null;
  }

  const store = makeLocalNoteStore();
  const writeNote = (value) => store.write(value);
  const readNote = () => store.readBack();
  // The primitive names the backend from the injected functions themselves.
  writeNote.backend = store.backend;
  readNote.backend = store.backend;

  let previous = '';
  let handle = null;

  function run(note) {
    // A fresh mount of the imported adapter recomputes the primitive with the
    // current note. No primitive logic is copied here.
    handle = mount({
      root: evidenceEl,
      write: writeNote,
      readBack: readNote,
      note,
      previous,
      findings: [...JOB_FINDINGS]
    });
    return handle;
  }

  saveEl.addEventListener('click', () => {
    const held = readNote();
    previous = held === undefined ? '' : held;
    const result = run(noteEl.value) && handle && handle.result;
    if (statusEl) {
      statusEl.textContent = result && result.done === true
        ? (result.evidence && result.evidence.statement) || 'saved and read back on this device'
        : 'not saved — read-back did not match; your note was kept';
    }
  });

  undoEl.addEventListener('click', () => {
    // Use the imported primitive's own undo: it restores through the same local
    // adapter, reads back and compares exact bytes. No restore logic is copied.
    const report = handle && handle.result && typeof handle.result.undo === 'function'
      ? handle.result.undo()
      : null;
    const exact = !!(report && report.exact === true);
    if (handle && handle.element && typeof handle.element.setAttribute === 'function') {
      handle.element.setAttribute('data-undo-exact', String(exact));
    }
    if (exact) {
      noteEl.value = report.restored === undefined || report.restored === null
        ? '' : String(report.restored);
      if (statusEl) statusEl.textContent = 'restored and read back — exact match';
    } else if (statusEl) {
      statusEl.textContent = 'restore could not be confirmed';
    }
  });

  return { element: section, get handle() { return handle; } };
}

if (typeof document !== 'undefined') mountJobSurface(document);

let controlBooted = false;

function enableControlArm() {
  if (!controlZone) return;
  controlZone.hidden = false;
  if (!controlBooted) {
    // Explicit user action only: mount the control hosts that were already
    // present but inert inside the hidden control region.
    bootHux(controlZone);
    controlBooted = true;
  }
  if (controlNote) {
    controlNote.textContent =
      'Negative-control arm mounted by explicit action — advisory only, not a measurement. ' + STAMP;
  }
  if (controlButton) {
    controlButton.disabled = true;
    controlButton.textContent = 'Negative-control arm enabled';
  }
}

if (controlButton) controlButton.addEventListener('click', enableControlArm);

// Kept local and inert: no value is measured, scored or emitted anywhere.
void lab;
