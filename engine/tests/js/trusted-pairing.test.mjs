// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
//
// RE-I3 gate: explicit device pairing vs its isolated auto-trust negative arm.
// Offline, stdlib only; no DOM, clock, network, credential or import-time I/O.
// NOT PROVEN — advisory, not a validated outcome.
//
// Mechanism sources: https://github.com/syncthing/syncthing
//                    https://github.com/yjs/yjs

import test from 'node:test';
import assert from 'node:assert/strict';

import {
  trustedPairing,
  trustedPairingControl
} from '../../js/primitives/trusted-pairing.js';

const localId = 'LOCAL-DEVICE-01';
const remoteId = 'REMOTE-DEVICE-9F3A';

test('trustedPairing: explicit matching confirmation is required and reported', () => {
  const byString = trustedPairing({ localId, remoteId, confirmation: remoteId });
  assert.deepStrictEqual(byString, {
    trusted: true,
    reason: 'explicit-matching-confirmation',
    localId,
    remoteId,
    confirmedRemoteId: remoteId,
    stamp: 'NOT PROVEN — advisory, not a validated outcome'
  });
  assert.equal('auto_trust' in byString, false);

  const byObject = trustedPairing({
    localId,
    remoteId,
    confirmation: { localId, remoteId, approved: true, confirm: true }
  });
  assert.equal(byObject.trusted, true);
  assert.equal(byObject.reason, 'explicit-matching-confirmation');
  assert.equal(byObject.confirmedRemoteId, remoteId);

  // Pure: repeated calls with the same input return the same fresh verdict.
  assert.deepStrictEqual(trustedPairing({ localId, remoteId, confirmation: remoteId }), byString);
});

test('trustedPairingControl: isolated auto-trust arm differs from the default', () => {
  const control = trustedPairingControl({ localId, remoteId });
  assert.equal(control.trusted, true);
  assert.equal(control.reason, 'auto-trust');
  assert.equal(control.auto_trust, true);
  assert.equal(control.confirmedRemoteId, null);
  assert.match(control.stamp, /NOT PROVEN/);

  // The anti-pattern trusts even when no confirmation exists or it mismatches.
  const noProof = trustedPairingControl({ localId, remoteId, confirmation: null });
  const wrongProof = trustedPairingControl({ localId, remoteId, confirmation: 'another-device' });
  assert.equal(noProof.trusted, true);
  assert.equal(wrongProof.trusted, true);
  assert.equal(trustedPairing({ localId, remoteId, confirmation: null }).trusted, false);
  assert.equal(trustedPairing({ localId, remoteId, confirmation: 'another-device' }).trusted, false);
  assert.equal('auto_trust' in trustedPairing({ localId, remoteId, confirmation: remoteId }), false);
});

test('trustedPairing: missing, mismatched or unapproved confirmation denies trust', () => {
  const denied = [
    [{ localId, remoteId }, 'missing-confirmation'],
    [{ localId, remoteId, confirmation: null }, 'missing-confirmation'],
    [{ localId, remoteId, confirmation: '' }, 'missing-confirmation'],
    [{ localId, remoteId, confirmation: localId }, 'confirmation-mismatch'],
    [{ localId, remoteId, confirmation: 'OTHER-DEVICE' }, 'confirmation-mismatch'],
    [{ localId, remoteId, confirmation: { remoteId: 'OTHER-DEVICE' } }, 'confirmation-mismatch'],
    [{ localId, remoteId, confirmation: { remoteId, localId: 'OTHER' } }, 'confirmation-mismatch'],
    [{ localId, remoteId, confirmation: { remoteId, approved: false } }, 'confirmation-not-approved'],
    [{ localId, remoteId, confirmation: { remoteId, confirm: false } }, 'confirmation-not-approved'],
    [{ localId, remoteId, confirmation: 42 }, 'malformed-confirmation'],
    [{ localId, remoteId, confirmation: ['REMOTE-DEVICE-9F3A'] }, 'malformed-confirmation']
  ];
  for (const [input, reason] of denied) {
    const out = trustedPairing(input);
    assert.equal(out.trusted, false);
    assert.equal(out.reason, reason);
    assert.equal(out.localId, localId);
    assert.equal(out.remoteId, remoteId);
    assert.equal(out.confirmedRemoteId, null);
    assert.match(out.stamp, /NOT PROVEN/);
    assert.equal('auto_trust' in out, false);
  }
});

test('trustedPairing: invalid identities and malformed input fail closed', () => {
  const cases = [
    [{ remoteId, confirmation: remoteId }, 'invalid-local-id'],
    [{ localId: '', remoteId, confirmation: remoteId }, 'invalid-local-id'],
    [{ localId: 7, remoteId, confirmation: remoteId }, 'invalid-local-id'],
    [{ localId: '   ', remoteId, confirmation: remoteId }, 'invalid-local-id'],
    [{ localId, confirmation: remoteId }, 'invalid-remote-id'],
    [{ localId, remoteId: '', confirmation: '' }, 'invalid-remote-id'],
    [{ localId, remoteId: {}, confirmation: remoteId }, 'invalid-remote-id'],
    [{ localId, remoteId: localId, confirmation: localId }, 'self-pairing']
  ];
  for (const [input, reason] of cases) {
    const out = trustedPairing(input);
    assert.equal(out.trusted, false);
    assert.equal(out.reason, reason);
    assert.equal(out.confirmedRemoteId, null);
  }

  for (const input of [undefined, null, 42, 'x', []]) {
    const out = trustedPairing(input);
    assert.deepStrictEqual(out, {
      trusted: false,
      reason: 'malformed-input',
      localId: null,
      remoteId: null,
      confirmedRemoteId: null,
      stamp: 'NOT PROVEN — advisory, not a validated outcome'
    });
  }
});
