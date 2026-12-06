"""Block G: factorising by taking out the highest common factor (MA4-ALG-C-01; HCFs with indices and negative
HCFs MA5-ALG-P-01 ★★). Common factors only (user's decision): no grouping, difference of two squares or trinomials.
No calculator."""
from qlib import Q, num, factor, simp

WEEKS = {}

F = factor()                    # the printed answer expands back to the question and is fully factorised
N = factor(lead='neg')          # ... and the HCF taken out is negative


def fq(expr, ans, hcf, level=0, check=None, note=None):
    """A plain 'Factorise ...' question with a two-line worked solution."""
    neg = ans.startswith('-')
    lines = [(r"The HCF is $" + hcf + r"$." + (" The first term is negative, so take out the negative HCF." if neg else "")),
             r"$" + expr + " = " + ans + r"$"]
    if note:
        lines.append(note)
    return Q(r"Factorise $" + expr + r"$" + (" fully." if level else "."), r"$" + ans + r"$", lines,
             check or (N if neg else F), level=level, size='s')


WEEKS[1] = dict(calc=False, qs=[
    fq(r"3x + 12", r"3(x + 4)", "3", note=r"Check: $3 \times x + 3 \times 4 = 3x + 12$ ✓"),
    fq(r"5a - 20", r"5(a - 4)", "5"),
    fq(r"6m + 9", r"3(2m + 3)", "3"),
    fq(r"8y - 12", r"4(2y - 3)", "4"),
    fq(r"14 + 21k", r"7(2 + 3k)", "7"),
    fq(r"10p + 15q", r"5(2p + 3q)", "5"),
    fq(r"ab + 4a", r"a(b + 4)", "a"),
    fq(r"xy - 7y", r"y(x - 7)", "y"),
    fq(r"4x + 4", r"4(x + 1)", "4", note=r"The second term is all HCF, so it leaves $1$."),
    fq(r"3pq + 6p", r"3p(q + 2)", "3p"),
    fq(r"12ab - 8b", r"4b(3a - 2)", "4b"),
    fq(r"2a + 4b + 6", r"2(a + 2b + 3)", "2"),
    fq(r"9xy + 3x", r"3x(3y + 1)", "3x"),
    Q(r"Jo factorised $18x + 12$ as $2(9x + 6)$. Explain why this is not fully factorised, then factorise it fully.",
      r"$6(3x + 2)$",
      [r"$9x + 6$ still has a common factor of $3$, so Jo did not take out the highest common factor.",
       r"The HCF of $18$ and $12$ is $6$: $\ 18x + 12 = 6(3x + 2)$"],
      factor(expr=r'18x + 12'), size='m'),
])

WEEKS[2] = dict(calc=False, qs=[
    fq(r"7a + 35", r"7(a + 5)", "7"),
    fq(r"24 - 16t", r"8(3 - 2t)", "8"),
    fq(r"15x + 25y", r"5(3x + 5y)", "5"),
    fq(r"mn + 9m", r"m(n + 9)", "m"),
    fq(r"6ab + 10a", r"2a(3b + 5)", "2a"),
    fq(r"18pq - 27q", r"9q(2p - 3)", "9q"),
    fq(r"4x + 8y - 12", r"4(x + 2y - 3)", "4"),
    fq(r"5ab - 5a", r"5a(b - 1)", "5a", note=r"The second term is all HCF, so it leaves $1$."),
    fq(r"20xy + 30xz", r"10x(2y + 3z)", "10x"),
    fq(r"21mn - 14m + 7", r"7(3mn - 2m + 1)", "7"),
    Q(r"Fill in the gap: $\ 12x + 18 = 6(\ \ldots\ )$", r"$2x + 3$",
      [r"Divide each term by $6$: $\ 12x \div 6 = 2x$ and $18 \div 6 = 3$", r"$12x + 18 = 6(2x + 3)$"],
      factor(expr=r'12x + 18', ans=r'6(2x + 3)'), size='s'),
    fq(r"16ab - 24b", r"8b(2a - 3)", "8b"),
    Q(r"A rectangle has an area of $(8x + 20)$ cm$^2$ and a width of $4$ cm. Find its length.", r"$(2x + 5)$ cm",
      [r"$8x + 20 = 4(2x + 5)$", r"Length $= \dfrac{\text{area}}{\text{width}}$, so the length is $2x + 5$ cm."],
      simp(expr=r'\dfrac{8x + 20}{4}', formed=True, ans=r'2x + 5'), size='m'),
    Q(r"Use factorising to evaluate $17 \times 23 + 17 \times 77$ without a calculator.", r"$1700$",
      [r"$17$ is a common factor: $\ 17 \times 23 + 17 \times 77 = 17(23 + 77)$", r"$= 17 \times 100 = 1700$"],
      num('17 * 23 + 17 * 77', 1700), size='m'),
])

