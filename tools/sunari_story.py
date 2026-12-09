"""SunaRi story builder: grading jernih/asli -> HTML 1080x1920 -> render Chromium 2x -> ekspor HD (PNG + JPG q98 4:4:4 sRGB).
Pakai: python3 tools/sunari_story.py stories/<file>.json"""
import json, math, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageCms, ImageEnhance, ImageFilter, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent


def crop_ratio(im, cx=0.5, ratio=(9, 16)):
    W, H = im.size; rw, rh = ratio; tw = int(H * rw / rh)
    if tw < W:                                                           # potong rasio, tanpa memperbesar
        x0 = int(min(max(cx*W - tw/2, 0), W - tw)); return im.crop((x0, 0, x0 + tw, H))
    th = int(W * rh / rw); y0 = (H - th)//2; return im.crop((0, y0, W, y0 + th))


def grade_jernih(path, rot=0.0, cx=0.5, warm=0.4, ratio=(9, 16)):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if rot:                                                              # luruskan cakrawala, potong tepi kosong
        W, H = im.size; t = math.radians(abs(rot)); s = 1 / (math.cos(t) + max(W/H, H/W) * math.sin(t))
        im = im.rotate(rot, resample=Image.BICUBIC); w, h = int(W*s), int(H*s)
        im = im.crop(((W-w)//2, (H-h)//2, (W-w)//2 + w, (H-h)//2 + h))
    im = crop_ratio(im, cx, ratio)
    a = np.asarray(im, float) / 255
    a = a * (1 + warm*np.array([0.02, 0.0, -0.03]))                      # hangat SunaRi, ringan
    lo, hi = np.percentile(a.mean(2), [0.5, 99.7]); a = np.clip((a - lo) / (hi - lo), 0, 1)
    out = ImageEnhance.Color(Image.fromarray((a*255).astype(np.uint8))).enhance(1.06)
    out = out.filter(ImageFilter.UnsharpMask(radius=40, percent=18, threshold=0))    # clarity
    return out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=3))  # detail tajam


def crop_asli(path, cx=0.5, ratio=(9, 16)):
    return crop_ratio(ImageOps.exif_transpose(Image.open(path)).convert("RGB"), cx, ratio)


CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;color:#FBF4EC;margin-bottom:20px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vt{position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(180deg,rgba(40,18,4,.45),rgba(40,18,4,0))}
.vb{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,rgba(40,18,4,.55),rgba(40,18,4,0))}
.sh{text-shadow:0 2px 14px rgba(40,18,4,.75),0 0 3px rgba(40,18,4,.35)}
.top{position:absolute;left:0;right:0;top:58px;text-align:center;font-size:28px;letter-spacing:.22em;font-weight:400}.top b{font-weight:700}
.rg{position:absolute;left:0;right:0;height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(40,18,4,.42),rgba(40,18,4,0))}
.ref{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap}
.rk{font-weight:600;font-size:22px;letter-spacing:.5em;text-transform:uppercase;margin-bottom:14px}
.rh{font-family:'Playfair Display',serif;font-size:66px;line-height:1.05}.rh b{font-weight:600}.rh i{font-weight:400;color:#FFE2B8}
.rs{text-align:right;font-weight:400;font-size:28px;margin-top:10px;letter-spacing:.02em}
.ft{position:absolute;left:0;right:0;top:1822px;text-align:center;font-size:26px;font-weight:300;letter-spacing:.04em}.ft b{font-weight:600}
.ft i{font-style:normal;display:inline-block;width:6px;height:6px;border-radius:50%;background:#FDB15D;margin:0 16px 5px}
"""
CSS_TIPIS = (".rg{height:400px;background:radial-gradient(ellipse 66% 46% at 50% 50%,rgba(30,13,3,.5),rgba(30,13,3,0))}"
             ".vt{height:240px;background:linear-gradient(180deg,rgba(30,13,3,.32),rgba(30,13,3,0))}"
             ".vb{height:300px;background:linear-gradient(0deg,rgba(30,13,3,.5),rgba(30,13,3,0))}\n"
             ".rg.soft{height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(30,13,3,.45),rgba(30,13,3,0))}")
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400'
         '&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet">')


def main(cfg_path):
    cfg = json.loads(pathlib.Path(cfg_path).read_text())
    nama = cfg["nama"]; out = ROOT / "hasil" / nama; (out / "graded").mkdir(parents=True, exist_ok=True)
    html = ['<!doctype html><html lang="id"><head><meta charset="utf-8">' + FONTS + '<style>' + CSS + CSS_TIPIS + '</style></head><body>']
    for n, s in enumerate(cfg["slides"], 1):
        sid = f"s{n}"; g = out / "graded" / f"{sid}.png"; cx = s.get("cx", 0.5)
        (crop_asli(ROOT / s["foto"], cx) if cfg.get("grade") == "asli" else grade_jernih(ROOT / s["foto"], cx=cx, warm=.4)).save(g)
        top = s["top"]; label = s.get("label", cfg["label"])
        waktu = f'{s["tanggal"]} · {s["jam"]}' if s.get("tanggal") else s["jam"]
        html.append(f'''<div class="s" id="{sid}"><img class="bg" src="graded/{sid}.png" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg{' soft' if s.get('soft') else ''}" style="top:{top-115}px"></div>
<div class="top sh">{label}</div>
<div class="ref sh" style="top:{top}px"><div class="rk">{s["kicker"]}</div><div class="rh"><b>{s["tebal"]}</b> <i>{s["miring"]}</i></div><div class="rs">{s["kecil"]}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{waktu} WITA</div></div>''')
        print("graded", sid, len(s["tebal"]) + len(s["miring"]) + 1, "karakter judul")
    html.append('</body></html>'); (out / "story.html").write_text("\n".join(html))
    subprocess.run(["node", str(ROOT / "tools" / "render.js"), str(out)], check=True)
    icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    for f in sorted(out.glob("*@2x.png")):
        n = f.name.replace("@2x.png", "")
        im = Image.open(f).convert("RGB").resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
        im.save(out / f"{nama}-{n}.png", icc_profile=icc, optimize=True)
        im.save(out / f"{nama}-{n}.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True)
        f.unlink(); print("ekspor", n, im.size)


if __name__ == "__main__":
    main(sys.argv[1])
