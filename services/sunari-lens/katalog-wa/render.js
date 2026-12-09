// Render katalog WhatsApp Sunari Lens: 10 slide 1080x1080 (PNG + JPG 4:4:4) + 1 PDF berisi semua slide + ZIP berisi semua PNG.
// Pakai: python3 services/sunari-lens/katalog-wa/build_katalog.py && node services/sunari-lens/katalog-wa/render.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execFileSync } = require('child_process');
const NAMES = ['01-sampul', '02-pilihan-paket', '03-foto-senja', '04-halfday-lens', '05-fullday-lens', '06-yang-anda-dapatkan', '07-lokasi-foto', '08-jam-terbaik', '09-inspirasi-foto', '10-cara-booking'];
const out = (...n) => path.join(__dirname, ...n);
(async () => {
  for (const d of ['png', 'jpg']) fs.mkdirSync(out(d), { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 1 });
  await p.goto('file://' + out('katalog.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  const slides = await p.$$('section.s');
  const jpgs = [];
  for (let i = 0; i < slides.length; i++) {
    const n = `Sunari_Lens_Katalog_${NAMES[i]}`;
    await slides[i].screenshot({ path: out('png', n + '.png') });
    execFileSync('python3', ['-c', `from PIL import Image; Image.open(r"${out('png', n + '.png')}").convert("RGB").save(r"${out('jpg', n + '.jpg')}", quality=95, subsampling=0, optimize=True)`]);
    jpgs.push(out('jpg', n + '.jpg'));
  }
  const q = await b.newPage();
  const imgs = jpgs.map(j => `<img src="data:image/jpeg;base64,${fs.readFileSync(j).toString('base64')}">`).join('');
  await q.setContent(`<style>@page{size:1080px 1080px;margin:0}body{margin:0}img{width:1080px;height:1080px;display:block;page-break-after:always}</style>${imgs}`);
  await q.waitForLoadState('networkidle');
  await q.pdf({ path: out('Sunari_Lens_Katalog_WhatsApp.pdf'), width: '1080px', height: '1080px', printBackground: true });
  await b.close(); console.log(slides.length, 'slide');
  // ZIP: 10 PNG (urut) + teks item katalog (.txt) dalam satu folder
  execFileSync('python3', ['-c', `
import zipfile, pathlib
d = pathlib.Path(r"${__dirname}"); root = "Sunari_Lens_Katalog_WhatsApp/"
with zipfile.ZipFile(d / "Sunari_Lens_Katalog_WhatsApp_PNG.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for f in sorted((d / "png").glob("*.png")): z.write(f, root + f.name)
    z.writestr(root + "Teks_Item_Katalog_WhatsApp.txt", (d / "KATALOG_WHATSAPP.md").read_text())
    z.write(d / "DESKRIPSI_SLIDE.txt", root + "Deskripsi_10_Slide.txt")
`]);
  console.log('zip ok');
})();
