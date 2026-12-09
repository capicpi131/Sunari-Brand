// Render invoice HTML -> PNG 2x + PDF A4: node invoice/render_invoice.js <file.html>
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const html = path.resolve(process.argv[2]); const base = html.replace(/\.html$/, '');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await p.goto('file://' + html); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  await p.locator('.pg').screenshot({ path: base + '.png' });
  await p.pdf({ path: base + '.pdf', format: 'A4', printBackground: true });
  console.log('render', base + '.png', base + '.pdf');
  await b.close();
})();
