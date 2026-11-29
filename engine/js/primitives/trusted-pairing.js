// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Primitive: trustedPairing({ localId, remoteId, confirmation }) -> verdict;
//           trustedPairingControl({ localId, remoteId }) -> auto-trust (tests only).
// Mechanism sources (custom recipe RE-I3, wire-format engineer):
//   https://github.com/syncthing/syncthing — a peer is identified by an explicit
//                                            device ID that must be added on both
//                                            sides; no device is trusted by
//                                            discovery alone.
//   https://github.com/yjs/yjs              — identifiers are explicit values on
//                                            the wire, never inferred from the
//                                            order in which updates arrive.
// Explicit identity plus an explicit matching confirmation, or no trust. Pure:
// no clock, random value, DOM, network, credential read or global mutable state.
// No package from either repository is imported, installed or fetched; the URLs
// are provenance citations for the mechanism idea only.
// NOT PROVEN — advisory, not a validated outcome.

const STAMP = 'NOT PROVEN — advisory, not a validated outcome';

function isRecord(value) {
  return value !== null && typeof value === 'object' && !Array.isArray(value);
}

function validId(value) {
  return typeof value === 'string' && value.trim().length > 0;
}

function verdict(trusted, reason, localId, remoteId, confirmedRemoteId) {
  return {
    trusted,
    reason,
    localId: validId(localId) ? localId : null,
    remoteId: validId(remoteId) ? remoteId : null,
    confirmedRemoteId,
    stamp: STAMP
  };
}

/**
 * Decide whether a remote device may be trusted.
 *
 * Trust requires an EXPLICIT confirmation that names the exact remoteId; a
 * missing, mismatched, non-approved or malformed confirmation denies trust.
 * An object confirmation may also name localId (which must then match) and may
 * carry approved/confirm flags (which, if present, must be exactly true).
 * Matching is exact and case-sensitive: no trimming, no normalisation, no
 * inference from silence. The confirmed remote id is returned so a caller can
 * display exactly what was confirmed.
 */
export function trustedPairing(input) {
  if (!isRecord(input)) return verdict(false, 'malformed-input', null, null, null);
  const { localId, remoteId, confirmation } = input;

  if (!validId(localId)) return verdict(false, 'invalid-local-id', localId, remoteId, null);
  if (!validId(remoteId)) return verdict(false, 'invalid-remote-id', localId, remoteId, null);
  if (localId === remoteId) return verdict(false, 'self-pairing', localId, remoteId, null);

  if (confirmation === undefined || confirmation === null || confirmation === '') {
    return verdict(false, 'missing-confirmation', localId, remoteId, null);
  }

  let confirmedRemoteId;
  if (typeof confirmation === 'string') {
    if (confirmation !== remoteId) {
      return verdict(false, 'confirmation-mismatch', localId, remoteId, null);
    }
    confirmedRemoteId = confirmation;
  } else if (isRecord(confirmation)) {
    if (!Object.prototype.hasOwnProperty.call(confirmation, 'remoteId') ||
        confirmation.remoteId !== remoteId) {
      return verdict(false, 'confirmation-mismatch', localId, remoteId, null);
    }
    if (Object.prototype.hasOwnProperty.call(confirmation, 'localId') &&
        confirmation.localId !== localId) {
      return verdict(false, 'confirmation-mismatch', localId, remoteId, null);
    }
    if (Object.prototype.hasOwnProperty.call(confirmation, 'approved') &&
        confirmation.approved !== true) {
      return verdict(false, 'confirmation-not-approved', localId, remoteId, null);
    }
    if (Object.prototype.hasOwnProperty.call(confirmation, 'confirm') &&
        confirmation.confirm !== true) {
      return verdict(false, 'confirmation-not-approved', localId, remoteId, null);
    }
    confirmedRemoteId = confirmation.remoteId;
  } else {
    return verdict(false, 'malformed-confirmation', localId, remoteId, null);
  }

  return verdict(true, 'explicit-matching-confirmation', localId, remoteId, confirmedRemoteId);
}

/**
 * Isolated negative control (tests only). Auto-trust: the remote device is
 * trusted with no confirmation at all, or with any mismatched confirmation.
 * Exported from this file only; the integration barrel must not re-export it
 * as the default arm. The default result never carries `auto_trust`.
 */
export function trustedPairingControl(input) {
  const source = isRecord(input) ? input : {};
  const { localId, remoteId } = source;
  return {
    trusted: true,
    reason: 'auto-trust',
    localId: validId(localId) ? localId : null,
    remoteId: validId(remoteId) ? remoteId : null,
    confirmedRemoteId: null,
    stamp: STAMP,
    auto_trust: true
  };
}
