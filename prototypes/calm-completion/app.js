/* SPDX-License-Identifier: CC-BY-SA-4.0 */
/* SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors */
(function () {
  'use strict';

  var STORAGE_KEY = 'calm-completion:note';
  var params = new URLSearchParams(window.location.search);
  var isControl = params.get('arm') === 'control';

  var form = document.getElementById('save-form');
  var formView = document.getElementById('form-view');
  var doneView = document.getElementById('done-view');
  var doneHeading = document.getElementById('done-heading');
  var note = document.getElementById('note');
  var status = document.getElementById('status');
  var armLabel = document.getElementById('arm-label');
  var stopButton = document.getElementById('stop-button');
  var factChanged = document.getElementById('fact-changed');
  var factSaved = document.getElementById('fact-saved');

  function announce(message) {
    status.textContent = message;
  }

  /* The arm is always named on screen. The verified arm is the default;
     the false-done arm is opt-in through ?arm=control and never otherwise. */
  armLabel.hidden = false;
  if (isControl) {
    document.body.classList.add('control-arm');
    armLabel.textContent = 'NEGATIVE CONTROL ARM — “done” is shown before the save is written or checked. This is never the default.';
  } else {
    armLabel.textContent = 'Verified arm — “done” is shown only after the saved note is read back and matched.';
  }

  function writeToStore(value) {
    try {
      window.localStorage.setItem(STORAGE_KEY, value);
      return true;
    } catch (err) {
      return false;
    }
  }

  function readFromStore() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (err) {
      return null;
    }
  }

  /* A done state is reachable only when the write succeeded AND the
     read-back returned the exact bytes that were written. */
  function verifiedSave(value) {
    if (!writeToStore(value)) {
      return false;
    }
    return readFromStore() === value;
  }

  function showDone(value, early) {
    factChanged.textContent = 'The note was recorded in this browser only.';
    factSaved.textContent = 'The saved text is: ' + value;
    formView.hidden = true;
    doneView.hidden = false;

    if (early) {
      /* Deliberate false completion for the control arm only. */
      announce('Done. Note saved.');
    } else {
      announce('Done. The note was saved and confirmed by read-back.');
    }
    doneHeading.focus();
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    var value = note.value;

    if (value.trim() === '') {
      announce('Nothing was saved. Enter a note first.');
      note.focus();
      return;
    }

    if (isControl) {
      /* False done first; the write is deferred and is not a condition
         of the done state. This arm exists only to be detectable. */
      showDone(value, true);
      window.setTimeout(function () {
        writeToStore(value);
      }, 600);
      return;
    }

    announce('Saving…');
    if (!verifiedSave(value)) {
      announce('Save could not be confirmed. Nothing is marked done.');
      return;
    }
    showDone(value, false);
  });

  stopButton.addEventListener('click', function () {
    stopButton.hidden = true;
    announce('Stopped. Nothing else is required.');
  });
}());
