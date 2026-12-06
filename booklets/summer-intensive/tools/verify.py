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


UNITS = ('mm|cm|m|km|g|kg|t|mL|L|kL|s|min|h|km/h|m/s|cm/s|L/min|\\\\\\$/kg|\\\\\\$/h|ha|days?|hours?|minutes?|'
         'seconds?|weeks?|years?|people|students|units?|litres?|metres?|cents?|pages?|laps?|beats?|words?')


def prep(t):
    """Turn booklet LaTeX into something sympy's LaTeX parser reads the way a student would."""
    t = t.replace('\\dfrac', '\\frac').replace('\\tfrac', '\\frac')
    t = re.sub(r'\\mixed\{(-?\d+)\}\{(\d+)\}\{(\d+)\}', r'(\1+\\frac{\2}{\3})', t)
    t = t.replace('\\$', '').replace('\\left', '').replace('\\right', '')
    t = re.sub(r'\\%\s*\\text\{\s*of\s*\}', r'/100 \\times ', t)
    t = t.replace('\\%', '/100')
    t = re.sub(r'\\text\{\s*of\s*\}', r'\\times ', t)                 # 1/8 of 240
    t = re.sub(r'\\(,|;|!|quad|qquad|\s)', ' ', t)
    t = t.replace('✓', '').replace('\\checkmark', '')
    t = re.sub(r'\\text\{\s*\}', '', t)
    t = re.sub(r'\^\{?\\circ\}?|\\degree', '', t)
    t = re.sub(r'\\(?:text|mathrm)\{\s*(?:' + UNITS + r')\s*\}(?:\^\{?[23]\}?)?', '', t)
    if '\\text' in t:
        raise ValueError('words in the maths')         # e.g. "80% of the original": not parsed, just counted
    t = re.sub(r'(?<=\d) (?=\d{3}\b)', '', t)          # 12 000 -> 12000 (thin-space thousands)
    t = re.sub(r'\\pi\s*\(', r'\\pi \\cdot (', t)                  # 2\pi(r + h) is a product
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
    return len(terms) == len(sp.Add.make_args(sp.expand(ev(e))))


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


def ck_line(spec, q):
    """The printed answer is a straight line y = mx + c (or ax + by + c = 0 with form='general') that passes through
    every point in pts, and has gradient m / y-intercept c when they are given."""
    seg = spec.get('ans') or math_segments(q['ans'])[0]
    e = P(seg)
    x, y = sp.Symbol('x'), sp.Symbol('y')
    errs = []
    if spec.get('form') == 'general':
        if not (isinstance(e, sp.Equality) and e.rhs == 0):
            return ['line: not in the form ax + by + c = 0']
        f = sp.expand(ev(e.lhs))
        a, b = f.coeff(x), f.coeff(y)
        if not (all(v.is_integer for v in [a, b, f.subs({x: 0, y: 0})]) and a > 0):
            errs.append('line: general form should have integer coefficients and a > 0')
        if sp.gcd_list([a, b, f.subs({x: 0, y: 0})]) != 1:
            errs.append('line: general form coefficients share a common factor')
        rhs = sp.solve(f, y)[0]
    else:
        if not (isinstance(e, sp.Equality) and e.lhs == y and not e.rhs.has(y)):
            return ['line: answer is not of the form y = ...']
        rhs = e.rhs
    if sp.degree(sp.expand(rhs), x) > 1:
        errs.append('line: not linear')
    for px, py in spec.get('pts', []):
        if not same(rhs.subs(x, sp.nsimplify(px)), sp.nsimplify(py)):
            errs.append(f'line: ({px}, {py}) is not on {seg}')
    if 'm' in spec and not same(sp.diff(rhs, x), sp.nsimplify(spec['m'])):
        errs.append(f'line: gradient is {sp.diff(rhs, x)}, not {spec["m"]}')
    if 'c' in spec and not same(rhs.subs(x, 0), sp.nsimplify(spec['c'])):
        errs.append(f'line: y-intercept is {rhs.subs(x, 0)}, not {spec["c"]}')
    return errs


