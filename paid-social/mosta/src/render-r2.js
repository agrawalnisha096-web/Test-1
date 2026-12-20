// Renders round-2 format ads C1–C6 (Dec 2026) from creatives.html.
// Usage: node paid-social/mosta/src/render-r2.js
const path = require('path');
const { chromium } = require('playwright');
const NAMES = { c1: 'c1-chat-bookkeeper-4x5', c2: 'c2-chat-team-questions-4x5', c3: 'c3-orders-inbox-4x5', c4: 'c4-lock-screen-4x5', c5: 'c5-position-vacant-4x5', c6: 'c6-calendar-week-4x5' };
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'creatives.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  if (!(await p.evaluate(() => document.fonts.check('700 40px Montserrat')))) throw new Error('Montserrat did not load');
  for (const [id, name] of Object.entries(NAMES)) {
    const over = await p.locator('#' + id).evaluate(el => el.scrollHeight > el.clientHeight + 1);
    if (over) console.log('OVERFLOW', id);
    await p.locator('#' + id).screenshot({ path: path.join(__dirname, '..', 'ads', name + '.png') }); console.log('wrote', name);
  }
  await b.close();
})();
