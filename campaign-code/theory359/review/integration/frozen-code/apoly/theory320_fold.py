"""Weighted harmonic periods on the actual Theory319 four-edge link cubed.

All coefficients and comparisons are exact.  The tensor homotopy is ordered,
not asserted to be the Green homotopy of the full tensor Laplacian.  The
metric belongs to cubical cochains; no unnamed simplicial metric is inferred.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

from theory318_rdic import (rational, encode, identity, multiply, transpose,
                           subtract, add, zeros)
from theory318_corner import fixture as corner_fixture, receive_packet as corner_receive
from theory319_geometry import (disk, triple_product, boundary, chain,
                                cochain as old_cube_cochain, _faces_of_degree)

SCHEMA = "Theory320TripleLinkFoldInput-v1"
RECEIVER = "actual-triple-link-weighted-period-fold"
VERTICES = (0, 3, 1, 2)
EDGES = ((0, 3), (3, 1), (1, 2), (2, 0))
SUBSETS = tuple(s for k in range(4) for s in combinations(range(3), k))


def clean(x):
    return {k: v for k, v in x.items() if v}


def plus(*vectors):
    out = defaultdict(Q)
    for x in vectors:
        for k, v in x.items():
            out[k] += v
    return clean(out)


def times(x, a):
    return {k: a*v for k, v in x.items() if a*v}


def diagonal(x):
    return [[a if i == j else Q(0) for j in range(len(x))]
            for i, a in enumerate(x)]


def circle(vertex_weights, edge_weights):
    """Return the weighted harmonic projection and Moore-Penrose inverse d+."""
    a, w = tuple(vertex_weights), tuple(edge_weights)
    A, r = sum(a), tuple(1/x for x in w)
    R = sum(r)
    d = [[Q(j == (i+1) % 4)-Q(j == i) for j in range(4)] for i in range(4)]
    p0 = [[x/A for x in a] for _ in range(4)]
    p1 = [[r[i]/R for _ in range(4)] for i in range(4)]
    # Integrate the zero-period remainder, then remove its weighted constant.
    h = zeros(4, 4)
    for j in range(4):
        rem = [Q(i == j)-r[i]/R for i in range(4)]
        f = [Q(0)]
        for i in range(3):
            f.append(f[-1]+rem[i])
        mean = sum(a[i]*f[i] for i in range(4))/A
        for i in range(4):
            h[i][j] = f[i]-mean
    assert multiply(h, d) == subtract(identity(4), p0)
    assert multiply(d, h) == subtract(identity(4), p1)
    assert multiply(p0, h) == multiply(h, p1) == zeros(4, 4)
    for P, m in ((p0, a), (p1, w)):
        assert multiply(P, P) == P
        assert multiply(transpose(P), diagonal(m)) == multiply(diagonal(m), P)
    return {"a": a, "w": w, "A": A, "r": r, "R": R, "d": d,
            "p": (p0, p1), "h": h, "i": ([Q(1)]*4, [x/R for x in r]),
            "q": ([x/A for x in a], [Q(1)]*4), "g": (A, 1/R)}


def addressed_arc_comparison(c):
    """Actual oriented arcs -> Theory319's lower/upper parallel-edge complex."""
    r, a = c["r"], c["a"]
    ru, rl = r[0]+r[1], r[2]+r[3]
    f0 = [[Q(1), Q(0), Q(0), Q(0)], [Q(0), Q(0), Q(1), Q(0)]]
    f1 = [[Q(0), Q(0), Q(-1), Q(-1)], [Q(1), Q(1), Q(0), Q(0)]]
    i0 = [[Q(1), Q(0)], [r[1]/ru, r[0]/ru], [Q(0), Q(1)], [r[2]/rl, r[3]/rl]]
    i1 = [[Q(0), r[0]/ru], [Q(0), r[1]/ru], [-r[2]/rl, Q(0)], [-r[3]/rl, Q(0)]]
    dc = [[Q(-1), Q(1)], [Q(-1), Q(1)]]
    rem = subtract(identity(4), multiply(i1, f1))
    k = [([Q(0)]*4), rem[0], ([Q(0)]*4), [-x for x in rem[3]]]
    assert multiply(f1, c["d"]) == multiply(dc, f0)
    assert multiply(c["d"], i0) == multiply(i1, dc)
    assert multiply(f0, i0) == multiply(f1, i1) == identity(2)
    assert multiply(c["d"], k) == rem
    assert multiply(k, c["d"]) == subtract(identity(4), multiply(i0, f0))
    edge_metric = multiply(multiply(transpose(i1), diagonal(c["w"])), i1)
    assert edge_metric == diagonal([1/rl, 1/ru])
    # The transported zero-cochain metric generally is NOT diagonal.
    vertex_metric = multiply(multiply(transpose(i0), diagonal(a)), i0)
    delta = [[Q(-1), Q(1)]]
    assert multiply(delta, f1) == [[Q(1)]*4]
    period_metric = 1/(rl+ru)
    assert period_metric == c["g"][1]
    return {"edge_addresses": ["lower", "upper"], "F0": encode(f0),
            "F1": encode(f1), "I0": encode(i0), "I1": encode(i1),
            "contraction": encode(k), "edge_metric": encode(edge_metric),
            "vertex_metric": encode(vertex_metric),
            "period_metric": str(period_metric), "period_is_upper_minus_lower": True,
            "chain_retraction_checked": True,
            "vertex_metric_diagonal_claimed": False}


