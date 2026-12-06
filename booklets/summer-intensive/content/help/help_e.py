"""Help Booklet section E: simplifying, substituting and algebraic fractions.
Stage 4: like terms, substitution, multiplying and dividing simple algebraic fractions (MA4-ALG-C-01). One star:
adding and subtracting with numerical denominators (MA5-ALG-C-01). Two stars: pronumeral denominators (MA5-ALG-P-01),
binomial numerators and simplifying by factorising (MA5-ALG-P-02)."""
from qlib import num

SECTION = dict(
    block='E', title='Algebra: simplify, substitute & algebraic fractions',
    ideas=[
        r"**Like terms** have exactly the same pronumerals with the same indices: $3x^2y$ and $-5x^2y$ are like terms, "
        r"but $3x^2y$ and $3xy^2$ are not.",
        r"Collect like terms by adding their coefficients. The sign in front of a term belongs to that term.",
        r"To substitute, replace each pronumeral with its value **in brackets**, then follow the order of operations.",
        r"Multiply algebraic fractions like number fractions: cancel common factors, then multiply. To divide, multiply "
        r"by the reciprocal.",
        r"★ To add or subtract algebraic fractions, first write them with a common denominator.",
        r"★★ Put a binomial numerator in brackets when you change the denominator. Factorise before you cancel, and "
        r"cancel only **factors**.",
    ],
    rules=[
        (r"Collecting like terms", r"ax + bx = (a + b)x", 0),
        (r"Multiplying terms", r"ax \times by = abxy", 0),
        (r"Multiplying fractions", r"\dfrac{a}{b} \times \dfrac{c}{d} = \dfrac{ac}{bd}", 0),
        (r"Adding fractions", r"\dfrac{x}{a} + \dfrac{x}{b} = \dfrac{bx + ax}{ab}", 1),
        (r"Cancelling a common factor", r"\dfrac{ka + kb}{k} = a + b", 2),
    ],
    mistakes=[
        (r"3x + 2y = 5xy", r"3x + 2y \text{ can't be simplified}", r"$3x$ and $2y$ are not like terms.", 'text'),
        (r"5a - 2a = 3", r"5a - 2a = 3a", r"Collecting like terms keeps the pronumeral."),
        (r"a = -3: \ a^2 = -3^2 = -9", r"a = -3: \ a^2 = (-3)^2 = 9", r"Substitute a negative number in brackets.",
         'text'),
        (r"\dfrac{x}{2} + \dfrac{x}{5} = \dfrac{2x}{7}", r"\dfrac{x}{2} + \dfrac{x}{5} = \dfrac{7x}{10}",
         r"★ Use a common denominator: $\dfrac{5x}{10} + \dfrac{2x}{10}$."),
        (r"\dfrac{x + 6}{6} = x + 1", r"\dfrac{x + 6}{6} = \dfrac{x}{6} + 1", r"★★ Cancel only factors: $6$ is not a "
         r"factor of the whole numerator $x + 6$."),
        (r"-\dfrac{x - 3}{4} = \dfrac{-x - 3}{4}", r"-\dfrac{x - 3}{4} = \dfrac{-x + 3}{4}", r"★★ The minus sign "
         r"applies to the whole numerator: $-(x - 3) = -x + 3$."),
    ],
    worked=dict(title=r"Simplify, or evaluate.", parts=[
        dict(q=r"7m - 3n - 2m + 5n", level=0, ans=r"5m + 2n", check=dict(kind='simplify'), steps=[
            r"Group the like terms:",
            r"$7m - 3n - 2m + 5n = 7m - 2m - 3n + 5n = 5m + 2n$"]),
        dict(q=r"Find the value of $3a^2 - 2b$ when $a = -2$ and $b = 5$.", level=0, ans=r"2",
             check=num('3 * (-2)**2 - 2 * 5', 2), steps=[
            r"$3(-2)^2 - 2(5) = 3 \times 4 - 10 = 12 - 10 = 2$"]),
        dict(q=r"\dfrac{6a}{5} \times \dfrac{10}{9a}", level=0, ans=r"\dfrac{4}{3}", check=dict(kind='simplify'), steps=[
            r"Cancel first: $6$ and $9$ share $3$, $\ 10$ and $5$ share $5$, and $a$ cancels.",
            r"$\dfrac{2}{1} \times \dfrac{2}{3} = \dfrac{4}{3}$"]),
        dict(q=r"\dfrac{2x}{3} - \dfrac{x}{4}", level=1, ans=r"\dfrac{5x}{12}", check=dict(kind='simplify'), steps=[
            r"Common denominator $12$:",
            r"$\dfrac{2x}{3} - \dfrac{x}{4} = \dfrac{8x}{12} - \dfrac{3x}{12} = \dfrac{5x}{12}$"]),
        dict(q=r"\dfrac{x + 2}{3} + \dfrac{x - 1}{2}", level=2, ans=r"\dfrac{5x + 1}{6}", check=dict(kind='simplify'),
             steps=[
            r"Common denominator $6$, with each numerator in brackets:",
            r"$\dfrac{2(x + 2)}{6} + \dfrac{3(x - 1)}{6} = \dfrac{2x + 4 + 3x - 3}{6} = \dfrac{5x + 1}{6}$"]),
        dict(q=r"\dfrac{4x^2 - 8x}{4x}", level=2, ans=r"x - 2", check=dict(kind='simplify'), steps=[
            r"Factorise the numerator: $\ 4x^2 - 8x = 4x(x - 2)$",
            r"Cancel the common factor $4x$: $\ \dfrac{4x(x - 2)}{4x} = x - 2$"]),
    ]),
    scaffold=dict(q=r"Simplify $\dfrac{3a}{4} + \dfrac{a}{6}$.", level=1, steps=[
        r"**Step 1** The lowest common denominator of $4$ and $6$ is $\blank{1.6}$.",
        r"**Step 2** $\quad \dfrac{3a}{4} = \dfrac{\blank{1.6}}{12} \quad$ and $\quad \dfrac{a}{6} = "
        r"\dfrac{\blank{1.6}}{12}$",
        r"**Step 3** Add the numerators: $\quad \dfrac{3a}{4} + \dfrac{a}{6} = \blank{2.4}$",
    ], answer=r"$\dfrac{11a}{12}$", fills=[r"12", r"9a", r"2a", r"\dfrac{11a}{12}"],
       check=dict(kind='simplify', expr=r"\dfrac{3a}{4} + \dfrac{a}{6}", ans=r"\dfrac{11a}{12}")),
    checks=[
        dict(q=r"Simplify $\dfrac{4xy \times 3x}{6y}$.", ans=r"$2x^2$", level=0,
             check=dict(kind='simplify', expr=r"\dfrac{4xy \times 3x}{6y}", ans=r"2x^2")),
        dict(q=r"Find the value of $\dfrac{p^2 - q}{2q}$ when $p = -3$ and $q = 4$.", ans=r"$\dfrac{5}{8}$", level=0,
             check=num('Fraction((-3)**2 - 4, 2 * 4)', '5/8')),
        dict(q=r"Simplify $\dfrac{2}{x} + \dfrac{3}{2x}$.", ans=r"$\dfrac{7}{2x}$", level=2,
             check=dict(kind='simplify', expr=r"\dfrac{2}{x} + \dfrac{3}{2x}", ans=r"\dfrac{7}{2x}")),
    ],
)
