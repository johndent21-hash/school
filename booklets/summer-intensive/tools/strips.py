"""Header strips for the Worked Solutions: the part of each week banner that shows in the 190 mm x 9 mm running
header (the banner is cropped to fit, as CSS object-fit: cover does). Embedding the strip instead of the whole
banner keeps the PDF small. JPEG quality 70, 1200 px wide.

  python3 tools/strips.py        (after tools/julia.py)
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'assets')
BOX_W, BOX_H = 190.0, 9.0          # mm, the running header (lib/theme.css .hdr)

for n in range(1, 7):
    im = Image.open(os.path.join(ASSETS, f'week{n}-banner.jpg')).convert('RGB')
    w, h = im.size
    keep = round(w * BOX_H / BOX_W)                 # rows visible when the width fills the box
    top = (h - keep) // 2
    strip = im.crop((0, top, w, top + keep))
    out = os.path.join(ASSETS, f'week{n}-strip.jpg')
    strip.save(out, 'JPEG', quality=70, optimize=True, progressive=False)
    print(out, strip.size, os.path.getsize(out) // 1024, 'KB')
