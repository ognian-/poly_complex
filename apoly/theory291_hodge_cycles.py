"""Native mixed degree(2,2,4) surfaces and exact e-class witnesses.

Polynomial computations are receiver-local; the geometric class and
intersection interpretations use the pinned complete-intersection theorem.
"""
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from apoly.theory290_hodge_gm import T, connection, pole_reduce

x = s.symbols("x0:6")
a, b, c = s.symbols("a b c")
ANN = {tuple(n * v % 8 for v in (-1, -1, 2, 2)) for n in (1, 3, 5, 7)}
GROUP = [g for g in product(range(8), repeat=4)
         if (2 * (g[2] + g[3]) - g[0] - g[1]) % 8 == 0]


def native_factors():
    q, h = x[2] ** 2, x[5] ** 2
    p, r = a * x[0] * x[3], b * x[1] * x[4]
    U = x[0] ** 4 + T * x[1] ** 4 / 2 - c * x[3] ** 4 / 2
    V = x[4] ** 4 - c * x[1] ** 4 / 2 - T * x[3] ** 4 / 2
    return (q - p, -sum(q ** (3 - j) * p ** j for j in range(4)),
            h - r, -sum(h ** (3 - j) * r ** j for j in range(4)),
            U + s.I * V, U - s.I * V)


def coefficient_reduce(poly):
    rules = s.groebner([a ** 4 - c, b ** 4 - c, c ** 2 + T ** 2 - 4],
                      a, b, c, T, domain=s.QQ)
    return s.expand(sum(
        rules.reduce(coefficient)[1] * s.prod(z ** n for z, n in zip(x, monomial))
        for monomial, coefficient in s.Poly(poly, *x).terms()))


def residue_character(monomial):
    return tuple((monomial[i] + 1) % 8 for i in (3, 4, 2, 5))


def projected_polynomial(poly, fermat_reduce=False):
    return s.expand(sum(coefficient * s.prod(z ** n for z, n in zip(x, monomial))
        for monomial, coefficient in s.Poly(poly, *x).terms()
        if residue_character(monomial) in ANN
        and (not fermat_reduce or max(monomial) <= 6)))


@lru_cache(maxsize=1)
def determinant():
    factors = native_factors()
    return s.expand(s.Matrix([[s.diff(f, z) for z in x] for f in factors]).det(method="domain-ge"))


def projection_audit():
    """Independent exact character sum in Q[zeta8], including Omega."""
    z = s.Symbol("z")
    cyclotomic = s.Poly(z ** 4 + 1, z)
    total = 0
    for monomial, coefficient in s.Poly(determinant(), *x).terms():
        char = residue_character(monomial)
        counts = [0] * 8
        for B, D, Q, H in GROUP:
            phase = (char[0] * B + char[1] * D + char[2] * Q + char[3] * H) % 8
            counts[phase] += 1
            counts[(phase + 2 * char[2]) % 8] -= 1
        value = s.rem(s.Poly(sum(n * z ** j for j, n in enumerate(counts)), z), cyclotomic).as_expr() / (2 * len(GROUP))
        assert value == int(char in ANN)
        total += value * coefficient * s.prod(t ** n for t, n in zip(x, monomial))
    assert s.expand(total - projected_polynomial(determinant())) == 0
    return len(GROUP)


def flat_lines():
    plus = pole_reduce({(6, 6, 2, 2): 1, (2, 2, 6, 6): 1}, 3, 1)
    minus = pole_reduce({(4, 4, 0, 0): 1, (0, 0, 4, 4): 1}, 3, 5)
    matrix = connection()
    delta = T ** 2 - 4
    for vector, power in ((plus, 10), (minus, 6)):
        # a^8=4-T^2 implies a'/a=T/(4*(T^2-4)).
        residual = (vector.diff(T) + matrix * vector + power * T / (4 * delta) * vector).applyfunc(s.cancel)
        assert residual == s.zeros(24, 1)
    return plus, minus


def socle_coefficient(poly):
    return s.Poly(s.expand(poly), *x).coeff_monomial(s.prod(z ** 6 for z in x))


