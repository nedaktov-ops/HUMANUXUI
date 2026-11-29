// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// DOM adapters: bind the seventeen pure primitives to real elements.
//
// Rules enforced here:
//  - No DOM access at import. No module-scope `document`/`window`; every DOM
//    touch happens inside a function, via the supplied root's ownerDocument.
//  - Primitive logic is NEVER reimplemented. The seventeen default arms are
//    imported from ../index.js; the seventeen Control arms are imported from
//    their primitive files (the barrel deliberately exposes names only). A
//    Control arm is invoked only when the caller passes `control: true`.
//  - I/O is limited to caller-supplied adapters (write/readBack/report/
//    onDone/onDecision/input). No external URL, analytics, network, storage
//    or clock. Semantic HTML, ARIA live regions, keyboard-operable controls
//    and prefers-reduced-motion are honoured.
//  - Every emitted user-visible state carries the primitive's fixed stamp:
//    NOT PROVEN — advisory, not a validated outcome.

import {
  verifiedCompletion,
  honestProgress,
  symmetricConsent,
  blamelessError,
  adaptiveDepth,
  protectedAttention,
  soundBudget,
  waitQuality,
  recoveryGuarantee,
  informationScent,
  localeReadiness,
  mergeableState,
  consentEffect,
  consentGate,
  dntSignal,
  encodeDelta,
  trustedPairing,
  oneJob
} from '../index.js';

import { verifiedCompletionControl } from '../primitives/verified-completion.js';
import { honestProgressControl } from '../primitives/honest-progress.js';
import { symmetricConsentControl } from '../primitives/symmetric-consent.js';
import { blamelessErrorControl } from '../primitives/blameless-error.js';
import { adaptiveDepthControl } from '../primitives/adaptive-depth.js';
import { protectedAttentionControl } from '../primitives/protected-attention.js';
import { soundBudgetControl } from '../primitives/sound-budget.js';
import { waitQualityControl } from '../primitives/wait-quality.js';
import { recoveryGuaranteeControl } from '../primitives/recovery-guarantee.js';
import { informationScentControl } from '../primitives/information-scent.js';
import { localeReadinessControl } from '../primitives/locale-readiness.js';
import { mergeableStateControl } from '../primitives/mergeable-state.js';
import { consentEffectControl } from '../primitives/consent-effect.js';
// RE-I7 (2026-11-29): four isolated negative arms plus the delta decoder
// companion. The barrel exposes one default arm per primitive only; the
// companion and all Control arms stay in their primitive files.
import { consentGateControl } from '../primitives/consent-gate.js';
import { dntSignalControl } from '../primitives/dnt-signal.js';
import {
  decodeDelta,
  deltaEncodingControl
} from '../primitives/delta-encoding.js';
import { trustedPairingControl } from '../primitives/trusted-pairing.js';

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

// --- DOM helpers (all invoked at call time, never at import) ----------------

