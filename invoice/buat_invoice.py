"""Invoice / penawaran / kwitansi SunaRi ("jenis": "invoice" | "penawaran" | "lunas", "bahasa": "id" | "en"): data JSON -> HTML A4 -> PNG (2x) + PDF.
Pakai: python3 invoice/buat_invoice.py invoice/data/<file>.json"""
import json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent

KETENTUAN = ["DP {pct}% dibayar saat pemesanan sebagai tanda jadi.",
             "DP tidak dapat dikembalikan (non-refundable), tetapi dapat dijadwalkan ulang (reschedule).",
             "Sisa pembayaran dilunasi saat check-in."]
BAYAR = ["Transfer Bank: BRI", "No. Rek: 025701011852534", "A.N. A A Gede Eka Putra", "Tunai"]


TEKS = {
    "id": dict(kepada="KEPADA:", dari="DARI:", desk="DESKRIPSI", harga="HARGA / MALAM", qty="QTY", malam="MALAM", kamar="UNIT",
               total="TOTAL", kategori="Kategori", tanggal="Tanggal", mp="Metode Pembayaran", hormat="Hormat kami,",
               scan="SCAN UNTUK CHAT", scan2="WhatsApp SunaRi<br>konfirmasi &amp; bukti transfer", tc="Ketentuan",
               foot="PEMBAYARAN DIANGGAP LUNAS SETELAH DANA DITERIMA",
               dari_v=["SunaRi Beach Resort Selayar", "Jl. Poros Benteng – Appatana KM 14", "Desa Patikarya, Kep. Selayar, Sulsel", "+62 821-8903-3044"],
               t_lunas="Invoice", no_lunas="No. Invoice", status="Status", paid="LUNAS", sub_lunas="Lunas · Pembayaran Diterima",
               r_total="TOTAL", r_paid="DIBAYAR", r_bal="SISA", d_lunas="Detail Pembayaran", thanks="Terima kasih telah menginap di SunaRi."),
    "en": dict(kepada="BILL TO:", dari="FROM:", desk="DESCRIPTION", harga="RATE / NIGHT", qty="QTY", malam="NIGHTS", kamar="ROOM",
               total="TOTAL", kategori="Category", tanggal="Date", mp="Payment Method", hormat="Sincerely,",
               scan="SCAN TO CHAT", scan2="SunaRi on WhatsApp<br>bookings &amp; enquiries", tc="Notes",
               foot="THANK YOU FOR STAYING WITH US",
               dari_v=["SunaRi Beach Resort Selayar", "Jl. Poros Benteng – Appatana KM 14", "Desa Patikarya, Kep. Selayar, South Sulawesi", "+62 821-8903-3044"],
               t_lunas="Invoice", no_lunas="Invoice No.", status="Status", paid="PAID", sub_lunas="Paid in Full · Payment Received",
               r_total="TOTAL", r_paid="PAID", r_bal="BALANCE DUE", d_lunas="Payment Details", thanks="Thank you for staying with us at SunaRi."),
}


def uang(n, en=False):
    return f"IDR {n:,.0f}" if en else "Rp " + f"{n:,.0f}".replace(",", ".")


rp = uang


