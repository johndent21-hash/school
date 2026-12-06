"""Help Booklet section F: expanding.
Stage 4: the distributive law (MA4-ALG-C-01). One star: negative terms outside the bracket and binomial products
(MA5-ALG-C-01). Two stars: special products (MA5-ALG-P-02)."""

SECTION = dict(
    block='F', title='Expanding',
    ideas=[
        r"To **expand**, multiply every term inside the bracket by the term outside: $\ a(b + c) = ab + ac$.",
        r"After expanding, collect like terms to simplify.",
        r"★ A negative term outside the bracket changes the sign of every term inside: $\ -4(x - 3) = -4x + 12$.",
        r"★ **Binomial product**: multiply each term in the first bracket by each term in the second. That gives four "
        r"products; then collect like terms.",
        r"★★ **Special products**: learn the patterns for $(a + b)^2$, $(a - b)^2$ and $(a + b)(a - b)$. Note that "
        r"$(a + b)^2 \ne a^2 + b^2$.",
        r"Check an expansion by substituting a number such as $x = 2$ into the question and into your answer: they "
        r"must agree.",
    ],
    rules=[
        (r"Distributive law", r"a(b + c) = ab + ac", 0),
        (r"Negative term outside", r"-a(b - c) = -ab + ac", 1),
        (r"Binomial product", r"(a + b)(c + d) = ac + ad + bc + bd", 1),
        (r"Perfect square", r"(a + b)^2 = a^2 + 2ab + b^2", 2),
        (r"Perfect square", r"(a - b)^2 = a^2 - 2ab + b^2", 2),
        (r"Difference of two squares", r"(a + b)(a - b) = a^2 - b^2", 2),
    ],
    mistakes=[
        (r"5(y + 2) = 5y + 2", r"5(y + 2) = 5y + 10", r"Multiply **every** term in the bracket by $5$."),
        (r"a(a + 7) = a^2 + 7", r"a(a + 7) = a^2 + 7a", r"The $7$ is multiplied by $a$ as well."),
        (r"-2(x - 5) = -2x - 10", r"-2(x - 5) = -2x + 10", r"★ $(-2) \times (-5) = +10$."),
        (r"(x + 3)(x - 2) = x^2 - 6", r"(x + 3)(x - 2) = x^2 + x - 6", r"★ There are four products: "
         r"$x^2 - 2x + 3x - 6$."),
        (r"(x + 5)^2 = x^2 + 25", r"(x + 5)^2 = x^2 + 10x + 25", r"★★ $(x + 5)^2 = (x + 5)(x + 5)$. Don't forget the "
         r"middle term, $2 \times 5 \times x = 10x$."),
    ],
    worked=dict(title=r"Expand and simplify.", parts=[
        dict(q=r"4(2x - 3) + 5x", level=0, ans=r"13x - 12", check=dict(kind='expand'), steps=[
            r"$4(2x - 3) + 5x = 8x - 12 + 5x = 13x - 12$"]),
        dict(q=r"3(a + 2) - 2(a - 4)", level=1, ans=r"a + 14", check=dict(kind='expand'), steps=[
            r"$3(a + 2) = 3a + 6$ and $-2(a - 4) = -2a + 8$",
            r"$3a + 6 - 2a + 8 = a + 14$"]),
        dict(q=r"(2x + 3)(x - 4)", level=1, ans=r"2x^2 - 5x - 12", check=dict(kind='expand'), steps=[
            r"Four products: $\ (2x + 3)(x - 4) = 2x^2 - 8x + 3x - 12$",
            r"Collect like terms: $\ 2x^2 - 8x + 3x - 12 = 2x^2 - 5x - 12$"]),
        dict(q=r"(3k - 4)^2", level=2, ans=r"9k^2 - 24k + 16", check=dict(kind='expand'), steps=[
            r"Square the first term, subtract twice the product of the terms, add the square of the last term:",
            r"$(3k - 4)^2 = (3k)^2 - 2 \times 3k \times 4 + 4^2 = 9k^2 - 24k + 16$"]),
        dict(q=r"(x + 4)(x - 4) - (x - 1)^2", level=2, ans=r"2x - 17", check=dict(kind='expand'), steps=[
            r"$(x + 4)(x - 4) = x^2 - 16$ and $(x - 1)^2 = x^2 - 2x + 1$",
            r"$x^2 - 16 - (x^2 - 2x + 1) = x^2 - 16 - x^2 + 2x - 1 = 2x - 17$"]),
    ]),
    scaffold=dict(q=r"Expand and simplify $(x + 5)(x - 3)$.", level=1, steps=[
        r"**Step 1** First terms: $\quad x \times x = \blank{1.6}$",
        r"**Step 2** Outer terms: $\quad x \times (-3) = \blank{1.6}$",
        r"**Step 3** Inner terms: $\quad 5 \times x = \blank{1.6}$",
        r"**Step 4** Last terms: $\quad 5 \times (-3) = \blank{1.6}$",
        r"**Step 5** Add, and collect like terms: $\quad (x + 5)(x - 3) = \blank{5}$",
    ], answer=r"$x^2 + 2x - 15$", fills=[r"x^2", r"-3x", r"5x", r"-15", r"x^2 + 2x - 15"],
       check=dict(kind='expand', expr=r"(x + 5)(x - 3)", ans=r"x^2 + 2x - 15")),
    checks=[
        dict(q=r"Expand and simplify $2(3x + 1) + 4(x - 2)$.", ans=r"$10x - 6$", level=0,
             check=dict(kind='expand', expr=r"2(3x + 1) + 4(x - 2)", ans=r"10x - 6")),
        dict(q=r"Expand $-3(2p - 7)$.", ans=r"$-6p + 21$", level=1,
             check=dict(kind='expand', expr=r"-3(2p - 7)", ans=r"-6p + 21")),
        dict(q=r"Expand $(2y + 5)^2$.", ans=r"$4y^2 + 20y + 25$", level=2,
             check=dict(kind='expand', expr=r"(2y + 5)^2", ans=r"4y^2 + 20y + 25")),
    ],
)