CUSTOM = {'brackets': ck_brackets, 'line': ck_line}


# ---------------------------------------------------------------------------------------------------- main checks
def check_question(q):
    errs, chk = [], q.get('check') or {}
    kind = chk.get('kind')
    segs = math_segments(q['q'])
    aseg = math_segments(q['ans'])

    def qexpr():
        if 'expr' in chk:
            return P(chk['expr'])
        if chk.get('seg') is None:                  # solve / subject: the first equation in the question
            return P(next(g for g in segs if '=' in g) if kind in ('solve', 'subject') else segs[0])
        return P(segs[chk['seg']])

    def aexpr(i=0):
        a = chk.get('ans') or aseg[i]
        return P(split_eq(a)[-1]) if kind not in ('solve', 'subject') else P(a)

    try:
        if kind == 'value':
            v = qexpr()
            v = v.doit() if hasattr(v, 'doit') else v
            for part in split_eq(chk.get('ans') or aseg[0]):
                if not same(P(part), v):
                    errs.append(f'value: answer part {part!r} != {sp.nsimplify(v)}')
            errs += form_errors(chk, chk.get('ans') or aseg[0])
        elif kind == 'num':
            env = dict(Fraction=Fraction, sqrt=sp.sqrt, pi=sp.pi, round=round, Rational=sp.Rational, math=__import__('math'))
            tol = chk.get('tol', 1e-9)
            shown = norm_ans(q['ans'])
            for py, want in [(chk['py'], chk['want'])] + [tuple(x) for x in chk.get('also', [])]:
                got = eval(py, env)
                if isinstance(want, (list, tuple)):
                    if len(got) != len(want) or any(abs(float(g) - to_num(w)) > tol for g, w in zip(got, want)):
                        errs.append(f'num: {py} = {got}, not {want}')
                    texts = ['(' + ','.join(format_num(w) for w in want) + ')']
                else:
                    if abs(float(got) - to_num(want)) > tol:
                        errs.append(f'num: {py} = {got}, not {want}')
                    texts = [format_num(want)]
                if chk.get('show', True):
                    errs += [f'num: {t} not found in printed answer {q["ans"]!r}' for t in texts if not shown_in(t, shown)]
            if 'pct' in chk:
                if not shown_in(format_num(chk['pct']), shown):
                    errs.append(f'num: {chk["pct"]} not found in printed answer')
                if abs(float(eval(chk['py'], env)) * 100 - chk['pct']) > 1e-9:
                    errs.append('num: percentage does not match the decimal')
            for t in chk.get('texts', []):
                if norm_ans(t) not in shown:
                    errs.append(f'num: {t!r} not found in printed answer {q["ans"]!r}')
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
            if not is_expanded(sp.fraction(a)[0]) and chk.get('form') != 'any':
                errs.append(f'simplify: answer {a} has uncollected terms')
            errs += form_errors(chk, split_eq(chk.get('ans') or aseg[0])[-1])
        elif kind == 'solve':
            eq = qexpr(); var = sp.Symbol(chk['var'])
            sols = set(sp.solve(sp.Eq(eq.lhs, eq.rhs) if isinstance(eq, sp.Equality) else eq, var))
            got = printed_solutions(q, chk)
            if got is None or {sp.nsimplify(g) for g in got} != {sp.nsimplify(x) for x in sols}:
                errs.append(f'solve: printed {got}, solutions are {sols}')
        elif kind == 'subject':
            eq, ans = qexpr(), aexpr()
            if chk.get('pos'):
                rep = {x: sp.Symbol(x.name, positive=True) for x in eq.free_symbols | ans.free_symbols}
                eq, ans = eq.xreplace(rep), ans.xreplace(rep)
                var = sp.Symbol(chk['var'], positive=True)
            else:
                var = sp.Symbol(chk['var'])
            sols = sp.solve(sp.Eq(eq.lhs, eq.rhs), var)
            ok = isinstance(ans, sp.Equality) and ans.lhs == var and (
                any(same(ans.rhs, x) for x in sols) if chk.get('branch') else (len(sols) == 1 and same(ans.rhs, sols[0])))
            if not ok:
                errs.append(f'subject: printed {ans}, should be {var} = {sols}')
        elif kind == 'custom':
            errs += CUSTOM[chk['name']](chk, q)
        elif kind == 'reason':
            pass                                          # an explanation: read by hand (listed with --verbose)
        else:
            errs.append(f'no check given (kind={kind!r})')
    except Exception as ex:
        errs.append(f'{kind}: could not check ({type(ex).__name__}: {ex})')

    # accepted forms must equal the answer (and name the same unknown: k = -2.5 for k = -5/2)
    if q.get('accept'):
        try:
            ref_parts = split_eq(aseg[0])
            ref = P(ref_parts[-1])
            ref_lhs = ref_parts[0].strip() if len(ref_parts) > 1 and re.fullmatch(r'\s*[A-Za-z]\s*', ref_parts[0]) else None
            for f in q['accept']:
                for s in math_segments(f):
                    parts = split_eq(s)
                    if not same(P(parts[-1]), ref):
                        errs.append(f'accepted form {s!r} differs from the answer')
                    if ref_lhs and (len(parts) < 2 or parts[0].strip() != ref_lhs):
                        errs.append(f'accepted form {s!r} does not give {ref_lhs}')
        except Exception as ex:
            errs.append(f'accepted forms: could not check ({ex})')
    sol_errs, unchecked = check_lines(q['sol'], kind, chk, q)
    return errs + sol_errs, unchecked


