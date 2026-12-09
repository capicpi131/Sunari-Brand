"""Perkecil render 2x ke Full HD 1080x1920 (Lanczos) + penajaman ringan. Run setelah render_private_trip_selayar.js."""
import pathlib
from PIL import Image, ImageFilter
D = pathlib.Path(__file__).parent / "private-trip-nane"
im = Image.open(D / "story-selayar-poster@2x.png").convert("RGB")
fhd = im.resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.6, percent=35, threshold=1))
fhd.save(D / "story-selayar-poster.png", optimize=True)
fhd.save(D / "story-selayar-poster.jpg", quality=98, subsampling=0)
(D / "story-selayar-poster@2x.png").unlink()  # master 2x hanya perantara (foto di dalamnya hasil perbesaran)
print(im.size, "->", fhd.size)