CSS = """*{margin:0;padding:0;box-sizing:border-box}
@page{size:A4;margin:0}
body{background:#fff;font-family:Montserrat,sans-serif;color:#000;-webkit-font-smoothing:antialiased}
.pg{position:relative;width:794px;height:1123px;padding:26px}
.frame{height:100%;border:1px solid #888;padding:4px}
.in{height:100%;border:1px solid #dcdcdc;padding:34px 58px 22px;display:flex;flex-direction:column}

/* kepala */
.head{display:flex;justify-content:space-between;align-items:flex-start;height:168px}
.title{font-family:'Pinyon Script',cursive;font-size:132px;line-height:.9;color:#000;margin:34px 0 0 -16px}
.title.sm{font-size:86px;margin-top:56px}.title.pro{font-size:54px;margin-top:74px;white-space:nowrap}
.meta{display:grid;grid-template-columns:auto auto;column-gap:18px;row-gap:10px;margin-top:22px;white-space:nowrap}
.meta.lima{row-gap:6px;margin-top:14px}
.meta .k{font-family:'Playfair Display',serif;font-style:italic;font-size:11.5px;letter-spacing:.08em;color:#444;text-align:right;text-transform:uppercase}
.meta .v{font-size:13.5px;letter-spacing:.06em;font-weight:600;color:#000;text-align:right}

/* pihak */
.parties{display:flex;justify-content:space-between;align-items:center;margin-top:10px}
.pt{display:grid;white-space:nowrap;grid-template-columns:92px 1fr;font-size:13px;line-height:1.7}
.pt .k{font-weight:700;letter-spacing:.06em;font-size:11.5px;padding-top:2px;color:#000}
.pt .v{color:#333}.pt .v div:first-child{color:#000;font-weight:600}
.sep{width:280px;border-top:1px solid #222;margin:14px 0}
.logobox{flex:1;min-width:0;margin-left:28px;display:flex;justify-content:flex-end;align-items:center}
.logo{width:100%;max-width:262px;display:block}

/* tabel */
table{width:100%;border-collapse:collapse;margin-top:30px}
th{white-space:nowrap;font-size:11px;letter-spacing:.1em;color:#000;font-weight:700;padding:13px 4px;border-top:1.5px solid #222;border-bottom:1px solid #222;text-align:left}
td{padding:18px 4px;font-size:13.5px;color:#000;vertical-align:top;border-bottom:1px solid #ececec}
td small{display:block;font-size:11px;color:#444;margin-top:5px;letter-spacing:.01em;line-height:1.6;white-space:nowrap}
.r{text-align:right;white-space:nowrap}.c{text-align:center}
.rapat table{margin-top:22px}.rapat .ttd{margin-top:48px}.padat .ttd{margin-top:28px}.rapat .bottom{margin-top:16px}.rapat .mp{padding-top:10px}.rapat .qr{margin-top:8px}.rapat .head{height:156px}
.rapat td{padding-top:13px;padding-bottom:13px}
.padat .head{height:140px}.padat .pt{line-height:1.55}.padat .sep{margin:10px 0}.padat .mp h3{margin-bottom:6px}.padat .mp div{line-height:1.75}
tr.disk td{padding:10px 4px}
table.mix tr.subt td{padding:6px 4px;font-size:10.5px;font-weight:700;letter-spacing:.1em;border-bottom:1px solid #bbb;background:#f6f6f6}table.mix tr.subt td.r{font-size:12.5px;letter-spacing:.02em}
table.mix tr.grp td{padding:12px 4px 5px;font-size:10px;font-weight:700;letter-spacing:.14em;color:#555;border-bottom:1px solid #ccc}
table.mix tr.menu td{padding-top:3px;padding-bottom:3px;font-size:12.5px}
.mix-pg .head{height:108px}.mix-pg .title{font-size:104px;margin-top:18px}.mix-pg .logo{max-width:200px}.mix-pg .parties{margin-top:4px}
.mix-pg .pt{line-height:1.4;font-size:12.5px}.mix-pg th{padding-top:9px;padding-bottom:9px}.mix-pg tr.tot td{padding-top:10px;padding-bottom:10px}.mix-pg .sep{margin:8px 0}.mix-pg table{margin-top:14px}.mix-pg .ttd{margin-top:44px}.mix-pg .bottom{margin-top:6px}
.banyak td{padding-top:8px;padding-bottom:8px}.banyak .head{height:128px}.banyak .mp div{line-height:1.6}.banyak .mp h3{margin-bottom:6px}.banyak .mp{padding-top:4px}.banyak .qr{margin-top:8px}.banyak .ttd{margin-top:26px}.banyak .title{font-size:116px;margin-top:22px}.banyak td:first-child{white-space:nowrap}.penuh td{padding-top:4px;padding-bottom:4px}.penuh .mp div{line-height:1.5}.penuh .ttd{margin-top:20px}.penuh tr.tot td{padding-top:11px;padding-bottom:11px}.sesak .head{height:108px}.sesak .title{font-size:104px;margin-top:18px}.sesak .logo{max-width:200px}.sesak td{padding-top:4px;padding-bottom:4px}.sesak .qr img{width:72px;height:72px}.pg:not(.mix-pg) table.mix td{padding-top:15px;padding-bottom:15px;font-size:14px}.pg.padat:not(.mix-pg) table.mix td{padding-top:8px;padding-bottom:8px}.sesak td small{line-height:1}.sumpek td{padding-top:2px;padding-bottom:2px;font-size:13px}.sumpek th{padding-top:8px;padding-bottom:8px}.sumpek tr.tot td{padding-top:8px;padding-bottom:8px;font-size:14px}.sumpek .pt{line-height:1.45}.sesak.sumpek .ttd{margin-top:30px}.sumpek .hormat{margin-top:8px}.sesak .ttd{margin-top:12px}.sesak .mp div{line-height:1.4}.sesak .mp h3{margin-bottom:3px}.sesak .qr{margin-top:4px}.sesak .parties{margin-top:4px}.sesak table{margin-top:14px}.sesak .sep{margin:8px 0}.banyak td small{display:inline;margin:0 0 0 10px;font-size:10.5px;color:#666}
table.mix tr.menu td:first-child{white-space:nowrap}table.mix tr.menu small{display:inline;margin:0 0 0 8px;font-size:10.5px;color:#666}
.mix-pg td{padding-top:8px;padding-bottom:8px}table.mix tr.grp td{padding-top:8px;padding-bottom:4px}
.mix-pg .mp{padding-top:4px}.mix-pg .mp h3{font-size:18px;margin-bottom:4px}.mix-pg .mp div{line-height:1.6;font-size:11px}
.mix-pg .qr{margin-top:4px}.mix-pg .qr img{width:66px;height:66px}.mix-pg .row{padding:2px 0}.mix-pg .hormat{margin-top:8px}
.mix-pg .tc{margin-bottom:6px;padding-top:7px}.mix-pg .tc li{line-height:1.5}
table.dsk{table-layout:fixed}table.dsk th{font-size:9.5px;letter-spacing:.06em;padding-left:4px;padding-right:4px}table.dsk td{font-size:12.5px;padding-left:4px;padding-right:4px}table.dsk td b{font-weight:600}table.dsk td small{font-size:10.5px}table.dsk td:nth-child(3){color:#555}table.dsk tr.tot td{font-size:11px}table.dsk tr.tot td.r{font-size:15px}
tr.disk em{font-style:normal;font-size:11px;color:#444;margin-left:8px}
tr.tot td{vertical-align:middle;border-top:1.5px solid #222;border-bottom:1.5px solid #222;padding:13px 4px;font-weight:700;font-size:12px;letter-spacing:.1em}
tr.tot td.r{font-size:15px;letter-spacing:.01em}

/* bawah */
.bottom{display:flex;justify-content:space-between;align-items:flex-start;margin-top:22px}
.mp{padding-top:24px}
.mp h3{font-family:'Playfair Display',serif;font-style:italic;font-weight:400;font-size:21px;letter-spacing:.04em;text-transform:uppercase;margin-bottom:10px}
.mp div{font-size:12px;letter-spacing:.08em;line-height:1.9;text-transform:uppercase;color:#000}
.qr{display:flex;align-items:center;gap:14px;margin-top:14px}
.qr img{width:84px;height:84px;border:1px solid #222;padding:3px;display:block}
.qr p{font-size:11px;line-height:1.6;color:#333}.qr p b{display:block;font-size:12px;letter-spacing:.06em;color:#000;margin-bottom:2px}
.right{width:300px}
.row{display:flex;justify-content:flex-end;align-items:baseline;padding:4px 0;color:#222}
.row span:first-child{font-size:11px;letter-spacing:.08em;margin-right:18px}
.row span:last-child{font-size:13.5px;min-width:112px;text-align:right}
.row.b{border-top:1px solid #222;margin-top:6px;padding-top:11px;color:#111;font-weight:700}
.row.b span:last-child{font-size:15px}
.hormat{font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:16px;text-align:center;margin-top:16px}
.ttd{margin-top:50px;position:relative;padding-top:10px;text-align:center}.ttd::before{content:"";position:absolute;top:0;left:17%;right:17%;border-top:1px solid #222}
.ttd b{display:block;font-size:13px;letter-spacing:.14em;color:#000}
.ttd span{display:block;font-size:10px;letter-spacing:.1em;color:#555;margin-top:7px}

.sub{font-family:'Playfair Display',serif;font-style:italic;font-size:20px;margin:4px 0 6px}
.mp .note{font-size:13px;line-height:1.8;color:#222;text-transform:none;letter-spacing:0}

/* kaki */
.tc{margin-top:auto;margin-bottom:14px;border-top:1px solid #222;padding-top:10px}
.tc h4{font-size:11px;letter-spacing:.14em;font-weight:700;text-transform:uppercase;margin-bottom:6px}
.tc ol{padding-left:16px;font-size:11px;line-height:1.6;color:#222}
.foot{border-top:1px solid #e2e2e2;padding-top:10px;display:flex;justify-content:space-between;font-size:8.5px;letter-spacing:.05em;color:#555;gap:20px}
"""
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Playfair+Display:ital,wght@1,400;1,600'
         '&family=Montserrat:wght@400;500;700&display=swap" rel="stylesheet">')