def check_lines(lines, kind, chk, q):
    """Every '=' in the worked solution must be true (in solve questions: every equation true at the solution)."""
    errs, unchecked, sols = [], [], None
    if kind == 'solve':
        try:
            sols = [{sp.Symbol(chk['var']): v} for v in printed_solutions(q, chk)]
        except Exception:
            sols = None
    elif kind == 'custom' and chk.get('name') == 'line':   # equations of the line must agree with the answer
        try:
            a = ev(P(chk.get('ans') or math_segments(q['ans'])[0]))
            y = sp.Symbol('y')
            sols = [{y: sp.solve(a.lhs - a.rhs, y)[0]}]
        except Exception:
            sols = None
    elif kind == 'subject':
        try:
            a = P(chk.get('ans') or math_segments(q['ans'])[0])
            sols = [{a.lhs: a.rhs}]
            if chk.get('pos'):
                sols = [{sp.Symbol(a.lhs.name, positive=True): a.rhs.xreplace({x: sp.Symbol(x.name, positive=True) for x in a.rhs.free_symbols})}]
        except Exception:
            sols = None
    raw = chk.get('subs') or {}
    names = {k: v for k, v in raw.items() if re.fullmatch(r'[A-Z]{2,3}', k)}     # AB = 6: put in before parsing
    subs = {sp.Symbol(k): sp.sympify(v, rational=True) for k, v in raw.items() if k not in names}
    for line in lines:
        segs = []
        for seg in math_segments(line):                   # x = \pm 7: check both signs
            segs += [seg.replace('\\pm', '+'), seg.replace('\\pm', '-')] if '\\pm' in seg else [seg]
        for seg in segs:
            for a, b in chk.get('rep') or []:
                seg = seg.replace(a, b)
            seg = re.sub(r'\\angle\s*', '', seg)                # \angle ABC is the name ABC
            for k, v in names.items():
                seg = re.sub(r'(?<![A-Za-z\\])' + k + r'(?![A-Za-z])', '(' + str(v) + ')', seg)
            if re.search(r'\\(?:le|ge|leq|geq|neq|approx|ne)(?![A-Za-z])|<|>', seg):
                unchecked.append(seg); continue
            parts = split_eq(seg)
            if len(parts) < 2:
                continue
            if re.search(r'(?<!\\):', seg):                 # ratios: 24 : 36 = 2 : 3
                e = ratio_line(parts)
                if e is None:
                    unchecked.append(seg)
                elif e:
                    errs.append(f'worked line not true: {seg!r}')
                continue
            pairs = coord_parts(parts)
            if pairs is not None:                          # midpoints and points: M = ((2 + 8)/2, (4 + 8)/2) = (5, 6)
                if len(pairs) >= 2 and any(len(a) != len(pairs[0]) or not all(same(x, y) for x, y in zip(a, pairs[0]))
                                           for a in pairs[1:]):
                    errs.append(f'worked line not true: {seg!r}')
                continue
            if '\\ldots' in seg:                            # truncated decimals: 400/52 = 7.6923...
                try:
                    vals = [float(P(p.replace('\\ldots', ''))) for p in parts if p.strip()]
                    k = min(len(d) for d in re.findall(r'\.(\d+)\\ldots', seg)) if re.search(r'\.\d+\\ldots', seg) else 4
                    if any(abs(v - vals[0]) > 5 * 10 ** -k * max(1, abs(vals[0]) / 10) for v in vals[1:]):
                        errs.append(f'worked line not true: {seg!r}')
                except Exception:
                    unchecked.append(seg)
                continue
            ex, bad = [], False
            for p in parts:                                # a part in words is left out; the rest must still agree
                if p.strip():
                    try:
                        ex.append(P(p))
                    except Exception:
                        bad = True
            if bad:
                unchecked.append(seg)
            if len(ex) < 2:
                continue
            if kind in ('num', 'custom', 'reason'):        # v = 12 + (-3)(5), PQ = 5 - 1: skip names and subjects
                ex = [e for e in ex if not (isinstance(e, sp.Symbol) and e not in subs) and not is_name(e, subs)]
                if len(ex) < 2:
                    continue
            if subs:
                ex = [e.subs(subs) if isinstance(e, sp.Basic) else e for e in ex]
            if (kind in ('solve', 'subject') or (kind == 'custom' and chk.get('name') == 'line')) \
                    and any(e.free_symbols for e in ex):
                if sols is None:
                    unchecked.append(seg); continue
                if kind == 'subject' and chk.get('pos'):
                    ex = [e.xreplace({x: sp.Symbol(x.name, positive=True) for x in e.free_symbols}) for e in ex]
                good = False
                for sol in sols:
                    vals = [e.subs(sol).subs(subs) if subs else e.subs(sol) for e in ex]
                    if all(same(v, vals[0]) for v in vals[1:]):
                        good = True
                if not good:
                    errs.append(f'worked line not true at the solution: {seg!r}')
            else:
                if not all(same(e, ex[0]) for e in ex[1:]):
                    errs.append(f'worked line not true: {seg!r}')
    return errs, unchecked