def cells(degree=None):
    for ds in product((0, 1), repeat=3):
        if degree is None or sum(ds) == degree:
            for ix in product(range(4), repeat=3):
                yield tuple(zip(ds, ix))


def _tensor_apply_cell(cell, matrices):
    out = {}
    choices = [[(i, row[cell[a][1]]) for i, row in enumerate(m) if row[cell[a][1]]]
               for a, m in enumerate(matrices)]
    for choice in product(*choices):
        key = tuple((cell[a][0], choice[a][0]) for a in range(3))
        out[key] = choice[0][1]*choice[1][1]*choice[2][1]
    return out


def differential(vector, models):
    out = defaultdict(Q)
    for cell, value in vector.items():
        for axis in range(3):
            if cell[axis][0]:
                continue
            sign = (-1)**sum(d for d, _ in cell[:axis])
            for edge, row in enumerate(models[axis]["d"]):
                coefficient = row[cell[axis][1]]
                if coefficient:
                    target = list(cell); target[axis] = (1, edge)
                    out[tuple(target)] += sign*coefficient*value
    return clean(out)


def projection(vector, models):
    out = defaultdict(Q)
    for cell, value in vector.items():
        matrices = [models[a]["p"][cell[a][0]] for a in range(3)]
        for target, coefficient in _tensor_apply_cell(cell, matrices).items():
            out[target] += coefficient*value
    return clean(out)


def homotopy(vector, models, koszul=True):
    out = defaultdict(Q)
    for cell, value in vector.items():
        for axis in range(3):
            if not cell[axis][0]:
                continue
            matrices = [(models[a]["p"][cell[a][0]] if a < axis else
                         models[a]["h"] if a == axis else identity(4)) for a in range(3)]
            sign = (-1)**sum(d for d, _ in cell[:axis]) if koszul else 1
            for target, coefficient in _tensor_apply_cell(cell, matrices).items():
                target = list(target); target[axis] = (0, target[axis][1])
                out[tuple(target)] += sign*coefficient*value
    return clean(out)


def harmonic_inclusion(coordinates, models):
    out = {}
    for S, coefficient in zip(SUBSETS, coordinates):
        if not coefficient:
            continue
        for ix in product(range(4), repeat=3):
            ds = tuple(int(a in S) for a in range(3))
            v = coefficient
            for a in range(3):
                v *= models[a]["i"][ds[a]][ix[a]]
            out[tuple(zip(ds, ix))] = v
    return out


