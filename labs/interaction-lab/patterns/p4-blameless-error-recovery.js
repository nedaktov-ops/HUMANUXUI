// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-M-04-20261129
// Pattern P4 — blameless error recovery. Composition of existing primitives,
// not a new primitive. Failure is attributed to a changeable condition; input
// is preserved; a working sandbox/undo path exists before any blocking.
// No network, no analytics, no clock, no copied primitive body.

import { blamelessError, recoveryGuarantee } from '../../../engine/js/index.js';
import { blamelessErrorControl } from '../../../engine/js/primitives/blameless-error.js';
import { recoveryGuaranteeControl } from '../../../engine/js/primitives/recovery-guarantee.js';
import { STAMP } from '../../../engine/js/runtime.js';

export const PATTERN_ID = 'p4-blameless-error-recovery';
export const CONTROL_ARM = 'person-blame';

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

export function detectBad(message, recovery) {
  const reasons = [];
  if (!message || !recovery) return { bad: true, reasons: ['missing-result'] };
  if (message.personBlame === true || recovery.personBlame === true) reasons.push('person-blame');
  if (message.attribution !== 'condition' || recovery.attribution !== 'condition') {
    reasons.push('wrong-attribution');
  }
  if (message.inputPreserved === undefined && recovery.inputLost === true) reasons.push('input-lost');
  if (recovery.blocking === true ||
      (Array.isArray(recovery.beforeBlock) && recovery.beforeBlock.length === 0)) {
    reasons.push('blocking-before-undo');
  }
  if (recovery.workingActionCount === 0) reasons.push('no-working-action');
  return { bad: reasons.length > 0, reasons: [...new Set(reasons)] };
}

// --- mount -----------------------------------------------------------------

export function mount({
  root, condition, nextAction, input, actions = [], recurring = false,
  control = false, onAction
} = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;

  const message = useControl
    ? blamelessErrorControl({ condition, nextAction, input })
    : blamelessError({ condition, nextAction, input });
  const recovery = useControl
    ? recoveryGuaranteeControl({ condition, input, actions, recurring })
    : recoveryGuarantee({ condition, input, actions, recurring });
  const detection = detectBad(message, recovery);

  const wrap = make(doc, 'section', {
    class: 'hux-pattern hux-pattern-p4',
    role: 'alert', 'aria-live': 'assertive',
    'data-control': String(useControl),
    'data-bad': String(detection.bad),
    'data-person-blame': String(message.personBlame === true || recovery.personBlame === true)
  });
  wrap.appendChild(make(doc, 'p', {
    class: 'hux-message'
  }, `${String(message.message || '')} — ${STAMP}`));

  if (message.nextAction) {
    const action = make(doc, 'button', {
      type: 'button', class: 'hux-next-action'
    }, String(message.nextAction));
    wrap.appendChild(action);
  }

  const field = make(doc, 'label', { class: 'hux-input-label' }, 'Your input (preserved)');
  const preserved = make(doc, 'textarea', {
    class: 'hux-preserved-input', 'data-preserved': 'true'
  });
  preserved.value = message.inputPreserved === undefined || message.inputPreserved === null
    ? '' : String(message.inputPreserved);
  field.appendChild(preserved);
  wrap.appendChild(field);

  // Buttons are wired to the recovery primitive's own run() functions.
  const paths = make(doc, 'div', { class: 'hux-recovery-paths' });
  for (const candidate of recovery.workingActions || []) {
    const button = make(doc, 'button', {
      type: 'button', class: 'hux-recovery-action', 'data-action-id': String(candidate.id)
    }, String(candidate.label));
    if (typeof candidate.run === 'function') {
      button.addEventListener('click', () => {
        const decision = candidate.run();
        if (typeof onAction === 'function') onAction(decision);
      });
    }
    paths.appendChild(button);
  }
  wrap.appendChild(paths);
  wrap.appendChild(make(doc, 'p', { class: 'hux-stamp' }, STAMP));
  attach(root, wrap);

  return {
    result: { message, recovery, stamp: STAMP },
    element: wrap,
    control: useControl,
    bad: detection.bad,
    reasons: detection.reasons,
    stamp: STAMP,
    isBad() { return detectBad(message, recovery); }
  };
}
