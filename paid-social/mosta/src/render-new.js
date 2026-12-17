// Renders the question- and task-led ads A10–A12 (Dec 2026) from creatives.html.
// Usage: node paid-social/mosta/src/render-new.js
const path = require('path');
const { chromium } = require('playwright');
const NAMES = { a10: '10-question-how-to-use-ai-4x5', a11: '11-question-too-small-for-ai-4x5', a12: '12-job-nobody-wants-4x5' };
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'creatives.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  if (!(await p.evaluate(() => document.fonts.check('700 40px Montserrat')))) throw new Error('Montserrat did not load');
  for (const [id, name] of Object.entries(NAMES)) { await p.locator('#' + id).screenshot({ path: path.join(__dirname, '..', 'ads', name + '.png') }); console.log('wrote', name); }
  await b.close();
})();
