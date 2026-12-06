"""Challenge: four mixed problems at the end of each week (calculator allowed). They reuse the week's skills in
unfamiliar settings: choosing a strategy, drawing a diagram, trying a value, explaining why something is always true.
level: content level of the skills used (0 Stage 4, 1 Stage 5 core, 2 Stage 5 Advanced path)."""
from qlib import Q, num

WEEKS = {}

WEEKS[1] = [
    Q(r"The sum of three consecutive odd numbers is $75$. Find the three numbers.", r"$23$, $25$ and $27$",
      [r"Let the numbers be $n$, $n + 2$ and $n + 4$ (odd numbers are $2$ apart).", r"$n + (n + 2) + (n + 4) = 75$",
       r"$3n + 6 = 75$", r"$3n = 69$, so $n = 23$",
       r"The numbers are $23$, $25$ and $27$. Check: $23 + 25 + 27 = 75$ ✓"],
      num('Fraction(75 - 6, 3)', 23, also=[('Fraction(75 - 6, 3) + 2', 25), ('Fraction(75 - 6, 3) + 4', 27)],
          subs={'n': 23}), size='xl'),
    Q(r"A water tank is $\tfrac{3}{8}$ full. After $45$ L of water is added, it is $\tfrac{3}{4}$ full. How many litres "
      r"does the tank hold when it is full?", r"$120$ L",
      [r"The $45$ L filled $\dfrac{3}{4} - \dfrac{3}{8} = \dfrac{6}{8} - \dfrac{3}{8} = \dfrac{3}{8}$ of the tank.",
       r"So $\dfrac{1}{8}$ of the tank holds $45 \div 3 = 15$ L.", r"The full tank holds $8 \times 15 = 120$ L."],
      num('45 / (Fraction(3, 4) - Fraction(3, 8))', 120), size='xl'),
    Q(r"A shop marks up the cost price of a jacket by $50\%$. It then sells the jacket at a $20\%$ discount on the marked "
      r"price. What is the shop's profit as a percentage of the cost price?", r"$20\%$",
      [r"Choose an easy cost price, such as $\$100$.", r"Marked price $= \$100 \times 1.5 = \$150$",
       r"Selling price $= \$150 \times 0.8 = \$120$",
       r"Profit $= \$120 - \$100 = \$20$, which is $\dfrac{20}{100} = 20\%$ of the cost price.",
       r"Any cost price gives the same answer, because $1.5 \times 0.8 = 1.2$: a $20\%$ increase."],
      num('(Fraction(3, 2) * Fraction(4, 5) - 1) * 100', 20), size='xl'),
    Q(r"Each side of a square is increased by $10\%$. By what percentage does the area of the square increase?",
      r"$21\%$",
      [r"Let the side length be $s$. The new side length is $1.1s$.", r"New area $= (1.1s)^2 = 1.21s^2$",
       r"The area is multiplied by $1.21$: an increase of $21\%$, not $20\%$.",
       r"Check with a $10$ cm square: the area goes from $100\text{ cm}^2$ to $11^2 = 121\text{ cm}^2$."],
      num('(Fraction(11, 10)**2 - 1) * 100', 21), size='xl'),
]

