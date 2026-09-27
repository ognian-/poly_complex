"""Native q=3 charts, tame vector and actual admissible cubical-chain checks.

The Gersten/higher-Chow comparison is source-scoped, not proved by this code.
"""
from __future__ import annotations
from itertools import product
import json
from pathlib import Path
import sys
import sympy as sp

APOLY = str(Path(__file__).resolve().parent)
if APOLY not in sys.path:
    sys.path.insert(0, APOLY)
from theory290_hodge import king_stable, stable_words
from theory291_work2 import blowdown_coordinates, inherited_cell_audit


RAYS = {"D_x": (1, 0), "D_y": (0, 1), "D_z": (-1, -1),
        "E_x": (-1, 0), "E_y": (0, -1), "E_z": (1, 1)}


def native_charts():
    a, b = sp.symbols("a b", nonzero=True)
    rows = []
    trees = []
    rays = set()
    for word in stable_words(3):
        A = [a if w == 1 else 1 for w in word]
        B = [b if w == -1 else 1 for w in word]
        coords = blowdown_coordinates(A, B)
        u, v = [sp.cancel(z / coords[2]) for z in coords[:2]]
        exponents = [[int(z.as_powers_dict().get(t, 0)) for t in (a, b)] for z in (u, v)]
        assert abs(int(sp.Matrix(exponents).det())) == 1
        rays.update(tuple(exponents[i][j] for i in range(2)) for j in range(2))
        tree_A = tuple(0 if w == 1 else 1 for w in word)
        tree_B = tuple(0 if w == -1 else 1 for w in word)
        assert king_stable(tree_A, tree_B)
        trees.append(tree_A + tree_B)
        rows.append({"word": word, "A": list(map(str, A)), "B": list(map(str, B)),
                     "projective_coordinates": list(map(str, coords)),
                     "u": str(u), "v": str(v), "exponents": exponents})
    stable_supports = 0
    for support in product((0, 1), repeat=6):
        if king_stable(support[:3], support[3:]):
            stable_supports += 1
            assert any(all(not t or s for t, s in zip(tree, support)) for tree in trees)
    assert rays == set(RAYS.values())
    return {"charts": rows, "stable_supports_covered": stable_supports,
            "fan_rays": {k: list(v) for k, v in RAYS.items()},
            "actual_native_quotient_charts": True,
            "named_blowup_identification_authority": "written chart gluing"}


def monomial_corner_obstruction(first, second):
    if len(first) != 2 or len(second) != 2 or any(not isinstance(x, int) for x in (*first, *second)):
        raise ValueError("two integral torus-character exponent vectors required")
    if first == (0, 0) or second == (0, 0) or not any(first) or not any(second):
        raise ValueError("both cube characters must be nonconstant")
    bad = []
    for name, ray in RAYS.items():
        m, n = [sum(a * b for a, b in zip(char, ray)) for char in (first, second)]
        if m and n:
            bad.append({"curve": name, "orders": [m, n],
                        "corner": ["0" if m > 0 else "infinity", "0" if n > 0 else "infinity"],
                        "intersection_dimension": 1, "allowed_dimension": 0})
    assert bad
    return {"first": first, "second": second, "excess_faces": bad,
            "admissible": False,
            "scope": "all nonconstant integral monomial pairs, arbitrary nonzero scalar factors"}


def tame_vector():
    # The actual primitive parameter t on each retained edge, with its sign.
    rows = [
        ("E_z", "02", 1, (1, 1), "-t", "t"),
        ("D_y", "05", -1, (0, 1), "1/t", "1/t"),
        ("D_z", "13", 1, (-1, -1), "-t", "t"),
        ("E_y", "14", -1, (0, -1), "1/t", "1/t"),
        ("D_x", "24", 1, (1, 0), "t", "t"),
        ("E_x", "35", 1, (-1, 0), "t", "t"),
    ]
    t, e = sp.symbols("t e", nonzero=True)
    # Transverse native charts; e is the local equation of the named divisor.
    local = {"E_z": (t * e, e), "D_y": (1 / t, e), "D_z": (1 / e, t / e),
             "E_y": (t, 1 / e), "D_x": (e, 1 / t), "E_x": (1 / e, t)}
    output = []
    for curve, edge, sign, (m, n), tame, signed_edge in rows:
        u, v = local[curve]
        value = sp.cancel(sp.Integer(-1) ** (m * n) * u ** n / v ** m)
        assert value == sp.sympify(tame, locals={"t": t})
        correction = sp.cancel(value / sp.sympify(signed_edge, locals={"t": t}))
        assert correction == (-1 if curve in ("E_z", "D_z") else 1)
        output.append({"curve": curve, "edge": edge, "incidence": sign,
                       "valuations": [m, n], "tame": str(value),
                       "signed_edge_function": signed_edge, "constant_correction": str(correction)})
    # Picard basis H,E_x,E_y,E_z: D_z+E_z and -K differ by 2(H-E_z).
    divisor = sp.Matrix([1, -1, -1, 1])
    anticanonical = sp.Matrix([3, -1, -1, -1])
    assert anticanonical - divisor == 2 * sp.Matrix([1, 0, 0, -1])
    return {"rows": output, "correction_divisor": "D_z+E_z",
            "picard_vector": list(divisor),
            "anticanonical_equivalent_after_tensor_minus_one": True,
            "exact_order_over_C": 2,
            "upper_bound_authority": "pinned smooth-complex Gersten/higher-Chow comparison plus written residue proof",
            "lower_bound_authority": "Theory291 native generic-line detector",
            "explicit_filler_for_2Z_constructed": False}


