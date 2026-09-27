"""Exact FREE graph-chain checks for the explicit native integral 2Z filler.

No equality of divisor functions is substituted for equality of graph cycles.
Geometric closure/admissibility authority is the written companion.
"""
from __future__ import annotations

from collections import defaultdict
import json
import sympy as sp

t = sp.Symbol("t")


def graph(curve, function, coefficient=1):
    function = sp.cancel(sp.sympify(function))
    if function == 0 or function.has(sp.zoo, sp.nan, sp.Float):
        raise ValueError("nonzero exact rational function required")
    return {} if function == 1 else {(curve, str(function)): coefficient}


def add(*chains):
    result = defaultdict(int)
    for chain in chains:
        for key, coefficient in chain.items():
            result[key] += coefficient
    return {key: coefficient for key, coefficient in result.items() if coefficient}


def scale(coefficient, chain):
    return {key: coefficient * value for key, value in chain.items() if coefficient * value}


def multiplication_boundary(curve, f, g):
    f, g = sp.cancel(f), sp.cancel(g)
    if f in (0, 1) or g in (0, 1):
        raise ValueError("this nonempty graph recipe requires f,g nonzero and not identically one")
    return add(graph(curve, f * g), graph(curve, f, -1), graph(curve, g, -1))


def inverse_boundary(curve, q):
    return multiplication_boundary(curve, q, 1 / q)


def vertical_face_multiplicities(m, n):
    if type(m) is not int or type(n) is not int:
        raise ValueError("integral divisor orders required")
    pos = max(m, 0) + max(n, 0)
    neg = max(-m, 0) + max(-n, 0)
    return {"first_zero": pos, "first_infinity": neg,
            "second_zero": 0, "second_infinity": min(pos, neg)}


def multiplication_polynomial_audit():
    F0, F1, G0, G1, T, U = sp.symbols("F0 F1 G0 G1 T U")
    N = (T * F0 - U * F1) * (T * G0 - U * G1)
    D = (T * F0 * G0 - U * F1 * G1) * (T - U)
    assert sp.expand((N - D).subs(T, 0)) == 0
    assert sp.expand((N - D).subs(U, 0)) == 0
    assert sp.expand(N - D - T * U * (F0 - F1) * (G0 - G1)) == 0
    # Opposite zero/pole orders create a vertical second-infinity component.
    samples = []
    p = sp.Symbol("p")
    for m in range(-3, 4):
        for n in range(-3, 4):
            substitutions = {F0: p ** max(-m, 0), F1: 2 * p ** max(m, 0),
                             G0: p ** max(-n, 0), G1: 3 * p ** max(n, 0)}
            for polynomial, face in [(N.subs(T, 0), "first_zero"),
                                     (N.subs(U, 0), "first_infinity"),
                                     (D, "second_infinity")]:
                poly = sp.Poly(sp.expand(polynomial.subs(substitutions)), p)
                actual = min(monomial[0] for monomial, _ in poly.terms())
                assert actual == vertical_face_multiplicities(m, n)[face]
            samples.append([m, n])
    return {"local_order_pairs_checked": len(samples),
            "opposite_zero_pole_vertical_faces_retained": True,
            "all_order_face_authority": "written local primitive DVR argument"}


def rational_orders(function):
    numerator, denominator = sp.fraction(sp.cancel(function))
    numerator, denominator = sp.Poly(numerator, t), sp.Poly(denominator, t)
    result = defaultdict(int)
    for polynomial, sign in ((numerator, 1), (denominator, -1)):
        roots = sp.roots(polynomial.as_expr(), t)
        if sum(roots.values()) != polynomial.degree():
            raise ValueError("this explicit recipe expects all finite divisor roots")
        for root, order in roots.items():
            result[str(root)] += sign * int(order)
    result["infinity"] += denominator.degree() - numerator.degree()
    result = {point: order for point, order in result.items() if order}
    assert sum(result.values()) == 0
    return result


