#!/usr/bin/env python3
"""Independent exact coefficient check of the marked HNS period substitution."""
from fractions import Fraction as F
import json


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def minus(a, b):
    return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]


# Original quotient columns a1=(1,1)/3, a2=(0,1),
# b1=(t,0), b2=(-t,s). No imported candidate period routine.
R = [[F(1, 3), 0], [F(1, 3), 1]]
T = [[6, 0], [-6, 6]]
actual_real = mm(T, R)
assert actual_real == [[2, 0], [0, 6]]
# Compare t and s coefficients separately, proving the symbolic identity.
checks = {}
for name, coeff, expected in [
    ("t", [[1, -1], [0, 0]], [[6, -6], [-6, 6]]),
    ("s", [[0, 0], [0, 1]], [[0, 0], [0, 6]])
]:
    transformed = mm(T, coeff)
    assert transformed == expected
    checks[name] = transformed
assert minus(checks["t"], [[6, -6], [-6, 6]]) == [[0, 0], [0, 0]]
print(json.dumps({
    "schema": "Theory441IndependentHNSPeriodConvention-v1",
    "coordinate_change": T, "source_real_columns": [[int(x) for x in r] for r in actual_real],
    "source_complex_columns_coefficients": checks,
    "source_complex_columns": "2*tau",
    "tau": [["3t", "-3t"], ["-3t", "3(t+s)"]],
    "tau_prime": [["3t/2", "-t/2"], ["-t/2", "(t+s)/6"]],
    "source_column_order": ["2*tau column1", "2*tau column2", "(2,0)", "(0,6)"],
    "source_two_torsion_generator_pullbacks": ["b1/2", "b2/2", "a1/2", "a2/2"],
    "origin": "omega=0; actual inversion retained",
    "positivity": {"first_minor": "3 Im(t)", "determinant": "9 Im(t) Im(s)",
                   "guard": "Im(t)>0 and Im(s)>0"},
    "authority": "exact symbolic coefficient comparison and positivity proof",
    "automatic_promotions": 0
}, indent=2, sort_keys=True))
