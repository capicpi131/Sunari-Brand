"""Carousel feed "Empat cara menunggu matahari terbenam" (8 slide, 1080x1350).
Run: python3 social/build_sunset_sitting.py && node social/render_sunset_sitting.js  -> social/sunset-sitting/*.png"""
import pathlib
H = pathlib.Path(__file__).parent
IG = "@sunaribeachresortselayar"; WA = "0821-8903-3044"
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">'
N = 8
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#bbb;font-family:Montserrat,sans-serif;color:#5A3E31}
.t{position:relative;overflow:hidden;margin:30px auto;background:#FBF4EC;width:1080px;height:1350px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.sh{text-shadow:0 2px 14px rgba(0,0,0,.6),0 1px 3px rgba(0,0,0,.45)}
.pf{font-family:'Playfair Display',serif;font-weight:500}
.gold{color:#FDB15D;font-style:italic}
.kick{font-weight:700;font-size:24px;letter-spacing:.28em;text-transform:uppercase;color:#FDB15D}
.ft{position:absolute;left:120px;right:120px;bottom:60px;display:flex;justify-content:space-between;font-weight:700;font-size:20px;letter-spacing:.14em;text-transform:uppercase;color:#FBF4EC;padding-top:18px;border-top:1.5px solid rgba(251,244,236,.45)}
.ft.d{color:#5A3E31;border-top-color:rgba(138,95,72,.35)}
.logo{position:absolute;left:120px;top:84px;width:240px}
"""
T = []
def foot(n, dark=False):
    return f'<div class="ft{" d" if dark else ""}"><span>{IG}</span><span>{n} / {N}</span></div>'
def grad(top, bot):
    return f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,{top}) 0%,rgba(0,0,0,{top*.55:.2f}) 30%,rgba(0,0,0,0) 52%,rgba(0,0,0,0) 62%,rgba(0,0,0,{bot}) 100%)"></div>'
def photo(n, img, pos, kicker, big, text, size=100, at="bottom", gt=.35, gb=.7):
    if at == "bottom":
        box = "left:120px;right:120px;bottom:160px"
    else:
        box = "left:120px;right:120px;top:230px"
        gt, gb = .7, .15
    T.append(f'''<div class="t" id="sitting-{n:02d}"><img class="bg" src="{P}{img}" style="object-position:{pos}" alt="">{grad(gt, gb)}
  <img class="logo" src="{LOGO_D}" alt="">
  <div class="sh" style="position:absolute;{box};color:#FBF4EC">
    <div class="kick">{kicker}</div>
    <div class="pf" style="font-size:{size}px;line-height:1.05;margin-top:14px">{big}</div>
    <div style="font-size:34px;line-height:1.45;margin-top:22px">{text}</div></div>{foot(n)}</div>''')

# 1 cover
photo(1, "senja/65-kayak-single-matahari-terbenam-1753.jpg", "50% 40%", "Di Pantai Sunari, Selayar",
      "Empat cara menunggu <i class='gold'>matahari terbenam</i>", "Geser, lalu pilih tempat dudukmu →", size=96, at="top")
# 2 stake
photo(2, "senja/29-dua-kursi-menghadap-senja.jpg", "50% 50%", "Senja di sini",
      "Tidak perlu dikejar. <i class='gold'>Cukup pilih tempat duduknya.</i>", "", size=92, at="top")
# 3-6 the four ways
photo(3, "senja/45-dua-kayak-matahari-1751.jpg", "50% 100%", "1 / 4 · Di atas kayak",
      "Biarkan matahari <i class='gold'>turun di depanmu.</i>", "Dayung pelan sampai agak ke tengah, lalu berhenti.", size=92, at="top")
photo(4, "aktivitas/05-ayunan-raksasa-senja.jpg", "50% 50%", "2 / 4 · Di ayunan raksasa",
      "Gratis untuk tamu, <i class='gold'>favorit semua orang.</i>", "Datang lebih awal supaya dapat giliran.", size=92, at="top")
photo(5, "senja/47-payung-di-antara-kelapa-1755.jpg", "50% 0%", "3 / 4 · Di bawah payung",
      "Kaki di pasir, <i class='gold'>tanpa agenda.</i>", "Tidak ada yang perlu dikerjakan sampai langit berubah warna.", size=96, at="top")
photo(6, "senja/53-afterglow-lampu-gantung-1807.jpg", "50% 20%", "4 / 4 · Di meja Senja Dinner",
      "Matahari turun, <i class='gold'>kamu tetap duduk.</i>", "Afterglow menyusul, makan malam jam 18.30. Pesan sehari sebelumnya.", size=92, at="top")
# 7 recap
rows = [("16.00", "Sewa kayak"), ("±17.50", "Matahari terbenam"), ("±18.10", "Afterglow"), ("18.30", "Senja Dinner (pesan H-1)")]
rh = "".join(f'<div style="display:flex;align-items:baseline;gap:36px;padding:26px 0;border-bottom:1.5px solid rgba(138,95,72,.25)"><div class="pf" style="font-size:72px;color:#E07A4B;width:260px;flex:none">{a}</div><div style="font-size:38px;color:#5A3E31;font-weight:500">{b}</div></div>' for a, b in rows)
T.append(f'''<div class="t" id="sitting-07" style="background:linear-gradient(180deg,#FBF4EC 0%,#F7A7A1 100%)">
  <img class="logo" src="{LOGO}" alt="">
  <div style="position:absolute;left:120px;right:120px;top:260px">
    <div style="font-weight:700;font-size:24px;letter-spacing:.28em;text-transform:uppercase;color:#7A5039">Screenshot slide ini</div>
    <div class="pf" style="font-size:84px;line-height:1.05;margin-top:16px;color:#5A3E31">Satu sore, <i style="color:#A67C64">empat tempat duduk.</i></div>
    <div style="margin-top:40px">{rh}</div></div>{foot(7, True)}</div>''')
# 8 CTA
T.append(f'''<div class="t" id="sitting-08"><img class="bg" src="{P}senja/28-matahari-di-bawah-daun.jpg" style="object-position:50% 50%" alt="">{grad(.5, .75)}
  <img class="logo" src="{LOGO_D}" alt="">
  <div class="sh" style="position:absolute;left:120px;right:120px;bottom:160px;color:#FBF4EC">
    <div class="pf" style="font-size:88px;line-height:1.05">Simpan dulu, <i class="gold">biar senjamu tinggal berangkat.</i></div>
    <div style="font-size:36px;line-height:1.45;margin-top:26px">Tag orang yang mau kamu ajak duduk di sini.</div>
    <div style="font-size:36px;font-weight:700;margin-top:18px;color:#FDB15D">WhatsApp {WA}</div></div>{foot(8)}</div>''')

(H / "sunset_sitting.html").write_text(f'<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>Empat cara menunggu matahari terbenam</title>{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>', encoding="utf-8")
print("ok", len(T))
