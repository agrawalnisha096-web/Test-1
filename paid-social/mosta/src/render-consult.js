// Renders consultant-theme ads D1–D4 (Dec 2026) from creatives.html.
// Usage: node paid-social/mosta/src/render-consult.js
const path = require('path');
const { chromium } = require('playwright');
const NAMES = { d1: 'd1-ai-consultant-steps-4x5', d1b: 'd1b-ai-development-company-steps-4x5', d2: 'd2-business-people-build-ai-4x5', d3: 'd3-chat-who-to-ask-4x5', d4: 'd4-brisbane-ai-consultant-4x5' };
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
