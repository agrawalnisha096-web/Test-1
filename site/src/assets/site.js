/* Mosta Group site script: menu, attribution capture, forms, tracking hooks, home picker, scorecard. */
(function () {
  document.documentElement.classList.add('js');

  /* Freshness: if this page came from the browser cache and the site has a newer version, reload once */
  (function () {
    var m = document.querySelector('meta[name="mosta-rev"]');
    if (!m || !window.fetch) return;
    var nav = (performance.getEntriesByType && performance.getEntriesByType('navigation')[0]) || null;
    if (nav && nav.transferSize > 0) return;            // came from the network: already fresh
    var parts = m.content.split(':'), key = 'mg_rev_' + parts[0];
    try { if (sessionStorage.getItem(key)) return; } catch (e) { return; }
    fetch('/wp-json/mosta/v1/rev/' + parts[0], { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (j) {
      if (j && j.rev && j.rev !== parts[1]) { try { sessionStorage.setItem(key, '1'); } catch (e) {} location.reload(); }
    }).catch(function () {});
  })();
  window.dataLayer = window.dataLayer || [];
  var ROOT = document.documentElement.getAttribute('data-root') || '';
  var IDX = location.protocol === 'file:' ? 'index.html' : '';

  /* Mobile menu */
  var header = document.querySelector('.header');
  var burger = document.querySelector('.burger');
  if (burger && header) {
    burger.addEventListener('click', function () {
      var open = header.classList.toggle('open');
      document.documentElement.classList.toggle('menu-open', open);
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
  }
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (header && burger && header.classList.contains('open')) {
      header.classList.remove('open');
      document.documentElement.classList.remove('menu-open');
      burger.setAttribute('aria-expanded', 'false');
      burger.setAttribute('aria-label', 'Open menu');
      burger.focus();
    }
    document.querySelectorAll('.nav li.open').forEach(function (li) {
      li.classList.remove('open');
      var b = li.querySelector('button'); if (b) b.setAttribute('aria-expanded', 'false');
    });
  });

  /* Pages that shouldn't push the review (thank-you) */
  if (document.querySelector('[data-no-cta]')) document.body.classList.add('no-cta');

  /* Mobile bar: go to the form on this page instead of leaving it */
  var mcta = document.querySelector('[data-mbar-cta]');
  var firstForm = document.querySelector('main form.lead-form');
  if (mcta && firstForm) { mcta.setAttribute('href', '#' + firstForm.id); mcta.textContent = 'Book free review'; }
  document.querySelectorAll('.nav button.top').forEach(function (b) {
    b.addEventListener('click', function () {
      var li = b.parentElement, open = li.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) document.querySelectorAll('.nav li.open').forEach(function (o) {
        if (o !== li) { o.classList.remove('open'); var ob = o.querySelector('button'); if (ob) ob.setAttribute('aria-expanded', 'false'); }
      });
    });
  });
  /* Desktop: close an open panel when clicking elsewhere */
  document.addEventListener('click', function (e) {
    if (e.target.closest('.nav') || (header && header.classList.contains('open'))) return;
    document.querySelectorAll('.nav li.open').forEach(function (o) { o.classList.remove('open'); var ob = o.querySelector('button'); if (ob) ob.setAttribute('aria-expanded', 'false'); });
  });
  /* Mark where we are in the menu */
  (function () {
    var here = location.pathname.replace(/index\.html$/, '');
    document.querySelectorAll('.nav a[href]').forEach(function (a) {
      var p = new URL(a.getAttribute('href'), location.href).pathname.replace(/index\.html$/, '');
      if (p === here && p !== '/') {
        a.setAttribute('aria-current', 'page');
        var top = a.closest('li.has-menu'); if (top) top.classList.add('current');
      }
    });
    var sect = here.split('/').filter(Boolean)[0];
    if (sect) document.querySelectorAll('.nav li.has-menu').forEach(function (li) {
      var all = li.querySelector('.mm-all'); if (!all) return;
      var hp = new URL(all.getAttribute('href'), location.href).pathname.split('/').filter(Boolean)[0];
      if (hp === sect) li.classList.add('current');
    });
  })();

  /* Attribution: keep click IDs and UTMs for 90 days */
  var KEYS = ['gclid', 'gbraid', 'wbraid', 'li_fat_id', 'fbclid', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'];
  var store = {};
  try { store = JSON.parse(localStorage.getItem('mg_attr') || '{}'); } catch (e) { store = {}; }
  var params = new URLSearchParams(location.search), changed = false;
  KEYS.forEach(function (k) { var v = params.get(k); if (v) { store[k] = v.slice(0, 200); changed = true; } });
  if (changed || !store.landing_page) { if (!store.landing_page) store.landing_page = location.pathname; store.ts = Date.now(); }
  if (store.ts && Date.now() - store.ts > 90 * 864e5) store = { landing_page: location.pathname, ts: Date.now() };
  try { localStorage.setItem('mg_attr', JSON.stringify(store)); } catch (e) {}

  /* Google Ads conversions (tag and labels come from Settings → Mosta Group AI) */
  var ADS = window.MOSTA_ADS || null;
  var conv = function (label, extra) {
    if (!ADS || !label || typeof window.gtag !== 'function') return;
    var p = { send_to: ADS.id + '/' + label }; for (var k in (extra || {})) p[k] = extra[k];
    window.gtag('event', 'conversion', p);
  };

  /* Phone clicks */
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="tel:"]');
    if (a) { window.dataLayer.push({ event: 'phone_click', link_location: a.getAttribute('data-loc') || 'page' }); conv(ADS && ADS.call); }
  });

  /* Lead conversion: fires once, on the thank-you page, only after a real form submit (with enhanced conversions) */
  if (document.querySelector('[data-no-cta]')) {
    var lead = null;
    try { lead = JSON.parse(sessionStorage.getItem('mg_lead') || 'null'); sessionStorage.removeItem('mg_lead'); } catch (e) {}
    if (lead) {
      var ph = (lead.phone || '').replace(/[^\d+]/g, '');
      if (/^0\d{8,9}$/.test(ph)) ph = '+61' + ph.slice(1);
      var ud = {}; if (lead.email) ud.email = lead.email.toLowerCase(); if (/^\+\d{8,15}$/.test(ph)) ud.phone_number = ph;
      if (typeof window.gtag === 'function' && (ud.email || ud.phone_number)) window.gtag('set', 'user_data', ud);
      conv(ADS && ADS.lead, { transaction_id: lead.id });
      if (window.MOSTA_META && typeof window.fbq === 'function') window.fbq('track', 'Lead', {}, { eventID: 'lead-' + (lead.id || Date.now()) });
    }
  }

  /* Cookie notice (opt-out): shown when any ad tag is on (Google Ads, Meta Pixel, LinkedIn Insight Tag) */
  var TRACKING = !!(ADS || window.MOSTA_META || window.MOSTA_LI);
  var applyConsent = function (v) {
    var g = v === 'denied' ? 'denied' : 'granted';
    if (typeof window.gtag === 'function') window.gtag('consent', 'update', { ad_storage: g, ad_user_data: g, ad_personalization: g, analytics_storage: g });
    if (typeof window.fbq === 'function') window.fbq('consent', v === 'denied' ? 'revoke' : 'grant');
  };
  var showNotice = function () {
    if (document.querySelector('.cookie')) return;
    var bar = document.createElement('div');
    bar.className = 'cookie'; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Cookie notice');
    var who = [ADS ? 'Google' : '', window.MOSTA_META ? 'Meta' : '', window.MOSTA_LI ? 'LinkedIn' : ''].filter(Boolean);
    var names = who.length > 1 ? who.slice(0, -1).join(', ') + ' and ' + who[who.length - 1] : who[0];
    bar.innerHTML = '<p>We use cookies from ' + names + ' to measure our ads and show them to past visitors. <a href="/privacy/">Privacy</a></p><div class="cookie-btns"><button type="button" class="btn btn-ghost" data-c="denied">Decline</button><button type="button" class="btn btn-primary" data-c="granted">OK</button></div>';
    document.body.appendChild(bar);
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-c]'); if (!b) return;
      var v = b.getAttribute('data-c');
      try { localStorage.setItem('mg_consent', v); } catch (e2) {}
      applyConsent(v);
      bar.remove();
    });
  };
  var choice = null;
  try { choice = localStorage.getItem('mg_consent'); } catch (e) {}
  if (TRACKING && !choice) showNotice();
  document.addEventListener('click', function (e) {
    var l = e.target.closest('[data-cookie-settings]'); if (!l) return;
    e.preventDefault(); showNotice();
  });

  /* Forms */
  document.querySelectorAll('form.lead-form').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var err = form.querySelector('.form-error');
      var job = form.querySelector('[name=job]'), name = form.querySelector('[name=name]'), contact = form.querySelector('[name=contact]');
      var msg = '', bad = null;
      [job, name, contact].forEach(function (f) { if (f) f.removeAttribute('aria-invalid'); });
      if (job && !job.value.trim()) { msg = 'Tell us the job, one line is enough.'; bad = job; }
      else if (name && !name.value.trim()) { msg = 'Please add your name.'; bad = name; }
      else if (contact) {
        var v = contact.value.trim(), isEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v), digits = v.replace(/[^\d+]/g, '');
        if (!isEmail && digits.length < 8) { msg = 'Please add an email address or a mobile number.'; bad = contact; }
      }
      if (msg) { if (err) { err.textContent = msg; err.hidden = false; } if (bad) { bad.setAttribute('aria-invalid', 'true'); bad.focus(); } return; }
      if (err) err.hidden = true;
      var data = { page: location.pathname, problem: form.getAttribute('data-problem') || '' };
      KEYS.concat(['landing_page']).forEach(function (k) { if (store[k]) data[k] = store[k]; });
      Object.keys(data).forEach(function (k) {
        var h = form.querySelector('input[type=hidden][name="' + k + '"]');
        if (!h) { h = document.createElement('input'); h.type = 'hidden'; h.name = k; form.appendChild(h); }
        h.value = data[k];
      });
      var c = contact ? contact.value.trim() : '';
      var lead = { email: /@/.test(c) ? c : '', phone: /@/.test(c) ? '' : c, id: 'mg-' + Date.now() };
      try { sessionStorage.setItem('mg_lead', JSON.stringify(lead)); } catch (e2) {}
      var M = window.MOSTA || null;
      var done = function () {
        window.dataLayer.push({ event: 'generate_lead', form_location: form.getAttribute('data-loc') || 'page', problem: data.problem });
        location.href = M ? M.thankYou : ROOT + 'thank-you/' + IDX;
      };
      if (!M || !M.leadUrl) { done(); return; }
      var payload = {};
      new FormData(form).forEach(function (v, k) { payload[k] = v; });
      Object.keys(data).forEach(function (k) { payload[k] = data[k]; });
      payload.loc = form.getAttribute('data-loc') || '';
      var btn = form.querySelector('button[type=submit]'); if (btn) { btn.disabled = true; btn.textContent = 'Sending\u2026'; }
      fetch(M.leadUrl, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload), credentials: 'same-origin' })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.ok) throw new Error(j.message || 'failed'); }); })
        .then(done)
        .catch(function () {
          if (btn) { btn.disabled = false; btn.textContent = 'Try again'; }
          if (err) { err.textContent = 'Sorry, that didn\u2019t send. Please try again, or call us.'; err.hidden = false; }
        });
    });
  });


  /* Count-up numbers (home hook card) */
  document.querySelectorAll('[data-count]').forEach(function (el) {
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    if (!el.offsetParent) return;
    var end = +el.getAttribute('data-count'), pre = el.getAttribute('data-pre') || '', suf = el.getAttribute('data-suf') || '', t0 = null, dur = 1100;
    function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = pre + Math.round(end * e) + suf; if (k < 1) requestAnimationFrame(step); }
    el.textContent = pre + '0' + suf; requestAnimationFrame(step);
  });

  /* Dashboard tabs */
  document.querySelectorAll('[data-tabs]').forEach(function (box) {
    var btns = box.querySelectorAll('.tabs button'), panes = box.querySelectorAll('.shot');
    var pick = function (i, focus) {
      btns.forEach(function (x, j) { x.setAttribute('aria-selected', i === j ? 'true' : 'false'); x.tabIndex = i === j ? 0 : -1; });
      panes.forEach(function (p, j) { p.hidden = i !== j; });
      if (focus) btns[i].focus();
    };
    btns.forEach(function (b, i) {
      b.addEventListener('click', function () { pick(i); });
      b.addEventListener('keydown', function (e) {
        var n = btns.length, k = e.key;
        var t = k === 'ArrowRight' ? (i + 1) % n : k === 'ArrowLeft' ? (i - 1 + n) % n : k === 'Home' ? 0 : k === 'End' ? n - 1 : -1;
        if (t >= 0) { e.preventDefault(); pick(t, true); }
      });
    });
  });

  /* Cost of manual work calculator */
  document.querySelectorAll('[data-calc]').forEach(function (c) {
    var f = function (n) { return Math.round(n).toLocaleString('en-AU'); };
    var run = function () {
      var p = +c.querySelector('[name=people]').value || 0, h = +c.querySelector('[name=hours]').value || 0, r = +c.querySelector('[name=rate]').value || 0;
      var hrs = p * h * 46, cost = hrs * r;
      c.querySelector('[data-o=cost]').textContent = 'A$' + f(cost);
      c.querySelector('[data-o=hrs]').textContent = f(hrs) + ' hours a year, about ' + (hrs / (38 * 46)).toFixed(1) + ' of a full-time role';
      c.querySelector('[data-o=ten]').textContent = 'A$' + f(cost / 10);
    };
    var sent = false;
    c.addEventListener('input', function () {
      run();
      if (!sent && window.MOSTA_META && typeof window.fbq === 'function') { sent = true; window.fbq('trackCustom', 'CalculatorUsed'); }
    });
    run();
  });

  /* Home problem picker: all six cards are in the HTML; this only switches which one shows */
  var chips = document.querySelectorAll('.chip');
  if (chips.length) {
    var show = function (id) {
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-id') === id ? 'true' : 'false'); });
      document.querySelectorAll('.pcard').forEach(function (p) {
        var on = p.id === 'pc-' + id; p.hidden = !on;
        if (on) document.querySelectorAll('form.lead-form').forEach(function (f) { f.setAttribute('data-problem', p.getAttribute('data-problem')); });
      });
    };
    chips.forEach(function (c) { c.addEventListener('click', function () { show(c.getAttribute('data-id')); }); });
  }

  /* Scorecard */
  var quiz = document.getElementById('quiz');
  if (quiz) {
    var total = quiz.querySelectorAll('fieldset').length * 2;
    var update = function () {
      var s = 0, answered = 0;
      quiz.querySelectorAll('input:checked').forEach(function (i) { s += +i.value; answered++; });
      document.getElementById('score').textContent = s;
      document.getElementById('answered').textContent = answered;
      document.getElementById('meter').style.width = (s / total * 100) + '%';
      var band = s <= 7 ? ['Start with the basics', 'Get your processes and data in order first. The free review will show the one step that unlocks the rest.']
        : s <= 14 ? ['Ready for a first pilot', 'You have enough in place to prove AI on one process. Let’s pick the one that pays back fastest.']
        : ['Ready to scale', 'You’re ahead of most. The gains now come from building AI into more processes, safely.'];
      document.getElementById('band').textContent = answered ? band[0] : 'Answer the questions to see your result';
      document.getElementById('band-text').textContent = answered ? band[1] : '';
      document.querySelectorAll('form.lead-form').forEach(function (f) { f.setAttribute('data-problem', 'Scorecard ' + s + '/' + total); });
    };
    quiz.addEventListener('change', update); update();
  }
})();
