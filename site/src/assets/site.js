/* Mosta Group site script: menu, attribution capture, forms, tracking hooks, home picker, scorecard. */
(function () {
  window.dataLayer = window.dataLayer || [];
  var ROOT = document.documentElement.getAttribute('data-root') || '';
  var IDX = location.protocol === 'file:' ? 'index.html' : '';

  /* Mobile menu */
  var header = document.querySelector('.header');
  var burger = document.querySelector('.burger');
  if (burger && header) {
    burger.addEventListener('click', function () {
      var open = header.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  document.querySelectorAll('.nav button.top').forEach(function (b) {
    b.addEventListener('click', function () {
      var li = b.parentElement, open = li.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  /* Attribution: keep click IDs and UTMs for 90 days */
  var KEYS = ['gclid', 'gbraid', 'wbraid', 'li_fat_id', 'fbclid', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'];
  var store = {};
  try { store = JSON.parse(localStorage.getItem('mg_attr') || '{}'); } catch (e) { store = {}; }
  var params = new URLSearchParams(location.search), changed = false;
  KEYS.forEach(function (k) { var v = params.get(k); if (v) { store[k] = v.slice(0, 200); changed = true; } });
  if (changed || !store.landing_page) { if (!store.landing_page) store.landing_page = location.pathname; store.ts = Date.now(); }
  if (store.ts && Date.now() - store.ts > 90 * 864e5) store = { landing_page: location.pathname, ts: Date.now() };
  try { localStorage.setItem('mg_attr', JSON.stringify(store)); } catch (e) {}

  /* Phone clicks */
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="tel:"]');
    if (a) window.dataLayer.push({ event: 'phone_click', link_location: a.getAttribute('data-loc') || 'page' });
  });

  /* Forms */
  document.querySelectorAll('form.lead-form').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var err = form.querySelector('.form-error');
      var job = form.querySelector('[name=job]'), name = form.querySelector('[name=name]'), contact = form.querySelector('[name=contact]');
      var msg = '';
      if (job && !job.value.trim()) msg = 'Tell us the job, one line is enough.';
      else if (name && !name.value.trim()) msg = 'Please add your name.';
      else if (contact) {
        var v = contact.value.trim(), isEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v), digits = v.replace(/[^\d+]/g, '');
        if (!isEmail && digits.length < 8) msg = 'Please add an email address or a mobile number.';
      }
      if (msg) { if (err) { err.textContent = msg; err.hidden = false; } return; }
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


  /* Dashboard tabs */
  document.querySelectorAll('[data-tabs]').forEach(function (box) {
    var btns = box.querySelectorAll('.tabs button'), panes = box.querySelectorAll('.shot');
    btns.forEach(function (b, i) {
      b.addEventListener('click', function () {
        btns.forEach(function (x, j) { x.setAttribute('aria-selected', i === j ? 'true' : 'false'); });
        panes.forEach(function (p, j) { p.hidden = i !== j; });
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
    c.addEventListener('input', run); run();
  });

  /* Home problem picker */
  var picker = document.getElementById('picker-data');
  if (picker) {
    var items = JSON.parse(picker.textContent), chips = document.querySelectorAll('.chip');
    var show = function (id) {
      var d = items.filter(function (x) { return x.id === id; })[0]; if (!d) return;
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-id') === id ? 'true' : 'false'); });
      document.querySelectorAll('[data-k]').forEach(function (el) { var k = el.getAttribute('data-k'); if (d[k] !== undefined) el.textContent = d[k]; });
      var rows = document.getElementById('pick-rows');
      rows.innerHTML = '';
      d.before.forEach(function (b, i) {
        var row = document.createElement('div'); row.className = 'row';
        var c1 = document.createElement('div'); c1.className = 'cell'; c1.textContent = b;
        var c2 = document.createElement('div'); c2.className = 'cell'; c2.textContent = d.after[i];
        row.appendChild(c1); row.appendChild(c2); rows.appendChild(row);
      });
      var link = document.getElementById('pick-link'); link.href = ROOT + d.url + IDX;
      document.querySelectorAll('form.lead-form').forEach(function (f) { f.setAttribute('data-problem', d.chip); });
    };
    chips.forEach(function (c) { c.addEventListener('click', function () { show(c.getAttribute('data-id')); }); });
    show(items[0].id);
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
