"""Help Booklet section B: fractions, decimals and percentages (all Stage 4, MA4-FRC-C-01)."""
from qlib import num

SECTION = dict(
    block='B', title='Fractions, decimals & percentages',
    ideas=[
        r"To add or subtract fractions, first write them with a **common denominator**. Change mixed numerals to "
        r"improper fractions first.",
        r"To multiply fractions, multiply the numerators and multiply the denominators. Cancel common factors first to "
        r"keep the numbers small.",
        r"To divide by a fraction, multiply by its **reciprocal**: $\ \dfrac{3}{4} \div \dfrac{2}{5} = \dfrac{3}{4} "
        r"\times \dfrac{5}{2}$.",
        r"A percentage is a number out of $100$: $\ 35\% = \dfrac{35}{100} = 0.35$.",
        r"Use a **multiplier** for a percentage change: an increase of $12\%$ means $\times\, 1.12$; a decrease of "
        r"$12\%$ means $\times\, 0.88$.",
        r"To find the original amount before a percentage change, **divide** by the multiplier.",
    ],
    rules=[
        (r"Adding fractions", r"\dfrac{a}{b} + \dfrac{c}{d} = \dfrac{ad + bc}{bd}", 0),
        (r"Dividing fractions", r"\dfrac{a}{b} \div \dfrac{c}{d} = \dfrac{a}{b} \times \dfrac{d}{c}", 0),
        (r"Percentage change", r"\text{percentage change} = \dfrac{\text{change}}{\text{original}} \times 100\%", 0,
         'formula'),
        (r"Increase or decrease by r%", r"\text{new amount} = \text{original} \times \left(1 \pm \dfrac{r}{100}\right)",
         0, 'formula'),
        (r"Profit", r"\text{profit} = \text{selling price} - \text{cost price}", 0, 'formula'),
    ],
    mistakes=[
        (r"\dfrac{1}{2} + \dfrac{1}{3} = \dfrac{2}{5}", r"\dfrac{1}{2} + \dfrac{1}{3} = \dfrac{5}{6}",
         r"Use a common denominator: $\dfrac{3}{6} + \dfrac{2}{6}$. Never add the denominators."),
        (r"\mixed{2}{1}{2} \times \mixed{1}{1}{2} = \mixed{2}{1}{4}", r"\mixed{2}{1}{2} \times \mixed{1}{1}{2} = "
         r"\mixed{3}{3}{4}", r"Change to improper fractions first: $\dfrac{5}{2} \times \dfrac{3}{2} = \dfrac{15}{4}$."),
        (r"\dfrac{3}{4} \div \dfrac{1}{2} = \dfrac{3}{8}", r"\dfrac{3}{4} \div \dfrac{1}{2} = \dfrac{3}{2}",
         r"Dividing by $\dfrac{1}{2}$ is the same as multiplying by $2$."),
        (r"1.1 \times 0.9 = 1", r"1.1 \times 0.9 = 0.99", r"Up $10\%$ then down $10\%$ does not get you back to the "
         r"start: the decrease is $10\%$ of a bigger amount."),
        (r"84 \times 0.8 = \$67.20", r"84 \div 1.2 = \$70", r"A price rose by $20\%$ to $\$84$. To find the original "
         r"price, divide by the multiplier $1.2$; taking $20\%$ off $\$84$ is wrong.", 'text'),
    ],
    worked=dict(title=r"Show your working.", parts=[
        dict(q=r"\mixed{4}{1}{4} - \mixed{1}{2}{3}", level=0, ans=r"\mixed{2}{7}{12}", check=dict(kind='value'), steps=[
            r"Improper fractions: $\ \mixed{4}{1}{4} = \dfrac{17}{4}$ and $\mixed{1}{2}{3} = \dfrac{5}{3}$",
            r"Common denominator $12$: $\ \dfrac{51}{12} - \dfrac{20}{12} = \dfrac{31}{12}$",
            r"$\dfrac{31}{12} = \mixed{2}{7}{12}$"]),
        dict(q=r"\dfrac{4}{9} \div \mixed{1}{1}{3}", level=0, ans=r"\dfrac{1}{3}", check=dict(kind='value'), steps=[
            r"$\mixed{1}{1}{3} = \dfrac{4}{3}$",
            r"$\dfrac{4}{9} \div \dfrac{4}{3} = \dfrac{4}{9} \times \dfrac{3}{4} = \dfrac{12}{36} = \dfrac{1}{3}$"]),
        dict(q=r"Increase $\$240$ by $15\%$.", level=0, ans=r"\$276", check=num('240 * Fraction(115, 100)', 276), steps=[
            r"The multiplier for a $15\%$ increase is $1 + 0.15 = 1.15$",
            r"$\$240 \times 1.15 = \$276$"]),
        dict(q=r"A phone's price falls from $\$850$ to $\$731$. Find the percentage decrease.", level=0, ans=r"14\%",
             check=num('Fraction(119, 850) * 100', 14), steps=[
            r"Decrease $= \$850 - \$731 = \$119$",
            r"Percentage decrease $= \dfrac{119}{850} \times 100\% = 14\%$"]),
        dict(q=r"After a $25\%$ discount, a jacket costs $\$96$. Find the original price.", level=0, ans=r"\$128",
             check=num('96 / Fraction(75, 100)', 128), steps=[
            r"After a $25\%$ discount, the jacket costs $75\%$ of the original price.",
            r"So the original price $\times\, 0.75 = \$96$",
            r"Original price $= \$96 \div 0.75 = \$128$"]),
    ]),
    scaffold=dict(q=r"A bike bought for $\$450$ is sold for $\$369$. Find the loss as a percentage of the cost price.",
                  level=0, steps=[
        r"**Step 1** Loss $= \$450 - \$369 = \$\blank{2}$",
        r"**Step 2** As a fraction of the cost price: $\quad \dfrac{\blank{1.6}}{450} = \dfrac{\blank{1.6}}{50}$",
        r"**Step 3** As a percentage: $\quad \dfrac{\blank{1.6}}{50} \times 100\% = \blank{1.6}\%$",
    ], answer=r"$18\%$ loss", fills=[r"81", r"81", r"9", r"9", r"18"],
       check=num('Fraction(450 - 369, 450) * 100', 18)),
    checks=[
        dict(q=r"Evaluate $\dfrac{5}{6} - \dfrac{3}{8}$.", ans=r"$\dfrac{11}{24}$", level=0,
             check=dict(kind='value', expr=r"\dfrac{5}{6} - \dfrac{3}{8}", ans=r"\dfrac{11}{24}")),
        dict(q=r"Decrease $\$1200$ by $7.5\%$.", ans=r"$\$1110$", level=0, check=num('1200 * Fraction(925, 1000)', 1110)),
        dict(q=r"A school's enrolment rose by $8\%$ to $1350$ students. How many students were enrolled before the rise?",
             ans=r"$1250$", level=0, check=num('1350 / Fraction(108, 100)', 1250)),
    ],
)