def fermat_intersections():
    P = projected_polynomial(determinant(), fermat_reduce=True).subs({T: 0, c: -2})
    rho = s.expand(sum(coefficient * s.I ** ((monomial[2] + 1) // 2)
        * s.prod(z ** n for z, n in zip(x, monomial))
        for monomial, coefficient in s.Poly(P, *x).terms()))
    # Exponents x2=1,5 give rho eigenvalues i,-i respectively.
    rule = s.groebner([a ** 4 + 2, b ** 4 + 2], a, b, extension=s.I)
    reduce_ab = lambda value: rule.reduce(s.expand(value))[1]
    gram = s.Matrix(2, 2, lambda i, j: reduce_ab(-socle_coefficient((P, rho)[i] * (P, rho)[j]) / 8 ** 7))
    assert gram == s.diag(32, 32)
    dual = x[0] ** 4 * x[1] ** 4 * x[2] ** 5 * x[5] ** 5
    # Theory288's inherited Omega is minus the source's standard Omega.
    period = s.factor(-socle_coefficient(dual * P) / (2 * 8 ** 6))
    assert s.expand(period + s.I * a ** 3 * b ** 3 / 256) == 0
    return P, gram, period


def linear_plane_obstruction():
    """All 15 pairings, all Fermat degree18 e characters; root phases irrelevant."""
    def matchings(indices):
        if not indices:
            yield ()
            return
        first = indices[0]
        for last in indices[1:]:
            rest = tuple(i for i in indices if i not in (first, last))
            for tail in matchings(rest):
                yield ((first, last),) + tail
    pairs = list(matchings(tuple(range(6))))
    characters = []
    for A0, A1 in product(range(1, 8), repeat=2):
        for n in (1, 3, 5, 7):
            B, D, Q, H = tuple(n * value % 8 for value in (-1, -1, 2, 2))
            alpha = (A0, A1, Q, B, D, H)
            if sum(alpha) == 24:
                characters.append(alpha)
    supports = [sum(all(alpha[i] + alpha[j] == 8 for i, j in matching)
                    for alpha in characters) for matching in pairs]
    assert len(pairs) == 15 and supports == [0] * 15
    return {"pairings_checked": len(pairs), "e_H22_characters_checked": len(characters),
            "nonzero_linear_plane_e_supports": sum(supports),
            "bound": "all diagonal paired Fermat planes; no general no-cycle claim"}


def receipt():
    factors = native_factors()
    actual = x[0] ** 8 + x[1] ** 8 + T * x[0] ** 4 * x[1] ** 4 + x[3] ** 8 + x[4] ** 8 - T * x[3] ** 4 * x[4] ** 4 - x[2] ** 8 - x[5] ** 8
    difference = s.expand(sum(factors[2 * j] * factors[2 * j + 1] for j in range(3)) - actual)
    assert coefficient_reduce(difference) == 0
    assert projection_audit() == 512
    plus, minus = flat_lines()
    P, gram, period = fermat_intersections()
    terms = [{"exponents_x0_to_x5": list(m), "coefficient": str(coefficient)}
             for m, coefficient in s.Poly(projected_polynomial(determinant()), *x).terms()]
    return {"schema": "Theory291NativeMixedCycles-v1", "automatic_promotions": 0,
        "baseline": "ea4475e799e78a4e906df8e032092e1474295438",
        "receiver": "actual split octic F_T; T^2!=4",
        "parameter_cover": "c^2+T^2=4, a^4=b^4=c!=0",
        "actual_R8_branch": "c=2*R^4, a=2^(1/4)*R, b=xi*a, xi^4=1",
        "factor_pairs": [str(f) for f in factors],
        "factor_degrees": [2, 2, 4], "degree": 16,
        "regular_sequence": "monic quadratics then nonzero quartic in free base ring",
        "integral_and_saturated": "biquadratic function-field extension over smooth diagonal quartic; complete-intersection saturation",
        "projector_group_order": len(GROUP), "projected_determinant_terms": terms,
        "native_projected_Gram": [list(map(int, row)) for row in gram.tolist()],
        "native_projected_rank": 2,
        "Fermat_nonzero_period_divided_by_2pii_squared": str(period),
        "flat_plus_vector": [str(v) for v in plus],
        "flat_minus_vector": [str(v) for v in minus],
        "flat_normalizations": ["a^10*v_plus", "a^6*v_minus"],
        "orientation_adapter": "Omega_inherited=-Omega_source_standard; CI class sign +1/4; source period sign reversed",
        "cycle_identity": "e[Z]=-256*i*(xi^3*a^10*v_plus+xi*a^6*v_minus), b=xi*a",
        "actual_marked_periods": {"b8_minus_b9": "3*P_plus*T/(256*beta)*R^-10",
                                   "b12_minus_b13": "-5*P_minus*T/(256*beta^3)*R^-6"},
        "linear_plane_control": linear_plane_obstruction(),
        "scope": "native nonzero rational algebraic e-plane; no full Hodge exhaustion; W unchanged",
        "source": {"path": "../poly-assist/sources/arxiv/1812.03964v5/source.tar",
                   "sha256": "d914abad20b8cc5eb58fa736bbfb112556e1818b64b47408f9bf2397d855873e",
                   "intro.tex_sha256": "0ee429a8e0e35e562b9358bdd6cde953aca73957023396a6401be119f0083d66",
                   "passages": "intro.tex:3-37; s4.tex:1-44",
                   "s4.tex_sha256": "b12c67b81796fc049cfb43f52a09485a54988b097cc15c11ac6355022425f856"}}


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
