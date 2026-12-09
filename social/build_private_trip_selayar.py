"""Story IG 1080x1920 mengikuti desain poster 'Bali' (script besar ber-swash, info putih tebal, kotak berbingkai + label pil)
untuk Private Trip One Day Bukit Nane & Bahuluang.
Run: python3 social/build_private_trip_selayar.py && node social/render_private_trip_selayar.js && python3 social/finish_private_trip_selayar.py
-> social/private-trip-nane/story-selayar-poster.png / .jpg (Full HD 1080x1920, supersampling 2x)"""
import pathlib
H = pathlib.Path(__file__).parent
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Corinthia:wght@700&family=Arimo:wght@400;700&display=swap" rel="stylesheet">'
import os
PHOTO = "polassi-tambolongan/07-punggung-bukit-nane-dan-teluk.jpg"   # Bukit Nane, tanpa wajah tamu
BG = "private-trip-nane/bg-selayar-sharp.jpg"
SCALE = float(os.environ.get("SCALE", 1.0))   # 1.0 = piksel asli foto (paling tajam)
X0 = int(os.environ.get("X0", 590))           # kiri potongan, dalam piksel foto asli
# Color grading tema SunaRi (resep grade_photos.py, kekuatan 0.5) di memori, potong area tampil dari resolusi asli, pertajam.
from PIL import Image, ImageFilter, ImageEnhance
_g = {"__file__": str(H / "grade_photos.py")}; exec((H / "grade_photos.py").read_text().split("JOBS =")[0].replace('out.save(R / "graded" / dst, quality=95)', "return out"), _g)
_im = _g["grade"](PHOTO, None, 0.5)
_w = round(1080 / SCALE); _h = min(_im.height, round(1660 / SCALE))
_c = _im.crop((X0, 0, X0 + _w, _h)).resize((1080, round(_h * SCALE)), Image.LANCZOS)
_c = _c.filter(ImageFilter.UnsharpMask(radius=24, percent=14, threshold=0))   # clarity / kontras lokal
_c = _c.filter(ImageFilter.UnsharpMask(radius=1.4, percent=80, threshold=2))  # detail halus
_c = ImageEnhance.Color(_c).enhance(1.05)
_c.save(H / BG, quality=97, subsampling=0)
PH = _c.height                                 # tinggi foto di poster (px)
LOGO = "../assets/logo-sunari-cream.png"
WA = "0821-8903-3044"
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#04303f;color:#fff;font-family:Arimo,Arial,sans-serif}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.scr{position:absolute;left:0;right:0;text-align:center;font-family:Corinthia,cursive;font-weight:700;color:#fff;-webkit-text-stroke:3px #fff;
     text-shadow:0 4px 18px rgba(0,25,35,.55),0 0 50px rgba(0,25,35,.35)}
