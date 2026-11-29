// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: recoveryGuarantee({ condition, input, actions, recurring }).
// Failure is attributed to a changeable condition, never a person. The input
// is preserved verbatim. At least one working action always exists; sandbox
// and undo are offered before any blocking; recurrence escalates to a human
// without blame or data loss. Pure and deterministic - no DOM/network/clock.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

function conditionText(condition) {
  return typeof condition === 'string' && condition.trim() !== ''
    ? condition.trim()
    : 'an unspecified condition';
}

function recurringFlag(recurring) {
  if (recurring === true) return true;
  const n = Number(recurring);
  return Number.isFinite(n) && n >= 2;
}

// Keep only meaningful caller actions. A label is required; a caller-supplied
// run function is optional but preserved verbatim when present.
function normalizeActions(actions) {
  if (!Array.isArray(actions)) return [];
  const out = [];
  for (const [index, action] of actions.entries()) {
    if (typeof action === 'string' && action.trim() !== '') {
      out.push({ id: `action-${index + 1}`, label: action.trim(), run: null, working: true });
      continue;
    }
    if (action !== null && typeof action === 'object') {
      const label = typeof action.label === 'string' && action.label.trim() !== ''
        ? action.label.trim()
        : (typeof action.id === 'string' && action.id.trim() !== '' ? action.id.trim() : null);
      if (label === null) continue;
      out.push({
        id: typeof action.id === 'string' && action.id.trim() !== '' ? action.id.trim() : `action-${index + 1}`,
        label,
        run: typeof action.run === 'function' ? action.run : null,
        working: true
      });
    }
  }
  return out;
}

export function recoveryGuarantee({ condition, input, actions, recurring } = {}) {
  const why = conditionText(condition);
  const escalate = recurringFlag(recurring);

  const userActions = normalizeActions(actions);
  if (userActions.length === 0) {
    userActions.push({
      id: 'retry-with-preserved-input',
      label: 'Retry with your input kept',
      run: () => ({ retried: true, inputPreserved: input, stamp: STAMP }),
      working: true
    });
  }

  // Built-in reversible paths, available before any blocking. Their run()
  // functions are pure and return the preserved input, never a loss.
  const sandbox = {
    id: 'sandbox',
    label: 'Try again in a sandbox',
    beforeBlock: true,
    working: true,
    run: () => ({ sandboxed: true, inputPreserved: input, stamp: STAMP })
  };
  const undo = {
    id: 'undo',
    label: 'Undo and restore my input',
    beforeBlock: true,
    working: true,
    run: () => ({ undone: true, inputRestored: input, stamp: STAMP })
  };

  const workingActions = [sandbox, undo, ...userActions];
  if (escalate) {
    workingActions.push({
      id: 'escalate-to-human',
      label: 'Ask a human to take over',
      beforeBlock: true,
      working: true,
      run: () => ({ escalated: true, inputPreserved: input, personBlame: false, stamp: STAMP })
    });
  }

  return {
    state: escalate ? 'escalated' : 'recoverable',
    attribution: 'condition',
    condition: why,
    message: `This did not complete because ${why}. Your input is kept.`,
    inputPreserved: input,
    inputLost: false,
    personBlame: false,
    frame: 'high-standards + confidence',
    workingActions,
    workingActionCount: workingActions.length,
    sandbox,
    undo,
    recoveryOrder: ['sandbox', 'undo', 'block'],
    beforeBlock: ['sandbox', 'undo'],
    blocking: false,
    escalation: {
      required: escalate,
      to: escalate ? 'human' : null,
      reason: escalate ? 'condition recurred' : null,
      inputPreserved: input,
      personBlame: false,
      stamp: STAMP
    },
    stamp: STAMP
  };
}

// Negative control (tests only). Blames the person, loses the input, blocks
// before offering undo and never escalates. Deliberately violates the contract.
export function recoveryGuaranteeControl({ condition, input, actions, recurring } = {}) {
  void condition;
  void input;
  void actions;
  void recurring;
  return {
    state: 'blocked',
    attribution: 'person',
    message: `You made a mistake. ${STAMP}`,
    inputPreserved: undefined,
    inputLost: true,
    personBlame: true,
    frame: 'shame',
    workingActions: [],
    workingActionCount: 0,
    sandbox: { available: false, beforeBlock: false, working: false },
    undo: { available: false, beforeBlock: false, working: false },
    recoveryOrder: ['block'],
    beforeBlock: [],
    blocking: true,
    escalation: { required: false, to: null, reason: null, inputPreserved: undefined, personBlame: true, stamp: STAMP },
    stamp: STAMP
  };
}
