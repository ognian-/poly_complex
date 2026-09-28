"""Unrestricted native Hilbert germ and a pure-sector CI separator.

These exact local calculations do not produce cycles on a curved Hodge germ.
In particular, a class AFTER the rational projector is not the full primitive
class of the surface used to produce it.  See theory295-hodge.md.
"""
from functools import lru_cache
from itertools import combinations, product
import json

import sympy as q

from apoly import theory294_hodge as prior
from apoly.theory291_hodge import serialize

BASELINE = "c4996fefc4a6a92a3be6655652651d16dc997d08"
x = prior.x
a = prior.prior.a
z = prior.ZETA


def monomial(exponent):
    return q.prod(v**e for v, e in zip(x, exponent))


def native_ideal_standard(exponent):
    """Leading ideal (x2^2,x5^2,x0^4) for the actual 224 surface."""
    return exponent[2] < 2 and exponent[5] < 2 and exponent[0] < 4


def six_factor_standard(exponent):
    """Exact Groebner standard test for J, not a sampled rank estimate."""
    for left, right, square in ((0, 3, 2), (1, 4, 5)):
        if exponent[square] >= 2 or exponent[left] >= 4 or exponent[right] >= 7:
            return False
        if exponent[left] >= 3 and exponent[right] >= 3:
            return False
    return True


def standard_basis(degree, predicate):
    return tuple(e for e in prior.monomials_of_degree(degree) if predicate(e))


@lru_cache(maxsize=1)
def unrestricted_normal_deformation():
    """All embedded normal directions, not only diagonal polynomial changes."""
    f1, g1, f2, g2, f3, g3 = prior.prior.special_cycles()["factor_pairs_A"]
    U, V = x[0]**4+x[3]**4, x[1]**4+x[4]**4
    reduced_g1 = -4*a**3*x[0]**3*x[3]**3
    reduced_g2 = -4*a**3*x[1]**3*x[4]**3
    # Literal division by the two monic quadratics.
    assert prior.prior.coefficient_reduce(q.rem(g1-reduced_g1, f1, x[2])) == 0
    assert prior.prior.coefficient_reduce(q.rem(g2-reduced_g2, f2, x[5])) == 0
    assert q.expand((f3+g3)/2-U) == 0
    assert prior.prior.reduce_constants(q.expand((f3-g3)/2-z*z*V)) == 0
    # Buchberger: only non-coprime leading pair in each binary factor.
    for left, right in ((x[0], x[3]), (x[1], x[4])):
        assert q.expand(right**3*(left**4+right**4)-left*(left**3*right**3)-right**7) == 0
    hilbert_I = [len(standard_basis(d, native_ideal_standard)) for d in (2, 4, 8)]
    hilbert_J = [len(standard_basis(d, six_factor_standard)) for d in range(19)]
    w = q.Symbol("w")
    expected = q.Poly(q.prod(sum(w**j for j in range(d)) for d in (2, 2, 4, 4, 6, 6)), w)
    assert hilbert_J == [expected.nth(d) for d in range(19)]
    assert hilbert_I == [19, 84, 404] and hilbert_J[8] == 282
    domain_dimension = 2*hilbert_I[0]+hilbert_I[1]
    image_dimension = hilbert_I[2]-hilbert_J[8]
    assert domain_dimension == image_dimension == 122
    ds, dt = q.symbols("ds dt")
    normal_obstruction = (ds+dt)*x[3]**4*x[4]**4
    assert six_factor_standard((0, 0, 0, 4, 4, 0))
    # Independent unrestricted solution for the surviving base direction.
    # At s=0: c'=a'=b'=0, f3'=(x1^4-i*x3^4)/2.
    f3prime = (x[1]**4-z*z*x[3]**4)/2
    g3prime = (x[1]**4+z*z*x[3]**4)/2
    assert prior.prior.coefficient_reduce(f3prime*g3+f3*g3prime
        -(x[0]**4*x[1]**4-x[3]**4*x[4]**4)) == 0
    return {
        "native_generators": [f1, f2, f3],
        "normal_variation_space": "(S/I)_2^2 + (S/I)_4; all polynomial coefficients allowed",
        "raw_generator_coefficients": 21+21+126,
        "normal_variation_dimension": domain_dimension,
        "six_factor_ideal": [f1, f2, U, V, x[0]**3*x[3]**3, x[1]**3*x[4]**3],
        "six_factor_regular_sequence_degrees": [2, 2, 4, 4, 6, 6],
        "hilbert_I_degrees_2_4_8": hilbert_I,
        "hilbert_J_degrees_0_through_18": hilbert_J,
        "normal_map_rank": image_dimension,
        "fixed_ambient_Hilbert_tangent_dimension": domain_dimension-image_dimension,
        "base_obstruction_in_S_mod_J": normal_obstruction,
        "base_obstruction_monomial_nonzero": True,
        "full_incidence_tangent_dimension": 1,
        "surviving_first_order_generator": f3prime,
        "full_analytic_Hilbert_incidence_germ": "reduced smooth curve t=-s at Z_A; t=s at Z_C",
        "analytic_germ_argument": "tangent dimension one plus actual smooth one-dimensional flat family",
        "curved_branch_excluded_for_this_central_support": True,
        "all_central_supports_excluded": False,
    }


