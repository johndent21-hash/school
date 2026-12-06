"""Help Booklet section J: geometry and pre-trigonometry.
Stage 4: angle relationships and parallel lines (MA4-ANG-C-01), triangles and quadrilaterals (MA4-GEO-C-01),
Pythagoras' theorem (MA4-PYT-C-01). One star: similar figures (MA5-GEO-C-01) and the trigonometric ratios
(MA5-TRG-C-01)."""
from qlib import num
from j import parallel, sim_pair, trig_tri, DEG

SECTION = dict(
    block='J', title='Geometry & pre-trigonometry',
    ideas=[
        r"Angles on a straight line add to $180^\circ$, angles at a point add to $360^\circ$, and vertically opposite "
        r"angles are equal.",
        r"When a transversal crosses parallel lines, **corresponding** angles are equal, **alternate** angles are equal "
        r"and **co-interior** angles add to $180^\circ$. Give a reason for every angle you find.",
        r"The angles of a triangle add to $180^\circ$, and of a quadrilateral to $360^\circ$. An exterior angle of a "
        r"triangle equals the sum of the two interior opposite angles.",
        r"**Pythagoras' theorem**: in a right-angled triangle, $c^2 = a^2 + b^2$, where $c$ is the **hypotenuse**: "
        r"the longest side, opposite the right angle.",
        r"★ **Similar** figures have equal matching angles, and their matching sides are all in the same ratio, the "
        r"**scale factor**.",
        r"★ For the angle $\theta$ in a right-angled triangle: $\ \sin\theta = \dfrac{\text{opposite}}{\text{hypotenuse}}$, "
        r"$\ \cos\theta = \dfrac{\text{adjacent}}{\text{hypotenuse}}$, $\ \tan\theta = "
        r"\dfrac{\text{opposite}}{\text{adjacent}}$.",
    ],
    rules=[
        (r"Pythagoras' theorem", r"c^2 = a^2 + b^2", 0, 'formula'),
        (r"Angle sum of a triangle", r"\angle A + \angle B + \angle C = 180^\circ", 0, 'formula'),
        (r"Exterior angle of a triangle", r"\text{exterior angle} = \text{sum of the interior opposite angles}", 0,
         'formula'),
        (r"Scale factor", r"k = \dfrac{\text{side in the image}}{\text{matching side in the original}}", 1, 'formula'),
        (r"Trigonometric ratios", r"\sin\theta = \dfrac{O}{H}, \quad \cos\theta = \dfrac{A}{H}, \quad "
         r"\tan\theta = \dfrac{O}{A}", 1, 'formula'),
    ],
    mistakes=[
        (r"x^2 = 8^2 + 17^2", r"17^2 = 8^2 + x^2", r"When $17$ is the hypotenuse, it goes on its own: the hypotenuse is "
         r"the longest side.", 'text'),
        (r"c = 6 + 8 = 14", r"c = \sqrt{6^2 + 8^2} = 10", r"Square, add, then take the square root. The lengths do "
         r"not simply add.", 'text'),
        (r"\text{co-interior angles are equal}", r"\text{co-interior angles add to } 180^\circ", r"Alternate and "
         r"corresponding angles are equal; co-interior angles add to $180^\circ$.", 'text'),
        (r"2 \to 5 \text{ is } {+3}, \text{ so } 4 \to 7", r"2 \to 5 \text{ is } {\times 2.5}, \text{ so } 4 \to 10",
         r"★ Similar figures are enlargements: multiply by the scale factor; don't add.", 'text'),
        (r"\tan\theta = \dfrac{\text{adjacent}}{\text{opposite}}", r"\tan\theta = \dfrac{\text{opposite}}{\text{adjacent}}",
         r"★ TOA: $\tan$ is opposite over adjacent.", 'text'),
    ],
    worked=dict(title=r"Find each unknown, giving reasons.", parts=[
        dict(q=r"The lines marked with arrows are parallel. Find $x$.", level=0, ans=r"x = 108",
             check=num('180 - 72', 108, subs={'x': 108}), figw=34,
             fig=parallel(72, [('P', '+x', 'up', '72' + DEG, 72), ('Q', '+x', 'down', 'x' + DEG, 108)], w=34, h=26,
                          gap=4.8, r=2.3), steps=[
            r"The marked angles are co-interior angles on parallel lines, so they add to $180^\circ$.",
            r"$x + 72 = 180$, so $x = 108$"]),
        dict(q=r"In $\triangle ABC$, $\angle A = 48^\circ$ and $\angle B = 67^\circ$. Find $\angle C$.", level=0,
             ans=r"65^\circ", check=num('180 - 48 - 67', 65), steps=[
            r"$\angle C = 180^\circ - 48^\circ - 67^\circ = 65^\circ$ (angle sum of a triangle)"]),
        dict(q=r"A rectangular gate is $1.2$ m high and $1.6$ m wide. Find the length of its diagonal brace.", level=0,
             ans=r"2 \text{ m}", check=num('math.sqrt(1.2**2 + 1.6**2)', 2, subs={'d': 2}), steps=[
            r"The brace is the hypotenuse of a right-angled triangle.",
            r"$d^2 = 1.2^2 + 1.6^2 = 1.44 + 2.56 = 4$",
            r"$d = \sqrt{4} = 2$ m"]),
        dict(q=r"The two triangles are similar. Find $x$.", level=1, ans=r"x = 10.5", check=num('6 * Fraction(7, 4)', 10.5),
             figw=38, fig=sim_pair((6, 5, 4), 1.75, {'AB': ('4', 4), 'BC': ('6', 6)}, {'AB': ('7', 7), 'BC': ('x', 10.5)},
                                   w=38, h=24), steps=[
            r"Matching sides $4$ and $7$ give the scale factor $\dfrac{7}{4} = 1.75$.",
            r"$x = 6 \times 1.75 = 10.5$"]),
        dict(q=r"Write $\sin\theta$, $\cos\theta$ and $\tan\theta$ as fractions in simplest form.", level=1,
             ans=r"\sin\theta = \dfrac{4}{5}, \ \cos\theta = \dfrac{3}{5}, \ \tan\theta = \dfrac{4}{3}",
             check=num('Fraction(8, 10)', '4/5', also=[('Fraction(6, 10)', '3/5'), ('Fraction(8, 6)', '4/3')]),
             figw=26, fig=trig_tri(6, 8, [('6', 6), ('8', 8), ('10', 10)], w=26, h=28), steps=[
            r"Opposite $= 8$, adjacent $= 6$, hypotenuse $= 10$",
            r"$\sin\theta = \dfrac{8}{10} = \dfrac{4}{5}$",
            r"$\cos\theta = \dfrac{6}{10} = \dfrac{3}{5}$",
            r"$\tan\theta = \dfrac{8}{6} = \dfrac{4}{3}$"]),
    ]),
    scaffold=dict(q=r"A right-angled triangle has a hypotenuse of $26$ cm and another side of $24$ cm. Find the third "
                    r"side, $x$ cm.", level=0, steps=[
        r"**Step 1** The hypotenuse is the longest side: $\ \blank{1.6}$ cm.",
        r"**Step 2** Pythagoras' theorem: $\quad x^2 + 24^2 = \blank{1.6}^2$",
        r"**Step 3** $\quad x^2 = 676 - \blank{1.6} = \blank{1.6}$",
        r"**Step 4** $\quad x = \sqrt{\blank{1.6}} = \blank{1.2}$",
    ], answer=r"$x = 10$", fills=[r"26", r"26", r"576", r"100", r"100", r"10"], at={'x': 10},
       check=num('math.sqrt(26**2 - 24**2)', 10, subs={'x': 10})),
    checks=[
        dict(q=r"Two angles on a straight line are $3x^\circ$ and $(x + 20)^\circ$. Find $x$.", ans=r"$x = 40$", level=0,
             check=num('Fraction(180 - 20, 4)', 40)),
        dict(q=r"Is a triangle with sides $9$ cm, $40$ cm and $41$ cm right-angled? Explain.",
             ans=r"Yes: $9^2 + 40^2 = 1681 = 41^2$", level=0, check=num('int(9**2 + 40**2 == 41**2)', 1, show=False)),
        dict(q=r"A $1.8$ m tall person casts a $2.4$ m shadow. At the same time, a flagpole casts a $10$ m shadow. How "
               r"tall is the flagpole?", ans=r"$7.5$ m", level=1, check=num('Fraction(18, 10) * 10 / Fraction(24, 10)', 7.5)),
        dict(q=r"In $\triangle XYZ$, $\angle Y = 90^\circ$, $XY = 7$, $YZ = 24$ and $XZ = 25$. Find $\tan X$.",
             ans=r"$\tan X = \dfrac{24}{7}$", level=1, check=num('Fraction(24, 7)', '24/7')),
    ],
)
