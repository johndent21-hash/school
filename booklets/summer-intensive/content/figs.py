"""Small SVG diagrams for blocks I and J, drawn from the same numbers as the questions.

Diagrams are drawn to scale from their numbers wherever possible. `Fig.side(..., value=)` and
`Fig.angle(..., value=)` record the length or angle a label claims; render() then checks the drawing against every
claim (sides in one common ratio, angles within half a degree) and raises if a label does not match the picture.
A diagram that cannot be drawn to scale passes nts=True and prints "Not to scale".

Units: the SVG viewBox is in tenths of a millimetre, so text keeps the same printed size in every diagram.
"""
import math, re

U = 10                        # viewBox units per mm
INK, SOFT = '#1f2430', '#6b7280'
LETTER = set('abcdefghijklmnopqrstuvwxyzαβθφ')


def _fmt(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


UNIT_WORDS = {'mm', 'cm', 'm', 'km', 'mm²', 'cm²', 'm²', 'km²', 'g', 'kg', 's', 'h', 'ha'}


def _tspans(s, size=None):
    """Pronumerals (lower-case letters, Greek) in KaTeX's maths italic; numbers, units and vertex names upright."""
    runs = []
    for tok in re.split(r'(\s+)', s):
        if not tok:
            continue
        if tok.isspace() or tok in UNIT_WORDS:
            runs += [(c, False) for c in tok]
        else:
            runs += [(c, c in LETTER) for c in tok]
    out = []
    for c, it in runs:
        if out and out[-1][1] == it:
            out[-1][0] += c
        else:
            out.append([c, it])
    res = ''
    for txt, ital in out:
        txt = txt.replace(' ', '\u00a0')
        fam = 'KaTeX_Math' if ital else 'KaTeX_Main'
        sty = ' font-style="italic"' if ital else ''
        res += f'<tspan font-family="{fam}"{sty}>{txt}</tspan>'
    return res


class Fig:
    def __init__(self, wmm, hmm, pad=4.5, nts=False):
        self.wmm, self.hmm, self.pad, self.nts = wmm, hmm, pad, nts
        self.ops, self.claims_len, self.claims_ang = [], [], []
        self.extent = []

    # ---- things drawn in the figure's own (maths) coordinates
    def seg(self, P, Q, w=0.45, dash=False, col=INK, ext=0.0):
        """A segment; ext extends it beyond both ends (for lines), in maths units."""
        if ext:
            d = math.dist(P, Q); ux, uy = (Q[0] - P[0]) / d, (Q[1] - P[1]) / d
            P = (P[0] - ux * ext, P[1] - uy * ext); Q = (Q[0] + ux * ext, Q[1] + uy * ext)
        self.ops.append(('seg', P, Q, w, dash, col)); self.extent += [P, Q]; return self

    def poly(self, pts, w=0.45, fill='none'):
        self.ops.append(('poly', list(pts), w, fill)); self.extent += list(pts); return self

    def dot(self, P, r=0.7):
        self.ops.append(('dot', P, r)); self.extent.append(P); return self

    def text(self, P, s, dx=0.0, dy=0.0, size=3.0, anchor='middle', col=INK):
        """Text at P, shifted dx, dy millimetres on the page (dy up)."""
        self.ops.append(('text', P, s, dx, dy, size, anchor, col)); self.extent.append(P); return self

    def vertex(self, P, name, toward, d=2.6):
        """A vertex name just outside the shape, away from the point `toward` (e.g. the centroid)."""
        self.ops.append(('vertex', P, name, toward, d)); self.extent.append(P); return self

    def side(self, P, Q, label, inside, value=None, d=2.4, size=3.0, at=0.5):
        """Label the side PQ (at its midpoint, or the fraction `at` of the way from P), on the side away from `inside`."""
        if value is not None:
            self.claims_len.append((math.dist(P, Q), value, label))
        self.ops.append(('side', P, Q, label, inside, d, size, at)); return self

    def angle(self, V, A, B, label=None, value=None, r=3.6, right=False, lab_r=None, arcs=1):
        """Mark the angle AVB (the one under 180 degrees): an arc, or a square for a right angle."""
        if value is not None or right:
            a = _deg(V, A, B)
            self.claims_ang.append((a, 90 if right else value, label or 'right angle'))
        self.ops.append(('angle', V, A, B, label, r, right, lab_r, arcs)); return self

    def ticks(self, P, Q, n=1, at=0.5):
        self.ops.append(('ticks', P, Q, n, at)); return self

    def arrows(self, P, Q, n=1, at=0.5):
        self.ops.append(('arrows', P, Q, n, at)); return self

    # ---- drawing
    def render(self):
        """Fit the drawing to the box, allowing for its labels: shrink until every label is inside, then centre."""
        self._check()
        xs = [p[0] for p in self.extent]; ys = [p[1] for p in self.extent]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        bw, bh = max(x1 - x0, 1e-9), max(y1 - y0, 1e-9)
        foot = 3.2 if self.nts else 0
        W, H = self.wmm - 1.0, self.hmm - foot - 1.0          # 0.5 mm clear at each edge
        s = min((self.wmm - 2 * self.pad) / bw, (self.hmm - 2 * self.pad - foot) / bh)
        for _ in range(8):
            ox = (self.wmm - s * bw) / 2 - s * x0
            oy = (self.hmm - foot - s * bh) / 2 + s * y1
            body, (a0, a1, b0, b1) = self._draw(s, ox, oy)
            if a1 - a0 <= W + 1e-6 and b1 - b0 <= H + 1e-6:
                break
            s *= 0.97 * min(1, W / (a1 - a0), H / (b1 - b0))
        dx = (self.wmm - (a1 + a0)) / 2
        dy = (self.hmm - foot - (b1 + b0)) / 2
        body, _ = self._draw(s, ox + dx, oy + dy)
        self.scale = s
        if self.nts:
            body.append(_text_svg(self.wmm - 0.6, self.hmm - 0.9, 'Not to scale', 2.2, 'end', SOFT, plain=True))
        return (f'<svg viewBox="0 0 {_fmt(self.wmm * U)} {_fmt(self.hmm * U)}" xmlns="http://www.w3.org/2000/svg" '
                f'role="img">{"".join(body)}</svg>')

    def _draw(self, s, ox, oy):
        """The SVG elements at scale s and offset (ox, oy), and the bounding box of everything drawn (page mm)."""
        box = [1e9, -1e9, 1e9, -1e9]

        def grow(a0, a1, b0, b1):
            box[0] = min(box[0], a0); box[1] = max(box[1], a1); box[2] = min(box[2], b0); box[3] = max(box[3], b1)

        def _text(x, y, txt, size, anchor, col, plain=False):
            w = 0.5 * size * len(txt)
            left = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
            grow(left, left + w, y - 0.42 * size, y + 0.42 * size)
            return _text_svg(x, y, txt, size, anchor, col, plain)

        def T(P):                                  # maths -> page mm (y down)
            return (ox + s * P[0], oy - s * P[1])

        def u(v):
            return _fmt(v * U)

        body = []
        for op in self.ops:
            k = op[0]
            if k == 'seg':
                _, P, Q, w, dash, col = op; a, b = T(P), T(Q)
                da = ' stroke-dasharray="12 9"' if dash else ''
                body.append(f'<line x1="{u(a[0])}" y1="{u(a[1])}" x2="{u(b[0])}" y2="{u(b[1])}" stroke="{col}" '
                            f'stroke-width="{u(w)}" stroke-linecap="round"{da}/>')
            elif k == 'poly':
                _, pts, w, fill = op
                pp = ' '.join(f'{u(T(p)[0])},{u(T(p)[1])}' for p in pts)
                body.append(f'<polygon points="{pp}" fill="{fill}" stroke="{INK}" stroke-width="{u(w)}" stroke-linejoin="round"/>')
            elif k == 'dot':
                _, P, r = op; a = T(P)
                body.append(f'<circle cx="{u(a[0])}" cy="{u(a[1])}" r="{u(r)}" fill="{INK}"/>')
            elif k == 'text':
                _, P, txt, dx, dy, size, anchor, col = op; a = T(P)
                body.append(_text(a[0] + dx, a[1] - dy, txt, size, anchor, col))
            elif k == 'vertex':
                _, P, name, toward, d = op; a, c = T(P), T(toward)
                vx, vy = a[0] - c[0], a[1] - c[1]; n = math.hypot(vx, vy) or 1
                body.append(_text(a[0] + vx / n * d, a[1] + vy / n * d, name, 3.0, 'middle', INK))
            elif k == 'side':
                _, P, Q, label, inside, d, size, at = op
                a, b, c = T(P), T(Q), T(inside)
                mx, my = a[0] + at * (b[0] - a[0]), a[1] + at * (b[1] - a[1])
                nx, ny = -(b[1] - a[1]), b[0] - a[0]; n = math.hypot(nx, ny)
                nx, ny = nx / n, ny / n
                if (c[0] - mx) * nx + (c[1] - my) * ny > 0:
                    nx, ny = -nx, -ny
                w = 0.52 * size * len(label)              # rough text box, to keep it clear of the line
                push = d + abs(nx) * w / 2 + abs(ny) * size * 0.35
                body.append(_text(mx + nx * push, my + ny * push, label, size, 'middle', INK))
            elif k == 'angle':
                _, V, A, B, label, r, right, lab_r, arcs = op
                v, a, b = T(V), T(A), T(B)
                u1 = _unit(v, a); u2 = _unit(v, b)
                if right:
                    q = 2.2
                    p1 = (v[0] + u1[0] * q, v[1] + u1[1] * q); p3 = (v[0] + u2[0] * q, v[1] + u2[1] * q)
                    p2 = (p1[0] + u2[0] * q, p1[1] + u2[1] * q)
                    body.append(f'<polyline points="{u(p1[0])},{u(p1[1])} {u(p2[0])},{u(p2[1])} {u(p3[0])},{u(p3[1])}" '
                                f'fill="none" stroke="{INK}" stroke-width="{u(0.3)}"/>')
                else:
                    cross = u1[0] * u2[1] - u1[1] * u2[0]
                    sweep = 1 if cross > 0 else 0
                    for j in range(arcs):
                        rr = r + 0.8 * j
                        s1 = (v[0] + u1[0] * rr, v[1] + u1[1] * rr); s2 = (v[0] + u2[0] * rr, v[1] + u2[1] * rr)
                        body.append(f'<path d="M{u(s1[0])} {u(s1[1])} A{u(rr)} {u(rr)} 0 0 {sweep} {u(s2[0])} {u(s2[1])}" '
                                    f'fill="none" stroke="{INK}" stroke-width="{u(0.3)}"/>')
                if label:
                    bx, by = u1[0] + u2[0], u1[1] + u2[1]; n = math.hypot(bx, by) or 1
                    bx, by = bx / n, by / n
                    half = math.acos(max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1]))) / 2
                    lr = lab_r or _label_dist(label, 3.0, half, (bx, by), (u1, u2), r)
                    body.append(_text(v[0] + bx * lr, v[1] + by * lr, label, 3.0, 'middle', INK))
            elif k == 'ticks':
                _, P, Q, n_, at = op; a, b = T(P), T(Q)
                ux_, uy_ = _unit(a, b); nx, ny = -uy_, ux_
                mx, my = a[0] + (b[0] - a[0]) * at, a[1] + (b[1] - a[1]) * at
                for j in range(n_):
                    off = (j - (n_ - 1) / 2) * 0.9
                    cx, cy = mx + ux_ * off, my + uy_ * off
                    body.append(f'<line x1="{u(cx - nx * 1.3)}" y1="{u(cy - ny * 1.3)}" x2="{u(cx + nx * 1.3)}" '
                                f'y2="{u(cy + ny * 1.3)}" stroke="{INK}" stroke-width="{u(0.3)}"/>')
            elif k == 'arrows':
                _, P, Q, n_, at = op; a, b = T(P), T(Q)
                ux_, uy_ = _unit(a, b); nx, ny = -uy_, ux_
                mx, my = a[0] + (b[0] - a[0]) * at, a[1] + (b[1] - a[1]) * at
                for j in range(n_):
                    off = (j - (n_ - 1) / 2) * 1.2
                    tx, ty = mx + ux_ * (off + 0.8), my + uy_ * (off + 0.8)
                    p1 = (tx - ux_ * 1.5 + nx * 1.1, ty - uy_ * 1.5 + ny * 1.1)
                    p2 = (tx - ux_ * 1.5 - nx * 1.1, ty - uy_ * 1.5 - ny * 1.1)
                    body.append(f'<polyline points="{u(p1[0])},{u(p1[1])} {u(tx)},{u(ty)} {u(p2[0])},{u(p2[1])}" '
                                f'fill="none" stroke="{INK}" stroke-width="{u(0.32)}" stroke-linejoin="round"/>')
        for P in self.extent:
            q = T(P); grow(q[0], q[0], q[1], q[1])
        return body, box

    def _check(self):
        if self.claims_len and not self.nts:
            r = [d / v for d, v, _ in self.claims_len]
            if max(r) / min(r) > 1.01:
                raise AssertionError('side labels do not match the drawing: ' +
                                     ', '.join(f'{lab}: drawn {d:.3f} for {v}' for d, v, lab in self.claims_len))
        for a, v, lab in self.claims_ang:
            if v is not None and abs(a - v) > 0.5 and not self.nts:
                raise AssertionError(f'angle {lab} drawn as {a:.1f} degrees, labelled {v}')


