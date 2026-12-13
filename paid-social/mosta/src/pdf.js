// Prints Mosta-Paid-Social-Plan.html to an A4 PDF, scaled so the desktop layout is used.
// Usage: node paid-social/mosta/src/pdf.js
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, '..', 'Mosta-Paid-Social-Plan.html'), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1500);
  if (!await p.evaluate(() => document.fonts.check('700 20px Montserrat'))) throw new Error('Montserrat did not load');
  await p.addStyleTag({ content: `
    @media print {
      body { font-size: 15px; }
      section.block { padding: 36px 0; }
      #summary, #approach, #meta, #ads, #form, #linkedin, #list, #budget, #need { break-before: page; }
      .ad { grid-template-columns: 330px 1fr; padding: 18px; gap: 26px; }
      .story { grid-template-columns: 230px 1fr; }
      .feed .tx { font-size: 13px; }
      .ad { break-inside: avoid; }
      .ads { gap: 24px; }
      h3 { break-after: avoid; }
      .tbl, .card, .flow, .journey, .chat, .msg, .branch { break-inside: avoid; }
      .cover { min-height: 1490px; display: flex; align-items: center; }
      footer { break-before: avoid; }
    }` });
  await p.pdf({ path: path.join(__dirname, '..', 'Mosta-Paid-Social-Plan.pdf'), format: 'A4', scale: 0.66, printBackground: true,
    margin: { top: '10mm', bottom: '12mm', left: '8mm', right: '8mm' }, displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate: '<div style="font-size:7.5px;color:#5A6478;width:100%;text-align:center;font-family:Arial">Mosta Group AI · LinkedIn and Meta plan · December 2026 · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>' });
  await b.close();
})();