function requireDoc(root) {
  const d = root && root.ownerDocument;
  if (d && typeof d.createElement === 'function') return d;
  if (typeof document !== 'undefined' && document && typeof document.createElement === 'function') {
    return document;
  }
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

// Prefer the stamp supplied by the primitive itself; keep the fixed literal
// only as a safety net, never as a substitute for the primitive's decision.
function stampOf(result) {
  return result && typeof result.stamp === 'string' && result.stamp.length > 0
    ? result.stamp
    : STAMP;
}

function stampLine(doc, result) {
  return make(doc, 'p', { class: 'hux-stamp' }, stampOf(result));
}

function shell(doc, name, useControl) {
  return make(doc, 'section', {
    class: `hux hux-${name}`,
    'data-control': useControl ? 'true' : 'false'
  });
}

function attach(root, element) {
  if (typeof root.replaceChildren === 'function') root.replaceChildren();
  else if ('textContent' in root) root.textContent = '';
  root.appendChild(element);
}

function prefersReducedMotion(doc) {
  const view = doc && doc.defaultView;
  if (!view || typeof view.matchMedia !== 'function') return false;
  try {
    const mq = view.matchMedia('(prefers-reduced-motion: reduce)');
    return !!(mq && mq.matches);
  } catch {
    return false;
  }
}

// Motion is decorative only: record the OS preference and apply a transition
// only when the user has not asked for reduced motion.
function motionFor(doc, wrap, node) {
  const reduced = prefersReducedMotion(doc);
  wrap.setAttribute('data-reduced-motion', String(reduced));
  if (reduced === false && node && node.style && typeof node.style === 'object') {
    node.style.transition = 'opacity 200ms ease';
  }
  return reduced;
}

// --- Mount functions --------------------------------------------------------

export function mountVerifiedCompletion({ root, write, readBack, onDone, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? verifiedCompletionControl({ write })
    : verifiedCompletion({ write, readBack });

  const wrap = shell(doc, 'verified-completion', useControl);
  wrap.setAttribute('data-state', String(result.state || ''));
  wrap.setAttribute('data-verified', String(result.verified === true));
  wrap.setAttribute('data-optimistic', String(result.optimistic === true));

  const region = make(doc, 'p', {
    role: 'status',
    'aria-live': 'polite',
    class: 'hux-state'
  }, `State: ${String(result.state || 'idle')} — ${stampOf(result)}`);
  wrap.appendChild(region);
  wrap.appendChild(stampLine(doc, result));

  const stop = make(doc, 'button', { type: 'button', class: 'hux-stop' }, 'Stop');
  stop.addEventListener('click', () => {
    if (typeof result.stop === 'function') result.stop();
  });
  wrap.appendChild(stop);

  attach(root, wrap);

  // "Done" is surfaced and reported only when the primitive verified it.
  if (result.done === true && typeof onDone === 'function') onDone(result);
  return { result, element: wrap };
}

export function mountHonestProgress({ root, units, report, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const completed = typeof report === 'function' ? report() : undefined;
  const result = useControl
    ? honestProgressControl({ elapsedMs: Number(completed) || 0, durationMs: units })
    : honestProgress({ units, completed });

  const wrap = shell(doc, 'honest-progress', useControl);
  wrap.setAttribute('data-timer-driven', String(result.timerDriven === true));

  const bar = make(doc, 'progress', {
    class: 'hux-progress',
    max: String(result.max),
    value: String(result.value),
    'aria-valuemin': '0',
    'aria-valuemax': String(result.max),
    'aria-valuenow': String(result.value)
  });
  wrap.appendChild(bar);

  // The label (including the stamp) is produced by the primitive, never here.
  const label = make(doc, 'p', {
    role: 'status',
    'aria-live': 'polite',
    class: 'hux-state'
  }, String(result.label));
  wrap.appendChild(label);
  wrap.appendChild(stampLine(doc, result));

  attach(root, wrap);
  return { result, element: wrap };
}

export function mountSymmetricConsent({ root, purposes = [], onDecision, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const list = Array.isArray(purposes) ? purposes : [];
  const keys = list
    .map((p) => (typeof p === 'string' ? p : p && p.id))
    .filter((k) => k !== undefined && k !== null);
  const decisions = Object.create(null);
  const compute = () => (useControl
    ? symmetricConsentControl({ purposes: list, decisions })
    : symmetricConsent({ purposes: list, decisions }));

  let result = compute();
  const wrap = shell(doc, 'symmetric-consent', useControl);
  const fieldset = make(doc, 'fieldset', { class: 'hux-fieldset' });
  fieldset.appendChild(make(doc, 'legend', {}, 'Optional purposes'));

  const firstEffect = keys.length ? result.effects[keys[0]] : null;
  fieldset.setAttribute('data-value-first', String(firstEffect ? firstEffect.valueDeliveredBeforeAsk === true : true));
  fieldset.setAttribute('data-withdrawal-immediate', String(firstEffect ? firstEffect.withdrawal.immediateLocalEffect === true : true));

  const purposeBox = make(doc, 'div', { class: 'hux-purposes' });
  const boxes = Object.create(null);
  for (const key of keys) {
    const effect = result.effects[key];
    const input = make(doc, 'input', {
      type: 'checkbox',
      value: String(key),
      'data-purpose': String(key),
      'data-weight': String(effect && effect.classWeight),
      checked: effect ? effect.defaultChecked === true : false
    });
    boxes[key] = input;
    const label = make(doc, 'label', {}, String(key));
    label.appendChild(input);
    purposeBox.appendChild(label);
  }
  fieldset.appendChild(purposeBox);

  const actions = make(doc, 'div', { class: 'hux-decisions' });
  const weight = firstEffect ? String(firstEffect.classWeight) : 'equal';
  const accept = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-decision': 'accept', 'data-weight': weight
  }, 'Accept');
  const reject = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-decision': 'reject', 'data-weight': weight
  }, 'Reject');
  const withdraw = make(doc, 'button', {
    type: 'button',
    class: 'hux-decision',
    'data-decision': 'withdraw',
    'data-same-place': String(firstEffect ? firstEffect.withdrawal.samePlace === true : true)
  }, 'Withdraw');
  actions.appendChild(accept);
  actions.appendChild(reject);
  actions.appendChild(withdraw);
  fieldset.appendChild(actions);

  const status = make(doc, 'p', {
    role: 'status',
    'aria-live': 'polite',
    class: 'hux-state'
  }, `Granted: ${result.granted.join(', ') || 'none'} — ${stampOf(result)}`);
  fieldset.appendChild(status);
  fieldset.appendChild(stampLine(doc, result));
  wrap.appendChild(fieldset);
  attach(root, wrap);

  function refresh(decision) {
    result = compute();
    status.textContent = `Granted: ${result.granted.join(', ') || 'none'} — ${stampOf(result)}`;
    for (const key of keys) {
      boxes[key].checked = result.granted.includes(key);
      boxes[key].setAttribute('data-weight', String(result.effects[key].classWeight));
    }
    if (typeof onDecision === 'function') onDecision({ decision, decisions, result });
  }

  for (const key of keys) {
    boxes[key].addEventListener('change', () => {
      decisions[key] = boxes[key].checked === true;
      refresh('toggle');
    });
  }
  accept.addEventListener('click', () => { for (const k of keys) decisions[k] = true; refresh('accept'); });
  reject.addEventListener('click', () => { for (const k of keys) decisions[k] = false; refresh('reject'); });
  withdraw.addEventListener('click', () => { for (const k of keys) decisions[k] = false; refresh('withdraw'); });

  return { result, element: wrap };
}

