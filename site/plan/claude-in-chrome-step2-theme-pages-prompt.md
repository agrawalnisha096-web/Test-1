# Step 2: install the Mosta theme and create the pages, no downloads needed (2 Dec 2026)

Paste into Claude in Chrome while logged in to the mostagroup.com WordPress admin.

---

You're working in the mostagroup.com WordPress admin. Do only the steps below. Do NOT click "Launch My Site", do NOT turn off Coming Soon, do not install or remove plugins, do not change other settings, and do not enter payment details or accept any terms. If anything asks for a purchase or an agreement, stop and tell me.

1. Install and activate the Mosta Group AI theme. Stay on any wp-admin page (for example Dashboard) and run this JavaScript in the page exactly as written. It fetches the theme zip from jsDelivr at a fixed commit, checks its SHA-256, and submits it through WordPress's own Upload Theme form, then activates it. Nothing is downloaded to this device. Report the text it returns.

```js
/* Mosta Group AI: install and activate the theme without downloading anything to this device.
   Run on any mostagroup.com/wp-admin page while logged in as an Administrator.
   Fetches the theme zip from jsDelivr (pinned commit), checks its SHA-256, then submits it through
   WordPress's own Upload Theme form (same as clicking Upload Theme → Install Now), then activates it. */
(async () => {
  const COMMIT = '349fec64807834db8c3514fa87365c74decce967';
  const ZIP_SHA = 'e8bfe74caeff109ed62e5a94b71fa5df6a62bd41430d73866aa51075f16ec3bd';
  const url = `https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@${COMMIT}/site/wp/mosta-theme.zip`;
  const buf = await (await fetch(url)).arrayBuffer();
  const hex = [...new Uint8Array(await crypto.subtle.digest('SHA-256', buf))].map(b => b.toString(16).padStart(2, '0')).join('');
  if (hex !== ZIP_SHA) throw new Error('Theme zip hash mismatch, nothing installed.');

  // 1. Get the upload form's security nonce.
  const formHtml = await (await fetch('/wp-admin/theme-install.php?upload', { credentials: 'same-origin' })).text();
  const doc = new DOMParser().parseFromString(formHtml, 'text/html');
  const form = doc.querySelector('form.wp-upload-form') || doc.querySelector('form[action*="upload-theme"]');
  if (!form) throw new Error('Upload Theme form not found. Is theme upload allowed for this user?');
  const fd = new FormData();
  form.querySelectorAll('input[type=hidden]').forEach(i => fd.append(i.name, i.value));
  fd.append('themezip', new Blob([buf], { type: 'application/zip' }), 'mosta-theme.zip');
  fd.append('install-theme-submit', 'Install Now');

  // 2. Upload and install (WordPress shows its normal result page; we read it).
  const action = new URL(form.getAttribute('action'), location.origin).href;
  const res = await fetch(action, { method: 'POST', body: fd, credentials: 'same-origin' });
  const out = new DOMParser().parseFromString(await res.text(), 'text/html');
  const msg = [...out.querySelectorAll('.wrap p')].map(p => p.textContent.trim()).filter(Boolean).join(' | ');
  let activate = out.querySelector('a.activatelink, a[href*="action=activate"][href*="stylesheet=mosta"]');
  const replace = out.querySelector('a[href*="overwrite=update-theme"]');
  if (!activate && replace) {
    // Theme already installed: WordPress offers "Replace active with uploaded". Follow it.
    const r2 = await fetch(replace.href, { credentials: 'same-origin' });
    const o2 = new DOMParser().parseFromString(await r2.text(), 'text/html');
    activate = o2.querySelector('a.activatelink, a[href*="action=activate"][href*="stylesheet=mosta"]');
  }

  // 3. Activate.
  let activated = false;
  if (activate) {
    await fetch(activate.href, { credentials: 'same-origin' });
  }
  const themes = await (await fetch('/wp-admin/themes.php', { credentials: 'same-origin' })).text();
  const active = new DOMParser().parseFromString(themes, 'text/html').querySelector('.theme.active .theme-name');
  activated = !!active && /Mosta Group/.test(active.textContent);
  return `Install result: ${msg.slice(0, 400)}\nActive theme now: ${active ? active.textContent.trim() : 'unknown'}\nMosta theme active: ${activated ? 'YES' : 'NO'}`;
})();
```

