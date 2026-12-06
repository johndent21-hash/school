"""Help Booklet section C: ratios and rates (all Stage 4, MA4-RAT-C-01)."""
from qlib import num

SECTION = dict(
    block='C', title='Ratios & rates',
    ideas=[
        r"A **ratio** compares quantities in the **same units**. Simplify a ratio like a fraction: divide every part by "
        r"the HCF.",
        r"To share an amount in a ratio, add the parts to find the total number of parts. Find one part, then multiply.",
        r"A **rate** compares quantities in **different units**, such as km/h or \$/kg. A unit rate is the amount for "
        r"$1$ unit.",
        r"To find the best buy, compare unit prices: the cost of the same amount of each item.",
        r"$\text{speed} = \dfrac{\text{distance}}{\text{time}}$. Check that the units match before you calculate.",
        r"To change km/h to m/s, multiply by $1000$ and divide by $3600$: that is, divide by $3.6$.",
    ],
    rules=[
        (r"Equivalent ratios", r"a : b = ka : kb \quad (k \ne 0)", 0, 'formula'),
        (r"Sharing in a ratio", r"\text{one part} = \dfrac{\text{amount}}{\text{total number of parts}}", 0, 'formula'),
        (r"Speed", r"\text{speed} = \dfrac{\text{distance}}{\text{time}}", 0, 'formula'),
        (r"Converting speeds", r"1 \text{ m/s} = 3.6 \text{ km/h}", 0, 'formula'),
        (r"Map scale 1 : n", r"\text{real distance} = n \times \text{map distance}", 0, 'formula'),
    ],
    mistakes=[
        (r"2.4 \text{ m} : 80 \text{ cm} = 2.4 : 80", r"2.4 \text{ m} : 80 \text{ cm} = 240 : 80 = 3 : 1",
         r"Change to the same units before you simplify.", 'text'),
        (r"\$60 \text{ in } 2 : 3 \to \$30, \ \$20", r"\$60 \text{ in } 2 : 3 \to \$24, \ \$36",
         r"Add the parts: $5$ parts, so one part is $\$60 \div 5 = \$12$.", 'text'),
        (r"2.5 \text{ h} = 2 \text{ h } 50 \text{ min}", r"2.5 \text{ h} = 2 \text{ h } 30 \text{ min}",
         r"$0.5$ of an hour is half of $60$ minutes: $30$ minutes.", 'text'),
        (r"54 \text{ km/h} = 54 \times 3.6 \text{ m/s}", r"54 \text{ km/h} = 54 \div 3.6 = 15 \text{ m/s}",
         r"The same speed is a smaller number in m/s than in km/h, so divide by $3.6$.", 'text'),
    ],
    worked=dict(title=r"Show your working.", parts=[
        dict(q=r"Simplify $0.6 : 1.5$.", level=0, ans=r"2 : 5",
             check=num('Fraction(6, 10) / Fraction(15, 10)', '2/5', show=False, texts=['2 : 5']), steps=[
            r"Multiply both parts by $10$: $\ 0.6 : 1.5 = 6 : 15$",
            r"Divide both parts by $3$: $\ 6 : 15 = 2 : 5$"]),
        dict(q=r"Share $\$350$ between Ava and Ben in the ratio $3 : 4$.", level=0, ans=r"Ava \$150, Ben \$200",
             check=num('Fraction(350, 7) * 3', 150, also=[('Fraction(350, 7) * 4', 200)]), steps=[
            r"Total number of parts $= 3 + 4 = 7$",
            r"One part $= \$350 \div 7 = \$50$",
            r"Ava gets $3 \times \$50 = \$150$ and Ben gets $4 \times \$50 = \$200$.",
            r"Check: $\ \$150 + \$200 = \$350$ ✓"]),
        dict(q=r"A car travels $210$ km in $2$ h $20$ min. Find its average speed.", level=0, ans=r"90 \text{ km/h}",
             check=num('210 / Fraction(7, 3)', 90), steps=[
            r"$20$ min is $\dfrac{20}{60} = \dfrac{1}{3}$ h, so the time is $\mixed{2}{1}{3} = \dfrac{7}{3}$ h",
            r"Speed $= 210 \div \dfrac{7}{3} = 210 \times \dfrac{3}{7} = 90$ km/h"]),
        dict(q=r"Convert $72$ km/h to m/s.", level=0, ans=r"20 \text{ m/s}", check=num('Fraction(72000, 3600)', 20),
             steps=[
            r"$72$ km/h means $72\,000$ m in $3600$ s.",
            r"$\dfrac{72\,000}{3600} = 20$ m/s $\quad$ (or $72 \div 3.6 = 20$)"]),
        dict(q=r"Pipe A fills a tank in $3$ hours and pipe B fills it in $6$ hours. How long do they take together?",
             level=0, ans=r"2 \text{ hours}", check=num('1 / (Fraction(1, 3) + Fraction(1, 6))', 2), steps=[
            r"In $1$ hour, A fills $\dfrac{1}{3}$ of the tank and B fills $\dfrac{1}{6}$ of it.",
            r"Together: $\ \dfrac{1}{3} + \dfrac{1}{6} = \dfrac{2}{6} + \dfrac{1}{6} = \dfrac{1}{2}$ of the tank each "
            r"hour",
            r"So the two pipes fill the tank in $2$ hours."]),
    ]),
    scaffold=dict(q=r"Which is the better buy: $2$ kg of rice for $\$5.40$, or $5$ kg for $\$12.50$?", level=0, steps=[
        r"**Step 1** Price per kg of the $2$ kg bag: $\quad \$5.40 \div 2 = \$\blank{2}$",
        r"**Step 2** Price per kg of the $5$ kg bag: $\quad \$12.50 \div 5 = \$\blank{2}$",
        r"**Step 3** The lower price per kg is the better buy: the $\blank{1.2}$ kg bag.",
    ], answer=r"The $5$ kg bag ($\$2.50$ per kg)", fills=[r"2.70", r"2.50", r"5"],
       check=num('Fraction(1250, 100) / 5', 2.5)),
    checks=[
        dict(q=r"Simplify the ratio $45 : 60 : 75$.", ans=r"$3 : 4 : 5$", level=0,
             check=num('(lambda g: (45 // g, 60 // g, 75 // g))(math.gcd(45, math.gcd(60, 75)))', (3, 4, 5),
                       show=False, texts=['3 : 4 : 5'])),
        dict(q=r"A $1.5$ L bottle of juice costs $\$4.35$. Find the cost per $100$ mL.", ans=r"$\$0.29$ ($29$ cents)",
             level=0, check=num('Fraction(435, 100) / 15', 0.29)),
        dict(q=r"On a map with a scale of $1 : 25\,000$, two towns are $8.4$ cm apart. Find the real distance in "
               r"kilometres.", ans=r"$2.1$ km", level=0, check=num('Fraction(84, 10) * 25000 / 100000', 2.1)),
    ],
)