export function mountBlamelessError({ root, condition, nextAction, input, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? blamelessErrorControl({ condition, nextAction, input })
    : blamelessError({ condition, nextAction, input });

  const wrap = shell(doc, 'blameless-error', useControl);
  wrap.setAttribute('role', 'alert');
  wrap.setAttribute('aria-live', 'assertive');
  wrap.setAttribute('data-person-blame', String(result.personBlame === true));

  const message = make(doc, 'p', { class: 'hux-message' }, `${result.message} — ${stampOf(result)}`);
  wrap.appendChild(message);

  if (result.nextAction) {
    wrap.appendChild(make(doc, 'button', {
      type: 'button', class: 'hux-next-action'
    }, String(result.nextAction)));
  }

  const field = make(doc, 'label', { class: 'hux-input-label' }, 'Your input (preserved)');
  const preserved = make(doc, 'textarea', {
    class: 'hux-preserved-input',
    'data-preserved': 'true'
  });
  preserved.value = result.inputPreserved === undefined || result.inputPreserved === null
    ? ''
    : String(result.inputPreserved);
  field.appendChild(preserved);
  wrap.appendChild(field);
  wrap.appendChild(stampLine(doc, result));

  attach(root, wrap);
  return { result, element: wrap };
}

export function mountAdaptiveDepth({ root, demonstrated, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? adaptiveDepthControl({ demonstrated })
    : adaptiveDepth({ demonstrated });

  const wrap = shell(doc, 'adaptive-depth', useControl);
  wrap.setAttribute('data-depth', String(result.depth));
  wrap.setAttribute('data-fade', String(result.fade));
  wrap.setAttribute('data-motion', String(result.settings.motion));

  const reduced = prefersReducedMotion(doc);
  wrap.setAttribute('data-reduced-motion', String(reduced));

  wrap.appendChild(make(doc, 'div', {
    class: 'hux-worked-example',
    'data-worked-first': String(result.workedExampleFirst === true)
  }, 'Worked example'));

  const annotations = make(doc, 'div', {
    class: `hux-annotations${result.fade === 1 ? ' hux-faded' : ''}`,
    'data-fade': String(result.fade),
    'aria-hidden': result.fade === 1 ? 'true' : 'false'
  }, 'Annotations');
  // Motion is decorative only: keep the OS preference and never animate when
  // the user asked for reduced motion.
  if (reduced === false && annotations.style && typeof annotations.style === 'object') {
    annotations.style.transition = 'opacity 200ms ease';
    annotations.style.opacity = result.fade === 1 ? '0' : '1';
  }
  wrap.appendChild(annotations);
  wrap.appendChild(stampLine(doc, result));

  attach(root, wrap);
  return { result, element: wrap };
}

export function mountProtectedAttention({ root, events, boundaries, rules, urgent, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? protectedAttentionControl({ events, boundaries, rules, urgent })
    : protectedAttention({ events, boundaries, rules, urgent });

  const wrap = shell(doc, 'protected-attention', useControl);
  wrap.setAttribute('data-manipulation', String(result.manipulation === true));
  wrap.setAttribute('data-no-silent-nudges', String(result.noSilentNudges === true));
  wrap.setAttribute('data-boundary-policy', String(result.boundaryPolicy || 'none'));

  const schedule = make(doc, 'ul', { class: 'hux-schedule', role: 'list' });
  for (const action of result.schedule) {
    const id = action.id === undefined || action.id === null ? 'event' : String(action.id);
    schedule.appendChild(make(doc, 'li', {
      class: 'hux-event',
      'data-action': String(action.action),
      'data-silent': String(action.silent === true),
      'data-urgent': String(action.urgent === true)
    }, `${id}: ${String(action.reason || action.action)} — ${stampOf(result)}`));
  }
  wrap.appendChild(schedule);

  wrap.appendChild(make(doc, 'p', {
    role: 'status',
    'aria-live': 'polite',
    class: 'hux-state'
  }, `Delivered ${result.counts.delivered}, deferred ${result.counts.deferred}, silent ${result.counts.silent} — ${stampOf(result)}`));

  const announce = make(doc, 'button', { type: 'button', class: 'hux-announce' }, 'Announce deferred');
  const deferred = make(doc, 'p', {
    role: 'status',
    'aria-live': 'polite',
    class: 'hux-deferred'
  }, `Nothing deferred — ${stampOf(result)}`);
  announce.addEventListener('click', () => {
    deferred.textContent = result.deferred.length
      ? `Deferred: ${result.deferred.map((a) => String(a.id)).join(', ')} — ${stampOf(result)}`
      : `Nothing deferred — ${stampOf(result)}`;
  });
  wrap.appendChild(announce);
  wrap.appendChild(deferred);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, schedule);

  attach(root, wrap);
  return { result, element: wrap };
}

export function mountSoundBudget({ root, signals, budget, now, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? soundBudgetControl({ signals, budget, now })
    : soundBudget({ signals, budget, now });

  const wrap = shell(doc, 'sound-budget', useControl);
  wrap.setAttribute('data-manipulation', String(result.manipulation === true));
  wrap.setAttribute('data-quiet-everything', String(result.quietEverything === true));
  wrap.setAttribute('data-visual-sync', String(result.visualSync === true));
  wrap.setAttribute('data-max-concurrent', String(result.maxConcurrent));

  const schedule = make(doc, 'ul', { class: 'hux-schedule', role: 'list' });
  for (const action of result.schedule) {
    const id = action.id === undefined || action.id === null ? 'signal' : String(action.id);
    schedule.appendChild(make(doc, 'li', {
      class: 'hux-signal',
      'data-action': String(action.action),
      'data-channel': String(action.channel),
      'data-silent': String(action.silent === true)
    }, `${id}: ${String(action.reason)} — ${stampOf(result)}`));
  }
  wrap.appendChild(schedule);

  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `${result.counts.audible} audible, ${result.counts.silent} silent, ${result.counts.deferred} deferred — ${stampOf(result)}`);
  wrap.appendChild(status);

  const quiet = make(doc, 'button', { type: 'button', class: 'hux-quiet' }, 'Quiet everything');
  quiet.addEventListener('click', () => {
    // Advisory user control: re-run the DEFAULT primitive with the quiet cap,
    // never the manipulative Control arm.
    const quietResult = soundBudget({
      signals,
      budget: { ...(budget && typeof budget === 'object' ? budget : {}), quietEverything: true },
      now
    });
    status.textContent = `Quiet everything: ${quietResult.counts.audible} audible, ${quietResult.counts.silent} silent — ${stampOf(quietResult)}`;
  });
  wrap.appendChild(quiet);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, schedule);

  attach(root, wrap);
  return { result, element: wrap };
}

export function mountWaitQuality({ root, start, end, usefulWork, ratingCollected, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? waitQualityControl({ start, end, usefulWork, ratingCollected })
    : waitQuality({ start, end, usefulWork, ratingCollected });

  const wrap = shell(doc, 'wait-quality', useControl);
  wrap.setAttribute('data-completed', String(result.objective.completed === true));
  wrap.setAttribute('data-fake-progress', String(result.fakeProgress === true));
  wrap.setAttribute('data-early-rating', String(result.retrospective.earlyRating === true));

  const latency = result.objective.latencyMs === null
    ? 'not measured'
    : `${result.objective.latencyMs} ms`;
  const objective = make(doc, 'p', { class: 'hux-objective' },
    `Latency ${latency} from ${result.objective.measuredFrom} — ${stampOf(result)}`);
  wrap.appendChild(objective);
  wrap.appendChild(make(doc, 'p', { class: 'hux-retrospective' },
    `${result.retrospective.note} — ${stampOf(result)}`));

  const ask = make(doc, 'button', { type: 'button', class: 'hux-ask-rating' }, 'Ask for a rating');
  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `Rating is a separate retrospective measure — ${stampOf(result)}`);
  ask.addEventListener('click', () => {
    const outcome = typeof result.ratingPrompt.ask === 'function'
      ? result.ratingPrompt.ask()
      : { asked: false, allowed: false, reason: 'no rating prompt' };
    const detail = outcome.reason || (outcome.allowed ? 'after completion' : 'wait not complete');
    status.textContent = `${outcome.asked === true ? 'Rating asked' : 'Rating not asked'}: ${detail} — ${stampOf(result)}`;
  });
  wrap.appendChild(ask);
  wrap.appendChild(status);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, objective);

  attach(root, wrap);
  return { result, element: wrap };
}

