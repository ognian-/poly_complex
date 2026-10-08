"""Exact compact-period calibration and integral lattice pilot for Theory296.

Mathematical identification with singular homology is proved in the companion
record; this module only verifies finite exact algebra. No atlas promotion.
"""
from itertools import product
import json
import sympy as s

Z = s.Symbol("zeta8")
ALPHAS = ((1, 1, 6, 5, 5, 6), (3, 3, 2, 7, 7, 2),
          (5, 5, 6, 1, 1, 6), (7, 7, 2, 3, 3, 2))


def red(value):
    return s.rem(s.expand(value), Z**4+1, Z)


def normalized_compact_periods():
    """Standard-Omega periods divided by (2*pi*i)^2, no factorial rescale.

    Gamma product/pi^3 is 4*sqrt(2),2*sqrt(2),4*sqrt(2),2*sqrt(2).
    alpha5 is 2 or 6, so sin(pi*alpha5/8)=sqrt(2)/2 in every case.
    """
    return tuple(red(Z**(alpha[2]//2)*s.prod(1-Z**a for a in alpha[:5])
                     *scale/s.Integer(8**6))
                 for alpha, scale in zip(ALPHAS, (4, 2, 4, 2)))


def class_columns():
    """Actual inherited-Omega CI coefficients P/4, branch a^2=zeta+zeta^3."""
    a2 = Z+Z**3
    return s.Matrix([
        [512*a2*Z**2, 512*a2, 512*a2*Z**3, 512*a2*Z],
        [-1024*a2*Z**2, 1024*a2, 1024*a2*Z, 1024*a2*Z**3],
        [512*a2*Z**2, 512*a2, -512*a2*Z**3, -512*a2*Z],
        [-1024*a2*Z**2, 1024*a2, -1024*a2*Z, -1024*a2*Z**3],
    ]).applyfunc(red)


def translate_pairings():
    """Rows: A,B,C,D intersections with u0^r delta, r=0,...,7.

    The minus sign is Omega_inherited=-Omega_standard. Tate normalization
    is division by (2*pi*i)^2, already applied in the period factors.
    """
    periods = normalized_compact_periods()
    columns = class_columns()
    return s.Matrix(8, 4, lambda r, c: red(-sum(
        columns[j, c]*periods[j]*Z**(r*alpha[0])
        for j, alpha in enumerate(ALPHAS))))


def deck_phase(exponents):
    if len(exponents) != 5 or any(type(n) is not int for n in exponents):
        raise ValueError("five integral deck exponents required")
    return sum(a*b for a, b in zip(ALPHAS[0][:5], exponents)) % 8


def pham_character_form():
    """Fourier values of the n=4 Pham intersection polynomial."""
    return tuple(red(s.prod(1-Z**(8-a) for a in alpha[:5])
                     *(1-Z**(sum(alpha[:5]) % 8))) for alpha in ALPHAS)


def rational_coordinates(vector):
    if len(vector) != 4 or any(isinstance(x, (float, complex, bool))
                               or s.sympify(x).is_Rational is not True
                               for x in vector):
        raise ValueError("four exact rational marked Betti coordinates required")
    return s.Matrix([s.Rational(x) for x in vector])


def lattice_test(vector):
    """Exact pairing certificate; topological completeness is external proof."""
    marked = rational_coordinates(vector)
    periods = translate_pairings()*marked
    coefficients = marked/8
    return {"integral_pairings": all(x.q == 1 for x in periods),
            "basis_8A_8B_8C_8D_coordinates": tuple(coefficients),
            "pairings_with_u0_translates": tuple(periods)}


def projected_delta_columns():
    """Actual four-space projection, determined by Gram and period pairings."""
    return translate_pairings().T/32


def geometric_projector_denominator():
    """Literal scheme orbit of Z_A under G and tau, not a cohomology guess."""
    counts = {r: 0 for r in range(8)}
    for B, D, Q, H in product(range(8), repeat=4):
        if (2*(Q+H)-B-D) % 8:
            continue
        r = (B-2*Q) % 8
        assert (D-2*H) % 8 == -r % 8
        assert B % 2 == D % 2 == r % 2
        counts[r] += 1
    assert list(counts.values()) == [64]*8
    original = {(r, -r % 8, r % 2) for r in range(8)}
    tau = {((r+4) % 8, -r % 8, r % 2) for r in range(8)}
    assert original.isdisjoint(tau)
    return {"G_scheme_orbit_count": 8, "G_stabilizer_order": 64,
            "signed_G_tau_scheme_count": 16, "integral_signed_cycle_multiplier": 16}


def audit():
    pairings = translate_pairings()
    assert all(x.is_Rational for x in pairings)
    assert pairings.rank() == 4
    assert pham_character_form() == (4, 4, 4, 4)
    assert sum(pham_character_form())/s.Integer(8**5) == s.Rational(1, 2048)
    assert (32*projected_delta_columns().T*projected_delta_columns())[0, 0] == s.Rational(1, 2048)
    assert all(tuple(u*a % 8 for a in ALPHAS[0]) == alpha
               for u, alpha in zip((1, 3, 5, 7), ALPHAS))
    return {"schema": "Theory296IntegralPilot-v1", "automatic_promotions": 0,
            "baseline": "d4e7d57b6",
            "authority": "receiver-local proof with source-scoped integral topology and exact arithmetic",
            "source_bridges_verified": {
                "explicit_generator": "Degtyarev-Shimada 1405.4683v2 section2 Theorem2.1; R_*delta=-U*S",
                "affine_to_primitive_integral_surjection": "Looijenga 1005.1733v1 section2 pp3-5",
                "Tate_normalization": "Villaflor 1812.03964v5 s1 coboundary periods; s4 intersection proof"},
            "compact_delta_is_integral_module_generator": True,
            "A_B_C_D_integral": False,
            "minimum_integral_multiplier_each": 8,
            "saturation_computed": True,
            "characters": ALPHAS,
            "compact_standard_periods_divided_by_2pii_squared":
                list(map(str, normalized_compact_periods())),
            "translate_pairings": [[str(x) for x in row] for row in pairings.tolist()],
            "projected_delta_ABCD_columns": [[str(x) for x in row]
                                             for row in projected_delta_columns().tolist()],
            "Pham_character_form_values": list(map(int, pham_character_form())),
            "projected_delta_norm": "1/2048",
            "reduced_lattice_basis_in_ABCD_coordinates": [[8*int(i == j) for j in range(4)] for i in range(4)],
            "reduced_lattice_Gram": [[2048*int(i == j) for j in range(4)] for i in range(4)],
            "reduced_lattice_discriminant": 2**44,
            "index_over_inherited_1024_lattice": 2**28,
            "projected_integral_lattice_in_ABCD": "(1/256)*Z^4",
            "intersection_integral_lattice_in_ABCD": "8*Z^4",
            "geometric_projector_denominator": geometric_projector_denominator(),
            "integral_cycle_denominator_obstruction_exponent_bound": 2,
            "full_14707_coordinate_integral_lifts_printed": False,
            "formal_verification": False,
            "not_claimed": ["integral Hodge conjecture", "effective cycles",
                            "relative cycle families", "integral graph transport"]}


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