def harmonic_coordinates(vector, models):
    out = {S: Q(0) for S in SUBSETS}
    for cell, value in vector.items():
        S = tuple(a for a in range(3) if cell[a][0])
        for a, (d, i) in enumerate(cell):
            value *= models[a]["q"][d][i]
        out[S] += value
    return [out[S] for S in SUBSETS]


@lru_cache(maxsize=8)
def tensor_checks(vertex_weights, edge_weights):
    models = [circle(a, w) for a, w in zip(vertex_weights, edge_weights)]
    count = 0
    sign_hostile = None
    for cell in cells():
        v = {cell: Q(1)}
        dv = differential(v, models)
        pv = projection(v, models)
        h = homotopy(v, models)
        if plus(differential(h, models), homotopy(dv, models)) != plus(v, times(pv, -1)):
            raise AssertionError("tensor signed contraction failed")
        if differential(dv, models) or homotopy(h, models):
            raise AssertionError("tensor differential/homotopy square failed")
        if differential(pv, models) or harmonic_coordinates(dv, models) != [Q(0)]*8:
            raise AssertionError("harmonic projection is not a cochain map")
        if sign_hostile is None and sum(d for d, _ in cell) >= 2:
            bad = plus(differential(homotopy(v, models, False), models),
                       homotopy(dv, models, False), times(v, -1), pv)
            if bad:
                sign_hostile = {"input_cell": cell, "nonzero_defect_terms": len(bad)}
        count += 1
    if sign_hostile is None:
        raise AssertionError("missing Koszul-sign hostile")
    return {"basis_checks": count, "dimensions": [64, 192, 192, 64],
            "cohomology_ranks": [1, 3, 3, 1], "koszul_hostile": sign_hostile,
            "dH_plus_Hd_equals_identity_minus_P": True, "H_squared_zero": True,
            "canonical_tensor_Green_homotopy_claimed": False}


def canonical_factor(d, i):
    if d == 0:
        return (VERTICES[i],), 1
    edge = EDGES[i]
    return tuple(sorted(edge)), 1 if edge[0] < edge[1] else -1


def shuffle_cell(cell):
    factors = [canonical_factor(*x) for x in cell]
    return triple_product(*[{s: c} for s, c in factors])


def tensor_boundary(vector):
    out = defaultdict(int)
    for cell, value in vector.items():
        for axis, (d, i) in enumerate(cell):
            if d:
                sign = (-1)**sum(x[0] for x in cell[:axis])
                for index, coefficient in ((i, -1), ((i+1) % 4, 1)):
                    target = list(cell); target[axis] = (0, index)
                    out[tuple(target)] += value*sign*coefficient
    return clean(out)


def shuffle(vector):
    out = defaultdict(int)
    for cell, value in vector.items():
        for simplex, coefficient in shuffle_cell(cell).items():
            out[simplex] += value*coefficient
    return clean(out)


def alexander_whitney(simplex):
    """Literal iterated normalized AW, to oriented loop tensor chains."""
    degree = len(simplex)-1
    out = defaultdict(int)
    for ds in product((0, 1), repeat=3):
        if sum(ds) != degree:
            continue
        offset, cell, sign = 0, [], 1
        for axis, d in enumerate(ds):
            projected = tuple(v[axis] for v in simplex[offset:offset+d+1])
            offset += d
            if d == 0:
                if projected[0] not in VERTICES:
                    raise ValueError("simplex outside actual link")
                cell.append((0, VERTICES.index(projected[0])))
            else:
                if projected[0] == projected[1]:
                    break
                if projected in EDGES:
                    cell.append((1, EDGES.index(projected)))
                elif projected[::-1] in EDGES:
                    cell.append((1, EDGES.index(projected[::-1]))); sign *= -1
                else:
                    raise ValueError("projected edge outside actual link")
        else:
            out[tuple(cell)] += sign
    return clean(out)


