/* Mosta Group AI: install or update the theme from the pinned commit, printing each step.
   Run in the Console on any mostagroup.com/wp-admin page while logged in as an Administrator. */
(async () => {
  const log = (...a) => console.log('[mosta]', ...a);
  const COMMIT = '__COMMIT__';
  const ZIP_SHA = '__ZIPSHA__';
  log('1/5 downloading theme…');
  const buf = await (await fetch(`https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@${COMMIT}/site/wp/mosta-theme.zip`)).arrayBuffer();
  const hex = [...new Uint8Array(await crypto.subtle.digest('SHA-256', buf))].map(b => b.toString(16).padStart(2, '0')).join('');
  if (hex !== ZIP_SHA) throw new Error('Theme zip hash mismatch, nothing installed.');
  log('2/5 verified,', buf.byteLength, 'bytes. Opening upload form…');
  const fr = await fetch('/wp-admin/theme-install.php?upload', { credentials: 'same-origin' });
  const doc = new DOMParser().parseFromString(await fr.text(), 'text/html');
  const form = doc.querySelector('form.wp-upload-form') || doc.querySelector('form[action*="upload-theme"]');
  if (!form) throw new Error('Upload form not found at ' + fr.url + ' (log in to wp-admin again?)');
  const fd = new FormData();
  form.querySelectorAll('input[type=hidden]').forEach(i => fd.append(i.name, i.value));
  fd.append('themezip', new Blob([buf], { type: 'application/zip' }), 'mosta-theme.zip');
  fd.append('install-theme-submit', 'Install Now');
  log('3/5 uploading…');
  const res = await fetch(new URL(form.getAttribute('action'), location.origin).href, { method: 'POST', body: fd, credentials: 'same-origin' });
  const out = new DOMParser().parseFromString(await res.text(), 'text/html');
  log('4/5 WordPress says:', [...out.querySelectorAll('.wrap p')].map(p => p.textContent.trim()).filter(Boolean).join(' | ').slice(0, 300));
  const replace = out.querySelector('a[href*="overwrite=update-theme"]');
  if (replace) {
    const r2 = await fetch(new URL(replace.getAttribute('href'), location.origin + '/wp-admin/').href, { credentials: 'same-origin' });
    const o2 = new DOMParser().parseFromString(await r2.text(), 'text/html');
    log('5/5 replace step:', [...o2.querySelectorAll('.wrap p')].map(p => p.textContent.trim()).filter(Boolean).join(' | ').slice(0, 300));
  }
  const v = (await (await fetch('/wp-content/themes/mosta/style.css?x=' + Date.now())).text()).match(/Version:\s*([\d.]+)/);
  log('DONE. Installed version:', v ? v[1] : 'unknown');
})().catch(e => console.error('[mosta] FAILED:', e.message));
