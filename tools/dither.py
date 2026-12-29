#!/usr/bin/env python3
"""Turn a photo into a dithered, purple-ink picture like me-ink.png.
Usage: python dither.py photo.jpg out.png [width=480] [contrast=1.5]
Needs: pip install pillow"""
import sys
from PIL import Image, ImageOps, ImageEnhance
src, out = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 480
c = float(sys.argv[4]) if len(sys.argv) > 4 else 1.5
im = ImageOps.exif_transpose(Image.open(src)).convert("L")
im = ImageOps.autocontrast(im, cutoff=2)
im = ImageEnhance.Contrast(im).enhance(c)
im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
bw = im.convert("1", dither=Image.FLOYDSTEINBERG)          # 1-bit Floyd-Steinberg
ink = (91, 43, 209, 255)                                    # purple ink
paper = (243, 236, 217, 255)                                # site cream
res = Image.new("RGBA", bw.size, paper)
res.paste(Image.new("RGBA", bw.size, ink), mask=ImageOps.invert(bw.convert("L")))
res.save(out)
print("saved", out, res.size)