def aw_chain(vector):
    out = defaultdict(int)
    for simplex, value in vector.items():
        for cell, coefficient in alexander_whitney(simplex).items():
            out[cell] += value*coefficient
    return clean(out)


@lru_cache(maxsize=2048)
def simplex_homotopy(simplex):
    """Explicit acyclic-carrier cone: dK+Kd = id - shuffle AW.

    The minimal product cube containing a staircase simplex is conical from
    its coordinatewise minimum, within the actual staircase triangulation.
    """
    z = plus({simplex: 1}, times(shuffle(alexander_whitney(simplex)), -1))
    for face, coefficient in boundary({simplex: 1}).items():
        z = plus(z, times(simplex_homotopy(face), -coefficient))
    apex = tuple(min(v[a] for v in simplex) for a in range(3))
    return {(apex,)+face: coefficient for face, coefficient in z.items() if apex not in face}


def cycle_for(S):
    return {tuple((1, ix[a]) if a in S else (0, 0) for a in range(3)): 1
            for ix_active in product(range(4), repeat=len(S))
            for ix in [dict(zip(S, ix_active))]}


def simplicial_period(vector, S):
    """Evaluate AW* of a cubical cochain on an actual shuffled coordinate torus."""
    return sum(value*sum(coefficient*vector.get(cell, Q(0))
                         for cell, coefficient in alexander_whitney(simplex).items())
               for simplex, value in shuffle(cycle_for(S)).items())


@lru_cache(maxsize=1)
def geometry_checks():
    link = boundary({s: c for s, c in disk().items() if 4 in s})
    expected = {canonical_factor(1, i)[0]: canonical_factor(1, i)[1] for i in range(4)}
    if link != expected:
        raise AssertionError("declared link differs from actual Theory319 star boundary")
    torus = triple_product(link, link, link)
    actual = shuffle(cycle_for((0, 1, 2)))
    if actual != torus or len(actual) != 384 or boundary(actual):
        raise AssertionError("actual triple link shuffle or orientation differs")
    all_simplices = set().union(*(_faces_of_degree(torus, k) for k in range(4)))
    for cell in cells():
        if boundary(shuffle_cell(cell)) != shuffle(tensor_boundary({cell: 1})):
            raise AssertionError("shuffle chain equation failed")
        if aw_chain(shuffle_cell(cell)) != {cell: 1}:
            raise AssertionError("AW shuffle retraction failed")
    for simplex in all_simplices:
        if tensor_boundary(alexander_whitney(simplex)) != aw_chain(boundary({simplex: 1})):
            raise AssertionError("AW chain equation failed")
        k_boundary = plus(*(times(simplex_homotopy(face), coefficient)
                            for face, coefficient in boundary({simplex: 1}).items()))
        if plus(boundary(simplex_homotopy(simplex)), k_boundary) != plus(
                {simplex: 1}, times(shuffle(alexander_whitney(simplex)), -1)):
            raise AssertionError("explicit simplicial comparison homotopy failed")
        if not set(simplex_homotopy(simplex)).issubset(all_simplices):
            raise AssertionError("comparison homotopy left actual triangulation")
    pairing = []
    for S in SUBSETS:
        row = []
        for T in SUBSETS:
            if len(S) != len(T):
                row.append(0); continue
            # Cochain tensor: eta has value one precisely on edge index2.
            e = {cell: Q(1) for cell in cells(len(S))
                 if tuple(a for a in range(3) if cell[a][0]) == S
                 and all(cell[a][1] == 2 for a in S)}
            row.append(int(simplicial_period(e, T)))
        pairing.append(row)
    if pairing != [[int(i == j) for j in range(8)] for i in range(8)]:
        raise AssertionError("actual all-degree period pairing failed")
    if sum(c*old_cube_cochain(s, (0, 1, 2)) for s, c in torus.items()) != 1:
        raise AssertionError("Theory319 terminal correction identification failed")
    if not set(torus).issubset(_faces_of_degree(chain(0), 3)):
        raise AssertionError("actual link escaped the nonproduct support")
    digest = sha256(json.dumps(sorted(torus.items()), separators=(",", ":")).encode()).hexdigest()
    return {"link_vertices_in_positive_order": list(VERTICES),
            "link_oriented_edges": [list(x) for x in EDGES],
            "simplicial_f_vector": [sum(len(s) == k+1 for s in all_simplices) for k in range(4)],
            "actual_torus_simplices": len(torus), "actual_torus_sha256": digest,
            "shuffle_cell_checks": 512, "AW_simplex_checks": len(all_simplices),
            "AW_after_shuffle_is_identity": True,
            "shuffle_after_AW_is_identity_claimed": False,
            "explicit_simplicial_homotopy_checks": len(all_simplices),
            "dK_plus_Kd_equals_identity_minus_shuffle_AW": True,
            "coordinate_period_pairing": pairing,
            "equals_Theory319_terminal_overlap_cycle": True,
            "inside_Theory319_nonproduct_support": True}


