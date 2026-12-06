"""Block J: geometry and pre-trigonometry (MA4-ANG-C-01, MA4-GEO-C-01, MA4-PYT-C-01; similar figures MA5-GEO-C-01 ★;
naming sides and trigonometric ratios MA5-TRG-C-01 ★). Calculator allowed.

Every diagram is drawn to scale from the question's numbers, including the answer, and figs.Fig refuses to draw a
diagram whose labels do not match the drawing (side lengths in one ratio, angles within half a degree)."""
import math
from qlib import Q, num
from figs import Fig, right_tri, polar, centroid

WEEKS = {}
DEG = '°'


def tri_xy(a, b, c):
    """Vertices A, B, C of a triangle with BC = a, CA = b, AB = c (A at the origin, AB along the x-axis)."""
    cx = (b * b + c * c - a * a) / (2 * c)
    return (0.0, 0.0), (float(c), 0.0), (cx, math.sqrt(b * b - cx * cx))


def tri_angles(A, B, C):
    """Triangle from its base AB and the base angles at A and B (degrees). Returns the three vertices."""
    a, b = math.radians(A), math.radians(B)
    x = math.tan(b) / (math.tan(a) + math.tan(b))
    return (0.0, 0.0), (1.0, 0.0), (x, x * math.tan(a))


def straight_line(phi, lab_left, lab_right, v_left=None, v_right=None, w=40, h=20):
    """A straight line with a ray from O at angle phi: the angles are 180 - phi (left) and phi (right)."""
    O = (0, 0); L = (-5, 0); R = (5, 0); T = polar(O, 4.2, phi)
    f = Fig(w, h).seg(L, R).seg(O, T).dot(O, 0.5)
    f.angle(O, T, L, lab_left, value=v_left, r=3.0)
    f.angle(O, R, T, lab_right, value=v_right, r=3.6)
    return f.render()


def parallel(theta, marks, w=42, h=24, gap=3.0, r=2.6):
    """Two parallel lines crossed by a transversal at theta degrees. marks: (vertex 'P' bottom or 'Q' top,
    ray1, ray2, label, value) with rays '+x', '-x', 'up', 'down' (along the transversal)."""
    t = math.radians(theta)
    P = (0.0, 0.0); Qp = (gap / math.tan(t), gap)
    u = (math.cos(t), math.sin(t))
    x0, x1 = min(P[0], Qp[0]) - 4.5, max(P[0], Qp[0]) + 4.5
    f = Fig(w, h)
    f.seg((x0, 0), (x1, 0)).seg((x0, gap), (x1, gap))
    f.seg((P[0] - 1.6 * u[0], P[1] - 1.6 * u[1]), (Qp[0] + 1.6 * u[0], Qp[1] + 1.6 * u[1]))
    f.arrows((x0, 0), (x1, 0), 1, 0.9).arrows((x0, gap), (x1, gap), 1, 0.9)
    V = {'P': P, 'Q': Qp}
    for v, r1, r2, lab, val in marks:
        o = V[v]
        ray = {'+x': (o[0] + 3, o[1]), '-x': (o[0] - 3, o[1]), 'up': (o[0] + 3 * u[0], o[1] + 3 * u[1]),
               'down': (o[0] - 3 * u[0], o[1] - 3 * u[1])}
        f.angle(o, ray[r1], ray[r2], lab, value=val, r=r)
    return f.render()


def sim_pair(s1, k, lab1, lab2, w=46, h=24, gap=3.0, nts=False):
    """Two similar triangles side by side: sides s1 = (BC, CA, AB) and the second scaled by k.
    lab1/lab2: {'AB': (label, value), ...}."""
    A, B, C = tri_xy(*s1)
    A2, B2, C2 = [(B[0] + gap + k * p[0], k * p[1]) for p in (A, B, C)]
    f = Fig(w, h, nts=nts).poly([A, B, C]).poly([A2, B2, C2])
    for pts, labs in (((A, B, C), lab1), ((A2, B2, C2), lab2)):
        g = centroid(*pts)
        idx = {'A': pts[0], 'B': pts[1], 'C': pts[2]}
        for side, (lab, val) in labs.items():
            f.side(idx[side[0]], idx[side[1]], lab, g, value=val)
    return f.render()


def trig_tri(adj, opp, labels, w=40, h=24, theta='θ', names=None):
    """Right-angled triangle with theta at the bottom-right vertex: adjacent leg horizontal, opposite leg vertical."""
    return right_tri(adj, opp, labels, wmm=w, hmm=h, theta=theta, names=names)


# ---------------------------------------------------------------------------------------------- week 1 (Stage 4)
_f = Fig(40, 26)
_A, _B, _C = tri_angles(45, 70, None)
_f.poly([_A, _B, _C]).angle(_A, _B, _C, '45' + DEG, value=45, r=3.4).angle(_B, _C, _A, '70' + DEG, value=70, r=3.0) \
  .angle(_C, _A, _B, 'x' + DEG, value=65, r=2.6)
FIG_W1_TRI = _f.render()

_A, _B, _C = tri_angles(70, 70, None)
_f = Fig(30, 28).poly([_A, _B, _C])
_f.angle(_C, _A, _B, '40' + DEG, value=40, r=3.0).angle(_A, _B, _C, 'x' + DEG, value=70, r=3.0)
_f.ticks(_C, _A, 1, at=0.7).ticks(_C, _B, 1, at=0.7)
FIG_W1_ISO = _f.render()

