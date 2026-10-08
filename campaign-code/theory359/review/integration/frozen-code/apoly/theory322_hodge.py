"""Literal split-quadric planes and a closed Kummer-K3 function-cycle.

The finite receiver never certifies regulator nonvanishing at a numeric
parameter. Analytic/source authority is explicitly separate.
"""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
from theory318_rdic import (add, encode, identity, matrix, multiply, rank,
                           rational, scale, subtract, transpose, zeros)


def columns(indices):
    return [[F(i == j) for j in indices] for i in range(6)]


POLAR = [[F((i+3) % 6 == j) for j in range(6)] for i in range(6)]
PLANE_A, PLANE_B = columns((0, 1, 2)), columns((3, 4, 5))


def fixture(mode="quadric"):
    if mode == "higher":
        return {"receiver": "resolved-Kummer-I2-function-cycle", "coefficient": "Q",
                "field": "Q(i,a) specialized to supplied rational a",
                "parameter": "3", "surface": "y^2=t*(x-1)*(x-t)*(x-a)*(a*x-t)",
                "resolution": "smooth projective Kummer resolution; retain exceptional conic",
                "nodal_function": "(u-i)/(u+i)", "exceptional_function": "(v-1)/(v+1)",
                "component_multiplicities": [1, 1],
                "requested_claim": "closed CH^2(X_a,1)_Q cycle only"}
    if mode != "quadric":
        raise ValueError("quadric or higher mode required")
    return {"receiver": "split-quadric-fourfold-primitive-plane", "coefficient": "Q",
            "field": "Q embedded in C", "quadric": "x0*x3+x1*x4+x2*x5=0",
            "polar_matrix": encode(POLAR), "plane_A": encode(PLANE_A), "plane_B": encode(PLANE_B),
            "family_parameter": ["1", "1"], "cycle_coefficients": ["1", "-1"],
            "divisor_span": "full Picard-product span Q*h^2", "normalization": "degree of a point is 1"}


