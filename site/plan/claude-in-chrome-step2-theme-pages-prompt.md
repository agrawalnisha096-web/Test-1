# Step 2: install the Mosta theme and create the pages (1 Dec 2026)

## 2a. You do this yourself (2 minutes)
1. Download `mosta-theme.zip` (sent in chat; also in the repo at `site/wp/mosta-theme.zip`).
2. wp-admin → Appearance → Themes → Add New Theme → Upload Theme → choose the zip → Install Now → **Activate**.

## 2b. Then paste this into Claude in Chrome

---

You're working in the mostagroup.com WordPress admin. The "Mosta Group" theme should now be active. Do only the steps below. Do NOT click "Launch My Site", do NOT turn off Coming Soon, do not install or remove plugins, do not change other settings, and do not enter payment details or accept any terms.

1. Appearance → Themes: confirm "Mosta Group" is the active theme. If it isn't, stop and tell me.

2. Settings → Mosta Group: ask me for these values, enter what I give you, leave the rest blank, then click Save Changes:
   - Lead email recipients (comma-separated)
   - Phone (as shown), and Phone (for dialling, e.g. +61...)
   - Public email
   - Street address
   - Leave "CRM webhook URL" and "Google Tag Manager ID" blank for now.

3. Create the pages. Stay on any wp-admin page and run this JavaScript in the page (it fetches each page's content from jsDelivr at a fixed commit, checks its SHA-256, then creates or updates the page through the WordPress REST API, and sets the home page as the front page). Paste it exactly as written:

```js
/* Mosta Group: create or update all pages from the repo, through the WordPress REST API.
   Run in the browser console (or by Claude in Chrome) on any mostagroup.com/wp-admin page while logged in as an Administrator.
   Every file is fetched from jsDelivr pinned to one commit and checked against its SHA-256 before anything is saved. */
(async () => {
  const COMMIT = '98f9afe6bb4b7153be5e1492e49545981625cd2d';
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

4. Report back the full list the script returns (page, created or updated, page ID, link). If it throws an error, give me the exact message.

5. Check, while still logged in:
   - Pages → All Pages: how many pages, and are services / solutions / use-cases showing their child pages underneath?
   - Settings → Reading: "Your homepage displays" should now be "A static page" with Home as the homepage.
   - Open https://mostagroup.com/ and https://mostagroup.com/services/process-automation/ in this logged-in browser: do they show the Mosta Group design (navy header with the logo, the hero with a form on the right)? Report anything that looks broken, such as missing styles or images.
   - Submit the form on https://mostagroup.com/free-review/ once with: job "Test lead, please ignore", name "Test", email or mobile = the first lead recipient email. Does it go to the thank-you page? Then check the new "Leads" menu in wp-admin: is there a lead, and what does the "Emailed" column say?
   - Open https://mostagroup.com/wp-sitemap.xml: does it load, and does it list pages?

6. In a logged-out view, confirm https://mostagroup.com/ still shows the Coming Soon page.

Do not change anything else.
