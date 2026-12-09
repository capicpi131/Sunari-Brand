"""Invoice SunaRi: data JSON -> HTML A4 -> PNG (2x) + PDF.
Pakai: python3 invoice/buat_invoice.py invoice/data/<file>.json"""
import json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent

DARI = ["SunaRi Beach Resort Selayar", "Jl. Poros Benteng – Appatana KM 14",
        "Desa Patikarya, Kep. Selayar, Sulsel", "+62 821-8903-3044"]
BAYAR = ["Transfer Bank: BRI", "No. Rek: 025701011852534", "A.N. A A Gede Eka Putra", "Tunai"]


def rp(n):
    return "Rp " + f"{n:,.0f}".replace(",", ".")


CSS = """*{margin:0;padding:0;box-sizing:border-box}
@page{size:A4;margin:0}
body{background:#fff;font-family:Montserrat,sans-serif;color:#2a2a2a;-webkit-font-smoothing:antialiased}
.pg{position:relative;width:794px;height:1123px;padding:26px}
.frame{height:100%;border:1px solid #a8a8a8;padding:4px}
.in{height:100%;border:1px solid #dcdcdc;padding:34px 58px 22px;display:flex;flex-direction:column}

/* kepala */
.head{display:flex;justify-content:space-between;align-items:flex-start;height:118px}
.title{font-family:'Pinyon Script',cursive;font-size:104px;line-height:.9;color:#111;margin:-6px 0 0 -14px}
.meta{display:grid;grid-template-columns:auto 118px;column-gap:26px;row-gap:9px;margin-top:22px}
.meta .k{font-family:'Playfair Display',serif;font-style:italic;font-size:10.5px;letter-spacing:.14em;color:#8a8a8a;text-align:right;text-transform:uppercase}
.meta .v{font-size:11.5px;letter-spacing:.08em;font-weight:500;text-align:right}

/* pihak */
.parties{display:flex;justify-content:space-between;align-items:center;margin-top:44px}
.pt{display:grid;grid-template-columns:82px 1fr;font-size:11px;line-height:1.75}
.pt .k{font-weight:700;letter-spacing:.08em;font-size:9.5px;padding-top:2px}
.pt .v{color:#666}.pt .v div:first-child{color:#222;font-weight:500}
.sep{width:250px;border-top:1px solid #333;margin:16px 0 16px 0}
.logo{width:236px;margin-right:-8px}

/* tabel */
table{width:100%;border-collapse:collapse;margin-top:56px}
th{font-size:9px;letter-spacing:.14em;font-weight:700;padding:13px 4px;border-top:1.5px solid #222;border-bottom:1px solid #222;text-align:left}
td{padding:22px 4px;font-size:11px;vertical-align:top;border-bottom:1px solid #ececec}
td small{display:block;font-size:8.5px;color:#999;margin-top:5px;letter-spacing:.01em;line-height:1.6;white-space:nowrap}
.r{text-align:right}.c{text-align:center}
tr.tot td{vertical-align:middle;border-top:1.5px solid #222;border-bottom:1.5px solid #222;padding:13px 4px;font-weight:700;font-size:9.5px;letter-spacing:.12em}
tr.tot td.r{font-size:12px;letter-spacing:.01em}

/* bawah */
.bottom{display:flex;justify-content:space-between;align-items:flex-start;margin-top:52px}
.mp{padding-top:30px}
.mp h3{font-family:'Playfair Display',serif;font-style:italic;font-weight:400;font-size:18px;letter-spacing:.05em;text-transform:uppercase;margin-bottom:12px}
.mp div{font-size:9.5px;letter-spacing:.12em;line-height:2;text-transform:uppercase;color:#333}
.right{width:262px}
.row{display:flex;justify-content:flex-end;align-items:baseline;padding:4px 0;color:#555}
.row span:first-child{font-size:9px;letter-spacing:.12em;margin-right:22px}
.row span:last-child{font-size:11px;min-width:92px;text-align:right}
.row.b{border-top:1px solid #222;margin-top:6px;padding-top:11px;color:#111;font-weight:700}
.row.b span:last-child{font-size:12px}
.hormat{font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:13px;text-align:center;margin-top:26px}
.ttd{margin-top:66px;border-top:1px solid #222;padding-top:12px;text-align:center}
.ttd b{display:block;font-size:10.5px;letter-spacing:.16em}
.ttd span{display:block;font-size:8px;letter-spacing:.14em;color:#999;margin-top:7px}

/* kaki */
.foot{margin-top:auto;border-top:1px solid #e2e2e2;padding-top:10px;display:flex;justify-content:space-between;font-size:7.5px;letter-spacing:.12em;color:#9a9a9a}
"""
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Playfair+Display:ital,wght@1,400;1,600'
         '&family=Montserrat:wght@400;500;700&display=swap" rel="stylesheet">')


