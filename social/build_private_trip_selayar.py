"""Story IG 1080x1920 mengikuti desain poster 'Bali' (script besar ber-swash, info putih tebal, kotak berbingkai + label pil)
untuk Private Trip One Day Bukit Nane & Bahuluang.
Run: python3 social/build_private_trip_selayar.py && node social/render_private_trip_selayar.js && python3 social/finish_private_trip_selayar.py
-> social/private-trip-nane/story-selayar-poster.png / .jpg (Full HD 1080x1920, supersampling 2x)"""
import pathlib
H = pathlib.Path(__file__).parent
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Corinthia:wght@700&family=Arimo:wght@400;700&display=swap" rel="stylesheet">'
PHOTO = H.parent / "assets/photos/graded/bahuluang__51-pantai-barat-teluk-pasir-putih.jpg"
BG = "private-trip-nane/bg-selayar-sharp.jpg"
# Potong area yang tampil (dulu: tinggi 1700px, geser -800/-40) langsung dari resolusi asli, lalu pertajam.
from PIL import Image, ImageFilter, ImageEnhance
_im = Image.open(PHOTO).convert("RGB"); _k = _im.height / 1700
_c = _im.crop((round(800 * _k), round(40 * _k), round(1880 * _k), _im.height))
_c = _c.filter(ImageFilter.UnsharpMask(radius=24, percent=14, threshold=0))   # clarity / kontras lokal
_c = _c.filter(ImageFilter.UnsharpMask(radius=1.4, percent=85, threshold=2))  # detail halus
_c = ImageEnhance.Color(_c).enhance(1.06)
_c.save(H / BG, quality=97, subsampling=0)
LOGO = "../assets/logo-sunari-cream.png"
WA = "0821-8903-3044"
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#0d3a48;color:#fff;font-family:Arimo,Arial,sans-serif}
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
html = f'''<div class="s" id="story"><img src="{BG}" style="position:absolute;top:0;left:0;width:1080px;height:1660px" alt="">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,40,54,.35),rgba(6,40,54,0) 13%,rgba(6,40,54,0) 30%,rgba(6,40,54,.18) 40%,rgba(6,48,62,.5) 47%,rgba(5,44,58,.85) 58%,rgba(4,36,48,.97) 70%,#04303f)"></div>
<img src="{LOGO}" style="position:absolute;left:50%;top:205px;transform:translateX(-50%);width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))" alt="">
<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0" fill="none" stroke="#fff" stroke-linecap="round">
 <path id="lead" d="M -30 730 C 60 610, 170 530, 300 518" stroke-width="9" style="filter:drop-shadow(0 3px 8px rgba(0,25,35,.5))"/>
 <path id="tail" d="M 596 794 C 720 806, 850 790, 950 752 S 1060 690, 1120 684" stroke-width="9" style="filter:drop-shadow(0 3px 8px rgba(0,25,35,.5))"/>
</svg>
<div class="scr" style="top:440px;font-size:330px;line-height:1">Selayar</div>
<div class="c" style="top:828px;font-weight:700;font-size:34px;letter-spacing:.02em">PRIVATE TRIP<span style="font-weight:400;opacity:.85;margin:0 12px">|</span>ONE DAY</div>
<div class="c" style="top:878px;font-weight:700;font-size:56px">✦ Bukit Nane &amp; Bahuluang ✦</div>
<div class="c" style="top:956px;font-size:25px;line-height:1.4;padding:0 60px">Pasir Timbul Bahuluang* · Liang (Goa) Lipang · Bone Kiddi / Bakka<br>Makam Karang · Snorkeling &amp; Sunset<div style="font-size:19px;font-style:italic;opacity:.85;margin-top:2px">*optional, tergantung pasang surut air laut</div></div>
<div style="position:absolute;left:60px;right:60px;top:1072px;border-top:1.5px solid rgba(255,255,255,.55)"></div>
<div style="position:absolute;left:60px;right:60px;top:1094px;display:flex;gap:16px">
 <div class="bx" style="flex:1.25"><span class="pl">Private Trip</span><div class="nt">(untuk 6 pax)</div><div class="pr" style="font-size:58px;margin-top:8px">Rp5.500.000</div></div>
 <div class="bx" style="flex:1"><span class="pl">Exclude</span><div style="font-weight:700;font-size:26px;line-height:1.4;margin-top:14px">{"<br>".join(EXC)}</div></div></div>
<div class="bx" style="position:absolute;left:60px;right:60px;top:1314px;padding:16px 30px 18px"><span class="pl">Include</span>
 <div style="text-align:left;margin-top:16px;font-size:24px;line-height:1.25"><b>✓ &nbsp;Kendaraan ke Bonetaringang/Turungang</b><div style="font-size:20px;font-style:italic;opacity:.88;margin:3px 0 0 30px">lokasi perahu / meeting point dengan captain</div></div>
 <div class="ul" style="margin-top:12px">{"".join(f"<span>{i}</span>" for i in INC)}</div>
 <div style="border-top:1.5px solid rgba(255,255,255,.35);margin-top:14px;padding-top:12px;text-align:left"><b style="font-size:23px">📹 Dokumentasi</b>
  <div class="ul" style="grid-template-columns:1fr 1.15fr;font-size:21px;margin-top:8px;row-gap:5px">{"".join(f"<span>{d}</span>" for d in DOC)}</div></div></div>
<div class="c" style="top:1696px;font-weight:700;font-size:27px">Balas dengan tanggal trip &amp; jumlah peserta · WA {WA}</div>
</div>'''
(H / "private_trip_selayar.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
