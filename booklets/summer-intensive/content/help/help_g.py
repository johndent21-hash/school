"""Help Booklet section G: factorising with common factors (the reverse of expanding one bracket).

Scope (user's decision): common factors only, rising to a negative HCF at most. No grouping in pairs,
difference of two squares or trinomials. HCFs with indices and negative HCFs are Stage 5 path content
(MA5-ALG-P-01), so they carry two stars.
"""

SECTION = dict(
    block='G', title='Factorising with common factors',
    ideas=[
        r"Factorising is the reverse of expanding. $3(x + 5)$ expands to $3x + 15$, so $3x + 15$ factorises to $3(x + 5)$.",
        r"Find the **highest common factor (HCF)** of the terms: the biggest number that divides every term, times every pronumeral that every term shares.",
        r"Write the HCF outside the bracket. Inside, write what each term becomes when you divide it by the HCF.",
        r"Check every answer by expanding it. You should get back what you started with.",
        r"★★ If the first term is negative, take out a **negative** HCF. Every sign inside the bracket changes.",
    ],
    rules=[
        (r"Two terms", r"ab + ac = a(b + c)", 0),
        (r"Three terms", r"ab - ac + ad = a(b - c + d)", 0),
        (r"A term that is all HCF", r"ab + a = a(b + 1)", 0),
        (r"Negative HCF", r"-ab - ac = -a(b + c)", 2),
        (r"Negative HCF", r"-ab + ac = -a(b - c)", 2),
    ],
    mistakes=[
        (r"12x + 18 = 2(6x + 9)", r"12x + 18 = 6(2x + 3)", r"Take out the **highest** common factor: $6$, not $2$."),
        (r"6x + 3 = 3(2x)", r"6x + 3 = 3(2x + 1)", r"A term that is all HCF leaves a $1$ behind."),
        (r"6xy - 9x = 3(2xy - 3x)", r"6xy - 9x = 3x(2y - 3)", r"Look for a common pronumeral as well as a common number."),
        (r"5a^2 - 10a = 5(a^2 - 2a)", r"5a^2 - 10a = 5a(a - 2)", r"★★ Both terms contain $a$, so $a$ is part of the HCF."),
        (r"-4x + 8 = -4(x + 2)", r"-4x + 8 = -4(x - 2)", r"★★ With a negative HCF, every sign inside the bracket changes."),
    ],
    worked=dict(title=r"Factorise fully.", parts=[
        dict(q=r"6x + 15", level=0, ans=r"3(2x + 5)", steps=[
            r"The HCF of $6$ and $15$ is $3$.",
            r"$6x + 15 = 3(2x + 5)$",
            r"Check: $3 \times 2x + 3 \times 5 = 6x + 15$ ✓"]),
        dict(q=r"8ab - 12a", level=0, ans=r"4a(2b - 3)", steps=[
            r"The HCF of $8$ and $12$ is $4$. Both terms contain $a$, so the HCF is $4a$.",
            r"$8ab - 12a = 4a(2b - 3)$",
            r"Check: $4a \times 2b - 4a \times 3 = 8ab - 12a$ ✓"]),
        dict(q=r"10x + 15y - 5", level=0, ans=r"5(2x + 3y - 1)", steps=[
            r"The HCF of $10$, $15$ and $5$ is $5$. The last term is all HCF, so it leaves $1$.",
            r"$10x + 15y - 5 = 5(2x + 3y - 1)$"]),
        dict(q=r"4x^2 - 6x", level=2, ans=r"2x(2x - 3)", steps=[
            r"The HCF of $4$ and $6$ is $2$. Both terms contain $x$, so the HCF is $2x$.",
            r"$4x^2 - 6x = 2x(2x - 3)$",
            r"Check: $2x \times 2x - 2x \times 3 = 4x^2 - 6x$ ✓"]),
        dict(q=r"-8x + 12", level=2, ans=r"-4(2x - 3)", lead='neg', steps=[
            r"The first term is negative, so take out $-4$. Every sign inside changes.",
            r"$-8x + 12 = -4(2x - 3)$",
            r"Check: $-4 \times 2x + (-4) \times (-3) = -8x + 12$ ✓"]),
    ]),
    scaffold=dict(q=r"Factorise $12xy - 18x$ fully.", level=0, steps=[
        r"**Step 1** The HCF of $12$ and $18$ is $\blank{1.6}$.",
        r"**Step 2** Both terms contain $\blank{1.6}$, so the HCF is $\blank{2.4}$.",
        r"**Step 3** Divide each term by the HCF: $\quad \dfrac{12xy}{\blank{2.4}} = \blank{2.4} \quad$ and $\quad \dfrac{18x}{\blank{2.4}} = \blank{1.6}$",
        r"**Step 4** Write the answer: $\quad 12xy - 18x = \blank{7}$",
        r"**Step 5** Check by expanding your answer.",
    ], answer=r"$6x(2y - 3)$", fills=[r"6", r"x", r"6x", r"6x", r"2y", r"6x", r"3", r"6x(2y - 3)"],
       check=dict(kind='factor', expr=r"12xy - 18x", ans=r"6x(2y - 3)")),
    checks=[
        dict(q=r"Factorise $9m + 12$.", ans=r"$3(3m + 4)$", level=0,
             check=dict(kind='factor', expr=r"9m + 12", ans=r"3(3m + 4)")),
        dict(q=r"Factorise $8p^2 + 20p$ fully.", ans=r"$4p(2p + 5)$", level=2,
             check=dict(kind='factor', expr=r"8p^2 + 20p", ans=r"4p(2p + 5)")),
        dict(q=r"Factorise $-10k - 25$ by taking out a negative HCF.", ans=r"$-5(2k + 5)$", level=2,
             check=dict(kind='factor', expr=r"-10k - 25", ans=r"-5(2k + 5)", lead='neg')),
    ],
)
