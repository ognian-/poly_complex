"""Exact smooth-Fermat Hodge chart, rational character test and actual cycles.

No substitution into the old T-denominator frame is authorized at T=0.
This module constructs a new monomial residue frame and cancels the exact
change-of-frame identity before evaluating. Betti rationality is established
geometrically in the accompanying proof, not by rational de Rham coordinates.
"""
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from apoly.theory290_hodge_gm import T, BASIS, connection, pole_reduce
from apoly.theory291_hodge import cancel_matrix, serialize
from apoly.theory291_hodge_cycles import (
    x, a, b, c, native_factors, determinant, projected_polynomial,
    socle_coefficient, linear_plane_obstruction,
)

BASELINE = "1b1ef28e29de58fc6d965c86274361dd31107352"
ZETA = s.Symbol("zeta8")
UNITS = (1, 3, 5, 7)


def fermat_characters():
    result = []
    for u, v, n in product(range(1, 8), range(1, 8), UNITS):
        alpha = (u, v, 2*n % 8, -n % 8, -n % 8, 2*n % 8)
        if sum(alpha) % 8 == 0:
            result.append(alpha)
    return tuple(sorted(result, key=lambda alpha: (sum(alpha), alpha)))


CHARACTERS = fermat_characters()
FERMAT_BASIS = tuple((sum(alpha)//8, alpha[2]-1,
                     tuple(alpha[j]-1 for j in (0, 1, 3, 4)))
                    for alpha in CHARACTERS)


