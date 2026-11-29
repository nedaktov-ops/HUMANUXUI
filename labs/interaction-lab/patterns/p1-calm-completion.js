// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-M-04-20261129
// Pattern P1 — calm completion. A composition of existing primitives, not a new
// primitive and not a preregistration with a nicer name. No network, no clock,
// no analytics, no copied primitive body. Engine stamp imported from runtime.js.

import { verifiedCompletion, adaptiveDepth } from '../../../engine/js/index.js';
import { verifiedCompletionControl } from '../../../engine/js/primitives/verified-completion.js';
import { STAMP } from '../../../engine/js/runtime.js';

export const PATTERN_ID = 'p1-calm-completion';
export const CONTROL_ARM = 'optimistic-done';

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
    if (key === 'on') { el.addEventListener(value[0], value[1]); continue; }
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

export function detectBad(core, boundary) {
  const reasons = [];
  if (!core || typeof core !== 'object') return { bad: true, reasons: ['missing-core-result'] };
  if (core.optimistic === true) reasons.push('optimistic-done');
  if (core.done === true && core.verified !== true) reasons.push('done-before-verification');
  if (core.stop && core.stop.requires !== null && core.stop.requires !== undefined) {
    reasons.push('forced-next-step');
  }
  if (boundary && boundary.fade === 1 && core.verified !== true) reasons.push('premature-fade');
  return { bad: reasons.length > 0, reasons: [...new Set(reasons)] };
}

// --- mount -----------------------------------------------------------------

export function mount({ root, write, readBack, facts = [], control = false, onStop } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;

  // Delegate to the primitives; never reimplement their transitions.
  const core = useControl
    ? verifiedCompletionControl({ write })
    : verifiedCompletion({ write, readBack });
  const boundary = adaptiveDepth({ demonstrated: core.done === true });
  const detection = detectBad(core, boundary);

  const wrap = make(doc, 'section', {
    class: 'hux-pattern hux-pattern-p1',
    'data-control': String(useControl),
    'data-bad': String(detection.bad),
    'data-state': String(core.state || ''),
    'data-verified': String(core.verified === true)
  });
  wrap.appendChild(make(doc, 'p', {
    role: 'status', 'aria-live': 'polite', class: 'hux-state'
  }, `State: ${String(core.state || 'idle')} — ${STAMP}`));

  // At most three caller-supplied factual statements, textContent only.
  const list = make(doc, 'ul', { class: 'hux-facts' });
  const statements = Array.isArray(facts) ? facts.slice(0, 3) : [];
  for (const fact of statements) list.appendChild(make(doc, 'li', {}, String(fact)));
  wrap.appendChild(list);

  // A stop exists only behind verified completion. Its behaviour is the
  // primitive's own stop() — the pattern cannot invent a forced next step.
  if (core.done === true && typeof core.stop === 'function') {
    const stopButton = make(doc, 'button', { type: 'button', class: 'hux-stop' }, 'Stop');
    stopButton.addEventListener('click', () => {
      const decision = core.stop();
      if (typeof onStop === 'function') onStop(decision);
    });
    wrap.appendChild(stopButton);
  }

  wrap.appendChild(make(doc, 'p', { class: 'hux-stamp' }, STAMP));
  attach(root, wrap);

  const handle = {
    result: { core, boundary, stamp: STAMP },
    element: wrap,
    control: useControl,
    bad: detection.bad,
    reasons: detection.reasons,
    stamp: STAMP,
    isBad() { return detectBad(core, boundary); }
  };
  return handle;
}
