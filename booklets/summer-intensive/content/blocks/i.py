"""Block I: linear relationships (MA4-LIN-C-01; gradient, midpoint, distance, intercepts, y = mx + c and
perpendicular gradients MA5-LIN-C-01/C-02 ★; line through two points, point-gradient and general form
MA5-LIN-P-01 ★★). No calculator. Graphs are drawn from the same numbers as the answers."""
from qlib import Q, num, custom
from figs import Grid


def table(xs, ys=None):
    """A table of values in KaTeX; empty y cells when ys is None."""
    cols = 'c|' + 'c' * len(xs)
    xr = ' & '.join(str(x).replace('-', '-') for x in xs)
    yr = ' & '.join(str(y) for y in ys) if ys else ' & '.join([r'\phantom{00}'] * len(xs))
    return r"$\begin{array}{" + cols.replace('c' * len(xs), '|'.join('c' * len(xs))) + r"} x & " + xr + r" \\ \hline y & " + yr + r" \end{array}$"


def L(pts=None, **kw):
    return custom('line', pts=pts or [], **kw)


WEEKS = {}

# ---- graphs
_W1_PTS = {'A': (3, 2), 'B': (-2, 1), 'C': (1, -2)}
_g = Grid(-3, 4, -3, 3, wmm=38, hmm=34)
for k, P in _W1_PTS.items():
    _g.point(P, k, 'ne' if k != 'B' else 'nw')
FIG_W1_COORDS = _g.render()

_g = Grid(0, 7, 0, 8, wmm=38, hmm=36)
_g.line((0, 1), (6, 7)).line((0, 7), (7, 0), col='#b8401f')
_g.label((1.2, 0.9), 'y = x + 1', col='#0e7c86').label((0.5, 7.5), 'y = 7 − x', col='#b8401f')
FIG_W1_CROSS = _g.render()

_g = Grid(-2, 4, -2, 5, wmm=34, hmm=36)
_g.line((0, -1), (2, 3)).point((0, -1)).point((2, 3))
FIG_W2_GRAD = _g.render()

_g = Grid(-2, 3, -2, 6, wmm=32, hmm=36)
_g.line((0, 1), (2, 5)).point((0, 1)).point((2, 5))
FIG_W3_LINE = _g.render()

_g = Grid(-1, 4, -2, 5, wmm=34, hmm=36)
_g.line((0, 3), (2, 0)).point((0, 3)).point((2, 0))
FIG_W5_LINE = _g.render()