def main(path):
    d = json.loads(pathlib.Path(path).read_text())
    en = d.get("bahasa") == "en"; T = TEKS["en" if en else "id"]; m = lambda n: uang(n, en)
    jenis = d.get("jenis", "invoice"); quo = jenis == "penawaran"; pro = jenis == "proforma"; lunas = jenis == "lunas"
    malam_mode = any("malam" in i for i in d["items"])
    sub = lambda i: i["harga"] * (i.get("kamar", 1) * i["malam"] if "malam" in i else i["qty"])
    disk = d.get("diskon") or []  # {"nama", "ket", "nilai"} atau daftar
    disk = [disk] if isinstance(disk, dict) else disk
    total = sum(sub(i) for i in d["items"]) - sum(x["nilai"] for x in disk)
    pct = d.get("dp_persen", 50); dp = round(total * pct / 100)

    if lunas:
        judul, info = T["t_lunas"], [(T["kategori"], d["kategori"]), (T["no_lunas"], d["no"]), (T["tanggal"], d["tanggal"]), (T["status"], T["paid"])]
    else:
        judul = "Penawaran" if quo else "Proforma Invoice" if pro else "Invoice"
        tempo = ("Berlaku Hingga", d["berlaku_hingga"]) if quo else ("Jatuh Tempo", d["jatuh_tempo"])
        info = [(T["kategori"], d["kategori"]), (f"No. {judul.split()[0]}", d["no"]), (T["tanggal"], d["tanggal"]), tempo]
        if d.get("kode"): info.insert(2, ("Kode", d["kode"]))
    meta = "".join(f'<div class="k">{k}</div><div class="v">{v}</div>' for k, v in info)
    meta_cls = " lima" if len(info) > 4 else ""

    if lunas:
        ketentuan = d.get("catatan", [])
    elif quo:
        ketentuan = [f"Penawaran berlaku hingga {d['berlaku_hingga']} dan bergantung pada ketersediaan kamar.",
                     "Pemesanan terkonfirmasi setelah DP {pct}% diterima sebagai tanda jadi."] + KETENTUAN[1:]
    elif pct == 0:  # tanpa DP: tagih pelunasan penuh
        ketentuan = ["Tagihan dilunasi penuh paling lambat tanggal jatuh tempo.",
                     "Pembayaran tidak dapat dikembalikan (non-refundable), tetapi dapat dijadwalkan ulang (reschedule).",
                     "Mohon kirim bukti transfer melalui WhatsApp untuk konfirmasi."]
    else:
        ketentuan = KETENTUAN
    ketentuan = d.get("ketentuan", ketentuan)

    ket = lambda i: "<br>".join(i["ket"]) if isinstance(i.get("ket"), list) else i.get("ket", "")
    lines = lambda xs: "".join(f"<div>{x}</div>" for x in xs)
    tbl_cls = ""
    if any("harga_asli" in i for i in d["items"]):  # kolom harga asli -> diskon -> harga diskon
        tbl_cls = ' class="dsk"'
        head = ('<th style="width:25%">DESKRIPSI</th><th class="r" style="width:15%">HARGA ASLI</th><th class="r" style="width:15%">DISKON</th>'
                '<th class="r" style="width:17%">HARGA DISKON</th><th class="c" style="width:9%">MALAM</th><th class="r" style="width:19%">TOTAL</th>')
        rows = "".join(f'<tr><td>{i["nama"]}{f"<small>{ket(i)}</small>" if i.get("ket") else ""}</td>'
                       f'<td class="r">{m(i["harga_asli"])}</td><td class="r">– {m(i["harga_asli"] - i["harga"])}</td>'
                       f'<td class="r"><b>{m(i["harga"])}</b></td><td class="c">{i["malam"]}</td><td class="r">{m(sub(i))}</td></tr>'
                       for i in d["items"])
        span = 5
    elif malam_mode and any("malam" not in i for i in d["items"]):  # campuran: kamar + resto
        tbl_cls = ' class="mix"'
        head = (f'<th style="width:44%">{T["desk"]}</th><th class="r">HARGA</th><th class="c">QTY</th>'
                f'<th class="c">{T["malam"]}</th><th class="r">{T["total"]}</th>')
        rows, grp = "", None
        grup_total = {}
        for i in d["items"]:
            if i.get("grup"): grup_total[i["grup"]] = grup_total.get(i["grup"], 0) + sub(i)
        subt = lambda g: f'<tr class="subt"><td colspan="4">SUBTOTAL {g}</td><td class="r">{m(grup_total[g])}</td></tr>' if d.get("subtotal_grup") and g else ""
        for i in d["items"]:
            if i.get("grup") and i["grup"] != grp:
                rows += subt(grp); grp = i["grup"]; rows += f'<tr class="grp"><td colspan="5">{grp}</td></tr>'
            q = i.get("kamar", 1) if "malam" in i else i["qty"]
            rows += (f'<tr{"" if "malam" in i and i.get("ket") else " class=\"menu\""}><td>{i["nama"]}{f"<small>{ket(i)}</small>" if i.get("ket") else ""}</td>'
                     f'<td class="r">{m(i["harga"])}</td><td class="c">{q}</td><td class="c">{i.get("malam", "–")}</td><td class="r">{m(sub(i))}</td></tr>')
        rows += subt(grp)
        span = 4
    elif malam_mode:
        head = f'<th style="width:42%">{T["desk"]}</th><th class="r">{T["harga"]}</th><th class="c">{T["kamar"]}</th><th class="c">{T["malam"]}</th><th class="r">{T["total"] if not en else "AMOUNT"}</th>'
        rows = "".join(f'<tr><td>{i["nama"]}{f"<small>{ket(i)}</small>" if i.get("ket") else ""}</td><td class="r">{m(i["harga"])}</td><td class="c">{i.get("kamar", 1)}</td>'
                       f'<td class="c">{i["malam"]}</td><td class="r">{m(sub(i))}</td></tr>' for i in d["items"])
        span = 4
    else:
        head = f'<th style="width:50%">{T["desk"]}</th><th class="r">HARGA SATUAN</th><th class="c" style="width:12%">QTY</th><th class="r">TOTAL</th>'
        rows = "".join(f'<tr><td>{i["nama"]}{f"<small>{ket(i)}</small>" if i.get("ket") else ""}</td><td class="r">{m(i["harga"])}</td>'
                       f'<td class="c">{i["qty"]}</td><td class="r">{m(sub(i))}</td></tr>' for i in d["items"])
        span = 3

    diskon_row = "".join(f'<tr class="disk"><td colspan="{span}">{x["nama"]}<em>{x.get("ket", "")}</em></td>'
                         f'<td class="r">– {m(x["nilai"])}</td></tr>' for x in disk)
    qr = f'<section class="qr"><img src="assets/qr-whatsapp.png" alt="QR WhatsApp"><p><b>{T["scan"]}</b>{T["scan2"]}</p></section>'
    if lunas:
        kiri = f'<div class="mp"><h3>{T["d_lunas"]}</h3><div class="note">{"<br>".join(d.get("pembayaran", []))}<br>{T["thanks"]}</div>{qr}</div>'
        ringkas = (f'<div class="row"><span>{T["r_total"]}</span><span>{m(total)}</span></div>'
                   f'<div class="row"><span>{T["r_paid"]}</span><span>{m(total)}</span></div>'
                   f'<div class="row b"><span>{T["r_bal"]}</span><span>{m(0)}</span></div>')
    elif pct == 0:
        kiri = f'<div class="mp"><h3>{T["mp"]}</h3>{lines(d.get("bayar", BAYAR))}{qr}</div>'
        bayar = d.get("dibayar", 0)
        ringkas = (f'<div class="row"><span>TOTAL TAGIHAN</span><span>{m(total)}</span></div>'
                   f'<div class="row"><span>{d.get("dibayar_label", "SUDAH DIBAYAR")}</span><span>{"– " if bayar else ""}{m(bayar)}</span></div>'
                   f'<div class="row b"><span>TOTAL PELUNASAN</span><span>{m(total - bayar)}</span></div>')
    else:
        kiri = f'<div class="mp"><h3>{T["mp"]}</h3>{lines(d.get("bayar", BAYAR))}{qr}</div>'
        ringkas = (f'<div class="row"><span>{"TOTAL PENAWARAN" if quo else "TOTAL TAGIHAN"}</span><span>{m(total)}</span></div>'
                   f'<div class="row"><span>DP {pct}% (TANDA JADI)</span><span>{"" if quo else "– "}{m(dp)}</span></div>'
                   f'<div class="row b"><span>SISA (SAAT CHECK-IN)</span><span>{m(total - dp)}</span></div>')
    tc = f'<div class="tc"><h4>{T["tc"]}</h4><ol>{"".join(f"<li>{k.format(pct=pct)}</li>" for k in ketentuan)}</ol></div>' if ketentuan else '<div class="tc" style="border:0"></div>'
    html = f'''<!doctype html><html lang="{"en" if en else "id"}"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="pg{' lunas' if lunas else ''}{' rapat' if disk or len(d['items']) >= 2 else ''}{' padat' if len(d['items']) + len(disk) >= 3 else ''}{' mix-pg' if 'class="mix"' in tbl_cls and len(d['items']) >= 6 else '' if 'class="mix"' in tbl_cls else ' banyak' + (' penuh' if len(d['items']) >= 7 else '') + (' sesak' if len(d['items']) >= 10 else '') + (' sumpek' if len(d['items']) >= 13 else '') if len(d['items']) >= 5 else ''}"><div class="frame"><div class="in">
  <div class="head"><div class="title{' sm' if quo else ' pro' if pro else ''}">{judul}</div><div class="meta{meta_cls}">{meta}</div></div>
  {f'<div class="sub">{d["subjudul"]}</div>' if d.get("subjudul") else ''}
  <div class="parties">
    <div>
      <div class="pt"><div class="k">{T["kepada"] if d.get("kepada") else "DETAIL:"}</div><div class="v">{lines([*([d["kepada"]] if d.get("kepada") else []), *d["detail_tamu"]])}</div></div>
      <div class="sep"></div>
      <div class="pt"><div class="k">{T["dari"]}</div><div class="v">{lines(d.get("dari", T["dari_v"]))}</div></div>
    </div>
    <div class="logobox"><img class="logo" src="assets/logo-hitam.png" alt="SunaRi Beach Resort Selayar"></div>
  </div>
  <table{tbl_cls}>
    <thead><tr>{head}</tr></thead>
    <tbody>{rows}{diskon_row}<tr class="tot"><td colspan="{span}">{T["total"]}</td><td class="r">{m(total)}</td></tr></tbody>
  </table>
  <div class="bottom">
    {kiri}
    <div class="right">
      {ringkas}
      <div class="hormat">{T["hormat"]}</div>
      <div class="ttd"><b>{d["penandatangan"]}</b><span>SUNARI BEACH RESORT SELAYAR</span></div>
    </div>
  </div>
  {tc}
  <div class="foot"><span>{T["thanks"].upper() if lunas else T["foot"]}</span><span>IG @SUNARIBEACHRESORTSELAYAR · WA +62 821-8903-3044</span></div>
</div></div></div></body></html>'''
    out = HERE / f"{pathlib.Path(path).stem}.html"; out.write_text(html)
    subprocess.run(["node", str(HERE / "render_invoice.js"), str(out)], check=True)
    print("total", m(total), "| dp", m(dp), "| dibayar", m(d.get("dibayar", 0)))


if __name__ == "__main__":
    main(sys.argv[1])
