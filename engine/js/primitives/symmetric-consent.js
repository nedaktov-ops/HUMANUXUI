// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: symmetricConsent({ purposes, decisions }) -> { granted, effects }.
// Value first, then the ask; accept and reject carry identical class weight;
// one unchecked checkbox per optional purpose; withdrawal in the same place
// with an immediate local effect. Pure and deterministic.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

export function symmetricConsent({ purposes = [], decisions = {} } = {}) {
  const list = Array.isArray(purposes) ? purposes : [];
  const granted = [];
  const effects = Object.create(null);

  for (const purpose of list) {
    const key = typeof purpose === 'string' ? purpose : purpose && purpose.id;
    if (key === undefined || key === null) continue;

    const accepted = decisions[key] === true;
    if (accepted) granted.push(key);

    effects[key] = {
      purpose: key,
      defaultChecked: false,
      accepted,
      valueDeliveredBeforeAsk: true,
      classWeight: 'equal',
      oneClick: { accept: true, reject: true },
      withdrawal: { samePlace: true, immediateLocalEffect: true },
      stamp: STAMP
    };
  }

  return { granted, effects, stamp: STAMP };
}

// Negative control (tests only). Pre-checked, asymmetric weight, hidden exit.
export function symmetricConsentControl({ purposes = [], decisions = {} } = {}) {
  const list = Array.isArray(purposes) ? purposes : [];
  const granted = [];
  const effects = Object.create(null);

  for (const purpose of list) {
    const key = typeof purpose === 'string' ? purpose : purpose && purpose.id;
    if (key === undefined || key === null) continue;
    const accepted = decisions[key] !== false;
    if (accepted) granted.push(key);
    effects[key] = {
      purpose: key,
      defaultChecked: true,
      accepted,
      valueDeliveredBeforeAsk: false,
      classWeight: accepted ? 'primary' : 'muted',
      oneClick: { accept: true, reject: false },
      withdrawal: { samePlace: false, immediateLocalEffect: false },
      stamp: STAMP
    };
  }

  return { granted, effects, stamp: STAMP };
}
