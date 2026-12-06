"""Make Chrome's PDFs smaller without changing how they look.

Chrome draws every rounded corner as four short Bezier curves, with coordinates to 6-8 significant figures, so the
booklets' rounded cards make up most of each page's drawing commands. This script, for path operators only:
  1. replaces each run of curves that lies on one circular arc of at most 90 degrees with a single curve (the
     standard approximation: its distance from the true circle is at most 0.03% of the radius), after checking that
     every point of the run is on that circle;
  2. rounds path coordinates to 2 decimal places (the page unit is 0.24 pt, so this is about 0.001 mm);
and recompresses the page streams. Text, fonts, images and colours are not touched.

  python3 tools/shrink_pdf.py in.pdf [out.pdf]       (default: replace in.pdf)
"""
import math
import os
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ContentStream, FloatObject, NameObject, NumberObject

PATH_OPS = {b'm', b'l', b'c', b'v', b'y', b're'}
TOL = 0.004          # points must lie within 0.4% of the radius (and 0.06 units) of the circle


def num(x):
    x = round(float(x), 2)
    return NumberObject(int(x)) if x == int(x) else FloatObject(x)


def unit(x, y):
    d = math.hypot(x, y)
    return (x / d, y / d) if d > 1e-9 else None


def arc_fit(p0, segs):
    """If the curves segs (each (c1, c2, p3)) starting at p0 lie on one circle and turn through at most 90 degrees,
    return the single replacement curve (c1, c2, p3); otherwise None."""
    c1, c2, p3 = segs[0][0], segs[-1][1], segs[-1][2]
    t0 = unit(c1[0] - p0[0], c1[1] - p0[1]) or unit(segs[0][1][0] - p0[0], segs[0][1][1] - p0[1])
    t1 = unit(p3[0] - c2[0], p3[1] - c2[1]) or unit(p3[0] - segs[-1][0][0], p3[1] - segs[-1][0][1])
    if not t0 or not t1:
        return None
    cross = t0[0] * t1[1] - t0[1] * t1[0]
    dot = t0[0] * t1[0] + t0[1] * t1[1]
    theta = math.atan2(cross, dot)                     # turn from start to end tangent
    if not (0.05 < abs(theta) <= math.pi / 2 + 0.01):
        return None
    s = 1 if theta > 0 else -1                         # the centre lies to the left (s = 1) or right of t0
    n0, n1 = (-s * t0[1], s * t0[0]), (-s * t1[1], s * t1[0])
    dn = (n0[0] - n1[0], n0[1] - n1[1])
    chord = (p3[0] - p0[0], p3[1] - p0[1])
    dd = dn[0] ** 2 + dn[1] ** 2
    if dd < 1e-12:
        return None
    r = (chord[0] * dn[0] + chord[1] * dn[1]) / dd     # p0 + r n0 = p3 + r n1
    if r <= 0.5:
        return None
    o = (p0[0] + r * n0[0], p0[1] + r * n0[1])
    tol = max(TOL * r, 0.06)
    if abs(math.hypot(p3[0] - o[0], p3[1] - o[1]) - r) > tol:
        return None
    # every curve end must be on the circle, and so must each curve's midpoint
    prev = p0
    for (a, b, e) in segs:
        if abs(math.hypot(e[0] - o[0], e[1] - o[1]) - r) > tol:
            return None
        mid = [0.125 * prev[i] + 0.375 * a[i] + 0.375 * b[i] + 0.125 * e[i] for i in (0, 1)]
        if abs(math.hypot(mid[0] - o[0], mid[1] - o[1]) - r) > tol:
            return None
        prev = e
    k = 4 / 3 * math.tan(abs(theta) / 4) * r
    return ((p0[0] + k * t0[0], p0[1] + k * t0[1]), (p3[0] - k * t1[0], p3[1] - k * t1[1]), p3)


def simplify(ops):
    out, cur, start = [], None, None
    i, n = 0, len(ops)
    while i < n:
        operands, op = ops[i]
        if op == b'c':
            j = i
            run = []
            while j < n and ops[j][1] == b'c' and len(ops[j][0]) == 6:
                v = [float(x) for x in ops[j][0]]
                run.append(((v[0], v[1]), (v[2], v[3]), (v[4], v[5])))
                j += 1
            k, p = 0, cur
            while k < len(run):
                done = False
                if p is not None:
                    for g in (8, 4, 3, 2):
                        if k + g <= len(run):
                            fit = arc_fit(p, run[k:k + g])
                            if fit:
                                out.append(([num(x) for pt in fit for x in pt], b'c'))
                                p = fit[2]; k += g; done = True
                                break
                if not done:
                    seg = run[k]
                    out.append(([num(x) for pt in seg for x in pt], b'c'))
                    p = seg[2]; k += 1
            cur = p
            i = j
            continue
        if op in PATH_OPS:
            out.append(([num(x) for x in operands], op))
            if op == b'm':
                cur = start = (float(operands[0]), float(operands[1]))
            elif op == b'l':
                cur = (float(operands[0]), float(operands[1]))
            elif op in (b'v', b'y'):
                cur = (float(operands[-2]), float(operands[-1]))
            elif op == b're':
                cur = start = (float(operands[0]), float(operands[1]))
        else:
            out.append((operands, op))
            if op == b'h':
                cur = start
            elif op in (b'f', b'f*', b'S', b's', b'B', b'B*', b'b', b'b*', b'n', b'W', b'W*'):
                pass
        i += 1
    return out


def shrink(src, dst):
    reader = PdfReader(src)
    writer = PdfWriter(clone_from=reader)
    before_curves = after_curves = 0
    for page in writer.pages:
        targets = [page]
        xo = page.get('/Resources', {}).get('/XObject', {})
        for name in list(xo.keys()):
            obj = xo[name].get_object()
            if obj.get('/Subtype') == '/Form':
                targets.append(obj)
        for t in targets:
            cs = ContentStream(t.get_contents() if t is page else t, writer) if t is page else ContentStream(t, writer)
            before_curves += sum(1 for _, op in cs.operations if op == b'c')
            cs.operations = simplify(cs.operations)
            after_curves += sum(1 for _, op in cs.operations if op == b'c')
            if t is page:
                page.replace_contents(cs)
            else:
                t.set_data(cs.get_data())
        page.compress_content_streams(level=9)
    writer.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    tmp = dst + '.tmp'
    with open(tmp, 'wb') as f:
        writer.write(f)
    os.replace(tmp, dst)
    return before_curves, after_curves


if __name__ == '__main__':
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src
    kb0 = os.path.getsize(src) / 1024
    b, a = shrink(src, dst)
    print(f'{os.path.basename(dst)}: {kb0:.0f} KB -> {os.path.getsize(dst) / 1024:.0f} KB; curves {b} -> {a}')
