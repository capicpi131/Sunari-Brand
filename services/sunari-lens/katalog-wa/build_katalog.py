"""Katalog WhatsApp Business "Sunari Lens": 10 slide persegi 1080x1080, gaya poster Sunari Lens.
Pakai: python3 services/sunari-lens/katalog-wa/build_katalog.py && node services/sunari-lens/katalog-wa/render.js
Data jam & spot diambil dari social/SUNSET_GUIDE.md dan social/build_sunset.py (Panduan Senja)."""
import pathlib
H = pathlib.Path(__file__).parent
P = "../../../assets/photos/"
LOGO = "../../../assets/logo-sunari-cream.png"
WA = "0821-8903-3044"
N = 10

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#0b0807}
.s{width:1080px;height:1080px;position:relative;overflow:hidden;margin:0 auto 24px;font-family:Montserrat,sans-serif;color:#FBF4EC;
  background:radial-gradient(ellipse 70% 45% at 85% 0%,rgba(255,138,92,.16),transparent 70%),radial-gradient(ellipse 60% 40% at 0% 100%,rgba(166,124,100,.16),transparent 70%),linear-gradient(180deg,#1E1511,#140E0B)}
.s>*{position:absolute}
.grain{inset:0;opacity:.35;pointer-events:none}
.gold{background:linear-gradient(180deg,#FFD39A 0%,#FDB15D 45%,#FF8A5C 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.g{color:#FDB15D}
em{font-family:'Playfair Display',serif;font-style:italic;font-weight:500}
/* frame & bars */
.cn{width:40px;height:40px;border:0 solid #FDB15D;z-index:6}
.cn.a{left:24px;top:24px;border-top-width:3px;border-left-width:3px}.cn.b{right:24px;bottom:24px;border-bottom-width:3px;border-right-width:3px}
.top{left:56px;right:56px;top:40px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.top img{height:56px;filter:drop-shadow(0 2px 6px rgba(0,0,0,.6))}
.top .pg{text-shadow:0 2px 8px rgba(0,0,0,.85);font-size:20px;font-weight:800;letter-spacing:.1em;color:#FDB15D;display:flex;align-items:center;gap:12px}
.top .pg span{color:#FBF4EC}
.bot{text-shadow:0 2px 8px rgba(0,0,0,.85);left:56px;right:56px;bottom:36px;display:flex;justify-content:space-between;align-items:center;font-size:20px;font-weight:700;z-index:5}
.bot .r{color:#EADBCD;font-weight:600}
.bot svg{vertical-align:-4px;margin-right:8px}
/* heading */
.hd{left:56px;right:56px;top:124px;z-index:4}
.kick{font-size:21px;font-weight:800;letter-spacing:.16em;color:#FDB15D}
.ttl{font-size:58px;font-weight:800;line-height:1.08;margin-top:6px}
.ttl em{font-size:62px}
.lead{font-size:24px;font-weight:500;margin-top:10px;color:#FBF4EC;line-height:1.4}
.ph{background-size:cover;background-position:center;border-radius:10px;box-shadow:0 0 0 2px rgba(253,177,93,.75),0 14px 30px rgba(0,0,0,.5)}
.lbl{position:absolute;left:0;right:0;bottom:0;padding:34px 14px 12px;border-radius:0 0 10px 10px;background:linear-gradient(180deg,transparent,rgba(12,7,5,.92));font-weight:800;font-size:21px;line-height:1.2}
.lbl small{display:block;font-size:18px;font-weight:600;color:#FDB15D;margin-top:2px}
ul.b{list-style:none}
ul.b li{position:relative;padding:4px 0 4px 28px;font-size:26px;font-weight:600;line-height:1.3}
ul.b li::before{content:"";position:absolute;left:4px;top:15px;width:11px;height:11px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFD39A,#FF8A5C)}
.h3{font-size:20px;font-weight:800;letter-spacing:.14em;color:#FDB15D;margin:18px 0 6px}
.tip{border:2px solid rgba(253,177,93,.6);border-radius:10px;padding:14px 18px;font-size:22px;font-weight:500;line-height:1.4;background:rgba(253,177,93,.07)}
.tip b{color:#FDB15D}
.chip{display:inline-flex;align-items:center;gap:8px;border-radius:40px;padding:10px 20px;font-size:21px;font-weight:700;background:rgba(251,244,236,.12);border:1.5px solid rgba(253,177,93,.55)}
"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,400;1,500&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
GRAIN = '<svg class="grain" width="100%" height="100%"><filter id="gr{i}"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .9  0 0 0 0 .8  0 0 0 .05 0"/></filter><rect width="100%" height="100%" filter="url(#gr{i})"/></svg>'
PIN = '<svg width="16" height="21" viewBox="0 0 14 18" fill="#FDB15D"><path d="M7 0a7 7 0 0 0-7 7c0 5 7 11 7 11s7-6 7-11a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 7 4.5a2.5 2.5 0 0 1 0 5z"/></svg>'
PHONE = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FDB15D" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
CLOCK = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FDB15D" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>'
SUN = '<svg width="20" height="20" viewBox="0 0 200 200"><defs><mask id="sm{i}"><rect width="200" height="200" fill="#fff"/><rect y="112" width="200" height="6"/><rect y="128" width="200" height="8"/><rect y="146" width="200" height="10"/><rect y="166" width="200" height="12"/></mask></defs><circle cx="100" cy="100" r="96" fill="#FDB15D" mask="url(#sm{i})"/></svg>'

def ph(img, pos="50% 50%", extra=""):
    return f'background-image:url({P}{img});background-position:{pos};{extra}'

def slide(i, inner, chrome=True):
    bars = ""
    if chrome:
        bars = (f'<div class="top"><img src="{LOGO}"><div class="pg">{SUN.format(i=i)}SUNARI LENS <span>{i:02d} / {N:02d}</span></div></div>'
                f'<div class="bot"><div>{PHONE}WhatsApp <span class="g">{WA}</span></div><div class="r">{PIN} SunaRi Beach Resort Selayar</div></div>')
    return f'<section class="s" id="s{i:02d}">{GRAIN.format(i=i)}<div class="cn a"></div><div class="cn b"></div>{inner}{bars}</section>'

S = []

# ---------------------------------------------------------------- 01 Sampul
S.append(slide(1, f'''
<div style="left:380px;top:0;width:700px;height:1080px;{ph('senja/27-tamu-dan-pohon-kelapa.jpg','0 0','background-size:auto 1080px;transform:scaleX(-1);-webkit-mask-image:linear-gradient(270deg,transparent 0%,#000 34%)')}"></div>
<div style="inset:0;background:linear-gradient(0deg,rgba(20,14,11,.85) 0%,transparent 22%),linear-gradient(180deg,rgba(20,14,11,.6) 0%,transparent 14%)"></div>
<div style="left:64px;top:196px;width:600px">
  <div class="kick">KATALOG JASA FOTOGRAFI</div>
  <div style="font-size:74px;font-weight:800;line-height:1;margin-top:16px">ABADIKAN</div>
  <div class="gold" style="font-size:92px;font-weight:800;line-height:1.02">MOMENMU</div>
  <div style="font-family:'Playfair Display',serif;font-style:italic;font-size:62px;line-height:1.1;margin-top:2px">di Bawah Senja</div>
  <div style="font-size:26px;font-weight:600;line-height:1.4;margin-top:22px">Jasa foto &amp; video profesional<br>di SunaRi Beach Resort Selayar</div>
  <div style="margin-top:28px;display:inline-block;border-radius:12px;padding:14px 26px;background:linear-gradient(160deg,#FDB15D,#FF8A5C);color:#2A1B13">
    <div style="font-size:19px;font-weight:800;letter-spacing:.12em">MULAI DARI</div><div style="font-size:50px;font-weight:800;line-height:1.05">Rp150.000</div></div>
  <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:24px"><span class="chip">3 paket</span><span class="chip">8 lokasi foto</span><span class="chip">Foto + video</span></div>
</div>
<div style="right:64px;bottom:96px;font-size:22px;font-weight:800;letter-spacing:.06em;display:flex;align-items:center;gap:10px">GESER UNTUK DETAIL <span class="g" style="font-size:34px">→</span></div>
'''))

# ---------------------------------------------------------------- 02 Pilihan paket
def pcard(img, pos, name, dur, price, best=False):
    st = "background:linear-gradient(160deg,#FDB15D,#FF8A5C);color:#2A1B13;box-shadow:0 14px 30px rgba(255,138,92,.3)" if best else "background:rgba(20,14,11,.85);border:2px solid rgba(253,177,93,.7)"
    tag = '<div style="position:absolute;left:50%;top:-18px;transform:translateX(-50%);white-space:nowrap;background:#2A1B13;color:#FDB15D;font-size:17px;font-weight:800;letter-spacing:.1em;padding:7px 16px;border-radius:30px;border:2px solid #FDB15D">★ PALING DIMINATI</div>' if best else ""
    pc = "#2A1B13" if best else ""
    return f'''<div style="position:relative;flex:1;border-radius:12px;padding:12px;display:flex;flex-direction:column;{st}">{tag}
  <div class="ph" style="height:290px;{ph(img,pos)}"></div>
  <div style="flex:1;display:flex;flex-direction:column;text-align:center;padding:14px 4px 6px"><div style="font-family:'Playfair Display',serif;font-size:31px;font-weight:600;line-height:1.15">{name}</div>
  <div style="font-size:21px;font-weight:600;margin-top:6px">{dur}</div>
  <div class="{'' if best else 'gold'}" style="font-size:44px;font-weight:800;margin-top:auto;padding-top:8px;color:{pc}">{price}</div></div></div>'''
S.append(slide(2, f'''
<div class="hd"><div class="kick">PILIHAN PAKET</div><div class="ttl">Pilih Paket <em class="gold">Sesuai Momenmu</em></div></div>
<div style="left:56px;right:56px;top:300px;display:flex;gap:18px;align-items:stretch">
{pcard('senja/35-matahari-cakrawala-1751.jpg','50% 55%','Foto Senja<br>&nbsp;','17.00 – 18.30<br>(±1,5 jam)','Rp150.000')}
{pcard('aktivitas/06-ayunan-gaun-merah-senja.jpg','50% 40%','Sunari Halfday Lens','Setengah hari','Rp500.000',True)}
{pcard('taman/05-meja-taman-view-laut-gazebo.jpg','50% 50%','Sunari Fullday Lens','Seharian penuh','Rp900.000')}
</div>
<div style="left:56px;right:56px;top:902px;text-align:center;font-size:22px;font-weight:500;line-height:1.4"><b class="g">Semua paket:</b> fotografer profesional · DSLR 4 lensa · file mentah · edit foto &amp; video</div>
'''))

# ---------------------------------------------------------------- 03-05 Detail paket
def detail(i, no, name, dur, price, panel, items, spot, tip, best=False):
    star = '<span style="margin-left:14px;vertical-align:8px;font-family:Montserrat;font-style:normal;font-size:16px;font-weight:800;letter-spacing:.1em;color:#2A1B13;background:linear-gradient(160deg,#FDB15D,#FF8A5C);padding:6px 12px;border-radius:30px">★ PALING DIMINATI</span>' if best else ""
    return slide(i, f'''
{panel}
<div style="left:540px;right:56px;top:128px">
  <div class="kick">PAKET {no:02d}</div>
  <div style="font-family:'Playfair Display',serif;font-size:50px;font-weight:600;line-height:1.08;margin-top:6px">{name}</div>{star and f'<div style="margin-top:10px">{star}</div>'}
  <div style="display:flex;align-items:center;gap:10px;font-size:24px;font-weight:700;margin-top:12px">{CLOCK}{dur}</div>
  <div class="gold" style="font-size:66px;font-weight:800;line-height:1.1;margin-top:6px">{price}</div>
  <div class="h3">COCOK UNTUK</div>
  <ul class="b">{"".join(f"<li>{x}</li>" for x in items)}</ul>
  <div class="h3">SPOT DISARANKAN</div>
  <div style="font-size:23px;font-weight:600;line-height:1.4">{spot}</div>
  <div class="tip" style="margin-top:20px">{tip}</div>
</div>''')

S.append(detail(3, 1, "Foto Senja", "17.00 – 18.30 WITA (±1,5 jam)", "Rp150.000",
    f'<div class="ph" style="left:56px;top:128px;width:450px;height:806px;{ph("senja/29-dua-kursi-menghadap-senja.jpg","45% 50%")}"><div class="lbl">Dua kursi menghadap senja<small>Pantai Sunari</small></div></div>',
    ["Lamaran", "Honeymoon &amp; anniversary", "Portrait siluet senja"],
    "Bibir pantai · Ayunan raksasa · Payung &amp; lampu gantung",
    "<b>Pas sekali:</b> sesi 17.00–18.30 mencakup 4 fase cahaya: golden hour, sunset, afterglow &amp; blue hour."))
S.append(detail(4, 2, "Sunari Halfday Lens", "Setengah hari", "Rp500.000",
    f'<div class="ph" style="left:56px;top:128px;width:450px;height:806px;{ph("aktivitas/08-ayunan-gaun-merah-kelapa.jpg","50% 40%")}"><div class="lbl">Ayunan raksasa<small>Spot favorit &amp; gratis</small></div></div>',
    ["Prewedding", "Foto wisuda", "Ulang tahun &amp; keluarga", "Katalog produk UMKM"],
    "Taman &amp; gazebo · Teras VIP Standard · Bibir pantai · Ayunan raksasa",
    "<b>Tips:</b> pilih sesi sore agar foto Anda ditutup dengan senja.", best=True))
flow = [("taman/03-taman-dari-teras-bungalow.jpg", "50% 50%", "Pagi", "Taman &amp; teras"),
        ("pantai/04-kursi-santai-bawah-pohon.jpg", "50% 60%", "Siang", "Pantai &amp; kursi santai"),
        ("senja/53-afterglow-lampu-gantung-1807.jpg", "50% 55%", "Senja", "Lampu gantung tepi pantai")]
panel = '<div style="left:56px;top:128px;width:450px;height:806px;display:flex;flex-direction:column;gap:14px">' + "".join(
    f'<div class="ph" style="position:relative;flex:1;{ph(f,pos)}"><div class="lbl">{t}<small>{d}</small></div></div>' for f, pos, t, d in flow) + "</div>"
S.append(detail(5, 3, "Sunari Fullday Lens", "Seharian penuh", "Rp900.000", panel,
    ["Liburan keluarga", "Reuni &amp; rombongan", "Konten brand + video"],
    "Semua spot, dari taman pagi hari sampai senja di bibir pantai",
    "<b>Contoh alur:</b> pagi di taman → siang di pantai → sore di ayunan → senja di bibir pantai."))

# ---------------------------------------------------------------- 06 Inklusi
def inc(icon, t, d):
    return f'''<div style="display:flex;gap:18px;align-items:flex-start;padding:18px;border-radius:12px;background:rgba(251,244,236,.06);border:1.5px solid rgba(253,177,93,.45)">
  <div style="flex:none;width:66px;height:66px;border-radius:50%;border:2.5px solid #FDB15D;display:flex;align-items:center;justify-content:center">{icon}</div>
  <div><div style="font-size:26px;font-weight:800;line-height:1.2">{t}</div><div style="font-size:21px;font-weight:500;margin-top:4px;line-height:1.35;color:#EADBCD">{d}</div></div></div>'''
ic = lambda d: f'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#FDB15D" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
I_PERSON = ic('<circle cx="12" cy="7" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>')
I_CAM = ic('<rect x="2" y="6" width="20" height="14" rx="2.5"/><path d="M8 6l1.5-3h5L16 6"/><circle cx="12" cy="13" r="4"/>')
I_FILE = ic('<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>')
I_EDIT = ic('<path d="M15 4l5 5L9 20H4v-5z"/><path d="M13 6l5 5"/>')
def lens(mm, t, d):
    return f'''<div style="flex:1;text-align:center;padding:16px 10px;border-radius:12px;background:rgba(20,14,11,.85);border:1.5px solid rgba(253,177,93,.45)">
  <div style="width:112px;height:112px;margin:0 auto;border-radius:50%;background:radial-gradient(circle,#2b211c 0 38%,#0c0807 39% 46%,#2a1f19 47% 60%,#0c0807 61%);box-shadow:0 0 0 3px #FF8A5C,0 0 16px rgba(255,138,92,.4);display:flex;align-items:center;justify-content:center">
    <span class="gold" style="font-size:{30 if len(mm) < 5 else 21}px;font-weight:800">{mm}</span></div>
  <div style="font-size:23px;font-weight:800;margin-top:12px">{t}</div><div style="font-size:19px;font-weight:500;margin-top:4px;line-height:1.3;color:#EADBCD">{d}</div></div>'''
S.append(slide(6, f'''
<div class="hd"><div class="kick">SEMUA PAKET TERMASUK</div><div class="ttl">Yang Anda <em class="gold">Dapatkan</em></div></div>
<div style="left:56px;right:56px;top:286px;display:grid;grid-template-columns:1fr 1fr;gap:14px">
{inc(I_PERSON,"1 fotografer profesional","Memotret sepanjang sesi Anda")}
{inc(I_CAM,"Kamera DSLR + 4 lensa","35 · 50 · 70–300 · 18–105&nbsp;mm")}
{inc(I_FILE,"File foto &amp; video mentah","File asli hasil sesi")}
{inc(I_EDIT,"Editing foto + video","Dikirim maks. 7 hari kerja")}
</div>
<div style="left:56px;right:56px;top:612px"><div class="h3" style="margin:0 0 12px">4 LENSA UNTUK SETIAP MOMEN</div>
<div style="display:flex;gap:14px">
{lens("35mm","Suasana","Orang &amp; latar pantai sekaligus")}
{lens("50mm","Potret","Wajah tajam, latar lembut")}
{lens("70–300","Tele","Siluet &amp; kayak dari jauh")}
{lens("18–105","Serbaguna","Lanskap luas sampai dekat")}
</div></div>
'''))

# ---------------------------------------------------------------- 07 Lokasi
spots = [("senja/35-matahari-cakrawala-1751.jpg", "50% 55%", "Bibir Pantai", "17.30 – 18.00"),
         ("aktivitas/05-ayunan-raksasa-senja.jpg", "50% 45%", "Ayunan Raksasa", "17.20 – 17.50"),
         ("senja/42-teras-bingkai-daun-1744.jpg", "50% 40%", "Teras VIP Standard", "17.00 – 17.50"),
         ("senja/51-kayak-double-jalur-cahaya-1751.jpg", "50% 55%", "Di Atas Kayak*", "17.00 – 17.40"),
         ("senja/23-pohon-meranggas-senja.jpg", "50% 50%", "Pohon Tepi Pantai", "17.35 – 17.55"),
         ("senja/32-payung-lampu-senja-1751.jpg", "50% 50%", "Payung &amp; Lampu", "16.30 – 18.00"),
         ("taman/05-meja-taman-view-laut-gazebo.jpg", "50% 50%", "Taman &amp; Gazebo", "Pagi – sore"),
         ("resto/04-resto-malam-pohon-kelapa.jpg", "50% 55%", "Bajoy Beach Resto", "Malam")]
grid = "".join(f'<div class="ph" style="position:relative;height:268px;{ph(f,pos)}"><div class="lbl">{n}<small>{t}</small></div></div>' for f, pos, n, t in spots)
S.append(slide(7, f'''
<div class="hd"><div class="kick">LOKASI FOTO</div><div class="ttl">8 Spot Foto <em class="gold">di SunaRi</em></div></div>
<div style="left:56px;right:56px;top:288px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">{grid}</div>
<div style="left:56px;right:56px;top:868px;font-size:21px;font-weight:500;line-height:1.4;text-align:center">Jam = waktu terbaik tiap spot. <span class="g">*Sewa kayak terpisah: single Rp50.000 · double Rp100.000</span></div>
'''))

# ---------------------------------------------------------------- 08 Jam terbaik
phases = [("senja/44-dua-kayak-emas-1743.jpg", "50% 50%", "Golden Hour", "16.50 – 17.40", "Cahaya hangat untuk wajah"),
          ("senja/35-matahari-cakrawala-1751.jpg", "50% 55%", "Sunset", "17.40 – 17.55", "Matahari menyentuh laut"),
          ("senja/37-afterglow-kayak-pelampung-1814.jpg", "50% 60%", "Afterglow", "17.55 – 18.15", "Langit jingga keunguan"),
          ("senja/38-blue-hour-kayak-1815.jpg", "50% 60%", "Blue Hour", "18.15 – 18.30", "Biru tenang, lampu menyala")]
cards = "".join(f'''<div style="flex:1"><div class="ph" style="height:250px;{ph(f,pos)}"></div>
  <div style="font-size:25px;font-weight:800;margin-top:12px">{n}</div><div class="g" style="font-size:22px;font-weight:800;margin-top:2px">{t}</div>
  <div style="font-size:19px;font-weight:500;margin-top:4px;line-height:1.3;color:#EADBCD">{d}</div></div>''' for f, pos, n, t, d in phases)
S.append(slide(8, f'''
<div class="hd"><div class="kick">JAM TERBAIK BERFOTO</div><div class="ttl">4 Fase Cahaya <em class="gold">Senja</em></div></div>
<div style="left:56px;right:56px;top:282px;height:8px;border-radius:8px;background:linear-gradient(90deg,#FDB15D,#FF8A5C 35%,#F7A7A1 65%,#5B6FA8)"></div>
<div style="left:56px;right:56px;top:310px;display:flex;gap:16px">{cards}</div>
<div class="tip" style="left:56px;right:56px;top:722px;padding:16px 22px">
  <div style="font-size:20px;font-weight:800;letter-spacing:.14em;color:#FDB15D;margin-bottom:6px">TIPS PERSIAPAN SESI</div>
  <ul class="b"><li style="font-size:22px">Busana polos atau warna cerah agar menonjol saat siluet</li><li style="font-size:22px">Bawa properti: bunga, toga, atau produk Anda</li><li style="font-size:22px">Musim senja terbaik April – Desember</li></ul></div>
'''))

# ---------------------------------------------------------------- 09 Inspirasi
insp = [("aktivitas/07-ayunan-gaun-merah-tengah.jpg", "50% 35%", "Portrait", "Ayunan raksasa"),
        ("senja/34-pasangan-selfie-bawah-daun.jpg", "50% 60%", "Pasangan", "Bawah pohon ketapang"),
        ("senja/75-afterglow-dua-sahabat.jpg", "60% 60%", "Sahabat &amp; keluarga", "Afterglow tepi pantai"),
        ("senja/39-kayak-single-samping-1753.jpg", "50% 55%", "Petualangan", "Kayak saat senja"),
        ("senja/85-siluet-tirai-senja-persegi.jpg", "50% 50%", "Momen santai", "Tirai &amp; jalur cahaya"),
        ("senja/50-meja-dua-gelas-bawah-daun-1752.jpg", "50% 55%", "Produk", "Meja tepi pantai")]
g2 = "".join(f'<div class="ph" style="position:relative;height:300px;{ph(f,pos)}"><div class="lbl">{n}<small>{d}</small></div></div>' for f, pos, n, d in insp)
S.append(slide(9, f'''
<div class="hd"><div class="kick">INSPIRASI FOTO</div><div class="ttl">Suasana Nyata <em class="gold">di SunaRi</em></div></div>
<div style="left:56px;right:56px;top:288px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px">{g2}</div>
<div style="left:56px;right:56px;top:916px;text-align:center;font-size:21px;font-weight:500;color:#EADBCD">Foto asli dari area SunaRi Beach Resort sebagai inspirasi gaya &amp; suasana.</div>
'''))

# ---------------------------------------------------------------- 10 Booking
steps = [("1", "Chat WhatsApp", "Pilih paket &amp; tanggal sesi"), ("2", "Bayar DP 50%", "Tanggal langsung terkunci"),
         ("3", "Pelunasan H-1", "Paling lambat sehari sebelum sesi"), ("4", "Sesi foto di SunaRi", "Hasil dikirim maks. 7 hari kerja")]
st = "".join(f'''<div style="display:flex;align-items:center;gap:18px;padding:12px 0">
  <div style="flex:none;width:58px;height:58px;border-radius:50%;background:linear-gradient(160deg,#FDB15D,#FF8A5C);color:#2A1B13;font-size:30px;font-weight:800;display:flex;align-items:center;justify-content:center">{n}</div>
  <div><div style="font-size:27px;font-weight:800">{t}</div><div style="font-size:21px;font-weight:500;color:#EADBCD;margin-top:2px">{d}</div></div></div>''' for n, t, d in steps)
S.append(slide(10, f'''
<div style="right:0;top:0;width:470px;height:1080px;{ph('senja/59-makan-senja-payung-1810.jpg','62% 50%','background-size:cover')};-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 35%)"></div>
<div style="right:0;top:0;width:470px;height:1080px;background:linear-gradient(180deg,rgba(20,14,11,.75) 0%,transparent 18%,transparent 70%,rgba(20,14,11,.85) 100%)"></div>
<div class="hd" style="right:430px"><div class="kick">BOOKING DALAM 4 LANGKAH</div><div class="ttl">Cara <em class="gold">Pesan</em></div></div>
<div style="left:56px;width:560px;top:282px">{st}</div>
<div style="left:56px;right:56px;top:660px;border-radius:14px;padding:22px 26px;background:rgba(20,14,11,.9);border:2px solid rgba(253,177,93,.75)">
  <div style="display:flex;align-items:center;gap:20px">
    <div style="flex:none;width:76px;height:76px;border-radius:50%;border:3px solid #FDB15D;display:flex;align-items:center;justify-content:center">{PHONE.replace('width="22" height="22"','width="38" height="38"')}</div>
    <div><div style="font-size:21px;font-weight:800;letter-spacing:.1em">PESAN SEKARANG VIA WHATSAPP</div>
    <div class="gold" style="font-size:62px;font-weight:800;line-height:1.05">{WA}</div><div style="font-size:21px;font-weight:600;color:#EADBCD">wa.me/6282189033044</div></div></div>
  <div style="display:flex;align-items:flex-start;gap:10px;margin-top:14px;font-size:20px;font-weight:600;line-height:1.4">{PIN}<div>Semua sesi hanya di <span class="g">SunaRi Beach Resort Selayar</span><br><span style="font-weight:500;color:#EADBCD">Jl. Poros Benteng – Appatana KM 14, Bontosikuyu, Kepulauan Selayar</span></div></div>
</div>
'''))

html = f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(S)}</body></html>'
(H / "katalog.html").write_text(html)
print(len(S), "slide")
