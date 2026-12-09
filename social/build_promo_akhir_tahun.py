"""Story Instagram "Promo Akhir Tahun" (diskon sampai 10%), turunan dari build_book_direct.py. Story Instagram "Book Direct" (1080x1920) mengikuti model desain referensi: logo atas, judul + angka besar,
kotak kode promo, mockup ponsel (chat WhatsApp), strip krem "BOOK NOW" di bawah.
EDIT bagian CONTENT, lalu: python3 social/build_promo_akhir_tahun.py && node social/render_promo_akhir_tahun.js -> social/promo-akhir-tahun/promo-akhir-tahun.png"""
import pathlib
H = pathlib.Path(__file__).parent

# ---- CONTENT (ubah sesuai promo yang berlaku; kebijakan brand: harga/persen diskon sebaiknya tidak dicantumkan)
KICKER = "PROMO AKHIR TAHUN &middot; DISKON SAMPAI"
BIG = "10%"                      # contoh lain: "10%" jika diskon resmi sudah ditetapkan
SUB = "Tutup tahun dengan senja Selayar<br>Reservasi langsung via WhatsApp"
CODE = "AKHIRTAHUN"
CTA = "BOOK NOW"
CONTACT = "WA 0821-8903-3044"
HANDLE = "@sunaribeachresortselayar"

