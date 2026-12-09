// Render 2x (2160x3840) tiap .s di story.html: node tools/render.js <folder-hasil>
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const out = path.resolve(process.argv[2]);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(out, 'story.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.s', ts => ts.map(t => t.id))) { await p.locator('#' + id).screenshot({ path: path.join(out, id + '@2x.png') }); console.log('render', id); }
  await b.close();
})();