WEEKS[1] = dict(calc=False, qs=[
    Q(r"Complete the table of values for $y = 2x + 1$. " + table([-1, 0, 1, 2]), r"$y$: $-1$, $1$, $3$, $5$",
      [r"$x = -1$: $\ y = 2(-1) + 1 = -1$", r"$x = 0$: $\ y = 2(0) + 1 = 1$", r"$x = 1$: $\ y = 2(1) + 1 = 3$",
       r"$x = 2$: $\ y = 2(2) + 1 = 5$"],
      num('tuple(2*x + 1 for x in (-1, 0, 1, 2))', (-1, 1, 3, 5), show=False, texts=['-1$, $1$, $3$, $5']), size='l'),
    Q(r"Find the rule linking $x$ and $y$. " + table([0, 1, 2, 3], [1, 4, 7, 10]), r"$y = 3x + 1$",
      [r"Each time $x$ goes up by $1$, $y$ goes up by $3$, so the rule starts $y = 3x \ldots$",
       r"When $x = 0$, $y = 1$, so add $1$: $\ y = 3x + 1$", r"Check: $x = 3$ gives $3(3) + 1 = 10$ ✓"],
      L([(0, 1), (1, 4), (2, 7), (3, 10)]), size='l'),
    Q(r"Does the point $(3, 7)$ lie on the line $y = 2x + 1$? Explain.", r"Yes",
      [r"Substitute $x = 3$: $\ 2(3) + 1 = 7$", r"This equals the $y$-value of the point, so $(3, 7)$ is on the line."],
      num('int(2*3 + 1 == 7)', 1, show=False), size='m'),
    Q(r"Squares are made from matchsticks in a row: $1$ square uses $4$ matchsticks, $2$ squares use $7$ and $3$ squares "
      r"use $10$. (a) Write a rule for the number of matchsticks, $m$, needed for $n$ squares. (b) How many matchsticks "
      r"are needed for $20$ squares?", r"(a) $m = 3n + 1$ (b) $61$",
      [r"(a) Each extra square needs $3$ more matchsticks, so $m = 3n + \ldots$",
       r"When $n = 1$, $m = 4 = 3(1) + 1$, so the rule is $m = 3n + 1$.", r"(b) $m = 3(20) + 1 = 61$"],
      num('3*20 + 1', 61, texts=['m = 3n + 1']), size='xl'),
    Q(r"Write down the coordinates of the points $A$, $B$ and $C$.",
      r"$A(" + r"3, 2), \ B(-2, 1), \ C(1, -2)$",
      [r"Read across ($x$) first, then up or down ($y$).", r"$A(3, 2)$, $\ B(-2, 1)$, $\ C(1, -2)$"],
      num('1', 1, show=False, texts=['A(3, 2)', 'B(-2, 1)', 'C(1, -2)']), size='xxl', fig=FIG_W1_COORDS, figw=38),
    Q(r"The lines $y = x + 1$ and $y = 7 - x$ are graphed. Find their point of intersection, then check it in both "
      r"equations.", r"$(3, 4)$",
      [r"The lines cross at $(3, 4)$.", r"Check in $y = x + 1$: $\ 3 + 1 = 4$ ✓", r"Check in $y = 7 - x$: $\ 7 - 3 = 4$ ✓"],
      num('(3, 4)', (3, 4)), size='xxl', fig=FIG_W1_CROSS, figw=38),
])

WEEKS[2] = dict(calc=False, qs=[
    Q(r"Find the gradient of the line through $(1, 2)$ and $(3, 6)$.", r"$2$",
      [r"Gradient $= \dfrac{\text{rise}}{\text{run}}$", r"$m = \dfrac{6 - 2}{3 - 1} = \dfrac{4}{2} = 2$"],
      num('Fraction(6 - 2, 3 - 1)', 2), level=1, size='m'),
    Q(r"Does the point $(-2, 5)$ lie on the line $y = -3x - 1$? Explain.", r"Yes",
      [r"Substitute $x = -2$: $\ -3(-2) - 1 = 6 - 1 = 5$", r"This matches $y = 5$, so the point is on the line."],
      num('int(-3*(-2) - 1 == 5)', 1, show=False), size='m'),
    Q(r"Find the gradient of the line shown.", r"$2$",
      [r"Use the two marked points, $(0, -1)$ and $(2, 3)$.", r"Rise $= 3 - (-1) = 4$ and run $= 2 - 0 = 2$",
       r"Gradient $= \dfrac{4}{2} = 2$"],
      num('Fraction(3 - (-1), 2 - 0)', 2), level=1, size='xxl', fig=FIG_W2_GRAD, figw=34),
    Q(r"Find the gradient of the line through $(-1, 4)$ and $(2, -2)$.", r"$-2$",
      [r"$m = \dfrac{-2 - 4}{2 - (-1)} = \dfrac{-6}{3} = -2$", r"(The line slopes down from left to right.)"],
      num('Fraction(-2 - 4, 2 - (-1))', -2), level=1, size='m'),
    Q(r"Complete the table of values for $y = 5 - 2x$. " + table([-2, -1, 0, 1, 2]), r"$y$: $9$, $7$, $5$, $3$, $1$",
      [r"$x = -2$: $\ y = 5 - 2(-2) = 9$", r"$x = -1$: $\ y = 5 - 2(-1) = 7$", r"$x = 0$: $\ y = 5$",
       r"$x = 1$: $\ y = 3$; $\ x = 2$: $\ y = 1$"],
      num('tuple(5 - 2*x for x in (-2, -1, 0, 1, 2))', (9, 7, 5, 3, 1), show=False, texts=['9$, $7$, $5$, $3$, $1']),
      size='l'),
    Q(r"Which two of these lines are parallel? Explain. $\quad y = 2x + 3$, $\quad y = 3x + 2$, $\quad y = 2x - 5$, $\quad y = -2x + 3$",
      r"$y = 2x + 3$ and $y = 2x - 5$",
      [r"Parallel lines have the same gradient.", r"The gradients are $2$, $3$, $2$ and $-2$.",
       r"$y = 2x + 3$ and $y = 2x - 5$ both have gradient $2$, so they are parallel."],
      num('1', 1, show=False, texts=['y = 2x + 3', 'y = 2x - 5']), level=1, size='l'),
])

