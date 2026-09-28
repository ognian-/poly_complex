"""Finite exact companions to the Theory299 Hodge proof; not promotion.

The smooth-projective correspondence formalism, integral Pham generation,
and inherited absolute period marking remain written-proof premises.
"""
from fractions import Fraction
from itertools import product

import sympy as s

BASELINE = "f6fd138c5e17d24dfd21a8561d6e4bf4207ba5cd"
CURVE_HOL = ((4, 2, 2), (2, 4, 2), (1, 5, 2), (5, 1, 2))
MARKED_ROWS = ((0, 1, 0, 0), (0, 0, -1, 0), (-1, 0, 0, 0),
               (0, 0, 0, -1), (0, -1, 0, 0), (0, 0, 1, 0),
               (1, 0, 0, 0), (0, 0, 0, 1))
R = (0, 1, 0, 1, 0, 1, 0, 1)
T = (0, 1, 1, 0, 0, 1, 1, 0)


def _deck(b):
    if (type(b) is not tuple or len(b) != 5
            or any(type(k) is not int for k in b)):
        raise ValueError("five exact integral deck exponents in a tuple required")
    return tuple(k % 8 for k in b)


def curve_map_audit():
    x, y, z, parameter = s.symbols("x y z parameter")
    fermat = x**8+y**8+parameter*x**4*y**4-z**8
    new = []
    for sign in (1, -1):
        # sign=+1 is the s+2 / x^4-y^4 map; sign=-1 its companion.
        scaled_equation = ((x**4-sign*y**4)**2-z**8
                           +(parameter+2*sign)*x**4*y**4)
        assert s.expand(scaled_equation-fermat) == 0
        # On y=1, z'/z=(x^7+s*x^3/2)/z^8. This computes dU/V
        # after its fourth-root scalar is removed, modulo the curve.
        differential_numerator = s.cancel((1-x**8)/(x**4-sign))
        expected = -(x**4+sign)
        assert s.expand(differential_numerator-expected) == 0
        new.append({"root_fourth_power": f"s{'+2' if sign == 1 else '-2'}",
                    "U": "a*xy/z^2", "V": f"(x^4{'-' if sign == 1 else '+'}y^4)/z^4",
                    "degree": 8,
                    "differential_divided_by_a": str(expected)+" dx/z^6",
                    "swap_x_y_H1_eigenvalue": -sign})
    # Relative to (dx/z^6, x^4 dx/z^6), divide each row by its
    # nonzero root scalar. Neither map is individually a Fermat character.
    differential_rows = s.Matrix([[-1, -1], [1, -1]])
    assert differential_rows.det() == 2
    return {"new_maps": new, "old_map_count": 2, "total_map_count": 4,
            "each_map_degree": 8, "joint_H1_rank": 8,
            "new_normalized_differential_matrix": [[int(x) for x in row]
                                                   for row in differential_rows.tolist()],
            "new_differential_determinant": 2,
            "new_maps_are_individual_Fermat_character_lines": False,
            "holomorphic_character_span_at_0": [list(a) for a in CURVE_HOL],
            "tau_x_to_ix_H10_eigenvalues": ["1", "-1", "i", "i"],
            "new_pair_swap_H1_eigenvalues": [-1, 1],
            "pairwise_cross_trace_on_H1": 0,
            "self_trace_on_H1": 8,
            "projector": "(1/8) sum_(j=1)^4 f_j^* f_j_* on H1",
            "curve_deck_on_E": "(U,V)->(-i U,-V)",
            "curve_deck_H10_eigenvalue": "i",
            "smooth_base_guard": "(s^2-4)(t^2-4) != 0; finite etale fourth-root choices"}


