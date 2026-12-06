#!/usr/bin/env python3
"""Independent answer checker for data/book.json.

It reads the PRINTED maths (the LaTeX in each question, answer and worked-solution line), parses it with sympy, and
checks it again from scratch:

  value     the question's expression evaluates to the printed answer
  num       a word problem: a separate Python calculation (`py`) gives `want`, and `want` is in the printed answer
  expand    the printed answer equals the expansion and is fully expanded with like terms collected
  factor    the printed answer expands back to the question and is fully factorised
  simplify  the printed answer equals the question's expression and has no uncollected like terms
  solve     the printed answer is the only solution of the equation
  subject   the printed formula is the question's formula rearranged for the new subject
  custom    a check written for one question (see CUSTOM below)

Every accepted form must equal the answer. Every worked-solution line is checked too: each "=" in a line must be
true (in a `solve` question, each equation line must be true for the solution). Lines that cannot be parsed (words,
units) are counted and listed with --verbose. Exit code 1 if anything fails.
"""
import json, os, re, sys, itertools
from fractions import Fraction
import sympy as sp
from sympy.parsing.latex import parse_latex

HERE = os.path.dirname(os.path.abspath(__file__))
VERBOSE = '--verbose' in sys.argv


def math_segments(s):
    """The $...$ parts of a text (\\$ inside maths is a literal dollar sign)."""
    out, buf, math, i = [], '', False, 0
    while i < len(s):
        if s[i] == '\\' and s[i + 1:i + 2] == '$':
            buf += '\\$'; i += 2; continue
        if s[i] == '$':
            if math:
                out.append(buf)
            buf, math = '', not math; i += 1; continue
        buf += s[i]; i += 1
    return out


def prep(t):
    """Turn booklet LaTeX into something sympy's LaTeX parser reads the way a student would."""
    t = t.replace('\\dfrac', '\\frac').replace('\\tfrac', '\\frac')
    t = re.sub(r'\\mixed\{(-?\d+)\}\{(\d+)\}\{(\d+)\}', r'(\1+\\frac{\2}{\3})', t)
    t = t.replace('\\$', '').replace('\\left', '').replace('\\right', '')
    t = re.sub(r'\\%\s*\\text\{\s*of\s*\}', r'/100 \\times ', t)
    t = t.replace('\\%', '/100')
    t = re.sub(r'\\(,|;|!|quad|qquad)', ' ', t)
    t = t.replace('✓', '').replace('\\checkmark', '')
    t = re.sub(r'\\text\{\s*\}', '', t)
    if '\\text' in t:
        raise ValueError('words in the maths')         # e.g. "80% of the original": not parsed, just counted
    t = re.sub(r'(?<=\d) (?=\d{3}\b)', '', t)          # 12 000 -> 12000 (thin-space thousands)
    # 4xy(2x-3y) is multiplication, not a function; but leave commands such as \div ( alone
    t = re.sub(r'(\\[A-Za-z]+)|([A-Za-z0-9\)\}])(\s*)\(',
               lambda m: m.group(0) if m.group(1) else m.group(2) + ' \\cdot (', t)
    return t.strip()


def P(t):
    """Parse booklet LaTeX to a sympy expression (decimals become exact fractions)."""
    e = parse_latex(prep(t))
    if isinstance(e, sp.Basic):
        e = e.xreplace({f: sp.Rational(str(f)) for f in e.atoms(sp.Float)})
    return e


def same(a, b):
    try:
        return sp.simplify(sp.expand(a - b)) == 0
    except Exception:
        return False


def split_eq(seg):
    """Split a maths segment at top-level '=' signs (not inside braces)."""
    parts, depth, buf = [], 0, ''
    for ch in seg:
        if ch == '{': depth += 1
        if ch == '}': depth -= 1
        if ch == '=' and depth == 0:
            parts.append(buf); buf = ''
        else:
            buf += ch
    parts.append(buf)
    return [p for p in parts]


def flat_add(e):
    if e.is_Add:
        return [t for a in e.args for t in flat_add(a)]
    if e.is_Mul and len(e.args) == 2 and e.args[0] == -1 and e.args[1].is_Add:
        return [-t for t in flat_add(e.args[1])]
    return [e]


def is_expanded(e):
    for s in sp.preorder_traversal(e):
        if s.is_Mul and any(a.is_Add for a in s.args):
            return False
        if s.is_Pow and s.base.is_Add:
            return False
    terms = flat_add(e)
    return len(terms) == len(sp.Add.make_args(sp.expand(e)))


