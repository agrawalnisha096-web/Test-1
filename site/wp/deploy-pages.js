/* Mosta Group: create or update all pages from the repo, through the WordPress REST API.
   Run in the browser console (or by Claude in Chrome) on any mostagroup.com/wp-admin page while logged in as an Administrator.
   Every file is fetched from jsDelivr pinned to one commit and checked against its SHA-256 before anything is saved. */
(async () => {
  const COMMIT = '__COMMIT__';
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
