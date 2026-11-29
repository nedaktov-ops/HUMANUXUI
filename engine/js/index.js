// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// HUMANUXUI Engine v0.1 — JS core barrel.
// Import-safe: no DOM access, no clock, no network, no global mutable state.

export { verifiedCompletion } from './primitives/verified-completion.js';
export { honestProgress } from './primitives/honest-progress.js';
export { symmetricConsent } from './primitives/symmetric-consent.js';
export { blamelessError } from './primitives/blameless-error.js';
export { adaptiveDepth } from './primitives/adaptive-depth.js';

// Names only. The Control implementations are deliberately NOT re-exported
// from the default path; reach them by importing the primitive file directly
// in tests.
export const CONTROL_ARMS = Object.freeze({
  verifiedCompletion: 'optimistic-done',
  honestProgress: 'timer-driven',
  symmetricConsent: 'asymmetric-consent',
  blamelessError: 'person-blame',
  adaptiveDepth: 'fixed-depth-no-fade'
});
