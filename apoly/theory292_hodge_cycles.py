"""Native mixed-factor foundry: phase intersections and a tilted obstruction.

These are actual regular-sequence ideals.  The tilted ones deliberately fail
ambient containment, with a nonzero remainder, not an assumed cycle class.
"""
from functools import lru_cache
import json
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from apoly.theory291_hodge_cycles import (x, T, a, b, c, determinant,
    native_factors, projected_polynomial, socle_coefficient)
from apoly.theory292_hodge import BASELINE, serialize


@lru_cache(maxsize=1)
def phase_intersections():
    """Four actual cover components, paired by source socle intersections."""
    P = projected_polynomial(determinant()).subs({T: 0, c: -2})
    phases = [1, s.I, -1, -s.I]
    projected = [s.expand(P.subs(b, xi * a)) for xi in phases]
    gram = s.Matrix(4, 4, lambda i, j: s.rem(
        s.expand(-socle_coefficient(projected[i] * projected[j]) / 8**7), a**4+2, a))
    coordinates = s.Matrix([[1,0,-1,0],[0,-1,0,1]])
    assert gram == 32 * coordinates.T * coordinates
    assert gram.rank() == 2
    return {"phases_xi": phases, "projected_polynomials_at_Fermat": projected,
            "coordinates_in_actual_A_B": coordinates, "actual_projected_intersections": gram,
            "complement_independent_rank": 0}


def crossed_swap_audit():
    swap = {x[3]:x[4], x[4]:x[3]}
    factors = [f.subs(swap, simultaneous=True) for f in native_factors()]
    rebuilt = s.expand(s.Matrix([[s.diff(f,z) for z in x] for f in factors]).det(method="domain-ge"))
    projected = projected_polynomial(rebuilt)
    assert s.expand(projected + projected_polynomial(determinant())) == 0
    return {"native_factors_after_actual_x3_x4_swap": factors,
            "projected_class": "-A on matched cover branch",
            "new_projected_rank": 0,
            "orientation_guard": "coordinate transposition has determinant -1"}


def tilted_obstruction():
    t, lam = s.symbols("t lambda")
    u, v = x[0]*x[3], x[1]*x[4]
    m = u*v
    U = x[0]**4 + T*x[1]**4/2-c*x[3]**4/2
    V = x[4]**4-c*x[1]**4/2-T*x[3]**4/2
    p, r = a*(u+t*v), a*(u-t*v)
    q, h = x[2]**2, x[5]**2
    f = (q-p, h-r, U+s.I*V+lam*m)
    ambient = x[0]**8+x[1]**8+T*x[0]**4*x[1]**4+x[3]**8+x[4]**8-T*x[3]**4*x[4]**4-x[2]**8-x[5]**8
    after_first_two = s.expand(ambient.subs({x[2]**8:p**4,x[5]**8:r**4}))
    def reduce_coefficients(poly):
        rules = s.groebner([2*a**4-c,t**4-1,c**2+T**2-4],a,t,c,T,extension=s.I)
        return s.expand(sum(rules.reduce(coefficient)[1]*s.prod(z**n for z,n in zip(x,monomial))
            for monomial,coefficient in s.Poly(poly,*x).terms()))
    after_first_two = reduce_coefficients(after_first_two)
    represented = U**2+V**2-6*c*t**2*m**2
    assert reduce_coefficients(after_first_two-represented) == 0
    remainder = s.rem(represented,f[2],x[0])
    remainder = s.expand(remainder)
    expected = s.expand(m*(2*s.I*lam*V+(lam**2-6*c*t**2)*m))
    assert s.expand(remainder-expected) == 0
    assert s.Poly(remainder,x[0]).degree() == 2
    # The coefficient of x0 forces lambda=0; the x0^2 coefficient then survives.
    coefficient_one = s.Poly(remainder,x[0]).nth(1)
    coefficient_two_at_zero = s.Poly(remainder,x[0]).nth(2).subs(lam,0)
    assert coefficient_one != 0 and coefficient_two_at_zero != 0
    return {"coefficient_cover": "2*a^4=c, t^4=1, c^2+T^2=4, c!=0",
            "regular_sequence_equations": f, "factor_degrees": [2,2,4],
            "Hilbert_degree":16, "candidate_flat_scheme":True,
            "ambient_remainder":remainder,
            "coefficient_x0":coefficient_one,
            "coefficient_x0_squared_after_lambda_zero":coefficient_two_at_zero,
            "contained_in_octic_for_any_lambda":False,
            "scope":"all scalar lambda on the frozen tilted U+iV+lambda*m ansatz, not all quartic factors"}


def native_self_intersection():
    H = s.Symbol("H")
    coefficient = s.expand(s.prod(1+d*H for d in (2,2,4))*(1-8*H+64*H**2)).coeff(H,2)
    assert coefficient == 20
    return {"normal_Chern_c2_coefficient":coefficient,
            "degree_of_actual_surface":16,"unprojected_self_intersection":16*coefficient}


def receipt():
    return serialize({"schema":"Theory292NativeCycleFoundry-v1","baseline":BASELINE,
        "automatic_promotions":0,"phase_family":phase_intersections(),
        "other_cross_pairing":crossed_swap_audit(),
        "native_unprojected_intersection":native_self_intersection(),
        "tilted_mixing_attempt":tilted_obstruction(),
        "global_flat_family_obstruction":"theory292-hodge.md section 5; any real flat (2,2) class lies in the actual Gram plane",
        "special_fibre_classes_not_excluded":True,
        "inherited_controls_preserved":["separated-factor eta invariance","all 15 diagonal paired-plane e classes zero"],
        "source":{"CI_source_archive":"../poly-assist/sources/arxiv/1812.03964v5/source.tar",
                  "sha256":"d914abad20b8cc5eb58fa736bbfb112556e1818b64b47408f9bf2397d855873e",
                  "passages":"intro.tex lines3-37; s4.tex lines1-44",
                  "read_only_after_blind_freeze":True}})


if __name__ == "__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
