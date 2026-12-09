"""Story "Promo Akhir Tahun" v2 (1080x1920): soft selling, gaya elegan SunaRi (Cormorant + emas, bingkai ganda). Diskon sampai 10%.
Run: python3 social/build_promo_akhir_tahun_v2.py && node social/render_promo_akhir_tahun_v2.js -> social/promo-akhir-tahun/promo-akhir-tahun-v2.png"""
import pathlib
H = pathlib.Path(__file__).parent
# ---- CONTENT
HEAD1 = "Tutup tahun"; HEAD2 = "dengan senja yang hangat"
QUOTE = "“Biarkan ombak dan langit jingga menutup tahun ini dengan tenang. Kami siapkan tempatnya.”"
GIFT = "Hadiah kecil dari kami untuk tamu yang reservasi langsung"
PCT = "10%"; CODE = "AKHIRTAHUN"
CONTACT = "0821-8903-3044"; HANDLE = "@sunaribeachresortselayar"
LOGO = "../assets/logo-sunari-cream.png"; P = "../assets/photos/senja/69-meja-berdua-matahari-merah.jpg"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@500;600&display=swap" rel="stylesheet">'
GOLD = "#E9C48A"
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#bbb;font-family:Montserrat,sans-serif}}
.s{{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#150a05;color:#FBF4EC;text-align:center}}
.bg{{position:absolute;left:0;top:-210px;width:1080px;height:1920px;object-fit:cover;filter:saturate(1.08) contrast(1.03)}}
.vt{{position:absolute;left:0;right:0;top:0;height:700px;background:linear-gradient(180deg,rgba(20,9,4,.72),rgba(20,9,4,.28) 70%,rgba(20,9,4,0))}}
.vb{{position:absolute;left:0;right:0;bottom:0;height:560px;background:linear-gradient(0deg,#150a05 0,rgba(21,10,5,.96) 55%,rgba(21,10,5,0))}}
.fr{{position:absolute;inset:46px;border:1px solid rgba(233,196,138,.6)}}.fr2{{position:absolute;inset:58px;border:1px solid rgba(233,196,138,.22)}}
.lg{{position:absolute;left:50%;transform:translateX(-50%);top:110px;width:250px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}}
.cap{{font-weight:600;font-size:20px;letter-spacing:.42em;text-transform:uppercase;color:{GOLD}}}
.orn{{display:flex;align-items:center;justify-content:center;gap:22px}}.orn i{{display:block;width:120px;height:1px;background:linear-gradient(90deg,rgba(233,196,138,0),{GOLD})}}.orn i:last-child{{transform:scaleX(-1)}}.orn b{{width:9px;height:9px;transform:rotate(45deg);border:1px solid {GOLD}}}
.sh{{text-shadow:0 2px 16px rgba(0,0,0,.6)}}
.serif{{font-family:'Cormorant Garamond',serif}}
"""
html = f'''<div class="s" id="promo-akhir-tahun-v2"><img class="bg" src="{P}" alt="">
 <div class="vt"></div><div class="vb"></div><div class="fr"></div><div class="fr2"></div><img class="lg" src="{LOGO}" alt="">
 <div class="sh serif" style="position:absolute;left:80px;right:80px;top:330px">
  <div class="cap" style="margin-bottom:26px">Promo Akhir Tahun</div>
  <div style="font-weight:500;font-size:118px;line-height:.96">{HEAD1}<br><i style="color:{GOLD};font-weight:400;font-size:100px">{HEAD2}</i></div></div>
 <div class="sh" style="position:absolute;left:80px;right:80px;top:1352px">
  <div class="orn"><i></i><b></b><i></i></div>
  <div class="serif" style="font-style:italic;font-size:42px;line-height:1.28;margin:20px 40px 0;color:#F3E3CC">{QUOTE}</div>
  <div style="display:flex;align-items:center;justify-content:center;gap:34px;margin-top:30px">
   <div style="text-align:right"><div class="cap" style="font-size:17px;color:#FBF4EC">Diskon sampai</div><div class="serif" style="font-style:italic;font-size:34px;margin-top:4px;color:#F3E3CC">{GIFT.split(' untuk')[0]}</div></div>
   <div class="serif" style="font-size:150px;line-height:.85;font-weight:500;font-variant-numeric:lining-nums;color:{GOLD}">{PCT}</div>
   <div style="text-align:left"><div class="cap" style="font-size:17px;color:#FBF4EC">Kode</div><div style="margin-top:8px;border:1px solid {GOLD};padding:10px 22px;font-weight:600;font-size:30px;letter-spacing:.14em;color:{GOLD}">{CODE}</div></div></div>
  <div class="serif" style="font-style:italic;font-size:30px;margin-top:16px;color:#E8D2B0">untuk tamu yang reservasi langsung</div>
  <div class="cap" style="margin-top:34px;font-size:18px;letter-spacing:.4em">Reservasi via WhatsApp</div>
  <div class="serif" style="font-size:58px;margin-top:2px">{CONTACT}</div>
  <div style="font-size:17px;letter-spacing:.28em;color:{GOLD};margin-top:6px;font-weight:500">{HANDLE.upper()}</div></div></div>'''
(H / "promo_akhir_tahun_v2.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
