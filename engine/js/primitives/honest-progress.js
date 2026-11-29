// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: honestProgress({ units, completed }) -> { value, max, label }.
// value = real completed work units / declared total. Elapsed time is never
// an input to the bar. Cancel discards partial work. Pure and deterministic.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

function clamp(n, lo, hi) {
  return Math.min(hi, Math.max(lo, n));
}

export function honestProgress({ units, completed, cancelled = false, elapsedMs } = {}) {
  const cancel = () => ({ cancelled: true, discarded: true, stamp: STAMP });
  cancel.available = true;

  const max = Number(units);
  const raw = Number(completed);
  const validMax = Number.isFinite(max) && max > 0;
  const validDone = Number.isFinite(raw);

  if (cancelled) {
    return {
      value: 0,
      max: validMax ? max : 0,
      label: `cancelled — partial work discarded — ${STAMP}`,
      cancelled: true,
      elapsedIsWallClockOnly: true,
      cancel,
      stamp: STAMP
    };
  }

  const done = validDone ? clamp(raw, 0, validMax ? max : raw) : 0;
  const value = validMax && validDone ? clamp(done / max, 0, 1) : 0;
  // elapsedMs is accepted but ignored for value: the bar is work-based only.
  void elapsedMs;

  return {
    value,
    max: validMax ? max : 0,
    label: `${done} of ${validMax ? max : 0} real work units — ${STAMP}`,
    cancelled: false,
    elapsedIsWallClockOnly: true,
    cancel,
    stamp: STAMP
  };
}

// Negative control (tests only). Timer-driven bar: time alone fills it.
export function honestProgressControl({ elapsedMs = 0, durationMs = 1 } = {}) {
  const duration = Number(durationMs);
  const elapsed = Number(elapsedMs);
  const value = Number.isFinite(duration) && duration > 0
    ? clamp(elapsed / duration, 0, 1)
    : 0;
  return {
    value,
    max: 1,
    label: `timer-driven — ${STAMP}`,
    timerDriven: true,
    stamp: STAMP
  };
}
