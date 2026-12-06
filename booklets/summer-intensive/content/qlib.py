"""Helpers for writing questions, Help Booklet sections and their checks.

A question is a dict built with Q(). The maths inside text goes between $ ... $ (KaTeX). A literal dollar sign
inside maths is \\$ (e.g. $\\$96$). Mixed numbers use \\mixed{2}{1}{2}.

level: 0 = Stage 4, 1 = Stage 5 core (one star), 2 = Stage 5 Advanced path (two stars).
size:  working space: 's' short, 'm' medium, 'l' long, 'xl' extra long.
check: how tools/verify.py re-checks the answer on its own (see that file for the kinds).
"""


def Q(q, ans, sol, check=None, level=0, size='m', accept=None, fig=None, figw=None, mode=None):
    return dict(q=q, ans=ans, sol=list(sol), check=check or {}, level=level, size=size,
                accept=list(accept or []), fig=fig, figw=figw, mode=mode)


def num(py, want, **kw):
    """A word problem: verify.py works out `py` (Python, exact where possible) and compares it with `want`,
    which must also appear in the printed answer."""
    d = dict(kind='num', py=py, want=want); d.update(kw); return d


def val(seg=0, **kw):
    """Evaluate the maths of the question (segment `seg` of the prompt) and compare it with the answer."""
    d = dict(kind='value', seg=seg); d.update(kw); return d


def expand(seg=0, **kw):
    d = dict(kind='expand', seg=seg); d.update(kw); return d


def factor(seg=0, **kw):
    d = dict(kind='factor', seg=seg); d.update(kw); return d


def simp(seg=0, **kw):
    d = dict(kind='simplify', seg=seg); d.update(kw); return d


def solve(seg=None, var='x', **kw):
    d = dict(kind='solve', seg=seg, var=var); d.update(kw); return d


def subject(seg=None, var='x', **kw):
    d = dict(kind='subject', seg=seg, var=var); d.update(kw); return d


def custom(name, **kw):
    d = dict(kind='custom', name=name); d.update(kw); return d