def _mod_native_remainder(exponent, coefficient, p, aa, ii):
    """Independent monic division at a good finite prime."""
    exponent = list(exponent)
    for square, left, right in ((2, 0, 3), (5, 1, 4)):
        power, exponent[square] = divmod(exponent[square], 2)
        exponent[left] += power
        exponent[right] += power
        coefficient = coefficient*pow(aa, power, p) % p
    out = {}
    pending = [(tuple(exponent), coefficient)]
    while pending:
        exp, coeff = pending.pop()
        if exp[0] < 4:
            out[exp] = (out.get(exp, 0)+coeff) % p
            continue
        base = list(exp)
        base[0] -= 4
        for coordinate, scale in ((3, -1), (1, -ii), (4, -ii)):
            target = list(base)
            target[coordinate] += 4
            pending.append((tuple(target), coeff*scale % p))
    return {exp: coeff for exp, coeff in out.items() if coeff}


@lru_cache(maxsize=1)
def independent_normal_rank_mod73():
    """Separate exact finite-field check; geometric authority uses Hilbert proof."""
    p, aa, ii = 73, 31, 27
    assert (aa**4+2) % p == (ii**2+1) % p == 0
    factors = prior.prior.special_cycles()["factor_pairs_A"]
    image_basis = standard_basis(8, native_ideal_standard)
    row_index = {e: i for i, e in enumerate(image_basis)}
    columns = []
    for degree, factor in ((2, factors[1]), (2, factors[3]), (4, factors[5])):
        terms = [(exp, int(c.subs({a: aa, z: 0})) % p)
                 for exp, c in q.Poly(factor.subs(z*z, ii), *x).terms()]
        for exp in standard_basis(degree, native_ideal_standard):
            column = {}
            for other, coefficient in terms:
                for remainder, value in _mod_native_remainder(tuple(u+v for u, v in zip(exp, other)), coefficient, p, aa, ii).items():
                    row = row_index[remainder]
                    column[row] = (column.get(row, 0)+value) % p
            columns.append({row: value for row, value in column.items() if value})
    pivots = {}
    for column in columns:
        while column:
            row = min(column)
            if row not in pivots:
                scale = pow(column[row], -1, p)
                pivots[row] = {j: c*scale % p for j, c in column.items()}
                break
            scale = column[row]
            for j, value in pivots[row].items():
                value = (column.get(j, 0)-scale*value) % p
                if value:
                    column[j] = value
                else:
                    column.pop(j, None)
    assert len(pivots) == 122
    return {"prime": p, "a_specialization": aa, "i_specialization": ii,
            "matrix_shape": [404, 122], "rank": len(pivots),
            "pivot_rows": sorted(pivots), "authority": "independent exact finite-field companion"}