_f = Fig(36, 24)
_O = (0, 0); _r1, _r2 = 40, 112
_f.seg(polar(_O, 4.5, _r1), polar(_O, 4.5, _r1 + 180)).seg(polar(_O, 4.5, _r2), polar(_O, 4.5, _r2 + 180)).dot(_O, 0.45)
_f.angle(_O, polar(_O, 3, _r1), polar(_O, 3, _r2), '72' + DEG, value=72, r=2.6)
_f.angle(_O, polar(_O, 3, _r1 + 180), polar(_O, 3, _r2 + 180), 'x' + DEG, value=72, r=2.6)
FIG_W1_VOPP = _f.render()

WEEKS[1] = dict(calc=True, qs=[
    Q(r"Find the value of $x$.", r"$x = 55$",
      [r"Angles on a straight line add to $180^\circ$.", r"$x + 125 = 180$", r"$x = 55$"],
      num('180 - 125', 55, subs={'x': 55}), size='l', fig=straight_line(55, '125' + DEG, 'x' + DEG, 125, 55), figw=40),
    Q(r"Find the value of $x$.", r"$x = 72$",
      [r"Vertically opposite angles are equal.", r"$x = 72$"],
      num('72', 72), size='l', fig=FIG_W1_VOPP, figw=36),
    Q(r"Find the value of $x$.", r"$x = 65$",
      [r"The angles of a triangle add to $180^\circ$.", r"$x + 45 + 70 = 180$", r"$x = 180 - 115 = 65$"],
      num('180 - 45 - 70', 65, subs={'x': 65}), size='l', fig=FIG_W1_TRI, figw=40),
    Q(r"The triangle is isosceles. Find the value of $x$.", r"$x = 70$",
      [r"The base angles of an isosceles triangle are equal, so both are $x^\circ$.", r"$x + x + 40 = 180$",
       r"$2x = 140$, so $x = 70$"],
      num('(180 - 40) / 2', 70, subs={'x': 70}), size='l', fig=FIG_W1_ISO, figw=30),
    Q(r"The two lines marked with arrows are parallel. Find the value of $x$.", r"$x = 110$",
      [r"The two marked angles are corresponding angles, and the lines are parallel.", r"So they are equal: $x = 110$"],
      num('110', 110), size='l',
      fig=parallel(70, [('P', 'up', '-x', '110' + DEG, 110), ('Q', 'up', '-x', 'x' + DEG, 110)]), figw=42),
    Q(r"Find the length of the hypotenuse, $x$ cm.", r"$x = 15$",
      [r"By Pythagoras' theorem: $x^2 = 9^2 + 12^2$", r"$x^2 = 81 + 144 = 225$", r"$x = \sqrt{225} = 15$"],
      num('math.sqrt(9**2 + 12**2)', 15, subs={'x': 15}), size='l',
      fig=right_tri(12, 9, [('12 cm', 12), ('9 cm', 9), ('x cm', 15)], wmm=40, hmm=24), figw=40),
    Q(r"Find the value of $x$, correct to $1$ decimal place.", r"$x \approx 8.6$",
      [r"$x^2 = 5^2 + 7^2 = 25 + 49 = 74$", r"$x = \sqrt{74} \approx 8.6$"],
      num('round(math.sqrt(74), 1)', 8.6, subs={'x': 'sqrt(74)'}), size='l',
      fig=right_tri(7, 5, [('7 cm', 7), ('5 cm', 5), ('x cm', math.sqrt(74))], wmm=38, hmm=24), figw=38),
    Q(r"Find the value of $x$.", r"$x = 12$",
      [r"The hypotenuse is $13$ cm, so $x^2 + 5^2 = 13^2$", r"$x^2 = 169 - 25 = 144$", r"$x = \sqrt{144} = 12$"],
      num('math.sqrt(13**2 - 5**2)', 12, subs={'x': 12}), size='l',
      fig=right_tri(12, 5, [('x cm', 12), ('5 cm', 5), ('13 cm', 13)], wmm=40, hmm=22), figw=40),
])


def quad_from_angles(angles, ab, bc):
    """Quadrilateral ABCD with interior angles A, B, C, D (degrees, sum 360), AB = ab and BC = bc. CD and DA are
    found so that the shape closes. Returns the four vertices (anticlockwise)."""
    A_, B_, C_, D_ = angles
    d0 = 0.0; d1 = d0 + 180 - B_; d2 = d1 + 180 - C_; d3 = d2 + 180 - D_
    u = [(math.cos(math.radians(d)), math.sin(math.radians(d))) for d in (d0, d1, d2, d3)]
    rx = -(ab * u[0][0] + bc * u[1][0]); ry = -(ab * u[0][1] + bc * u[1][1])
    det = u[2][0] * u[3][1] - u[3][0] * u[2][1]
    cd = (rx * u[3][1] - u[3][0] * ry) / det
    da = (u[2][0] * ry - rx * u[2][1]) / det
    assert cd > 0 and da > 0, (cd, da)
    A = (0.0, 0.0); B = (ab, 0.0); C = (B[0] + bc * u[1][0], B[1] + bc * u[1][1])
    D = (C[0] + cd * u[2][0], C[1] + cd * u[2][1])
    return A, B, C, D


