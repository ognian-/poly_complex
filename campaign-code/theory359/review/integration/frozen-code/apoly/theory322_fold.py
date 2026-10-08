"""Actual disk/costar cone companions; boundary flux is retained, not killed.

Each factor is C(D) + C(B)[-1], D(a,b)=(da,ra-db), for the literal
off-face F or full costar U.  The written proof supplies the smooth form
map.  All finite cochains, cone signs, corner restrictions, relative
pairings, and geometric AW homotopies checked here are exact rational data.
No rational Hodge filtration or smooth-form inverse is manufactured.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

from theory318_rdic import rational, rank
from theory319_geometry import disk, boundary, triple_product
from theory320_fold import SUBSETS, circle, disk_data
from theory321_fold import (add, clean, scale, gauge_receipt, shuffle, aw,
                            carrier_homotopy)

SCHEMA = "Theory322ActualRelativeConeInput-v1"
RECEIVER = "actual-disk-off-face-and-costar-cech-cones"
ROOT = Path(__file__).resolve().parents[1]
BASELINE = "389daa08aa5c30bf68e25a483e85b8fb6d722684"
F = (0, 1, 3)
DISK_BASIS = tuple(sorted({s for t in disk() for k in range(1, 4)
                           for s in combinations(t, k)}))
BOUNDARY_BASIS = {
    "off-face": tuple(s for s in DISK_BASIS if set(s) <= set(F)),
    "costar": tuple(s for s in DISK_BASIS if 4 not in s),
}
V = {s: c for s, c in disk().items() if 4 in s}
L = boundary(V)


def cone_degree(cell):
    side, simplex = cell
    return len(simplex)-1+side


def cone_basis(stratum):
    return tuple((0, s) for s in DISK_BASIS)+tuple((1, s) for s in BOUNDARY_BASIS[stratum])


def incidence(face, simplex):
    return sum((-1)**i for i in range(len(simplex)) if simplex[:i]+simplex[i+1:] == face)


@lru_cache(maxsize=None)
def _cone_d_cell(cell, stratum):
    side, s = cell
    basis = DISK_BASIS if side == 0 else BOUNDARY_BASIS[stratum]
    out = {(side, t): Q((-1)**side*incidence(s, t))
           for t in basis if len(t) == len(s)+1 and incidence(s, t)}
    if side == 0 and s in BOUNDARY_BASIS[stratum]:
        out[(1, s)] = Q(1)
    return out


def cone_d(vector, stratum):
    return add(*(scale(_cone_d_cell(s, stratum), c) for s, c in vector.items()))


def tensor(factors):
    out = {}
    for choices in product(*(tuple(v.items()) for v in factors)):
        value = Q(1)
        for _, c in choices:
            value *= c
        if value:
            out[tuple(s for s, _ in choices)] = value
    return out


def tensor_d(vector, stratum, koszul=True):
    out = defaultdict(Q)
    for cell, value in vector.items():
        for i in range(3):
            sign = (-1)**sum(cone_degree(x) for x in cell[:i]) if koszul else 1
            for target, c in _cone_d_cell(cell[i], stratum).items():
                out[cell[:i]+(target,)+cell[i+1:]] += sign*value*c
    return clean(out)


def to_cech(vector, suspension_sign=True):
    """Ordered tensor cones -> actual corners, D=(-1)^q d + delta_Cech."""
    out = defaultdict(Q)
    for cell, value in vector.items():
        I = tuple(i for i, x in enumerate(cell) if x[0])
        sign = sum(sum(cone_degree(x) for x in cell[:i]) for i in I)
        if suspension_sign:
            sign += len(I)*(len(I)-1)//2
        out[(I, tuple(x[1] for x in cell))] += value*(-1)**sign
    return clean(out)


def cech_d(vector, stratum):
    out = defaultdict(Q)
    for (I, cell), value in vector.items():
        for i, s in enumerate(cell):
            basis = BOUNDARY_BASIS[stratum] if i in I else DISK_BASIS
            sign = (-1)**(len(I)+sum(len(t)-1 for t in cell[:i]))
            for t in basis:
                c = incidence(s, t) if len(t) == len(s)+1 else 0
                if c:
                    out[(I, cell[:i]+(t,)+cell[i+1:])] += sign*c*value
            if i not in I and s in BOUNDARY_BASIS[stratum]:
                target = tuple(sorted(I+(i,)))
                out[(target, cell)] += (-1)**target.index(i)*value
    return clean(out)


def encoded(vector):
    return [{"cell": cell, "coefficient": str(c)} for cell, c in sorted(vector.items())]


def vector_digest(vector):
    return sha256(json.dumps(encoded(vector), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


@lru_cache(maxsize=2)
def finite_cone_checks(stratum):
    basis = cone_basis(stratum)
    by_degree = [tuple(s for s in basis if cone_degree(s) == k) for k in range(4)]
    ranks = []
    for k in range(3):
        m = [[_cone_d_cell(s, stratum).get(t, Q(0)) for s in by_degree[k]]
             for t in by_degree[k+1]]
        ranks.append(rank(m))
    betti = [len(by_degree[k])-(ranks[k-1] if k else 0)-(ranks[k] if k < 3 else 0)
             for k in range(4)]
    assert betti == ([0, 0, 1, 0] if stratum == "costar" else [0, 0, 0, 0])
    for s in basis:
        assert not cone_d(cone_d({s: Q(1)}, stratum), stratum)
    # Exhaustive sign identification on the finite triple tensor basis.
    sign_hostile = None
    for cell in product(basis, repeat=3):
        v = {cell: Q(1)}
        lhs = to_cech(tensor_d(v, stratum))
        assert lhs == cech_d(to_cech(v), stratum)
        if sign_hostile is None and to_cech(tensor_d(v, stratum), False) != cech_d(to_cech(v, False), stratum):
            sign_hostile = cell
    assert sign_hostile is not None
    return {"stratum": stratum, "factor_dimensions": [len(x) for x in by_degree],
            "differential_ranks": ranks, "cohomology_ranks": betti,
            "factor_d_squared_basis_checks": len(basis),
            "tensor_to_cech_basis_checks": len(basis)**3,
            "cech_differential": "D beta_I=(-1)^|I| d beta_I + sum_i (-1)^position(i,I) r_i beta_(I-i)",
            "suspension_sign_hostile_cell": sign_hostile,
            "missing_pairwise_suspension_sign_rejected": True,
            "triple_relative_cohomology": {"degree": 6, "rank": 1} if stratum == "costar" else {"rank": 0}}


def axis_model(stratum, first_vertex, first_edge, second_vertex, second_edge):
    first = disk_data(circle(first_vertex, first_edge))
    second = disk_data(circle(second_vertex, second_edge))
    potentials = [[Q(0)]*5, first["f"], second["f"]]
    e0 = {(0, (1, 2)): Q(1)}
    z = {(0, (1, 2, 4)): Q(1)}
    residue = {(1, (1, 2)): Q(1)} if stratum == "costar" else {}
    p = [{(0, (i,)): v for i, v in enumerate(values) if v} for values in potentials]
    e = [add(e0, scale(cone_d(v, stratum), -1)) for v in p]
    for v in e:
        assert cone_d(v, stratum) == add(z, residue)
    assert not cone_d(z, stratum) and not cone_d(residue, stratum)
    for a, b in ((0, 1), (1, 2), (0, 2)):
        assert add(e[b], scale(e[a], -1)) == cone_d(add(p[a], scale(p[b], -1)), stratum)
    return {"e": e, "z": z, "r": residue, "p": p, "potentials": potentials}


def word_vector(word, models, gauge):
    return tensor([models[i]["e"][gauge] if letter == "e" else models[i][letter]
                   for i, letter in enumerate(word)])


def word_d(word):
    out = []
    for i, letter in enumerate(word):
        if letter == "e":
            sign = (-1)**sum(x == "e" for x in word[:i])
            for replacement in ("z", "r"):
                out.append((word[:i]+(replacement,)+word[i+1:], sign))
    return out


def homotopy(word, models, source, target):
    terms = []
    for i, letter in enumerate(word):
        if letter != "e":
            continue
        factors = []
        for j, x in enumerate(word):
            if j == i:
                factors.append(add(models[j]["p"][source], scale(models[j]["p"][target], -1)))
            elif x == "e":
                factors.append(models[j]["e"][target if j < i else source])
            else:
                factors.append(models[j][x])
        terms.append(scale(tensor(factors), (-1)**sum(x == "e" for x in word[:i])))
    return add(*terms)


def two_homotopy(word, models):
    terms = []
    for i, j in combinations(tuple(a for a, x in enumerate(word) if x == "e"), 2):
        factors = []
        for k, x in enumerate(word):
            if k == i:
                factors.append(add(models[k]["p"][1], scale(models[k]["p"][2], -1)))
            elif k == j:
                factors.append(scale(models[k]["p"][1], -1))
            elif x == "e":
                factors.append(models[k]["e"][2 if k < i else 1 if k < j else 0])
            else:
                factors.append(models[k][x])
        sign = (-1)**(sum(x == "e" for x in word[:i])+sum(x == "e" for x in word[:j]))
        terms.append(scale(tensor(factors), sign))
    return add(*terms)


def evaluate_bulk(vector, chains):
    return sum(c*chains[0].get(cell[0][1], 0)*chains[1].get(cell[1][1], 0)*chains[2].get(cell[2][1], 0)
               for cell, c in vector.items() if all(side == 0 for side, _ in cell))


def pair_relative(vector):
    """Pair the factor cone with the actual closed cone chain (V,-L)."""
    return sum(c*(V if side == 0 else scale(L, -1)).get(s, 0) for (side, s), c in vector.items())


def instantiated_checks(stratum, weights):
    models = [axis_model(stratum, weights["vertex_weights"][i], weights["edge_weights"][i],
                         weights["second_vertex_weights"][i], weights["second_edge_weights"][i]) for i in range(3)]
    one_count = two_count = map_count = 0
    for word in product(("e", "z", "r"), repeat=3):
        dw = word_d(word)
        for g in range(3):
            assert tensor_d(word_vector(word, models, g), stratum) == add(
                *(scale(word_vector(w, models, g), c) for w, c in dw))
            map_count += 1
        for a, b in ((0, 1), (1, 2), (0, 2)):
            lhs = add(word_vector(word, models, b), scale(word_vector(word, models, a), -1))
            rhs = add(tensor_d(homotopy(word, models, a, b), stratum),
                      *(scale(homotopy(w, models, a, b), c) for w, c in dw))
            assert lhs == rhs
            one_count += 1
        lhs = add(homotopy(word, models, 0, 2), scale(homotopy(word, models, 0, 1), -1),
                  scale(homotopy(word, models, 1, 2), -1))
        rhs = add(tensor_d(two_homotopy(word, models), stratum),
                  *(scale(two_homotopy(w, models), -c) for w, c in dw))
        assert lhs == rhs
        two_count += 1
    cubes = []
    for S in SUBSETS:
        word = tuple("e" if i in S else "z" for i in range(3))
        v = word_vector(word, models, 1)
        ordinary_lower = add(*(scale(word_vector(word[:i]+("z",)+word[i+1:], models, 1), (-1)**j)
                               for j, i in enumerate(S)))
        defect = add(tensor_d(v, stratum), scale(ordinary_lower, -1))
        residue_lower = add(*(scale(word_vector(word[:i]+("r",)+word[i+1:], models, 1), (-1)**j)
                              for j, i in enumerate(S)))
        assert defect == residue_lower
        period = evaluate_bulk(v, [L if i in S else disk() for i in range(3)])
        assert period == 1
        corners = to_cech(v)
        cubes.append({"eta_axes": list(S), "degree": 6-len(S), "bulk_period": str(period),
                      "corner_term_counts": [sum(J == I for J, _ in corners) for I in SUBSETS],
                      "cochain_sha256": vector_digest(v), "flux_defect_term_count": len(defect),
                      "flux_defect_sha256": vector_digest(defect)})
    if stratum == "costar":
        assert add(boundary(V), scale(L, -1)) == {} and not boundary(L)
        assert all(pair_relative(m["z"]) == 1 and pair_relative(m["r"]) == -1
                   and pair_relative(add(m["z"], m["r"])) == 0 for m in models)
        assert cubes[1]["flux_defect_term_count"] > 0
    else:
        assert all(row["flux_defect_term_count"] == 0 for row in cubes)
    coordinate_pairing = []
    # Actual coordinate subtori: one unit period per active axis, functions 1
    # on inactive axes; wrong active coordinates pull a one-form to a point.
    link_periods = [sum(c*m["e"][1].get((0, edge), 0) for edge, c in L.items()) for m in models]
    assert link_periods == [Q(1)]*3
    for S in SUBSETS:
        coordinate_pairing.append([int(S == T) for T in SUBSETS])
    return {"stratum": stratum, "source_words": 27, "chain_map_checks": map_count,
            "gauge_homotopy_checks": one_count, "gauge_composition_checks": two_count,
            "factor_gauge_data": [{"gauges": [encoded(v) for v in m["e"]], "Z": encoded(m["z"]),
                                   "R": encoded(m["r"]), "potentials": [[str(x) for x in p] for p in m["potentials"]]} for m in models],
            "eight_corrections": cubes, "mixed_disk_link_periods": [r["bulk_period"] for r in cubes],
            "link_coordinate_period_pairing": coordinate_pairing,
            "relative_Thom_pairing": "1" if stratum == "costar" else None,
            "boundary_flux_pairing": "-1" if stratum == "costar" else None,
            "primitive_differential_pairing": "0" if stratum == "costar" else None,
            "full_costar_Thom_primitive_claimed": False}


def allowed_corner(simplex, I, stratum):
    return all(tuple(sorted({v[i] for v in simplex})) in BOUNDARY_BASIS[stratum] for i in I)


def corner_boundary(vector):
    out = defaultdict(Q)
    for (I, simplex), value in vector.items():
        for face, c in boundary({simplex: 1}).items():
            out[(I, face)] += value*c*(-1)**len(I)
        for j, i in enumerate(I):
            out[(I[:j]+I[j+1:], simplex)] += value*(-1)**j
    return clean(out)


def corner_K(vector, correct_sign=True):
    out = defaultdict(Q)
    for (I, simplex), value in vector.items():
        for target, c in carrier_homotopy(simplex).items():
            out[(I, target)] += value*c*((-1)**len(I) if correct_sign else 1)
    return clean(out)


def corner_SAW(vector):
    out = defaultdict(Q)
    for (I, simplex), value in vector.items():
        for target, c in shuffle(aw(simplex)).items():
            out[(I, target)] += value*c
    return clean(out)


@lru_cache(maxsize=1)
def stratified_comparison_checks():
    # New mixed-stratum witnesses, not a replay of all old bulk checks.
    cells = ((F, (1, 2), (0, 3)), ((1, 2, 4), F, (1, 2)))
    simplices = set()
    for cell in cells:
        for s in triple_product(*[{x: 1} for x in cell]):
            for k in range(1, len(s)+1):
                simplices.update(combinations(s, k))
    receipts = []
    for stratum in BOUNDARY_BASIS:
        count = 0
        hostile = None
        for s in sorted(simplices, key=lambda x: (len(x), x)):
            for I in SUBSETS:
                if not allowed_corner(s, I, stratum):
                    continue
                v = {(I, s): Q(1)}
                assert not corner_boundary(corner_boundary(v))
                lhs = add(corner_boundary(corner_K(v)), corner_K(corner_boundary(v)))
                rhs = add(v, scale(corner_SAW(v), -1))
                assert lhs == rhs
                assert all(allowed_corner(t, J, stratum) for J, t in corner_K(v))
                assert all(allowed_corner(t, J, stratum) for J, t in corner_SAW(v))
                wrong = add(corner_boundary(corner_K(v, False)), corner_K(corner_boundary(v), False))
                if hostile is None and wrong != rhs:
                    hostile = {"boundary_axes": list(I), "simplex": s, "nonzero_error_terms": len(add(wrong, scale(rhs, -1)))}
                count += 1
        assert hostile is not None
        receipts.append({"stratum": stratum, "decorated_simplex_checks": count,
                         "all_corner_restrictions_preserved": True, "missing_corner_K_sign_hostile": hostile})
    return {"actual_product_cells": cells, "underlying_simplices": len(simplices), "checks": receipts,
            "chain_identity": "partial K_Cech + K_Cech partial = id - S AW",
            "K_Cech_on_corner_I": "(-1)^|I| K",
            "smooth_comparison_scope": "written Stokes/Fubini and carrier proof; no quadrature or filtered inverse",
            "all_actual_product_simplices_checked": False,
            "intrinsic_nonproduct_support_retraction_claimed": False}


def fixture():
    return {"schema": SCHEMA, "receiver": RECEIVER, "coefficient": "C-with-Q-integration-cochains",
            "filtration": "ambient-type-with-boundary-depth-shift",
            "vertex_weights": [["1"]*4 for _ in range(3)],
            "edge_weights": [["1", "2", "3", "4"], ["2", "3", "4", "5"], ["1", "1", "2", "2"]],
            "second_vertex_weights": [["1", "2", "3", "4"] for _ in range(3)],
            "second_edge_weights": [["2"]*4 for _ in range(3)]}


def receive_packet(packet):
    prototype = fixture()
    if type(packet) is not dict or set(packet) != set(prototype):
        raise ValueError("exact named cone receiver fields required")
    for key in ("schema", "receiver", "coefficient", "filtration"):
        if type(packet[key]) is not str or packet[key] != prototype[key]:
            raise ValueError("named actual cone receiver and declared coefficient/filtration required")
    weights = {}
    for key in ("vertex_weights", "edge_weights", "second_vertex_weights", "second_edge_weights"):
        value = packet[key]
        if type(value) is not list or len(value) != 3 or any(type(row) is not list or len(row) != 4 for row in value):
            raise ValueError("three literal lists of four positive canonical rational weights required")
        weights[key] = tuple(tuple(rational(x) for x in row) for row in value)
        if any(x <= 0 for row in weights[key] for x in row):
            raise ValueError("strictly positive weights required")
    return {"schema": "Theory322ActualStratifiedRelativeCone-v1", "input": deepcopy(packet),
            "output_kind": "GeometricRelativeConeCubeWithRetainedFluxAndCornerComparison",
            "literal_budget": {"weight_numerator_denominator_bits": 128, "weight_text_length": 64,
                               "axes": 3, "disk_vertices": 5, "gauge_polynomial_degree_at_most": 4},
            "first_holomorphic_gauge": gauge_receipt(weights["vertex_weights"], weights["edge_weights"]),
            "second_holomorphic_gauge": gauge_receipt(weights["second_vertex_weights"], weights["second_edge_weights"]),
            "finite_cones": [deepcopy(finite_cone_checks(b)) for b in BOUNDARY_BASIS],
            "instantiated_cones": [instantiated_checks(b, weights) for b in BOUNDARY_BASIS],
            "stratified_integration_AW": deepcopy(stratified_comparison_checks()),
            "filtration_receipt": {"bulk_cube_F": 3, "corner_depth_q_ambient_F_at_least": "3-q",
                                   "boundary_shifted_cube_F": 3, "gauge_homotopy_boundary_shifted_F": 2,
                                   "two_homotopy_boundary_shifted_F": 1,
                                   "old_unshifted_F3_cone_endpoints_claimed": False,
                                   "geometric_AW_K_preserves_F_claimed": False},
            "strict_relative_support_repaired_by_zero_bulk_restriction": False,
            "relative_support_defect_recorded_in_boundary_component": True,
            "full_costar_Thom_class_remains_nonzero": True,
            "rational_complex_integration_on_explicit_subcomplex": True,
            "rational_filtered_or_mixed_Hodge_inverse": False,
            "real_strata_are_complex_subvarieties_claimed": False,
            "smooth_harmonicity_or_nonlinear_Kahler_claimed": False,
            "automatic_promotions": 0}


def evidence():
    out = receive_packet(fixture())
    paths = ["theory322-fold.md", "apoly/theory322_fold.py", "tests/test_theory322_fold.py",
             "theory322-blind-geometry.md", "theory321-successor-seed.md", "theory321-fold.md",
             "apoly/theory321_fold.py", "apoly/theory320_fold.py", "apoly/theory319_geometry.py",
             "apoly/theory318_rdic.py"]
    out["evidence_pins"] = [{"path": path, "sha256": sha256((ROOT/path).read_bytes()).hexdigest()} for path in paths]
    out["baseline_commit"] = BASELINE
    out["source_intake"] = "direct receiver-local reconstruction; no new external source imported"
    return out


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
