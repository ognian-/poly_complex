"""Guarded exact polynomial fixtures and finite numerical moment checks."""
from fractions import Fraction as F
from itertools import product
import json


def fresnel(epsilon, k):
    aa = sum(x*x for x in k)
    bb = sum(e*x*x for e, x in zip(epsilon, k))
    qq = sum(e*(sum(epsilon)-e)*x*x for e, x in zip(epsilon, k))
    return aa*bb-qq+epsilon[0]*epsilon[1]*epsilon[2]


def line_coefficients(epsilon, normal, origin):
    gamma = [e*(sum(epsilon)-e) for e in epsilon]
    a0, a1, a2 = (sum(x*x for x in origin),
                  sum(x*y for x, y in zip(normal, origin)),
                  sum(x*x for x in normal))
    b0, b1, b2 = (sum(e*x*x for e, x in zip(epsilon, origin)),
                  sum(e*x*y for e, x, y in zip(epsilon, normal, origin)),
                  sum(e*x*x for e, x in zip(epsilon, normal)))
    q0, q1, q2 = (sum(g*x*x for g, x in zip(gamma, origin)),
                  sum(g*x*y for g, x, y in zip(gamma, normal, origin)),
                  sum(g*x*x for g, x in zip(gamma, normal)))
    return [a0*b0-q0+epsilon[0]*epsilon[1]*epsilon[2],
            2*(a0*b1+a1*b0-q1),
            a0*b2+4*a1*b1+a2*b0-q2,
            2*(a1*b2+a2*b1), a2*b2]


checks = 0
for epsilon in ((F(2), F(3), F(5)), (F(5), F(25, 4), F(45, 4))):
    for normal in ((F(1), F(1), F(0)), (F(1), F(2), F(3))):
        for origin in ((F(2), F(1), F(3)), (F(-1, 4), F(0), F(1, 4))):
            coeffs = line_coefficients(epsilon, normal, origin)
            assert coeffs[4] > 0
            for s in map(F, range(-4, 5)):
                k = [x+s*y for x, y in zip(origin, normal)]
                assert sum(c*s**i for i, c in enumerate(coeffs)) == fresnel(epsilon, k)
                checks += 1
# Nonunit normals and nonorthogonal origins are deliberately included.

epsilon = (F(5), F(25, 4), F(45, 4))
normal, origin = (F(1), F(0), F(1)), (F(-1, 4), F(0), F(1, 4))
for s in map(F, range(-4, 5)):
    k = [x+s*y for x, y in zip(origin, normal)]
    assert fresnel(epsilon, k) == F(5, 512)*(4*s-7)**2*(4*s+7)*(52*s+101)
assert [origin[i]+F(7, 4)*normal[i] for i in range(3)] == [F(3, 2), F(0), F(2)]

moment_checks = 0
for px, qx in product(range(101), repeat=2):
    x, y = px/100, qx/100
    assert ((2**(-x)+2**(-y))/2)*(4/3)**(x+y) <= 1+1e-12
    moment_checks += 1
assert ((2**(-2)+2**0)/2)*(4/3)**2 > 1  # Leaving the compatibility box fails.

chart = (F(9, 10), F(6, 5))
dual_chart = (1/chart[1], 1/chart[0])
assert chart != dual_chart
assert tuple((1/dual_chart[1], 1/dual_chart[0])) == chart

print(json.dumps({
    "schema": "SeptemberFiniteGuardControls-v1", "phase": "PhaseFV",
    "exact_line_restriction_evaluations": checks,
    "dyadic_node_factorization_evaluations": 9,
    "finite_numerical_moment_grid": moment_checks,
    "hostile_controls": ["compatibility moment bound fails beyond unit box", "complex moduli dual chart is not the physical chart", "nonunit/nonorthogonal stored geometry retained"],
    "source_theorems_verified": False, "flux_certificate_verified": False,
    "automatic_promotions": 0, "native_checker_calls": 0
}, indent=2))
