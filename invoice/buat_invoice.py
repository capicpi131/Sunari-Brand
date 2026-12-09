"""Invoice SunaRi: data JSON -> HTML A4 -> PNG (2x) + PDF.
Pakai: python3 invoice/buat_invoice.py invoice/data/<file>.json"""
import json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent

DARI = ["SunaRi Beach Resort Selayar", "Jl. Poros Benteng – Appatana KM 14",
        "Desa Patikarya, Kep. Selayar, Sulsel", "+62 821-8903-3044"]
BAYAR = [("TRANSFER BANK", "BRI"), ("NO. REK", "025701011852534"), ("A.N.", "A A GEDE EKA PUTRA"), ("", "TUNAI")]


def rp(n):
    return "Rp " + f"{n:,.0f}".replace(",", ".")


CSS = """*{margin:0;padding:0;box-sizing:border-box}
@page{size:A4;margin:0}
body{background:#fff;font-family:Montserrat,sans-serif;color:#222}
.pg{position:relative;width:794px;height:1123px;background:#fff;padding:22px}
.frame{position:absolute;inset:22px;border:1px solid #9a9a9a}
.frame:after{content:"";position:absolute;inset:4px;border:1px solid #d6d6d6}
.in{position:absolute;inset:22px;padding:0 44px}
.title{position:absolute;left:36px;top:18px;font-family:'Pinyon Script',cursive;font-size:118px;line-height:1;color:#111}
.meta{position:absolute;right:44px;top:62px;display:grid;grid-template-columns:auto auto;column-gap:30px;row-gap:9px;align-items:baseline}
.meta .k{font-family:'Playfair Display',serif;font-style:italic;font-size:11px;letter-spacing:.12em;color:#888;text-align:right;text-transform:uppercase}
.meta .v{font-size:12.5px;letter-spacing:.08em;color:#222;text-align:right;font-weight:500}
.logo{position:absolute;right:30px;top:198px;width:250px}
.pt{position:absolute;left:78px;font-size:11.5px;display:grid;grid-template-columns:86px 1fr}
.pt .k{font-weight:700;letter-spacing:.06em;font-size:10.5px;padding-top:1px}
.pt .v div{line-height:1.6;color:#555}.pt .v div:first-child{color:#222;font-weight:500}
.sep{position:absolute;left:100px;width:250px;top:280px;border-top:1px solid #333}
table{position:absolute;left:66px;right:66px;top:418px;width:calc(100% - 132px);border-collapse:collapse}
th{font-size:9.5px;letter-spacing:.12em;font-weight:700;padding:14px 6px;border-top:1.5px solid #222;border-bottom:1px solid #222;text-align:left}
td{padding:24px 6px 18px;font-size:11.5px;vertical-align:top}
td small{display:block;font-size:8.5px;color:#999;margin-top:4px}
.r{text-align:right}.c{text-align:center}
tr.tot td{border-top:1.5px solid #222;border-bottom:1.5px solid #222;padding:14px 6px;font-weight:700;font-size:10.5px;letter-spacing:.06em}
tr.tot td.r{font-size:12px;letter-spacing:0}
.sum{position:absolute;right:72px;width:280px;font-size:11px}
.sum .row{display:flex;justify-content:space-between;padding:4px 0;letter-spacing:.06em;color:#555}
.sum .row span:first-child{font-size:9.5px;flex:1;text-align:right;padding-right:22px}
.sum .row.b{border-top:1px solid #222;margin-top:6px;padding-top:12px;color:#111;font-weight:700}
.mp{position:absolute;left:78px}
.mp h3{font-family:'Playfair Display',serif;font-style:italic;font-weight:400;font-size:19px;letter-spacing:.04em;margin-bottom:14px;text-transform:uppercase}
.mp div{font-size:10px;letter-spacing:.1em;line-height:1.9;color:#333}.mp div span{color:#888}
.hormat{position:absolute;right:136px;font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:13px}
.ttd{position:absolute;right:72px;width:206px;text-align:center;border-top:1px solid #222;padding-top:12px}
.ttd b{display:block;font-size:11px;letter-spacing:.12em}.ttd span{display:block;font-size:8.5px;letter-spacing:.12em;color:#999;margin-top:8px}
.foot{position:absolute;left:78px;right:72px;top:1033px;border-top:1px solid #ddd;padding-top:9px;display:flex;justify-content:space-between;font-size:7.5px;letter-spacing:.1em;color:#999}
"""
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Playfair+Display:ital,wght@1,400;1,600'
         '&family=Montserrat:wght@400;500;700&display=swap" rel="stylesheet">')


