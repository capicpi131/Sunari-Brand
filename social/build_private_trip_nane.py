"""Story IG (1080x1920) iklan "Private Trip One Day: Bukit Nane & Bahuluang" - 3 frame.
Run: python3 social/build_private_trip_nane.py && node social/render_private_trip_nane.js -> social/private-trip-nane/"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/"
WA = "0821-8903-3044"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#FBF4EC;color:#45301F}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.kick{font-weight:600;font-size:22px;letter-spacing:.4em;text-transform:uppercase}
.ser{font-family:'Playfair Display',serif}
.frame{position:absolute;left:40px;right:40px;top:200px;bottom:200px;border:1.5px solid rgba(138,95,72,.4)}
.h{font-weight:700;font-size:24px;letter-spacing:.3em;text-transform:uppercase;color:#C0592C;margin-bottom:10px}
.li{display:flex;gap:18px;align-items:baseline;padding:17px 0;border-bottom:1.5px solid rgba(138,95,72,.25);font-size:34px;line-height:1.3}
.li i{font-style:normal;flex:0 0 44px;text-align:center}
.li small{display:block;font-size:25px;color:#7A5039;font-style:italic}
.opt{font-size:18px;font-weight:700;letter-spacing:.12em;color:#C0592C;margin-left:8px}
"""
dest = [("🗻","Bukit Nane",""),("⌛","Pasir Timbul Bahuluang","optional, tergantung pasang surut air laut"),
        ("🗺️","Liang (Goa) Lipang",""),("⌛","Bone Kiddi / Bakka",""),("🪨","Makam Karang",""),("🤿","Snorkeling &amp; Sunset","")]
inc = [("🚗","Kendaraan ke Bonetaringang/Turungang","lokasi perahu / meeting point dengan captain"),("⛵","Perahu",""),("🎫","Tiket wisata",""),("💦","Air mineral",""),
       ("🍴","Makan siang",""),("🤿","Alat snorkeling",""),("🦺","Life jacket",""),("🏄","Paddle board","")]
doc = ["Drone DJI Air 3S","Kamera mirrorless Sony A6400 + lensa 17–70mm f/2.8","Canon M50 + lensa tele 70–200mm f/2.8","Underwater Insta360 Ace Pro II"]
exc = [("🏨","Penginapan"),("🍪","Cemilan"),("💊","Obat pribadi")]
row = lambda i,t,s: f'<div class="li"><i>{i}</i><div>{t}{f"<small>{s}</small>" if s else ""}</div></div>'
T = []
# 1 — cover
T.append(f'''<div class="s" id="story-01" style="background:#120c08;color:#FBF4EC"><img class="bg" src="{P}bahuluang/37-depan-gua-lipang.jpg" style="object-position:50% 40%" alt="">
 <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,8,4,.7),rgba(14,8,4,0) 30%,rgba(14,8,4,.15) 42%,rgba(14,8,4,.9) 82%)"></div>
 <img src="{LOGO_D}" style="position:absolute;left:76px;top:250px;width:220px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.55))" alt="">
 <div style="position:absolute;right:76px;top:268px;text-align:right;text-shadow:0 2px 10px rgba(0,0,0,.5)"><div class="kick" style="color:#FDB15D;font-size:20px">One Day</div></div>
 <div style="position:absolute;left:76px;right:76px;bottom:300px;text-shadow:0 2px 14px rgba(0,0,0,.55)">
  <div class="kick" style="color:#FDB15D">Private Trip</div>
  <div class="ser" style="font-size:118px;line-height:1.03;margin-top:18px">Bukit Nane<br><i style="color:#FDB15D">&amp; Bahuluang</i></div>
  <div style="margin-top:34px;display:inline-block;padding:22px 38px;border-radius:26px;background:linear-gradient(90deg,#FDB15D,#FF8A5C);text-shadow:none;color:#fff">
   <div style="font-weight:600;font-size:20px;letter-spacing:.3em;text-transform:uppercase">Hanya</div>
   <div class="ser" style="font-size:78px;line-height:1.2;font-weight:500">Rp5.000.000</div>
   <div style="font-weight:700;font-size:26px;letter-spacing:.14em">UNTUK 6 PAX</div></div>
  <div style="margin-top:30px;font-weight:600;font-size:22px;letter-spacing:.34em;text-transform:uppercase">Ketuk untuk lanjut &nbsp;→</div></div></div>''')
# 2 — destinasi
T.append(f'''<div class="s" id="story-02"><div class="frame"></div>
 <div style="position:absolute;left:100px;right:100px;top:250px;height:560px;border-radius:200px 200px 0 0;overflow:hidden"><img class="bg" src="{P}polassi-tambolongan/07-punggung-bukit-nane-dan-teluk.jpg" style="object-position:30% 50%" alt=""></div>
 <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:830px;width:200px" alt="">
 <div style="position:absolute;left:110px;right:110px;top:960px">
  <div class="h" style="text-align:center;font-size:26px">Destinasi</div>
  <div style="border-top:1.5px solid rgba(138,95,72,.25)">{"".join(row(*d) for d in dest)}</div></div>
 <div style="position:absolute;left:110px;right:110px;bottom:260px;text-align:center"><div class="ser" style="font-style:italic;font-size:34px;color:#7A5039">Satu hari, satu rombongan, satu perahu.</div></div></div>''')
# 3 — include / exclude / CTA
T.append(f'''<div class="s" id="story-03"><div class="frame"></div>
 <div style="position:absolute;left:100px;right:100px;top:235px">
  <div class="h" style="font-size:27px">✅ Include</div>
  <div style="border-top:1.5px solid rgba(138,95,72,.25)">{"".join(f'<div class="li" style="padding:12px 0;font-size:31px"><i>{i}</i><div>{t}{f"<small>{s}</small>" if s else ""}</div></div>' for i,t,s in inc)}
   <div class="li" style="padding:12px 0;font-size:31px"><i>📹</i><div><b>Dokumentasi</b>{"".join(f'<small style="font-style:normal;font-size:24px;margin-top:3px">• {d}</small>' for d in doc)}</div></div></div>
  <div class="h" style="margin-top:34px;font-size:27px">❌ Exclude</div>
  <div style="border-top:1.5px solid rgba(138,95,72,.25);display:flex;gap:22px;padding:18px 0;font-size:30px;border-bottom:1.5px solid rgba(138,95,72,.25)">{"".join(f"<span>{i} {t}</span>" for i,t in exc)}</div></div>
 <div style="position:absolute;left:100px;right:100px;bottom:250px;text-align:center">
  <div class="ser" style="font-size:50px;line-height:1.15">Rp5.000.000 <i style="color:#A0603E">/ 6 pax</i></div>
  <div class="ser" style="font-style:italic;font-size:30px;color:#7A5039;margin-top:14px">Balas dengan tanggal trip &amp; jumlah peserta</div>
  <div style="font-weight:600;font-size:20px;letter-spacing:.3em;text-transform:uppercase;color:#7A5039;margin-top:22px">Info &amp; reservasi</div>
  <div class="ser" style="font-size:54px;margin-top:6px"><i style="color:#A0603E">WhatsApp</i> {WA}</div></div></div>''')
(H / "private_trip_nane.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