def form_errors(chk, latex):
    """Checks on how the printed answer is written.
      sci   scientific notation a x 10^n with 1 <= a < 10
      pos   no negative indices
      neg   uses a negative index
      mono  one number and each pronumeral at most once in the numerator and in the denominator"""
    errs, f = [], chk.get('form')
    t = latex.replace(' ', '')
    if f == 'sci' and not re.fullmatch(r'-?[1-9](\.\d+)?\\times10\^(\{-?\d+\}|\d)', t):
        errs.append(f'form: {latex!r} is not in scientific notation')
    if f in ('pos', 'mono') and re.search(r'\^\{?-', t):
        errs.append(f'form: {latex!r} has a negative index')
    if f == 'neg' and not re.search(r'\^\{?-', t):
        errs.append(f'form: {latex!r} should use a negative index')
    if f in ('mono', 'pos'):
        m = re.fullmatch(r'-?\\d?frac\{(.*)\}\{(.*)\}', t)
        for piece in ([m.group(1), m.group(2)] if m else [t]):
            letters = re.findall(r'[a-z]', re.sub(r'\\[a-z]+', '', piece))
            if len(letters) != len(set(letters)):
                errs.append(f'form: a pronumeral appears twice in {piece!r}')
            if len(re.findall(r'(?<![\^{\d.])\d+', piece)) > 1:
                errs.append(f'form: more than one number in {piece!r}')
    return errs


