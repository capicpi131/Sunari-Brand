// Render supersampling 2x (2160x3840); build_private_trip_selayar.py lalu memperkecil ke 1080x1920 (Lanczos).
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'private-trip-nane'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'private_trip_selayar.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  await p.locator('#story').screenshot({ path: path.join(out, 'story-selayar-poster@2x.png') }); await b.close();
})();
