// Renders each .ad in creatives.html to a PNG at its native size (1080 wide).
// Usage: node paid-social/mosta/src/render.js
const path = require('path');
const { chromium } = require('playwright');

const NAMES = {
  a1: '01-importers-landed-margin-4x5',
  a2: '02-wholesale-customers-gone-quiet-4x5',
  a3: '03-orders-from-pdfs-4x5',
  a4: '04-brokers-commission-reconciliation-4x5',
  a5: '05-monday-7am-report-4x5',
  a6: '06-copy-paste-calculator-4x5',
  a7: '07-key-person-risk-text-1x1',
  a8: '08-local-eagle-farm-4x5',
  a9: '09-monday-7am-report-story-9x16',
};

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'creatives.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(800);
  const fam = await page.evaluate(() => document.fonts.check('700 40px Montserrat'));
  if (!fam) throw new Error('Montserrat did not load');
  for (const [id, name] of Object.entries(NAMES)) {
    await page.locator('#' + id).screenshot({ path: path.join(__dirname, '..', 'ads', name + '.png') });
    console.log('wrote', name);
  }
  await browser.close();
})();