def pure_sector_polynomial(coefficients):
    values = tuple(q.sympify(c) for c in coefficients)
    if len(values) != 4 or any(c.is_Rational is not True for c in values) or not any(values):
        raise ValueError("a nonzero exact rational A,B,C,D vector is required")
    polys = prior.prior.special_cycles()["projected_determinants_A_B_C_D"]
    return prior.prior.coefficient_reduce(q.expand(sum(c*p for c, p in zip(values, polys))/(2048*a*a)))


@lru_cache(maxsize=1)
def pure_sector_separator():
    """Uniform low-degree annihilator, with an explicit unprojected CI guard."""
    A, B, C, D = q.symbols("A B C D")
    # Four coefficients are injective Q-linear maps Q^4 -> Q[z]/(z^4+1).
    coefficients = (z*z*A+B+z**3*C+z*D,
                    z*z*A+B-z**3*C-z*D,
                    2*(-z*z*A+B+z*C+z**3*D),
                    2*(-z*z*A+B-z*C-z**3*D))
    coefficient_matrices = [q.Matrix(4, 4, lambda i, j: q.expand(c).coeff(z, i).coeff((A, B, C, D)[j]))
                            for c in coefficients]
    determinants = [m.det() for m in coefficient_matrices]
    assert all(determinants)
    polynomial = pure_sector_polynomial((1, 0, 1, -1))
    supports = tuple(exp for exp, _ in q.Poly(polynomial, *x).terms())
    distances = [sum(max(u-v, 0) for u, v in zip(e, f)) for e, f in combinations(supports, 2)]
    assert min(distances) == 8
    stages = []
    kernels = {}
    for degree in range(1, 8):
        basis = prior.monomials_of_degree(degree)
        killed = tuple(m for m in basis if all(any(u+v > 6 for u, v in zip(m, n)) for n in supports))
        kernels[degree] = killed
        # No two distinct input columns share a surviving output monomial:
        # overlap would force a pairwise support distance <= degree.
        stages.append({"degree": degree, "input_dimension": len(basis),
                       "rank": len(basis)-len(killed), "kernel_dimension": len(killed)})
    assert [len(kernels[d]) for d in range(1, 5)] == [0, 0, 0, 8]
    expected_quartics = {q.expand(u*v*w*w) for u, v, w in product((x[0], x[1]), (x[3], x[4]), (x[2], x[5]))}
    quartics = [monomial(m) for m in kernels[4]]
    assert set(quartics) == expected_quartics
    for f in quartics:
        assert prior.fermat_remainder(f*polynomial) == 0
        assert f.subs({x[2]: 0, x[5]: 0}) == 0
    return {
        "scope": "nonzero rational FULL primitive class in span_Q(A,B,C,D), not merely its e-projection",
        "normalized_example_A_plus_C_minus_D": polynomial,
        "coefficient_injectivity_determinants": determinants,
        "four_monomial_supports": supports,
        "pairwise_support_overlap_degrees": distances,
        "first_possible_nondiagonal_cancellation_degree": min(distances),
        "annihilator_stages": stages,
        "degree4_annihilator_basis": quartics,
        "degree4_common_base_locus": "contains P3={x2=x5=0}, and P3={x0=x1=0}, P3={x3=x4=0}",
        "complete_intersection_separator": "all nonzero six factors would need degree4; three defining quartics cannot be a regular sequence",
        "all_CI_multidegrees_excluded_for_full_class": True,
        "projected_CI_classes_excluded": False,
        "signed_cycle_sums_excluded": False,
    }


def receipt():
    return serialize({"schema": "Theory295NativeHodgeGeometry-v1", "baseline": BASELINE,
        "automatic_promotions": 0,
        "unrestricted_native_Hilbert_germ": unrestricted_normal_deformation(),
        "independent_normal_rank": independent_normal_rank_mod73(),
        "pure_sector_CI_separator": pure_sector_separator(),
        "target": prior.mixed_hodge_plane(1),
        "actual_cycles_on_curved_germ_produced": False,
        "missing_input": "a new central support or non-CI correspondence whose full primitive class has an off-e companion; or a deformable signed combination not obtained by moving the old components separately",
        "nonclaims": ["absence of projected CI producers at other central supports", "absence of non-CI surfaces or correspondences",
            "Hodge membership implies algebraicity", "integral normalization", "formal verification"]})


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