def nested(ad, db, de, bc, labels, w=38, h=28, base_angle=65):
    """Triangle ABC with DE parallel to BC (D on AB, E on AC). labels: {'AD': ..., 'DB': ..., 'DE': ..., 'BC': ...}."""
    ab = ad + db
    B = (0.0, 0.0); C = (float(bc), 0.0)
    A = polar(B, ab, base_angle)
    t = ad / ab
    D = (A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t)
    E = (A[0] + (C[0] - A[0]) * t, A[1] + (C[1] - A[1]) * t)
    f = Fig(w, h).poly([A, B, C]).seg(D, E).arrows(D, E, 1, 0.72).arrows(B, C, 1, 0.72)
    g = centroid(A, B, C)
    seg = {'AD': (A, D, C, 0.5), 'DB': (D, B, C, 0.62), 'DE': (D, E, B, 0.5), 'BC': (B, C, A, 0.5)}
    for k, (lab, val) in labels.items():
        P, Q_, inside, at = seg[k]
        f.side(P, Q_, lab, inside, value=val, at=at)
    for P, nm in ((A, 'A'), (B, 'B'), (C, 'C')):
        f.vertex(P, nm, g)
    below_D = ((B[0] + E[0]) / 2, (B[1] + E[1]) / 2); below_E = ((C[0] + D[0]) / 2, (C[1] + D[1]) / 2)
    f.vertex(D, 'D', below_D, d=2.6).vertex(E, 'E', below_E, d=2.6)
    return f.render()


# ---------------------------------------------------------------------------------------------- week 2
_A, _B, _C = tri_angles(60, 65, None)          # base angles B = 60 (left), C = 65 (right); apex 55
_B, _C, _A = _A, _B, _C
_D = (1.55, 0.0)
_f = Fig(40, 24).poly([_A, _B, _C]).seg(_C, _D)
_f.angle(_A, _B, _C, '55' + DEG, value=55, r=3.0).angle(_B, _C, _A, '60' + DEG, value=60, r=3.0)
_f.angle(_C, _D, _A, 'x' + DEG, value=115, r=2.6)
FIG_W2_EXT = _f.render()

_Q = quad_from_angles((95, 110, 80, 75), 6.0, 4.2)
_f = Fig(40, 26).poly(_Q)
_g = centroid(*_Q)
_lab = ['95' + DEG, '110' + DEG, '80' + DEG, 'x' + DEG]
for _i in range(4):
    _f.angle(_Q[_i], _Q[(_i + 1) % 4], _Q[(_i - 1) % 4], _lab[_i], value=(95, 110, 80, 75)[_i], r=2.6)
FIG_W2_QUAD = _f.render()

WEEKS[2] = dict(calc=True, qs=[
    Q(r"The lines marked with arrows are parallel. Find the value of $x$.", r"$x = 62$",
      [r"The marked angles are co-interior angles, so they add to $180^\circ$.", r"$x + 118 = 180$", r"$x = 62$"],
      num('180 - 118', 62, subs={'x': 62}), size='xl',
      fig=parallel(118, [('P', '+x', 'up', '118' + DEG, 118), ('Q', '+x', 'down', 'x' + DEG, 62)], h=28, gap=4.8, r=2.3),
      figw=42),
    Q(r"The lines marked with arrows are parallel. Find the value of $x$.", r"$x = 54$",
      [r"The marked angles are alternate angles, and the lines are parallel.", r"So they are equal: $x = 54$"],
      num('54', 54), size='l',
      fig=parallel(54, [('P', '+x', 'up', '54' + DEG, 54), ('Q', '-x', 'down', 'x' + DEG, 54)]), figw=42),
    Q(r"Find the value of $x$.", r"$x = 115$",
      [r"An exterior angle of a triangle equals the sum of the two interior opposite angles.", r"$x = 55 + 60 = 115$"],
      num('55 + 60', 115), size='l', fig=FIG_W2_EXT, figw=40),
    Q(r"Find the value of $x$.", r"$x = 75$",
      [r"The angles of a quadrilateral add to $360^\circ$.", r"$x + 95 + 110 + 80 = 360$", r"$x = 360 - 285 = 75$"],
      num('360 - 95 - 110 - 80', 75, subs={'x': 75}), size='l', fig=FIG_W2_QUAD, figw=40),
    Q(r"A triangle has sides $7$ cm, $24$ cm and $25$ cm. Is it right-angled? Explain.", r"Yes",
      [r"Test the converse of Pythagoras' theorem with the longest side, $25$ cm.", r"$7^2 + 24^2 = 49 + 576 = 625$",
       r"$25^2 = 625$", r"The two results are equal, so the triangle is right-angled."],
      num('int(7**2 + 24**2 == 25**2)', 1, show=False), size='m'),
    Q(r"A $5.2$ m ladder leans against a vertical wall. Its foot is $2$ m from the wall. How high up the wall does it reach?",
      r"$4.8$ m",
      [r"The ladder is the hypotenuse: $h^2 + 2^2 = 5.2^2$", r"$h^2 = 27.04 - 4 = 23.04$", r"$h = \sqrt{23.04} = 4.8$ m"],
      num('math.sqrt(5.2**2 - 2**2)', 4.8, subs={'h': '4.8'}), size='xl',
      fig=right_tri(2, 4.8, [('2 m', 2), ('h m', 4.8), ('5.2 m', 5.2)], wmm=28, hmm=30), figw=28),
    Q(r"The two triangles are similar. Find the value of $x$.", r"$x = 15$",
      [r"Scale factor $= \dfrac{10}{4} = 2.5$", r"$x = 6 \times 2.5 = 15$"],
      num('6 * Fraction(10, 4)', 15), level=1, size='xl',
      fig=sim_pair((7, 6, 4), 2.5, {'AB': ('4', 4), 'CA': ('6', 6)}, {'AB': ('10', 10), 'CA': ('x', 15)}, w=42, h=30),
      figw=42),
    Q(r"For the angle $\theta$, name the hypotenuse, the opposite side and the adjacent side.",
      r"Hypotenuse $PR$, opposite $QR$, adjacent $PQ$",
      [r"The hypotenuse is the longest side, opposite the right angle: $PR$.", r"The opposite side is across from $\theta$: $QR$.",
       r"The adjacent side is next to $\theta$ (and is not the hypotenuse): $PQ$."],
      dict(kind='reason'), level=1, size='l',
      fig=right_tri(5, 3.5, [None, None, None], wmm=34, hmm=24, names=('P', 'R', 'Q'), theta='θ'), figw=34),
])