def disk_data(c):
    triangles = tuple(sorted(disk()))
    edges = tuple(sorted({e for t in triangles for e in combinations(t, 2)}))
    basis = [tuple((v,) for v in range(5)), edges, triangles]
    # eta minus its harmonic representative is exactly df on the circle.
    potential = [c["h"][i][2] for i in range(4)]
    f = {VERTICES[i]: potential[i] for i in range(4)}; f[4] = Q(0)
    old = [Q(e == (1, 2)) for e in edges]
    new = [old[i]-(f[e[1]]-f[e[0]]) for i, e in enumerate(edges)]
    T = [Q(t == (1, 2, 4)) for t in triangles]
    ds = []
    for degree in range(2):
        ds.append([[sum(Q((-1)**j) for j in range(len(s)) if s[:j]+s[j+1:] == face)
                    for face in basis[degree]] for s in basis[degree+1]])
    assert multiply(ds[0], [[f[i]] for i in range(5)]) == [[old[i]-new[i]] for i in range(len(edges))]
    assert multiply(ds[1], [[x] for x in old]) == multiply(ds[1], [[x] for x in new]) == [[x] for x in T]
    for i, edge in enumerate(EDGES):
        canonical = tuple(sorted(edge)); sign = 1 if edge[0] < edge[1] else -1
        assert sign*new[edges.index(canonical)] == c["i"][1][i]
    return {"basis": basis, "d": ds, "f": [f[i] for i in range(5)],
            "old": old, "new": new, "T": T}


def _disk_tensor(factors):
    out = {}
    for indices in product(*(range(len(v)) for _, v in factors)):
        value = Q(1)
        for a in range(3):
            value *= factors[a][1][indices[a]]
        if value:
            out[tuple((factors[a][0], indices[a]) for a in range(3))] = value
    return out


def disk_d(vector, data):
    out = defaultdict(Q)
    for cell, value in vector.items():
        for a, (d, j) in enumerate(cell):
            if d == 2:
                continue
            sign = (-1)**sum(x[0] for x in cell[:a])
            for i, row in enumerate(data[a]["d"][d]):
                if row[j]:
                    target = list(cell); target[a] = (d+1, i)
                    out[tuple(target)] += sign*row[j]*value
    return clean(out)