def auxiliary_surface_chain(c=1, d=-1):
    c, d = sp.sympify(c), sp.sympify(d)
    if not c.is_number or not d.is_number or c.has(sp.Float) or d.has(sp.Float) or not c or not d or c == d:
        raise ValueError("distinct nonzero exact scalar parameters required")
    u, v, w, z, a, b = sp.symbols("u v w z a b")
    g = (u + v + c) / (u + v + d)
    assert sp.cancel(g.subs(u, 0) - (v + c) / (v + d)) == 0
    # Native chart at E_z: u=b, v=a*b; the exceptional face is constant c/d.
    assert sp.cancel(g.subs({u: b, v: a * b}, simultaneous=True).subs(b, 0) - c / d) == 0
    # Near the only extra basepoint P=[1:-1:0], g=(w+c*z)/(w+d*z).
    # Blow-up chart w=a*z reveals the entire degenerate face P x square.
    assert sp.cancel(((w + c * z) / (w + d * z)).subs(w, a * z) - (a + c) / (a + d)) == 0
    for parameter in (c, d):
        assert sp.cancel((u + v + parameter).subs(v, -u - parameter)) == 0
    faces = {
        "first_zero": ["Gamma_Dx((v+c)/(v+d))", "E_z x [c/d]"],
        "first_infinity": ["P x square (degenerate, multiplicity one)"],
        "second_zero": ["Gamma_Lc(u)"],
        "second_infinity": ["Gamma_Ld(u)"],
        "double_faces": "finite points only; no common zero/pole divisor of u and g",
    }
    return {"parameters": [str(c), str(d)], "g": str(g), "faces": faces,
            "normalized_boundary": "Gamma_Dx((v+c)/(v+d)) + E_z x [c/d] - Gamma_Lc(u) + Gamma_Ld(u)",
            "admissible": True, "original_hexagon_filler": False,
            "residual_supports": ["L_c: x+y+c*z=0", "L_d: x+y+d*z=0", "E_z constant cycle"]}


def multiplication_chain():
    L, M, T, U, t, l = sp.symbols("L M T U t l")
    numerator = (T * M - U * L) ** 2
    denominator = (T * M ** 2 - U * L ** 2) * (T - U)
    assert numerator.subs(T, 0) == denominator.subs(T, 0)
    assert numerator.subs(U, 0) == denominator.subs(U, 0)
    affine = sp.cancel(numerator.subs({L: l, M: 1, T: t, U: 1}) /
                       denominator.subs({L: l, M: 1, T: t, U: 1}))
    assert affine == sp.cancel((t - l) ** 2 / ((t - l ** 2) * (t - 1)))
    return {"graph": "(lambda,t) -> (i_e(lambda),t,(t-lambda)^2/((t-lambda^2)*(t-1)))",
            "homogeneous_numerator": str(numerator), "homogeneous_denominator": str(denominator),
            "faces": {"first_zero": "2*P_lambda=0 x square (degenerate)",
                      "first_infinity": "2*P_lambda=infinity x square (degenerate)",
                      "second_zero": "2*Gamma_lambda",
                      "second_infinity": "Gamma_lambda^2; t=1 component deleted",
                      "double_faces": "only endpoint base points"},
            "normalized_boundary": "Gamma_lambda^2 - 2*Gamma_lambda",
            "signed_six_edge_sum_boundary": "Z_squared_characters - 2*Z",
            "admissible": True, "filler_for_2Z": False}


def evidence():
    # Reconstruct orientation only because it is a required input to the new residue comparison.
    actual = inherited_cell_audit()
    assert [r["incidence"] for r in actual["edge_rows"]] == [1, -1, 1, -1, 1, 1]
    checks = 0
    vectors = [v for v in product(range(-2, 3), repeat=2) if any(v)]
    for first in vectors:
        for second in vectors:
            monomial_corner_obstruction(first, second)
            checks += 1
    return {"schema": "Theory292NativeWork2TorsionAndChains-v1", "automatic_promotions": 0,
            "native_charts": native_charts(), "tame_vector": tame_vector(),
            "monomial_pair_checks": checks, "standard_torus_graph": monomial_corner_obstruction((1, 0), (0, 1)),
            "all_character_exponent_bound_authority": "written three-unoriented-ray argument, not finite enumeration",
            "auxiliary_surface_chain": auxiliary_surface_chain(),
            "edge_multiplication_chain": multiplication_chain(),
            "source": {"arxiv": "2211.16109v4", "section": "Preliminaries, Higher Chow cycles of type (2,1), proposition gerstenprop and intersectionproduct",
                       "source_sha256": "e963af4c761611b53c1c1f0cc1c78d544eef83bb9b0ef17b022f1b6424a8ab0b",
                       "coefficient_scope": "smooth variety over C; native M3 is smooth projective by its six charts",
                       "mirror_read_only": True},
            "exact_order": 2, "explicit_2Z_filler": False,
            "global_Work2_or_157_seam_resolution": False}


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2, default=int))
