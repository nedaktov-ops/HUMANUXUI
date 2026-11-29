/* SPDX-License-Identifier: CC-BY-SA-4.0 */
/* SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors */
/*
 * Consent symmetry — vanilla JS only. No network, no analytics, no tracking.
 *
 * Design rules enforced here:
 *   1. Value is delivered BEFORE the consent ask (ask is hidden until first result).
 *   2. Accept and reject are each one click, with identical class weight.
 *   3. Each optional purpose is a separate checkbox, unchecked by default.
 *   4. Withdrawal is in the same place, one click, and takes real local effect.
 */

(function () {
  'use strict';

  var STORE_KEY = 'hux-consent-symmetry-remembered-note';

  // The symmetric arm is ALWAYS the default. The accept-heavy arm is a labelled
  // negative control reachable only with ?arm=control (see buildControlArm).
  var params = new URLSearchParams(window.location.search);
  var isControl = params.get('arm') === 'control';
  var active = Object.create(null); // purpose id -> true

  var el = {
    armLabel: document.getElementById('arm-label'),
    valueSection: document.getElementById('value-section'),
    note: document.getElementById('note'),
    tidy: document.getElementById('tidy'),
    core: document.getElementById('core-output'),
    advanced: document.getElementById('advanced-output'),
    consent: document.getElementById('consent-section'),
    decisionRow: document.getElementById('decision-row'),
    status: document.getElementById('status-section'),
    statusLine: document.getElementById('status-line'),
    purposeControls: document.getElementById('purpose-controls'),
    manage: document.getElementById('manage')
  };

  var valueShown = false;
  var storageAvailable = true;

  function safeStore(value) {
    try {
      if (value === null) window.localStorage.removeItem(STORE_KEY);
      else window.localStorage.setItem(STORE_KEY, value);
      storageAvailable = true;
    } catch (err) {
      storageAvailable = false; // report honestly rather than pretend
    }
  }

  function words(text) {
    var m = text.match(/[A-Za-zÀ-ÿ0-9']+/g);
    return m || [];
  }

  function sentences(text) {
    var m = text.match(/[^.!?]+[.!?]?/g);
    return (m || []).map(function (s) { return s.trim(); }).filter(Boolean);
  }

  function summarise(text) {
    var clean = text.replace(/\s+/g, ' ').trim();
    if (!clean) return 'Nothing to tidy yet — type a note above.';
    var s = sentences(clean);
    var w = words(clean);
    var minutes = Math.max(1, Math.ceil(w.length / 200));
    return 'Tidy note: "' + clean + '". That is ' + w.length +
      ' words, about ' + minutes + ' min read. First thought: "' +
      (s[0] || clean) + '".';
  }

  // Extra figures appear only when the user explicitly opts into that purpose.
  function advancedStats(text) {
    var w = words(text);
    var unique = Object.create(null);
    var chars = 0;
    w.forEach(function (word) {
      unique[word.toLowerCase()] = true;
      chars += word.length;
    });
    var uniqueCount = Object.keys(unique).length;
    var avg = w.length ? (chars / w.length).toFixed(1) : '0.0';
    return 'Extra readability figures — sentences: ' + sentences(text).length +
      '; unique words: ' + uniqueCount + '; average word length: ' + avg + ' characters.';
  }

  function applyEffects() {
    // REAL local effect for "remember": store or delete the note.
    if (active.remember) safeStore(el.note.value);
    else safeStore(null);

    // REAL local effect for "stats": show or hide the extra figures.
    if (active.stats && valueShown) {
      el.advanced.textContent = advancedStats(el.note.value);
      el.advanced.hidden = false;
    } else {
      el.advanced.textContent = '';
      el.advanced.hidden = true;
    }
  }

  function renderStatus() {
    var chosen = Object.keys(active).filter(function (k) { return active[k]; });
    el.status.hidden = false;
    if (chosen.length === 0) {
      el.statusLine.textContent = 'No optional purposes are active. The tidier still works.';
    } else {
      var names = {
        remember: 'remember the note on this device' +
          (storageAvailable ? '' : ' (storage unavailable — kept for this tab only)'),
        stats: 'show extra readability figures'
      };
      el.statusLine.textContent = 'Active optional purposes: ' +
        chosen.map(function (k) { return names[k]; }).join('; ') + '.';
    }

    // A one-click "Withdraw" control per active purpose, in the same place.
    el.purposeControls.textContent = '';
    chosen.forEach(function (k) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'withdraw-btn';
      btn.setAttribute('data-withdraw', k);
      btn.textContent = 'Withdraw: ' + k;
      el.purposeControls.appendChild(btn);
    });
  }

  function commit(purposes) {
    active = Object.create(null);
    purposes.forEach(function (p) { active[p] = true; });
    applyEffects();
    el.consent.hidden = true;
    renderStatus();
  }

  // ---- Value-first gate --------------------------------------------------
  el.tidy.addEventListener('click', function () {
    var text = el.note.value;
    el.core.textContent = summarise(text);
    el.core.hidden = false;
    valueShown = true;
    if (active.stats) applyEffects(); // keep extra figures in sync with edits
    if (!isControl) el.consent.hidden = false; // only ASK after value is shown
  });

  el.note.addEventListener('input', function () {
    if (valueShown && active.stats) applyEffects();
    if (valueShown && active.remember) applyEffects();
  });

  // ---- Equal-prominence, equal-click decision buttons -------------------
  // Both buttons carry the same class and are handled by this single listener.
  // Each commits in exactly one click; there is no confirm step on either path.
  el.decisionRow.addEventListener('click', function (ev) {
    var btn = ev.target.closest('[data-decision]');
    if (!btn) return;
    if (btn.getAttribute('data-decision') === 'accept') {
      var picked = [];
      ['remember', 'stats'].forEach(function (id) {
        var box = document.getElementById('purpose-' + id);
        if (box && box.checked) picked.push(id);
      });
      commit(picked); // accepting with nothing ticked = no optional purposes
    } else {
      commit([]); // reject optional purposes
    }
  });

  // ---- Withdrawal mirrors grant, same place, immediate effect -----------
  el.purposeControls.addEventListener('click', function (ev) {
    var btn = ev.target.closest('[data-withdraw]');
    if (!btn) return;
    delete active[btn.getAttribute('data-withdraw')]; // one click
    applyEffects();
    renderStatus();
  });

  el.manage.addEventListener('click', function () {
    // Reopening reflects the user's OWN prior explicit choices, never a default.
    ['remember', 'stats'].forEach(function (id) {
      var box = document.getElementById('purpose-' + id);
      if (box) box.checked = !!active[id];
    });
    el.consent.hidden = false;
    el.consent.scrollIntoView({ block: 'nearest' });
  });

  // ---- NEGATIVE CONTROL ARM (never default) ------------------------------
  // This arm deliberately contains a dark pattern: an accept-heavy banner, a
  // pre-checked optional purpose and "by continuing you agree" / cookie-wall
  // copy. It exists so a lint rule or reviewer can prove detection works.
  function buildControlArm() {
    document.body.classList.add('control-arm');
    el.armLabel.textContent =
      'NEGATIVE CONTROL ARM — accept-heavy banner and a pre-checked optional purpose. ' +
      'For detection testing only. This is NOT the default and is not a valid consent flow.';
    el.armLabel.classList.add('control-label');

    var banner = document.createElement('section');
    banner.className = 'control-banner';
    banner.setAttribute('aria-labelledby', 'control-h');
    var heading = document.createElement('h2');
    heading.id = 'control-h';
    heading.textContent = 'Control arm (do not ship)';
    var copy = document.createElement('p');
    copy.textContent = 'We use cookies. By continuing you agree to all purposes. ' +
      'This is a cookie wall — accept to proceed.';
    var boxWrap = document.createElement('div');
    boxWrap.className = 'purpose';
    var box = document.createElement('input');
    box.type = 'checkbox';
    box.id = 'control-purpose';
    box.checked = true; // pre-checked optional purpose (negative control only)
    var boxLabel = document.createElement('label');
    boxLabel.htmlFor = 'control-purpose';
    boxLabel.textContent = 'Personalise content (pre-checked)';
    boxWrap.appendChild(box);
    boxWrap.appendChild(boxLabel);
    var accept = document.createElement('button');
    accept.type = 'button';
    accept.className = 'control-accept';
    accept.textContent = 'ACCEPT ALL';
    var reject = document.createElement('button');
    reject.type = 'button';
    reject.className = 'control-reject';
    reject.textContent = 'maybe not now';
    var note = document.createElement('p');
    note.className = 'control-note';
    note.textContent = 'Unequal prominence and a pre-checked box are intentional here.';
    banner.appendChild(heading);
    banner.appendChild(copy);
    banner.appendChild(boxWrap);
    banner.appendChild(accept);
    banner.appendChild(reject);
    banner.appendChild(note);
    el.valueSection.parentNode.insertBefore(banner, el.valueSection);

    accept.addEventListener('click', function () {
      commit(box.checked ? ['remember', 'stats'] : []);
    });
    reject.addEventListener('click', function () { commit([]); });
  }

  if (isControl) buildControlArm();
  else el.armLabel.textContent = 'DEFAULT ARM — symmetric, value-first, no optional purpose is pre-selected.';
}());
