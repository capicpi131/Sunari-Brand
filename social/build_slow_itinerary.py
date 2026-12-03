"""Carousel slow living "Itinerary paling santai di Selayar" (8 slide, 1080x1350).
Run: python3 social/build_slow_itinerary.py && node social/render_slow_itinerary.js  -> social/slow-itinerary/*.png"""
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
def photo(n, img, pos, kicker, big, text, size=100, at="bottom", gt=.35, gb=.7, tint=0):
    if at == "bottom":
        box = "left:120px;right:120px;bottom:160px"
    else:
        box = "left:120px;right:120px;top:230px"
        gt, gb = (.9 if tint else .7), .15
    T.append(f'''<div class="t" id="slowit-{n:02d}"><img class="bg" src="{P}{img}" style="object-position:{pos}" alt=""><div style="position:absolute;inset:0;background:rgba(0,0,0,{tint})"></div>{grad(gt, gb)}
  <img class="logo" src="{LOGO_D}" alt="">
  <div class="sh" style="position:absolute;{box};color:#FBF4EC">
    <div class="kick">{kicker}</div>
    <div class="pf" style="font-size:{size}px;line-height:1.05;margin-top:14px">{big}</div>
    <div style="font-size:34px;line-height:1.45;margin-top:22px">{text}</div></div>{foot(n)}</div>''')

# 1 cover
photo(1, "taman/03-taman-dari-teras-bungalow.jpg", "30% 50%", "Slow living di Pantai Sunari",
      "Itinerary paling santai <i class='gold'>di Selayar</i>", "Isinya hampir kosong. Memang sengaja.", size=100, at="top", tint=.22)
photo(2, "pantai/04-kursi-santai-bawah-pohon.jpg", "50% 50%", "Sebelum geser",
      "Liburan tidak harus penuh.", "Kadang yang kamu butuh cuma <i class='gold'>ruang kosong.</i>", size=100, at="top", tint=.22)
photo(3, "standard-bungalow/03-kamar-depan.jpg", "50% 60%", "Pagi · bangun tanpa alarm",
      "Biarkan pagi <i class='gold'>menunggumu.</i>", "Tirai blackout menjaga kamar tetap teduh sampai kamu sendiri yang siap.", size=96, at="top", tint=.22)
photo(4, "vip-standard-bungalow/04-teras-view-laut.jpg", "75% 50%", "Pagi · kopi di teras",
      "Seduh sendiri, <i class='gold'>duduk pelan.</i>", "Set kopi dan teh ada di kamar. Nikmati dari kursi santai, menghadap laut atau taman.", size=96, at="top", tint=.22)
photo(5, "pantai/03-pulau-di-seberang.jpg", "50% 100%", "Siang · tidak ke mana-mana",
      "Sarapan, lalu <i class='gold'>tidak ke mana-mana.</i>", "Sarapan termasuk, resto buka sejak 07.00. Pulau Gusung terlihat dari pantai. Turnya bisa besok.", size=92, at="top", tint=.22)
photo(6, "senja/30-matahari-merah-dan-daun.jpg", "50% 60%", "Sore · duduk saja",
      "Matahari turun, <i class='gold'>kamu tidak perlu ke mana-mana.</i>", "Sekitar 17.50. Tidak ada yang perlu dikejar.", size=92, at="top")
# 7 recap
rows = ["Memasang alarm", "Menjadwalkan tiap jam", "Berburu spot foto", "Merasa bersalah karena istirahat"]
rh = "".join(f'<div style="display:flex;align-items:center;gap:34px;padding:30px 0;border-bottom:1.5px solid rgba(138,95,72,.25)"><div class="pf" style="font-size:60px;color:#E07A4B;width:70px;flex:none">&#10003;</div><div style="font-size:40px;color:#5A3E31;font-weight:500">{r}</div></div>' for r in rows)
T.append(f'''<div class="t" id="slowit-07" style="background:linear-gradient(180deg,#FBF4EC 0%,#F7A7A1 100%)">
  <img class="logo" src="{LOGO}" alt="">
  <div style="position:absolute;left:120px;right:120px;top:260px">
    <div style="font-weight:700;font-size:24px;letter-spacing:.28em;text-transform:uppercase;color:#7A5039">Screenshot slide ini</div>
    <div class="pf" style="font-size:84px;line-height:1.05;margin-top:16px;color:#5A3E31">Yang boleh <i style="color:#A67C64">kamu lewatkan.</i></div>
    <div style="margin-top:40px">{rh}</div></div>{foot(7, True)}</div>''')
# 8 CTA
T.append(f'''<div class="t" id="slowit-08"><img class="bg" src="{P}senja/28-matahari-di-bawah-daun.jpg" style="object-position:50% 50%" alt="">{grad(.5, .75)}
  <img class="logo" src="{LOGO_D}" alt="">
  <div class="sh" style="position:absolute;left:120px;right:120px;bottom:160px;color:#FBF4EC">
    <div class="pf" style="font-size:88px;line-height:1.05">Simpan dulu, <i class="gold">buat hari kamu butuh jeda.</i></div>
    <div style="font-size:36px;line-height:1.45;margin-top:26px">Tag orang yang perlu libur dari kesibukannya.</div>
    <div style="font-size:36px;font-weight:700;margin-top:18px;color:#FDB15D">WhatsApp {WA}</div></div>{foot(8)}</div>''')

(H / "slow_itinerary.html").write_text(f'<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>Itinerary paling santai di Selayar</title>{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>', encoding="utf-8")
print("ok", len(T))