def ev(e):
    """Rebuild an unevaluated parse with evaluation on (flattens nested sums such as (2x + 3y) - 1)."""
    return e.func(*[ev(x) for x in e.args]) if e.args else e


def factors_of(e):
    if e.is_Mul:
        return [f for a in e.args for f in factors_of(a)]
    return [e]


def fully_factorised(ans, lead=None):
    """Product of a number, monomials and primitive polynomials with no common monomial factor that are
    irreducible over the rationals."""
    const, why = sp.Integer(1), []
    for f in factors_of(ans):
        if f.is_number:
            const *= f; continue
        base = ev(f.base if (f.is_Pow and f.exp.is_Integer) else f)
        if base.is_Symbol:
            continue
        if not base.is_Add:
            base = sp.expand(base)
            if not base.is_Add:
                continue
        syms = sorted(base.free_symbols, key=str)
        poly = sp.Poly(sp.expand(base), *syms)
        c, prim = poly.primitive()
        if abs(c) != 1:
            why.append(f'{base}: common number {c} left inside'); continue
        mono, _ = prim.terms_gcd()
        if any(mono):
            why.append(f'{base}: common pronumeral left inside'); continue
        fl = sp.factor_list(sp.expand(base))
        if len(fl[1]) != 1 or fl[1][0][1] != 1:
            why.append(f'{base}: factorises further ({sp.factor(base)})')
    if lead == 'neg' and not const < 0:
        why.append('the HCF taken out should be negative')
    return why


# ---------------------------------------------------------------------------------------------------- custom checks
def ck_brackets(spec, q):
    """Exactly one way to insert one pair of brackets gives the target, and it is the printed one."""
    toks = re.findall(r'\d+|[-+*/]', spec['expr'])
    nums = [i for i, t in enumerate(toks) if re.fullmatch(r'\d+', t) or (t == '-' and i == 0)]
    # operand positions: a leading '-' belongs to the first number
    ops = []
    i = 0
    while i < len(toks):
        if i == 0 and toks[0] == '-':
            ops.append(('-' + toks[1],)); i += 2; continue
        if re.fullmatch(r'\d+', toks[i]):
            ops.append((toks[i],))
        else:
            ops.append(toks[i])
        i += 1
    operands = [k for k, t in enumerate(ops) if isinstance(t, tuple)]
    hits = set()
    for a, b in itertools.combinations(operands, 2):
        s = ''
        for k, t in enumerate(ops):
            piece = t[0] if isinstance(t, tuple) else t
            if k == a: s += '('
            s += piece
            if k == b: s += ')'
        if Fraction(sp.Rational(sp.sympify(s))) == spec['target'] and not (a == operands[0] and b == operands[-1]):
            hits.add(s.replace(' ', ''))
    want = spec['answer'].replace(' ', '')
    if hits != {want}:
        return [f'placements giving {spec["target"]}: {sorted(hits)}; printed {want}']
    ans = math_segments(q['ans'])[0]
    lhs = P(split_eq(ans)[0])
    if not same(lhs, sp.Integer(spec['target'])):
        return ['printed answer does not evaluate to the target']
    return []


CUSTOM = {'brackets': ck_brackets}