def is_name(e, subs=()):
    """A segment or angle name such as PQ, AB or AC^2 (capital letters, perhaps squared), or a trig ratio of a named
    angle such as sin(theta) or sin(P): not an amount. Letters given a value in subs are amounts."""
    if not isinstance(e, sp.Basic):
        return False
    if isinstance(e, (sp.sin, sp.cos, sp.tan)) and isinstance(e.args[0], sp.Symbol) and e.args[0] not in subs:
        return True

    def cap(f):
        if isinstance(f, sp.Pow) and f.exp.is_Integer:
            f = f.base
        return isinstance(f, sp.Symbol) and f not in subs and re.fullmatch(r'[A-Z]', f.name) is not None
    if e.is_Mul:
        return all(cap(f) for f in e.args)
    return isinstance(e, sp.Pow) and cap(e)


def coord_parts(parts):
    """If the parts of a line are coordinate pairs such as (5, 6) or B(5, -6), return them parsed (parts that are just
    a name, like M, are dropped); otherwise None."""
    out, seen = [], False
    for p in parts:
        t = p.strip().replace('\\left', '').replace('\\right', '')
        if re.fullmatch(r'[A-Za-z]', t):
            continue
        m = re.fullmatch(r'[A-Z]?\s*\((.*)\)', t)
        if not m:
            return None
        inner, depth, cut = m.group(1), 0, []
        for i, ch in enumerate(inner):
            depth += ch in '({'
            depth -= ch in ')}'
            if ch == ',' and depth == 0:
                cut.append(i)
        if len(cut) != 1:
            return None
        try:
            out.append((P(inner[:cut[0]]), P(inner[cut[0] + 1:])))
        except Exception:
            return None
        seen = True
    return out if seen else None


def ratio_line(parts):
    """A line of equal ratios. Returns None if it cannot be read, else True when the ratios are NOT all equal.
    Parts made of pronumerals only (A : B) are skipped."""
    tuples = []
    for p in parts:
        p = re.sub(r'\\(?:[ ,;!]|quad|qquad)', ' ', p)       # LaTeX spacing is not part of a term
        terms = [t.strip() for t in re.split(r'(?<!\\):', p) if t.strip()]
        if all(re.fullmatch(r'[A-Za-z]+', t) or re.fullmatch(r'\\text\{[^}]*\}', t) for t in terms):
            continue
        try:
            tuples.append([sp.nsimplify(P(t)) for t in terms])
        except Exception:
            return None
    if len(tuples) < 2:
        return None
    first = tuples[0]
    for t in tuples[1:]:
        if len(t) != len(first) or any(same(a * first[0], b * t[0]) is False for a, b in zip(t, first)):
            return True
    return False


def printed_solutions(q, chk):
    """The solutions printed in the answer: x = 5;  x = \\pm 7;  or several segments x = 7 ... x = -7."""
    var = sp.Symbol(chk['var'])
    segs = [chk['ans']] if 'ans' in chk else math_segments(q['ans'])
    got = []
    for seg in segs:
        if not re.match(r'\s*' + re.escape(chk['var']) + r'\s*=', seg):
            continue
        for v in ([seg.replace('\\pm', ''), seg.replace('\\pm', '-')] if '\\pm' in seg else [seg]):
            a = P(v)
            if isinstance(a, sp.Equality) and a.lhs == var:
                got.append(a.rhs)
    return got or None


def to_num(w):
    return float(sp.Rational(w.replace(' ', ''))) if isinstance(w, str) else float(w)


def shown_in(t, shown):
    """Is the number t printed in the answer (not just part of a longer number)?"""
    tail = r'0*(?![\d])' if '.' in t else r'(?!\d|\.\d)'
    return re.search(r'(?<![\d.])' + re.escape(t) + tail, shown) is not None


