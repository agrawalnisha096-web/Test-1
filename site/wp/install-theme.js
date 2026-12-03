/* Mosta Group AI: install and activate the theme without downloading anything to this device.
   Run on any mostagroup.com/wp-admin page while logged in as an Administrator.
   Fetches the theme zip from jsDelivr (pinned commit), checks its SHA-256, then submits it through
   WordPress's own Upload Theme form (same as clicking Upload Theme → Install Now), then activates it. */
(async () => {
  const COMMIT = '__COMMIT__';
  const ZIP_SHA = '__ZIPSHA__';
  const url = `https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@${COMMIT}/site/wp/mosta-theme.zip`;
  const buf = await (await fetch(url)).arrayBuffer();
  const hex = [...new Uint8Array(await crypto.subtle.digest('SHA-256', buf))].map(b => b.toString(16).padStart(2, '0')).join('');
  if (hex !== ZIP_SHA) throw new Error('Theme zip hash mismatch, nothing installed.');

  // 1. Get the upload form's security nonce.
  const fr = await fetch('/wp-admin/theme-install.php?upload', { credentials: 'same-origin' });
  const formHtml = await fr.text();
  const doc = new DOMParser().parseFromString(formHtml, 'text/html');
  const form = doc.querySelector('form.wp-upload-form') || doc.querySelector('form[action*="upload-theme"]');
  if (!form) throw new Error(`Upload Theme form not found. The page loaded was ${fr.url} (status ${fr.status}). If that is wp-login.php, log in to wp-admin again and re-run.`);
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
    const r2 = await fetch(new URL(replace.getAttribute('href'), location.origin + '/wp-admin/').href, { credentials: 'same-origin' });
    const o2 = new DOMParser().parseFromString(await r2.text(), 'text/html');
    activate = o2.querySelector('a.activatelink, a[href*="action=activate"][href*="stylesheet=mosta"]');
  }

  // 3. Activate.
  let activated = false;
  if (activate) {
    await fetch(new URL(activate.getAttribute('href'), location.origin + '/wp-admin/').href, { credentials: 'same-origin' });
  }
  const themes = await (await fetch('/wp-admin/themes.php', { credentials: 'same-origin' })).text();
  const active = new DOMParser().parseFromString(themes, 'text/html').querySelector('.theme.active .theme-name');
  activated = !!active && /Mosta Group/.test(active.textContent);
  return `Install result: ${msg.slice(0, 400)}\nActive theme now: ${active ? active.textContent.trim() : 'unknown'}\nMosta theme active: ${activated ? 'YES' : 'NO'}`;
})();
