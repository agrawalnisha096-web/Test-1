// Renders one version of ad 8 (local precinct) per Brisbane-area precinct, from the #a8 design in creatives.html.
// Usage: node paid-social/mosta/src/render-precincts.js
const path = require('path');
const { chromium } = require('playwright');

const PRECINCTS = [
  { slug: 'yatala', eyebrow: 'South-east Queensland · Yatala', h: 'Running a warehouse in Yatala?' },
  { slug: 'larapinta', eyebrow: 'Brisbane · Larapinta', h: 'Running a warehouse in Larapinta?' },
  { slug: 'wacol', eyebrow: 'Brisbane · Wacol', h: 'Running a warehouse in Wacol?' },
  { slug: 'rocklea', eyebrow: 'Brisbane · Rocklea', h: 'Running a warehouse in Rocklea?' },
  { slug: 'brendale', eyebrow: 'Brisbane north · Brendale', h: 'Running a warehouse in Brendale?' },
];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'creatives.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(800);
  if (!(await page.evaluate(() => document.fonts.check('700 40px Montserrat')))) throw new Error('Montserrat did not load');
  for (const p of PRECINCTS) {
    await page.evaluate(({ eyebrow, h }) => {
      const a = document.querySelector('#a8');
      a.querySelector('.eyebrow').textContent = eyebrow;
      a.querySelector('.h').textContent = h;
    }, p);
    const file = path.join(__dirname, '..', 'ads', `08-local-${p.slug}-4x5.png`);
    await page.locator('#a8').screenshot({ path: file });
    console.log('wrote', path.basename(file));
  }
  await browser.close();
})();