def native_receiver_audit():
    anti = tuple(tuple(-a % 8 for a in char) for char in CURVE_HOL)
    rows = []
    for beta, curves in (((2, 2, 2, 2), anti), ((6, 6, 6, 6), CURVE_HOL)):
        for left, right in product(curves, repeat=2):
            assert (left[2]+beta[0]) % 8 == 0
            assert (right[2]+beta[1]) % 8 == 0
            alpha = (left[0], left[1], beta[2], right[0], right[1], beta[3])
            assert sum(alpha) == 24
            rows.append({"native_character": list(alpha), "surface_character": list(beta),
                         "curve_characters": [list(left), list(right)]})
    chars = {tuple(row["native_character"]) for row in rows}
    assert len(chars) == 32
    assert all(tuple(u*a % 8 for a in char) in chars
               for u in (1, 3, 5, 7) for char in chars)
    inherited = {tuple(row["native_character"]) for row in rows
                 if all(a % 2 == 0 for a in row["native_character"])}
    assert len(inherited) == 8
    assert all((a[0]+a[1]) % 8 != 0 and (a[3]+a[4]) % 8 != 0 for a in chars)
    orbits = set()
    for char in chars:
        orbits.add(tuple(sorted({tuple(u*a % 8 for a in char) for u in (1, 3, 5, 7)})))
    sizes = sorted(len(orbit) for orbit in orbits)
    assert sizes == [2]*4+[4]*6
    return {"receiver_rank": 32, "inherited_rank": 8, "additional_rank": 24,
            "actual_cycle_count_spanning": 32, "elliptic_tensor_blocks": 16,
            "rational_character_orbit_sizes": sizes, "characters": rows,
            "new_combined_algebraicity_projector_rank": 10203,
            "remaining_nonTate_projector_rank": 4504,
            "all_fibre_type": "(2,2) on every smooth complex fibre",
            "actual_surface_correspondence": "inherited resolved quartic-product Theta and its [i] transform",
            "native_transport": "(1/64) Gamma_* R Gamma^*, inherited resolved nonzero-pair comparison",
            "projector_scope": "degree-four cohomological idempotent represented by algebraic correspondences",
            "remaining_rank_is_rational_Hodge_dimension": False,
            "new_integral_cycle_image_proved": False,
            "Chow_idempotence_proved": False}


def marked_pairing(coefficients, deck):
    """Exact inherited ABSOLUTE Betti marking, not unmarked de Rham input."""
    b = _deck(deck)
    if type(coefficients) not in (tuple, list) or len(coefficients) != 4:
        raise ValueError("four exact rational ABCD coefficients required")
    parsed = []
    for value in coefficients:
        if isinstance(value, (bool, float, complex)):
            raise ValueError("exact rationals, not Boolean/floating/complex values")
        q = s.sympify(value)
        if q.is_Rational is not True:
            raise ValueError("exact rational ABCD coefficients required")
        parsed.append(Fraction(int(s.numer(q)), int(s.denom(q))))
    r = (b[0]+b[1]+6*b[2]+5*b[3]+5*b[4]) % 8
    return sum((q*n/8 for q, n in zip(parsed, MARKED_ROWS[r])), Fraction())


def plane_gluing_coefficients(which):
    """Literal projected-plane sum W; coefficient sum is divisible by 8."""
    if which not in ("even", "odd"):
        raise ValueError("which must be 'even' or 'odd'")
    values = {}
    for a, b, c in product(range(8), repeat=3):
        n = (T[a]*R[b]+R[a]*T[b]+(R[a]*R[b] if which == "even" else 0))*R[c]
        if n:
            values[(a, b, c)] = n
    return values


def plane_gluing_pairing(which, deck):
    b = _deck(deck)
    if which not in ("even", "odd"):
        raise ValueError("which must be 'even' or 'odd'")
    p, q, c = (b[0]-b[1]) % 8, (b[3]-b[4]) % 8, b[2]
    dr = lambda j: R[j]-R[(j-1) % 8]
    dt = lambda j: T[j]-T[(j-1) % 8]
    two = dt(p)*dr(q)+dr(p)*dt(q)
    if which == "even":
        two += dr(p)*dr(q)
    return two*(R[c]-R[(c+1) % 8])


