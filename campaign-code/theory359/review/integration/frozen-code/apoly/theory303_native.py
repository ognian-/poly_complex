"""Exact bounded companions for native coefficient-curvature obstruction.

The native proof and the ACTUAL field guards are in theory303-native.md.
The literal service permits only nonzero Q[s,b] denominator sources, at
prefixes 0,1,2. Their native nonvanishing follows from algebraic independence
and the actual coefficient embeddings; symbolic u is not a field oracle.
No evidence, grammar record or authority state is changed by this module.
"""
from fractions import Fraction
import re

import sympy as sp

from apoly.theory300_native import alternating_receiver
from apoly.theory301_native import B, S, U, action, variables


Y1, Y2 = variables(2)
VARIABLES = (B, S, U, Y1, Y2)
MAX_TERMS = 24
MAX_DENOMINATORS = 8


def _rational(value):
    if type(value) is int:
        result = Fraction(value)
    elif type(value) is str and re.fullmatch(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?", value):
        result = Fraction(value)
    else:
        raise ValueError("coefficients need exact integers or rational strings")
    if max(abs(result.numerator), result.denominator) > 10**6:
        raise ValueError("coefficient exceeds the bounded service cap")
    return sp.Rational(result.numerator, result.denominator)


def _polynomial(terms, source=False):
    """Sparse polynomial; only u may have negative exponents in numerators."""
    if type(terms) is not list or len(terms) > MAX_TERMS:
        raise ValueError("a finite sparse list of at most24 terms is required")
    symbols = (B, S) if source else VARIABLES
    result = sp.Integer(0)
    for term in terms:
        if type(term) is not dict or set(term) != {"coefficient", "powers"}:
            raise ValueError("a monomial needs exactly coefficient and powers")
        powers = term["powers"]
        if type(powers) is not list or len(powers) != len(symbols):
            raise ValueError("wrong number of addressed monomial powers")
        for index, exponent in enumerate(powers):
            lower = -4 if not source and index == 2 else 0
            if type(exponent) is not int or not lower <= exponent <= 4:
                raise ValueError("only bounded integer powers and Laurent u are allowed")
        result += _rational(term["coefficient"])*sp.prod(
            symbol**power for symbol, power in zip(symbols, powers))
    return sp.expand(result)


def _fraction(packet):
    if type(packet) is not dict or set(packet) != {"numerator", "denominators"}:
        raise ValueError("a correction needs exactly numerator and denominators")
    numerator = _polynomial(packet["numerator"])
    certificates = packet["denominators"]
    if type(certificates) is not list or len(certificates) > MAX_DENOMINATORS:
        raise ValueError("a finite prefix-denominator list is required")
    denominator, diagonal_denominator = sp.Integer(1), sp.Integer(1)
    rows = []
    for item in certificates:
        if type(item) is not dict or set(item) != {"prefix", "source"}:
            raise ValueError("a denominator needs exactly prefix and source")
        prefix = item["prefix"]
        if type(prefix) is not int or prefix not in (0, 1, 2):
            raise ValueError("only prefixes0,1,2 belong to the degree-two module")
        source = _polynomial(item["source"], source=True)
        if source == 0:
            raise ValueError("a source denominator must be a nonzero Q[s,b] polynomial")
        image = sp.expand(source.xreplace(action(prefix)))
        diagonal = sp.expand(image.subs({Y1: B, Y2: B}, simultaneous=True))
        # This exact symbolic check is a companion to the actual beta/id proof.
        if diagonal == 0:
            raise AssertionError("a certified source denominator lost its diagonal image")
        denominator *= image
        diagonal_denominator *= diagonal
        rows.append({"prefix": prefix, "source": str(source),
                     "image": str(image), "diagonal_image": str(diagonal),
                     "native_nonzero_reason": "actual beta on K" if prefix == 1
                     else "identity on actual K"})
    return numerator, denominator, diagonal_denominator, rows


def construct(packet):
    """Check a proposed restricted degree-two correction, not all sections.

    x corrects s and y corrects C=B+u^-1 e. The output retains its exact
    residual and the nonzero quotient class under Y1=Y2=b. No arbitrary
    rational-function parsing or native ideal-membership decision occurs.
    """
    if type(packet) is not dict or set(packet) != {"x", "y"}:
        raise ValueError("packet requires exactly the two addressed corrections x,y")
    nx, dx, ex, x_rows = _fraction(packet["x"])
    ny, dy, ey, y_rows = _fraction(packet["y"])
    # Keep products factored to bound expansion; the identity is exact.
    residual = -1/U + (Y2-B)*nx/dx + U*(Y1-B)*ny/dy
    # Evaluate each term before expanding a potentially large denominator.
    diagonal_x = sp.expand(nx.subs({Y1: B, Y2: B}, simultaneous=True))/ex
    diagonal_y = sp.expand(ny.subs({Y1: B, Y2: B}, simultaneous=True))/ey
    diagonal_residual = -1/U + sp.Integer(0)*diagonal_x + sp.Integer(0)*diagonal_y
    assert diagonal_residual == -1/U
    return {"schema": "Theory303NativeCoefficientResidual-v1",
            "automatic_promotions": 0,
            "scope": "prescribed degree-two prefix-localized correction module only",
            "x_value": str(nx/dx), "y_value": str(ny/dy),
            "denominator_certificates": {"x": x_rows, "y": y_rows},
            "commutator_residual": str(residual),
            "quotient_map": "Y1 -> b, Y2 -> b; left K fixed",
            "quotient_residual": str(diagonal_residual),
            "restricted_correction_possible": False,
            "native_authority": "written exact commutator and localization proof",
            "arbitrary_native_ideal_membership_decided": False,
            "all_filtered_K_sections_excluded": False,
            "solid_realization_excluded": False}


def matrix_checks():
    """Independent inherited native receivers check the noncommutative signs."""
    rows = []
    for shifts in ((1, 2), (2, -3, 5)):
        receiver = alternating_receiver(shifts)
        b, u, s, theta, e = (receiver[key] for key in ("B", "U", "S", "theta", "e"))
        c = b + u.inv()*e
        checks = {
            "centralizer_projection": c-(b+u*b*u.inv())/2,
            "theta_centralization": theta*c-c*theta,
            "curvature": s*c-c*s+u.inv()*e*e,
            "jacobi_e": s*e-e*s-e*e+b*u*e,
            "u_commutator": b*u-u*b-2*e,
            "averaging_multiplicativity_defect": (b*b+u*b*b*u.inv())/2-c*c
                                                +u.inv()*u.inv()*e*e,
        }
        for matrix in checks.values():
            assert all(sp.cancel(entry) == 0 for entry in matrix)
        leading = sp.cancel((s*c-c*s)[0, 4])
        assert leading == -sp.Integer(shifts[0]*shifts[1])/U
        rows.append({"shifts": list(shifts), "size": b.rows,
                     "identities": list(checks), "degree_two_extreme_residual": str(leading)})
    return rows


def checks():
    empty = {"numerator": [], "denominators": []}
    check = construct({"x": empty, "y": empty})
    assert check["quotient_residual"] == "-1/u"
    # The illicit rational solution requires a denominator killed by the quotient.
    illicit = 1/(U**2*(Y1-B))
    assert sp.cancel(-1/U+U*(Y1-B)*illicit) == 0
    return {"schema": "Theory303NativeChecks-v1", "automatic_promotions": 0,
            "matrix_companions": matrix_checks(),
            "quotient_cokernel": "A2/(Y1-b,Y2-b) is actual K",
            "curvature_class": "-1/u",
            "illicit_fraction_field_repair": str(illicit),
            "illicit_denominator_diagonal": 0,
            "restricted_no_correction": True,
            "full_coefficient_section_nonexistence": False}


if __name__ == "__main__":
    import json
    print(json.dumps(checks(), indent=2))