def main(path):
    d = json.loads(pathlib.Path(path).read_text())
    total = sum(i["harga"] * i["qty"] for i in d["items"])
    pct = d.get("dp_persen", 50); dp = round(total * pct / 100)
    meta = "".join(f'<div class="k">{k}</div><div class="v">{v}</div>' for k, v in
                   [("Kategori", d["kategori"]), ("No. Invoice", d["no"]), ("Tanggal", d["tanggal"]), ("Jatuh Tempo", d["jatuh_tempo"])])
    ket = lambda i: "<br>".join(i["ket"]) if isinstance(i.get("ket"), list) else i.get("ket", "")
    lines = lambda xs: "".join(f"<div>{x}</div>" for x in xs)
    rows = "".join(f'<tr><td>{i["nama"]}<small>{ket(i)}</small></td><td class="r">{rp(i["harga"])}</td>'
                   f'<td class="c">{i["qty"]}</td><td class="r">{rp(i["harga"] * i["qty"])}</td></tr>' for i in d["items"])
    html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="pg"><div class="frame"><div class="in">
  <div class="head"><div class="title">Invoice</div><div class="meta">{meta}</div></div>
  <div class="parties">
    <div>
      <div class="pt"><div class="k">KEPADA:</div><div class="v">{lines([d["kepada"], *d["detail_tamu"]])}</div></div>
      <div class="sep"></div>
      <div class="pt"><div class="k">DARI:</div><div class="v">{lines(DARI)}</div></div>
    </div>
    <img class="logo" src="assets/logo-hitam.png" alt="SunaRi Beach Resort Selayar">
  </div>
  <table>
    <thead><tr><th style="width:50%">DESKRIPSI</th><th class="r">HARGA SATUAN</th><th class="c" style="width:12%">QTY</th><th class="r">TOTAL</th></tr></thead>
    <tbody>{rows}<tr class="tot"><td colspan="3">TOTAL</td><td class="r">{rp(total)}</td></tr></tbody>
  </table>
  <div class="bottom">
    <div class="mp"><h3>Metode Pembayaran</h3>{lines(BAYAR)}</div>
    <div class="right">
      <div class="row"><span>TOTAL TAGIHAN</span><span>{rp(total)}</span></div>
      <div class="row"><span>DP {pct}%</span><span>– {rp(dp)}</span></div>
      <div class="row b"><span>SISA (SAAT CHECK-IN)</span><span>{rp(total - dp)}</span></div>
      <div class="hormat">Hormat kami,</div>
      <div class="ttd"><b>{d["penandatangan"]}</b><span>SUNARI BEACH RESORT SELAYAR</span></div>
    </div>
  </div>
  <div class="foot"><span>PEMBAYARAN DIANGGAP LUNAS SETELAH DANA DITERIMA</span><span>IG @SUNARIBEACHRESORTSELAYAR · WA +62 821-8903-3044</span></div>
</div></div></div></body></html>'''
    out = HERE / f"{pathlib.Path(path).stem}.html"; out.write_text(html)
    subprocess.run(["node", str(HERE / "render_invoice.js"), str(out)], check=True)
    print("total", rp(total), "| dp", rp(dp), "| sisa", rp(total - dp))


if __name__ == "__main__":
    main(sys.argv[1])
