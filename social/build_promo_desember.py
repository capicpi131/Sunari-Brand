"""Story "Senja Desember" (1080x1920) model desain terang: logo, kata skrip + judul besar, tagline, periode, diskon besar,
daftar yang menanti, foto kamar di bawah, ajakan reservasi. Diskon sampai 10%, berlaku 5-31 Des 2026.
Zona aman Story/TikTok: konten dalam .fg (y 150-1600). Ekspor HD: node social/render_promo_desember.js
Run: python3 social/build_promo_desember.py && node social/render_promo_desember.js -> social/promo-desember/promo-desember.png"""
import pathlib
H = pathlib.Path(__file__).parent
# ---- CONTENT
SCRIPT = "Senja"; BIG = "DESEMBER"; TAG = "Tutup tahun dengan senja yang hangat"
BOOKING = "1 &ndash; 15 Desember 2026"; STAY = "5 &ndash; 31 Desember 2026"; MINSTAY = "2 malam"
NOW_T = "Segera Booking"
NOW = "Sebelum tahun berganti, beri diri Anda jeda: dua malam, satu senja, satu cerita."
PCT = "10%"; CODE = "SENJASUNARI"
INC_T = "Yang Menanti Anda di SunaRi"
INC = ["Bungalow kayu tepi Pantai Sunari &nbsp;|&nbsp; Sarapan &nbsp;|&nbsp; Wi-Fi", "Ayunan raksasa gratis &nbsp;|&nbsp; Senja Selayar setiap sore"]
TNC = "*Syarat &amp; ketentuan berlaku"
CONTACT = "WA 0821-8903-3044"; HANDLE = "@sunaribeachresortselayar"
LOGO = "../assets/logo-sunari-color.png"; LOGOC = "../assets/logo-sunari-sunset.png"
P = "../assets/photos/superior-bungalow/04-kamar-loteng.jpg"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Allura&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
CREAM = "#FBF4EC"; DEEP = "#5A3E31"; TERRA = "#F27B4A"; GOLD = "#F88858"; SAND = "#FFD7BF"; DRIFT = "#A67C64"
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#bbb;font-family:Montserrat,sans-serif}}
.s{{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:{CREAM};color:{DEEP};text-align:center}}
.wave{{position:absolute;inset:0}}
.ph{{position:absolute;left:0;right:0;bottom:0;height:800px;background:url({P}) center 40%/cover;filter:brightness(1.08) saturate(1.1)}}
.fade{{position:absolute;left:0;right:0;bottom:650px;height:150px;background:linear-gradient(180deg,{CREAM},rgba(251,244,236,0))}}
.dark{{position:absolute;left:0;right:0;bottom:0;height:700px;background:linear-gradient(0deg,rgba(40,22,12,.72),rgba(40,22,12,.62) 62%,rgba(40,22,12,0))}}
.abs{{position:absolute;left:0;right:0}}
.fg{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:50% 0;transform:translateY(150px) scale(.84)}}
"""
wave = f'''<svg class="wave" viewBox="0 0 1080 1920" preserveAspectRatio="none"><path d="M-40 260 C 220 140, 360 420, 640 300 S 1000 120, 1140 260 L1140 0 L-40 0Z" fill="#fff" opacity=".7"/><path d="M-40 760 C 200 640, 420 900, 700 760 S 980 600, 1140 700 L1140 1500 L-40 1500Z" fill="#FFE6D8" opacity=".6"/><path d="M-40 420 C 260 560, 520 300, 800 460 S 1040 560, 1140 480" stroke="{GOLD}" stroke-width="2" fill="none" opacity=".45"/></svg>'''
html = f'''<div class="s" id="promo-desember">{wave}
 <div class="ph"></div><div class="fade"></div><div class="dark"></div>
 <div class="fg"><img class="abs" src="{LOGO}" style="left:50%;transform:translateX(-50%);right:auto;top:50px;width:370px" alt="">
 <div class="abs" style="top:236px;font-family:Allura,cursive;font-size:250px;line-height:1;color:{GOLD};z-index:2;transform:rotate(-4deg)">{SCRIPT}</div>
 <div class="abs" style="top:408px;font-weight:800;font-size:150px;line-height:1;letter-spacing:.02em;color:{DRIFT}">{BIG}</div>
 <div class="abs" style="top:600px;font-weight:500;font-size:36px;letter-spacing:.02em">{TAG}</div>
 <div class="abs" style="top:664px;display:flex;justify-content:center;gap:0;font-size:25px"><div style="padding:0 30px;border-right:1px solid {GOLD}"><div style="font-size:16px;font-weight:700;letter-spacing:.2em;color:{GOLD}">PERIODE PEMESANAN</div><div style="font-weight:600;margin-top:4px">{BOOKING}</div></div><div style="padding:0 30px;border-right:1px solid {GOLD}"><div style="font-size:16px;font-weight:700;letter-spacing:.2em;color:{GOLD}">PERIODE MENGINAP</div><div style="font-weight:600;margin-top:4px">{STAY}</div></div><div style="padding:0 30px"><div style="font-size:16px;font-weight:700;letter-spacing:.2em;color:{GOLD}">MINIMUM STAY</div><div style="font-weight:600;margin-top:4px">{MINSTAY}</div></div></div>
 <div class="abs" style="top:742px;display:flex;align-items:center;justify-content:center;gap:26px">
   <div style="text-align:right;font-weight:600;font-size:28px;line-height:1.25;text-transform:uppercase;letter-spacing:.06em">Diskon<br>sampai</div>
   <div style="font-weight:700;font-size:230px;line-height:.9;color:{TERRA};letter-spacing:-.02em">{PCT}</div>
   <div style="text-align:left;font-weight:600;font-size:28px;line-height:1.25;color:{DEEP}">untuk tamu<br>reservasi<br>langsung</div></div>
 <div class="abs" style="top:960px"><span style="display:inline-block;border:2px solid {GOLD};padding:12px 34px;font-size:26px;letter-spacing:.08em;font-weight:500">Kode Promo : <b style="font-weight:700;color:{TERRA};letter-spacing:.14em">{CODE}</b></span></div>
 <div class="abs" style="top:1050px;font-weight:700;font-size:28px">{INC_T}</div>
 <div class="abs" style="top:1096px;font-size:25px;line-height:1.55;font-weight:500">{INC[0]}<br>{INC[1]}</div>
 <div class="abs" style="top:1198px;font-size:18px;opacity:.8">{TNC}</div>
 <div class="abs" style="top:1425px;padding:0 80px;color:{CREAM};text-shadow:0 2px 6px rgba(0,0,0,.7),0 2px 22px rgba(0,0,0,.8)">
   <div style="font-weight:700;font-size:23px;letter-spacing:.38em;text-transform:uppercase;color:#fff">{NOW_T}</div>
   <div style="font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500;font-size:44px;line-height:1.25;margin-top:16px">&ldquo;{NOW}&rdquo;</div></div>
 <div class="abs" style="bottom:150px;color:{CREAM};text-shadow:0 2px 12px rgba(0,0,0,.6)">
   <div style="font-weight:700;font-size:34px">Reservasi langsung via :</div>
   <div style="font-family:'Cormorant Garamond',serif;font-weight:600;font-size:76px;margin-top:6px;letter-spacing:.02em">{CONTACT}</div></div>
 <div class="abs" style="bottom:70px;display:flex;justify-content:center;align-items:center;gap:22px;color:{SAND};font-size:19px;letter-spacing:.26em;font-weight:500;text-shadow:0 1px 8px rgba(0,0,0,.6)"><img src="{LOGOC}" style="height:44px" alt=""><span>{HANDLE.upper()}</span></div></div></div>'''
(H / "promo_desember.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