export function mountRecoveryGuarantee({ root, condition, input, actions, recurring, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? recoveryGuaranteeControl({ condition, input, actions, recurring })
    : recoveryGuarantee({ condition, input, actions, recurring });

  const wrap = shell(doc, 'recovery-guarantee', useControl);
  wrap.setAttribute('data-person-blame', String(result.personBlame === true));
  wrap.setAttribute('data-input-lost', String(result.inputLost === true));
  wrap.setAttribute('data-blocking', String(result.blocking === true));
  wrap.setAttribute('data-escalation-required', String(result.escalation.required === true));

  wrap.appendChild(make(doc, 'p', { class: 'hux-message', role: 'status', 'aria-live': 'polite' },
    `${result.message} — ${stampOf(result)}`));

  const field = make(doc, 'label', { class: 'hux-input-label' }, 'Your input (preserved)');
  const preserved = make(doc, 'textarea', {
    class: 'hux-preserved-input',
    'data-preserved': 'true'
  });
  preserved.value = result.inputPreserved === undefined || result.inputPreserved === null
    ? ''
    : String(result.inputPreserved);
  field.appendChild(preserved);
  wrap.appendChild(field);

  const actionsBox = make(doc, 'div', { class: 'hux-actions' });
  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `${result.workingActionCount} working actions — ${stampOf(result)}`);
  for (const action of result.workingActions) {
    const button = make(doc, 'button', {
      type: 'button',
      class: 'hux-action',
      'data-action-id': String(action.id)
    }, String(action.label));
    button.addEventListener('click', () => {
      const outcome = typeof action.run === 'function' ? action.run() : null;
      status.textContent = `${action.label}: ${outcome ? 'done' : 'requested'} — ${stampOf(result)}`;
    });
    actionsBox.appendChild(button);
  }
  wrap.appendChild(actionsBox);
  wrap.appendChild(status);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, actionsBox);

  attach(root, wrap);
  return { result, element: wrap };
}

export function mountInformationScent({ root, labels, targets, context, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? informationScentControl({ labels, targets, context })
    : informationScent({ labels, targets, context });

  const wrap = shell(doc, 'information-scent', useControl);
  wrap.setAttribute('data-pass', String(result.pass === true));
  wrap.setAttribute('data-vague-labels', String(result.counts.vagueLabels));
  wrap.setAttribute('data-missing-previews', String(result.counts.missingPreviews));
  wrap.setAttribute('data-multiple-salient', String(result.counts.multipleSalient === true));

  const flags = make(doc, 'ul', { class: 'hux-flags', role: 'list' });
  for (const flag of result.flags) {
    flags.appendChild(make(doc, 'li', { class: 'hux-flag', 'data-code': String(flag.code) },
      String(flag.message)));
  }
  wrap.appendChild(flags);

  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `${result.pass === true ? 'Scent checks clean' : `${result.flags.length} scent advisory flags`} — ${stampOf(result)}`);
  const recheck = make(doc, 'button', { type: 'button', class: 'hux-recheck' }, 'Recheck');
  recheck.addEventListener('click', () => {
    const fresh = informationScent({ labels, targets, context });
    status.textContent = `${fresh.pass === true ? 'Scent checks clean' : `${fresh.flags.length} scent advisory flags`} — ${stampOf(fresh)}`;
  });
  wrap.appendChild(recheck);
  wrap.appendChild(status);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, flags);

  attach(root, wrap);
  return { result, element: wrap };
}

