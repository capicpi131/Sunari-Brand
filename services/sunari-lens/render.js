// Render poster Sunari Lens ke PNG & JPG (2160x3240, retina) + PDF. Pakai: node services/sunari-lens/render.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1620 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'poster.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  await p.locator('#poster').screenshot({ path: path.join(__dirname, 'Sunari_Lens_Poster.png') });
  // JPG untuk kirim cepat (WhatsApp/IG) + PDF ringan dari JPG yang sama (siap cetak 20x30 cm, ~270 dpi)
  const jpg = path.join(__dirname, 'Sunari_Lens_Poster.jpg');
  await p.locator('#poster').screenshot({ path: jpg, type: 'jpeg', quality: 90 });
  const q = await b.newPage();
  await q.setContent(`<style>@page{size:1080px 1620px;margin:0}body{margin:0}img{width:1080px;height:1620px;display:block}</style><img src="data:image/jpeg;base64,${require('fs').readFileSync(jpg).toString('base64')}">`);
  await q.waitForLoadState('networkidle');
  await q.pdf({ path: path.join(__dirname, 'Sunari_Lens_Poster.pdf'), width: '1080px', height: '1620px', printBackground: true, pageRanges: '1' });
  await b.close(); console.log('ok');
})();