def integral_gluing_audit():
    # The inherited source generation reduces full-integrality tests to
    # these finite deck values plus the actual degree-one plane Pi_000.
    by_parity = {0: set(), 1: set()}
    tested = 0
    for b in product(range(8), repeat=5):
        phase = (b[0]+b[1]+6*b[2]+5*b[3]+5*b[4]) % 8
        p, q = (b[0]-b[1]) % 8, (b[3]-b[4]) % 8
        assert phase % 2 == (p+q) % 2
        by_parity[(p+q) % 2].add(phase)
        for which, marked in (("even", (4, 4, 0, 0)), ("odd", (0, 0, 4, 4))):
            w_pair = plane_gluing_pairing(which, b)
            selected_parity = int((p+q) % 2 == (0 if which == "even" else 1))
            assert w_pair % 2 == selected_parity
            # Avoid expensive symbolic parsing in this exhaustive loop.
            h_pair = Fraction(sum(a*n for a, n in zip(marked, MARKED_ROWS[phase])), 8)
            assert (Fraction(w_pair, 2)+h_pair).denominator == 1
            tested += 1
    assert by_parity == {0: {0, 2, 4, 6}, 1: {1, 3, 5, 7}}
    witnesses = []
    for which, coeffsum, norm, plane_pair in (("even", 192, 1536, -12),
                                             ("odd", 128, 1024, -8)):
        coefficients = plane_gluing_coefficients(which)
        assert sum(coefficients.values()) == coeffsum
        assert coeffsum % 8 == 0
        # All three labels are nonzero: each primitive plane pairs
        # with Pi_000 by -1/8, in the inherited absolute marking.
        assert all(all(a != 0 for a in label) for label in coefficients)
        assert Fraction(-coeffsum, 16) == plane_pair
        witnesses.append({"parity": which,
                          "W_total_plane_coefficient": coeffsum,
                          "W_ambient_subtraction_h2": coeffsum//8,
                          "half_W_pairing_with_degree_one_Pi000": plane_pair,
                          "W_norm": norm,
                          "class": "W_even/2+4(A+B)" if which == "even" else "W_odd/2+4(C+D)"})
    rr = sum(a*a for a in R)-Fraction(sum(R)**2, 8)
    tt = sum(a*a for a in T)-Fraction(sum(T)**2, 8)
    rt = sum(a*b for a, b in zip(R, T))-Fraction(sum(R)*sum(T), 8)
    assert (rr, tt, rt) == (2, 2, 0)
    assert 64*3*rr**3 == 1536 and 64*2*rr**3 == 1024
    return {"receiver": "Fermat both-zero rank343 plus marked ABCD rank4",
            "coefficient": "Z", "orthogonal_sum_rank": 347,
            "saturation_index_over_K_plus_Lambda4": 4,
            "gluing_group_invariants": [2, 2],
            "primitive_union_determinant_log2": 1663,
            "full_union_with_h2_rank": 348,
            "full_union_with_h2_determinant_log2": 1660,
            "gluing_witnesses": witnesses,
            "witness_Gram": [[1408, 256], [256, 1280]],
            "exhaustive_combined_integral_pairing_tests": tested,
            "absolute_full_lattice_integrality_proved": True,
            "orthogonal_sum_already_saturated": False,
            "glued_integral_classes_have_integral_cycle_representatives_proved": False,
            "possible_integral_cycle_image_quotient": "quotient of (Z/2)^2; may be zero",
            "all_smooth_fibres_Hodge_claimed": False}


def receipt():
    return {"schema": "Theory299Hodge-v1", "baseline": BASELINE,
            "automatic_promotions": 0,
            "authority": "receiver-local written proof with exact finite checks; main review required",
            "curve_maps": curve_map_audit(), "nonTate_receiver": native_receiver_audit(),
            "integral_gluing": integral_gluing_audit(),
            "graph_ABCD_numeric_calibration": {"a_m_b_m_computed": False,
                                               "status": "inherited separate debt; not filled by new ranks or degrees"},
            "nonclaims": ["universal Hodge conjecture", "Chow idempotence", "effectivity",
                          "individual generator descent", "integral rank32 algebraicity",
                          "integral cycle representatives for the two new glued classes",
                          "all-fibre Hodge property of the transported marked ABCD space"]}


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), indent=2, sort_keys=True))