def _label_dist(label, size, half, b, sides, r):
    """How far along the bisector a label's box must sit to clear both arms of the angle and the arc."""
    w, h = 0.5 * size * len(label), 0.72 * size
    d = r + 0.7 + (w / 2) * abs(b[0]) + (h / 2) * abs(b[1])
    s = max(math.sin(half), 0.05)
    for ux, uy in sides:
        nx, ny = -uy, ux
        d = max(d, ((w / 2) * abs(nx) + (h / 2) * abs(ny) + 0.5) / s)
    return d


def _unit(a, b):
    d = math.dist(a, b) or 1
    return ((b[0] - a[0]) / d, (b[1] - a[1]) / d)


def _deg(V, A, B):
    u1, u2 = _unit(V, A), _unit(V, B)
    return math.degrees(math.acos(max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1]))))


def _text_svg(x, y, s, size, anchor, col, plain=False):
    inner = s if plain else _tspans(s, size)
    fam = ' font-family="Lexend"' if plain else ''
    return (f'<text x="{_fmt(x * U)}" y="{_fmt(y * U)}" font-size="{_fmt(size * U)}" text-anchor="{anchor}" '
            f'dominant-baseline="central" fill="{col}"{fam}>{inner}</text>')


_text = _text_svg            # Grid uses the plain version


