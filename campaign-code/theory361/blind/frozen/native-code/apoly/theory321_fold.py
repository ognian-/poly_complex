"""Exact companions for an actual smooth type-filtered disk correction cube.

The smooth edge-tube form is constructed in the written proof.  This module
checks its rational support geometry, holomorphic vertex interpolants, the
full gauge and gauge-composition identities, and a bounded set of explicit
shuffle/AW comparison homotopies.  It does not numerically integrate the
bump function, identify wedge with AW cup, or supply a mixed Hodge complex.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

from theory318_rdic import rational
from theory319_geometry import POINTS, disk, triple_product, boundary
from theory320_fold import circle, disk_data, SUBSETS, EDGES, VERTICES

SCHEMA = "Theory321SmoothFilteredCubeInput-v1"
RECEIVER = "actual-disk-product-smooth-type-filtered-cube"
ROOT = Path(__file__).resolve().parents[1]
ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))


def zadd(a, b):
    return a[0]+b[0], a[1]+b[1]


def zneg(a):
    return -a[0], -a[1]


def zmul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def zdiv(a, b):
    n = b[0]**2+b[1]**2
    if not n:
        raise ZeroDivisionError("distinct interpolation vertices required")
    return (a[0]*b[0]+a[1]*b[1])/n, (a[1]*b[0]-a[0]*b[1])/n


def padd(a, b):
    return [zadd(a[i] if i < len(a) else ZERO,
                 b[i] if i < len(b) else ZERO) for i in range(max(len(a), len(b)))]


def pmul(a, b):
    out = [ZERO]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] = zadd(out[i+j], zmul(x, y))
    return out


def peval(p, z):
    out = ZERO
    for a in reversed(p):
        out = zadd(zmul(out, z), a)
    return out


def interpolate(values):
    """Degree <=4 polynomial over Q(i) at the five actual complex vertices."""
    if len(values) != 5:
        raise ValueError("five actual vertex values required")
    out = [ZERO]*5
    for j, value in enumerate(values):
        p, denominator = [ONE], ONE
        for k in range(5):
            if j != k:
                p = pmul(p, [zneg(POINTS[k]), ONE])
                denominator = zmul(denominator, zadd(POINTS[j], zneg(POINTS[k])))
        out = padd(out, [zmul(x, zdiv((value, Q(0)), denominator)) for x in p])
    if [peval(out, z) for z in POINTS] != [(x, Q(0)) for x in values]:
        raise AssertionError("holomorphic interpolation does not hit actual vertices")
    return out


def clean(v):
    return {k: x for k, x in v.items() if x}


def add(*vectors):
    out = defaultdict(Q)
    for v in vectors:
        for k, x in v.items():
            out[k] += x
    return clean(out)


def scale(v, a):
    return clean({k: a*x for k, x in v.items()})


def point_segment_distance_squared(p, a, b):
    v = tuple(b[i]-a[i] for i in range(2))
    u = tuple(p[i]-a[i] for i in range(2))
    t = sum(u[i]*v[i] for i in range(2))/sum(x*x for x in v)
    t = min(Q(1), max(Q(0), t))
    return sum((u[i]-t*v[i])**2 for i in range(2))


@lru_cache(maxsize=1)
def support_geometry():
    basis = [sorted({tuple(s[j] for j in ix) for s in disk()
                     for ix in combinations(range(3), degree+1)}) for degree in range(3)]
    midpoint = (Q(-1, 2), Q(0))
    epsilon = Q(1, 100)
    radius_squared = 2*5*epsilon**2
    distances = {edge: point_segment_distance_squared(midpoint, POINTS[edge[0]], POINTS[edge[1]])
                 for edge in basis[1] if edge != (1, 2)}
    assert min(distances.values()) > radius_squared
    assert Q(3)*epsilon < Q(2, 3)  # support tube is disjoint from off-face F
    assert radius_squared < Q(1, 4)  # the divisor point is not in the tube
    old = {edge: Q(edge == (1, 2)) for edge in basis[1]}
    top = {t: sum((-1)**j*old[t[:j]+t[j+1:]] for j in range(3)) for t in basis[2]}
    assert top == {t: Q(t == (1, 2, 4)) for t in basis[2]}
    return {"epsilon": str(epsilon), "support_disk_radius_squared": str(radius_squared),
            "other_edge_distance_squared": [{"edge": list(e), "distance_squared": str(d)}
                                             for e, d in sorted(distances.items())],
            "edge_count": len(basis[1]), "triangle_count": len(basis[2]),
            "only_edge_12_meets_support": True, "off_face_neighborhood_disjoint": True,
            "divisor_point_outside_tube": True,
            "relative_scope": "pullback-zero on actual real costar; not support in C minus {0}",
            "triangle_integrals_by_Stokes": [str(top[t]) for t in basis[2]],
            "triangle_order": [list(t) for t in basis[2]]}


# A universal tensor of three one-coordinate differential modules.  This is
# not a replacement for the geometry: its letters are the displayed actual
# eta, T, holomorphic phi and dphi in each factor.
DEG = {"e": 1, "T": 2, "a": 0, "b": 0, "qa": 1, "qb": 1}
FIL = {"e": 1, "T": 1, "a": 0, "b": 0, "qa": 1, "qb": 1}
D = {"e": "T", "a": "qa", "b": "qb"}


def tensor(factors):
    out = {}
    for choice in product(*(tuple(v.items()) for v in factors)):
        out[tuple(k for k, _ in choice)] = choice[0][1]*choice[1][1]*choice[2][1]
    return clean(out)


def differential(v):
    out = defaultdict(Q)
    for word, coefficient in v.items():
        for i, letter in enumerate(word):
            if letter in D:
                target = word[:i]+(D[letter],)+word[i+1:]
                out[target] += coefficient*(-1)**sum(DEG[x] for x in word[:i])
    return clean(out)


def phi(gauge):
    return {} if gauge == 0 else {"a" if gauge == 1 else "b": Q(1)}


def eta(gauge):
    return {"e": Q(1)} if gauge == 0 else {"e": Q(1), "qa" if gauge == 1 else "qb": Q(-1)}


def cube(S, gauge):
    return tensor([eta(gauge) if i in S else {"T": Q(1)} for i in range(3)])


def gauge_homotopy(S, source, target):
    terms = []
    for i in S:
        factors = [add(phi(source), scale(phi(target), -1)) if j == i else
                   eta(target if j < i else source) if j in S else {"T": Q(1)}
                   for j in range(3)]
        terms.append(scale(tensor(factors), (-1)**sum(j < i for j in S)))
    return add(*terms)


def gauge_two_homotopy(S):
    """C for H02-H01-H12 = dC-Cd, with h12 earlier than h01."""
    terms = []
    for i, j in combinations(S, 2):
        factors = []
        for k in range(3):
            if k == i:
                factors.append(add(phi(1), scale(phi(2), -1)))
            elif k == j:
                factors.append(scale(phi(1), -1))
            elif k in S:
                factors.append(eta(2 if k < i else 1 if k < j else 0))
            else:
                factors.append({"T": Q(1)})
        sign = (-1)**(sum(k < i for k in S)+sum(k < j for k in S))
        terms.append(scale(tensor(factors), sign))
    return add(*terms)


def lower_cube(S, factory):
    return add(*(scale(factory(tuple(j for j in S if j != i)), (-1)**position)
                 for position, i in enumerate(S)))


@lru_cache(maxsize=1)
def universal_checks():
    receipts = []
    for S in SUBSETS:
        for g in range(3):
            assert differential(cube(S, g)) == lower_cube(S, lambda T: cube(T, g))
            assert all(sum(FIL[x] for x in word) == 3 for word in cube(S, g))
        for a, b in ((0, 1), (1, 2), (0, 2)):
            B = gauge_homotopy(S, a, b)
            assert add(cube(S, b), scale(cube(S, a), -1)) == add(
                differential(B), lower_cube(S, lambda T: gauge_homotopy(T, a, b)))
            assert all(sum(FIL[x] for x in word) == 2 for word in B)
        C = gauge_two_homotopy(S)
        lhs = add(gauge_homotopy(S, 0, 2), scale(gauge_homotopy(S, 0, 1), -1),
                  scale(gauge_homotopy(S, 1, 2), -1))
        rhs = add(differential(C), scale(lower_cube(S, gauge_two_homotopy), -1))
        assert lhs == rhs
        assert all(sum(FIL[x] for x in word) == 1 for word in C)
        receipts.append({"eta_axes": list(S), "form_degree": 6-len(S),
                         "endpoint_F": 3, "gauge_homotopy_F": 2,
                         "two_homotopy_F": 1, "two_homotopy_terms": len(C)})
    # S=(0,1,2) gives a genuine nonzero two-homotopy and detects wrong sign.
    S = (0, 1, 2)
    C = gauge_two_homotopy(S)
    wrong = add(differential(C), lower_cube(S, gauge_two_homotopy))
    right = add(differential(C), scale(lower_cube(S, gauge_two_homotopy), -1))
    assert C and wrong != right
    return {"cube_checks": 24, "one_homotopy_checks": 24, "two_homotopy_checks": 8,
            "equations": receipts, "wrong_two_homotopy_sign_rejected": True,
            "endpoint_forms_in_F3": True, "real_parameter_homotopy_preserves_F3": False,
            "holomorphic_parameter_total_F3_concordance": True,
            "holomorphic_parameter_dt_F": 1, "real_parameter_dt_F": 0}


def aw(simplex):
    """Normalized iterated AW to the ACTUAL ordered disk product cells."""
    degree = len(simplex)-1
    out = defaultdict(int)
    for ds in product(range(3), repeat=3):
        if sum(ds) != degree:
            continue
        offset, cell = 0, []
        for axis, d in enumerate(ds):
            projected = tuple(v[axis] for v in simplex[offset:offset+d+1])
            offset += d
            if len(set(projected)) != len(projected):
                break
            cell.append(projected)
        else:
            out[tuple(cell)] += 1
    return clean(out)


def shuffle(v):
    out = defaultdict(int)
    for cell, coefficient in v.items():
        for simplex, c in triple_product(*[{factor: 1} for factor in cell]).items():
            out[simplex] += coefficient*c
    return clean(out)


def aw_chain(v):
    out = defaultdict(int)
    for simplex, coefficient in v.items():
        for cell, c in aw(simplex).items():
            out[cell] += coefficient*c
    return clean(out)


def tensor_boundary(v):
    out = defaultdict(int)
    for cell, coefficient in v.items():
        for axis, factor in enumerate(cell):
            if len(factor) == 1:
                continue
            prefix = sum(len(f)-1 for f in cell[:axis])
            for j in range(len(factor)):
                target = cell[:axis]+(factor[:j]+factor[j+1:],)+cell[axis+1:]
                out[target] += coefficient*(-1)**(prefix+j)
    return clean(out)


@lru_cache(maxsize=None)
def carrier_homotopy(simplex):
    defect = add({simplex: 1}, scale(shuffle(aw(simplex)), -1))
    for face, coefficient in boundary({simplex: 1}).items():
        defect = add(defect, scale(carrier_homotopy(face), -coefficient))
    apex = tuple(min(v[a] for v in simplex) for a in range(3))
    return {(apex,)+face: c for face, c in defect.items() if apex not in face}


def apply_carrier(v):
    return add(*(scale(carrier_homotopy(s), c) for s, c in v.items()))


def wedge_AW_hostile():
    simplex = ((0, 0, 0), (1, 0, 0), (1, 1, 0))
    a, b, c = simplex
    delta = lambda u, v, axis: zadd(POINTS[v[axis]], zneg(POINTS[u[axis]]))
    wedge = zmul((Q(1, 2), Q(0)), zadd(zmul(delta(a, b, 0), delta(a, c, 1)),
                                        zneg(zmul(delta(a, c, 0), delta(a, b, 1)))))
    cup = zmul(delta(a, b, 0), delta(b, c, 1))
    assert wedge == (Q(2), Q(0)) and cup == (Q(4), Q(0))
    return {"forms": ["dz0", "dz1"], "actual_simplex": [list(v) for v in simplex],
            "integrated_wedge": "2", "AW_product_of_integrals": "4"}


@lru_cache(maxsize=1)
def comparison_checks():
    # Every basis cell of the whole disk tensor complex, including all
    # orientations through each chain coefficient: 19^3=6859 cells.
    basis = sorted({tuple(s[j] for j in ix) for s in disk()
                    for degree in range(3) for ix in combinations(range(3), degree+1)})
    for cell in product(basis, repeat=3):
        v = {cell: 1}
        sv = shuffle(v)
        assert aw_chain(sv) == v
        assert boundary(sv) == shuffle(tensor_boundary(v))
    # K and AW chain identities on every face of two actual product cells:
    # the off-face cell (containing the removed simplex) and Thom cell.
    chosen = ((0, 1, 3), (1, 2, 4))
    simplices = set()
    for factor in chosen:
        for s in shuffle({(factor, factor, factor): 1}):
            for degree in range(len(s)):
                simplices.update(tuple(s[j] for j in ix)
                                 for ix in combinations(range(len(s)), degree+1))
    for s in sorted(simplices, key=lambda t: (len(t), t)):
        assert aw_chain(boundary({s: 1})) == tensor_boundary(aw(s))
        defect = add({s: 1}, scale(shuffle(aw(s)), -1))
        assert add(boundary(carrier_homotopy(s)), apply_carrier(boundary({s: 1}))) == defect
        for target in carrier_homotopy(s):
            assert all(set(v[a] for v in target) <= set(v[a] for v in s) for a in range(3))
    diagonal = ((0, 0, 0), (1, 1, 0))
    assert add({diagonal: 1}, scale(shuffle(aw(diagonal)), -1))
    assert carrier_homotopy(diagonal)
    return {"all_disk_tensor_cells_checked": len(basis)**3,
            "factor_cell_count": len(basis), "AW_S_identity": True,
            "shuffle_chain_identity": True, "AW_and_carrier_simplex_checks": len(simplices),
            "tested_product_cells": [[list(f)]*3 for f in chosen],
            "explicit_K_identity": "boundary K + K boundary = id - S AW",
            "carrier_preserved": True, "diagonal_strict_equality_hostile": True,
            "wedge_AW_hostile": wedge_AW_hostile(),
            "all_simplex_K_checks_claimed": False,
            "integration_comparison": "J_S - AW*I_tensor_S = delta(K*J_S) + K*(delta J_S)",
            "strict_multiplicative_integration": False,
            "smooth_bump_integrals_numerically_evaluated": False}


def gauge_receipt(vertex_weights, edge_weights):
    out = []
    for a, w in zip(vertex_weights, edge_weights):
        model = circle(a, w)
        data = disk_data(model)
        p = interpolate(data["f"])
        edge_integrals = []
        for edge, old, new in zip(data["basis"][1], data["old"], data["new"]):
            exact_integral = zadd(peval(p, POINTS[edge[1]]), zneg(peval(p, POINTS[edge[0]])))
            assert exact_integral == (old-new, Q(0))
            edge_integrals.append(str(new))
        for j, (u, v) in enumerate(EDGES):
            assert (Q((u, v) == (1, 2))-Q((v, u) == (1, 2))
                    -data["f"][v]+data["f"][u]) == model["i"][1][j]
        out.append({"vertex_potentials": [str(x) for x in data["f"]],
                    "holomorphic_coefficients_Qi": [[str(x), str(y)] for x, y in p],
                    "disk_edge_order": [list(e) for e in data["basis"][1]],
                    "corrected_disk_edge_integrals": edge_integrals,
                    "weighted_link_edge_integrals": [str(x) for x in model["i"][1]],
                    "link_period": "1", "degree_bound": 4,
                    "phi_at_origin": [str(x) for x in peval(p, ZERO)],
                    "holomorphic_not_piecewise_affine": True})
    return out


def fixture():
    return {"schema": SCHEMA, "receiver": RECEIVER, "coefficient": "C",
            "vertex_weights": [["1"]*4 for _ in range(3)],
            "edge_weights": [["1", "2", "3", "4"], ["2", "3", "4", "5"], ["1", "1", "2", "2"]],
            "second_vertex_weights": [["1", "2", "3", "4"] for _ in range(3)],
            "second_edge_weights": [["2", "2", "2", "2"] for _ in range(3)]}


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != set(fixture()):
        raise ValueError("exact smooth filtered correction receiver fields required")
    for key in ("schema", "receiver", "coefficient"):
        if type(packet[key]) is not str or packet[key] != fixture()[key]:
            raise ValueError("named actual complex-coefficient receiver required")
    weights = {}
    for key in ("vertex_weights", "edge_weights", "second_vertex_weights", "second_edge_weights"):
        value = packet[key]
        if type(value) is not list or len(value) != 3 or any(type(row) is not list or len(row) != 4 for row in value):
            raise ValueError("three addressed sets of four positive rational weights required")
        weights[key] = tuple(tuple(rational(x) for x in row) for row in value)
        if any(x <= 0 for row in weights[key] for x in row):
            raise ValueError("positive metric weights required")
    return {"schema": "Theory321ActualSmoothFilteredCorrectionCube-v1", "input": deepcopy(packet),
            "output_kind": "SmoothTypeFilteredCorrectionCubeWithPeriodComparison",
            "support": deepcopy(support_geometry()),
            "first_gauge": gauge_receipt(weights["vertex_weights"], weights["edge_weights"]),
            "second_gauge": gauge_receipt(weights["second_vertex_weights"], weights["second_edge_weights"]),
            "universal": deepcopy(universal_checks()), "comparison": deepcopy(comparison_checks()),
            "mixed_disk_link_periods": ["1"]*8, "nonproduct_boundary_fluxes": ["1"]*3,
            "link_coordinate_period_pairing": [[int(S == T) for T in SUBSETS] for S in SUBSETS],
            "period_authority": "written Stokes/Fubini plus exact edge interpolation and incidence checks",
            "real_boundary_filtered_pair": True, "rational_mixed_Hodge_or_Deligne_comparison": False,
            "rational_periods_imply_rational_form_model": False,
            "smooth_form_equals_supported_divisor_current": False,
            "geometric_chain_K_preserves_F_claimed": False,
            "arbitrary_simplicial_metric_supplied": False,
            "continuous_form_harmonicity_claimed": False,
            "carrier_K_preserves_nonproduct_support_claimed": False,
            "all_gauged_corrections_costar_relative": False,
            "gauge_homotopies_costar_relative": False,
            "automatic_promotions": 0}


def evidence():
    out = receive_packet(fixture())
    paths = ["theory321-fold.md", "apoly/theory321_fold.py", "tests/test_theory321_fold.py",
             "theory321-blind-geometry.md", "theory320-fold.md", "theory320-transfer.md",
             "apoly/theory320_fold.py", "theory319-geometry.md", "apoly/theory319_geometry.py"]
    out["evidence_pins"] = [{"path": path, "sha256": sha256((ROOT/path).read_bytes()).hexdigest()} for path in paths]
    out["baseline_commit"] = "fcf101acfacfe528f40b330af5794ca3fd3308a5"
    out["source_intake"] = "no new external source; direct reconstruction in pinned actual geometry"
    return out


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