2. Open Appearance → Themes and confirm "Mosta Group AI" is the active theme. If it isn't, stop and tell me exactly what you see.

3. Settings → Mosta Group AI: ask me for these values, enter what I give you, leave the rest blank, then click Save Changes:
   - Lead email recipients (comma-separated)
   - Phone (as shown), and Phone (for dialling, e.g. +61...)
   - Public email
   - Leave "Street address", "CRM webhook URL" and "Google Tag Manager ID" blank for now.

4. Create the pages. On any wp-admin page, run this JavaScript exactly as written. It fetches each page from jsDelivr at a fixed commit, checks its SHA-256, creates or updates the page through the WordPress REST API, and sets the home page as the front page. Report the full list it returns.

```js
/* Mosta Group: create or update all pages from the repo, through the WordPress REST API.
   Run in the browser console (or by Claude in Chrome) on any mostagroup.com/wp-admin page while logged in as an Administrator.
   Every file is fetched from jsDelivr pinned to one commit and checked against its SHA-256 before anything is saved. */
(async () => {
  const COMMIT = '349fec64807834db8c3514fa87365c74decce967';
  const BASE = `https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@${COMMIT}/site/wp/build/`;
  const sha256 = async (t) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map(b => b.toString(16).padStart(2, '0')).join('');
  const nonce = (await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce', { credentials: 'same-origin' })).text()).trim();
  if (!/^[a-f0-9]{10}$/.test(nonce)) throw new Error('Could not get a REST nonce. Are you logged in to wp-admin?');
  const api = async (path, opts = {}) => {
    const r = await fetch('/wp-json/wp/v2/' + path, { credentials: 'same-origin', ...opts, headers: { 'X-WP-Nonce': nonce, 'Content-Type': 'application/json', ...(opts.headers || {}) } });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(`${path}: ${r.status} ${j.message || ''}`);
    return j;
  };
  const manifest = await (await fetch(BASE + 'pages.json')).json();
  const ids = {}; const report = [];
  for (const m of manifest) {
    const content = await (await fetch(BASE + m.file)).text();
    if (await sha256(content) !== m.sha256) { report.push([m.key, 'SKIPPED: hash mismatch']); continue; }
    const parent = m.parent ? ids[m.parent] : 0;
    if (m.parent && !parent) { report.push([m.key, 'SKIPPED: parent missing']); continue; }
    const found = (await api(`pages?slug=${encodeURIComponent(m.slug)}&status=publish,draft,private,pending&context=edit&per_page=20`)).filter(p => (p.parent || 0) === parent);
    const body = { title: m.title, slug: m.slug, parent, status: 'publish', content, template: '',
      meta: { mosta_title: m.seo_title, mosta_description: m.description, mosta_noindex: m.noindex } };
    const saved = found.length ? await api(`pages/${found[0].id}`, { method: 'POST', body: JSON.stringify(body) })
                               : await api('pages', { method: 'POST', body: JSON.stringify(body) });
    ids[m.key] = saved.id;
    report.push([m.key, (found.length ? 'updated' : 'created') + ' #' + saved.id, saved.link]);
  }
  if (ids.home) {
    await api('settings', { method: 'POST', body: JSON.stringify({ show_on_front: 'page', page_on_front: ids.home }) });
    report.push(['home', 'set as front page']);
  }
  console.table(report);
  return report.map(r => r.join(' | ')).join('\n');
})();
```

5. Check, while still logged in:
   - Pages → All Pages: how many pages, and are services / solutions / use-cases showing their child pages underneath?
   - Settings → Reading: "Your homepage displays" should now be "A static page" with Home as the homepage.
   - Open https://mostagroup.com/ and https://mostagroup.com/services/process-automation/: do they show the Mosta Group AI design (navy top bar, white header with the logo, a form on the right of the hero)? Report anything that looks broken, such as missing styles or images.
   - Submit the form on https://mostagroup.com/free-review/ once with: job "Test lead, please ignore", name "Test", email or mobile = the first lead recipient email. Does it go to the thank-you page? Then open the new "Leads" menu in wp-admin: is the lead there, and what does the "Emailed" column say?
   - Open https://mostagroup.com/wp-sitemap.xml: does it load and list pages?

6. In a logged-out view, confirm https://mostagroup.com/ still shows the Coming Soon page.

Report every result. Do not change anything else.
