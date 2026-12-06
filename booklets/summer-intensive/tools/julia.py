"""Julia-set artwork for the Summer Intensive booklets (Julia series).

  python3 tools/julia.py            all images
  python3 tools/julia.py sheet      a contact sheet of every banner, for checking

Each week has its own Julia set (pick c, repeat z -> z^2 + c) and its own palette. Writes JPEG (quality 70,
at most 1200 px) into assets/: week<N>-banner.jpg, cover.jpg, help-cover.jpg, solutions-cover.jpg.
Needs Python 3 with numpy and Pillow.
"""
import numpy as np
from PIL import Image
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets')


def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# Each week: the Julia set (c), the view (centre, width), and the palette.
#   field: the pale colour far from the set; cycle: colours the swirl bands cycle through; inside: the set itself.
WEEKS = {
    1: dict(name='Lagoon', c=complex(-0.8, 0.156), centre=(0.0, 0.0), span=3.0,
            field='#eef9f8', cycle=['#7fd8d0', '#1fb5ad', '#0e7c86', '#0b4f6c', '#f2c14e'], inside='#062c3a'),
    2: dict(name='Ember', c=complex(-0.7269, 0.1889), centre=(0.0, 0.0), span=3.0,
            field='#fff4ec', cycle=['#ffb48a', '#ff7b54', '#e8430c', '#b3135c', '#ffd166'], inside='#3d0a2a'),
    3: dict(name='Nebula', c=complex(-0.4, 0.6), centre=(0.25, -0.1), span=1.6,
            field='#f4f1ff', cycle=['#b9a7ff', '#8b6cff', '#5b3fd1', '#2e1f8f', '#ff9ad5'], inside='#160f40'),
    4: dict(name='Rainforest', c=complex(-0.75, 0.11), centre=(0.0, 0.0), span=2.6,
            field='#f1faee', cycle=['#a7e08f', '#5cbf4a', '#2b8a3e', '#155d27', '#f9dc5c'], inside='#0b2e14'),
    5: dict(name='Reef', c=complex(-0.835, -0.2321), centre=(0.0, 0.0), span=3.0,
            field='#eef5ff', cycle=['#8ec5ff', '#3d8bfd', '#1c5ec8', '#0b3a8a', '#ff8a5b'], inside='#061a40'),
    6: dict(name='Aurora', c=complex(-0.70176, -0.3842), centre=(0.0, 0.0), span=2.9,
            field='#fff0f5', cycle=['#ff9cc2', '#f0508e', '#c2255c', '#7b1450', '#ffc94d'], inside='#33081f'),
}


# The covers use one palette that runs through all six weeks' colours.
RAINBOW = dict(field='#f7f9ff', cycle=['#1fb5ad', '#3d8bfd', '#8b6cff', '#f0508e', '#ff7b54', '#f2c14e', '#5cbf4a'],
               inside='#14123a')
COVERS = {   # file: (Julia set, view, size in px, fade to white at the bottom)
    'cover':           dict(RAINBOW, c=complex(-0.7269, 0.1889), centre=(0.0, 0.0), span=2.7, size=(1200, 860), fade=0.30, curve=0.6),
    'help-cover':      dict(RAINBOW, c=complex(-0.8, 0.156), centre=(0.0, 0.0), span=3.3, size=(1200, 760), fade=0.22),
    'solutions-cover': dict(RAINBOW, c=complex(-0.8, 0.156), centre=(-0.28, 0.1), span=1.1, size=(1200, 760), fade=0.30),
}


def escape(w, h, c, cx, cy, span, it):
    """Smooth escape count for each pixel of the view; -1 where the orbit never escapes (inside)."""
    x = np.linspace(cx - span / 2, cx + span / 2, w)
    y = np.linspace(cy + span * h / w / 2, cy - span * h / w / 2, h)
    z = (x[None, :] + 1j * y[:, None]).ravel()
    n = np.full(z.size, -1.0)
    idx = np.arange(z.size)
    for i in range(it):
        z = z * z + c
        esc = (z.real * z.real + z.imag * z.imag) > 256.0
        if esc.any():
            n[idx[esc]] = i + 1 - np.log2(np.log(np.abs(z[esc])))
            keep = ~esc; z, idx = z[keep], idx[keep]
        if idx.size == 0:
            break
    return n.reshape(h, w)


def colour(n, wk, period=9.0, ramp=(1.5, 9.0)):
    """Pale field far from the set, swirl bands cycling through the palette closer in, solid colour inside."""
    field = np.array(hexrgb(wk['field']), float)
    cyc = np.array([hexrgb(h) for h in wk['cycle']], float)
    inside = np.array(hexrgb(wk['inside']), float)
    t = np.where(n < 0, 0.0, n)
    u = (np.log1p(t) * period / np.log1p(period)) % len(cyc)       # position round the colour cycle
    i0 = np.floor(u).astype(int) % len(cyc); i1 = (i0 + 1) % len(cyc); f = (u - np.floor(u))[..., None]
    f = f * f * (3 - 2 * f)                                          # smooth step between neighbouring colours
    band = cyc[i0] * (1 - f) + cyc[i1] * f
    a = np.clip((t - ramp[0]) / (ramp[1] - ramp[0]), 0, 1)[..., None] ** 0.8   # how far in from the field
    img = field * (1 - a) + band * a
    img[n < 0] = inside
    return img


def render(wk, w, h, it=400, zoom=1.0, ss=2):
    """Render at ss times the size and average down: smoother filaments, and a much smaller JPEG."""
    n = escape(w * ss, h * ss, wk['c'], wk['centre'][0], wk['centre'][1], wk['span'] / zoom, it)
    img = colour(n, wk)
    return img.reshape(h, ss, w, ss, 3).mean(axis=(1, 3))


def save(arr, path, fade_bottom=0.0, fade_top=0.0, curve=1.0):
    img = arr.copy()
    h = img.shape[0]
    if fade_bottom > 0:   # baked into the picture (no CSS gradients in the PDF); curve < 1 fades faster at first
        rows = np.clip((np.arange(h) - h * (1 - fade_bottom)) / (h * fade_bottom), 0, 1)[:, None, None] ** curve
        img = img * (1 - rows) + 255 * rows
    if fade_top > 0:
        rows = np.clip((h * fade_top - np.arange(h)) / (h * fade_top), 0, 1)[:, None, None]
        img = img * (1 - rows) + 255 * rows
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(path, 'JPEG', quality=70, optimize=True, progressive=True)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1:] == ['covers']:
        for name, cv in COVERS.items():
            w, h = cv['size']
            save(render(cv, w, h, it=500), os.path.join(OUT, name + '.jpg'), fade_bottom=cv['fade'], curve=cv.get('curve', 1.0))
        print('covers written')
    elif sys.argv[1:] == ['sheet']:
        rows = [render(WEEKS[k], 1200, 200, it=500) for k in WEEKS]
        gap = np.full((8, 1200, 3), 255.0)
        sheet = np.concatenate(sum([[r, gap] for r in rows], [])[:-1], axis=0)
        save(sheet, os.path.join(OUT, '_sheet.jpg'))
        print('wrote _sheet.jpg')
    else:
        for k, wk in WEEKS.items():
            save(render(wk, 1200, 200, it=500), os.path.join(OUT, f'week{k}-banner.jpg'))
        for name, cv in COVERS.items():
            w, h = cv['size']
            save(render(cv, w, h, it=500), os.path.join(OUT, name + '.jpg'), fade_bottom=cv['fade'], curve=cv.get('curve', 1.0))
        print('banners and covers written')