# ---------------------------------------------------------------------------------------------- week 3
_PA = (0.0, 0.0); _PB = (6.0, 0.0); _PD = polar(_PA, 3.5, 65); _PC = (_PB[0] + _PD[0], _PD[1])
_f = Fig(40, 22).poly([_PA, _PB, _PC, _PD])
_g = centroid(_PA, _PB, _PC, _PD)
for _P, _n in ((_PA, 'A'), (_PB, 'B'), (_PC, 'C'), (_PD, 'D')):
    _f.vertex(_P, _n, _g)
_f.angle(_PA, _PB, _PD, '65' + DEG, value=65, r=2.6)
_f.arrows(_PA, _PB).arrows(_PD, _PC).arrows(_PA, _PD, 2).arrows(_PB, _PC, 2)
FIG_W3_PARA = _f.render()

_f = Fig(36, 26).poly([(0, 0), (8, 0), (8, 6), (0, 6)]).seg((0, 0), (8, 6))
_f.side((0, 0), (8, 0), '8 cm', (4, 3), value=8).side((8, 0), (8, 6), '6 cm', (4, 3), value=6)
_f.side((0, 0), (8, 6), 'd cm', (8, 0), value=10).angle((8, 0), (0, 0), (8, 6), right=True)
FIG_W3_RECT = _f.render()

_A3, _B3, _C3, _M3 = (6.0, 8.0), (0.0, 0.0), (12.0, 0.0), (6.0, 0.0)
_f = Fig(38, 28).poly([_A3, _B3, _C3]).seg(_A3, _M3, dash=True)
_f.side(_B3, _A3, '10 cm', _C3, value=10).side(_A3, _C3, '10 cm', _B3, value=10)
_f.side(_B3, _C3, '12 cm', _A3, value=12).side(_A3, _M3, 'h cm', _C3, value=8, d=1.4, at=0.66)
_f.angle(_M3, _C3, _A3, right=True)
FIG_W3_ISO = _f.render()