def correction_cube(models):
    data = [disk_data(c) for c in models]
    old, new, B = {}, {}, {}
    for S in SUBSETS:
        def factors(kind):
            return [(1, data[a][kind]) if a in S else (2, data[a]["T"]) for a in range(3)]
        old[S], new[S] = _disk_tensor(factors("old")), _disk_tensor(factors("new"))
        terms = []
        for a in S:
            fac = [(0, [-v for v in data[j]["f"]]) if j == a else
                   (1, data[j]["new"] if j < a else data[j]["old"]) if j in S else
                   (2, data[j]["T"]) for j in range(3)]
            terms.append(times(_disk_tensor(fac), (-1)**sum(j < a for j in S)))
        B[S] = plus(*terms)
    equations = []
    for S in SUBSETS:
        boundary_old, boundary_new, boundary_B = [], [], []
        for i, a in enumerate(S):
            T = tuple(j for j in S if j != a)
            boundary_old.append(times(old[T], (-1)**i))
            boundary_new.append(times(new[T], (-1)**i))
            boundary_B.append(times(B[T], (-1)**i))
        assert disk_d(old[S], data) == plus(*boundary_old)
        assert disk_d(new[S], data) == plus(*boundary_new)
        assert plus(new[S], times(old[S], -1)) == plus(disk_d(B[S], data), *boundary_B)
        equations.append({"eta_axes": list(S), "degree": 6-len(S),
                          "old_terms": len(old[S]), "new_terms": len(new[S]),
                          "homotopy_terms": len(B[S])})
    def product_value(simplex, S):
        degrees = [1 if a in S else 2 for a in range(3)]
        if len(simplex) != 1+sum(degrees):
            return Q(0)
        offset, value = 0, Q(1)
        for axis, d in enumerate(degrees):
            projected = tuple(v[axis] for v in simplex[offset:offset+d+1]); offset += d
            try:
                index = data[axis]["basis"][d].index(projected)
            except ValueError:
                return Q(0)
            value *= data[axis]["new" if d == 1 else "T"][index]
        return value
    link = boundary({s: c for s, c in disk().items() if 4 in s})
    periods = []
    for S in SUBSETS:
        actual_cycle = triple_product(*[link if a in S else disk() for a in range(3)])
        value = sum(c*product_value(simplex, S) for simplex, c in actual_cycle.items())
        if value != 1:
            raise AssertionError("transported actual mixed link/disk period lost")
        periods.append(str(value))
    bd = boundary(chain(0))
    fluxes = [sum(c*product_value(simplex, (a,)) for simplex, c in bd.items()) for a in range(3)]
    if fluxes != [1, 1, 1]:
        raise AssertionError("transported nonproduct chain boundary flux lost")
    return {"factor_vertex_potentials": [encode(x["f"]) for x in data],
            "factor_disk_edge_order": [list(e) for e in data[0]["basis"][1]],
            "new_disk_primitives": [encode(x["new"]) for x in data],
            "all_seven_corrections_transported": True,
            "all_cube_and_homotopy_equations_checked": True, "equations": equations,
            "new_minus_old": "d B_S + sum_(i in S) (-1)^position(i,S) B_(S minus i)",
            "Thom_cochains_unchanged": True, "normal_Thom_support_unchanged": True,
            "primitive_edge_support_unchanged_claimed": False,
            "actual_mixed_disk_link_periods": periods,
            "three_boundary_fluxes": encode(fluxes), "terminal_period": 1}


def fixture():
    return {"schema": SCHEMA, "receiver": RECEIVER, "coefficient": "Q",
            "vertex_weights": [["1"]*4 for _ in range(3)],
            "edge_weights": [["1", "2", "3", "4"], ["2", "3", "4", "5"], ["1", "1", "2", "2"]],
            "harmonic_coordinates": ["1", "2", "3", "4", "5", "6", "7", "8"],
            "corner": corner_fixture()}


