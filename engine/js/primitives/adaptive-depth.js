// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: adaptiveDepth({ demonstrated, level }) -> { depth, fade }.
// Worked example before an empty form; annotation layer fades on demonstrated
// success; the detail dial is user-controlled; sensory/motion/density settings
// persist with OS defaults. Pure and deterministic.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

function clamp(n, lo, hi) {
  return Math.min(hi, Math.max(lo, n));
}

export function adaptiveDepth({ demonstrated = false, level } = {}) {
  const numeric = Number(level);
  const dial = Number.isFinite(numeric) ? clamp(Math.round(numeric), 0, 3) : 1;
  const shown = demonstrated === true;
  const depth = shown ? 0 : dial;
  const fade = shown ? 1 : 0;

  return {
    depth,
    fade,
    workedExampleFirst: !shown,
    userControlledDial: true,
    dial,
    settings: Object.freeze({
      sensory: 'os-default',
      motion: 'os-default',
      density: 'os-default',
      persistent: true,
      stamp: STAMP
    }),
    stamp: STAMP
  };
}

// Negative control (tests only). Empty form first, annotations never fade,
// fixed depth that ignores the user dial.
export function adaptiveDepthControl({ demonstrated, level } = {}) {
  void demonstrated;
  void level;
  return {
    depth: 3,
    fade: 0,
    workedExampleFirst: false,
    userControlledDial: false,
    dial: 3,
    settings: Object.freeze({
      sensory: 'forced',
      motion: 'forced',
      density: 'forced',
      persistent: false,
      stamp: STAMP
    }),
    stamp: STAMP
  };
}
