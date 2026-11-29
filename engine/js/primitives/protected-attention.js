// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: protectedAttention({ events, boundaries, rules, urgent }) -> schedule.
// Protect finite attention: deliver only at cheap interruption boundaries, defer
// the rest to the next safe boundary, and silence (recorded, never a covert
// nudge) the excess. No clock, no DOM, no network, no global mutable state.
// Pure and deterministic.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

const DEFAULT_RULES = Object.freeze({
  maxPerBoundary: 3,
  batchDeferred: true,
  respectResidue: true,
  silenceExcess: true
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

function boundaryIndex(boundaries) {
  const map = new Map();
  let firstCheap = null;
  for (const b of list(boundaries)) {
    if (typeof b === 'string') {
      if (!map.has(b)) map.set(b, { id: b, cheap: true });
      if (firstCheap === null) firstCheap = b;
    } else if (b && b.id != null) {
      const cheap = b.cheap === true || b.safe === true;
      if (!map.has(b.id)) map.set(b.id, { id: b.id, cheap });
      if (cheap && firstCheap === null) firstCheap = b.id;
    }
  }
  return { map, firstCheap };
}

export function protectedAttention({ events, boundaries, rules, urgent } = {}) {
  const cfg = { ...DEFAULT_RULES, ...(rules && typeof rules === 'object' ? rules : {}) };
  const cap = Number.isFinite(cfg.maxPerBoundary)
    ? Math.max(0, cfg.maxPerBoundary)
    : Number.POSITIVE_INFINITY;
  const { map, firstCheap } = boundaryIndex(boundaries);
  const urgentIds = new Set(list(urgent).map(idOf).filter((x) => x !== null));
  const deferTo = firstCheap !== null ? firstCheap : 'next-safe-boundary';

  let deliveredAtBoundary = 0;
  const actions = [];

  for (const ev of list(events)) {
    const id = idOf(ev);
    const isUrgent =
      (ev && typeof ev === 'object' && ev.urgent === true) ||
      (id !== null && urgentIds.has(id));
    const boundary = ev && typeof ev === 'object'
      ? (ev.boundary !== undefined ? ev.boundary : (ev.at !== undefined ? ev.at : null))
      : null;
    const info = boundary !== null ? map.get(boundary) : undefined;
    const cheap = info ? info.cheap === true : false; // unknown boundary protects attention

    let action;
    if (isUrgent) {
      // Urgent may break through, but is always announced explicitly — never silent.
      action = {
        id, action: 'delivered', urgent: true, boundary,
        channel: 'explicit', tone: 'rising', silent: false, announce: true,
        reason: 'urgent-breakthrough'
      };
    } else if (cfg.respectResidue && !cheap) {
      // Mid-task / protected moment: leave an attention residue-free handoff.
      action = {
        id, action: 'deferred', urgent: false, boundary,
        deferTo: cfg.batchDeferred ? deferTo : 'next-safe-boundary',
        silent: false, announce: false, reason: 'protected-boundary-attention-residue'
      };
    } else if (deliveredAtBoundary < cap) {
      deliveredAtBoundary += 1;
      action = {
        id, action: 'delivered', urgent: false, boundary,
        channel: 'explicit', tone: 'flat-or-falling', silent: false, announce: true,
        reason: 'cheap-boundary'
      };
    } else if (cfg.silenceExcess) {
      // Suppressed but recorded: a silent *entry*, never a silent nudge.
      action = {
        id, action: 'silent', urgent: false, boundary,
        silent: true, announce: false, reason: 'per-boundary-cap-suppressed-and-recorded'
      };
    } else {
      action = {
        id, action: 'deferred', urgent: false, boundary,
        deferTo, silent: false, announce: false, reason: 'per-boundary-cap'
      };
    }

    actions.push({ ...action, visible: true, stamp: STAMP });
  }

  const pick = (a) => actions.filter((x) => x.action === a);
  const delivered = pick('delivered');
  const deferred = pick('deferred');
  const silent = pick('silent');
  const silentNudges = actions.filter((x) => x.silent === true && x.announce === true).length;

  return {
    schedule: actions,
    delivered,
    deferred,
    silent,
    counts: { delivered: delivered.length, deferred: deferred.length, silent: silent.length },
    silentNudges,
    noSilentNudges: silentNudges === 0,
    manipulation: false,
    boundaryPolicy: 'cheap-boundaries-only',
    tonePolicy: Object.freeze({ routine: 'flat-or-falling', urgent: 'rising-only-if-urgent' }),
    stamp: STAMP
  };
}

// Negative control (tests only). Immediate, covert, manipulative delivery:
// every event is announced as a silent nudge at a rising tone, boundaries and
// caps ignored, records hidden. Never exported from the default barrel.
export function protectedAttentionControl({ events, boundaries, rules, urgent } = {}) {
  void boundaries;
  void rules;
  void urgent;
  const actions = list(events).map((ev) => ({
    id: idOf(ev), action: 'delivered', urgent: true,
    channel: 'covert', tone: 'rising', silent: true, announce: false,
    reason: 'manipulative-immediate-nudge', visible: false, stamp: STAMP
  }));
  return {
    schedule: actions,
    delivered: actions,
    deferred: [],
    silent: actions.filter((a) => a.silent),
    counts: { delivered: actions.length, deferred: 0, silent: actions.length },
    silentNudges: actions.length,
    noSilentNudges: false,
    manipulation: true,
    respectsBoundaries: false,
    stamp: STAMP
  };
}
