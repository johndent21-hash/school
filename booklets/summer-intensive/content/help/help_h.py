"""Help Booklet section H: equations, formulas and changing the subject.
Stage 4: up to two steps (including pronumerals on both sides), ax^2 = c, substituting into formulas (MA4-EQU-C-01).
One star: up to three steps (so 5x - 7 = 2x + 11), grouping symbols, one algebraic fraction (MA5-EQU-C-01). Two stars: two or more fractions and changing
the subject (MA5-EQU-P-02)."""
from qlib import num

SECTION = dict(
    block='H', title='Equations, formulas & changing the subject',
    ideas=[
        r"An equation is like a balance: whatever you do to one side, you must do to the other side.",
        r"Undo the operations in reverse order. For $3x - 4 = 11$: add $4$ first, then divide by $3$.",
        r"With pronumerals on both sides, first collect them on one side, for example by subtracting the smaller "
        r"$x$-term from both sides.",
        r"Check a solution by substituting it into the **original** equation: both sides must be equal.",
        r"$x^2 = 49$ has two solutions, $x = 7$ or $x = -7$, written $x = \pm 7$.",
        r"★ Expand any brackets first. With one fraction, multiply both sides by its denominator. ★★ With two or more "
        r"fractions, multiply **every** term by the lowest common denominator. Change the subject of a formula with the "
        r"same steps as solving an equation.",
    ],
    rules=[
        (r"Undo adding", r"x + a = b \ \Rightarrow\ x = b - a", 0, 'formula'),
        (r"Undo multiplying", r"ax = b \ \Rightarrow\ x = \dfrac{b}{a}", 0, 'formula'),
        (r"Squares", r"x^2 = c \ \Rightarrow\ x = \pm\sqrt{c} \quad (c > 0)", 0, 'formula'),
        (r"One fraction", r"\dfrac{x + a}{b} = c \ \Rightarrow\ x + a = bc", 1, 'formula'),
        (r"Changing the subject", r"A = lw \ \Rightarrow\ w = \dfrac{A}{l}", 2, 'formula'),
    ],
    mistakes=[
        (r"3x + 4 = 25 \Rightarrow 3x = 29", r"3x + 4 = 25 \Rightarrow 3x = 21", r"Subtract $4$ from both sides: "
         r"$25 - 4 = 21$."),
        (r"9 - x = 4 \Rightarrow x = -5", r"9 - x = 4 \Rightarrow x = 5", r"Add $x$ to both sides: $9 = 4 + x$. "
         r"Check: $9 - 5 = 4$ ✓"),
        (r"x^2 = 36 \Rightarrow x = 6", r"x^2 = 36 \Rightarrow x = \pm 6", r"$(-6)^2 = 36$ too, so there are two "
         r"solutions."),
        (r"3(x - 2) = 12 \Rightarrow 3x - 2 = 12", r"3(x - 2) = 12 \Rightarrow 3x - 6 = 12", r"★ Multiply both terms "
         r"in the bracket by $3$."),
        (r"\dfrac{x}{3} + \dfrac{x}{6} = 5 \Rightarrow 2x + x = 5", r"\dfrac{x}{3} + \dfrac{x}{6} = 5 \Rightarrow "
         r"2x + x = 30", r"★★ Multiply **every** term by $6$, including the $5$."),
    ],
    worked=dict(title=r"Solve, and check your answer.", parts=[
        dict(q=r"5x - 7 = 2x + 11", level=1, ans=r"x = 6", check=dict(kind='solve', var='x'), steps=[
            r"Subtract $2x$ from both sides: $\ 3x - 7 = 11$",
            r"Add $7$ to both sides: $\ 3x = 18$",
            r"Divide both sides by $3$: $\ x = 6$",
            r"Check: $\ 5(6) - 7 = 23$ and $2(6) + 11 = 23$ ✓"]),
        dict(q=r"I think of a number, multiply it by $4$ and subtract $9$. The answer is $27$. Find the number.",
             level=0, ans=r"9", check=num('Fraction(27 + 9, 4)', 9, subs={'n': 9}), steps=[
            r"Let the number be $n$: $\ 4n - 9 = 27$",
            r"$4n = 36$, so $n = 9$",
            r"Check: $\ 4 \times 9 - 9 = 27$ ✓"]),
        dict(q=r"4(x - 3) = 2(x + 5)", level=1, ans=r"x = 11", check=dict(kind='solve', var='x'), steps=[
            r"Expand: $\ 4x - 12 = 2x + 10$",
            r"Subtract $2x$: $\ 2x - 12 = 10$",
            r"Add $12$: $\ 2x = 22$, so $x = 11$"]),
        dict(q=r"\dfrac{2x + 1}{3} = 5", level=1, ans=r"x = 7", check=dict(kind='solve', var='x'), steps=[
            r"Multiply both sides by $3$: $\ 2x + 1 = 15$",
            r"$2x = 14$, so $x = 7$"]),
        dict(q=r"\dfrac{x}{4} - \dfrac{x}{6} = 2", level=2, ans=r"x = 24", check=dict(kind='solve', var='x'), steps=[
            r"Multiply every term by $12$, the lowest common denominator: $\ 3x - 2x = 24$",
            r"$x = 24$",
            r"Check: $\ \dfrac{24}{4} - \dfrac{24}{6} = 6 - 4 = 2$ ✓"]),
        dict(q=r"Make $t$ the subject of $v = u + at$.", level=2, ans=r"t = \dfrac{v - u}{a}",
             check=dict(kind='subject', var='t'), steps=[
            r"Subtract $u$ from both sides: $\ v - u = at$",
            r"Divide both sides by $a$: $\ t = \dfrac{v - u}{a}$"]),
    ]),
    scaffold=dict(q=r"Solve $3(2x - 7) = 4x + 1$.", level=1, steps=[
        r"**Step 1** Expand the brackets: $\quad 6x - \blank{1.2} = 4x + 1$",
        r"**Step 2** Subtract $4x$ from both sides: $\quad \blank{1.2}x - 21 = 1$",
        r"**Step 3** Add $21$ to both sides: $\quad 2x = \blank{1.6}$",
        r"**Step 4** Divide both sides by $2$: $\quad x = \blank{1.2}$",
        r"**Step 5** Check: $\quad 3(2 \times \blank{1.2} - 7) = \blank{1.6} \quad$ and $\quad 4 \times \blank{1.2} + 1 "
        r"= \blank{1.6}$ ✓",
    ], answer=r"$x = 11$", fills=[r"21", r"2", r"22", r"11", r"11", r"45", r"11", r"45"], at={'x': 11},
       check=dict(kind='solve', expr=r"3(2x - 7) = 4x + 1", ans=r"x = 11", var='x')),
    checks=[
        dict(q=r"Solve $\dfrac{m}{5} + 3 = 7$.", ans=r"$m = 20$", level=0,
             check=dict(kind='solve', expr=r"\dfrac{m}{5} + 3 = 7", ans=r"m = 20", var='m')),
        dict(q=r"Solve $2x^2 = 72$.", ans=r"$x = \pm 6$", level=0,
             check=dict(kind='solve', expr=r"2x^2 = 72", ans=r"x = \pm 6", var='x')),
        dict(q=r"Use $A = \dfrac{1}{2}bh$ to find $h$ when $A = 30$ and $b = 12$.", ans=r"$h = 5$", level=0,
             check=num('Fraction(2 * 30, 12)', 5)),
        dict(q=r"Make $x$ the subject of $y = \dfrac{5x + 3}{2}$.", ans=r"$x = \dfrac{2y - 3}{5}$", level=2,
             check=dict(kind='subject', expr=r"y = \dfrac{5x + 3}{2}", ans=r"x = \dfrac{2y - 3}{5}", var='x')),
    ],
)
