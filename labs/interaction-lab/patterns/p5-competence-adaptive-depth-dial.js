// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-M-04-20261129
// Pattern P5 — competence-adaptive depth dial. Composition of existing
// primitives, not a new primitive. Depth fades on demonstrated success; the
// dial stays user-controlled; labels are concrete and one action is salient.
// No network, no analytics, no clock, no copied primitive body.

import { adaptiveDepth, informationScent } from '../../../engine/js/index.js';
import { adaptiveDepthControl } from '../../../engine/js/primitives/adaptive-depth.js';
import { STAMP } from '../../../engine/js/runtime.js';

export const PATTERN_ID = 'p5-competence-adaptive-depth-dial';
export const CONTROL_ARM = 'fixed-depth-no-fade';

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

export function detectBad(depth, demonstrated) {
  const reasons = [];
  if (!depth) return { bad: true, reasons: ['missing-depth-result'] };
  if (depth.userControlledDial !== true) reasons.push('dial-not-user-controlled');
  if (demonstrated === true && depth.fade !== 1) reasons.push('no-fade-on-demonstrated-success');
  if (depth.settings && depth.settings.motion === 'forced') reasons.push('forced-settings');
  if (!depth.settings || depth.settings.persistent !== true) reasons.push('settings-not-persistent');
  return { bad: reasons.length > 0, reasons: [...new Set(reasons)] };
}

// --- mount -----------------------------------------------------------------

export function mount({
  root, demonstrated = false, level = 1, control = false, onLevelChange
} = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;

  const compute = (nextLevel) => (useControl
    ? adaptiveDepthControl({ demonstrated, level: nextLevel })
    : adaptiveDepth({ demonstrated, level: nextLevel }));
  let depth = compute(level);
  const scent = informationScent({
    labels: [
      { text: 'Worked example', target: 'worked-example', preview: 'step-by-step solved case' },
      { text: 'Detail dial', target: 'detail-dial', preview: 'set annotation depth from zero to three' }
    ],
    targets: ['worked-example', 'detail-dial'],
    context: { primaryAction: 'Detail dial' }
  });

  const wrap = make(doc, 'section', {
    class: 'hux-pattern hux-pattern-p5',
    'data-control': String(useControl),
    'data-bad': String(detectBad(depth, demonstrated).bad),
    'data-depth': String(depth.depth),
    'data-fade': String(depth.fade)
  });

  const example = make(doc, 'div', {
    class: 'hux-worked-example',
    'data-worked-first': String(depth.workedExampleFirst === true)
  }, 'Worked example');
  wrap.appendChild(example);

  const annotations = make(doc, 'div', {
    class: `hux-annotations${depth.fade === 1 ? ' hux-faded' : ''}`,
    'data-fade': String(depth.fade),
    'aria-hidden': depth.fade === 1 ? 'true' : 'false'
  }, 'Annotations');
  const view = doc.defaultView;
  const reduced = !!(view && typeof view.matchMedia === 'function' &&
    view.matchMedia('(prefers-reduced-motion: reduce)').matches);
  if (reduced === false && annotations.style && typeof annotations.style === 'object') {
    annotations.style.transition = 'opacity 200ms ease';
    annotations.style.opacity = depth.fade === 1 ? '0' : '1';
  }
  wrap.appendChild(annotations);

  // The dial is real: every change re-calls the primitive with a new level.
  const dial = make(doc, 'input', {
    type: 'range', min: '0', max: '3', step: '1',
    value: String(depth.dial), class: 'hux-depth-dial',
    'aria-label': 'Detail dial'
  });
  dial.addEventListener('change', () => {
    const next = Number(dial.value);
    depth = compute(Number.isFinite(next) ? next : 0);
    wrap.setAttribute('data-depth', String(depth.depth));
    wrap.setAttribute('data-fade', String(depth.fade));
    annotations.setAttribute('data-fade', String(depth.fade));
    annotations.setAttribute('aria-hidden', depth.fade === 1 ? 'true' : 'false');
    wrap.setAttribute('data-bad', String(detectBad(depth, demonstrated).bad));
    if (typeof onLevelChange === 'function') onLevelChange(depth);
  });
  wrap.appendChild(dial);
  wrap.appendChild(make(doc, 'p', { class: 'hux-stamp' }, STAMP));
  attach(root, wrap);

  return {
    // Getter so a dial change is observable through the returned handle.
    result: { get depth() { return depth; }, scent, stamp: STAMP },
    element: wrap,
    control: useControl,
    bad: detectBad(depth, demonstrated).bad,
    reasons: detectBad(depth, demonstrated).reasons,
    stamp: STAMP,
    isBad() { return detectBad(depth, demonstrated); }
  };
}
