// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// E-07 gate: verifiedCompletion. Default arm vs its named negative arm.
// Offline, deterministic; no DOM, no clock, no network.

import test from 'node:test';
import assert from 'node:assert/strict';

import { verifiedCompletion } from '../../js/index.js';
import { verifiedCompletionControl } from '../../js/primitives/verified-completion.js';

test('verifiedCompletion default: done only after exact write + read-back', () => {
  const ok = verifiedCompletion({
    write: () => ({ bytes: 'payload-42' }),
    readBack: () => ({ bytes: 'payload-42' })
  });
  assert.equal(ok.state, 'done');
  assert.equal(ok.done, true);
  assert.equal(ok.written, true);
  assert.equal(ok.verified, true);
  assert.equal(ok.stop().requires, null);
  assert.ok(!('optimistic' in ok));
  assert.match(ok.stamp, /NOT PROVEN/);

  const mismatch = verifiedCompletion({
    write: () => ({ bytes: 'payload-42' }),
    readBack: () => ({ bytes: 'corrupted' })
  });
  assert.equal(mismatch.state, 'pending');
  assert.equal(mismatch.done, false);
  assert.equal(mismatch.verified, false);

  const failedWrite = verifiedCompletion({
    write: () => ({ ok: false, bytes: 'x' }),
    readBack: () => ({ bytes: 'x' })
  });
  assert.equal(failedWrite.state, 'write-failed');
  assert.equal(failedWrite.done, false);
  assert.equal(failedWrite.written, false);

  const idle = verifiedCompletion({});
  assert.equal(idle.state, 'idle');
  assert.equal(idle.done, false);
});

test('verifiedCompletion negative arm is optimistic; default arm is never false-done', () => {
  const write = () => ({ bytes: 'same' });
  const readBack = () => ({ bytes: 'DIFFERENT' });

  const control = verifiedCompletionControl({ write });
  assert.equal(control.done, true);
  assert.equal(control.verified, false);
  assert.equal(control.optimistic, true);

  const def = verifiedCompletion({ write, readBack });
  assert.ok(!('optimistic' in def));
  assert.equal(def.verified, false);
  assert.equal(def.done, false);
  assert.equal(def.state, 'pending');
});