def polar(P, r, deg):
    return (P[0] + r * math.cos(math.radians(deg)), P[1] + r * math.sin(math.radians(deg)))


def centroid(*pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


# ---------------------------------------------------------------------------------------------------- ready-made
def triangle(A, B, C, names=None, sides=None, angles=None, right=None, wmm=40, hmm=27, nts=False, ticks=None):
    """A triangle. sides: {('A','B'): (label, value)}; angles: {'A': (label, value)}; right: vertex name."""
    P = dict(A=A, B=B, C=C)
    g = centroid(A, B, C)
    f = Fig(wmm, hmm, nts=nts).poly([A, B, C])
    for (p, q), (lab, val) in (sides or {}).items():
        f.side(P[p], P[q], lab, g, value=val)
    for v, (lab, val) in (angles or {}).items():
        o = [k for k in 'ABC' if k != v]
        f.angle(P[v], P[o[0]], P[o[1]], lab, value=val)
    if right:
        o = [k for k in 'ABC' if k != right]
        f.angle(P[right], P[o[0]], P[o[1]], right=True)
    for (p, q), n in (ticks or {}).items():
        f.ticks(P[p], P[q], n)
    if names:
        for k, nm in zip('ABC', names):
            if nm:
                f.vertex(P[k], nm, g)
    return f.render()


def right_tri(a, b, labels, wmm=40, hmm=27, names=None, flip=False, theta=None, nts=False):
    """Right-angled triangle with legs a (horizontal) and b (vertical), right angle at the bottom-left
    (bottom-right if flip). labels = (horizontal leg, vertical leg, hypotenuse) as (text, value or None)."""
    C = (0, 0); A = (-a, 0) if flip else (a, 0); B = (0, b)
    f = Fig(wmm, hmm, nts=nts).poly([A, B, C])
    g = centroid(A, B, C)
    for (P, Q), lab in zip([(C, A), (C, B), (A, B)], labels):
        if lab:
            f.side(P, Q, lab[0], g, value=lab[1])
    f.angle(C, A, B, right=True)
    if theta:
        f.angle(A, C, B, theta, r=4.2)
    if names:
        for P, nm in zip((A, B, C), names):
            f.vertex(P, nm, g)
    return f.render()


class Grid:
    """A Cartesian plane with a light grid, axes and numbered ticks."""
    def __init__(self, x0, x1, y0, y1, wmm=38, hmm=30, step=1, label_every=1):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.wmm, self.hmm, self.step, self.lev = wmm, hmm, step, label_every
        self.items = []
        pad = 3.4
        self.s = min((wmm - 2 * pad) / (x1 - x0), (hmm - 2 * pad) / (y1 - y0))
        self.ox = (wmm - self.s * (x1 - x0)) / 2 - self.s * x0
        self.oy = (hmm - self.s * (y1 - y0)) / 2 + self.s * y1

    def T(self, P):
        return (self.ox + self.s * P[0], self.oy - self.s * P[1])

    def line(self, P, Q, col='#0e7c86', w=0.5):
        """The whole line through P and Q, clipped to the grid."""
        pts = _clip_line(P, Q, self.x0, self.x1, self.y0, self.y1)
        self.items.append(('seg', pts[0], pts[1], col, w)); return self

    def seg(self, P, Q, col=INK, w=0.45, dash=False):
        self.items.append(('seg', P, Q, col, w, dash)); return self

    def label(self, P, s, dx=0.0, dy=0.0, anchor='start', size=2.7, col=INK):
        """Text near the point P (maths coordinates), shifted dx, dy mm on the page (dy up)."""
        self.items.append(('lab', P, s, dx, dy, anchor, size, col)); return self

    def point(self, P, name=None, where='ne'):
        self.items.append(('pt', P, name, where)); return self

    def render(self):
        u = lambda v: _fmt(v * U)
        b = []
        for x in range(self.x0, self.x1 + 1, self.step):
            a, c = self.T((x, self.y0)), self.T((x, self.y1))
            b.append(f'<line x1="{u(a[0])}" y1="{u(a[1])}" x2="{u(c[0])}" y2="{u(c[1])}" stroke="#d5dae3" stroke-width="{u(0.2)}"/>')
        for y in range(self.y0, self.y1 + 1, self.step):
            a, c = self.T((self.x0, y)), self.T((self.x1, y))
            b.append(f'<line x1="{u(a[0])}" y1="{u(a[1])}" x2="{u(c[0])}" y2="{u(c[1])}" stroke="#d5dae3" stroke-width="{u(0.2)}"/>')
        a, c = self.T((self.x0, 0)), self.T((self.x1, 0))
        b.append(f'<line x1="{u(a[0])}" y1="{u(a[1])}" x2="{u(c[0] + 1.2)}" y2="{u(c[1])}" stroke="{INK}" stroke-width="{u(0.35)}"/>')
        a, c = self.T((0, self.y0)), self.T((0, self.y1))
        b.append(f'<line x1="{u(a[0])}" y1="{u(a[1])}" x2="{u(c[0])}" y2="{u(c[1] - 1.2)}" stroke="{INK}" stroke-width="{u(0.35)}"/>')
        ex, ey = self.T((self.x1, 0)), self.T((0, self.y1))
        b.append(_text(ex[0] + 1.6, ex[1] - 1.4, 'x', 2.8, 'middle', INK))
        b.append(_text(ey[0] + 1.6, ey[1] - 0.6, 'y', 2.8, 'middle', INK))
        for x in range(self.x0, self.x1 + 1):
            if x and x % self.lev == 0 and x not in (self.x0, self.x1):
                p = self.T((x, 0)); b.append(_text(p[0], p[1] + 1.6, str(x).replace('-', '−'), 2.1, 'middle', SOFT))
        for y in range(self.y0, self.y1 + 1):
            if y and y % self.lev == 0 and y not in (self.y0, self.y1):
                p = self.T((0, y)); b.append(_text(p[0] - 1.3, p[1], str(y).replace('-', '−'), 2.1, 'end', SOFT))
        p = self.T((0, 0)); b.append(_text(p[0] - 1.2, p[1] + 1.5, '0', 2.1, 'end', SOFT))
        for it in self.items:
            if it[0] == 'seg':
                P, Q, col, w = it[1], it[2], it[3], it[4]
                dash = len(it) > 5 and it[5]
                a, c = self.T(P), self.T(Q)
                da = ' stroke-dasharray="10 8"' if dash else ''
                b.append(f'<line x1="{u(a[0])}" y1="{u(a[1])}" x2="{u(c[0])}" y2="{u(c[1])}" stroke="{col}" stroke-width="{u(w)}" stroke-linecap="round"{da}/>')
        for it in self.items:
            if it[0] == 'lab':
                P, txt, dx, dy, anc, size, col = it[1:]
                a = self.T(P)
                b.append(_text(a[0] + dx, a[1] - dy, txt, size, anc, col))
        for it in self.items:
            if it[0] == 'pt':
                P, name, where = it[1], it[2], it[3]
                a = self.T(P)
                b.append(f'<circle cx="{u(a[0])}" cy="{u(a[1])}" r="{u(0.75)}" fill="{INK}"/>')
                if name:
                    dx = {'ne': 1.6, 'nw': -1.6, 'se': 1.6, 'sw': -1.6, 'n': 0, 's': 0, 'e': 1.8, 'w': -1.8}[where]
                    dy = {'ne': -1.6, 'nw': -1.6, 'se': 1.8, 'sw': 1.8, 'n': -2.0, 's': 2.2, 'e': 0, 'w': 0}[where]
                    anc = 'start' if dx > 0 else 'end' if dx < 0 else 'middle'
                    b.append(_text(a[0] + dx, a[1] + dy, name, 2.8, anc, INK))
        return f'<svg viewBox="0 0 {u(self.wmm)} {u(self.hmm)}" xmlns="http://www.w3.org/2000/svg" role="img">{"".join(b)}</svg>'


def _clip_line(P, Q, x0, x1, y0, y1):
    """End points of the infinite line PQ inside the box."""
    (px, py), (qx, qy) = P, Q
    dx, dy = qx - px, qy - py
    ts = []
    for t in [(x0 - px) / dx if dx else None, (x1 - px) / dx if dx else None,
              (y0 - py) / dy if dy else None, (y1 - py) / dy if dy else None]:
        if t is None:
            continue
        x, y = px + t * dx, py + t * dy
        if x0 - 1e-9 <= x <= x1 + 1e-9 and y0 - 1e-9 <= y <= y1 + 1e-9:
            ts.append(t)
    t0, t1 = min(ts), max(ts)
    return (px + t0 * dx, py + t0 * dy), (px + t1 * dx, py + t1 * dy)
