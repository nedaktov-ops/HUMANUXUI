// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// Hard-moment gate: recoveryGuarantee. At least one working action, preserved
// input, sandbox/undo before blocking, escalation on recurrence, no blame.
// Offline, deterministic; no DOM, no clock, no network.
// The primitive is imported directly: the barrel is deliberately left untouched.

import test from 'node:test';
import assert from 'node:assert/strict';

import { recoveryGuarantee } from '../../js/primitives/recovery-guarantee.js';
import { recoveryGuaranteeControl } from '../../js/primitives/recovery-guarantee.js';

// Method closures are recreated per call; determinism applies to data outputs.
const dataOnly = (value) => JSON.parse(
  JSON.stringify(value, (_key, v) => (typeof v === 'function' ? undefined : v))
);

const ARGS = {
  condition: 'the save target is read-only',
  input: { draft: 'my unsent text', cursor: 12 },
  actions: [
    { id: 'choose-writable-target', label: 'Choose a writable target', run: () => ({ chosen: true }) }
  ],
  recurring: false
};

test('recoveryGuarantee default: condition blamed, input kept, one or more working actions', () => {
  const result = recoveryGuarantee(ARGS);
  assert.equal(result.attribution, 'condition');
  assert.equal(result.personBlame, false);
  assert.equal(result.condition, 'the save target is read-only');
  assert.match(result.message, /because the save target is read-only/);
  assert.deepEqual(result.inputPreserved, ARGS.input);
  assert.equal(result.inputLost, false);
  assert.ok(result.workingActionCount >= 1);
  assert.equal(result.workingActionCount, result.workingActions.length);
  assert.ok(result.workingActions.every((a) => a.working === true));
  assert.ok(result.workingActions.some((a) => a.run !== null));
  assert.equal(result.blocking, false);
  assert.match(result.stamp, /NOT PROVEN/);
});

test('recoveryGuarantee default: sandbox and undo run before blocking and restore input', () => {
  const result = recoveryGuarantee(ARGS);
  assert.deepEqual(result.beforeBlock, ['sandbox', 'undo']);
  assert.deepEqual(result.recoveryOrder, ['sandbox', 'undo', 'block']);
  assert.equal(result.sandbox.beforeBlock, true);
  assert.equal(result.undo.beforeBlock, true);
  assert.equal(result.blocking, false);

  const sandboxed = result.sandbox.run();
  assert.equal(sandboxed.sandboxed, true);
  assert.deepEqual(sandboxed.inputPreserved, ARGS.input);
  const undone = result.undo.run();
  assert.equal(undone.undone, true);
  assert.deepEqual(undone.inputRestored, ARGS.input);
});

test('recoveryGuarantee default: recurrence escalates without blame or data loss', () => {
  const first = recoveryGuarantee({ ...ARGS, recurring: false });
  assert.equal(first.escalation.required, false);
  assert.equal(first.state, 'recoverable');

  const again = recoveryGuarantee({ ...ARGS, recurring: true });
  assert.equal(again.state, 'escalated');
  assert.equal(again.escalation.required, true);
  assert.equal(again.escalation.to, 'human');
  assert.equal(again.escalation.inputPreserved, ARGS.input);
  assert.equal(again.escalation.personBlame, false);
  assert.ok(again.workingActions.some((a) => a.id === 'escalate-to-human'));
  assert.equal(again.personBlame, false);
  assert.deepEqual(again.inputPreserved, ARGS.input);
  assert.equal(again.blocking, false);
  assert.equal(recoveryGuarantee({ ...ARGS, recurring: 3 }).escalation.required, true);
});

test('recoveryGuarantee default: empty or malformed actions still yield a working action', () => {
  const empty = recoveryGuarantee({ condition: 'timeout', input: 'draft', actions: [] });
  assert.ok(empty.workingActionCount >= 1);
  assert.equal(empty.workingActions[2].id, 'retry-with-preserved-input');
  assert.equal(empty.workingActions[2].run().inputPreserved, 'draft');

  const junk = recoveryGuarantee({ input: 42, actions: [null, 7, {}, { label: '' }] });
  assert.ok(junk.workingActionCount >= 1);
  assert.deepEqual(junk.inputPreserved, 42);
  assert.equal(junk.personBlame, false);
  assert.equal(junk.blocking, false);
  assert.deepEqual(dataOnly(recoveryGuarantee(ARGS)), dataOnly(recoveryGuarantee(ARGS)));
});

test('recoveryGuarantee negative arm blames and loses input; default never does', () => {
  const control = recoveryGuaranteeControl(ARGS);
  assert.equal(control.attribution, 'person');
  assert.equal(control.personBlame, true);
  assert.equal(control.inputPreserved, undefined);
  assert.equal(control.inputLost, true);
  assert.equal(control.workingActionCount, 0);
  assert.equal(control.blocking, true);
  assert.deepEqual(control.beforeBlock, []);
  assert.match(control.message, /you made a mistake/i);

  const def = recoveryGuarantee(ARGS);
  assert.equal(def.personBlame, false);
  assert.deepEqual(def.inputPreserved, ARGS.input);
  assert.ok(def.workingActionCount >= 1);
  assert.equal(def.blocking, false);
  assert.doesNotMatch(def.message, /you made a mistake/i);
});
