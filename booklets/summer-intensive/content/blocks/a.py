"""Block A: integers, order of operations and estimation (MA4-INT-C-01, MA4-FRC-C-01; sig. figs MA5-MAG-C-01)."""
from qlib import Q, val, num, custom

WEEKS = {}

WEEKS[1] = dict(calc=False, qs=[
    Q(r"Evaluate $-7 + 12 - (-5)$.", r"$10$",
      [r"$-7 + 12 - (-5) = 5 + 5$", r"$= 10$"], val(), size='s'),
    Q(r"Evaluate $(-6) \times 4 \div (-3)$.", r"$8$",
      [r"Work left to right: $(-6) \times 4 = -24$", r"$-24 \div (-3) = 8$"], val(), size='s'),
    Q(r"Evaluate $18 - 3 \times (-4) + 2$.", r"$32$",
      [r"Multiply first: $3 \times (-4) = -12$", r"$18 - (-12) + 2 = 18 + 12 + 2 = 32$"], val(), size='s'),
    Q(r"Evaluate $\dfrac{(-2)^3 + 20}{-4}$.", r"$-3$",
      [r"$(-2)^3 = -8$", r"Numerator: $-8 + 20 = 12$", r"$12 \div (-4) = -3$"], val(), size='m'),
    Q(r"Round each number to the nearest ten to estimate $49.3 \times 21.8$.", r"$50 \times 20 = 1000$",
      [r"$49.3 \approx 50$ and $21.8 \approx 20$", r"$50 \times 20 = 1000$, so the product is about $1000$."],
      num('round(49.3, -1) * round(21.8, -1)', 1000), size='m'),
    Q(r"Insert one pair of brackets to make this true: $-2 \times 5 - 3 + 4 = -12$",
      r"$-2 \times (5 - 3 + 4) = -12$",
      [r"Try brackets around $5 - 3 + 4$: $5 - 3 + 4 = 6$", r"$-2 \times 6 = -12$ ✓",
       r"(No other placement gives $-12$.)"],
      custom('brackets', expr='-2*5-3+4', target=-12, answer='-2*(5-3+4)'), size='m'),
])
