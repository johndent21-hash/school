"""Block B: fractions, decimals and percentages, incl. percentage change and reverse percentages (MA4-FRC-C-01)."""
from qlib import Q, val, num

WEEKS = {}

WEEKS[1] = dict(calc=False, qs=[
    Q(r"Write $\frac{3}{8}$ as a decimal and as a percentage.", r"$0.375$ and $37.5\%$",
      [r"$3 \div 8 = 0.375$", r"$0.375 \times 100\% = 37.5\%$"], num('3/8', 0.375, pct=37.5), size='s'),
    Q(r"Evaluate $\frac{2}{3} + \frac{3}{4}$.", r"$\frac{17}{12} = \mixed{1}{5}{12}$",
      [r"$\frac{2}{3} + \frac{3}{4} = \frac{8}{12} + \frac{9}{12}$", r"$= \frac{17}{12} = \mixed{1}{5}{12}$"],
      val(), accept=[r"$\frac{17}{12}$", r"$\mixed{1}{5}{12}$"], size='s'),
    Q(r"Evaluate $\mixed{2}{1}{2} \times \mixed{1}{3}{5}$.", r"$4$",
      [r"$\mixed{2}{1}{2} \times \mixed{1}{3}{5} = \frac{5}{2} \times \frac{8}{5}$", r"$= \frac{40}{10} = 4$"],
      val(), size='s'),
    Q(r"Evaluate $\frac{3}{4} \div \frac{9}{10}$.", r"$\frac{5}{6}$",
      [r"$\frac{3}{4} \div \frac{9}{10} = \frac{3}{4} \times \frac{10}{9}$", r"$= \frac{30}{36} = \frac{5}{6}$"],
      val(), size='s'),
    Q(r"Find $15\%$ of $\$60$.", r"$\$9$",
      [r"$10\% \text{ of } \$60 = \$6$ and $5\% \text{ of } \$60 = \$3$", r"$15\% \text{ of } \$60 = \$6 + \$3 = \$9$"],
      num('Fraction(15, 100) * 60', 9), size='s'),
    Q(r"Increase $\$80$ by $25\%$.", r"$\$100$",
      [r"$25\% \text{ of } \$80 = \$20$", r"$\$80 + \$20 = \$100$", r"(Or: $80 \times 1.25 = 100$)"],
      num('80 * Fraction(125, 100)', 100), size='s'),
    Q(r"Decrease $450$ kg by $12\%$.", r"$396$ kg",
      [r"$10\% \text{ of } 450 = 45$ and $2\% \text{ of } 450 = 9$", r"$12\% \text{ of } 450 = 45 + 9 = 54$",
       r"$450 - 54 = 396$ kg"], num('450 * Fraction(88, 100)', 396), size='m'),
    Q(r"A skateboard's price rises from $\$64$ to $\$80$. Find the percentage increase.", r"$25\%$",
      [r"Increase $= \$80 - \$64 = \$16$", r"$\frac{16}{64} \times 100\% = 25\%$"],
      num('Fraction(80 - 64, 64) * 100', 25), size='m'),
    Q(r"A surfboard bought for $\$250$ is sold for $\$210$. Find the loss as a percentage of the cost price.",
      r"$16\%$",
      [r"Loss $= \$250 - \$210 = \$40$", r"$\frac{40}{250} \times 100\% = 16\%$"],
      num('Fraction(250 - 210, 250) * 100', 16), size='m'),
    Q(r"After a $20\%$ discount, a pair of headphones costs $\$96$. Find the original price.", r"$\$120$",
      [r"The sale price is $80\%$ of the original price.", r"$80\% \text{ of the original} = \$96$",
       r"$1\% \text{ of the original} = \$96 \div 80 = \$1.20$", r"$100\% \text{ of the original} = \$120$",
       r"Check: $80\% \text{ of } \$120 = \$96$ ✓"],
      num('96 / Fraction(80, 100)', 120), size='m'),
])
