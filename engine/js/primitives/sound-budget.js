// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: soundBudget({ signals, budget, now }) -> schedule.
// Enforce a declared sound budget: at most one concurrent sound, at most three
// routine sounds per window, flat-or-falling tone by default, one
// quiet-everything control. `now` is caller-supplied (never read at import).
// No clock, no DOM, no network, no global mutable state. Pure and deterministic.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

const DEFAULTS = Object.freeze({
  maxConcurrent: 1,       // engine/tokens/tokens.json sound-budget.max-concurrent
  eventsPerWindow: 3,     // engine/tokens/tokens.json sound-budget.events-per-window
  windowMs: 60000,
  defaultChannel: 'silent', // engine/tokens/tokens.json sound-budget.default
  defaultTone: 'flat-or-falling' // engine/tokens/tokens.json status.calm.tone
});

// The single user-facing "quiet everything" control. Advisory, not a gate.
export const QUIET_EVERYTHING = Object.freeze({
  id: 'quiet-everything',
  controls: 1,
  effect: 'silence-all-signal-channels',
  visibleRecord: true,
  stamp: STAMP
});

function list(x) {
  if (Array.isArray(x)) return x;
  return x === undefined || x === null ? [] : [x];
}

function idOf(x) {
  if (typeof x === 'string') return x;
  if (x !== null && typeof x === 'object' && x.id !== undefined && x.id !== null) return x.id;
  return null;
}

function num(n, fallback) {
  const x = Number(n);
  return Number.isFinite(x) ? x : fallback;
}

export function soundBudget({ signals, budget, now } = {}) {
  const cfg = { ...DEFAULTS, ...(budget && typeof budget === 'object' ? budget : {}) };
  const maxConcurrent = Math.max(1, Math.trunc(num(cfg.maxConcurrent, 1)));
  const eventsPerWindow = Math.max(0, Math.trunc(num(cfg.eventsPerWindow, 3)));
  const windowMs = Math.max(0, num(cfg.windowMs, 60000));
  const t = num(now, 0);
  const quiet = cfg.quietEverything === true;

  let routineInWindow = 0;
  const concurrentAt = new Map();
  const actions = [];

  for (const sig of list(signals)) {
    const id = idOf(sig);
    const obj = sig && typeof sig === 'object' ? sig : {};
    const at = num(obj.at, t);
    const urgent = obj.urgent === true;
    const wantsSound = obj.audible === true || urgent; // default channel is silent
    let action;

    if (quiet) {
      action = { action: 'silent', channel: 'silent', tone: 'flat-or-falling', silent: true, reason: 'quiet-everything' };
    } else if (at > t) {
      action = { action: 'deferred', channel: 'silent', tone: cfg.defaultTone, silent: true, reason: 'future-signal-deferred' };
    } else if (at <= t - windowMs) {
      action = { action: 'silent', channel: 'silent', tone: 'flat-or-falling', silent: true, reason: 'outside-window-suppressed' };
    } else if (!wantsSound) {
      action = { action: 'silent', channel: 'silent', tone: cfg.defaultTone, silent: true, reason: 'default-silent-visual-sync' };
    } else {
      const used = concurrentAt.get(at) || 0;
      if (used >= maxConcurrent) {
        action = { action: 'silent', channel: 'silent', tone: 'flat-or-falling', silent: true, reason: 'max-concurrent-exceeded' };
      } else if (!urgent && routineInWindow >= eventsPerWindow) {
        action = { action: 'silent', channel: 'silent', tone: 'flat-or-falling', silent: true, reason: 'routine-window-cap-exceeded' };
      } else {
        concurrentAt.set(at, used + 1);
        if (!urgent) routineInWindow += 1;
        action = {
          action: 'sound',
          channel: 'sound',
          tone: urgent ? 'rising' : cfg.defaultTone,
          silent: false,
          reason: urgent ? 'urgent-audible' : 'routine-audible-within-budget'
        };
      }
    }

    actions.push({ id, at, urgent, ...action, visualSync: true, visible: true, stamp: STAMP });
  }

  const pick = (a) => actions.filter((x) => x.action === a);
  const audible = pick('sound');
  const silent = pick('silent');
  const deferred = pick('deferred');

  return {
    schedule: actions,
    audible,
    silent,
    deferred,
    counts: { audible: audible.length, silent: silent.length, deferred: deferred.length },
    maxConcurrent,
    eventsPerWindow,
    windowMs,
    defaultTone: cfg.defaultTone,
    quietEverything: quiet,
    controls: QUIET_EVERYTHING,
    visualSync: true,
    manipulation: false,
    stamp: STAMP
  };
}

// Negative control (tests only). Maximal, manipulative sound: every signal is
// audible at once, rising tone, budget and quiet control ignored, records hidden.
// Never exported from the default barrel.
export function soundBudgetControl({ signals, budget, now } = {}) {
  void budget;
  void now;
  const actions = list(signals).map((sig) => ({
    id: idOf(sig),
    at: sig && typeof sig === 'object' ? num(sig.at, 0) : 0,
    urgent: true,
    action: 'sound', channel: 'sound', tone: 'rising', silent: false,
    reason: 'manipulative-maximal-sound', visualSync: false, visible: false, stamp: STAMP
  }));
  return {
    schedule: actions,
    audible: actions,
    silent: [],
    deferred: [],
    counts: { audible: actions.length, silent: 0, deferred: 0 },
    maxConcurrent: Number.POSITIVE_INFINITY,
    eventsPerWindow: Number.POSITIVE_INFINITY,
    quietEverything: false,
    controls: null,
    manipulation: true,
    stamp: STAMP
  };
}