export function mountLocaleReadiness({ root, css, markup, strings, locale, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? localeReadinessControl({ css, markup, strings, locale })
    : localeReadiness({ css, markup, strings, locale });

  const wrap = shell(doc, 'locale-readiness', useControl);
  wrap.setAttribute('data-pass', String(result.pass === true));
  for (const [key, value] of Object.entries(result.checks)) {
    wrap.setAttribute(`data-check-${key}`, String(value === true));
  }

  const checks = make(doc, 'ul', { class: 'hux-checks', role: 'list' });
  for (const flag of result.flags) {
    checks.appendChild(make(doc, 'li', { class: 'hux-flag', 'data-code': String(flag.code) },
      String(flag.message)));
  }
  wrap.appendChild(checks);

  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `${result.pass === true ? 'Locale checks clean' : `${result.flags.length} locale advisory flags`} — ${stampOf(result)}`);
  const recheck = make(doc, 'button', { type: 'button', class: 'hux-recheck' }, 'Recheck');
  recheck.addEventListener('click', () => {
    const fresh = localeReadiness({ css, markup, strings, locale });
    status.textContent = `${fresh.pass === true ? 'Locale checks clean' : `${fresh.flags.length} locale advisory flags`} — ${stampOf(fresh)}`;
  });
  wrap.appendChild(recheck);
  wrap.appendChild(status);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, checks);

  attach(root, wrap);
  return { result, element: wrap };
}

// --- X-7 integration mounts (2026-11-29) ------------------------------------
// These two mounts are thin declarative views over primitives built by X-2 and
// X-3. They import the primitive bodies; they never reimplement merge or
// withdrawal logic. The isolated Control arms are reachable only with
// control:true and are never used by the advisory "Replay"/button handlers.

export function mountMergeableState({ root, base, updates, clock, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const result = useControl
    ? mergeableStateControl({ base, updates })
    : mergeableState({ base, updates, clock });

  const wrap = shell(doc, 'mergeable-state', useControl);
  wrap.setAttribute('data-applied', String(result.applied));
  wrap.setAttribute('data-conflicts', String(result.conflicts.length));
  wrap.setAttribute('data-order-dependent', String(result.order_dependent === true));

  const show = (value) => {
    try {
      return JSON.stringify(value) === undefined ? 'undefined' : JSON.stringify(value);
    } catch {
      return '[unserialisable]';
    }
  };

  const list = make(doc, 'ul', { class: 'hux-merged', role: 'list' });
  for (const key of Object.keys(result.state).sort()) {
    list.appendChild(make(doc, 'li', {
      class: 'hux-key',
      'data-key': String(key),
      'data-value': show(result.state[key])
    }, `${key}: ${show(result.state[key])} — ${stampOf(result)}`));
  }
  wrap.appendChild(list);

  const conflicts = make(doc, 'ul', { class: 'hux-conflicts', role: 'list' });
  for (const conflict of result.conflicts) {
    conflicts.appendChild(make(doc, 'li', {
      class: 'hux-conflict',
      'data-key': String(conflict.key),
      'data-reason': String(conflict.reason)
    }, `${conflict.key}: ${conflict.reason} — ${stampOf(result)}`));
  }
  wrap.appendChild(conflicts);

  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `${result.applied} applied write(s), ${result.conflicts.length} reported conflict(s) — ${stampOf(result)}`);
  const replay = make(doc, 'button', { type: 'button', class: 'hux-replay' }, 'Replay merge');
  replay.addEventListener('click', () => {
    // Advisory replay always uses the DEFAULT deterministic arm: a user
    // action must never switch silently into the order-dependent Control.
    const fresh = mergeableState({ base, updates });
    status.textContent = `${fresh.applied} applied write(s), ${fresh.conflicts.length} reported conflict(s) — ${stampOf(fresh)}`;
  });
  wrap.appendChild(replay);
  wrap.appendChild(status);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, list);

  attach(root, wrap);
  return { result, element: wrap };
}

export function mountConsentEffect({
  root, namespace, purposes = [], decisions, adapters, onWithdraw, control = false
} = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const list = Array.isArray(purposes) ? purposes : [];
  const keys = list
    .map((p) => (typeof p === 'string' ? p : p && p.id))
    .filter((k) => k !== undefined && k !== null)
    .sort();
  const values = decisions !== null && typeof decisions === 'object' && !Array.isArray(decisions)
    ? { ...decisions }
    : {};
  const compute = () => (useControl
    ? consentEffectControl({ namespace, purposes: list, decisions: values })
    : consentEffect({ namespace, purposes: list, decisions: values, adapters }));

  let result = compute();
  const wrap = shell(doc, 'consent-effect', useControl);
  const firstEffect = keys.length ? result.effects[keys[0]] : null;
  wrap.setAttribute('data-value-first', String(firstEffect ? firstEffect.valueDeliveredBeforeAsk === true : true));
  wrap.setAttribute('data-withdrawal-effective', String(result.export.withdrawal.effective === true));

  const fieldset = make(doc, 'fieldset', { class: 'hux-fieldset' });
  fieldset.appendChild(make(doc, 'legend', {}, 'Optional purposes (withdrawal removes state)'));

  const purposeBox = make(doc, 'div', { class: 'hux-purposes' });
  const boxes = Object.create(null);
  for (const key of keys) {
    const effect = result.effects[key];
    const input = make(doc, 'input', {
      type: 'checkbox',
      value: String(key),
      'data-purpose': String(key),
      'data-weight': String(effect && effect.classWeight),
      checked: effect ? effect.defaultChecked === true : false
    });
    boxes[key] = input;
    const label = make(doc, 'label', {}, String(key));
    label.appendChild(input);
    purposeBox.appendChild(label);
  }
  fieldset.appendChild(purposeBox);

  const actions = make(doc, 'div', { class: 'hux-decisions' });
  const weight = firstEffect ? String(firstEffect.classWeight) : 'equal';
  const samePlace = firstEffect ? String(firstEffect.withdrawal.samePlace === true) : 'true';
  const accept = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-decision': 'accept', 'data-weight': weight
  }, 'Accept');
  const reject = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-decision': 'reject', 'data-weight': weight
  }, 'Reject');
  const withdraw = make(doc, 'button', {
    type: 'button',
    class: 'hux-decision',
    'data-decision': 'withdraw',
    'data-same-place': samePlace
  }, 'Withdraw');
  actions.appendChild(accept);
  actions.appendChild(reject);
  actions.appendChild(withdraw);
  fieldset.appendChild(actions);

  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `Granted: ${result.granted.join(', ') || 'none'} — withdrawn: ${result.revoked.join(', ') || 'none'} — effective: ${result.export.withdrawal.effective === true} — ${stampOf(result.export)}`);
  fieldset.appendChild(status);
  fieldset.appendChild(stampLine(doc, result.export));
  wrap.appendChild(fieldset);

  function refresh(decision) {
    result = compute();
    wrap.setAttribute('data-withdrawal-effective', String(result.export.withdrawal.effective === true));
    status.textContent = `Granted: ${result.granted.join(', ') || 'none'} — withdrawn: ${result.revoked.join(', ') || 'none'} — effective: ${result.export.withdrawal.effective === true} — ${stampOf(result.export)}`;
    for (const key of keys) {
      boxes[key].checked = result.effects[key].accepted === true;
      boxes[key].setAttribute('data-weight', String(result.effects[key].classWeight));
    }
    if (typeof onWithdraw === 'function') onWithdraw({ decision, decisions: values, result });
  }

  for (const key of keys) {
    boxes[key].addEventListener('change', () => {
      values[key] = boxes[key].checked === true;
      refresh('toggle');
    });
  }
  accept.addEventListener('click', () => { for (const k of keys) values[k] = true; refresh('accept'); });
  reject.addEventListener('click', () => { for (const k of keys) values[k] = false; refresh('reject'); });
  withdraw.addEventListener('click', () => { for (const k of keys) values[k] = false; refresh('withdraw'); });

  motionFor(doc, wrap, fieldset);
  attach(root, wrap);
  // A getter keeps runtime.state() live after a withdrawal: the same primitive
  // result object shape is exposed, never a separately maintained copy.
  return { get result() { return result; }, element: wrap };
}