.c{position:absolute;left:0;right:0;text-align:center;text-shadow:0 2px 10px rgba(0,25,35,.55)}
.bx{border:2px solid rgba(255,255,255,.85);background:rgba(4,34,44,.28);text-align:center;padding:18px 18px 20px}
.pl{display:inline-block;background:#fff;color:#123a44;font-weight:700;font-size:28px;line-height:1;padding:9px 22px 10px;border-radius:12px}
.nt{font-weight:700;font-size:21px;margin-top:8px}
.pr{font-weight:700;font-size:38px;margin-top:10px}
.ul{display:grid;grid-template-columns:1fr 1.15fr 1.05fr .95fr;column-gap:14px;row-gap:8px;text-align:left;font-size:23px;line-height:1.25;margin-top:14px}
.ul span::before{content:"✓  ";font-weight:700}
"""
INC = ["Perahu", "Tiket wisata", "Air mineral", "Makan siang", "Alat snorkeling", "Life jacket", "Paddle board"]
DOC = ["Drone DJI Air 3S", "Sony A6400 + 17–70mm f/2.8", "Canon M50 + tele 70–200mm f/2.8", "Underwater Insta360 Ace Pro II"]
EXC = ["Penginapan", "Cemilan", "Obat pribadi"]
html = f'''<div class="s" id="story"><img src="{BG}" style="position:absolute;top:0;left:0;width:1080px;height:{PH}px" alt="">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,40,54,.35) 0px,rgba(6,40,54,0) 250px,rgba(6,40,54,0) 600px,rgba(6,40,54,.18) 760px,rgba(6,48,62,.5) 880px,rgba(5,44,58,.85) {PH - 110}px,#04303f {PH - 15}px,#04303f)"></div>
<img src="{LOGO}" style="position:absolute;left:50%;top:205px;transform:translateX(-50%);width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))" alt="">
<div style="position:absolute;inset:0;opacity:.75;transform:scale(.88);transform-origin:540px 605px"><!-- script + swash: ukuran 88%, opacity 75% -->
<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;overflow:visible" fill="none" stroke="#fff" stroke-linecap="round">
 <path id="lead" d="M -130 863 C 60 610, 170 530, 300 518" stroke-width="9" style="filter:drop-shadow(0 3px 8px rgba(0,25,35,.5))"/>
 <path id="tail" d="M 596 794 C 720 806, 850 790, 950 752 S 1060 690, 1230 676" stroke-width="9" style="filter:drop-shadow(0 3px 8px rgba(0,25,35,.5))"/>
</svg>
<div class="scr" style="top:440px;font-size:330px;line-height:1">Selayar</div></div>
<div class="c" style="top:828px;font-weight:700;font-size:34px;letter-spacing:.02em">PRIVATE TRIP<span style="font-weight:400;opacity:.85;margin:0 12px">|</span>ONE DAY</div>
<div class="c" style="top:878px;font-weight:700;font-size:56px">✦ Bukit Nane &amp; Bahuluang ✦</div>
<div class="c" style="top:956px;font-size:25px;line-height:1.4;padding:0 60px">Pasir Timbul Bahuluang* · Liang (Goa) Lipang · Bone Kiddi / Bakka<br>Makam Karang · Snorkeling &amp; Sunset<div style="font-size:19px;font-style:italic;opacity:.85;margin-top:2px">*optional, tergantung pasang surut air laut</div></div>
<div style="position:absolute;left:60px;right:60px;top:1072px;border-top:1.5px solid rgba(255,255,255,.55)"></div>
<div style="position:absolute;left:60px;right:60px;top:1094px;display:flex;gap:16px">
 <div class="bx" style="flex:1.25"><span class="pl">Private Trip</span><div class="nt">(untuk 6 pax)</div><div class="pr" style="font-size:58px;margin-top:8px">Rp6.000.000</div></div>
 <div class="bx" style="flex:1"><span class="pl">Exclude</span><div style="font-weight:700;font-size:26px;line-height:1.4;margin-top:14px">{"<br>".join(EXC)}</div></div></div>
<div class="bx" style="position:absolute;left:60px;right:60px;top:1314px;padding:16px 30px 18px"><span class="pl">Include</span>
 <div style="text-align:left;margin-top:16px;font-size:24px;line-height:1.25"><b>✓ &nbsp;Kendaraan ke Bonetaringang/Turungang</b><div style="font-size:20px;font-style:italic;opacity:.88;margin:3px 0 0 30px">lokasi perahu / meeting point dengan captain</div></div>
 <div class="ul" style="margin-top:12px">{"".join(f"<span>{i}</span>" for i in INC)}</div>
 <div style="border-top:1.5px solid rgba(255,255,255,.35);margin-top:14px;padding-top:12px;text-align:left"><b style="font-size:23px">📹 Dokumentasi</b>
  <div class="ul" style="grid-template-columns:1fr 1.15fr;font-size:21px;margin-top:8px;row-gap:5px">{"".join(f"<span>{d}</span>" for d in DOC)}</div></div></div>
<div class="c" style="top:1696px;font-weight:700;font-size:27px">Balas dengan tanggal trip &amp; jumlah peserta · WA {WA}</div>
</div>'''
(H / "private_trip_selayar.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