def format_num(w):
    if isinstance(w, float) and w.is_integer():
        w = int(w)
    if isinstance(w, str):
        return w.replace(' ', '')
    return str(w)


def norm_ans(s):
    """Printed answer as plain text: no spaces or thin spaces, fractions as a/b."""
    s = s.replace('{,}', '').replace(r'\,', '').replace(' ', '').replace('\\dfrac', '\\frac').replace('\\tfrac', '\\frac')
    s = re.sub(r'\\frac\{(\d+)\}\{(\d+)\}', r'\1/\2', s)
    return s.replace('$', '').replace('\\', '')


def check_fills(sc):
    """Put the printed answers into the gaps, in order: there must be one per gap, and every '=' must then be true."""
    fills = list(sc['fills'])
    n_blank = sum(len(re.findall(r'\\blank\{[^}]*\}', st)) for st in sc['steps'])
    if n_blank != len(fills):
        return [f'{n_blank} gaps but {len(fills)} answers']
    errs, it = [], iter(fills)
    # 'at': values that make every step true, for steps that are equations (x = 6) rather than identities
    at = {sp.Symbol(k): sp.sympify(v, rational=True) for k, v in (sc.get('at') or {}).items()}
    for st in sc['steps']:
        filled = re.sub(r'\\blank\{[^}]*\}', lambda m: '{' + next(it) + '}', st)
        for seg in math_segments(filled):
            seg = re.sub(r'\\quad|\\,', ' ', seg)
            if '=' not in seg:
                continue
            try:
                parts = [P(x) for x in seg.split('=') if x.strip()]
            except Exception as ex:
                errs.append(f'could not check {seg!r} ({ex})'); continue
            if at:
                parts = [e.subs(at) for e in parts]
            for l, r in zip(parts, parts[1:]):
                if not same(sp.simplify(l - r), 0):
                    errs.append(f'with the answers filled in, {seg!r} is false')
    return errs


def _wrap(t):
    return t if '$' in t else f'${t}$'


def _fake(chk, q, ans, sol=()):
    """A question record for check_question from a Help Booklet item."""
    c = dict(chk)
    qq = _wrap(c.pop('expr')) if 'expr' in c else _wrap(q)
    aa = _wrap(c.pop('ans')) if 'ans' in c else _wrap(ans)
    return dict(q=qq, ans=aa, sol=list(sol), check=c)


def eq_solutions(t):
    """The solutions of an equation in one pronumeral, written in LaTeX (x = \\pm 6 gives both)."""
    out = set()
    for v in ([t.replace('\\pm', '+'), t.replace('\\pm', '-')] if '\\pm' in t else [t]):
        l, r = split_eq(v)
        e = ev(P(l)) - ev(P(r))
        (x,) = e.free_symbols
        out |= set(sp.solve(e, x))
    return out


def identity(l, r):
    """l = r for all values. Index laws such as (a^m)^n = a^(mn) need positive bases to simplify."""
    if same(sp.expand(l), sp.expand(r)):
        return True
    d = l - r
    d = d.xreplace({x: sp.Symbol(x.name, positive=True) for x in d.free_symbols})
    return sp.simplify(sp.powsimp(sp.powdenest(sp.expand_power_base(d, force=True), force=True), force=True)) == 0