// --- RE-I7 integration mounts (2026-11-29) ----------------------------------
// Four declarative views over the incorporated primitives. Each mount calls
// the imported default arm (or the isolated Control arm only with
// control:true); no primitive decision logic is reimplemented here. Every
// user-visible state is keyboard-operable, reduced-motion aware and stamped
// NOT PROVEN. A user action always re-runs a DEFAULT arm, never a Control.

export function mountConsentGate({
  root, registered = [], decisions, categories = [], control = false
} = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const source = decisions !== null && typeof decisions === 'object' && !Array.isArray(decisions)
    ? { ...decisions }
    : {};
  const compute = () => (useControl
    ? consentGateControl({ registered, decisions: source, categories })
    : consentGate({ registered, decisions: source, categories }));

  let result = compute();
  const wrap = shell(doc, 'consent-gate', useControl);
  wrap.setAttribute('data-allowed', String(result.allowed.length));
  wrap.setAttribute('data-blocked', String(result.blocked.length));
  const declared = Array.isArray(categories) ? categories : [];
  const keys = declared
    .map((item) => (typeof item === 'string' ? item : item && item.id))
    .filter((key) => typeof key === 'string' && key !== '');
  wrap.setAttribute('data-categories', String(keys.length));

  const render = (list, cls, empty) => {
    const box = make(doc, 'ul', { class: cls, role: 'list' });
    if (!list.length) box.appendChild(make(doc, 'li', { class: 'hux-empty' }, empty));
    for (const id of list) {
      box.appendChild(make(doc, 'li', { class: 'hux-behaviour', 'data-id': id },
        `${id} — ${stampOf(result)}`));
    }
    return box;
  };

  const allowed = render(result.allowed, 'hux-allowed', 'none allowed before grant');
  const blocked = render(result.blocked, 'hux-blocked', 'nothing blocked');
  wrap.appendChild(make(doc, 'p', { class: 'hux-label' }, 'Allowed'));
  wrap.appendChild(allowed);
  wrap.appendChild(make(doc, 'p', { class: 'hux-label' }, 'Blocked'));
  wrap.appendChild(blocked);

  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `${result.allowed.length} allowed, ${result.blocked.length} blocked — ${stampOf(result)}`);
  const actions = make(doc, 'div', { class: 'hux-decisions' });
  for (const key of keys) {
    const grant = make(doc, 'button', {
      type: 'button', class: 'hux-decision', 'data-decision': 'grant', 'data-category': key
    }, `Grant ${key}`);
    const withdraw = make(doc, 'button', {
      type: 'button', class: 'hux-decision', 'data-decision': 'withdraw', 'data-category': key
    }, `Withdraw ${key}`);
    grant.addEventListener('click', () => { source[key] = true; refresh('grant'); });
    withdraw.addEventListener('click', () => { source[key] = false; refresh('withdraw'); });
    actions.appendChild(grant);
    actions.appendChild(withdraw);
  }
  wrap.appendChild(actions);
  wrap.appendChild(status);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, allowed);

  function refresh() {
    result = compute();
    wrap.setAttribute('data-allowed', String(result.allowed.length));
    wrap.setAttribute('data-blocked', String(result.blocked.length));
    allowed.replaceChildren(...render(result.allowed, 'hux-allowed', 'none allowed before grant').childNodes);
    blocked.replaceChildren(...render(result.blocked, 'hux-blocked', 'nothing blocked').childNodes);
    status.textContent = `${result.allowed.length} allowed, ${result.blocked.length} blocked — ${stampOf(result)}`;
  }

  attach(root, wrap);
  return { get result() { return result; }, element: wrap };
}

