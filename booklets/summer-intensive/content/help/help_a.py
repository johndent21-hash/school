"""Help Booklet section A: integers, order of operations and estimation.
Significant figures are Stage 5 core (MA5-MAG-C-01), so they carry one star."""
from qlib import num

SECTION = dict(
    block='A', title='Integers, order of operations & estimation',
    ideas=[
        r"Adding a negative number is the same as subtracting: $5 + (-3) = 5 - 3$. Subtracting a negative number is "
        r"the same as adding: $5 - (-3) = 5 + 3$.",
        r"Multiplying or dividing: **same signs** give a positive answer; **different signs** give a negative answer.",
        r"Order of operations: **brackets** first, then **powers**, then $\times$ and $\div$ from left to right, then "
        r"$+$ and $-$ from left to right. A fraction bar acts like brackets around the numerator and the denominator.",
        r"An index belongs only to what it is attached to: $(-3)^2 = 9$, but $-3^2 = -9$.",
        r"Estimate by rounding each number first, then calculate. Use your estimate to check that a calculator answer "
        r"is sensible.",
        r"★ **Significant figures** start at the first non-zero digit. $0.0307$ has three significant figures: $3$, "
        r"$0$ and $7$.",
    ],
    rules=[
        (r"Subtracting a negative", r"a - (-b) = a + b", 0),
        (r"Adding a negative", r"a + (-b) = a - b", 0),
        (r"Multiplying: same signs", r"(-a) \times (-b) = ab", 0),
        (r"Multiplying: different signs", r"(-a) \times b = -ab", 0),
        (r"Powers of −1", r"(-1)^{\text{even}} = 1, \quad (-1)^{\text{odd}} = -1", 0, 'formula'),
    ],
    mistakes=[
        (r"-3^2 = 9", r"-3^2 = -9", r"The index belongs only to the $3$. It is $(-3)^2$ that equals $9$."),
        (r"10 - 4 \times 2 = 12", r"10 - 4 \times 2 = 2", r"Multiply before you subtract."),
        (r"-6 - (-4) = -10", r"-6 - (-4) = -2", r"Subtracting $-4$ is the same as adding $4$."),
        (r"\dfrac{12 + 8}{4} = 14", r"\dfrac{12 + 8}{4} = 5", r"The fraction bar groups the numerator: work out "
         r"$12 + 8$ first."),
        (r"0.0307 \text{ has } 5 \text{ sig. figs}", r"0.0307 \text{ has } 3 \text{ sig. figs}",
         r"★ Zeros in front of the first non-zero digit are not significant.", 'text'),
    ],
    worked=dict(title=r"Evaluate. Show each step.", parts=[
        dict(q=r"-9 + 4 - (-8)", level=0, ans=r"3", check=dict(kind='value'), steps=[
            r"$-9 + 4 = -5$",
            r"$-5 - (-8) = -5 + 8 = 3$"]),
        dict(q=r"20 - 4 \times (-3) - 5", level=0, ans=r"27", check=dict(kind='value'), steps=[
            r"Multiply first: $\ 4 \times (-3) = -12$",
            r"$20 - (-12) - 5 = 20 + 12 - 5 = 27$"]),
        dict(q=r"\dfrac{(-3)^2 + 15}{-6}", level=0, ans=r"-4", check=dict(kind='value'), steps=[
            r"Power first: $\ (-3)^2 = 9$",
            r"Numerator: $\ 9 + 15 = 24$",
            r"Divide: $\ \dfrac{24}{-6} = -4$"]),
        dict(q=r"Round $0.004872$ to $2$ significant figures.", level=1, ans=r"0.0049",
             check=num('round(0.004872, 4)', 0.0049), steps=[
            r"The first significant figure is the $4$. The zeros in front of it do not count.",
            r"Keep two significant figures, $4$ and $8$. The next digit is $7$, so round the $8$ up.",
            r"$0.004872 \approx 0.0049$"]),
        dict(q=r"Estimate $\dfrac{49.6 \times 3.1}{9.8}$ by rounding each number to $1$ significant figure.", level=1,
             ans=r"15", check=num('Fraction(50 * 3, 10)', 15), steps=[
            r"$49.6 \approx 50$, $\ 3.1 \approx 3$ and $9.8 \approx 10$",
            r"$\dfrac{50 \times 3}{10} = \dfrac{150}{10} = 15$",
            r"A calculator gives $15.69\ldots$, so the estimate is sensible."]),
    ]),
    scaffold=dict(q=r"Evaluate $\dfrac{5 - 3 \times (-2)^2}{-7}$.", level=0, steps=[
        r"**Step 1** Powers first: $\quad (-2)^2 = \blank{1.6}$",
        r"**Step 2** Then multiply: $\quad 3 \times \blank{1.2} = \blank{1.6}$",
        r"**Step 3** Work out the numerator: $\quad 5 - \blank{1.6} = \blank{1.6}$",
        r"**Step 4** Divide: $\quad \dfrac{\blank{1.6}}{-7} = \blank{1.6}$",
    ], answer=r"$1$", fills=[r"4", r"4", r"12", r"12", r"-7", r"-7", r"1"],
       check=dict(kind='value', expr=r"\dfrac{5 - 3 \times (-2)^2}{-7}", ans=r"1")),
    checks=[
        dict(q=r"Evaluate $-15 \div (-3) - 8$.", ans=r"$-3$", level=0,
             check=dict(kind='value', expr=r"-15 \div (-3) - 8", ans=r"-3")),
        dict(q=r"Evaluate $(-1)^7 + (-2)^2$.", ans=r"$3$", level=0,
             check=dict(kind='value', expr=r"(-1)^7 + (-2)^2", ans=r"3")),
        dict(q=r"Round $26\,451$ to $2$ significant figures.", ans=r"$26\,000$", level=1,
             check=num('round(26451, -3)', 26000)),
    ],
)
