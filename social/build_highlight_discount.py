"""Cover highlight 'Discount' dengan logo asli SunaRi (1080x1920).
Run: python3 social/build_highlight_discount.py && node social/render_highlight_discount.js"""
import pathlib
HERE = pathlib.Path(__file__).parent
D = "#A67C64"
html = f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{background:#ddd6cc}}
#hl{{width:1080px;height:1920px;background:#FBF4EC;display:flex;align-items:center;justify-content:center}}
.ring{{width:860px;height:860px;border:7px solid {D};border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:46px}}
img{{width:560px;margin-left:-6px}}
.t{{font-family:'Playfair Display',serif;font-size:64px;letter-spacing:14px;padding-left:14px;color:{D}}}
.l{{width:90px;height:4px;background:{D};border-radius:2px;margin-top:-6px}}
</style></head><body><div id="hl"><div class="ring"><img src="../assets/logo-sunari-driftwood.png"><div class="l"></div><div class="t">DISCOUNT</div></div></div></body></html>'''
(HERE / "highlight_discount.html").write_text(html)