WEEKS[3] = dict(calc=False, qs=[
    fq(r"9x + 27", r"9(x + 3)", "9"),
    fq(r"12ab + 18ac", r"6a(2b + 3c)", "6a"),
    fq(r"15pq - 10p + 5", r"5(3pq - 2p + 1)", "5"),
    fq(r"x^2 + 5x", r"x(x + 5)", "x", level=2),
    fq(r"a^2 - 3a", r"a(a - 3)", "a", level=2),
    fq(r"4m^2 + 6m", r"2m(2m + 3)", "2m", level=2),
    fq(r"10y^2 - 15y", r"5y(2y - 3)", "5y", level=2),
    fq(r"3x^2 + 9x", r"3x(x + 3)", "3x", level=2),
    fq(r"6a^2b + 9ab", r"3ab(2a + 3)", "3ab", level=2),
    fq(r"8k^2 - 2k", r"2k(4k - 1)", "2k", level=2),
    fq(r"14x + 21y - 7z", r"7(2x + 3y - z)", "7"),
    fq(r"p^2q + pq^2", r"pq(p + q)", "pq", level=2),
    Q(r"Use factorising to evaluate $6.5 \times 37 + 6.5 \times 63$ without a calculator.", r"$650$",
      [r"$6.5 \times 37 + 6.5 \times 63 = 6.5(37 + 63)$", r"$= 6.5 \times 100 = 650$"],
      num('Fraction(65, 10) * 100', 650), size='m'),
    Q(r"Sam factorised $4x^2 + 8x$ as $4(x^2 + 2x)$. Is this fully factorised? Explain, then factorise it fully.",
      r"No: $4x(x + 2)$",
      [r"No. Both terms inside the bracket still contain $x$, so $x$ is also a common factor.",
       r"The HCF is $4x$: $\ 4x^2 + 8x = 4x(x + 2)$"],
      factor(expr=r'4x^2 + 8x', ans=r'4x(x + 2)'), level=2, size='m'),
])