# ---------------------------------------------------------------------------------------------------- main checks
def check_question(q):
    errs, chk = [], q.get('check') or {}
    kind = chk.get('kind')
    segs = math_segments(q['q'])
    aseg = math_segments(q['ans'])

    def qexpr():
        return P(chk['expr']) if 'expr' in chk else P(segs[chk.get('seg', 0)])

    def aexpr(i=0):
        a = chk.get('ans') or aseg[i]
        return P(split_eq(a)[-1]) if kind not in ('solve', 'subject') else P(a)

    try:
        if kind == 'value':
            v = qexpr()
            v = v.doit() if hasattr(v, 'doit') else v
            for part in split_eq(aseg[0]):
                if not same(P(part), v):
                    errs.append(f'value: answer part {part!r} != {sp.nsimplify(v)}')
        elif kind == 'num':
            env = dict(Fraction=Fraction, sqrt=sp.sqrt, pi=sp.pi, round=round, Rational=sp.Rational)
            got = eval(chk['py'], env)
            want = chk['want']
            if abs(float(got) - float(want)) > 1e-9:
                errs.append(f'num: {chk["py"]} = {got}, not {want}')
            for w in [want] + ([chk['pct']] if 'pct' in chk else []):
                txt = format_num(w)
                if txt not in q['ans'].replace('{,}', '').replace(r'\,', '').replace(' ', ''):
                    errs.append(f'num: {txt} not found in printed answer {q["ans"]!r}')
            if 'pct' in chk and abs(float(got) * 100 - chk['pct']) > 1e-9:
                errs.append('num: percentage does not match the decimal')
        elif kind == 'expand':
            e, a = qexpr(), aexpr()
            if not same(sp.expand(e), a):
                errs.append(f'expand: {a} != {sp.expand(e)}')
            if not is_expanded(a):
                errs.append(f'expand: answer {a} is not fully expanded and simplified')
        elif kind == 'factor':
            e, a = qexpr(), aexpr()
            if not same(sp.expand(e), sp.expand(a)):
                errs.append(f'factor: {a} does not expand to {sp.expand(e)}')
            errs += ['factor: ' + w for w in fully_factorised(a, chk.get('lead'))]
        elif kind == 'simplify':
            e, a = qexpr(), aexpr()
            if not same(sp.together(e), sp.together(a)):
                errs.append(f'simplify: {a} != {sp.simplify(e)}')
            if not is_expanded(sp.numer(sp.together(a))) and chk.get('form') != 'any':
                errs.append(f'simplify: answer {a} has uncollected terms')
        elif kind == 'solve':
            eq = qexpr(); var = sp.Symbol(chk['var'])
            sols = set(sp.solve(sp.Eq(eq.lhs, eq.rhs) if isinstance(eq, sp.Equality) else eq, var))
            ans = aexpr()
            got = {ans.rhs} if isinstance(ans, sp.Equality) and ans.lhs == var else None
            if got is None or {sp.nsimplify(g) for g in got} != {sp.nsimplify(s) for s in sols}:
                errs.append(f'solve: printed {ans}, solutions are {sols}')
        elif kind == 'subject':
            eq = qexpr(); var = sp.Symbol(chk['var'])
            sols = sp.solve(sp.Eq(eq.lhs, eq.rhs), var)
            ans = aexpr()
            if not (isinstance(ans, sp.Equality) and ans.lhs == var and len(sols) == 1 and same(ans.rhs, sols[0])):
                errs.append(f'subject: printed {ans}, should be {var} = {sols}')
        elif kind == 'custom':
            errs += CUSTOM[chk['name']](chk, q)
        else:
            errs.append(f'no check given (kind={kind!r})')
    except Exception as ex:
        errs.append(f'{kind}: could not check ({type(ex).__name__}: {ex})')

    # accepted forms must equal the answer
    if kind in ('value', 'expand', 'factor', 'simplify') and q.get('accept'):
        try:
            ref = P(split_eq(aseg[0])[-1])
            for f in q['accept']:
                for s in math_segments(f):
                    if not same(P(split_eq(s)[-1]), ref):
                        errs.append(f'accepted form {s!r} differs from the answer')
        except Exception as ex:
            errs.append(f'accepted forms: could not check ({ex})')
    sol_errs, unchecked = check_lines(q['sol'], kind, chk, q)
    return errs + sol_errs, unchecked


def check_lines(lines, kind, chk, q):
    """Every '=' in the worked solution must be true (in solve questions: every equation true at the solution)."""
    errs, unchecked, sol = [], [], None
    if kind == 'solve':
        try:
            a = P(math_segments(q['ans'])[0])
            sol = {sp.Symbol(chk['var']): a.rhs}
        except Exception:
            sol = None
    for line in lines:
        for seg in math_segments(line):
            if '\\approx' in seg or '\\neq' in seg or '<' in seg or '>' in seg or '\\le' in seg or '\\ge' in seg:
                unchecked.append(seg); continue
            parts = split_eq(seg)
            if len(parts) < 2:
                continue
            try:
                ex = [P(p) for p in parts if p.strip()]
            except Exception:
                unchecked.append(seg); continue
            if len(ex) < 2:
                continue
            if kind == 'solve' and any(e.free_symbols for e in ex):
                if sol is None:
                    unchecked.append(seg); continue
                vals = [e.subs(sol) for e in ex]
                if not all(same(v, vals[0]) for v in vals[1:]):
                    errs.append(f'worked line not true at the solution: {seg!r}')
            else:
                if not all(same(e, ex[0]) for e in ex[1:]):
                    errs.append(f'worked line not true: {seg!r}')
    return errs, unchecked