WEEKS[3] = dict(calc=True, qs=[
    Q(r"The lines marked with arrows are parallel. Find the values of $x$ and $y$, giving reasons.", r"$x = 65$, $y = 115$",
      [r"$x = 65$ (alternate angles, parallel lines)", r"$x + y = 180$ (angles on a straight line)", r"$y = 180 - 65 = 115$"],
      num('65', 65, also=[('180 - 65', 115)], subs={'x': 65, 'y': 115}), size='xl',
      fig=parallel(65, [('P', '+x', 'up', '65' + DEG, 65), ('Q', '-x', 'down', 'x' + DEG, 65),
                        ('Q', '-x', 'up', 'y' + DEG, 115)], h=28), figw=42),
    Q(r"$ABCD$ is a parallelogram. Find the sizes of the angles at $B$, $C$ and $D$.",
      r"$\angle B = 115^\circ$, $\angle C = 65^\circ$, $\angle D = 115^\circ$",
      [r"Co-interior angles add to $180^\circ$: $\ \angle B = 180^\circ - 65^\circ = 115^\circ$",
       r"Opposite angles of a parallelogram are equal: $\ \angle C = 65^\circ$ and $\angle D = 115^\circ$"],
      num('180 - 65', 115, also=[('65', 65)]), size='l', fig=FIG_W3_PARA, figw=40),
    Q(r"Find the length of the diagonal, $d$ cm, of the rectangle.", r"$d = 10$",
      [r"$d^2 = 8^2 + 6^2 = 64 + 36 = 100$", r"$d = \sqrt{100} = 10$"], num('math.sqrt(8**2 + 6**2)', 10, subs={'d': 10}),
      size='l', fig=FIG_W3_RECT, figw=36),
    Q(r"The triangle is isosceles. Find its height, $h$ cm.", r"$h = 8$",
      [r"The height cuts the base in half: $12 \div 2 = 6$ cm.", r"$h^2 + 6^2 = 10^2$, so $h^2 = 100 - 36 = 64$",
       r"$h = \sqrt{64} = 8$"], num('math.sqrt(10**2 - 6**2)', 8, subs={'h': 8}), size='xl', fig=FIG_W3_ISO, figw=38),
    Q(r"The two triangles are similar. Find the values of $x$ and $y$.", r"$x = 6$, $y = 9$",
      [r"Matching sides $5$ and $7.5$ give the scale factor $\dfrac{7.5}{5} = 1.5$.", r"$x = 4 \times 1.5 = 6$",
       r"$y = 6 \times 1.5 = 9$"],
      num('4 * Fraction(3, 2)', 6, also=[('6 * Fraction(3, 2)', 9)]), level=1, size='xl',
      fig=sim_pair((5, 6, 4), 1.5, {'AB': ('4', 4), 'BC': ('5', 5), 'CA': ('6', 6)},
                   {'AB': ('x', 6), 'BC': ('7.5', 7.5), 'CA': ('y', 9)}, w=44, h=28), figw=44),
    Q(r"At the same time of day, a $1.5$ m post casts a $2$ m shadow and a tree casts a $16$ m shadow. "
      r"How tall is the tree?", r"$12$ m",
      [r"The post and its shadow form a triangle similar to the tree and its shadow.",
       r"Scale factor $= \dfrac{16}{2} = 8$", r"Tree height $= 1.5 \times 8 = 12$ m"],
      num('Fraction(3, 2) * 8', 12), level=1, size='m'),
    Q(r"Write the value of $\sin\theta$ as a fraction.", r"$\sin\theta = \dfrac{3}{5}$",
      [r"$\sin\theta = \dfrac{\text{opposite}}{\text{hypotenuse}}$", r"The side opposite $\theta$ is $3$ and the hypotenuse is $5$.",
       r"$\sin\theta = \dfrac{3}{5}$"],
      num('Fraction(3, 5)', '3/5'), level=1, size='l',
      fig=trig_tri(4, 3, [('4', 4), ('3', 3), ('5', 5)], w=36, h=24), figw=36),
    Q(r"Write the value of $\tan\theta$ as a fraction in simplest form.", r"$\tan\theta = \dfrac{3}{4}$",
      [r"$\tan\theta = \dfrac{\text{opposite}}{\text{adjacent}}$", r"$\tan\theta = \dfrac{9}{12} = \dfrac{3}{4}$"],
      num('Fraction(9, 12)', '3/4'), level=1, size='l',
      fig=trig_tri(12, 9, [('12', 12), ('9', 9), ('15', 15)], w=36, h=24), figw=36),
])

# ---------------------------------------------------------------------------------------------- week 4
_O = (0, 0)
_f = Fig(34, 26)
for _d in (0, 90, 225):
    _f.seg(_O, polar(_O, 4.2, _d))
_f.dot(_O, 0.45).angle(_O, polar(_O, 3, 0), polar(_O, 3, 90), right=True)
_f.angle(_O, polar(_O, 3, 90), polar(_O, 3, 225), '135' + DEG, value=135, r=2.4)
_f.angle(_O, polar(_O, 3, 225), polar(_O, 3, 360), 'x' + DEG, value=135, r=2.4)
FIG_W4_POINT = _f.render()

_h = 4.0; _q = _h / math.tan(math.radians(65))
_P4, _Q4, _R4 = (0.0, _h), (-_q, 0.0), (_q, 0.0)
_f = Fig(40, 24).seg((-4.5, 0), (4.5, 0)).seg((-4.5, _h), (4.5, _h)).seg(_P4, _Q4).seg(_P4, _R4)
_f.arrows((-4.5, 0), (4.5, 0), 1, 0.9).arrows((-4.5, _h), (4.5, _h), 1, 0.9)
_f.ticks(_P4, _Q4, 1).ticks(_P4, _R4, 1)
_f.angle(_P4, (-4.5, _h), _Q4, '65' + DEG, value=65, r=2.6).angle(_P4, _Q4, _R4, 'x' + DEG, value=50, r=2.6)
FIG_W4_PARISO = _f.render()