WEEKS[4] = dict(calc=False, qs=[
    fq(r"16a + 40", r"8(2a + 5)", "8"),
    fq(r"9mn - 12m", r"3m(3n - 4)", "3m"),
    fq(r"5x^2 + 20x", r"5x(x + 4)", "5x", level=2),
    fq(r"12a^2 - 8ab", r"4a(3a - 2b)", "4a", level=2),
    fq(r"x^3 + 4x^2", r"x^2(x + 4)", "x^2", level=2),
    fq(r"6p^2q - 9pq^2", r"3pq(2p - 3q)", "3pq", level=2),
    fq(r"-3x - 12", r"-3(x + 4)", "-3", level=2, note=r"Check: $-3 \times x + (-3) \times 4 = -3x - 12$ ✓"),
    fq(r"-5a + 10", r"-5(a - 2)", "-5", level=2),
    fq(r"-8m - 20", r"-4(2m + 5)", "-4", level=2),
    fq(r"-x^2 - 6x", r"-x(x + 6)", "-x", level=2),
    fq(r"-14y + 21y^2", r"-7y(2 - 3y)", "-7y", level=2),
    fq(r"20 - 15w + 5v", r"5(4 - 3w + v)", "5"),
    Q(r"A rectangle has an area of $(6x + 9)$ m$^2$ and a width of $3$ m. Find its length.", r"$(2x + 3)$ m",
      [r"$6x + 9 = 3(2x + 3)$", r"So the length is $2x + 3$ m."], simp(expr=r'\dfrac{6x + 9}{3}', formed=True, ans=r'2x + 3'), size='m'),
    Q(r"The surface area of a closed cylinder is $2\pi r^2 + 2\pi rh$. Factorise this expression fully.",
      r"$2\pi r(r + h)$",
      [r"Both terms contain $2$, $\pi$ and $r$, so the HCF is $2\pi r$.", r"$2\pi r^2 + 2\pi rh = 2\pi r(r + h)$"],
      factor(expr=r'2\pi r^2 + 2\pi rh', ans=r'2\pi r(r + h)'), level=2, size='m'),
])

WEEKS[5] = dict(calc=False, qs=[
    fq(r"7a^2 + 21a", r"7a(a + 3)", "7a", level=2),
    fq(r"15x^2y - 10xy", r"5xy(3x - 2)", "5xy", level=2),
    fq(r"4a^3 - 6a^2", r"2a^2(2a - 3)", "2a^2", level=2),
    fq(r"9m^2n + 12mn^2 - 3mn", r"3mn(3m + 4n - 1)", "3mn", level=2),
    fq(r"-6x - 9y", r"-3(2x + 3y)", "-3", level=2),
    fq(r"-12a^2 + 4a", r"-4a(3a - 1)", "-4a", level=2),
    fq(r"-10pq - 15p^2", r"-5p(2q + 3p)", "-5p", level=2),
    fq(r"-2x^3 - 8x^2", r"-2x^2(x + 4)", "-2x^2", level=2),
    fq(r"24a^2b^2 - 18ab^3", r"6ab^2(4a - 3b)", "6ab^2", level=2),
    fq(r"18x^2y - 12xy^2 + 6xy", r"6xy(3x - 2y + 1)", "6xy", level=2),
    Q(r"Fill in the gap: $\ -21m + 14 = -7(\ \ldots\ )$", r"$3m - 2$",
      [r"Divide each term by $-7$: $\ -21m \div (-7) = 3m$ and $14 \div (-7) = -2$", r"$-21m + 14 = -7(3m - 2)$"],
      factor(expr=r'-21m + 14', ans=r'-7(3m - 2)', lead='neg'), level=2, size='s'),
    fq(r"\pi r^2 + 2\pi r", r"\pi r(r + 2)", r"\pi r", level=2),
    Q(r"Show that $-6x + 15$ can be written as $-3(2x - 5)$ and also as $3(5 - 2x)$.", r"Both expand to $-6x + 15$",
      [r"$-3(2x - 5) = -6x + 15$", r"$3(5 - 2x) = 15 - 6x = -6x + 15$",
       r"Both are correct factorisations: taking out $-3$ or $3$ just changes the signs inside the bracket."],
      dict(kind='reason'), level=2, size='m'),
    Q(r"Use factorising to evaluate $99^2 + 99$ without a calculator.", r"$9900$",
      [r"$99$ is a common factor: $\ 99^2 + 99 = 99(99 + 1)$", r"$= 99 \times 100 = 9900$"],
      num('99**2 + 99', 9900), level=2, size='m'),
])

