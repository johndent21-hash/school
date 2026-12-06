"""Help Booklet section D: indices and scientific notation.
Stage 4: index notation and laws with numerical bases (MA4-IND-C-01). One star: pronumeral bases, numerical negative
indices (MA5-IND-C-01), scientific notation (MA5-MAG-C-01). Two stars: negative indices with pronumerals
(MA5-IND-P-01)."""

SECTION = dict(
    block='D', title='Indices & scientific notation',
    ideas=[
        r"$2^5 = 2 \times 2 \times 2 \times 2 \times 2$. The $2$ is the **base** and the $5$ is the **index** (power).",
        r"With the same base: to **multiply**, add the indices; to **divide**, subtract them; for a **power of a "
        r"power**, multiply them.",
        r"Any non-zero number to the power $0$ equals $1$: $\ 7^0 = 1$.",
        r"★ With pronumerals, deal with the numbers first, then each pronumeral: $\ 2b^3 \times 5b^4 = 10b^7$.",
        r"★ A negative index means the reciprocal: $\ 2^{-4} = \dfrac{1}{2^4} = \dfrac{1}{16}$. ★★ This works with "
        r"pronumerals too: $\ x^{-2} = \dfrac{1}{x^2}$.",
        r"★ **Scientific notation** is $a \times 10^n$ with $1 \le a < 10$. Large numbers have a positive power of $10$; "
        r"small numbers have a negative one.",
    ],
    rules=[
        (r"Multiplying", r"a^m \times a^n = a^{m + n}", 0),
        (r"Dividing", r"a^m \div a^n = a^{m - n}", 0),
        (r"Power of a power", r"(a^m)^n = a^{mn}", 0),
        (r"Zero index", r"a^0 = 1 \quad (a \ne 0)", 0, 'formula'),
        (r"Power of a product", r"(ab)^n = a^n b^n", 1),
        (r"Negative index", r"a^{-n} = \dfrac{1}{a^n}", 1),
    ],
    mistakes=[
        (r"2^3 \times 2^4 = 4^7", r"2^3 \times 2^4 = 2^7", r"Keep the base and add the indices. Don't multiply the "
         r"bases."),
        (r"3^4 = 12", r"3^4 = 81", r"$3^4 = 3 \times 3 \times 3 \times 3$, not $3 \times 4$."),
        (r"5^0 = 0", r"5^0 = 1", r"Any non-zero number to the power $0$ is $1$."),
        (r"(2x^3)^2 = 2x^6", r"(2x^3)^2 = 4x^6", r"★ The power applies to the number too: $2^2 = 4$."),
        (r"6^{-2} = -36", r"6^{-2} = \dfrac{1}{36}", r"★ A negative index gives a reciprocal, not a negative number."),
        (r"45\,000 = 45 \times 10^3", r"45\,000 = 4.5 \times 10^4", r"★ In scientific notation the first number is at "
         r"least $1$ and less than $10$.", 'text'),
    ],
    worked=dict(title=r"Simplify or evaluate.", parts=[
        dict(q=r"\dfrac{5^7 \times 5^2}{5^6}", level=0, ans=r"125", check=dict(kind='value'), steps=[
            r"$5^7 \times 5^2 = 5^{7 + 2} = 5^9$",
            r"$\dfrac{5^9}{5^6} = 5^{9 - 6} = 5^3 = 125$"]),
        dict(q=r"4a^3b \times 3a^2b^4", level=1, ans=r"12a^5b^5", check=dict(kind='simplify', form='mono'), steps=[
            r"Numbers: $\ 4 \times 3 = 12$",
            r"Add the indices of each pronumeral: $\ a^3 \times a^2 = a^5$ and $b \times b^4 = b^5$",
            r"$4a^3b \times 3a^2b^4 = 12a^5b^5$"]),
        dict(q=r"(2m^4)^3", level=1, ans=r"8m^{12}", check=dict(kind='simplify', form='mono'), steps=[
            r"Every factor inside the bracket is raised to the power $3$:",
            r"$(2m^4)^3 = 2^3 \times (m^4)^3 = 8m^{12}$"]),
        dict(q=r"5^{-2} + 9^0", level=1, ans=r"\mixed{1}{1}{25}", check=dict(kind='value'), steps=[
            r"$5^{-2} = \dfrac{1}{5^2} = \dfrac{1}{25}$ and $9^0 = 1$",
            r"$\dfrac{1}{25} + 1 = \mixed{1}{1}{25}$"]),
        dict(q=r"Write $0.0000372$ in scientific notation.", level=1, ans=r"3.72 \times 10^{-5}",
             check=dict(kind='value', expr=r"0.0000372", form='sci'), steps=[
            r"Move the decimal point $5$ places to the right to get $3.72$, which is between $1$ and $10$.",
            r"The number is less than $1$, so the power of $10$ is negative: $\ 0.0000372 = 3.72 \times 10^{-5}$"]),
        dict(q=r"\dfrac{6a^2b^{-1}}{3a^5b^2}", level=2, ans=r"\dfrac{2}{a^3b^3}", check=dict(kind='simplify', form='pos'),
             steps=[
            r"Numbers: $\ 6 \div 3 = 2$",
            r"$a^2 \div a^5 = a^{-3}$ and $b^{-1} \div b^2 = b^{-3}$",
            r"$2a^{-3}b^{-3} = \dfrac{2}{a^3b^3}$, with positive indices"]),
    ]),
    scaffold=dict(q=r"Simplify $\dfrac{(3x^2)^3}{9x^4}$.", level=1, steps=[
        r"**Step 1** Power of a product: $\quad (3x^2)^3 = 3^3 \times x^{2 \times 3} = \blank{2.4}$",
        r"**Step 2** Divide the numbers: $\quad \blank{1.6} \div 9 = \blank{1.2}$",
        r"**Step 3** Subtract the indices: $\quad x^{\blank{1}} \div x^4 = x^{\blank{1}}$",
        r"**Step 4** $\quad \dfrac{(3x^2)^3}{9x^4} = \blank{2.4}$",
    ], answer=r"$3x^2$", fills=[r"27x^6", r"27", r"3", r"6", r"2", r"3x^2"],
       check=dict(kind='simplify', expr=r"\dfrac{(3x^2)^3}{9x^4}", ans=r"3x^2", form='mono')),
    checks=[
        dict(q=r"Simplify $7^8 \div 7^3$, leaving your answer in index form.", ans=r"$7^5$", level=0,
             check=dict(kind='value', expr=r"7^8 \div 7^3", ans=r"7^5")),
        dict(q=r"Simplify $-2p^3q \times 5pq^4$.", ans=r"$-10p^4q^5$", level=1,
             check=dict(kind='simplify', expr=r"-2p^3q \times 5pq^4", ans=r"-10p^4q^5", form='mono')),
        dict(q=r"Write $6.05 \times 10^{-4}$ as a decimal.", ans=r"$0.000605$", level=1,
             check=dict(kind='value', expr=r"6.05 \times 10^{-4}", ans=r"0.000605")),
        dict(q=r"Write $\dfrac{4}{x^3}$ using a negative index.", ans=r"$4x^{-3}$", level=2,
             check=dict(kind='simplify', expr=r"\dfrac{4}{x^3}", ans=r"4x^{-3}", form='neg')),
    ],
)
