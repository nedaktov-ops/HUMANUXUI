// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-M-04-20261129
// Pattern P2 — honest wait. Composition of existing primitives, not a new
// primitive. Progress comes from caller-reported real work units, never from
// elapsed time; no clock, no network, no analytics, no copied primitive body.

import { honestProgress, waitQuality } from '../../../engine/js/index.js';
import { honestProgressControl } from '../../../engine/js/primitives/honest-progress.js';
import { waitQualityControl } from '../../../engine/js/primitives/wait-quality.js';
import { STAMP } from '../../../engine/js/runtime.js';

export const PATTERN_ID = 'p2-honest-wait';
export const CONTROL_ARM = 'timer-driven';

// --- small generic DOM helpers (not primitive logic) ------------------------

function requireDoc(root) {
  const d = root && root.ownerDocument;
  if (d && typeof d.createElement === 'function') return d;
  if (typeof globalThis.document !== 'undefined' && globalThis.document &&
      typeof globalThis.document.createElement === 'function') return globalThis.document;
  throw new TypeError('mount requires a root element with an ownerDocument');
}

function make(doc, tag, attrs = {}, text) {
  const el = doc.createElement(tag);
  for (const [key, value] of Object.entries(attrs)) {
    if (value === undefined || value === null) continue;
    if (key === 'text') { el.textContent = String(value); continue; }
    if (key === 'checked') { el.checked = value === true; continue; }
    el.setAttribute(key, String(value));
  }
  if (text !== undefined && text !== null) el.textContent = String(text);
  return el;
}

function attach(root, node) {
  if (typeof root.replaceChildren === 'function') root.replaceChildren();
  else if ('textContent' in root) root.textContent = '';
  root.appendChild(node);
}

// --- negative-control detector ---------------------------------------------

export function detectBad(progress, wait) {
  const reasons = [];
  if (!progress || !wait) return { bad: true, reasons: ['missing-result'] };
  if (progress.timerDriven === true ||
      String(progress.label || '').includes('timer-driven')) reasons.push('timer-driven');
  if (wait.fakeProgress === true) reasons.push('fake-progress');
  if (wait.retrospective && wait.retrospective.earlyRating === true) reasons.push('early-rating');
  if (wait.separateMeasures !== true) reasons.push('separate-measures-collapsed');
  if (progress.cancel && progress.cancel.available !== true) reasons.push('cancel-unavailable');
  return { bad: reasons.length > 0, reasons: [...new Set(reasons)] };
}

// --- mount -----------------------------------------------------------------

export function mount({
  root, units, report, start, end, usefulWork = 0, ratingCollected = false,
  elapsedMs = 0, control = false, onCancel
} = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;

  // report() is the caller's real work counter; no clock is read here.
  const completed = typeof report === 'function' ? report() : undefined;
  const progress = useControl
    ? honestProgressControl({ elapsedMs, durationMs: units })
    : honestProgress({ units, completed });
  const wait = useControl
    ? waitQualityControl({ start, end, usefulWork, ratingCollected })
    : waitQuality({ start, end, usefulWork, ratingCollected });
  const detection = detectBad(progress, wait);

  const wrap = make(doc, 'section', {
    class: 'hux-pattern hux-pattern-p2',
    'data-control': String(useControl),
    'data-bad': String(detection.bad),
    'data-timer-driven': String(progress.timerDriven === true)
  });

  const bar = make(doc, 'progress', {
    class: 'hux-progress',
    max: String(progress.max),
    value: String(progress.value),
    'aria-valuemin': '0',
    'aria-valuemax': String(progress.max),
    'aria-valuenow': String(progress.value)
  });
  wrap.appendChild(bar);
  const label = make(doc, 'p', {
    role: 'status', 'aria-live': 'polite', class: 'hux-state'
  }, String(progress.label));
  wrap.appendChild(label);

  const cancelButton = make(doc, 'button', {
    type: 'button', class: 'hux-cancel'
  }, 'Cancel');
  cancelButton.addEventListener('click', () => {
    const decision = typeof progress.cancel === 'function'
      ? progress.cancel()
      : { cancelled: false };
    if (decision.cancelled === true) {
      bar.setAttribute('value', '0');
      bar.setAttribute('aria-valuenow', '0');
      wrap.setAttribute('data-cancelled', 'true');
      label.textContent = `cancelled — partial work discarded — ${STAMP}`;
      if (typeof onCancel === 'function') onCancel(decision);
    }
  });
  wrap.appendChild(cancelButton);

  // A rating is requested only after the caller supplies a terminal timestamp.
  const ratingAllowed = !!(wait.retrospective && wait.retrospective.askedAfterCompletion === true);
  const rating = make(doc, 'button', {
    type: 'button', class: 'hux-rating',
    'data-rating-allowed': String(ratingAllowed)
  }, 'Rate the wait');
  if (ratingAllowed && typeof wait.ratingPrompt.ask === 'function') {
    rating.addEventListener('click', () => { wait.ratingPrompt.ask(); });
  }
  wrap.appendChild(rating);

  wrap.appendChild(make(doc, 'p', { class: 'hux-stamp' }, STAMP));
  attach(root, wrap);

  return {
    result: { progress, wait, stamp: STAMP },
    element: wrap,
    control: useControl,
    bad: detection.bad,
    reasons: detection.reasons,
    stamp: STAMP,
    isBad() { return detectBad(progress, wait); }
  };
}