WEEKS[2] = [
    Q(r"A two-digit number has digits that add to $11$. When its digits are reversed, the new number is $27$ more than "
      r"the original number. Find the original number.", r"$47$",
      [r"Let the tens digit be $a$ and the units digit be $b$. The number is $10a + b$, and $a + b = 11$.",
       r"Reversed, the number is $10b + a$, so $(10b + a) - (10a + b) = 27$", r"$9b - 9a = 27$, so $b - a = 3$",
       r"Two digits that add to $11$ and differ by $3$: $a = 4$ and $b = 7$",
       r"The number is $47$. Check: $74 - 47 = 27$ ✓"],
      num('(lambda L: L[0] if len(L) == 1 else None)([n for n in range(10, 100) if n // 10 + n % 10 == 11 '
          'and 10 * (n % 10) + n // 10 - n == 27])', 47, subs={'a': 4, 'b': 7}), size='xl'),
    Q(r"Sam cycles to a friend's house at $20$ km/h and returns along the same route at $30$ km/h. What is Sam's average "
      r"speed for the whole trip?", r"$24$ km/h",
      [r"The distance is not given, so choose one that is easy to work with, such as $60$ km each way.",
       r"Time there $= 60 \div 20 = 3$ h and time back $= 60 \div 30 = 2$ h",
       r"Average speed $= \dfrac{\text{total distance}}{\text{total time}} = \dfrac{120}{5} = 24$ km/h",
       r"It is not $25$ km/h: Sam spends longer riding at the slower speed."],
      num('2 / (Fraction(1, 20) + Fraction(1, 30))', 24), size='xl'),
    Q(r"Use the index laws to explain why $3^{20}$ is greater than $2^{30}$, without working out either number.",
      r"$3^{20} = 9^{10}$ and $2^{30} = 8^{10}$; $\ 9^{10} > 8^{10}$",
      [r"$3^{20} = 3^{2 \times 10} = (3^2)^{10} = 9^{10}$", r"$2^{30} = 2^{3 \times 10} = (2^3)^{10} = 8^{10}$",
       r"$9^{10}$ and $8^{10}$ are each a product of ten equal factors, and $9 > 8$, so $9^{10} > 8^{10}$.",
       r"So $3^{20} > 2^{30}$."],
      num('int(3**20 > 2**30)', 1, show=False), size='xl'),
    Q(r"The length of a rectangle is $5$ cm more than twice its width. Its perimeter is $70$ cm. Find the area of the "
      r"rectangle.", r"$250\text{ cm}^2$",
      [r"Let the width be $w$ cm. Then the length is $(2w + 5)$ cm.", r"$2w + 2(2w + 5) = 70$",
       r"$2w + 4w + 10 = 70$", r"$6w = 60$, so $w = 10$", r"Length $= 2 \times 10 + 5 = 25$ cm",
       r"Area $= 25 \times 10 = 250\text{ cm}^2$"],
      num('10 * (2 * 10 + 5)', 250, subs={'w': 10}), size='xl'),
]

WEEKS[3] = [
    Q(r"Show that the sum of any four consecutive whole numbers is never a multiple of $4$.",
      r"The sum is $4n + 6 = 4(n + 1) + 2$: always $2$ more than a multiple of $4$",
      [r"Let the numbers be $n$, $n + 1$, $n + 2$ and $n + 3$.",
       r"Sum $= n + (n + 1) + (n + 2) + (n + 3) = 4n + 6$", r"$4n + 6 = 4n + 4 + 2 = 4(n + 1) + 2$",
       r"$4(n + 1)$ is a multiple of $4$, so the sum is always $2$ more than a multiple of $4$.",
       r"It leaves a remainder of $2$ when divided by $4$, so it is never a multiple of $4$."],
      num('int(all(sum(range(n, n + 4)) % 4 == 2 for n in range(10000)))', 1, show=False), size='xl'),
    Q(r"Mia spends $\tfrac{1}{4}$ of her savings on a phone, then $\tfrac{2}{5}$ of what is left on clothes. She has "
      r"$\$225$ left. How much were her savings at the start?", r"$\$500$",
      [r"After buying the phone, $\dfrac{3}{4}$ of her savings is left.",
       r"She spends $\dfrac{2}{5}$ of that, so $\dfrac{3}{5}$ of it is left: $\dfrac{3}{5} \times \dfrac{3}{4} = "
       r"\dfrac{9}{20}$ of her savings.",
       r"$\dfrac{9}{20}$ of her savings is $\$225$, so $\dfrac{1}{20}$ of her savings is $\$225 \div 9 = \$25$",
       r"Her savings were $20 \times \$25 = \$500$.",
       r"Check: $\$500 - \$125 = \$375$, then $\$375 - \$150 = \$225$ ✓"],
      num('225 / (Fraction(3, 5) * Fraction(3, 4))', 500), size='xl'),
    Q(r"A right-angled triangle has an area of $24\text{ cm}^2$ and a perimeter of $24$ cm. Its side lengths are whole "
      r"numbers of centimetres. Find them.", r"$6$ cm, $8$ cm and $10$ cm",
      [r"The two shorter sides are the base and the height, so half their product is $24$: they multiply to "
       r"$2 \times 24 = 48$.",
       r"Whole-number pairs that multiply to $48$: $1 \times 48$, $2 \times 24$, $3 \times 16$, $4 \times 12$, "
       r"$6 \times 8$",
       r"Only $6$ and $8$ give a whole-number hypotenuse: $6^2 + 8^2 = 100 = 10^2$",
       r"Perimeter $= 6 + 8 + 10 = 24$ cm ✓"],
      num('[(a, b, c) for a in range(1, 49) for b in range(a, 49) for c in range(b, 100) '
          'if a * a + b * b == c * c and a * b == 48 and a + b + c == 24][0]', (6, 8, 10), show=False,
          texts=['6cm', '8cm', '10cm']), size='xl'),
    Q(r"Two numbers add to $26$. If three times the smaller number is subtracted from twice the larger number, the "
      r"result is $7$. Find the two numbers.", r"$9$ and $17$",
      [r"Let the smaller number be $x$. Then the larger number is $26 - x$.", r"$2(26 - x) - 3x = 7$",
       r"$52 - 2x - 3x = 7$", r"$52 - 5x = 7$, so $5x = 45$ and $x = 9$",
       r"The numbers are $9$ and $26 - 9 = 17$. Check: $2 \times 17 - 3 \times 9 = 34 - 27 = 7$ ✓"],
      num('Fraction(52 - 7, 5)', 9, also=[('26 - Fraction(52 - 7, 5)', 17)], subs={'x': 9}), level=1, size='xl'),
]