WEEKS[3] = dict(calc=False, qs=[
    Q(r"State the gradient and the $y$-intercept of the line $y = 4x - 3$.", r"Gradient $4$, $y$-intercept $-3$",
      [r"In $y = mx + c$, $m$ is the gradient and $c$ is the $y$-intercept.", r"Here $m = 4$ and $c = -3$."],
      num('(4, -3)', (4, -3), show=False, texts=['4', '-3']), level=1, size='s'),
    Q(r"Write the equation of the line with gradient $-2$ and $y$-intercept $5$.", r"$y = -2x + 5$",
      [r"Use $y = mx + c$ with $m = -2$ and $c = 5$:", r"$y = -2x + 5$"], L(m=-2, c=5), level=1, size='s'),
    Q(r"Find the midpoint of the interval joining $(2, 4)$ and $(8, 8)$.", r"$(5, 6)$",
      [r"Average the $x$-values and the $y$-values.", r"$M = \left(\dfrac{2 + 8}{2}, \dfrac{4 + 8}{2}\right) = (5, 6)$"],
      num('(Fraction(2 + 8, 2), Fraction(4 + 8, 2))', (5, 6)), level=1, size='m'),
    Q(r"Find the midpoint of the interval joining $(-3, 1)$ and $(1, -5)$.", r"$(-1, -2)$",
      [r"$M = \left(\dfrac{-3 + 1}{2}, \dfrac{1 + (-5)}{2}\right) = (-1, -2)$"],
      num('(Fraction(-3 + 1, 2), Fraction(1 - 5, 2))', (-1, -2)), level=1, size='m'),
    Q(r"Find the $x$-intercept and the $y$-intercept of the line $y = 2x - 6$.", r"$x$-intercept $3$, $y$-intercept $-6$",
      [r"$y$-intercept: when $x$ is $0$, $\ y = 2(0) - 6 = -6$", r"$x$-intercept: when $y$ is $0$, $\ 0 = 2x - 6$, so $x = 3$"],
      num('(3, -6)', (3, -6), show=False, texts=['3', '-6'], subs={'x': 3}), level=1, size='m'),
    Q(r"Find the equation of the line shown.", r"$y = 2x + 1$",
      [r"The line crosses the $y$-axis at $1$, so $c = 1$.", r"From $(0, 1)$ to $(2, 5)$: rise $4$, run $2$, so $m = 2$.",
       r"$y = 2x + 1$"],
      L([(0, 1), (2, 5)]), level=1, size='xxl', fig=FIG_W3_LINE, figw=32),
])