def main(path):
    d = json.loads(pathlib.Path(path).read_text())
    total = sum(i["harga"] * i["qty"] for i in d["items"])
    dp = round(total * d.get("dp_persen", 50) / 100)
    rows = "".join(f'<tr><td>{i["nama"]}<small>{i.get("ket","")}</small></td><td class="r">{rp(i["harga"])}</td>'
                   f'<td class="c">{i["qty"]}</td><td class="r">{rp(i["harga"]*i["qty"])}</td></tr>' for i in d["items"])
    meta = "".join(f'<div class="k">{k}</div><div class="v">{v}</div>' for k, v in
                   [("Kategori", d["kategori"]), ("No. Invoice", d["no"]), ("Tanggal", d["tanggal"]), ("Jatuh Tempo", d["jatuh_tempo"])])
    kepada = "".join(f"<div>{x}</div>" for x in [d["kepada"], *d["detail_tamu"]])
    dari = "".join(f"<div>{x}</div>" for x in DARI)
    bayar = "".join(f'<div>{k}{": " if k else ""}<span>{v}</span></div>' if k in ("NO. REK",) else f'<div>{k}{": " if k else ""}{v}</div>' for k, v in BAYAR)
    sum_top = 418 + 46 + 66 * len(d["items"]) + 46 + 32
    html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="pg"><div class="frame"></div>
<div class="title">Invoice</div>
<div class="meta">{meta}</div>
<img class="logo" src="assets/logo-hitam.png" alt="SunaRi Beach Resort Selayar">
<div class="pt" style="top:198px"><div class="k">KEPADA:</div><div class="v">{kepada}</div></div>
<div class="sep"></div>
<div class="pt" style="top:300px"><div class="k">DARI:</div><div class="v">{dari}</div></div>
<table><thead><tr><th style="width:52%">DESKRIPSI</th><th class="r">HARGA SATUAN</th><th class="c">QTY</th><th class="r">TOTAL</th></tr></thead>
<tbody>{rows}<tr class="tot"><td colspan="3">TOTAL</td><td class="r">{rp(total)}</td></tr></tbody></table>
<div class="sum" style="top:{sum_top}px"><div class="row"><span>TOTAL TAGIHAN</span><span>{rp(total)}</span></div>
<div class="row"><span>DP {d.get("dp_persen",50)}%</span><span>– {rp(dp)}</span></div>
<div class="row b"><span>SISA (SAAT CHECK-IN)</span><span>{rp(total-dp)}</span></div></div>
<div class="mp" style="top:{sum_top+24}px"><h3>Metode Pembayaran</h3>{bayar}</div>
<div class="hormat" style="top:{sum_top+100}px">Hormat kami,</div>
<div class="ttd" style="top:{sum_top+176}px"><b>{d["penandatangan"]}</b><span>SUNARI BEACH RESORT SELAYAR</span></div>
<div class="foot"><span>PEMBAYARAN DIANGGAP LUNAS SETELAH DANA DITERIMA</span><span>IG @SUNARIBEACHRESORTSELAYAR · WA +62 821-8903-3044</span></div>
</div></body></html>'''
    stem = pathlib.Path(path).stem
    out = HERE / f"{stem}.html"; out.write_text(html)
    subprocess.run(["node", str(HERE / "render_invoice.js"), str(out)], check=True)
    print("total", rp(total), "dp", rp(dp), "sisa", rp(total - dp))


if __name__ == "__main__":
    main(sys.argv[1])