WEEKS[4] = [
    Q(r"Show that $(n + 3)^2 - (n - 3)^2$ is a multiple of $12$ for every whole number $n$.",
      r"$(n + 3)^2 - (n - 3)^2 = 12n$, which is $12$ times a whole number",
      [r"$(n + 3)^2 = (n + 3)(n + 3) = n^2 + 6n + 9$", r"$(n - 3)^2 = (n - 3)(n - 3) = n^2 - 6n + 9$",
       r"$(n + 3)^2 - (n - 3)^2 = n^2 + 6n + 9 - (n^2 - 6n + 9) = 12n$",
       r"$12n$ is $12$ times the whole number $n$, so it is always a multiple of $12$."],
      num('int(all(((n + 3)**2 - (n - 3)**2) % 12 == 0 for n in range(10000)))', 1, show=False), level=1, size='xl'),
    Q(r"Light travels at about $3 \times 10^5$ km/s. A light-year is the distance light travels in one year "
      r"($365.25$ days). Find the length of a light-year in kilometres. Give your answer in scientific notation, "
      r"correct to $3$ significant figures.", r"$9.47 \times 10^{12}$ km",
      [r"Seconds in a year $= 365.25 \times 24 \times 60 \times 60 = 31\,557\,600$",
       r"Distance $= 3 \times 10^5 \times 31\,557\,600 = 9\,467\,280\,000\,000$ km",
       r"$9\,467\,280\,000\,000 \approx 9.47 \times 10^{12}$ km (correct to $3$ significant figures)"],
      num('round(3e5 * 365.25 * 86400 / 1e12, 2)', 9.47, texts=['10^{12}']), level=1, size='xl'),
    Q(r"Two ships leave a port at noon. One sails due north at $15$ km/h and the other sails due east at $20$ km/h. "
      r"How far apart are the ships at $2$ pm?", r"$50$ km",
      [r"In $2$ hours, one ship sails $15 \times 2 = 30$ km north and the other sails $20 \times 2 = 40$ km east.",
       r"North and east are at right angles, so the distance between the ships, $d$ km, is the hypotenuse of a "
       r"right-angled triangle. Draw it!", r"$d^2 = 30^2 + 40^2 = 900 + 1600 = 2500$", r"$d = \sqrt{2500} = 50$"],
      num('math.sqrt(30**2 + 40**2)', 50, subs={'d': 50}), size='xl'),
    Q(r"The length of a rectangle is twice its width, and its area is $72\text{ cm}^2$. Find the length of its "
      r"diagonal, correct to $1$ decimal place.", r"$13.4$ cm",
      [r"Let the width be $w$ cm, so the length is $2w$ cm.", r"$2w \times w = 72$, so $2w^2 = 72$ and $w^2 = 36$",
       r"$w = 6$ (a length is positive), so the rectangle is $6$ cm by $12$ cm.",
       r"$d^2 = 6^2 + 12^2 = 36 + 144 = 180$", r"$d = \sqrt{180} \approx 13.4$ cm"],
      num('round(math.sqrt(180), 1)', 13.4, subs={'w': 6, 'd': 'sqrt(180)'}), size='xl'),
]

