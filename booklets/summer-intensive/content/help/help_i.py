"""Help Booklet section I: linear relationships.
Stage 4: tables of values, rules, points on lines (MA4-LIN-C-01). One star: gradient, midpoint, distance
(MA5-LIN-C-01); y = mx + c, parallel and perpendicular lines (MA5-LIN-C-02). Two stars: the point-gradient form and
the line through two points (MA5-LIN-P-01)."""
from qlib import num

SECTION = dict(
    block='I', title='Linear relationships',
    ideas=[
        r"A table of values lists pairs $(x, y)$. If $y$ changes by the same amount each time $x$ goes up by $1$, the "
        r"graph is a straight line.",
        r"A point lies on a line when its coordinates make the equation true: substitute them to check.",
        r"★ Gradient $= \dfrac{\text{rise}}{\text{run}}$. A line sloping up from left to right has a positive gradient; "
        r"a line sloping down has a negative gradient.",
        r"★ In $y = mx + c$, $m$ is the gradient and $c$ is the $y$-intercept.",
        r"★ Parallel lines have equal gradients. Perpendicular lines have gradients that multiply to $-1$.",
        r"★★ For the line through two points, find the gradient first, then use $y - y_1 = m(x - x_1)$ with one of the "
        r"points.",
    ],
    rules=[
        (r"Gradient", r"m = \dfrac{y_2 - y_1}{x_2 - x_1}", 1, 'formula'),
        (r"Midpoint", r"M = \left(\dfrac{x_1 + x_2}{2},\ \dfrac{y_1 + y_2}{2}\right)", 1, 'formula'),
        (r"Distance", r"d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}", 1, 'formula'),
        (r"Gradient–intercept form", r"y = mx + c", 1, 'formula'),
        (r"Perpendicular gradients", r"m_1 \times m_2 = -1", 1, 'formula'),
        (r"Point–gradient form", r"y - y_1 = m(x - x_1)", 2, 'formula'),
    ],
    mistakes=[
        (r"(4, 1): \ 4 \text{ up}, \ 1 \text{ across}", r"(4, 1): \ 4 \text{ across}, \ 1 \text{ up}",
         r"The $x$-coordinate comes first: across, then up.", 'text'),
        (r"m = \dfrac{x_2 - x_1}{y_2 - y_1}", r"m = \dfrac{y_2 - y_1}{x_2 - x_1}", r"★ Rise over run: the change in $y$ "
         r"goes on top.", 'text'),
        (r"m = \dfrac{-4 - 2}{1 - 3} = 3", r"m = \dfrac{-4 - 2}{3 - 1} = -3", r"★ For $(1, 2)$ and $(3, -4)$: subtract "
         r"in the same order on the top and the bottom.", 'text'),
        (r"y = 3 - 2x: \ m = 3", r"y = 3 - 2x: \ m = -2", r"★ The gradient is the number multiplying $x$, sign "
         r"included.", 'text'),
        (r"\perp \text{ to } y = 2x + 1: \ m = -2", r"\perp \text{ to } y = 2x + 1: \ m = -\dfrac{1}{2}",
         r"★ Perpendicular gradients multiply to $-1$: $\ 2 \times \left(-\dfrac{1}{2}\right) = -1$.", 'text'),
    ],
    worked=dict(title=r"Show your working.", parts=[
        dict(q=r"Find the rule linking $x$ and $y$: $\ \begin{array}{c|cccc} x & 0 & 1 & 2 & 3 \\ \hline y & 5 & 7 & 9 & "
               r"11 \end{array}$", level=0, ans=r"y = 2x + 5",
             check=dict(kind='custom', name='line', pts=[(0, 5), (1, 7), (2, 9), (3, 11)]), steps=[
            r"Each time $x$ goes up by $1$, $y$ goes up by $2$, so the rule is $y = 2x + \ldots$",
            r"When $x = 0$, $y = 5$, so the rule is $y = 2x + 5$.",
            r"Check: when $x = 3$, $\ y = 2 \times 3 + 5 = 11$ ✓"]),
        dict(q=r"Find the gradient of the line through $A(-1, 3)$ and $B(3, 11)$.", level=1, ans=r"2",
             check=num('Fraction(11 - 3, 3 - (-1))', 2), steps=[
            r"$m = \dfrac{11 - 3}{3 - (-1)} = \dfrac{8}{4} = 2$"]),
        dict(q=r"Find the midpoint of $AB$.", level=1, ans=r"(1, 7)",
             check=num('(Fraction(-1 + 3, 2), Fraction(3 + 11, 2))', (1, 7)), steps=[
            r"$M = \left(\dfrac{-1 + 3}{2}, \dfrac{3 + 11}{2}\right) = (1, 7)$"]),
        dict(q=r"Find the length of $AB$, correct to $1$ decimal place.", level=1, ans=r"8.9",
             check=num('round(math.sqrt(80), 1)', 8.9), steps=[
            r"$d = \sqrt{(3 - (-1))^2 + (11 - 3)^2} = \sqrt{16 + 64} = \sqrt{80}$",
            r"$\sqrt{80} \approx 8.9$"]),
        dict(q=r"Find the gradient of a line perpendicular to $AB$.", level=1, ans=r"-\dfrac{1}{2}",
             check=num('Fraction(-1, 2)', '-1/2', subs={'m': '-1/2'}), steps=[
            r"$AB$ has gradient $2$, and perpendicular gradients multiply to $-1$:",
            r"$2 \times m = -1$, so $m = -\dfrac{1}{2}$"]),
        dict(q=r"Find the equation of the line $AB$.", level=2, ans=r"y = 2x + 5",
             check=dict(kind='custom', name='line', pts=[(-1, 3), (3, 11)]), steps=[
            r"$m = 2$, and the line passes through $A(-1, 3)$:",
            r"$y - 3 = 2(x - (-1))$",
            r"$y - 3 = 2x + 2$, so $y = 2x + 5$",
            r"It is the line from (a)! Check with $B$: $\ 2 \times 3 + 5 = 11$ ✓"]),
    ]),
    scaffold=dict(q=r"Write $2y = 6x - 8$ in the form $y = mx + c$. State the gradient and the $y$-intercept.", level=1,
                  steps=[
        r"**Step 1** Divide every term by $2$: $\quad y = \blank{1.2}x - \blank{1.2}$",
        r"**Step 2** The gradient is $m = \blank{1.6}$.",
        r"**Step 3** The $y$-intercept is $c = \blank{1.6}$.",
    ], answer=r"$y = 3x - 4$; gradient $3$, $y$-intercept $-4$", fills=[r"3", r"4", r"3", r"-4"],
       at={'y': '3*x - 4', 'm': 3, 'c': -4},
       check=dict(kind='custom', name='line', pts=[(0, -4), (1, -1)], ans=r"y = 3x - 4")),
    checks=[
        dict(q=r"For $y = 4 - x$, find $y$ when $x = -1$, $0$, $1$ and $2$.", ans=r"$5$, $4$, $3$, $2$", level=0,
             check=num('[4 - x for x in (-1, 0, 1, 2)]', (5, 4, 3, 2), show=False, texts=['5,4,3,2'])),
        dict(q=r"Find the gradient of the line through $(-2, 7)$ and $(4, -5)$.", ans=r"$-2$", level=1,
             check=num('Fraction(-5 - 7, 4 - (-2))', -2)),
        dict(q=r"Find the equation of the line with gradient $-3$ that passes through $(1, 4)$.", ans=r"$y = -3x + 7$",
             level=2, check=dict(kind='custom', name='line', pts=[(1, 4)], m=-3, ans=r"y = -3x + 7")),
    ],
)
