// Render "Senja Desember": PNG 1080x1920, HD 2160x3840 (PNG) dan JPG 1080x1920 kualitas tinggi untuk IG Story & TikTok.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'promo-desember'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const [scale, tag] of [[1, '1080'], [2, 'HD']]) {
    const ctx = await b.newContext({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: scale }); const p = await ctx.newPage();
    await p.goto('file://' + path.join(__dirname, 'promo_desember.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
    const el = p.locator('#promo-desember');
    if (tag === '1080') { await el.screenshot({ path: path.join(out, 'promo-desember.png') }); await el.screenshot({ path: path.join(out, 'promo-desember-story-1080x1920.jpg'), type: 'jpeg', quality: 95 }); }
    else await el.screenshot({ path: path.join(out, 'promo-desember-HD-2160x3840.png') });
    await ctx.close();
  }
  await b.close(); console.log('done');
})();