WEEKS[5] = [
    Q(r"A $2.6$ m post stands upright in a hole in the ground. A $2.5$ m wire runs from the top of the post to a peg "
      r"in the ground, $1.5$ m from the base of the post. How deep is the hole?", r"$0.6$ m",
      [r"The wire, the ground and the part of the post above the ground form a right-angled triangle. The wire is "
       r"the hypotenuse.",
       r"Let $h$ m be the height of the post above the ground: $\ h^2 + 1.5^2 = 2.5^2$",
       r"$h^2 = 6.25 - 2.25 = 4$, so $h = 2$", r"Depth of the hole $= 2.6 - 2 = 0.6$ m"],
      num('2.6 - math.sqrt(2.5**2 - 1.5**2)', 0.6, subs={'h': 2}), size='xl'),
    Q(r"A club shares out its prize money, $\$x$. One team gets $\tfrac{1}{4}$ of it, a second team gets "
      r"$\tfrac{1}{5}$ and a third team gets $\tfrac{1}{6}$. The remaining $\$230$ goes to charity. Write an equation "
      r"and solve it to find $x$.", r"$x = 600$ (the prize money was $\$600$)",
      [r"$\dfrac{x}{4} + \dfrac{x}{5} + \dfrac{x}{6} + 230 = x$",
       r"Multiply both sides by $60$: $\ 15x + 12x + 10x + 13\,800 = 60x$", r"$37x + 13\,800 = 60x$",
       r"$23x = 13\,800$, so $x = 600$", r"Check: $150 + 120 + 100 + 230 = 600$ ✓"],
      num('230 / (1 - Fraction(1, 4) - Fraction(1, 5) - Fraction(1, 6))', 600, subs={'x': 600}), level=2,
      size='xl'),
    Q(r"What is the last digit of $3^{2026}$? Explain how you know.", r"$9$",
      [r"Look at the last digits of the powers of $3$: $\ 3^1 = 3$, $\ 3^2 = 9$, $\ 3^3 = 27$, $\ 3^4 = 81$, "
       r"$\ 3^5 = 243$, …",
       r"The last digits repeat in a cycle of four: $3, 9, 7, 1, 3, 9, 7, 1, \ldots$",
       r"$2026 = 4 \times 506 + 2$, so $3^{2026}$ is in position $2$ of the cycle.", r"The last digit is $9$."],
      num('pow(3, 2026, 10)', 9), size='xl'),
    Q(r"A straight line passes through the points $(1, 7)$ and $(-2, -5)$. Find the coordinates of the point where the "
      r"line crosses the $x$-axis.", r"$\left(-\tfrac{3}{4}, 0\right)$",
      [r"Gradient $m = \dfrac{7 - (-5)}{1 - (-2)} = \dfrac{12}{3} = 4$",
       r"Using $y = 4x + c$ and the point $(1, 7)$: $\ 7 = 4 \times 1 + c$, so $c = 3$",
       r"The line is $y = 4x + 3$.", r"On the $x$-axis $y = 0$: $\ 0 = 4x + 3$, so $x = -\dfrac{3}{4}$",
       r"The line crosses the $x$-axis at $\left(-\dfrac{3}{4}, 0\right)$."],
      num('Fraction(-3, 4)', '-3/4', subs={'c': 3, 'x': '-3/4'}), level=2, size='xl'),
]