def receive_packet(packet):
    fields = {"schema", "receiver", "coefficient", "vertex_weights", "edge_weights",
              "harmonic_coordinates", "corner"}
    if type(packet) is not dict or set(packet) != fields:
        raise ValueError("exact triple-link fold fields required")
    if packet["schema"] != SCHEMA or packet["receiver"] != RECEIVER or packet["coefficient"] != "Q":
        raise ValueError("named actual rational triple-link receiver required")
    weights = []
    for name in ("vertex_weights", "edge_weights"):
        arr = packet[name]
        if type(arr) is not list or len(arr) != 3 or any(type(row) is not list or len(row) != 4 for row in arr):
            raise ValueError("three sets of four addressed positive rational weights required")
        parsed = tuple(tuple(rational(v) for v in row) for row in arr)
        if any(v <= 0 for row in parsed for v in row):
            raise ValueError("strictly positive metric weights required")
        weights.append(parsed)
    coords = packet["harmonic_coordinates"]
    if type(coords) is not list or len(coords) != 8:
        raise ValueError("eight addressed harmonic coordinates required")
    coords = [rational(x) for x in coords]
    law = corner_receive(packet["corner"])
    if law["coefficient_product"] != 1:
        raise ValueError("nonzero named corner path required")
    a, w = weights
    models = [circle(ai, wi) for ai, wi in zip(a, w)]
    harmonics = harmonic_inclusion(coords, models)
    assert harmonic_coordinates(harmonics, models) == coords
    assert not differential(harmonics, models)
    assert [simplicial_period(harmonics, S) for S in SUBSETS] == coords
    metric = []
    for S in SUBSETS:
        v = Q(1)
        for axis in range(3):
            v *= models[axis]["g"][int(axis in S)]
        metric.append(v)
    energy = sum(g*x*x for g, x in zip(metric, coords))
    cell_energy = Q(0)
    for cell, value in harmonics.items():
        weight = Q(1)
        for axis, (d, i) in enumerate(cell):
            weight *= models[axis]["w" if d else "a"][i]
        cell_energy += weight*value*value
    assert energy == cell_energy
    for sign in law["parenthesization_coefficients"]:
        assert harmonic_coordinates(times(harmonics, sign), models) == [sign*x for x in coords]
    out = {"schema": "Theory320ActualTripleLinkFold-v1", "input": deepcopy(packet),
           "output_kind": "ActualWeightedTripleOverlapPeriodFold",
           "geometry": deepcopy(geometry_checks()), "tensor": deepcopy(tensor_checks(a, w)),
           "subset_order": [list(S) for S in SUBSETS], "harmonic_coordinates": encode(coords),
           "harmonic_metric_diagonal": encode(metric), "harmonic_energy": str(energy),
           "circle_models": [{"d0": encode(c["d"]), "P0": encode(c["p"][0]),
                              "P1": encode(c["p"][1]), "h": encode(c["h"]),
                              "harmonic_degree_one": encode(c["i"][1]),
                              "harmonic_metric": encode(c["g"])} for c in models],
           "addressed_arc_comparisons": [addressed_arc_comparison(c) for c in models],
           "correction_cube": correction_cube(models), "retained_law": law,
           "all_five_parenthesized_maps_intertwine": True,
           "ordinary_associativity_claimed": False,
           "source_corner_cohomology_trace_dimensions": [1024, 3072, 3072, 1024],
           "law_target_cohomology_trace_dimensions": [2, 6, 6, 2],
           "metric_weights_are_trace_multiplicities": False,
           "bare_point_collapse_loses_positive_degree_rank": 7,
           "simplicial_metric_scope": "AW pullback of cubical harmonic states; no full simplicial metric supplied",
           "full_supported_filtered_or_DB_comparison": False,
           "authority": "exact finite cochain maps, contraction and actual geometric link identification",
           "automatic_promotions": 0}
    return out


def evidence():
    out = receive_packet(fixture())
    root = Path(__file__).resolve().parents[1]
    paths = ["theory320-fold.md", "apoly/theory320_fold.py", "tests/test_theory320_fold.py",
             "theory319-fold.md", "theory319-geometry.md", "apoly/theory319_geometry.py",
             "apoly/theory313_geometry.py", "apoly/theory318_corner.py"]
    out["local_evidence_pins"] = [{"path": p, "sha256": sha256((root/p).read_bytes()).hexdigest()} for p in paths]
    out["baseline_commit"] = "07fb516882d521767740fe84b78531e2f5c42384"
    out["strict_blind_packet_sha256"] = "1ae139ec79ce815cacf1359c35b65f5ab62f9aeb8c08af1bc8a3cd0e0b8183c7"
    out["source_intake"] = "no new external theorem needed; direct finite reconstruction on pinned Theory319 geometry"
    return out


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
