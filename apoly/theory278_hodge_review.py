"""Independent finite Hodge-review checks; imports no author/repository code.

The analytic and MHM arguments are reviewed in theory278-hodge-review.md.
These exact checks are not their execution or proof.
"""

from fractions import Fraction
import itertools
import json
import sympy as sp


def run():
    zeta = sp.exp(sp.pi*sp.I/4)
    a, b, d, q, h, k = sp.symbols("a b d q h k")
    variables, weights = (a, b, d, q, h), (4, 1, 1, 1, 1)
    polynomial = a*a+(b**4-d**4)**2-q**8-h**8
    assert sp.expand(sum(w*x*sp.diff(polynomial, x)
                         for w, x in zip(weights, variables))-8*polynomial) == 0

    def cycles(sign):
        return (q*q*h*h-sign*k*b*d, a*h**8-sp.I*(d**8-b**8),
                h**16-h**8-(b**4+d**4)**2)

    substitutions = [({q: sp.I*q}, -1), ({b: -b}, -1), ({d: -d}, -1),
                     ({b: zeta*b, d: zeta*d, h: zeta*h}, 1),
                     ({a: -a, b: d, d: b}, 1)]
    cycle_checks = 0
    for substitution, target_sign in substitutions:
        transformed = [sp.expand(expr.subs(substitution, simultaneous=True))
                       for expr in cycles(1)]
        ideal = sp.groebner(cycles(target_sign), a, b, d, q, h, k,
                           extension=sp.I)
        for expr in transformed:
            assert ideal.reduce(sp.simplify(expr))[1] == 0
            cycle_checks += 1

    basis = []
    for j, kk, r, ss in itertools.product(range(1, 8), range(1, 8),
                                        range(1, 4), range(1, 4)):
        for ell in ((r+ss) % 8, (r+ss+4) % 8):
            if j % 4 == 2 and r % 2 == 1 and ss % 2 == 1 and (kk+ell) % 8 == 0:
                basis.append((j, kk, r, ss, ell))
    assert len(basis) == 12
    swap = sp.zeros(12)
    for column, (j, kk, r, ss, ell) in enumerate(basis):
        exchange = -1 if (ell-r-ss+4) % 8 == 4 else 1
        swap[basis.index((j, kk, ss, r, ell)), column] = exchange
    assert swap*swap == sp.eye(12)
    assert 12-(swap+sp.eye(12)).rank() == 6

    # Independent f-character calculation from the weighted Jacobian spectrum:
    # sigma=1/2+j/8+k/8, Hodge p=floor(3-sigma); integral sigma has weight 3.
    # This does not call/reimplement the author's two recursive TS products for f.
    lines, seen = [], set()
    for key in basis:
        if key in seen:
            continue
        j, kk, r, ss, ell = key
        partner = (j, kk, ss, r, ell)
        seen.update((key, partner))
        exchange = -1 if (ell-r-ss+4) % 8 == 4 else 1
        if key == partner and exchange != -1:
            continue
        sigma = Fraction(1, 2)+Fraction(j+kk, 8)
        pf = (3-sigma).__floor__()
        wf = 3 if sigma.denominator == 1 else 2
        ef = (4+j+kk) % 8
        pg, wg = ((1, 1) if r+ss < 4 else (1, 2) if r+ss == 4 else (0, 1))
        af = Fraction(ef, 8)-1 if ef else Fraction(0)
        ag = Fraction(ell, 8)-1 if ell else Fraction(0)
        outp = pf+pg+int(af+ag <= -1)
        outw = wf+wg+(0 if af*ag == 0 else 2 if af+ag == -1 else 1)
        lines.append((j, kk, r, ss, ell, outp, outw-outp, outw))
    assert len(lines) == 6
    assert sorted((row[5], row[6]) for row in lines) == [
        (1, 3), (2, 2), (2, 2), (2, 3), (3, 1), (3, 2)]
    assert {(row[0], row[1], row[2], row[3]) for row in lines
            if row[5:7] == (2, 2)} == {(2, 2, 3, 3), (6, 6, 1, 1)}
    x, y = sp.symbols("x y")
    jacobian = sp.groebner([sp.diff(x*x+y*y, x), sp.diff(x*x+y*y, y)], x, y)
    assert [poly.as_expr() for poly in jacobian.polys] == [x, y]
    return {
        "independent_imports_from_author_code": 0,
        "weighted_Euler_checks": 1,
        "cycle_equation_ideal_checks": cycle_checks,
        "diagonal_sector": len(basis),
        "kappa_sector_dimension": 12-(swap+sp.eye(12)).rank(),
        "six_rows_schema": ["j", "k", "r", "s", "l", "Hodge_p", "Hodge_q", "weight"],
        "independent_six_rows": lines,
        "node_jacobian_standard_monomials": [1],
        "analytic_flow_executed": False,
        "MHM_functors_executed": False,
        "period_or_Chow_value_computed": False,
        "automatic_promotions": 0,
        "all_pass": True,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
