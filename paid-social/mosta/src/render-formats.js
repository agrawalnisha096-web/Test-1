// Renders the format-test ads B1–B4 (Dec 2026) from creatives.html.
// Usage: node paid-social/mosta/src/render-formats.js
const path = require('path');
const { chromium } = require('playwright');
const NAMES = { b1: 'b1-chat-4x5', b2: 'b2-without-with-4x5', b3: 'b3-big-statement-4x5', b4: 'b4-get-wont-get-4x5' };
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'creatives.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  if (!(await p.evaluate(() => document.fonts.check('700 40px Montserrat')))) throw new Error('Montserrat did not load');
  for (const [id, name] of Object.entries(NAMES)) { await p.locator('#' + id).screenshot({ path: path.join(__dirname, '..', 'ads', name + '.png') }); console.log('wrote', name); }
  await b.close();
})();
