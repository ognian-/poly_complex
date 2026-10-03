"""Finite Q(sqrt(2)) check of a printed equality, not of the main theorem.

Source: 2609.15768v2, NS-convolution.tex, equation martingale transform 4.
Receiver: n=2, m=8, p=2, f(x)=cos(pi*(x1+x2)/4), uniform measures.
No external packages, floating point, corpus writes, or theorem promotions.
"""

from fractions import Fraction as F
from itertools import product
import json


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def scale(a, c):
    return (a[0] * c, a[1] * c)


def mul(a, b):
    return (a[0] * b[0] + 2 * a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


ZERO = (F(0), F(0))
COS = [(F(1), F(0)), (F(0), F(1, 2)), ZERO,
       (F(0), F(-1, 2)), (F(-1), F(0)),
       (F(0), F(-1, 2)), ZERO, (F(0), F(1, 2))]
POINTS = list(product(range(8), repeat=2))
SIGNS = list(product((-1, 1), repeat=2))


def shift(x, e):
    return tuple((x[i] + e[i]) % 8 for i in range(2))


def f(x):
    return COS[sum(x) % 8]


def average(values):
    values = list(values)
    total = ZERO
    for value in values:
        total = add(total, value)
    return scale(total, F(1, len(values)))


def e_other(x, j):
    return average(f(shift(x, tuple(s if i != j else 0 for i in range(2))))
                   for s in (-1, 1))


def b(x, j):
    step = tuple(1 if i == j else 0 for i in range(2))
    return add(e_other(shift(x, step), j),
               scale(e_other(shift(x, tuple(-z for z in step)), j), -1))


def symmetrized_b(x, e, j):
    return average([b(shift(x, e), j),
                    b(shift(x, tuple(-z for z in e)), j)])


def randomized_sum(x, e, d):
    return add(scale(symmetrized_b(x, e, 0), d[0] * e[0]),
               scale(symmetrized_b(x, e, 1), d[1] * e[1]))


left = average(mul(v, v)
               for x in POINTS for e in SIGNS for d in SIGNS
               for v in [randomized_sum(x, e, d)])
right = average(mul(v, v)
                for x in POINTS for e in SIGNS
                for v in [randomized_sum(x, e, (1, 1))])
assert left == (F(1, 2), F(0))
assert right == ZERO
assert left != right
print(json.dumps({
    "receiver": {"n": 2, "m": 8, "p": 2,
                 "f": "cos(pi*(x1+x2)/4)", "measure": "uniform"},
    "arithmetic": "exact Q(sqrt(2)) via Fraction pairs",
    "target": "martingale transform 4, first equality only",
    "left_norm_squared": str(left[0]),
    "right_norm_squared": str(right[0]),
    "printed_equality_holds": False,
    "main_theorem_disproved": False,
    "automatic_promotions": 0,
}, indent=2))
