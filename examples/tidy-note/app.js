// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-05 local consumer harness. It IMPORTS the E-01 barrel; no primitive body is
// copied or reimplemented here. This file is the harness ONLY: it is not the
// product, not a demo page, and not a claim of user validation. Every value it
// prints carries the engine's own advisory stamp.

import {
  verifiedCompletion,
  honestProgress,
  symmetricConsent,
  blamelessError,
  adaptiveDepth,
  CONTROL_ARMS
} from '../../engine/js/index.js';

const params = new URLSearchParams(location.search);
const controlArm = params.get('arm') === 'control';

const PURPOSES = ['trim', 'capitalise'];

// Caller-supplied adapter. In-memory only, scoped to this page: nothing is
// written to disk, storage, or a network. The harness (the caller) decides
// exactly when write/readBack are invoked; the primitive never calls them at
// import time.
function makeMemoryAdapter() {
  const store = { bytes: null, corruptNextRead: false };
  return {
    write(bytes) {
      store.bytes = bytes;
      return { ok: true, bytes };
    },
    readBack() {
      if (store.corruptNextRead) {
        return { ok: true, bytes: `${store.bytes} [changed on read-back]` };
      }
      return { ok: true, bytes: store.bytes };
    },
    setCorrupt(value) {
      store.corruptNextRead = Boolean(value);
    }
  };
}

const adapter = makeMemoryAdapter();

function byId(id) {
  return document.getElementById(id);
}

function write(id, value) {
  const node = byId(id);
  if (node) node.textContent = value;
}

// Render a result object as plain text. Function-valued members (stop/cancel)
// are shown as [callable]; no HTML is injected from note text or engine output.
function format(obj) {
  return Object.entries(obj).map(([key, value]) => {
    let shown;
    if (typeof value === 'function') {
      shown = '[callable]';
    } else if (value !== null && typeof value === 'object') {
      try {
        shown = JSON.stringify(value);
      } catch {
        shown = '[object]';
      }
    } else {
      shown = String(value);
    }
    return `${key}: ${shown}`;
  }).join('\n');
}

// Pure local transform. The primitive's consent decision decides which of the
// optional steps run; the primitive never performs the transform itself.
function tidy(raw, granted) {
  let out = raw.replace(/\r\n?/g, '\n');
  const applied = ['normalise'];
  if (granted.includes('trim')) {
    out = out.trim();
    applied.push('trim');
  }
  if (granted.includes('capitalise')) {
    out = out.charAt(0).toUpperCase() + out.slice(1);
    applied.push('capitalise');
  }
  return { out, applied };
}

function runTidy() {
  const raw = byId('note-input').value;

  const decisions = {};
  for (const purpose of PURPOSES) {
    const box = byId(`purpose-${purpose}`);
    decisions[purpose] = Boolean(box && box.checked);
  }

  const consent = symmetricConsent({ purposes: PURPOSES, decisions });
  const { out, applied } = tidy(raw, consent.granted);

  // Real work units / declared total. Elapsed time is passed in and ignored by
  // the primitive; the bar never fills with time.
  const progress = honestProgress({
    units: 3,
    completed: applied.length,
    elapsedMs: 99_999_999
  });

  adapter.setCorrupt(Boolean(byId('mismatch-toggle').checked));
  const completion = verifiedCompletion({
    write: () => adapter.write(out),
    readBack: () => adapter.readBack()
  });

  let errorText = 'no error on this run — completion verified';
  if (!completion.verified) {
    const error = blamelessError({
      condition: 'the read-back bytes did not match what was written to the in-memory adapter',
      nextAction: 'turn off the simulated mismatch, then tidy again',
      input: raw
    });
    errorText = format(error);
  }

  const dial = Number(byId('detail-dial').value);
  const depth = adaptiveDepth({ demonstrated: completion.done, level: dial });

  write('tidied-output', out);
  write('result-completion', format(completion));
  write('result-progress', format(progress));
  write('result-consent', format({ granted: consent.granted, effects: consent.effects }));
  write('result-error', errorText);
  write('result-depth', format(depth));

  const worked = byId('worked-example');
  if (worked) worked.style.opacity = String(1 - depth.fade);
  const detail = byId('detail-panel');
  if (detail) detail.hidden = depth.depth === 0;
}

// Negative controls are engine code too: imported directly from the primitive
// files, never reimplemented here, and loaded only when ?arm=control is set.
// They are shown labelled, for comparison, and never in the default arm.
async function renderControlArm() {
  const notice = byId('controls-notice');
  if (notice) notice.hidden = false;

  const target = byId('result-controls');
  if (!target) return;

  try {
    const [vc, hp, sc, be, ad] = await Promise.all([
      import('../../engine/js/primitives/verified-completion.js'),
      import('../../engine/js/primitives/honest-progress.js'),
      import('../../engine/js/primitives/symmetric-consent.js'),
      import('../../engine/js/primitives/blameless-error.js'),
      import('../../engine/js/primitives/adaptive-depth.js')
    ]);
    const controls = {
      [CONTROL_ARMS.verifiedCompletion]: vc.verifiedCompletionControl({
        write: () => ({ bytes: 'x' })
      }),
      [CONTROL_ARMS.honestProgress]: hp.honestProgressControl({
        elapsedMs: 100,
        durationMs: 100
      }),
      [CONTROL_ARMS.symmetricConsent]: sc.symmetricConsentControl({
        purposes: PURPOSES,
        decisions: {}
      }),
      [CONTROL_ARMS.blamelessError]: be.blamelessErrorControl({
        condition: 'a condition',
        nextAction: 'an action',
        input: 'draft text'
      }),
      [CONTROL_ARMS.adaptiveDepth]: ad.adaptiveDepthControl({
        demonstrated: true,
        level: 2
      })
    };
    target.textContent = Object.entries(controls)
      .map(([name, result]) => `NEGATIVE CONTROL — ${name}\n${format(result)}`)
      .join('\n\n');
  } catch (error) {
    target.textContent = `control arm could not load: ${String(error)}`;
  }
}

function init() {
  const container = byId('purposes');
  if (container) {
    for (const purpose of PURPOSES) {
      const label = document.createElement('label');
      const box = document.createElement('input');
      box.type = 'checkbox';
      box.id = `purpose-${purpose}`;
      label.appendChild(box);
      label.appendChild(document.createTextNode(` ${purpose}`));
      container.appendChild(label);
    }
  }

  const run = byId('run-tidy');
  if (run) run.addEventListener('click', runTidy);

  const dial = byId('detail-dial');
  const dialOut = byId('detail-dial-value');
  if (dial && dialOut) {
    const syncDial = () => { dialOut.textContent = dial.value; };
    dial.addEventListener('input', syncDial);
    syncDial();
  }

  write('arm-mode', controlArm
    ? 'control — negative controls are shown below, labelled'
    : 'default — real primitives only, no negative controls');

  runTidy();
  if (controlArm) renderControlArm();
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', init, { once: true });
} else {
  init();
}
