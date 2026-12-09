"""Story IG 1080x1920 gaya poster 'Bali' (script besar + kotak harga) untuk Private Trip Selayar.
Run: python3 social/build_private_trip_selayar.py && node social/render_private_trip_selayar.js"""
import pathlib
H = pathlib.Path(__file__).parent
FONTS='<link href="https://fonts.googleapis.com/css2?family=Yellowtail&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS="""*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#0b2a3a;color:#fff}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.bx{border:1.5px solid rgba(255,255,255,.75);padding:22px 20px;background:rgba(6,30,44,.35);backdrop-filter:blur(2px)}
.pill{display:inline-block;background:#f4f4ee;color:#1d3b46;font-weight:700;font-size:25px;padding:7px 22px;border-radius:12px;margin-bottom:16px}
.bx ul{list-style:none;font-size:25px;line-height:1.5;text-align:left}
"""
inc=["Kendaraan ke Bonetaringang/Turungang<br><small>lokasi perahu / meeting point dengan captain</small>","Perahu","Tiket wisata","Air mineral","Makan siang","Alat snorkeling","Life jacket","Paddle board",
 "Dokumentasi: drone DJI Air 3S, Sony A6400 17–70mm f/2.8, Canon M50 70–200mm f/2.8, Insta360 Ace Pro II (underwater)"]
html=f'''<div class="s" id="story"><img class="bg" src="../assets/photos/bahuluang/37-depan-gua-lipang.jpg" style="object-position:50% 35%" alt="">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,24,36,.45),rgba(6,24,36,0) 22%,rgba(6,24,36,0) 40%,rgba(6,24,36,.8) 72%,rgba(6,24,36,.93))"></div>
<img src="../assets/logo-sunari-cream.png" style="position:absolute;left:76px;top:250px;width:240px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt="">
<div style="position:absolute;left:0;right:0;top:380px;text-align:center;font-family:Yellowtail,cursive;font-size:340px;line-height:1.1;color:#fff;-webkit-text-stroke:5px #fff;text-shadow:0 6px 30px rgba(0,0,0,.35);transform:rotate(-4deg)">Selayar</div>
<div style="position:absolute;left:0;right:0;top:800px;text-align:center;text-shadow:0 2px 10px rgba(0,0,0,.5)">
 <div style="font-weight:600;font-size:30px;letter-spacing:.14em">PRIVATE TRIP <span style="opacity:.7">|</span> ONE DAY</div>
 <div style="font-weight:600;font-size:38px;margin-top:20px">✦ Bukit Nane &amp; Bahuluang ✦</div>
 <div style="font-size:24px;margin-top:14px;opacity:.95;letter-spacing:.04em">Pasir Timbul* · Liang Lipang · Bone Kiddi/Bakka · Makam Karang · Snorkeling &amp; Sunset</div>
 <div style="font-size:19px;margin-top:8px;opacity:.8">*optional, tergantung pasang surut air laut</div></div>
<div style="position:absolute;left:60px;right:60px;top:1050px;border-top:1.5px solid rgba(255,255,255,.4)"></div>
<div style="position:absolute;left:60px;right:60px;top:1075px;display:flex;gap:16px;align-items:stretch;text-align:center">
 <div class="bx" style="flex:1.35"><span class="pill">Include</span><ul>{"".join(f"<li style='font-size:{19 if 'Dokumentasi' in i else 23}px;margin-top:{6 if 'Dokumentasi' in i else 0}px'>• {i}</li>" for i in inc)}</ul></div>
 <div style="flex:1;display:flex;flex-direction:column;gap:16px">
  <div class="bx" style="flex:1"><span class="pill">Harga</span><div style="font-weight:700;font-size:48px;line-height:1.1;margin-top:8px">Rp5.000.000</div><div style="font-weight:600;font-size:28px;margin-top:8px">untuk 6 pax</div></div>
  <div class="bx"><span class="pill">Exclude</span><ul style="text-align:center"><li>Penginapan</li><li>Cemilan</li><li>Obat pribadi</li></ul></div></div></div>
<div style="position:absolute;left:0;right:0;bottom:250px;text-align:center;text-shadow:0 2px 10px rgba(0,0,0,.5)">
 <div style="font-weight:600;font-size:24px;letter-spacing:.2em">BALAS DENGAN TANGGAL TRIP &amp; JUMLAH PESERTA</div>
 <div style="font-weight:700;font-size:40px;margin-top:12px">WhatsApp 0821-8903-3044</div></div></div>'''
(H/"private_trip_selayar.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