WEEKS[4] = dict(calc=False, qs=[
    Q(r"Find the distance between $(1, 2)$ and $(4, 6)$.", r"$5$",
      [r"Draw a right-angled triangle: across $4 - 1 = 3$, up $6 - 2 = 4$.", r"$d = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$"],
      num('sqrt(3**2 + 4**2)', 5), level=1, size='m'),
    Q(r"Find the gradient of the line through $(-2, -3)$ and $(2, 9)$.", r"$3$",
      [r"$m = \dfrac{9 - (-3)}{2 - (-2)} = \dfrac{12}{4} = 3$"], num('Fraction(9 + 3, 2 + 2)', 3), level=1, size='m'),
    Q(r"A line has gradient $3$ and passes through $(0, 4)$. Write its equation.", r"$y = 3x + 4$",
      [r"$(0, 4)$ is on the $y$-axis, so the $y$-intercept is $4$.", r"$y = 3x + 4$"], L([(0, 4)], m=3), level=1, size='s'),
    Q(r"The point $(k, -5)$ lies on the line $y = 3x - 2$. Find $k$.", r"$k = -1$",
      [r"Substitute $x = k$ and $y = -5$: $\ -5 = 3k - 2$", r"$-3 = 3k$, so $k = -1$"],
      num('Fraction(-5 + 2, 3)', -1, subs={'k': -1}), level=1, size='m'),
    Q(r"Find the gradient of a line perpendicular to $y = \frac{1}{2}x + 3$.", r"$-2$",
      [r"Perpendicular gradients multiply to $-1$: $\ \frac{1}{2} \times m = -1$", r"$m = -2$"],
      num('-1 / Fraction(1, 2)', -2, subs={'m': -2}), level=1, size='m'),
    Q(r"Find the equation of the line through $(-1, 1)$ and $(2, 7)$.", r"$y = 2x + 3$",
      [r"Gradient: $m = \dfrac{7 - 1}{2 - (-1)} = \dfrac{6}{3} = 2$", r"Substitute $(2, 7)$ into $y = 2x + c$: $\ 7 = 4 + c$, so $c = 3$",
       r"$y = 2x + 3$"],
      L([(-1, 1), (2, 7)], subs={'c': 3}), level=2, size='l'),
])

WEEKS[5] = dict(calc=False, qs=[
    Q(r"Find the distance between $(-2, 3)$ and $(6, -3)$.", r"$10$",
      [r"Across: $6 - (-2) = 8$; down: $3 - (-3) = 6$", r"$d = \sqrt{8^2 + 6^2} = \sqrt{100} = 10$"],
      num('sqrt(8**2 + 6**2)', 10), level=1, size='m'),
    Q(r"Find the midpoint of the interval joining $(-4, 7)$ and $(6, -1)$.", r"$(1, 3)$",
      [r"$M = \left(\dfrac{-4 + 6}{2}, \dfrac{7 + (-1)}{2}\right) = (1, 3)$"],
      num('(Fraction(-4 + 6, 2), Fraction(7 - 1, 2))', (1, 3)), level=1, size='m'),
    Q(r"Find the gradient of the line through $(-3, 5)$ and $(5, 1)$.", r"$-\dfrac{1}{2}$",
      [r"$m = \dfrac{1 - 5}{5 - (-3)} = \dfrac{-4}{8} = -\dfrac{1}{2}$"], num('Fraction(1 - 5, 5 + 3)', '-1/2'), level=1, size='m'),
    Q(r"Find the equation of the line with gradient $3$ that passes through $(2, 5)$.", r"$y = 3x - 1$",
      [r"Use the point–gradient form: $\ y - 5 = 3(x - 2)$", r"$y - 5 = 3x - 6$", r"$y = 3x - 1$"],
      L([(2, 5)], m=3), level=2, size='m'),
    Q(r"Find the equation of the line shown.", r"$y = -\dfrac{3}{2}x + 3$",
      [r"The $y$-intercept is $3$.", r"From $(0, 3)$ to $(2, 0)$: rise $-3$, run $2$, so $m = -\dfrac{3}{2}$.",
       r"$y = -\dfrac{3}{2}x + 3$"],
      L([(0, 3), (2, 0)]), level=2, size='xxl', fig=FIG_W5_LINE, figw=34),
    Q(r"$M(2, -1)$ is the midpoint of the interval $AB$, where $A$ is $(-1, 4)$. Find the coordinates of $B$.", r"$B(5, -6)$",
      [r"From $A$ to $M$: $x$ goes up by $3$ and $y$ goes down by $5$.", r"$B$ is the same step again from $M$:",
       r"$B = (2 + 3, -1 - 5) = (5, -6)$", r"Check: $\left(\dfrac{-1 + 5}{2}, \dfrac{4 + (-6)}{2}\right) = (2, -1)$ ✓"],
      num('(2*2 - (-1), 2*(-1) - 4)', (5, -6)), level=2, size='l'),
])