WEEKS[4] = dict(calc=True, qs=[
    Q(r"Find the value of $x$.", r"$x = 135$",
      [r"Angles at a point add to $360^\circ$.", r"$x + 135 + 90 = 360$", r"$x = 135$"],
      num('360 - 135 - 90', 135, subs={'x': 135}), size='l', fig=FIG_W4_POINT, figw=34),
    Q(r"The lines marked with arrows are parallel, and the triangle is isosceles. Find the value of $x$.", r"$x = 50$",
      [r"The angle at the bottom left of the triangle is $65^\circ$ (alternate angles, parallel lines).",
       r"The triangle is isosceles, so the other base angle is also $65^\circ$.",
       r"$x + 65 + 65 = 180$ (angle sum of a triangle), so $x = 50$"],
      num('180 - 2 * 65', 50, subs={'x': 50}), size='xl', fig=FIG_W4_PARISO, figw=40),
    Q(r"A TV screen is $88$ cm wide and $50$ cm high. Find the length of its diagonal, correct to the nearest centimetre.",
      r"$101$ cm",
      [r"$d^2 = 88^2 + 50^2 = 7744 + 2500 = 10\,244$", r"$d = \sqrt{10\,244} \approx 101.2$", r"The diagonal is about $101$ cm."],
      num('round(math.sqrt(88**2 + 50**2))', 101, subs={'d': 'sqrt(10244)'}), size='m'),
    Q(r"A wheelchair ramp rises $0.6$ m over a horizontal distance of $5.1$ m. Find the length of the ramp, correct to "
      r"$2$ decimal places.", r"$5.14$ m",
      [r"$L^2 = 5.1^2 + 0.6^2 = 26.01 + 0.36 = 26.37$", r"$L = \sqrt{26.37} \approx 5.14$ m"],
      num('round(math.sqrt(5.1**2 + 0.6**2), 2)', 5.14, subs={'L': 'sqrt(26.37)'}), size='m'),
    Q(r"In the diagram, $DE \parallel BC$. Find the value of $x$.", r"$x = 7.5$",
      [r"Triangles $ADE$ and $ABC$ are similar (matching angles are equal).", r"$AB = 4 + 2 = 6$, so the scale factor is $\dfrac{6}{4} = 1.5$",
       r"$x = 5 \times 1.5 = 7.5$"],
      num('5 * Fraction(6, 4)', 7.5), level=1, size='xl',
      fig=nested(4, 2, 5, 7.5, {'AD': ('4', 4), 'DB': ('2', 2), 'DE': ('5', 5), 'BC': ('x', 7.5)}), figw=38),
    Q(r"A $4$ cm by $6$ cm photo is enlarged by a scale factor of $1.5$. Find the dimensions of the enlarged photo.",
      r"$6$ cm by $9$ cm", [r"$4 \times 1.5 = 6$ cm", r"$6 \times 1.5 = 9$ cm"],
      num('4 * Fraction(3, 2)', 6, also=[('6 * Fraction(3, 2)', 9)]), level=1, size='s'),
    Q(r"Write the values of $\cos\theta$ and $\tan\theta$ as fractions.", r"$\cos\theta = \dfrac{15}{17}$, $\ \tan\theta = \dfrac{8}{15}$",
      [r"Opposite $= 8$, adjacent $= 15$, hypotenuse $= 17$", r"$\cos\theta = \dfrac{\text{adjacent}}{\text{hypotenuse}} = \dfrac{15}{17}$",
       r"$\tan\theta = \dfrac{\text{opposite}}{\text{adjacent}} = \dfrac{8}{15}$"],
      num('Fraction(15, 17)', '15/17', also=[('Fraction(8, 15)', '8/15')]), level=1, size='l',
      fig=trig_tri(15, 8, [('15', 15), ('8', 8), ('17', 17)], w=38, h=22), figw=38),
    Q(r"Write the value of $\sin\alpha$ as a fraction.", r"$\sin\alpha = \dfrac{21}{29}$",
      [r"The side opposite $\alpha$ is $21$ and the hypotenuse is $29$.", r"$\sin\alpha = \dfrac{21}{29}$"],
      num('Fraction(21, 29)', '21/29'), level=1, size='l',
      fig=trig_tri(20, 21, [('20', 20), ('21', 21), ('29', 29)], w=32, h=26, theta='α'), figw=32),
])

# ---------------------------------------------------------------------------------------------- week 5
_h = 4.0
_Q5 = (0.0, 0.0); _P5 = (_h / math.tan(math.radians(50)), _h); _R5 = (_P5[0] + _h / math.tan(math.radians(60)), 0.0)
_f = Fig(42, 26).seg((-1.8, 0), (7.6, 0)).seg((-1.8, _h), (7.6, _h)).seg(_Q5, _P5).seg(_P5, _R5)
_f.arrows((-1.8, 0), (7.6, 0), 1, 0.9).arrows((-1.8, _h), (7.6, _h), 1, 0.9)
_f.angle(_Q5, _R5, _P5, '50' + DEG, value=50, r=2.6).angle(_R5, _P5, _Q5, '60' + DEG, value=60, r=2.6)
_f.angle(_P5, (-1.8, _h), _Q5, 'a' + DEG, value=50, r=2.6).angle(_P5, _Q5, _R5, 'b' + DEG, value=70, r=3.4)
FIG_W5_PAR = _f.render()

_A5, _B5, _C5, _D5 = (0.0, 9.0), (0.0, 0.0), (12.0, 0.0), (16.8, 6.4)
_f = Fig(40, 28).poly([_A5, _B5, _C5, _D5]).seg(_A5, _C5)
_f.side(_A5, _B5, '9', _C5, value=9).side(_B5, _C5, '12', _A5, value=12).side(_C5, _D5, '8', _A5, value=8)
_f.side(_A5, _D5, 'x', _C5, value=17)
_f.angle(_B5, _A5, _C5, right=True).angle(_C5, _A5, _D5, right=True)
_g = centroid(_A5, _B5, _C5, _D5)
for _P, _n in ((_A5, 'A'), (_B5, 'B'), (_C5, 'C'), (_D5, 'D')):
    _f.vertex(_P, _n, _g)
FIG_W5_TWO = _f.render()

