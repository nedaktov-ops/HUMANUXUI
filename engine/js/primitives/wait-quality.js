// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: waitQuality({ start, end, usefulWork, ratingCollected }).
// Objective latency (caller-supplied timestamps) and the retrospective rating
// are kept in separate records: neither is substituted for the other. A rating
// may be requested only after completion; progress is honest, never fake.
// Pure and deterministic: no DOM, no network, no clock read at import or call.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

function num(value) {
  const n = Number(value);
  return Number.isFinite(n) ? n : null;
}

// Caller-supplied real work units performed during the wait. Accepted only as
// a finite, non-negative number; a boolean is treated as 1 / 0. This value is
// descriptive only - it never changes the measured objective latency.
function workUnits(usefulWork) {
  if (typeof usefulWork === 'boolean') return usefulWork ? 1 : 0;
  const n = num(usefulWork);
  return n !== null && n >= 0 ? n : 0;
}

export function waitQuality({ start, end, usefulWork, ratingCollected } = {}) {
  const s = num(start);
  const e = num(end);
  // Completion is signalled only by a valid terminal timestamp supplied by the
  // caller. No clock is consulted; an absent/invalid end means "not complete".
  const completed = s !== null && e !== null && e >= s;
  const latencyMs = completed ? e - s : null;
  const units = workUnits(usefulWork);
  const collected = ratingCollected === true;

  // The rating prompt is the only way to ask. It is gated on completion.
  const ask = () => ({
    asked: completed && collected,
    allowed: completed,
    askedAfterCompletion: completed && collected,
    reason: completed ? null : 'wait not complete — rating must be asked after completion',
    stamp: STAMP
  });

  // Early rating is a violation: collected before a terminal timestamp exists.
  const earlyRating = collected && !completed;

  return {
    objective: {
      latencyMs,
      start: s,
      end: e,
      measuredFrom: 'caller-supplied timestamps',
      usefulWorkUnits: units,
      completed,
      stamp: STAMP
    },
    retrospective: {
      ratingCollected: collected,
      askedAfterCompletion: completed && collected,
      earlyRating,
      ratingValue: null,
      note: 'rating is a separate retrospective measure, never a substitute for objective latency',
      stamp: STAMP
    },
    ratingPrompt: {
      available: true,
      ask,
      askedOnlyAfterCompletion: true
    },
    separateMeasures: true,
    fakeProgress: false,
    stamp: STAMP
  };
}

// Negative control (tests only). Timer-driven fake progress plus a rating
// collected before completion. Deliberately violates both rules.
export function waitQualityControl({ start, end, usefulWork, ratingCollected } = {}) {
  void usefulWork;
  const s = num(start);
  const e = num(end);
  const elapsed = s !== null && e !== null && e > s ? e - s : 0;

  return {
    objective: {
      latencyMs: elapsed,
      start: s,
      end: e,
      measuredFrom: 'timer-driven fake progress',
      usefulWorkUnits: 0,
      completed: false,
      stamp: STAMP
    },
    retrospective: {
      ratingCollected: ratingCollected === true,
      askedAfterCompletion: false,
      earlyRating: ratingCollected === true,
      ratingValue: null,
      note: 'rating was requested during the wait, before completion',
      stamp: STAMP
    },
    ratingPrompt: {
      available: true,
      ask: () => ({ asked: true, allowed: true, askedAfterCompletion: false, reason: null, stamp: STAMP }),
      askedOnlyAfterCompletion: false
    },
    separateMeasures: false,
    fakeProgress: true,
    progressValue: 1,
    stamp: STAMP
  };
}
