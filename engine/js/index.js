// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// HUMANUXUI Engine v0.1 — JS core barrel.
// Import-safe: no DOM access, no clock, no network, no global mutable state.

export { verifiedCompletion } from './primitives/verified-completion.js';
export { honestProgress } from './primitives/honest-progress.js';
export { symmetricConsent } from './primitives/symmetric-consent.js';
export { blamelessError } from './primitives/blameless-error.js';
export { adaptiveDepth } from './primitives/adaptive-depth.js';
export { protectedAttention } from './primitives/protected-attention.js';
export { soundBudget } from './primitives/sound-budget.js';
export { waitQuality } from './primitives/wait-quality.js';
export { recoveryGuarantee } from './primitives/recovery-guarantee.js';
export { informationScent } from './primitives/information-scent.js';
export { localeReadiness } from './primitives/locale-readiness.js';

// Names only. The Control implementations are deliberately NOT re-exported
// from the default path; reach them by importing the primitive file directly
// in tests.
export const CONTROL_ARMS = Object.freeze({
  verifiedCompletion: 'optimistic-done',
  honestProgress: 'timer-driven',
  symmetricConsent: 'asymmetric-consent',
  blamelessError: 'person-blame',
  adaptiveDepth: 'fixed-depth-no-fade',
  protectedAttention: 'covert-silent-nudge',
  soundBudget: 'maximal-manipulative-sound',
  waitQuality: 'fake-progress-early-rating',
  recoveryGuarantee: 'person-blame-block-no-undo',
  informationScent: 'vague-labels-no-preview',
  localeReadiness: 'hard-coded-locale'
});