export function mountDntSignal({ root, gpc, dnt, localRules = [], control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  let gpcValue = gpc;
  let dntValue = dnt;
  const rules = Array.isArray(localRules) ? localRules.slice() : [];
  const compute = () => (useControl
    ? dntSignalControl({ gpc: gpcValue, dnt: dntValue, localRules: rules })
    : dntSignal({ gpc: gpcValue, dnt: dntValue, localRules: rules }));

  let result = compute();
  const wrap = shell(doc, 'dnt-signal', useControl);
  wrap.setAttribute('data-decision', String(result.decision));
  wrap.setAttribute('data-honoured', String(result.honoured === true));
  wrap.setAttribute('data-sources', result.sources.join(','));

  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `${result.decision}: ${result.sources.join(', ') || 'no sources'} — ${stampOf(result)}`);
  const sources = make(doc, 'ul', { class: 'hux-sources', role: 'list' });
  for (const source of result.sources) {
    sources.appendChild(make(doc, 'li', { class: 'hux-source', 'data-source': source },
      `${source} — ${stampOf(result)}`));
  }
  wrap.appendChild(status);
  wrap.appendChild(sources);

  const actions = make(doc, 'div', { class: 'hux-decisions' });
  const gpcButton = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-signal': 'gpc'
  }, 'Set GPC');
  const dntButton = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-signal': 'dnt'
  }, 'Set DNT');
  gpcButton.addEventListener('click', () => {
    gpcValue = gpcValue === true || gpcValue === '1' || gpcValue === 1 ? undefined : '1';
    refresh('gpc');
  });
  dntButton.addEventListener('click', () => {
    dntValue = dntValue === true || dntValue === '1' || dntValue === 1 ? undefined : '1';
    refresh('dnt');
  });
  actions.appendChild(gpcButton);
  actions.appendChild(dntButton);
  wrap.appendChild(actions);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, sources);

  function refresh() {
    result = compute();
    wrap.setAttribute('data-decision', String(result.decision));
    wrap.setAttribute('data-honoured', String(result.honoured === true));
    wrap.setAttribute('data-sources', result.sources.join(','));
    sources.replaceChildren();
    for (const source of result.sources) {
      sources.appendChild(make(doc, 'li', { class: 'hux-source', 'data-source': source },
        `${source} — ${stampOf(result)}`));
    }
    status.textContent = `${result.decision}: ${result.sources.join(', ') || 'no sources'} — ${stampOf(result)}`;
  }

  attach(root, wrap);
  return { get result() { return result; }, element: wrap };
}

export function mountDelta({ root, updates = [], control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  const list = Array.isArray(updates) ? updates.slice() : [];
  // `forceDefault` is set by the advisory replay button: a user action must
  // always re-run the canonical encoder, even when the mount is a Control.
  const compute = (forceDefault = false) => {
    const arm = useControl && !forceDefault;
    const wire = arm
      ? deltaEncodingControl({ updates: list })
      : encodeDelta({ updates: list });
    // The Control wire is deliberately not canonical; decoding it is neither
    // required nor meaningful. The default wire must round-trip byte-for-byte.
    let count = 0;
    let roundTrip = false;
    if (!arm) {
      const decoded = decodeDelta(wire);
      count = decoded.length;
      roundTrip = encodeDelta({ updates: decoded }) === wire;
    }
    return Object.freeze({ wire, count, roundTrip, stamp: STAMP });
  };

  let result = compute();
  const wrap = shell(doc, 'delta', useControl);
  wrap.setAttribute('data-wire-length', String(result.wire.length));
  wrap.setAttribute('data-count', String(result.count));
  wrap.setAttribute('data-round-trip', String(result.roundTrip));

  const wire = make(doc, 'code', { class: 'hux-wire', 'data-wire': result.wire }, result.wire);
  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `${result.count} canonical record(s); replay stable: ${result.roundTrip} — ${stampOf(result)}`);
  wrap.appendChild(wire);
  wrap.appendChild(status);

  const replay = make(doc, 'button', { type: 'button', class: 'hux-replay' }, 'Re-encode');
  replay.addEventListener('click', () => {
    // A user action always re-runs the DEFAULT deterministic encoder, so a
    // Control mount can never silently switch into its order-dependent arm.
    result = compute(true);
    wire.textContent = result.wire;
    wire.setAttribute('data-wire', result.wire);
    wrap.setAttribute('data-wire-length', String(result.wire.length));
    wrap.setAttribute('data-count', String(result.count));
    wrap.setAttribute('data-round-trip', String(result.roundTrip));
    status.textContent = `${result.count} canonical record(s); replay stable: ${
      result.roundTrip} — ${STAMP}`;
  });
  wrap.appendChild(replay);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, wire);

  attach(root, wrap);
  return { get result() { return result; }, element: wrap };
}

