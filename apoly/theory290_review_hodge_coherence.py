"""Reviewer-owned checks: saved matrix identities and independent sign ledger.

Does not call the author's cyclic-closure or associator-differential helpers.
The geometric conclusions remain written, receiver-local review statements.
"""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from math import lcm
from pathlib import Path
import json
import sympy as s

import theory290_coherence as c

ROOT = Path(__file__).resolve().parents[1]


def hodge_checks():
    data = json.loads((ROOT / "theory290-hodge-gm.json").read_text())
    T, u, v, tau = s.symbols("T u v tau")
    M = s.Matrix([[s.sympify(x) for x in row] for row in data["matrix"]])
    delta = T*T-4
    # Independent six-variable Fermat-fibre census, not the generic lex basis.
    census = Counter()
    for a in product(range(7), repeat=6):
        b, d, q, h = a[3]+1, a[4]+1, a[2]+1, a[5]+1
        if ((d-b)%8 or (2*b+q)%8 or (2*b+h)%8 or (2*q)%8 != 4):
            continue
        if (sum(a)+6)%8 == 0:
            census[(sum(a)+6)//8] += 1
    assert [census[k] for k in range(1, 6)] == [0, 6, 12, 6, 0]
    gs = [u**7+tau*u**3*v**4/2, u**4*v**3+2*v**7/tau, u**3*v**7, v**11]
    leads = [(7, 0), (4, 3), (3, 7), (0, 11)]
    expected = [(tau*tau-4)*gs[2]/(2*tau), tau*u**3*gs[3]/2,
                tau*u**3*v**4*gs[3]/2, 2*gs[3]/tau, 2*v**4*gs[3]/tau, 0]
    for (i, j), want in zip(combinations(range(4), 2), expected):
        a, b = leads[i], leads[j]
        top = tuple(max(x, y) for x, y in zip(a, b))
        value = u**(top[0]-a[0])*v**(top[1]-a[1])*gs[i] - u**(top[0]-b[0])*v**(top[1]-b[1])*gs[j]
        assert s.cancel(value-want) == 0
    def derivatives(index, count):
        z = s.zeros(24, 1); z[index] = 1
        out = [z]
        for _ in range(count):
            z = (z.diff(T)+M*z).applyfunc(s.cancel)
            out.append(z)
        return out
    plus, minus = derivatives(0, 4), derivatives(5, 3)
    plus_coeff = [(16*T*T-43)/(4*delta**3), T*(32*T*T-113)/delta**3,
                  (38*T*T-47)/delta**2, 12*T/delta]
    minus_coeff = [T/(8*delta**2), (13*T*T-28)/(4*delta**2), 9*T/(2*delta)]
    for columns, coeff in ((plus, plus_coeff), (minus, minus_coeff)):
        residual = columns[-1]
        for a, z in zip(coeff, columns[:-1]):
            residual += a*z
        assert residual.applyfunc(s.cancel) == s.zeros(24, 1)
    plus_det = s.factor(s.Matrix.hstack(*plus[:4])[[0, 4, 6, 11], :].det())
    minus_det = s.factor(s.Matrix.hstack(*minus[:3])[[5, 12, 19], :].det())
    assert s.cancel(plus_det+4/(T*T*delta**3)) == 0
    assert s.cancel(minus_det-192/T**3) == 0
    assert sum(x != 0 for x in M) == 64
    for x in M:
        denominator = s.Poly(s.denom(s.cancel(x)), T)
        while denominator.degree() > 0:
            found = False
            for divisor in (s.Poly(T, T), s.Poly(T-2, T), s.Poly(T+2, T)):
                quotient, remainder = s.div(denominator, divisor)
                if remainder.is_zero:
                    denominator = quotient; found = True; break
            assert found, "unexpected parameter denominator"
        assert s.denom(s.cancel((T-2)*x)).subs(T, 2) != 0
    residue = M.applyfunc(lambda x: s.cancel((T-2)*x).subs(T, 2))
    z = s.Symbol("z")
    characteristic = s.factor(residue.charpoly(z).as_expr())
    want = z**4*(z+s.Rational(1,4))**3*(z+s.Rational(3,4))**6*(z+s.Rational(5,4))**3*(z+s.Rational(3,2))**7*(z+s.Rational(5,2))
    assert s.cancel(characteristic-want) == 0
    return {"independent_Fermat_sector_pole_counts": [census[k] for k in range(1,6)],
            "S_polynomial_identities": 6, "saved_matrix_nonzero_entries": 64,
            "full_cyclic_equations_checked": 2, "plus_minor": str(plus_det),
            "minus_minor": str(minus_det), "residue_charpoly": str(characteristic),
            "parameter_poles_only": ["T=0", "T=2", "T=-2"],
            "canonical_or_period_initial_values_computed": False}


def coherence_checks():
    # Explicit coderivation signs, independent of m3_differential/shuffle helpers.
    sign = lambda degree: -1 if degree % 2 else 1
    b1 = lambda a: a.d().scale(-1)
    b2 = lambda a,b: c.m2(a,b).scale((-1)**a.degree)
    b3 = lambda a,b,d: c.m3(a,b,d).scale((-1)**b.degree)
    pairs = triples = shuffles = 0
    for n in (1,2):
        basis = c.cochain_basis(n)
        for a,b in product(basis, repeat=2):
            value = b1(b2(a,b))+b2(b1(a),b)+b2(a,b1(b)).scale(sign(a.degree-1))
            assert value.is_zero(); pairs += 1
        for a,b,d in product(basis, repeat=3):
            pa, pb, pd = a.degree-1, b.degree-1, d.degree-1
            value = (b1(b3(a,b,d))+b2(b2(a,b),d)+b2(a,b2(b,d)).scale(sign(pa))
                     +b3(b1(a),b,d)+b3(a,b1(b),d).scale(sign(pa))
                     +b3(a,b,b1(d)).scale(sign(pa+pb)))
            assert value.is_zero(); triples += 1
            sh12 = b3(a,b,d)+b3(b,a,d).scale(sign(pa*pb))+b3(b,d,a).scale(sign(pa*(pb+pd)))
            sh21 = b3(a,b,d)+b3(a,d,b).scale(sign(pb*pd))+b3(d,a,b).scale(sign(pd*(pa+pb)))
            assert sh12.is_zero() and sh21.is_zero(); shuffles += 2
    # Independent lattice order: denominator of A^{-1}x for invertible triangular A.
    orders = 0
    for a,d,b,x,y in product((1,2,3), (1,2,3), (-1,0,1), (0,1), (0,1)):
        v2 = Fraction(y,d); v1 = (Fraction(x)-b*v2)/a
        expected = lcm(v1.denominator, v2.denominator)
        assert c.lattice_membership([[a,b],[0,d]], [x,y])["target_order_mod_image"] == expected
        orders += 1
    return {"shifted_b1": "-s d", "shifted_b2": "(-1)^|a| s m2",
            "shifted_b3": "(-1)^|b| s m3", "coderivation_arity_two_pairs": pairs,
            "coderivation_arity_three_triples": triples, "explicit_shuffle_sums": shuffles,
            "independent_lattice_order_cases": orders, "all_arity_claim": False}


if __name__ == "__main__":
    print(json.dumps({"hodge": hodge_checks(), "coherence": coherence_checks(),
                      "automatic_promotions": 0, "authority": "independent bounded exact review"}, indent=2, sort_keys=True))