WEEKS[5] = dict(calc=True, qs=[
    Q(r"The lines marked with arrows are parallel. Find the values of $a$ and $b$, giving reasons.", r"$a = 50$, $b = 70$",
      [r"$a = 50$ (alternate angles, parallel lines)", r"$b + 50 + 60 = 180$ (angle sum of a triangle)", r"$b = 70$"],
      num('50', 50, also=[('180 - 50 - 60', 70)], subs={'a': 50, 'b': 70}), size='xl', fig=FIG_W5_PAR, figw=42),
    Q(r"Find the value of $x$.", r"$x = 17$",
      [r"First find the diagonal: $\ AC^2 = 9^2 + 12^2 = 225$, so $AC = 15$", r"Then $x^2 = 15^2 + 8^2 = 225 + 64 = 289$",
       r"$x = \sqrt{289} = 17$"],
      num('math.sqrt(15**2 + 8**2)', 17, subs={'x': 17, 'AC': 15}), size='xl', fig=FIG_W5_TWO, figw=40),
    Q(r"A $1.6$ m tall student casts a $2$ m shadow. At the same time, a tree casts a $35$ m shadow. How tall is the tree?",
      r"$28$ m",
      [r"The triangles formed are similar.", r"Scale factor $= \dfrac{35}{2} = 17.5$", r"Tree height $= 1.6 \times 17.5 = 28$ m"],
      num('Fraction(16, 10) * Fraction(35, 2)', 28), level=1, size='m'),
    Q(r"The larger triangle is an enlargement of the smaller one. Find the scale factor and the value of $x$.",
      r"Scale factor $2.5$; $\ x = 12.5$",
      [r"Matching sides $4$ and $10$: scale factor $= \dfrac{10}{4} = 2.5$", r"$x = 5 \times 2.5 = 12.5$"],
      num('Fraction(10, 4)', 2.5, also=[('5 * Fraction(10, 4)', 12.5)]), level=1, size='xl',
      fig=sim_pair((5, 6, 4), 2.5, {'AB': ('4', 4), 'BC': ('5', 5), 'CA': ('6', 6)},
                   {'AB': ('10', 10), 'BC': ('x', 12.5)}, w=44, h=30), figw=44),
    Q(r"Write the values of $\sin\theta$, $\cos\theta$ and $\tan\theta$ as fractions.",
      r"$\sin\theta = \dfrac{7}{25}$, $\ \cos\theta = \dfrac{24}{25}$, $\ \tan\theta = \dfrac{7}{24}$",
      [r"Opposite $= 7$, adjacent $= 24$, hypotenuse $= 25$", r"$\sin\theta = \dfrac{7}{25}$, $\ \cos\theta = \dfrac{24}{25}$",
       r"$\tan\theta = \dfrac{7}{24}$"],
      num('Fraction(7, 25)', '7/25', also=[('Fraction(24, 25)', '24/25'), ('Fraction(7, 24)', '7/24')]), level=1, size='l',
      fig=trig_tri(24, 7, [('24', 24), ('7', 7), ('25', 25)], w=40, h=20), figw=40),
    Q(r"The two triangles are similar. Find the values of $x$ and $y$.", r"$x = 12$, $y = 16$",
      [r"Matching sides $9$ and $18$: scale factor $= \dfrac{18}{9} = 2$", r"$x = 6 \times 2 = 12$ and $y = 8 \times 2 = 16$"],
      num('6 * 2', 12, also=[('8 * 2', 16)]), level=1, size='xl',
      fig=sim_pair((8, 9, 6), 2, {'AB': ('6', 6), 'BC': ('8', 8), 'CA': ('9', 9)},
                   {'AB': ('x', 12), 'BC': ('y', 16), 'CA': ('18', 18)}, w=44, h=30), figw=44),
    Q(r"Explain why $\sin\theta$ is always less than $1$ for an acute angle $\theta$ in a right-angled triangle.",
      r"The hypotenuse is the longest side",
      [r"$\sin\theta = \dfrac{\text{opposite}}{\text{hypotenuse}}$",
       r"The hypotenuse is the longest side, so the opposite side is shorter than it.",
       r"A fraction with a smaller numerator than denominator is less than $1$."],
      dict(kind='reason'), level=1, size='m'),
    Q(r"A triangle has sides $6$ cm, $9$ cm and $11$ cm. Is it right-angled? Explain.", r"No",
      [r"$6^2 + 9^2 = 36 + 81 = 117$", r"$11^2 = 121$",
       r"$117 \neq 121$, so by the converse of Pythagoras' theorem the triangle is not right-angled."],
      num('int(6**2 + 9**2 == 11**2)', 0, show=False), size='m'),
])

# ---------------------------------------------------------------------------------------------- week 6
_A6 = (0.0, 4.0); _C6 = (0.0, 0.0)
_t = 4.0 / (math.sin(math.radians(40)) + math.sin(math.radians(30)) * math.cos(math.radians(40)) / math.cos(math.radians(30)))
_E6 = (_t * math.cos(math.radians(40)), 4.0 - _t * math.sin(math.radians(40)))
_f = Fig(40, 24).seg((-1.0, 4), (6.5, 4)).seg((-1.0, 0), (6.5, 0)).seg(_A6, _E6).seg(_C6, _E6)
_f.arrows((-1.0, 4), (6.5, 4), 1, 0.92).arrows((-1.0, 0), (6.5, 0), 1, 0.92)
_f.angle(_A6, (6.5, 4), _E6, '40' + DEG, value=40, r=3.2).angle(_C6, (6.5, 0), _E6, '30' + DEG, value=30, r=3.6)
_f.angle(_E6, _A6, _C6, 'x' + DEG, value=70, r=2.4)
FIG_W6_E = _f.render()

