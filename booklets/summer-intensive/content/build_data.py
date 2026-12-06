#!/usr/bin/env python3
"""Collects every block, challenge set and Help Booklet section into data/book.json.

  python3 content/build_data.py           everything (stops if a block or week is missing)
  python3 content/build_data.py --proof   whatever exists so far (for the style proof)
"""
import importlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, 'blocks'), os.path.join(HERE, 'help')]

# The ten topic blocks. n = questions per week. outcomes: (code, level) with level 0 Stage 4, 1 Stage 5 core,
# 2 Stage 5 Advanced path (NESA Mathematics K-10 Syllabus 2022).
BLOCKS = {
    'A': dict(title='Integers, order of operations & estimation', n=6,
              outcomes=[('MA4-INT-C-01', 0), ('MA4-FRC-C-01', 0), ('MA5-MAG-C-01', 1)]),
    'B': dict(title='Fractions, decimals & percentages', n=10, outcomes=[('MA4-FRC-C-01', 0)]),
    'C': dict(title='Ratios & rates', n=6, outcomes=[('MA4-RAT-C-01', 0)]),
    'D': dict(title='Indices & scientific notation', n=12,
              outcomes=[('MA4-IND-C-01', 0), ('MA5-IND-C-01', 1), ('MA5-MAG-C-01', 1), ('MA5-IND-P-01', 2)]),
    'E': dict(title='Algebra: simplify, substitute & algebraic fractions', n=8,
              outcomes=[('MA4-ALG-C-01', 0), ('MA5-ALG-C-01', 1), ('MA5-ALG-P-01', 2), ('MA5-ALG-P-02', 2)]),
    'F': dict(title='Expanding', n=14, outcomes=[('MA4-ALG-C-01', 0), ('MA5-ALG-C-01', 1), ('MA5-ALG-P-02', 2)]),
    'G': dict(title='Factorising with common factors', n=14, outcomes=[('MA4-ALG-C-01', 0), ('MA5-ALG-P-01', 2)]),
    'H': dict(title='Equations, formulas & changing the subject', n=12,
              outcomes=[('MA4-EQU-C-01', 0), ('MA5-EQU-C-01', 1), ('MA5-EQU-P-02', 2)]),
    'I': dict(title='Linear relationships', n=6,
              outcomes=[('MA4-LIN-C-01', 0), ('MA5-LIN-C-01', 1), ('MA5-LIN-C-02', 1), ('MA5-LIN-P-01', 2)]),
    'J': dict(title='Geometry & pre-trigonometry', n=8,
              outcomes=[('MA4-ANG-C-01', 0), ('MA4-GEO-C-01', 0), ('MA4-PYT-C-01', 0), ('MA5-GEO-C-01', 1),
                        ('MA5-TRG-C-01', 1)]),
}
LETTERS = 'ABCDEFGHIJ'

# Block order for each week: six rows of a balanced (Williams) Latin square. Every block sits in a different
# position each week, and no block follows the same block twice.
_FIRST = [0, 1, 9, 2, 8, 3, 7, 4, 6, 5]
ORDER = {w: [LETTERS[(i + w - 1) % 10] for i in _FIRST] for w in range(1, 7)}

WEEKS = {
    1: dict(name='Lagoon', c='-0.8 + 0.156i', level='Solid Stage 4',
            strategy=('Spaced practice',
                      'Little and often beats one long session. Do about 15–17 questions a day, six days a week, '
                      'instead of all 100 at once. Short gaps between practice make it stick.')),
    2: dict(name='Ember', c='-0.7269 + 0.1889i', level='Stage 4 extended · Stage 5 core begins ★',
            strategy=('The 10-minute stuck rule',
                      'Stuck? Give it a real go for 10 minutes: reread, draw a diagram, try simpler numbers, check '
                      'the Help Booklet. Still stuck? Read the worked solution, then cover it and redo the question.')),
    3: dict(name='Nebula', c='-0.4 + 0.6i', level='Stage 5 core · first Advanced path ★★',
            strategy=('Redo mistakes 2 days later',
                      'Log every wrong answer with its fix. Two days later, redo those questions without looking. '
                      'Only tick a mistake off when you get it right on your own.')),
    4: dict(name='Rainforest', c='-0.75 + 0.11i', level='Stage 5 core and Advanced path',
            strategy=('Self-explanation',
                      'After each step, say why it is allowed: “I can divide both sides by 3 because …”. '
                      'Explaining your own steps is how a method starts to make sense.')),
    5: dict(name='Reef', c='-0.835 - 0.2321i', level='Year 9 Advanced standard',
            strategy=('Retrieval practice',
                      'Before each session, write the key rules for one block from memory, with no peeking. '
                      'Then check them against the Help Booklet and fix any gaps.')),
    6: dict(name='Aurora', c='-0.70176 - 0.3842i', level='Year 9 Advanced standard · the finale',
            strategy=('Growth mindset: mistakes are information',
                      'Look back at your Week 1 error log. Which mistakes have disappeared? Write down one skill '
                      'you can do now that you could not do in Week 1.')),
}


def load(modname):
    try:
        return importlib.import_module(modname)
    except ModuleNotFoundError:
        return None


def main(proof=False):
    weeks = []
    for w in range(1, 7):
        blocks, n = [], 0
        for b in ORDER[w]:
            mod = load(b.lower())
            wk = getattr(mod, 'WEEKS', {}).get(w) if mod else None
            if wk is None:
                if proof:
                    continue
                sys.exit(f'Missing block {b} for week {w}')
            qs = wk['qs']
            if len(qs) != BLOCKS[b]['n'] and not proof:
                sys.exit(f'Block {b} week {w} has {len(qs)} questions, needs {BLOCKS[b]["n"]}')
            for k, q in enumerate(qs, 1):
                n += 1
                q.update(id=f'W{w}-{b}{k}', week=w, block=b, k=k, num=n)
            blocks.append(dict(block=b, calc=wk['calc'], qs=qs, level=max(q['level'] for q in qs)))
        ch = load('challenge')
        challenge = getattr(ch, 'WEEKS', {}).get(w, []) if ch else []
        if len(challenge) != 4 and not proof:
            sys.exit(f'Week {w} needs 4 challenge questions, has {len(challenge)}')
        for k, q in enumerate(challenge, 1):
            n += 1
            q.update(id=f'W{w}-X{k}', week=w, block='X', k=k, num=n)
        if not proof and n != 100:
            sys.exit(f'Week {w} has {n} questions, not 100')
        weeks.append(dict(WEEKS[w], n=w, order=ORDER[w], blocks=blocks, challenge=challenge, total=n))
    help_sections = []
    for b in LETTERS:
        mod = load(f'help_{b.lower()}')
        sec = getattr(mod, 'SECTION', None) if mod else None
        if sec is None:
            if proof:
                continue
            sys.exit(f'Missing Help Booklet section {b}')
        help_sections.append(sec)
    book = dict(blocks=BLOCKS, weeks=weeks, help=help_sections)
    out = os.path.join(HERE, '..', 'data', 'book.json')
    with open(out, 'w') as f:
        json.dump(book, f, ensure_ascii=False, indent=1)
    nq = sum(len(b['qs']) for w in weeks for b in w['blocks']) + sum(len(w['challenge']) for w in weeks)
    print(f'data/book.json: {nq} questions, {len(help_sections)} help sections')


if __name__ == '__main__':
    main(proof='--proof' in sys.argv)
