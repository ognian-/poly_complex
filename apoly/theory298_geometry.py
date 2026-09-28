"""Exact companions to Theory298 geometry; no automatic atlas promotion.

The topological generator, residue comparison and global geometric arguments
are premises of the companion proof, not conclusions of this finite checker.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

import sympy as s

BASELINE = "27a47952336146ebc3a60fb850060889825e699b"


def _labels(value):
    if (type(value) is not tuple or len(value) != 3
            or any(type(a) is not int or not 0 <= a < 8 for a in value)):
        raise ValueError("three integral root labels in range(8) required")
    return value


def plane_pham_pairing(labels, deck=(0, 0, 0, 0, 0)):
    """Actual Fermat intersection, in the oriented Theory295/296 convention."""
    a, b, c = _labels(labels)
    if (type(deck) is not tuple or len(deck) != 5
            or any(type(n) is not int for n in deck)):
        raise ValueError("five exact integral deck exponents required")
    a = (a-deck[0]+deck[1]) % 8
    b = (b-deck[3]+deck[4]) % 8
    c = (c-deck[2]) % 8
    return ((int(a == 0)-int(a == 7))
            * (int(b == 0)-int(b == 7))
            * (int(c == 0)-int(c == 1)))


def primitive_plane_gram(left, right):
    _labels(left)
    _labels(right)
    equal = sum(a == b for a, b in zip(left, right))
    return Fraction(-(-7)**equal, 8)


def saturation_coordinates(values):
    """Input is independently marked coefficients in v_abc, a,b,c=0..6.

    Does not authenticate a caller's Betti marking. Projected plane module M
    is NOT already integral cohomology: its final mod-eight test is essential.
    """
    if type(values) not in (tuple, list) or len(values) != 343:
        raise ValueError("343 exact rational marked plane coefficients required")
    out = []
    for value in values:
        if isinstance(value, (bool, float, complex)):
            raise ValueError("no Boolean, floating or complex coefficients")
        expr = s.sympify(value)
        if expr.is_Rational is not True:
            raise ValueError("exact rational coefficients required")
        out.append(Fraction(int(s.numer(expr)), int(s.denom(expr))))
    in_M = all(v.denominator == 1 for v in out)
    total = sum(out)
    return {"in_projected_plane_module": in_M,
            "in_integral_Betti_lattice": in_M and total.denominator == 1
            and total.numerator % 8 == 0,
            "coefficient_sum": str(total)}


def pham_calibration_audit():
    """Exact one-character Gamma-cancelled factor, then finite Fourier sums."""
    z = s.Symbol("z")
    red = lambda f: s.rem(s.expand(f), z**4+1, z)
    # eta^(-a)/sin(pi*a/8)=2i/(zeta^a-1); three factors of
    # 8 in the CI Jacobian, its /4, and Gamma(3)=2 give 1/512.
    rows_minus, rows_plus = [], []
    for label in range(8):
        minus = red(sum((1-z**((-a) % 8))*z**((-a*label) % 8)
                        for a in range(1, 8)))/8
        plus = red(sum((1-z**a)*z**((-a*label) % 8)
                       for a in range(1, 8)))/8
        assert minus == int(label == 0)-int(label == 7)
        assert plus == int(label == 0)-int(label == 1)
        rows_minus.append(int(minus))
        rows_plus.append(int(plus))
    # Cyclic neighbouring differences span the FULL augmentation lattice,
    # not an index-eight sublattice of it: a 7x7 minor is a unit.
    cyclic = s.Matrix(8, 8, lambda i, j:
                      int(i == j)-int(i == (j+1) % 8))
    assert abs(cyclic[:7, :7].det()) == 1
    assert cyclic.rank() == 7
    x, y, r = s.symbols("x y r")
    f = x-r*y
    g = sum(r**j*x**(7-j)*y**j for j in range(8))
    jac = s.diff(f, x)*s.diff(g, y)-s.diff(f, y)*s.diff(g, x)
    expected = 8*sum(r**(j+1)*x**(6-j)*y**j for j in range(7))
    assert s.expand(jac-expected) == 0
    # Independent normalization from the actual Pham intersection form.
    one_sum = red(sum((1-z**a)*(1-z**((-a) % 8)) for a in range(1, 8)))
    pham_projected_norm = one_sum**3/s.Integer(8**5)
    h_inverse = s.eye(7)+s.ones(7)
    e0 = s.eye(7)[:, 0]
    e01 = e0-s.eye(7)[:, 1]
    calibrated_norm = ((e0.T*h_inverse*e0)[0]**2
                       *(e01.T*h_inverse*e01)[0]/64)
    assert pham_projected_norm == calibrated_norm == s.Rational(1, 8)
    return {"CI_pair_jacobian": "8 sum_(j=0)^6 r^(j+1)x^(6-j)y^j",
            "signed_six_factor_determinant": "-512 product of the three pair sums",
            "normalized_character_coefficient":
            "(1/512)(1-zeta^-a)(1-zeta^-b)(1-zeta^c)",
            "minus_Fourier_row": rows_minus, "plus_Fourier_row": rows_plus,
            "Pham_plane_intersections": [
                {"labels": list(labels), "pairing": plane_pham_pairing(labels)}
                for labels in product(range(8), repeat=3)
                if plane_pham_pairing(labels)],
            "augmentation_minor_determinant": 1,
            "independent_projected_Pham_norm": "1/8",
            "full_integral_homology_generation": "inherited Theory296, not inferred here"}


def plane_lattice_audit():
    h = s.eye(7)-s.ones(7)/8
    assert h.det() == s.Rational(1, 8)
    # det(A tensor B)=det(A)^rank(B)*det(B)^rank(A).
    d_log2 = 6*343+3*49*3
    m_log2 = 6*343-3*49*3
    k_log2 = m_log2+6
    assert (d_log2, m_log2, k_log2) == (2499, 1617, 1623)
    smith_M_over_D = {8**k: comb(3, k)*6**(3-k) for k in range(1, 4)}
    smith_K_over_D = {8: 108, 64: 19}
    assert sum(smith_M_over_D.values()) == 127
    assert 3*108+6*19 == 438
    return {"rank_primitive": 343, "rank_full_plane_lattice": 344,
            "primitive_Gram_relation_rank": 169,
            "full_plane_integral_relation_rank": 168,
            "projected_module_M": "(Z^8/Z*1)^tensor3",
            "saturated_Betti_lattice_K": "ker(M -> Z/8; v_abc -> 1)",
            "explicit_integral_cycle_basis":
            "8 Pi_000-h^2; Pi_abc-Pi_000 for (a,b,c) in {0,...,6}^3 minus (0,0,0)",
            "D_Gram_determinant_log2": d_log2,
            "M_Gram_determinant_log2": m_log2,
            "K_Gram_determinant_log2": k_log2,
            "full_plane_Gram_determinant_log2": k_log2-3,
            "index_M_over_D_log2": 441, "index_K_over_D_log2": 438,
            "M_over_D_invariants": smith_M_over_D,
            "K_over_D_invariants": smith_K_over_D,
            "saturation_proved": True,
            "integral_cycle_class_image_equals_K": True,
            "scope": "both-zero rank343; every smooth complex fibre",
            "Chow_independence_claimed": False}


def descent_audit():
    labels = tuple(product((1, -1), range(4)))
    rotate = lambda label: (label[0], (label[1]+label[0]) % 4)
    invert = lambda label: (-label[0], label[1])
    orbit, todo = {labels[0]}, [labels[0]]
    while todo:
        current = todo.pop()
        for nxt in (rotate(current), invert(current)):
            if nxt not in orbit:
                orbit.add(nxt)
                todo.append(nxt)
    assert len(orbit) == 8
    assert all(invert(rotate(invert(a))) ==
               (a[0], (a[1]-a[0]) % 4) for a in labels)
    return {"geometric_binary_root_monodromy": "D4 of order8, transitive",
            "parameterization": "s=-(u^4+u^-4), roots i^j*u and i^j/u",
            "independent_parameter_monodromy": "D4 x D4",
            "global_flat_invariant_rank_in_both_zero": 0,
            "fixed_c_plane_trace": "sum_(a,b) Pi_abc=8*h^2; primitive trace=0",
            "labelled_cycles_descend_individually": False,
            "finite_cover_trace_is_integral_cycle": True,
            "averaging_may_introduce_denominators": True}


def non_tate_receiver_audit():
    x, y, z, parameter = s.symbols("x y z parameter")
    u = y**2/z**2
    v = (x**4+parameter*y**4/2)/z**4
    equation = s.factor((v*v-1+(1-parameter**2/4)*u**4)*z**8)
    fermat = x**8+y**8+parameter*x**4*y**4-z**8
    assert s.expand(equation-fermat) == 0
    curve_hol = ((4, 2, 2), (2, 4, 2))
    curve_anti = tuple(tuple((-a) % 8 for a in char) for char in curve_hol)
    rows = []
    for beta, curves, hodge in (((2, 2, 2, 2), curve_anti, (2, 0)),
                               ((6, 6, 6, 6), curve_hol, (0, 2))):
        for left, right in product(curves, repeat=2):
            assert (left[2]+beta[0]) % 8 == 0
            assert (right[2]+beta[1]) % 8 == 0
            alpha = (left[0], left[1], beta[2], right[0], right[1], beta[3])
            assert sum(alpha) == 24
            rows.append({"native_character": list(alpha), "surface_character": list(beta),
                         "curve_characters": [list(left), list(right)]})
    chars = {tuple(row["native_character"]) for row in rows}
    assert len(chars) == 8
    assert all(tuple(unit*a % 8 for a in char) in chars
               for unit in (1, 3, 5, 7) for char in chars)
    a, b, c, d, zz, ww = s.symbols("a b c d zz ww")
    mapped = (a*ww)**4+(b*ww)**4-(zz*c)**4-(zz*d)**4
    assert s.expand(mapped-ww**4*(a**4+b**4-zz**4)
                    +zz**4*(c**4+d**4-ww**4)) == 0
    return {"constant_elliptic_curve": "E:V^2=1-U^4, origin (0,1)",
            "curve_quotient_degree_each": 8,
            "curve_quotients": ["U=a_s*y^2/z^2, V=(x^4+s*y^4/2)/z^4",
                                 "U=a_s*x^2/z^2, V=(y^4+s*x^4/2)/z^4"],
            "branch_guard": "a_s^4=1-s^2/4 !=0; similarly t",
            "surface_square_map_degree": 8,
            "quartic_product_map_degree": 4,
            "quartic_product_base_points": 16,
            "quartic_curve_to_E_degree": 2,
            "surface_nonTate_orbit": [[2, 2, 2, 2], [6, 6, 6, 6]],
            "native_rank": 8, "all_classes_Hodge_on_smooth_base": True,
            "native_characters": rows,
            "explicit_cycle_count_spanning": 8,
            "additional_rational_algebraicity_receiver_rank": 8,
            "combined_projector_rank_with_inherited": 10179,
            "remaining_nonTate_projector_rank": 4528,
            "rank_equals_rational_Hodge_dimension_for_remaining": False,
            "universal_nonTate_algebraicity_claimed": False}


def marked_graph_audit(m):
    if type(m) is not int or m not in (1, 2):
        raise ValueError("only the inherited marked degree3/6 germs are included")
    a, b = s.symbols("a b", real=True)
    k = s.Rational(m, 2)
    columns = s.Matrix([[a, -b], [b, a], [k*(a+b), k*(a-b)],
                        [k*(-a+b), k*(a+b)]])
    assert columns[:2, :].det() == a*a+b*b
    rho = s.Matrix([[0, -1, 0, 0], [1, 0, 0, 0],
                    [0, 0, 0, -1], [0, 0, 1, 0]])
    assert rho*columns[:, 0] == columns[:, 1]
    return {"m": m, "degree": m*m+2, "k": str(k),
            "literal_source_cycle": "projector((f_s^+ x f_t^+)^*G_(phi-[m]) x D0)",
            "second_cycle": "rho_q^* of the first pushed cycle",
            "chosen_projected_graph_nonzero_proved": True,
            "chosen_pair_spanning_proved": True,
            "ABCD_columns_computed": False,
            "actual_a_b_values": None,
            "symbolic_ABCD_columns": [[str(e) for e in row] for row in columns.tolist()],
            "symbolic_minor": "a_m^2+b_m^2 > 0; a_m,b_m rational, not both zero",
            "remaining_input": "absolute graph-to-native marked residue comparison determining a_m,b_m",
            "column_inferred_from_degree_or_matching_period_ratio": False}


def receipt():
    return {"schema": "Theory298Geometry-v1", "baseline": BASELINE,
            "automatic_promotions": 0,
            "authority": "receiver-local written proof plus exact arithmetic; no formal verification",
            "plane_calibration": pham_calibration_audit(),
            "plane_lattice": plane_lattice_audit(), "descent": descent_audit(),
            "nonTate_native_correspondence": non_tate_receiver_audit(),
            "marked_graphs": [marked_graph_audit(m) for m in (1, 2)],
            "nonclaims": ["numeric marked graph ABCD columns", "universal Hodge conjecture",
                          "effectivity", "integral generation outside rank343 and inherited rank4",
                          "integral or Chow equality for the new rank8 correspondence",
                          "individual root-labelled cycle descent to the unlabelled base"]}


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), indent=2, sort_keys=True))