WEEKS[6] = dict(calc=True, qs=[
    Q(r"The lines marked with arrows are parallel. Find the value of $x$. (Hint: draw a third parallel line through the "
      r"vertex of the angle $x^\circ$.)", r"$x = 70$",
      [r"Draw a line through the vertex, parallel to the other two. It splits $x^\circ$ into two parts.",
       r"The top part is $40^\circ$ and the bottom part is $30^\circ$ (alternate angles, parallel lines).", r"$x = 40 + 30 = 70$"],
      num('40 + 30', 70), size='xl', fig=FIG_W6_E, figw=40),
    Q(r"In the diagram, $DE \parallel BC$. Find the value of $x$.", r"$x = 4$",
      [r"Triangles $ADE$ and $ABC$ are similar, so $\dfrac{AB}{AD} = \dfrac{BC}{DE}$:", r"$\dfrac{x + 2}{x} = \dfrac{9}{6}$",
       r"$6(x + 2) = 9x$", r"$6x + 12 = 9x$, so $3x = 12$ and $x = 4$"],
      num('4', 4, subs={'x': 4, 'AB': 6, 'AD': 4, 'BC': 9, 'DE': 6}), level=1, size='xl',
      fig=nested(4, 2, 6, 9, {'AD': ('x', 4), 'DB': ('2', 2), 'DE': ('6', 6), 'BC': ('9', 9)}), figw=38),
    Q(r"Write the values of $\cos\theta$ and $\tan\theta$ as fractions.", r"$\cos\theta = \dfrac{12}{13}$, $\ \tan\theta = \dfrac{5}{12}$",
      [r"Opposite $= 5$, adjacent $= 12$, hypotenuse $= 13$", r"$\cos\theta = \dfrac{12}{13}$ and $\tan\theta = \dfrac{5}{12}$"],
      num('Fraction(12, 13)', '12/13', also=[('Fraction(5, 12)', '5/12')]), level=1, size='l',
      fig=trig_tri(12, 5, [('12', 12), ('5', 5), ('13', 13)], w=38, h=20), figw=38),
    Q(r"The two shorter sides of a right-angled triangle are $x$ cm and $2x$ cm long, and the hypotenuse is $\sqrt{45}$ cm. "
      r"Find $x$.", r"$x = 3$",
      [r"$x^2 + (2x)^2 = (\sqrt{45})^2$", r"$x^2 + 4x^2 = 45$", r"$5x^2 = 45$, so $x^2 = 9$",
       r"$x = 3$ (a length is positive)"],
      num('math.sqrt(45 / 5)', 3, subs={'x': 3}), size='m'),
    Q(r"A square has sides of $6$ cm. Find the length of its diagonal, correct to $2$ decimal places.", r"$8.49$ cm",
      [r"$d^2 = 6^2 + 6^2 = 72$", r"$d = \sqrt{72} \approx 8.49$ cm"],
      num('round(math.sqrt(72), 2)', 8.49, subs={'d': 'sqrt(72)'}), size='m'),
    Q(r"In a right-angled triangle, the sides opposite and adjacent to $\theta$ are $o$ and $a$, and the hypotenuse is $h$. "
      r"Show that $\tan\theta = \dfrac{\sin\theta}{\cos\theta}$.", r"$\dfrac{\sin\theta}{\cos\theta} = \dfrac{o}{a} = \tan\theta$",
      [r"$\sin\theta = \dfrac{o}{h}$ and $\cos\theta = \dfrac{a}{h}$",
       r"$\dfrac{\sin\theta}{\cos\theta} = \dfrac{o}{h} \div \dfrac{a}{h} = \dfrac{o}{h} \times \dfrac{h}{a} = \dfrac{o}{a}$",
       r"$\dfrac{o}{a}$ is $\tan\theta$, so $\tan\theta = \dfrac{\sin\theta}{\cos\theta}$."],
      dict(kind='reason', rep=[('\\sin\\theta', '\\frac{o}{h}'), ('\\cos\\theta', '\\frac{a}{h}'),
                               ('\\tan\\theta', '\\frac{o}{a}')]), level=1, size='l'),
    Q(r"On a scale drawing with a scale of $1 : 200$, a building is $6.5$ cm tall. Find the real height of the building, "
      r"in metres.", r"$13$ m",
      [r"Real height $= 6.5 \times 200 = 1300$ cm", r"$1300$ cm $= 13$ m"], num('Fraction(65, 10) * 200 / 100', 13),
      level=1, size='m'),
    Q(r"In $\triangle PQR$, $\angle Q = 90^\circ$. Find the length of $PR$ and the value of $\sin P$.",
      r"$PR = 12.5$; $\ \sin P = \dfrac{4}{5}$",
      [r"$PR^2 = 7.5^2 + 10^2 = 56.25 + 100 = 156.25$, so $PR = 12.5$",
       r"$\sin P = \dfrac{\text{opposite}}{\text{hypotenuse}} = \dfrac{QR}{PR} = \dfrac{10}{12.5} = \dfrac{4}{5}$"],
      num('math.sqrt(7.5**2 + 10**2)', 12.5, also=[('Fraction(10) / Fraction(25, 2)', '4/5')], subs={'PR': '12.5', 'QR': 10}),
      level=1, size='xl', fig=right_tri(7.5, 10, [('7.5', 7.5), ('10', 10), None], wmm=30, hmm=28, names=('P', 'R', 'Q')),
      figw=30),
])
