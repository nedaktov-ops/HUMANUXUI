// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-M-04-20261129
// Pattern P3 — consent symmetry. Composition of existing primitives, not a new
// primitive. Equal weight for accept/reject/withdraw, one click either way,
// and a real injected local effect on withdrawal. No network, no analytics,
// no clock, no copied primitive body.

import { symmetricConsent, consentEffect } from '../../../engine/js/index.js';
import { symmetricConsentControl } from '../../../engine/js/primitives/symmetric-consent.js';
import { consentEffectControl } from '../../../engine/js/primitives/consent-effect.js';
import { STAMP } from '../../../engine/js/runtime.js';

export const PATTERN_ID = 'p3-consent-symmetry';
export const CONTROL_ARM = 'asymmetric-consent';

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

export function detectBad(symmetry, effect) {
  const reasons = [];
  const effects = (symmetry && symmetry.effects) || {};
  for (const key of Object.keys(effects)) {
    const e = effects[key] || {};
    if (e.defaultChecked === true) reasons.push('default-checked');
    if (e.classWeight !== 'equal') reasons.push('asymmetric-weight');
    if (!e.oneClick || e.oneClick.accept !== true || e.oneClick.reject !== true) {
      reasons.push('reject-not-one-click');
    }
    if (!e.withdrawal || e.withdrawal.samePlace !== true) reasons.push('withdrawal-not-same-place');
    if (!e.withdrawal || e.withdrawal.immediateLocalEffect !== true) {
      reasons.push('withdrawal-not-immediate');
    }
  }
  if (!effect || !effect.export) {
    reasons.push('missing-effect-record');
  } else {
    const record = effect.export.withdrawal || {};
    if (record.requested === true && record.effective !== true) {
      reasons.push('withdrawal-ineffective');
    }
  }
  return { bad: reasons.length > 0, reasons: [...new Set(reasons)] };
}

// --- mount -----------------------------------------------------------------

export function mount({
  root, purposes = [], namespace = 'hux-consent', adapters = {}, decisions: initial,
  control = false, onDecision, onWithdraw
} = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const list = Array.isArray(purposes) ? purposes.slice() : [];
  const keys = list
    .map((p) => (typeof p === 'string' ? p : p && p.id))
    .filter((k) => k !== undefined && k !== null);
  const decisions = Object.assign(Object.create(null), initial || {});

  const compute = () => {
    const symmetry = useControl
      ? symmetricConsentControl({ purposes: list, decisions })
      : symmetricConsent({ purposes: list, decisions });
    const effect = useControl
      ? consentEffectControl({ namespace, purposes: list, decisions, adapters })
      : consentEffect({ namespace, purposes: list, decisions, adapters });
    return { symmetry, effect };
  };

  let current = compute();
  const firstEffect = keys.length ? current.symmetry.effects[keys[0]] : null;
  const wrap = make(doc, 'section', {
    class: 'hux-pattern hux-pattern-p3',
    'data-control': String(useControl),
    'data-bad': String(detectBad(current.symmetry, current.effect).bad)
  });

  const fieldset = make(doc, 'fieldset', { class: 'hux-fieldset' });
  fieldset.appendChild(make(doc, 'legend', {}, 'Optional purposes'));
  fieldset.setAttribute('data-value-first', String(
    firstEffect ? firstEffect.valueDeliveredBeforeAsk === true : true
  ));
  fieldset.setAttribute('data-withdrawal-immediate', String(
    firstEffect ? firstEffect.withdrawal.immediateLocalEffect === true : true
  ));

  const boxes = Object.create(null);
  for (const key of keys) {
    const e = current.symmetry.effects[key] || {};
    const box = make(doc, 'input', {
      type: 'checkbox', value: String(key), 'data-purpose': String(key),
      'data-weight': String(e.classWeight), checked: e.defaultChecked === true
    });
    boxes[key] = box;
    const label = make(doc, 'label', {}, String(key));
    label.appendChild(box);
    fieldset.appendChild(label);
  }

  const weight = firstEffect ? String(firstEffect.classWeight) : 'equal';
  const actions = make(doc, 'div', { class: 'hux-decisions' });
  const accept = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-decision': 'accept', 'data-weight': weight
  }, 'Accept');
  const reject = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-decision': 'reject', 'data-weight': weight
  }, 'Reject');
  const withdraw = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-decision': 'withdraw', 'data-weight': weight,
    'data-same-place': String(firstEffect ? firstEffect.withdrawal.samePlace === true : true)
  }, 'Withdraw');
  actions.appendChild(accept);
  actions.appendChild(reject);
  actions.appendChild(withdraw);
  fieldset.appendChild(actions);

  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' }, '');
  fieldset.appendChild(status);
  fieldset.appendChild(make(doc, 'p', { class: 'hux-stamp' }, STAMP));
  wrap.appendChild(fieldset);
  attach(root, wrap);

  function refresh(decision) {
    current = compute();
    const detection = detectBad(current.symmetry, current.effect);
    wrap.setAttribute('data-bad', String(detection.bad));
    status.textContent = `Granted: ${current.symmetry.granted.join(', ') || 'none'} — ${STAMP}`;
    for (const key of keys) {
      const e = current.symmetry.effects[key] || {};
      boxes[key].checked = current.symmetry.granted.includes(key);
      boxes[key].setAttribute('data-weight', String(e.classWeight));
    }
    if (decision === 'withdraw' && typeof onWithdraw === 'function') onWithdraw(current.effect);
    if (decision !== 'mount' && typeof onDecision === 'function') {
      onDecision({ decision, decisions, result: current });
    }
  }

  for (const key of keys) {
    boxes[key].addEventListener('change', () => {
      decisions[key] = boxes[key].checked === true;
      refresh('toggle');
    });
  }
  accept.addEventListener('click', () => {
    for (const key of keys) decisions[key] = true;
    refresh('accept');
  });
  reject.addEventListener('click', () => {
    for (const key of keys) decisions[key] = false;
    refresh('reject');
  });
  withdraw.addEventListener('click', () => {
    for (const key of keys) decisions[key] = false;
    refresh('withdraw');
  });
  refresh('mount');

  return {
    result: { symmetry: current.symmetry, effect: current.effect, stamp: STAMP },
    element: wrap,
    control: useControl,
    bad: detectBad(current.symmetry, current.effect).bad,
    reasons: detectBad(current.symmetry, current.effect).reasons,
    stamp: STAMP,
    isBad() { return detectBad(current.symmetry, current.effect); }
  };
}