WEEKS[6] = [
    Q(r"Show that $n^2 + n$ is even for every whole number $n$. (Hint: factorise.)",
      r"$n^2 + n = n(n + 1)$: a product of two consecutive whole numbers, one of which is even",
      [r"$n^2 + n = n(n + 1)$ (common factor $n$)",
       r"$n$ and $n + 1$ are consecutive whole numbers, so one of them is even.",
       r"An even number multiplied by any whole number is even, so $n(n + 1)$ is even.", r"So $n^2 + n$ is always even."],
      num('int(all((n * n + n) % 2 == 0 for n in range(10000)))', 1, show=False), size='xl'),
    Q(r"One pipe can fill a tank in $4$ hours. A second pipe can fill the same tank in $12$ hours. How long does it take "
      r"to fill the empty tank if both pipes are used together?", r"$3$ hours",
      [r"In $1$ hour the first pipe fills $\dfrac{1}{4}$ of the tank and the second pipe fills $\dfrac{1}{12}$ of it.",
       r"Together they fill $\dfrac{1}{4} + \dfrac{1}{12} = \dfrac{3}{12} + \dfrac{1}{12} = \dfrac{4}{12} = "
       r"\dfrac{1}{3}$ of the tank each hour.",
       r"So the tank is full after $3$ hours. (Or solve $\dfrac{t}{4} + \dfrac{t}{12} = 1$ to get $t = 3$.)"],
      num('1 / (Fraction(1, 4) + Fraction(1, 12))', 3, subs={'t': 3}), size='xl'),
    Q(r"In $\triangle ABC$, $\angle C = 90^\circ$, $AB = 15$ cm and $\sin A = \dfrac{3}{5}$. Find the lengths of $BC$ "
      r"and $AC$, and the value of $\tan B$.", r"$BC = 9$ cm, $\ AC = 12$ cm, $\ \tan B = \dfrac{4}{3}$",
      [r"Draw the triangle. $AB$ is the hypotenuse, and $BC$ is opposite $\angle A$.",
       r"$\sin A = \dfrac{BC}{AB}$, so $\dfrac{BC}{15} = \dfrac{3}{5}$ and $BC = 15 \times \dfrac{3}{5} = 9$ cm",
       r"$AC^2 = 15^2 - 9^2 = 225 - 81 = 144$, so $AC = 12$ cm",
       r"$\tan B = \dfrac{\text{opposite}}{\text{adjacent}} = \dfrac{AC}{BC} = \dfrac{12}{9} = \dfrac{4}{3}$"],
      num('15 * Fraction(3, 5)', 9, also=[('math.sqrt(15**2 - 9**2)', 12), ('Fraction(12, 9)', '4/3')],
          subs={'AB': 15, 'BC': 9, 'AC': 12}), level=1, size='xl'),
    Q(r"If $a : b = 3 : 4$ and $b : c = 6 : 7$, find (i) $a : c$ in simplest form, and (ii) the value of "
      r"$\dfrac{a + b}{c}$.", r"(i) $9 : 14$ $\quad$ (ii) $\dfrac{3}{2}$",
      [r"Make the $b$ parts the same: $\ a : b = 3 : 4 = 9 : 12$ and $b : c = 6 : 7 = 12 : 14$",
       r"So $a : b : c = 9 : 12 : 14$, and $a : c = 9 : 14$",
       r"Let $a = 9k$, $b = 12k$ and $c = 14k$ for some number $k$.",
       r"$\dfrac{a + b}{c} = \dfrac{9k + 12k}{14k} = \dfrac{21k}{14k} = \dfrac{3}{2}$"],
      num('Fraction(9 + 12, 14)', '3/2', texts=['9 : 14'], subs={'a': 9, 'b': 12, 'c': 14, 'k': 1}), size='xl'),
]