WEEKS[6] = dict(calc=False, qs=[
    fq(r"11x^2y + 22xy^2", r"11xy(x + 2y)", "11xy", level=2),
    fq(r"16a^2b^3 - 24a^3b^2", r"8a^2b^2(2b - 3a)", "8a^2b^2", level=2),
    fq(r"5x^3 + 10x^2 - 20x", r"5x(x^2 + 2x - 4)", "5x", level=2),
    fq(r"-9a^2b - 6ab^2", r"-3ab(3a + 2b)", "-3ab", level=2),
    fq(r"-x^3 + x^2", r"-x^2(x - 1)", "-x^2", level=2),
    fq(r"-20m^2n + 30mn - 40n", r"-10n(2m^2 - 3m + 4)", "-10n", level=2),
    Q(r"The area of a trapezium is $\frac{1}{2}ah + \frac{1}{2}bh$. Factorise this expression.", r"$\frac{1}{2}h(a + b)$",
      [r"Both terms contain $\frac{1}{2}$ and $h$.", r"$\frac{1}{2}ah + \frac{1}{2}bh = \frac{1}{2}h(a + b)$"],
      factor(expr=r'\frac{1}{2}ah + \frac{1}{2}bh', ans=r'\frac{1}{2}h(a + b)'), size='m'),
    fq(r"3x^2y^2z - 6xy^2z^2 + 9xyz", r"3xyz(xy - 2yz + 3)", "3xyz", level=2),
    Q(r"Find the missing factor: $\ 6a^2b - 9ab^2 = 3ab(\ \ldots\ )$", r"$2a - 3b$",
      [r"$6a^2b \div 3ab = 2a$ and $9ab^2 \div 3ab = 3b$", r"$6a^2b - 9ab^2 = 3ab(2a - 3b)$"],
      factor(expr=r'6a^2b - 9ab^2', ans=r'3ab(2a - 3b)'), level=2, size='s'),
    Q(r"Factorise $-4x^2 + 4x$. Then use your answer to evaluate $-4x^2 + 4x$ when $x = 101$, without a calculator.",
      r"$-4x(x - 1)$; $\ -40\,400$",
      [r"$-4x^2 + 4x = -4x(x - 1)$", r"When $x = 101$: $\ -4 \times 101 \times 100 = -40\,400$"],
      factor(expr=r'-4x^2 + 4x', ans=r'-4x(x - 1)', lead='neg', subs={'x': 101}), level=2, size='m'),
    Q(r"The perimeter of a rectangle is $P = 2l + 2w$. Factorise $2l + 2w$. If the perimeter is $54$ cm, find $l + w$.",
      r"$2(l + w)$; $\ l + w = 27$ cm",
      [r"$2l + 2w = 2(l + w)$", r"$2(l + w) = 54$, so $l + w = 27$ cm."],
      factor(expr=r'2l + 2w', ans=r'2(l + w)', subs={'l': 20, 'w': 7}), size='m'),
    Q(r"Show that the sum of any three consecutive whole numbers $n$, $n + 1$ and $n + 2$ is a multiple of $3$.",
      r"$n + (n + 1) + (n + 2) = 3(n + 1)$",
      [r"$n + (n + 1) + (n + 2) = 3n + 3$", r"$3n + 3 = 3(n + 1)$",
       r"$3(n + 1)$ is $3$ times a whole number, so it is a multiple of $3$."],
      dict(kind='reason'), size='m'),
    fq(r"-6x^3y + 15x^2y^2 - 12xy^3", r"-3xy(2x^2 - 5xy + 4y^2)", "-3xy", level=2),
    Q(r"Factorise $n^2 - n$. Use your answer to explain why $n^2 - n$ is even for every whole number $n$.",
      r"$n(n - 1)$: a product of two consecutive numbers, so it is even",
      [r"$n^2 - n = n(n - 1)$",
       r"$n - 1$ and $n$ are consecutive whole numbers, so one of them is even.",
       r"An even number times any whole number is even, so $n^2 - n$ is always even."],
      factor(expr=r'n^2 - n', ans=r'n(n - 1)'), level=2, size='l'),
])