def complete_curve_face_receipt():
    """Every actual correction occurrence, including pre-normalized vertical faces."""
    pairs = {"D_x": (t / (1 + t), 1 / (1 + t)),
             "D_y": (1 / (1 + t), t / (1 + t)),
             "D_z": (t / (1 + t), 1 / (1 + t))}
    recipes = []
    for curve, (a, b) in pairs.items():
        recipes += [(f"Q_{curve}_positive", curve, 2, a, 1 / b),
                    (f"Q_{curve}_negative", curve, -2, b, 1 / b)]
    r1, r2, r3 = t, -1 / (1 + t), -(1 + t) / t
    recipes += [("V_first", "W", -2, r1, r2),
                ("V_second", "W", -2, r1 * r2, r3),
                ("J_Dy", "D_y", 2, t, 1 / t),
                ("J_Ey", "E_y", 2, t, 1 / t)]
    recipes += [(f"constant_{line}", line, 1, sp.Integer(-1), sp.Integer(-1))
                for line in ("L_xy", "L_yz", "L_zx")]
    out = []
    for name, curve, coefficient, f, g in recipes:
        f_orders, g_orders = rational_orders(f), rational_orders(g)
        vertical = [{"point_parameter_t": point,
                     "orders": [f_orders.get(point, 0), g_orders.get(point, 0)],
                     "multiplicities_before_chain_coefficient":
                     vertical_face_multiplicities(f_orders.get(point, 0), g_orders.get(point, 0))}
                    for point in sorted(set(f_orders) | set(g_orders))]
        out.append({"name": name, "curve": curve, "coefficient_in_filler": coefficient,
                    "f": str(sp.cancel(f)), "g": str(sp.cancel(g)),
                    "horizontal_second_zero": [str(sp.cancel(f)), str(sp.cancel(g))],
                    "horizontal_second_infinity": str(sp.cancel(f * g)),
                    "value_one_graphs_are_excluded": True,
                    "vertical_degenerate_faces": vertical})
    assert len(out) == 13
    return out


def filler_boundaries():
    strict_pairs = {"D_x": (t / (1 + t), 1 / (1 + t)),
                    "D_y": (1 / (1 + t), t / (1 + t)),
                    "D_z": (t / (1 + t), 1 / (1 + t))}
    line_names = ("L_xy", "L_yz", "L_zx")
    constants = add(*(graph(line, -1) for line in line_names))
    r1, r2, r3 = t, -1 / (t + 1), -(t + 1) / t
    assert sp.cancel(r1 * r2 * r3) == 1
    W_terms = add(*(graph("W", r, -1) for r in (r1, r2, r3)))
    A = add(graph("E_z", t), graph("E_x", t), graph("E_y", 1 / t),
            *(add(graph(curve, a), graph(curve, b, -1))
              for curve, (a, b) in strict_pairs.items()), constants, W_terms)
    Q = add(*(add(multiplication_boundary(curve, a, 1 / b),
                  scale(-1, inverse_boundary(curve, b)))
              for curve, (a, b) in strict_pairs.items()))
    V = add(multiplication_boundary("W", r1, r2),
            multiplication_boundary("W", r1 * r2, r3))
    assert V == W_terms
    J = add(inverse_boundary("D_y", t), inverse_boundary("E_y", t))
    Z = add(graph("E_z", t), graph("D_y", t, -1), graph("D_z", t),
            graph("E_y", t, -1), graph("D_x", t), graph("E_x", t))
    B = add(A, Q, scale(-1, V), J)
    assert B == add(Z, constants)
    constant_fillers = add(*(multiplication_boundary(line, -1, -1) for line in line_names))
    F = add(scale(2, B), constant_fillers)
    assert F == scale(2, Z)
    assert add(F, scale(-2, Z)) == {}
    # Hostiles: constants and inverse comparisons cannot be discarded.
    assert add(scale(2, B), scale(-2, Z)) == scale(2, constants)
    assert add(A, Q, scale(-1, V)) != add(Z, constants)
    assert add(A, Q, V, J) != add(Z, constants)
    return {"A": A, "Q": Q, "V": V, "J": J, "B": B, "Z": Z,
            "constants": constants, "filler": F}


def evidence():
    chains = filler_boundaries()
    return {"schema": "Theory293ExplicitIntegralNativeHexagonFiller-v1",
            "automatic_promotions": 0,
            "baseline": "1b1ef28e29de58fc6d965c86274361dd31107352",
            "boundary_convention": "face_1^0-face_1^infinity-face_2^0+face_2^infinity",
            "dominating_graphs": ["((x+y)/(x+y+z),x/y)",
                                  "((y+z)/(x+y+z),y/z)",
                                  "((z+x)/(x+y+z),z/x)"],
            "literal_graph_chain_equality": True,
            "divisor_function_quotient_used_in_check": False,
            "geometric_admissibility_authority": "written closure, complete faces and dimension proof",
            "multiplication_faces": multiplication_polynomial_audit(),
            "all_thirteen_curve_correction_face_tables": complete_curve_face_receipt(),
            "formula": "F_2Z=2*(A+Q-V+J)+sum_L C_L(-1,-1)",
            "boundary": [{"curve": curve, "function": function, "coefficient": value}
                         for (curve, function), value in sorted(chains["filler"].items())],
            "named_surface_chain_occurrences": 16,
            "explicit_integral_2Z_filler": True,
            "constant_and_inverse_and_W_sign_hostiles_rejected": True,
            "original_primitive_Z_filled": False,
            "higher_q_or_all_157_native_seams_resolved": False}


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