def check_help(sec):
    """Rules are identities (unless marked 'formula'); each mistake is wrong and its fix right (unless marked
    'text'); worked parts, the fill-the-gaps example and the quick checks are checked like questions."""
    errs = []
    for rule in sec.get('rules', []):
        label, latex = rule[0], rule[1]
        if len(rule) > 3 and rule[3] == 'formula':
            continue
        try:
            l, r = split_eq(latex)
            if not identity(P(l), P(r)):
                errs.append(f'rule {label}: {latex} is not an identity')
        except Exception as ex:
            errs.append(f'rule {label}: could not check ({ex})')
    for m in sec.get('mistakes', []):
        wrong, right = m[0], m[1]
        if len(m) > 3 and m[3] == 'text':
            continue
        if '\\Rightarrow' in wrong and '\\Rightarrow' in right:     # a solving step: same solutions or not?
            try:
                before, after = [eq_solutions(t) for t in right.split('\\Rightarrow')]
                if before != after:
                    errs.append(f'mistake fix {right}: the step changes the solutions {before} -> {after}')
                before, after = [eq_solutions(t) for t in wrong.split('\\Rightarrow')]
                if before == after:
                    errs.append(f'mistake {wrong}: the step is actually correct')
            except Exception as ex:
                errs.append(f'mistake {wrong}: could not check ({ex})')
            continue
        try:
            wl, wr = split_eq(wrong)
            if 'does not factorise' in right:
                if len(sp.factor_list(P(wl))[1]) != 1:
                    errs.append(f'mistake {wrong}: it does factorise')
                continue
            rl, rr = split_eq(right)
            if not same(sp.expand(P(rl)), sp.expand(P(rr))):
                errs.append(f'mistake fix {right} is not true')
            if same(sp.expand(P(wl)), sp.expand(P(wr))):
                why = fully_factorised(P(wr)) if sec['block'] == 'G' else ['equal']
                if not why or sec['block'] != 'G':
                    errs.append(f'mistake {wrong} is actually correct')
        except Exception as ex:
            errs.append(f'mistake {wrong}: could not check ({ex})')
    for part in sec.get('worked', {}).get('parts', []):
        chk = dict(kind='factor', lead=part.get('lead')) if sec['block'] == 'G' else part.get('check')
        if not chk:
            errs.append(f'worked {part["q"]}: no check'); continue
        e, _ = check_question(_fake(chk, part['q'], part['ans'], part['steps']))
        errs += [f'worked {part["q"]}: {x}' for x in e]
    sc = sec.get('scaffold')
    if sc:
        e, _ = check_question(_fake(sc['check'], sc['q'], sc['answer']))
        errs += [f'scaffold: {x}' for x in e]
        errs += [f'scaffold: {x}' for x in check_fills(sc)]
        errs += [f'scaffold: {x}' for x in printed_matches_checked(sc['check'], sc['q'], sc['answer'])]
    for i, qc in enumerate(sec.get('checks', []), 1):
        e, _ = check_question(_fake(qc['check'], qc['q'], qc['ans']))
        errs += [f'quick check {i}: {x}' for x in e]
        errs += [f'quick check {i}: {x}' for x in printed_matches_checked(qc['check'], qc['q'], qc['ans'])]
    return errs


def _cmp(s):
    return norm_ans(s).replace('times', '*').replace('div', '/')


def printed_matches_checked(chk, q, ans, sol=()):
    """When a check carries its own expr/ans, the printed question and answer must show exactly those. In a word
    problem the student forms the expression, so it may appear in the printed answer or working instead; in a
    fill-the-gap question the printed answer is what goes in the brackets of the checked answer. formed=True marks an
    expression the student builds from the words (area / width) that the working shows in another form."""
    errs = []
    if 'expr' in chk and not chk.get('formed') and not any(_cmp(chk['expr']) in _cmp(t) for t in [q, ans, *sol]):
        errs.append(f'the printed question does not show the checked expression {chk["expr"]!r}')
    if 'ans' in chk:
        c, a = _cmp(chk['ans']), _cmp(ans)
        if c not in a and '(' + a + ')' not in c:
            errs.append(f'the printed answer {ans!r} is not the checked answer {chk["ans"]!r}')
    return errs


def main():
    book = json.load(open(os.path.join(HERE, '..', 'data', 'book.json')))
    bad, total, nun = 0, 0, 0
    for w in book['weeks']:
        for b in w['blocks']:
            for q in b['qs'] + []:
                total += 1
                errs, unchecked = check_question(q)
                if isinstance(q['check'], dict):
                    errs += printed_matches_checked(q['check'], q['q'], q['ans'], q['sol'])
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