LOGO = "../assets/logo-sunari-cream.png"
BG = "../assets/photos/senja/42-teras-bingkai-daun-1744.jpg"
PH = "../assets/photos/superior-bungalow/02-eksterior-depan.jpg"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">'
GOLD = "#E6C89B"; DEEP = "#5A3E31"; DRIFT = "#A67C64"; CREAM = "#FBF4EC"
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#bbb;font-family:Montserrat,sans-serif}}
.s{{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#2a1a10;color:{CREAM};text-align:center}}
.bg{{position:absolute;left:0;top:0;width:100%;height:1640px;object-fit:cover;object-position:50% 40%;filter:brightness(1.5) saturate(1.15) contrast(1.02)}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,22,12,.62),rgba(40,22,12,.25) 38%,rgba(40,22,12,.1) 55%,rgba(40,22,12,.35))}}
.lg{{position:absolute;left:50%;transform:translateX(-50%);top:92px;width:300px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))}}
.k{{position:absolute;left:0;right:0;font-weight:500;letter-spacing:.14em;text-shadow:0 2px 14px rgba(0,0,0,.5)}}
.big{{position:absolute;left:0;right:0;top:375px;font-family:'Playfair Display',serif;font-weight:500;font-variant-numeric:lining-nums;font-size:330px;line-height:1;text-shadow:0 4px 24px rgba(0,0,0,.4)}}
.ghost{{display:none}}
.code{{position:absolute;left:92px;right:92px;top:790px;display:flex;align-items:center;gap:36px}}
.code span{{font-size:34px;letter-spacing:.1em;font-weight:500;white-space:nowrap}}
.box{{flex:1;padding:12px;border:2px solid rgba(230,200,155,.7)}}
.box div{{background:{GOLD};color:{DEEP};font-weight:600;font-size:56px;letter-spacing:.06em;padding:28px 0;box-shadow:0 8px 24px rgba(0,0,0,.3)}}
/* ponsel */
.ph{{position:absolute;left:50%;top:920px;transform:translateX(-50%) rotate(-3deg);width:480px;height:1000px;z-index:1;border-radius:78px;background:linear-gradient(145deg,#fff,#e9dfd3);padding:18px;box-shadow:0 30px 70px rgba(0,0,0,.55),inset 0 0 0 4px #d8c7b4}}
.scr{{position:relative;width:100%;height:100%;border-radius:62px;overflow:hidden;background:#EFE6DA;color:#333;text-align:left}}
.top{{height:70px;background:{DRIFT};color:#fff;font-size:20px;font-weight:600;display:flex;justify-content:space-between;align-items:center;padding:0 34px}}
.hd{{background:{DEEP};color:#fff;padding:20px 26px;display:flex;align-items:center;gap:18px}}
.av{{width:62px;height:62px;border-radius:50%;background:{CREAM} url({LOGO.replace('cream','driftwood')}) center/72% no-repeat}}
.hd b{{font-size:24px;display:block}}.hd small{{font-size:17px;opacity:.8}}
.pic{{height:230px;background:url({PH}) center/cover}}
.msg{{margin:22px 22px 0;padding:18px 22px;border-radius:6px 22px 22px 22px;background:#fff;font-size:21px;line-height:1.4;box-shadow:0 2px 6px rgba(0,0,0,.12)}}
.me{{margin:14px 22px 0 70px;background:#DCF1D2;border-radius:22px 6px 22px 22px}}
.code2{{display:inline-block;margin-top:8px;background:{GOLD};color:{DEEP};font-weight:700;padding:4px 14px;border-radius:6px;letter-spacing:.05em}}
.btn{{position:absolute;left:22px;right:22px;bottom:26px;background:{DEEP};color:#fff;text-align:center;font-weight:600;font-size:22px;letter-spacing:.12em;padding:22px 0;border-radius:12px}}
/* monitor */
.mon{{position:absolute;z-index:3;left:34px;top:1425px;width:270px;transform:rotate(-2deg);filter:drop-shadow(0 14px 22px rgba(0,0,0,.45))}}
.mon .m{{height:178px;border:9px solid #d9d9d9;border-bottom-width:22px;border-radius:8px;background:url({BG}) center/cover}}
.mon .st{{width:60px;height:34px;margin:0 auto;background:linear-gradient(#bbb,#eee)}}.mon .bs{{width:150px;height:8px;margin:0 auto;background:#ccc;border-radius:4px}}
/* bawah */
.bt{{z-index:2;position:absolute;left:0;right:0;bottom:0;height:280px;background:{CREAM};color:#111}}
.bt .c{{position:absolute;left:0;right:0;top:40px;font-family:'Playfair Display',serif;font-size:84px;letter-spacing:.28em;padding-left:.28em;color:#161616}}
.bt .u{{position:absolute;left:0;right:0;top:158px;font-family:'Playfair Display',serif;font-size:46px;color:{DRIFT};letter-spacing:.03em}}
.bt .h{{position:absolute;left:0;right:0;top:222px;font-size:20px;letter-spacing:.22em;color:{DRIFT};font-weight:500}}
"""
html = f'''<div class="s" id="promo-akhir-tahun"><img class="bg" src="{BG}" alt=""><div class="sh"></div>
 <img class="lg" src="{LOGO}" alt="">
 <div class="k" style="top:330px;font-size:38px">{KICKER}</div>
 <div class="k" style="top:715px;font-size:27px;line-height:1.5;font-weight:400;letter-spacing:.06em">{SUB}</div>
 <div class="big">{BIG}</div>
 <div class="code"><span>Kode Promo :</span><div class="box"><div>{CODE}</div></div></div>
 <div class="ph"><div class="scr">
   <div class="top"><span>•••• WA</span><span>16.21</span><span>100%</span></div>
   <div class="hd"><div class="av"></div><div><b>SunaRi Beach Resort</b><small>Akun bisnis · online</small></div></div>
   <div class="pic"></div>
   <div class="msg">Halo SunaRi, saya mau reservasi kamar.<br>Check-in: <br>Check-out: <br>Tipe kamar: <br>Kode promo: <span class="code2">{CODE}</span></div>
   <div class="msg me">Terima kasih! Admin kami segera membalas dengan ketersediaan &amp; diskon akhir tahun.</div>
   <div class="btn">KIRIM PESAN</div></div></div>
 <div class="mon"><div class="m"></div><div class="st"></div><div class="bs"></div></div>
 <div class="bt"><div class="c">{CTA}</div><div class="u">{CONTACT}</div><div class="h">{HANDLE.upper()}</div></div></div>'''
(H / "promo_akhir_tahun.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
