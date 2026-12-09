const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2000 } });
  await p.goto('file://' + path.join(__dirname, 'highlight_discount.html')); await p.waitForLoadState('networkidle');
  await p.evaluate(() => document.fonts.ready);
  await p.locator('#hl').screenshot({ path: path.join(__dirname, 'highlights-v2', 'hl2-07j-discount.png') });
  await b.close(); console.log('ok');
})();
