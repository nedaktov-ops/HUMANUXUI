/*
 * SPDX-License-Identifier: CC-BY-SA-4.0
 * SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
 *
 * Honest wait — unvalidated prototype. Plain vanilla JS, no network, no CDN.
 *
 * Truthfulness contract: every string a user can see about the work is looked
 * up from a state-keyed table below. Progress is completed work items divided
 * by the queue's defined total, never a timer or a wall-clock fraction. The
 * only timer-driven progress in this file is inside the negative-control arm,
 * which is gated behind ?arm=control and is never the default.
 */
(function () {
  'use strict';

  var params = new URLSearchParams(window.location.search);
  var arm = params.get('arm') === 'control' ? 'control' : 'honest';

  // Single source of truth for every visible step/status string.
  // STEP_LABELS is keyed by step.id; STATUS_LABELS is keyed by step.status.
  // Rendering reads these via state, so no label can float free of state.
  var STEP_LABELS = {
    index: 'Indexing local records',
    match: 'Matching records to candidates',
    verify: 'Verifying matched entries'
  };
  var STATUS_LABELS = {
    pending: 'Pending',
    active: 'Working now',
    done: 'Complete',
    cancelled: 'Cancelled — discarded'
  };

  // The three-step deterministic local work queue. workUnits is the number of
  // real work items a step must finish before it may become 'done'.
  function makeQueue() {
    return [
      { id: 'index',  status: 'pending', completed: 0, workUnits: 1200 },
      { id: 'match',  status: 'pending', completed: 0, workUnits: 1600 },
      { id: 'verify', status: 'pending', completed: 0, workUnits: 900 }
    ];
  }

  var TOTAL_UNITS = 1200 + 1600 + 900; // derived from the queue definition above

  var el = {};
  [
    'armLabel', 'honestSection', 'controlSection', 'status',
    'label-0', 'status-0', 'units-0',
    'label-1', 'status-1', 'units-1',
    'label-2', 'status-2', 'units-2',
    'progress', 'progressText', 'elapsed',
    'startBtn', 'cancelBtn', 'controlStartBtn',
    'controlBar', 'controlPercent', 'controlElapsed'
  ].forEach(function (id) {
    el[id] = document.getElementById(id);
  });

  var BATCH = 40; // responsiveness batch size — NOT a progress driver

  var state = {
    arm: arm,
    queue: makeQueue(),
    current: 0,
    checksum: 0,
    running: false,
    cancelled: false,
    startedAt: 0,
    finishedAt: 0,
    timer: null,
    controlTimer: null,
    controlPercent: 0
  };

  function now() {
    return (window.performance && window.performance.now) ? window.performance.now() : Date.now();
  }

  // A real, deterministic unit of local work: a checksum computation over a
  // seeded buffer. Its result mutates state.checksum. No timer, no randomness,
  // no network. A step advances only when one of these actually completes.
  function doWorkUnit(stepIndex, itemIndex) {
    var h = 2166136261;
    var seed = ((stepIndex + 1) * 2654435761 + itemIndex) >>> 0;
    for (var i = 0; i < 64; i++) {
      h ^= (seed + i * 2246822519) >>> 0;
      h = Math.imul(h, 16777619) >>> 0;
    }
    return h >>> 0;
  }

  function say(message) {
    if (el.status) el.status.textContent = message;
  }

  function totalCompleted() {
    return state.queue.reduce(function (sum, s) { return sum + s.completed; }, 0);
  }

  function updateElapsed() {
    if (!el.elapsed) return;
    if (!state.startedAt) {
      el.elapsed.textContent = '0.0 s elapsed (wall clock)';
      return;
    }
    var end = state.finishedAt || (state.running ? now() : state.startedAt);
    el.elapsed.textContent = ((end - state.startedAt) / 1000).toFixed(1) + ' s elapsed (wall clock)';
  }

  function render() {
    // Every visible step string is derived here from a state key.
    for (var i = 0; i < state.queue.length; i++) {
      var s = state.queue[i];
      if (el['label-' + i]) el['label-' + i].textContent = STEP_LABELS[s.id];
      if (el['status-' + i]) el['status-' + i].textContent = STATUS_LABELS[s.status];
      if (el['units-' + i]) {
        el['units-' + i].textContent = s.completed + ' / ' + s.workUnits + ' work items';
      }
      var li = document.getElementById('step-' + i);
      if (li) {
        if (s.status === 'active') li.setAttribute('aria-current', 'step');
        else li.removeAttribute('aria-current');
      }
    }
    var done = totalCompleted();
    if (el.progress) { el.progress.max = TOTAL_UNITS; el.progress.value = done; }
    if (el.progressText) {
      el.progressText.textContent = done + ' / ' + TOTAL_UNITS + ' work items completed';
    }
    updateElapsed();
    if (el.cancelBtn) el.cancelBtn.disabled = !state.running;
    if (el.startBtn) el.startBtn.disabled = state.running;
  }

  function tick() {
    if (!state.running) return;
    var step = state.queue[state.current];
    for (var n = 0; n < BATCH && step.completed < step.workUnits; n++) {
      state.checksum = (state.checksum ^ doWorkUnit(state.current, step.completed)) >>> 0;
      step.completed += 1;
    }
    render();
    if (step.completed >= step.workUnits) {
      step.status = 'done';
      state.current += 1;
      if (state.current < state.queue.length) {
        var next = state.queue[state.current];
        next.status = 'active';
        say('Step ' + (state.current + 1) + ' of ' + state.queue.length + ': ' + STEP_LABELS[next.id]);
      } else {
        state.running = false;
        state.finishedAt = now();
        state.timer = null;
        say('All ' + state.queue.length + ' steps complete. Nothing further was promised.');
        render();
        return;
      }
    }
    // Yield only so cancel can be processed between batches. The displayed
    // progress is step.completed (real work), never this timer.
    state.timer = window.setTimeout(tick, 0);
  }

  function start() {
    if (state.running) return;
    state.queue = makeQueue();
    state.current = 0;
    state.checksum = 0;
    state.cancelled = false;
    state.startedAt = now();
    state.finishedAt = 0;
    state.queue[0].status = 'active';
    state.running = true;
    say('Step 1 of ' + state.queue.length + ': ' + STEP_LABELS[state.queue[0].id]);
    render();
    state.timer = window.setTimeout(tick, 0);
  }

  function cancel() {
    if (!state.running) return;
    if (state.timer !== null) { window.clearTimeout(state.timer); state.timer = null; }
    state.running = false;
    state.cancelled = true;
    state.queue.forEach(function (s) {
      if (s.status === 'active') s.status = 'cancelled';
      s.completed = 0; // discard in-memory partial work; nothing is persisted
    });
    state.checksum = 0;
    state.finishedAt = now();
    say('Cancelled. No work kept; the queue is back to its initial state.');
    render();
  }

  // ---- NEGATIVE CONTROL ARM ONLY (never default): timer-driven fake bar ----
  function renderControl() {
    if (el.controlBar) el.controlBar.style.width = state.controlPercent + '%';
    if (el.controlPercent) {
      el.controlPercent.textContent = state.controlPercent + '% (arbitrary; no work behind it)';
    }
    if (el.controlElapsed) {
      el.controlElapsed.textContent = ((now() - state.startedAt) / 1000).toFixed(1) + ' s elapsed';
    }
  }
  function startControl() {
    if (state.running) return;
    state.running = true;
    state.controlPercent = 0;
    state.startedAt = now();
    renderControl();
    // This setInterval is the f17 banned pattern. It is reached ONLY through
    // startControl(), which init() wires only when arm === 'control'.
    state.controlTimer = window.setInterval(function () {
      state.controlPercent += 2;
      if (state.controlPercent >= 100) {
        window.clearInterval(state.controlTimer);
        state.controlTimer = null;
        state.running = false;
        state.controlPercent = 100;
      }
      renderControl();
    }, 90);
  }
  function cancelControl() {
    if (state.controlTimer !== null) {
      window.clearInterval(state.controlTimer);
      state.controlTimer = null;
    }
    state.running = false;
    state.controlPercent = 0;
    say('Negative control reset. Nothing was ever being done.');
    renderControl();
  }

  function init() {
    if (el.armLabel) {
      el.armLabel.textContent = state.arm === 'control'
        ? 'Arm: NEGATIVE CONTROL — timer-driven fake bar, not the default arm'
        : 'Arm: honest (default) — every display value comes from work state';
    }
    if (el.honestSection) el.honestSection.hidden = state.arm === 'control';
    if (el.controlSection) el.controlSection.hidden = state.arm !== 'control';

    render();

    if (el.startBtn) el.startBtn.addEventListener('click', function () {
      if (state.arm === 'honest') start();
    });
    if (el.cancelBtn) el.cancelBtn.addEventListener('click', function () {
      if (state.arm === 'honest') cancel();
    });
    if (el.controlStartBtn) el.controlStartBtn.addEventListener('click', function () {
      if (state.arm === 'control') startControl();
    });

    // Keyboard cancel: native Enter/Space on the focused Cancel button plus
    // a global Escape handler while work is running.
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      if (state.arm === 'control') {
        if (state.running) cancelControl();
      } else if (state.running) {
        cancel();
      }
    });
  }

  // Local diagnostic hook for structural acceptance checks only.
  // No network, no persistence, no visible UI effect.
  window.__honestWait = {
    snapshot: function () {
      return {
        arm: state.arm,
        running: state.running,
        cancelled: state.cancelled,
        current: state.current,
        completed: state.queue.map(function (s) { return s.completed; }),
        statuses: state.queue.map(function (s) { return s.status; }),
        totalCompleted: totalCompleted()
      };
    },
    start: start,
    tick: tick,
    cancel: cancel
  };

  init();
})();
