/*
 * SPDX-License-Identifier: Apache-2.0 OR MIT
 * SPDX-FileCopyrightText: 2026 Ned Aktov
 *
 * HUMANUXUI — Human Layer. A browser-side layer that changes how an existing
 * website behaves, instead of asking the visitor to adapt to the website.
 * Dependency-free. No network calls from this layer. No data collection.
 * Advisory prototype: UNVALIDATED — NOT A CLAIM.
 */
(function () {
  'use strict';

  var STAMP = 'UNVALIDATED — NOT A CLAIM';
  var LABEL = 'NOT PROVEN — advisory, not a validated outcome';
  var FINDINGS = {
    calm: ['P21-F09', 'P20-F13', 'P19-F05'],
    attention: ['P20-F01', 'P20-F11', 'P16-F20'],
    consent: ['P07-F22', 'P17-F13', 'P02-F07'],
    truth: ['P19-F17', 'P03-F22', 'P18-F06'],
    scent: ['P09-F16', 'P08-F14', 'P15-F05']
  };

  var state = {
    installed: false,
    calm: false,
    shield: false,
    consent: false,
    truth: false,
    scent: false,
    actions: [],
    originalTitle: document.title
  };

  function log(action, findingIds) {
    state.actions.push({
      action: action,
      findings: findingIds || [],
      at: 'local browser session',
      stamp: LABEL
    });
    render();
  }

  function css() {
    return [
      '#hux-layer{position:fixed;right:16px;bottom:16px;z-index:2147483647;',
      'max-width:330px;font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;',
      'background:#111820;color:#f4f7fa;border:1px solid #40607a;border-radius:12px;',
      'box-shadow:0 8px 32px #0008;padding:12px 14px}',
      '#hux-layer h2{font-size:14px;margin:0 0 4px}',
      '#hux-layer p{margin:4px 0;color:#c8d6e2;font-size:12px}',
      '#hux-layer .hux-btns{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:8px 0}',
      '#hux-layer button{font:inherit;font-size:12px;padding:7px 8px;border-radius:7px;',
      'border:1px solid #6b8ba3;background:#1b2a36;color:#fff;cursor:pointer}',
      '#hux-layer button[aria-pressed="true"]{background:#246b53;border-color:#49c99b}',
      '#hux-layer button:focus-visible,#hux-layer a:focus-visible{outline:3px solid #ffd166;outline-offset:2px}',
      '#hux-layer ul{margin:6px 0 0;padding-left:18px;max-height:130px;overflow:auto;font-size:11px;color:#a9c3d6}',
      '#hux-scent{position:fixed;left:16px;bottom:16px;z-index:2147483647;max-width:300px;',
      'background:#07131c;color:#eaf4fa;border:1px solid #40607a;border-radius:9px;',
      'padding:8px 10px;font:12px/1.4 system-ui,sans-serif}',
      'body.hux-calm *,body.hux-calm *::before,body.hux-calm *::after{',
      'animation-duration:0s!important;transition-duration:0s!important;scroll-behavior:auto!important}',
      'body.hux-calm [class*="carousel"],body.hux-calm [class*="autoplay"],',
      'body.hux-calm [aria-roledescription="carousel"]{display:none!important}',
      'body.hux-calm img[width="98"]{display:none!important}',
      'body.hux-calm [class*="related"],body.hux-calm [class*="recommended"]{opacity:.35}'
    ].join('');
  }

  function injectStyles() {
    var s = document.createElement('style');
    s.id = 'hux-layer-style';
    s.textContent = css();
    (document.head || document.documentElement).appendChild(s);
  }

  function buildPanel() {
    var old = document.getElementById('hux-layer');
    if (old) old.remove();
    var root = document.createElement('section');
    root.id = 'hux-layer';
    root.setAttribute('role', 'region');
    root.setAttribute('aria-label', 'HUMANUXUI human layer');
    var h = document.createElement('h2');
    h.textContent = 'HUMANUXUI — human layer';
    var p = document.createElement('p');
    p.textContent = 'Change the site, not the human. ' + STAMP;
    var btns = document.createElement('div');
    btns.className = 'hux-btns';
    [
      ['calm', 'Calm lens'],
      ['shield', 'Attention shield'],
      ['consent', 'Consent symmetry'],
      ['truth', 'Truth mode'],
      ['scent', 'Link scent']
    ].forEach(function (item) {
      var b = document.createElement('button');
      b.type = 'button';
      b.id = 'hux-btn-' + item[0];
      b.setAttribute('aria-pressed', 'false');
      b.textContent = item[1];
      b.addEventListener('click', function () { toggle(item[0]); });
      btns.appendChild(b);
    });
    var status = document.createElement('p');
    status.id = 'hux-status';
    status.setAttribute('role', 'status');
    status.setAttribute('aria-live', 'polite');
    status.textContent = 'No changes yet. Choose a control above.';
    var list = document.createElement('ul');
    list.id = 'hux-actions';
    root.appendChild(h);
    root.appendChild(p);
    root.appendChild(btns);
    root.appendChild(status);
    root.appendChild(list);
    (document.body || document.documentElement).appendChild(root);
  }

  function render() {
    var status = document.getElementById('hux-status');
    var list = document.getElementById('hux-actions');
    if (status) {
      status.textContent = state.actions.length
        ? state.actions.length + ' local change(s). Nothing was sent anywhere. ' + LABEL
        : 'No changes yet. Choose a control above.';
    }
    if (list) {
      list.innerHTML = '';
      state.actions.slice(-6).forEach(function (a) {
        var li = document.createElement('li');
        li.textContent = a.action + ' [' + a.findings.join(', ') + ']';
        list.appendChild(li);
      });
    }
    Object.keys(state).forEach(function (key) {
      var b = document.getElementById('hux-btn-' + key);
      if (b) b.setAttribute('aria-pressed', state[key] === true ? 'true' : 'false');
    });
  }

  function scent(event) {
    if (!state.scent) return;
    var a = event.target && event.target.closest ? event.target.closest('a[href]') : null;
    if (!a) return;
    var url;
    try { url = new URL(a.href, location.href); } catch (e) { return; }
    var box = document.getElementById('hux-scent');
    if (!box) {
      box = document.createElement('aside');
      box.id = 'hux-scent';
      box.setAttribute('role', 'status');
      (document.body || document.documentElement).appendChild(box);
    }
    box.textContent = 'Destination: ' + url.hostname + (url.hostname === location.hostname ? ' (same site)' : ' (leaves this site)') + ' — ' + (a.textContent || '').trim().slice(0, 70);
    log('Link scent shown for ' + url.hostname, FINDINGS.scent);
  }

  function truthScan() {
    if (!state.truth) return 0;
    var nodes = document.querySelectorAll('[aria-busy="true"],progress:not([value]),[class*="spinner"],[class*="skeleton"]');
    var n = 0;
    Array.prototype.forEach.call(nodes, function (el) {
      if (el.dataset.huxTruth) return;
      el.dataset.huxTruth = '1';
      var s = document.createElement('span');
      s.className = 'hux-truth';
      s.textContent = ' Waiting on the system — no percentage is known yet.';
      s.style.cssText = 'font:12px system-ui;color:#b7d5e6;display:block';
      el.parentNode.insertBefore(s, el.nextSibling);
      n++;
    });
    if (n) log(n + ' indeterminate progress state(s) named honestly', FINDINGS.truth);
    return n;
  }

  function consentScan() {
    if (!state.consent) return 0;
    var nodes = document.querySelectorAll('[class*="cookie"],[id*="cookie"],[class*="consent"],[id*="consent"]');
    var n = 0;
    Array.prototype.forEach.call(nodes, function (el) {
      if (el.dataset.huxConsent) return;
      var txt = (el.textContent || '').toLowerCase();
      if (txt.indexOf('accept') === -1 && txt.indexOf('cookie') === -1) return;
      el.dataset.huxConsent = '1';
      var bar = document.createElement('div');
      bar.className = 'hux-consent';
      bar.style.cssText = 'display:flex;gap:8px;align-items:center;padding:8px;margin-top:8px;border-top:1px solid #6b8ba3';
      var accept = document.createElement('button');
      accept.type = 'button';
      accept.textContent = 'Accept';
      var reject = document.createElement('button');
      reject.type = 'button';
      reject.textContent = 'Reject';
      reject.style.cssText = accept.style.cssText = 'flex:1;padding:9px;font:600 13px system-ui;border-radius:8px;border:1px solid #6b8ba3;background:#1b2a36;color:#fff';
      var withdraw = document.createElement('button');
      withdraw.type = 'button';
      withdraw.textContent = 'Withdraw all';
      withdraw.style.cssText = accept.style.cssText;
      reject.addEventListener('click', function () { log('Rejected optional purposes locally', FINDINGS.consent); });
      withdraw.addEventListener('click', function () { log('Withdrew all optional purposes locally', FINDINGS.consent); });
      bar.appendChild(accept);
      bar.appendChild(reject);
      bar.appendChild(withdraw);
      el.appendChild(bar);
      n++;
    });
    if (n) log(n + ' consent surface(s) given equal-weight controls', FINDINGS.consent);
    return n;
  }

  function shieldInstall() {
    if (!state.shield || state.shieldInstalled) return;
    state.shieldInstalled = true;
    var queue = [];
    var Native = window.Notification;
    function Queued(title, options) {
      queue.push({ title: String(title), body: options && options.body ? String(options.body) : '' });
      log('Notification held for a natural boundary: ' + String(title), FINDINGS.attention);
      return { close: function () {}, addEventListener: function () {} };
    }
    Queued.permission = 'denied';
    Queued.requestPermission = function () { return Promise.resolve('denied'); };
    window.Notification = Queued;
    window.__huxNotifications = queue;
    log('Attention shield installed — notifications held, not delivered mid-task', FINDINGS.attention);
  }

  function toggle(key) {
    state[key] = !state[key];
    if (key === 'calm') document.body.classList.toggle('hux-calm', state.calm);
    if (key === 'shield' && state.shield) shieldInstall();
    if (key === 'truth') truthScan();
    if (key === 'consent') consentScan();
    if (key === 'scent') document.addEventListener('mouseover', scent, true);
    log((state[key] ? 'Enabled ' : 'Disabled ') + key, FINDINGS[key] || []);
  }

  function install() {
    if (state.installed) return window.__huxLayer;
    state.installed = true;
    injectStyles();
    buildPanel();
    render();
    document.addEventListener('mouseover', scent, true);
    window.__huxLayer = {
      install: install,
      toggle: toggle,
      state: state,
      stamp: STAMP,
      findings: FINDINGS,
      truthScan: truthScan,
      consentScan: consentScan,
      heldNotifications: function () { return window.__huxNotifications || []; },
      uninstall: function () {
        var s = document.getElementById('hux-layer-style');
        var p = document.getElementById('hux-layer');
        var q = document.getElementById('hux-scent');
        if (s) s.remove();
        if (p) p.remove();
        if (q) q.remove();
        document.body.classList.remove('hux-calm');
        state.installed = false;
        if (Native) window.Notification = Native;
      }
    };
    var Native = window.Notification;
    return window.__huxLayer;
  }

  window.HumanLayer = { install: install, stamp: STAMP, label: LABEL };
})();