def format_num(w):
    if isinstance(w, float) and w.is_integer():
        w = int(w)
    return str(w)


def check_fills(sc):
    """Put the printed answers into the gaps, in order: there must be one per gap, and every '=' must then be true."""
    fills = list(sc['fills'])
    n_blank = sum(len(re.findall(r'\\blank\{[^}]*\}', st)) for st in sc['steps'])
    if n_blank != len(fills):
        return [f'{n_blank} gaps but {len(fills)} answers']
    errs, it = [], iter(fills)
    for st in sc['steps']:
        filled = re.sub(r'\\blank\{[^}]*\}', lambda m: '{' + next(it) + '}', st)
        for seg in math_segments(filled):
            seg = re.sub(r'\\quad|\\,', ' ', seg)
            if '=' not in seg:
                continue
            try:
                parts = [P(x) for x in seg.split('=')]
            except Exception as ex:
                errs.append(f'could not check {seg!r} ({ex})'); continue
            for l, r in zip(parts, parts[1:]):
                if not same(sp.simplify(l - r), 0):
                    errs.append(f'with the answers filled in, {seg!r} is false')
    return errs


def check_help(sec):
    errs = []
    for label, rule, _ in sec.get('rules', []):
        l, r = split_eq(rule)
        if not same(sp.expand(P(l)), sp.expand(P(r))):
            errs.append(f'rule {label}: {rule} is not an identity')
    for wrong, right, _ in sec.get('mistakes', []):
        wl, wr = split_eq(wrong)
        if 'does not factorise' in right:
            fl = sp.factor_list(P(wl))
            if len(fl[1]) != 1:
                errs.append(f'mistake {wrong}: it does factorise')
            continue
        rl, rr = split_eq(right)
        if not same(sp.expand(P(rl)), sp.expand(P(rr))):
            errs.append(f'mistake fix {right} is not true')
        wrong_ok = same(sp.expand(P(wl)), sp.expand(P(wr))) and not fully_factorised(P(wr))
        if wrong_ok:
            errs.append(f'mistake {wrong} is actually correct')
    for part in sec.get('worked', {}).get('parts', []):
        fake = dict(q=f"${part['q']}$", ans=f"${part['ans']}$", sol=part['steps'],
                    check=dict(kind='factor', lead=part.get('lead')) if sec['block'] == 'G' else part.get('check'))
        e, _ = check_question(fake)
        errs += [f'worked {part["q"]}: {x}' for x in e]
    sc = sec.get('scaffold')
    if sc:
        c = sc['check']
        fake = dict(q=f"${c['expr']}$", ans=f"${c['ans']}$", sol=[], check=dict(kind=c['kind'], lead=c.get('lead')))
        e, _ = check_question(fake)
        errs += [f'scaffold: {x}' for x in e]
        errs += [f'scaffold: {x}' for x in check_fills(sc)]
    for i, qc in enumerate(sec.get('checks', []), 1):
        c = qc['check']
        fake = dict(q=f"${c['expr']}$", ans=f"${c['ans']}$", sol=[], check=dict(kind=c['kind'], lead=c.get('lead')))
        e, _ = check_question(fake)
        errs += [f'quick check {i}: {x}' for x in e]
    return errs


def main():
    book = json.load(open(os.path.join(HERE, '..', 'data', 'book.json')))
    bad, total, nun = 0, 0, 0
    for w in book['weeks']:
        for b in w['blocks']:
            for q in b['qs'] + []:
                total += 1
                errs, unchecked = check_question(q)
                nun += len(unchecked)
                if errs:
                    bad += 1
                    print(f"✗ {q['id']}: " + ' | '.join(errs))
                elif VERBOSE and unchecked:
                    print(f"  {q['id']} lines not parsed: {unchecked}")
        for q in w['challenge']:
            total += 1
            errs, unchecked = check_question(q)
            nun += len(unchecked)
            if errs:
                bad += 1
                print(f"✗ {q['id']}: " + ' | '.join(errs))
    for sec in book['help']:
        errs = check_help(sec)
        if errs:
            bad += 1
            print(f"✗ Help §{sec['block']}: " + ' | '.join(errs))
    print(f'{total} questions checked, {len(book["help"])} help sections; {bad} with problems; '
          f'{nun} worked-solution segments could not be parsed (words/units)')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