WEEKS[6] = dict(calc=False, qs=[
    Q(r"Find the distance between $(-1, -2)$ and $(2, 2)$.", r"$5$",
      [r"Across: $2 - (-1) = 3$; up: $2 - (-2) = 4$", r"$d = \sqrt{3^2 + 4^2} = 5$"], num('sqrt(3**2 + 4**2)', 5), level=1, size='m'),
    Q(r"Find the equation of the line through $(-2, 3)$ and $(4, -3)$. Give your answer in general form.",
      r"$x + y - 1 = 0$",
      [r"$m = \dfrac{-3 - 3}{4 - (-2)} = \dfrac{-6}{6} = -1$", r"$y - 3 = -1(x + 2)$, so $y = -x + 1$",
       r"General form: $x + y - 1 = 0$"],
      L([(-2, 3), (4, -3)], form='general'), level=2, size='l'),
    Q(r"Find the equation of the line through the origin that is perpendicular to $y = \frac{1}{2}x + 4$.", r"$y = -2x$",
      [r"Perpendicular gradient: $\frac{1}{2} \times m = -1$, so $m = -2$", r"Through the origin, so $c = 0$: $\ y = -2x$"],
      L([(0, 0)], m=-2, subs={'m': -2}), level=2, size='m'),
    Q(r"Show that the points $A(0, 1)$, $B(2, 5)$ and $C(5, 11)$ are collinear (lie on one straight line).",
      r"$m_{AB} = m_{BC} = 2$ and $B$ is shared, so they are collinear",
      [r"$m_{AB} = \dfrac{5 - 1}{2 - 0} = 2$", r"$m_{BC} = \dfrac{11 - 5}{5 - 2} = 2$",
       r"$AB$ and $BC$ have the same gradient and share the point $B$, so $A$, $B$ and $C$ lie on one line."],
      num('Fraction(5 - 1, 2) - Fraction(11 - 5, 3)', 0, show=False), level=2, size='l'),
    Q(r"Find the perimeter of the triangle with vertices $P(1, 1)$, $Q(5, 1)$ and $R(1, 4)$.", r"$12$ units",
      [r"$PQ = 5 - 1 = 4$ (horizontal) and $PR = 4 - 1 = 3$ (vertical)", r"$QR = \sqrt{4^2 + 3^2} = 5$",
       r"Perimeter $= 4 + 3 + 5 = 12$ units"], num('4 + 3 + sqrt(4**2 + 3**2)', 12), level=1, size='l'),
    Q(r"A taxi fare is a fixed flagfall plus a charge per kilometre. A $4$ km trip costs $\$13.90$ and a $10$ km trip "
      r"costs $\$26.50$. Find a rule for the cost $C$ dollars of a $k$ km trip.", r"$C = 2.1k + 5.5$",
      [r"The extra $6$ km cost $\$26.50 - \$13.90 = \$12.60$, so each km costs $\$12.60 \div 6 = \$2.10$.",
       r"Flagfall: $\$13.90 - 4 \times \$2.10 = \$5.50$", r"$C = 2.1k + 5.5$"],
      num('Fraction(2650 - 1390, 600)', 2.1, also=[('Fraction(1390, 100) - 4 * Fraction(21, 10)', 5.5)]),
      level=2, size='l'),
])