def character_orbits():
    remaining, result = set(CHARACTERS), []
    while remaining:
        alpha = min(remaining)
        orbit = sorted({tuple(u*v % 8 for v in alpha) for u in UNITS})
        poles = [sum(beta)//8 for beta in orbit]
        result.append({"representative": alpha, "orbit": orbit,
                       "pole_orders": poles,
                       "rational_H22": all(k == 3 for k in poles)})
        remaining.difference_update(orbit)
    return result


@lru_cache(maxsize=1)
def regular_chart():
    """New residue columns in old chart; identities computed before T=0."""
    change = s.Matrix.hstack(*(pole_reduce({exponents: 1}, pole, e)
        for pole, e, exponents in FERMAT_BASIS))
    inverse = cancel_matrix(change.inv())
    matrix = cancel_matrix(inverse*(connection()*change + change.diff(T)))
    assert cancel_matrix(connection()*change + change.diff(T) - change*matrix) == s.zeros(24)
    assert all(s.denom(entry).subs(T, 0) != 0 for entry in matrix)
    # Pole filtration survives the actual transition on the overlap.
    assert all(change[i, j] == 0 for i in range(24) for j in range(24)
               if BASIS[i][0] > FERMAT_BASIS[j][0])
    return change, matrix


def reduce_constants(value):
    # i is chosen as zeta8^2, not as an independent fourth root.
    return s.expand(s.rem(s.rem(s.expand(value).subs(s.I, ZETA**2),
                                    a**4+2, a), ZETA**4+1, ZETA))


def coefficient_reduce(poly):
    return s.expand(sum(reduce_constants(value)*s.prod(y**n for y, n in zip(x, monomial))
                        for monomial, value in s.Poly(poly, *x).terms()))


def diagonal_pullback(poly, coordinate, power=1):
    """Residue pullback includes the volume determinant."""
    return coefficient_reduce(ZETA**power*poly.subs(x[coordinate], ZETA**power*x[coordinate]))


@lru_cache(maxsize=1)
def special_cycles():
    factors = tuple(coefficient_reduce(f.subs({T: 0, c: -2, b: a}, simultaneous=True))
                    for f in native_factors())
    F0 = x[0]**8+x[1]**8+x[3]**8+x[4]**8-x[2]**8-x[5]**8
    assert coefficient_reduce(sum(factors[2*j]*factors[2*j+1] for j in range(3))-F0) == 0
    P = coefficient_reduce(projected_polynomial(determinant(), fermat_reduce=True)
                            .subs({T: 0, c: -2, b: a}, simultaneous=True))
    # q is x2 -> zeta8*x2; the old B uses this literal rho_q.
    PB = diagonal_pullback(P, 2)
    PC = diagonal_pullback(P, 0)
    PD = diagonal_pullback(PB, 0)
    polynomials = (P, PB, PC, PD)
    gram = s.Matrix(4, 4, lambda i, j: reduce_constants(
        -socle_coefficient(polynomials[i]*polynomials[j])/8**7))
    assert gram == 32*s.eye(4)
    columns = []
    for polynomial in polynomials:
        column = s.zeros(24, 1)
        coefficients = s.Poly(polynomial, *x)
        for j, alpha in enumerate(CHARACTERS):
            if sum(alpha) == 24:
                column[j] = coefficients.coeff_monomial(s.prod(y**(n-1) for y, n in zip(x, alpha)))/4
        columns.append(column)
    initial = s.Matrix.hstack(*columns)
    assert initial.rank() == 4
    expected = {tuple(alpha) for orbit in character_orbits() if orbit["rational_H22"] for alpha in orbit["orbit"]}
    assert {CHARACTERS[j] for j in range(24) if any(initial[j, k] for k in range(4))} == expected
    C_factors = tuple(coefficient_reduce(f.subs(x[0], ZETA*x[0])) for f in factors)
    assert coefficient_reduce(sum(C_factors[2*j]*C_factors[2*j+1] for j in range(3))-F0) == 0
    return {"factor_pairs_A": factors, "factor_pairs_C": C_factors,
            "projected_determinants_A_B_C_D": polynomials,
            "Gram_A_B_C_D": gram, "initial_residue_columns": initial}


@lru_cache(maxsize=1)
def response_jets(order=4):
    """Exact Taylor coefficients of marked Betti classes under y'=-N*y."""
    if type(order) is not int or order < 1:
        raise ValueError("positive integral response-jet order required")
    _, matrix = regular_chart()
    coefficients = [matrix.applyfunc(lambda value: s.expand(s.series(value, T, 0, order).removeO()).coeff(T, j))
                    for j in range(order)]
    jets = [special_cycles()["initial_residue_columns"]]
    for n in range(order):
        next_jet = -sum((coefficients[j]*jets[n-j] for j in range(n+1)), s.zeros(24, 4))/(n+1)
        jets.append(next_jet.applyfunc(reduce_constants))
    bad = [i for i, entry in enumerate(FERMAT_BASIS) if entry[0] == 4]
    responses = [jet[bad, :] for jet in jets]
    first_nonzero = [next((j for j, jet in enumerate(responses) if any(jet[:, k])), None) for k in range(4)]
    return {"order": order, "pole4_row_indices": bad,
            "horizontal_Taylor_coefficients": jets,
            "F2_quotient_Taylor_coefficients": responses,
            "first_nonzero_F2_response_orders_A_B_C_D": first_nonzero,
            "complement_first_response_minor_rows": [20, 23],
            "complement_first_response_minor": reduce_constants(responses[1].extract([2, 5], [2, 3]).det())}


def independent_fermat_connection():
    """Direct signed-Fermat monomial pole reduction, without old-chart data."""
    out = s.zeros(24)
    index = {alpha: i for i, alpha in enumerate(CHARACTERS)}
    H = (((4, 4, 0, 0, 0, 0), 1), ((0, 0, 0, 4, 4, 0), -1))
    signs = (1, 1, -1, 1, 1, -1)
    for col, alpha in enumerate(CHARACTERS):
        pole = sum(alpha)//8
        for shift, sign in H:
            exponents = [u-1+v for u, v in zip(alpha, shift)]
            coefficient, current_pole = -pole*sign, pole+1
            while any(n >= 7 for n in exponents):
                j = next(i for i, n in enumerate(exponents) if n >= 7)
                coefficient *= s.Rational(exponents[j]-7, 8*signs[j]*(current_pole-1))
                if coefficient == 0:
                    break
                exponents[j] -= 8
                current_pole -= 1
            if coefficient:
                beta = tuple(n+1 for n in exponents)
                assert sum(beta)//8 == current_pole
                out[index[beta], col] += coefficient
    return out


@lru_cache(maxsize=1)
def contact_filtration(order=4):
    """Differentiated full F2 annihilator at the regular smooth chart point."""
    if type(order) is not int or order < 0:
        raise ValueError("nonnegative integral contact-filtration order required")
    matrix = regular_chart()[1]
    row = s.eye(24)[18:, :]
    rows, stages = [], []
    for n in range(order+1):
        rows.append(row.subs(T, 0))
        stacked = s.Matrix.vstack(*rows)
        independent = list(stacked.T.rref()[1])
        selected = stacked[independent, :]
        columns = list(selected.rref()[1])
        stages.append({"through_derivative_order": n,
            "rank": selected.rows, "kernel_dimension": 24-selected.rows,
            "complex_H22_kernel_dimension": 12-stacked[:, 6:18].rank(),
            "minor_rows": independent, "minor_columns": columns,
            "nonzero_minor": selected[:, columns].det()})
        row = cancel_matrix(row.diff(T)-row*matrix)
    return {"order": order, "derivative_rows_at_zero": rows, "stages": stages,
            "rational_H22_first_contact_kernel": "span_Q(A,B), by actual cycle comparison"}


def receipt():
    change, matrix = regular_chart()
    assert matrix.subs(T, 0) == independent_fermat_connection()
    return serialize({"schema": "Theory293SpecialFermatHodge-v1", "baseline": BASELINE,
        "automatic_promotions": 0, "smooth_parameter": "T=0; all six partials are nonzero constants times x_j^7",
        "coefficient_field": "Q(a,zeta8), a^4=-2, zeta8^4=-1, i=zeta8^2",
        "characters": CHARACTERS, "regular_residue_basis": FERMAT_BASIS,
        "old_chart_transition": change, "new_connection": matrix,
        "new_connection_at_zero": matrix.subs(T, 0),
        "independent_direct_Fermat_connection_matches": True,
        "transition_determinant": s.factor(change.det()),
        "rational_character_orbits": character_orbits(),
        "Hodge_dimensions_F3_F2_F1": [6, 18, 24],
        "rational_H22_rank_at_zero": 4, "native_algebraic_rank_at_zero": 4,
        "new_L_perp_algebraic_rank": 2, "cycles": special_cycles(),
        "response_jets": response_jets(), "full_contact_filtration": contact_filtration(),
        "paired_plane_control": linear_plane_obstruction(),
        "sources": [
            {"role": "integral Betti representation and equivariant residue character comparison",
             "source": "Eduard Looijenga, Fermat varieties and the periods of some hypersurfaces, arXiv:1005.1733v1",
             "url": "https://arxiv.org/pdf/1005.1733v1",
             "sha256": "ffa20ee655d4665c960e08babb2f7656843755e1c96ad76c16de177dadbed696",
             "passages": "section 2, Corollary 2.2 and Characters and the Griffiths-De Rham description, pp 5 and 8",
             "adapter": "signed receiver to all-plus Fermat by scaling x2,x5 by an eighth root of -1; pullback character labels invert the source module-action labels",
             "read_after_blind_freeze": True},
            {"role": "complete-intersection class and intersection formulas",
             "path": "../poly-assist/sources/arxiv/1812.03964v5/source.tar",
             "sha256": "d914abad20b8cc5eb58fa736bbfb112556e1818b64b47408f9bf2397d855873e",
             "passages": "intro.tex lines 3-37; s4.tex lines 1-44",
             "read_only_after_blind_freeze": True},
            {"role": "smooth projective residue and pole filtration",
             "path": "../poly-assist/sources/arxiv/2007.13786/source/gauss.tex",
             "sha256": "3d3710c047c820138dbab1cabdd552b8c32cf082f367b4baecc51af1a7c04333",
             "passages": "lines 163-185", "read_only_after_blind_freeze": True}],
        "authority": "receiver-local derivation plus source-scoped smooth residue and complete-intersection class formula",
        "nonclaims": ["full cohomology Hodge conjecture", "all fibres Hodge generation", "integral saturation", "finite jet implies cycle", "old W algebraization", "Lean proof"]})


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
