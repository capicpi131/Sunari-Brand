// Render poster Sunari Lens (9:16). Pakai: node services/sunari-lens/render.js
// Hasil:
//   Sunari_Lens_Poster_FullHD_1080x1920.png / .jpg  -> Full HD, untuk Story, status WhatsApp, Reels cover
//   Sunari_Lens_Poster_4K_2160x3840.png / .jpg       -> 4K (Ultra HD), untuk layar besar & cetak
//   Sunari_Lens_Poster.pdf                           -> PDF dari versi 4K
// JPG dibuat dengan Pillow (kualitas tinggi, tanpa chroma subsampling 4:4:4) agar teks berwarna tetap tajam.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execFileSync } = require('child_process');
const out = n => path.join(__dirname, n);
(async () => {
  const b = await chromium.launch();
  const shots = [['Sunari_Lens_Poster_FullHD_1080x1920', 1, 95], ['Sunari_Lens_Poster_4K_2160x3840', 2, 92]];
  for (const [name, dsf, q] of shots) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: dsf });
    await p.goto('file://' + out('poster.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
    await p.locator('#poster').screenshot({ path: out(name + '.png') });
    execFileSync('python3', ['-c', `from PIL import Image; Image.open(r"${out(name + '.png')}").convert("RGB").save(r"${out(name + '.jpg')}", quality=${q}, subsampling=0, optimize=True)`]);
    await p.close();
  }
  const jpg = out('Sunari_Lens_Poster_4K_2160x3840.jpg');
  const q = await b.newPage();
  await q.setContent(`<style>@page{size:1080px 1920px;margin:0}body{margin:0}img{width:1080px;height:1920px;display:block}</style><img src="data:image/jpeg;base64,${fs.readFileSync(jpg).toString('base64')}">`);
  await q.waitForLoadState('networkidle');
  await q.pdf({ path: out('Sunari_Lens_Poster.pdf'), width: '1080px', height: '1920px', printBackground: true, pageRanges: '1' });
  await b.close(); console.log('ok');
})();