def polynomial_add(a, b, multiplier=F(1)):
    out = [F(0)]*max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += multiplier*x
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def polynomial_multiply(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def receive_quadric(p):
    expected = fixture()
    if type(p) is not dict or set(p) != set(expected):
        raise ValueError("exact quadric literal fields required")
    for key in ("receiver", "coefficient", "field", "quadric", "divisor_span", "normalization"):
        if p[key] != expected[key]:
            raise ValueError("named quadric, field, rational divisor quotient and normalization required")
    polar, aplane, bplane = matrix(p["polar_matrix"], 6, 6), matrix(p["plane_A"], 6, 3), matrix(p["plane_B"], 6, 3)
    if polar != POLAR or aplane != PLANE_A or bplane != PLANE_B:
        raise ValueError("literal geometric quadric and the two marked planes required")
    for key in ("family_parameter", "cycle_coefficients"):
        if type(p[key]) is not list or len(p[key]) != 2:
            raise ValueError("literal rational pair required")
    s, t = map(rational, p["family_parameter"])
    c, d = map(rational, p["cycle_coefficients"])
    if s == t == 0:
        raise ValueError("nonzero projective family parameter required")
    f = [[F(0)]*3 for _ in range(6)]
    f[0][0], f[1][1], f[2][2], f[5][1], f[4][2] = F(1), s, s, t, -t
    assert rank(polar) == 6 and rank(aplane) == rank(bplane) == rank(f) == 3
    assert rank([a+b for a, b in zip(aplane, bplane)]) == 6
    for plane in (aplane, bplane, f):
        assert multiply(multiply(transpose(plane), polar), plane) == zeros(3, 3)
    # Universal coefficient check, not merely an isotropy test at supplied s,t.
    f_const, f_s, f_t = zeros(6, 3), zeros(6, 3), zeros(6, 3)
    f_const[0][0] = F(1)
    f_s[1][1] = f_s[2][2] = F(1)
    f_t[5][1], f_t[4][2] = F(1), F(-1)
    for x in (f_const, f_s, f_t):
        for y in (f_const, f_s, f_t):
            assert add(multiply(multiply(transpose(x), polar), y),
                       multiply(multiply(transpose(y), polar), x)) == zeros(3, 3)
    primitive = (c-d)/2
    proj = [[F(1, 2), F(-1, 2)], [F(-1, 2), F(1, 2)]]
    assert multiply(proj, proj) == proj
    return {"schema": "NativeSplitQuadricPlane-v1", "input": deepcopy(p),
            "quadric_smooth_polar_rank": 6, "plane_dimensions": [2, 2],
            "marked_planes_disjoint": True, "family_matrix": encode(f),
            "universal_isotropy_coefficients_checked": True,
            "family_rank_minors": [str(s*s), str(t*t)],
            "linear_section": "x1=x2=0; x0*x3=0; components B and C",
            "C_rationally_equivalent_to_A": "P_[s:t]=span(e0,s*e1+t*e5,s*e2-t*e4)",
            "Chow_relation": "h^2=A+B", "middle_intersection_matrix": [[1, 0], [0, 1]],
            "self_intersection_normal_Chern_c2": 1,
            "cell_dimensions": [0, 1, 2, 2, 3, 4], "H22_dimension": 2,
            "full_divisor_product_dimension": 1, "nondivisor_quotient_dimension": 1,
            "cycle_class_in_AB": [str(c), str(d)], "degree_against_h2": str(c+d),
            "primitive_projection_matrix": encode(proj),
            "primitive_projection_in_AB": [str(primitive), str(-primitive)],
            "primitive_eta_coefficient": str(primitive), "eta_square": 2,
            "cycle_square": str(c*c+d*d), "primitive_square": str(2*primitive*primitive),
            "outside_divisor_products": c != d,
            "integral_h2_eta_sublattice_index": 2,
            "CH3_n1_indecomposable_quotient_zero": "written explicit diagonal-correspondence theorem; rational coefficients",
            "native_octic_map_supplied": False, "Weil_receiver_supplied": False,
            "authority": "exact geometric algebra plus written Chow/cellular proof",
            "automatic_promotions": 0}


def receive_higher(p):
    expected = fixture("higher")
    if type(p) is not dict or set(p) != set(expected):
        raise ValueError("exact resolved higher-cycle fields required")
    for key in set(expected)-{"parameter", "component_multiplicities"}:
        if p[key] != expected[key]:
            raise ValueError("actual resolved surface, functions and bounded cycle claim required")
    a = rational(p["parameter"])
    if a in (F(-1), F(0), F(1)):
        raise ValueError("a outside {0,1,-1}; smooth elliptic and I2-fibre guard")
    ms = p["component_multiplicities"]
    if type(ms) is not list or len(ms) != 2 or any(type(m) is not int or abs(m)>10**6 for m in ms):
        raise ValueError("two bounded literal integer function multiplicities required")
    m, n = ms
    boundary = [m-n, -m+n]
    if boundary != [0, 0]:
        raise ValueError("uncancelled higher-cycle divisor at the two nodes")
    den, num, znum = [-a, F(0), F(1)], [F(-1), F(0), a], [F(0), a*a-1]
    left = polynomial_multiply(znum, znum)
    right = polynomial_multiply(polynomial_add(num, den, -a), polynomial_add([a*x for x in num], den, F(-1)))
    assert polynomial_add(left, right, F(-1)) == [0]
    # At u=+/- i: u^2=-1, so x=1, z=-u*(a-1), and v=i*u.
    assert (-a-1) != 0
    b_square = -(a-1)**2
    assert b_square != 0
    j = 256*(1-a+a*a)**3/(a*a*(1-a)**2)
    return {"schema": "NativeResolvedKummerHigherCycle-v1", "input": deepcopy(p),
            "normalization": {"x_numerator": encode(num), "z_numerator": encode(znum),
                              "common_denominator": encode(den), "y": "(x-1)*z", "t": "1"},
            "normalization_identity": "z^2=(x-a)*(a*x-1)",
            "normalization_polynomial_defect": ["0"],
            "exceptional_conic": "Y^2=b^2*Xi*(Xi-T), b=i*(a-1)",
            "b_squared": str(b_square), "exceptional_parameterization": "[Xi:Y:T]=[1:b*v:1-v^2]",
            "node_identifications": [{"node": "P_plus", "u": "i", "v": "-1"},
                                     {"node": "P_minus", "u": "-i", "v": "1"}],
            "nodal_component_divisor": [m, -m], "exceptional_component_divisor": [-n, n],
            "total_boundary": boundary, "loop_valuation_with_fixed_orientation": m,
            "closed_higher_cycle": True, "grading": "CH^2(X_a,1)_Q on the smooth projective Kummer K3",
            "elliptic_j_invariant": str(j), "rational_noninteger_j_excludes_CM": j.denominator != 1,
            "regulator_nonzero_at_supplied_parameter_certified": False,
            "regulator_indec_at_supplied_parameter_certified": False,
            "source_scoped_family_statement": "nonzero loop class gives a general-parameter indecomposable regulator modulo divisor-times-constant cycles, with Asakura's degeneration and NF=NS hypotheses",
            "numeric_generality_test_available": False,
            "native_octic_map_supplied": False, "ordinary_DB_zero_class_detected": False,
            "authority": "exact normalization/divisor closure; family regulator conclusion remains source-scoped",
            "automatic_promotions": 0}


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal packet required")
    receiver = packet.get("receiver")
    if receiver == fixture()["receiver"]:
        return receive_quadric(packet)
    if receiver == fixture("higher")["receiver"]:
        return receive_higher(packet)
    raise ValueError("named quadric or resolved-Kummer receiver required")


def certificate():
    root = Path(__file__).resolve().parents[1]
    cases = [fixture(), {**fixture(), "cycle_coefficients": ["1", "0"]},
             {**fixture(), "cycle_coefficients": ["1", "1"], "family_parameter": ["0", "1"]},
             fixture("higher"), {**fixture("higher"), "parameter": "-3/2"},
             {**fixture("higher"), "parameter": "2", "component_multiplicities": [-1, -1]}]
    paths = ["theory322-hodge.md", "apoly/theory322_hodge.py", "tests/test_theory322_hodge.py",
             "theory322-corpus.md", "theory322-corpus.json"]
    return {"schema": "Theory322Hodge-v1", "baseline": "389daa08aa5c30bf68e25a483e85b8fb6d722684",
            "cases": [receive_packet(p) for p in cases],
            "pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()} for p in paths],
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
