"""Feed 4:5 "Promo Akhir Tahun" v3 (1080x1350), turunan build_promo_akhir_tahun_v3.py. Story v3 (1080x1920): tata letak mengikuti model referensi (kode promo, mockup ponsel, strip BOOK NOW)
dengan gaya SunaRi yang selaras (Cormorant + emas, bingkai ganda, soft selling). Diskon sampai 10%.
Run: python3 social/build_promo_akhir_tahun_feed.py && node social/render_promo_akhir_tahun_feed.js -> social/promo-akhir-tahun/promo-akhir-tahun-feed.png"""
import pathlib
H = pathlib.Path(__file__).parent
# ---- CONTENT
KICK = "Promo Akhir Tahun &middot; Diskon Sampai"
PCT = "10%"; SUB = "Tutup tahun dengan senja yang hangat"
VALID = "Pesan 1&ndash;15 Des &middot; Menginap 5&ndash;31 Des 2026"; CODE = "AKHIRTAHUN"; CTA = "BOOK NOW"
CONTACT = "WA 0821-8903-3044"; HANDLE = "@sunaribeachresortselayar"
LOGO = "../assets/logo-sunari-cream.png"; LOGOD = "../assets/logo-sunari-driftwood.png"
BG = "../assets/photos/senja/60-berdua-bawah-payung-kelapa-1753.jpg"; PH = "../assets/photos/superior-bungalow/02-eksterior-depan.jpg"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">'
GOLD = "#E9C48A"; DEEP = "#5A3E31"; DRIFT = "#A67C64"; CREAM = "#FBF4EC"; SAND = "#E6C89B"
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#bbb;font-family:Montserrat,sans-serif}}
.s{{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#150a05;color:{CREAM};text-align:center}}
.sf{{font-family:'Cormorant Garamond',serif}}
.bg{{position:absolute;left:0;top:0;width:1080px;height:1140px;object-fit:cover;object-position:50% 8%;filter:saturate(1.12) brightness(1.05)}}
.vt{{position:absolute;left:0;right:0;top:0;height:780px;background:linear-gradient(180deg,rgba(25,11,5,.7),rgba(25,11,5,.38) 45%,rgba(25,11,5,.08) 80%,rgba(25,11,5,.25))}}
.vb{{position:absolute;left:0;right:0;top:780px;height:360px;background:linear-gradient(180deg,rgba(25,11,5,.2),rgba(25,11,5,.7))}}
.fr{{position:absolute;top:46px;left:46px;right:46px;bottom:222px;border:1px solid rgba(233,196,138,.6);z-index:5;pointer-events:none}}.fr2{{position:absolute;top:58px;left:58px;right:58px;bottom:234px;border:1px solid rgba(233,196,138,.22);z-index:5;pointer-events:none}}
.lg{{position:absolute;left:50%;transform:translateX(-50%);top:78px;width:210px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}}
.cap{{font-weight:600;letter-spacing:.38em;text-transform:uppercase;color:{GOLD}}}
.sh{{text-shadow:0 2px 16px rgba(0,0,0,.55)}}
.orn{{display:flex;align-items:center;justify-content:center;gap:20px}}.orn i{{display:block;width:100px;height:1px;background:linear-gradient(90deg,rgba(233,196,138,0),{GOLD})}}.orn i:last-child{{transform:scaleX(-1)}}.orn b{{width:9px;height:9px;transform:rotate(45deg);border:1px solid {GOLD}}}
.big{{position:absolute;left:0;right:0;top:228px;font-size:250px;line-height:1;font-weight:500;font-variant-numeric:lining-nums;color:{CREAM};text-shadow:0 4px 24px rgba(0,0,0,.45)}}
.ghost{{position:absolute;left:0;right:0;top:228px;font-size:250px;line-height:1;font-weight:500;font-variant-numeric:lining-nums;transform:scaleY(-.55) translateY(-86%);transform-origin:top;color:{GOLD};opacity:.3;-webkit-mask-image:linear-gradient(0deg,#000,transparent 70%)}}
.code{{position:absolute;left:100px;right:100px;top:566px;display:flex;align-items:center;gap:30px}}
.code span{{font-size:24px;letter-spacing:.2em;font-weight:500;white-space:nowrap;text-transform:uppercase}}
.box{{flex:1;padding:10px;border:1px solid rgba(233,196,138,.8)}}.box div{{background:linear-gradient(135deg,#F0D3A0,{GOLD});color:{DEEP};font-weight:600;font-size:42px;letter-spacing:.16em;padding:16px 0 16px .16em;box-shadow:0 8px 24px rgba(0,0,0,.35)}}
.ph{{position:absolute;left:50%;top:740px;transform-origin:top center;transform:translateX(-50%) rotate(-3deg) scale(.86);width:470px;height:960px;border-radius:76px;background:linear-gradient(145deg,#fff,#e8dccb);padding:17px;box-shadow:0 30px 70px rgba(0,0,0,.6),inset 0 0 0 4px #d6c2a8;z-index:1}}
.scr{{position:relative;width:100%;height:100%;border-radius:60px;overflow:hidden;background:#F3EADF;color:#3b2a20;text-align:left}}
.top{{height:62px;background:{DRIFT};color:#fff;font-size:18px;font-weight:600;display:flex;justify-content:space-between;align-items:center;padding:0 32px}}
.hd{{background:{DEEP};color:#fff;padding:18px 24px;display:flex;align-items:center;gap:16px}}
.av{{width:58px;height:58px;border-radius:50%;background:{CREAM} url({LOGOD}) center/74% no-repeat}}.hd b{{font-size:22px;display:block}}.hd small{{font-size:16px;opacity:.8}}
.pic{{height:215px;background:url({PH}) center/cover}}
.msg{{margin:18px 20px 0;padding:16px 20px;border-radius:6px 20px 20px 20px;background:#fff;font-size:20px;line-height:1.38;box-shadow:0 2px 6px rgba(0,0,0,.12)}}
.me{{margin:12px 20px 0 60px;background:#E7F2DC;border-radius:20px 6px 20px 20px}}
.c2{{display:inline-block;margin-top:6px;background:{SAND};color:{DEEP};font-weight:700;padding:3px 12px;border-radius:6px;letter-spacing:.06em}}
.mon{{position:absolute;z-index:3;left:56px;top:985px;width:200px;transform:rotate(-2deg);filter:drop-shadow(0 14px 22px rgba(0,0,0,.5))}}
.mon .m{{height:150px;border:8px solid #dcdcdc;border-bottom-width:20px;border-radius:8px;background:url({BG}) center/cover}}.mon .st{{width:52px;height:30px;margin:0 auto;background:linear-gradient(#bbb,#eee)}}.mon .bs{{width:130px;height:7px;margin:0 auto;background:#ccc;border-radius:4px}}
.bt{{z-index:2;position:absolute;left:0;right:0;bottom:0;height:210px;background:{CREAM};color:#2a1a10;border-top:3px solid {SAND}}}
"""
html = f'''<div class="s" id="promo-akhir-tahun-feed"><img class="bg" src="{BG}" alt=""><div class="vt"></div><div class="vb"></div><div class="fr"></div><div class="fr2"></div>
 <img class="lg" src="{LOGO}" alt="">
 <div class="sh sf" style="position:absolute;left:0;right:0;top:222px"><div class="cap" style="font-size:19px">{KICK}</div></div>
 <div class="big sf">{PCT}</div>
 <div class="sh sf" style="position:absolute;left:0;right:0;top:480px;font-style:italic;font-size:44px;color:#F3E3CC">{SUB}</div>
 <div class="sh" style="position:absolute;left:0;right:0;top:760px"><div class="orn" style="display:none"><i></i><b></b><i></i></div></div>
 <div class="code sh"><span>Kode Promo</span><div class="box"><div class="sf" style="font-family:Montserrat">{CODE}</div></div></div>
 <div class="sh" style="position:absolute;left:0;right:0;top:688px"><div class="cap" style="font-size:19px;letter-spacing:.3em;color:#FBF4EC;text-shadow:0 1px 3px rgba(0,0,0,.9),0 2px 14px rgba(0,0,0,.8)">{VALID}</div></div>
 <div class="ph"><div class="scr"><div class="top"><span>••••  WA</span><span>16.21</span><span>100%</span></div>
  <div class="hd"><div class="av"></div><div><b>SunaRi Beach Resort</b><small>Akun bisnis &middot; online</small></div></div><div class="pic"></div>
  <div class="msg">Halo SunaRi, saya ingin menutup tahun di Selayar.<br>Check-in: <br>Check-out: <br>Kode promo: <span class="c2">{CODE}</span></div>
  <div class="msg me">Dengan senang hati. Kami cek ketersediaan &amp; diskon akhir tahun untuk Anda.</div></div></div>
 <div class="mon"><div class="m"></div><div class="st"></div><div class="bs"></div></div>
 <div class="bt"><div class="sf" style="position:absolute;left:0;right:0;top:24px;font-size:72px;font-weight:500;letter-spacing:.3em;padding-left:.3em">{CTA}</div>
  <div class="orn" style="position:absolute;left:0;right:0;top:112px"><i style="background:linear-gradient(90deg,rgba(166,124,100,0),{DRIFT})"></i><b style="border-color:{DRIFT}"></b><i style="background:linear-gradient(90deg,rgba(166,124,100,0),{DRIFT})"></i></div>
  <div class="sf" style="position:absolute;left:0;right:0;top:124px;font-size:42px;color:{DRIFT};font-weight:500;letter-spacing:.04em">{CONTACT}</div>
  <div style="position:absolute;left:0;right:0;top:176px;font-size:15px;letter-spacing:.26em;color:{DRIFT};font-weight:500">{HANDLE.upper()}</div></div></div>'''
(H / "promo_akhir_tahun_feed.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
