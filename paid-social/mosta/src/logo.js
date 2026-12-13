// Renders the white Mosta Group AI logo (for dark backgrounds) and the mark to transparent PNGs, using Montserrat.
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  const MARK = '<svg viewBox="8 8 48 48" width="60" height="60"><defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="64" x2="64" y2="0"><stop offset="0" stop-color="#2F5BFF"/><stop offset="1" stop-color="#19C8E8"/></linearGradient></defs><path d="M8 56V8h12l18 26-6 9-12-17v30Z" fill="#fff"/><path d="M56 56V8H44L26 34l6 9 12-17v30Z" fill="url(#g)" opacity=".95"/></svg>';
  await p.setContent(`<html><head><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700&display=swap" rel="stylesheet"><style>body{margin:0;background:transparent}#l{display:inline-flex;align-items:center;gap:14px;font:400 40px Montserrat;color:#fff;padding:4px}#l b{font-weight:700}#l .ai{color:#19C8E8}#m{display:inline-block;padding:0}</style></head><body><div id="l">${MARK}<span><b>Mosta</b>Group <b class="ai">AI</b></span></div><div id="m">${MARK.replace('width="60" height="60"','width="120" height="120"')}</div></body></html>`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await p.locator('#l').screenshot({ path: path.join(__dirname, 'logo-white.png'), omitBackground: true });
  await p.locator('#m').screenshot({ path: path.join(__dirname, 'mark.png'), omitBackground: true });
  await b.close();
})();