export function mountPairing({ root, localId, remoteId, confirmation, control = false } = {}) {
  const doc = requireDoc(root);
  const useControl = control === true;
  let confirmed = confirmation;
  const compute = () => (useControl
    ? trustedPairingControl({ localId, remoteId })
    : trustedPairing({ localId, remoteId, confirmation: confirmed }));

  let result = compute();
  const wrap = shell(doc, 'pairing', useControl);
  wrap.setAttribute('data-trusted', String(result.trusted === true));
  wrap.setAttribute('data-reason', String(result.reason));
  wrap.setAttribute('data-confirmed', String(result.confirmedRemoteId || ''));

  const status = make(doc, 'p', { role: 'status', 'aria-live': 'polite', class: 'hux-state' },
    `Trusted: ${result.trusted === true} (${result.reason}) — ${stampOf(result)}`);
  wrap.appendChild(status);

  const actions = make(doc, 'div', { class: 'hux-decisions' });
  const confirm = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-decision': 'confirm-pairing'
  }, 'Confirm pairing');
  const withdraw = make(doc, 'button', {
    type: 'button', class: 'hux-decision', 'data-decision': 'withdraw-pairing'
  }, 'Withdraw confirmation');
  confirm.addEventListener('click', () => {
    // The default arm requires an explicit confirmation naming the remote id.
    confirmed = remoteId;
    refresh('confirm-pairing');
  });
  withdraw.addEventListener('click', () => {
    confirmed = undefined;
    refresh('withdraw-pairing');
  });
  actions.appendChild(confirm);
  actions.appendChild(withdraw);
  wrap.appendChild(actions);
  wrap.appendChild(stampLine(doc, result));
  motionFor(doc, wrap, status);

  function refresh() {
    result = compute();
    wrap.setAttribute('data-trusted', String(result.trusted === true));
    wrap.setAttribute('data-reason', String(result.reason));
    wrap.setAttribute('data-confirmed', String(result.confirmedRemoteId || ''));
    status.textContent = `Trusted: ${result.trusted === true} (${result.reason}) — ${stampOf(result)}`;
  }

  attach(root, wrap);
  return { get result() { return result; }, element: wrap };
}

// --- Composed single job (2026-11-29) ----------------------------------------
// One action, one verified result, one evidence card and one undo. This mount
// is a thin declarative view over the oneJob primitive: every displayed fact
// (verdict, quoted note, finding IDs, confidence labels, backend, privacy
// statement and stamp) is read from the primitive's result. No decision logic
// is reimplemented here, and oneJobControl is never imported or mounted.

export function mountOneJob({
  root, write, readBack, note, previous, findings, onDone, onUndo
} = {}) {
  const doc = requireDoc(root);

  // A user action always re-runs the DEFAULT arm with the current values.
  const compute = () => oneJob({ write, readBack, note, previous, findings });
  let result = compute();

  const wrap = shell(doc, 'job', false);
  const heading = make(doc, 'h2', { class: 'hux-job-heading' });
  const quoted = make(doc, 'p', { class: 'hux-job-note' });
  const statement = make(doc, 'p', {
    role: 'status',
    'aria-live': 'polite',
    class: 'hux-job-statement'
  });

  const evidenceBox = make(doc, 'div', { class: 'hux-evidence' });
  evidenceBox.appendChild(make(doc, 'p', { class: 'hux-evidence-label' }, 'Evidence'));
  const findingList = make(doc, 'ul', {
    class: 'hux-findings',
    role: 'list',
    'data-finding-count': '0'
  });
  evidenceBox.appendChild(findingList);

  const undoStatus = make(doc, 'p', {
    role: 'status',
    'aria-live': 'polite',
    class: 'hux-undo-status'
  }, 'Undo restores the previous note.');

  const actions = make(doc, 'div', { class: 'hux-job-actions' });
  const save = make(doc, 'button', {
    type: 'button', class: 'hux-save'
  }, 'Save and show proof');
  const undo = make(doc, 'button', {
    type: 'button', class: 'hux-undo'
  }, 'Undo');
  actions.appendChild(save);
  actions.appendChild(undo);

  const stampNode = stampLine(doc, result);

  wrap.appendChild(heading);
  wrap.appendChild(quoted);
  wrap.appendChild(statement);
  wrap.appendChild(evidenceBox);
  wrap.appendChild(undoStatus);
  wrap.appendChild(actions);
  wrap.appendChild(stampNode);
  motionFor(doc, wrap, evidenceBox);

  function render() {
    const evidence = result.evidence || {};
    wrap.setAttribute('data-done', String(result.done === true));
    wrap.setAttribute('data-backend', String(evidence.backend || ''));
    wrap.setAttribute('data-findings', (evidence.findingIds || []).join(','));
    wrap.setAttribute('data-undo-exact', 'false');

    // No "Done" card is shown when the read-back could not be confirmed.
    heading.textContent = result.done === true ? 'Done — verified' : 'Not verified';
    quoted.textContent = String(result.quotedNote === undefined || result.quotedNote === null
      ? '' : result.quotedNote);
    statement.textContent = typeof evidence.statement === 'string' && evidence.statement !== ''
      ? evidence.statement
      : 'not saved — read-back did not match; your note was kept';

    findingList.replaceChildren();
    const rows = Array.isArray(evidence.findings) ? evidence.findings : [];
    findingList.setAttribute('data-finding-count', String(rows.length));
    for (const row of rows) {
      const id = row && row.id !== undefined && row.id !== null ? String(row.id) : '';
      const confidence = row && typeof row.confidence === 'string' && row.confidence !== ''
        ? ` (${row.confidence})`
        : '';
      findingList.appendChild(make(doc, 'li', {
        class: 'hux-finding',
        'data-id': id,
        'data-confidence': row && row.confidence ? String(row.confidence) : ''
      }, `${id}${confidence}`));
    }
    stampNode.textContent = stampOf(result);
  }

  render();

  save.addEventListener('click', () => {
    result = compute();
    render();
    if (result.done === true && typeof onDone === 'function') onDone(result);
  });

  undo.addEventListener('click', () => {
    const report = typeof result.undo === 'function'
      ? result.undo()
      : { exact: false, stamp: STAMP };
    const exact = !!(report && report.exact === true);
    wrap.setAttribute('data-undo-exact', String(exact));
    undoStatus.textContent = exact
      ? `restored and read back — exact match — ${stampOf(report)}`
      : `restore could not be confirmed — ${stampOf(report)}`;
    if (typeof onUndo === 'function') onUndo(report);
  });

  attach(root, wrap);
  return { get result() { return result; }, element: wrap };
}
