// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
// Trace: HUX-BUILD-M-03-20261129
// NOT PROVEN — advisory, not a validated outcome
//
// Zero-dependency declarative host. The only imports are the runtime's
// bootHux and its fixed STAMP; every primitive body stays in the engine and is
// reached through data-hux-* attributes. No fetch, no network, no analytics,
// no storage, no clock, no build step, no framework. The single DOM change
// authored here is revealing the control region and updating a status line
// with textContent; all result rendering is done by the runtime's adapters.

import { bootHux, STAMP } from '../../engine/js/runtime.js';

const labRoot = document.getElementById('lab-root');
const controlZone = document.getElementById('control-zone');
const controlButton = document.getElementById('enable-control');
const controlNote = document.getElementById('control-note');
const labStamp = document.getElementById('lab-stamp');

// The visible page stamp is the runtime's own fixed literal, never a variant.
if (labStamp) labStamp.textContent = STAMP;

// The one boot call. Restricting the root to the default-arm section is what
// keeps every labelled negative control absent until a person asks for it.
const lab = bootHux(labRoot);

let controlBooted = false;

function enableControlArm() {
  if (!controlZone) return;
  controlZone.hidden = false;
  if (!controlBooted) {
    // Explicit user action only: mount the control hosts that were already
    // present but inert inside the hidden control region.
    bootHux(controlZone);
    controlBooted = true;
  }
  if (controlNote) {
    controlNote.textContent =
      'Negative-control arm mounted by explicit action — advisory only, not a measurement. ' + STAMP;
  }
  if (controlButton) {
    controlButton.disabled = true;
    controlButton.textContent = 'Negative-control arm enabled';
  }
}

if (controlButton) controlButton.addEventListener('click', enableControlArm);

// Kept local and inert: no value is measured, scored or emitted anywhere.
void lab;
