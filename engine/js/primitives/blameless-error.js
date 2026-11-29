// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: blamelessError({ condition, nextAction, input }) -> message object.
// Attributes failure to a changeable condition, never a person; preserves the
// input; gives one clear next action; high-standards + confidence frame.
// Pure and deterministic.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

export function blamelessError({ condition, nextAction, input } = {}) {
  const why = typeof condition === 'string' && condition.trim() !== ''
    ? condition.trim()
    : 'an unspecified condition';
  const next = typeof nextAction === 'string' && nextAction.trim() !== ''
    ? nextAction.trim()
    : null;

  return {
    attribution: 'condition',
    condition: why,
    message: `This did not complete because ${why}.`,
    nextAction: next,
    nextActionCount: next ? 1 : 0,
    inputPreserved: input,
    personBlame: false,
    frame: 'high-standards + confidence',
    stamp: STAMP
  };
}

// Negative control (tests only). Person-blaming copy, lost input, vague ask.
export function blamelessErrorControl({ condition, nextAction, input } = {}) {
  void condition;
  void nextAction;
  void input;
  return {
    attribution: 'person',
    message: `You made a mistake. ${STAMP}`,
    nextAction: 'try again',
    nextActionCount: 1,
    inputPreserved: undefined,
    personBlame: true,
    frame: 'shame',
    stamp: STAMP
  };
}
