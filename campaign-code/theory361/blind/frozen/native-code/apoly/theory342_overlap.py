"""Signed native 3D cover comparisons and lossless secondary proof fibres.

The receiver constructs actual periodic Freudenthal simplicial tori over Z.
All higher fillers are integral simplex-carrier constructions, never fitted
global primitives.  The unrestricted guarded proof is theory342-overlap.md.
"""
from argparse import ArgumentParser
from copy import deepcopy
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, prod
import json

import theory334_overlap as literal
import theory337_overlap as signed
import theory339_overlap as aw

BASELINE = "1d3fb6acfc80014f4af381f503bdc185569cbb58"
FOUNDATION = "09c4989bb3c075622c1e3ad08bbbe2c1dbc76c7c"
BLIND_SHA256 = "0f69e729f8cc39e41fa2ac51e10713da41a38e42c9dfafcec72a81416f3bd2cb"
SCHEMA = "NativeThreeDimensionalCoverInput"
OUTPUT_INTERFACE = "NativeThreeDimensionalCoverComparison"
MODES = ("graded-transfer", "tertiary-comparison", "fold-fibres")
DEFAULT_AXES = (3, 3, 3)
DEFAULT_STAGES = ((1, 1, 2), (1, 2, 1), (2, 1, 1))
digest = signed.digest
add = aw.add
tensor_boundary = aw.tensor_boundary
encode_columns = aw.encode_columns
map_summary = aw.map_summary


def _axes(values, minimum=3):
    if type(values) not in (tuple, list) or len(values) != 3 or any(
            type(v) is not int or v < minimum for v in values):
        raise ValueError("three literal integral axes with their native lower bound required")
    return tuple(values)


def _stages(values, bounded=False):
    if type(values) not in (tuple, list) or not values:
        raise ValueError("nonempty finite ordered native stage list required")
    stages = tuple(_axes(stage, 1) for stage in values)
    if bounded and (len(stages) > 4 or prod(prod(stage) for stage in stages) > 8 or
                    any(v > 2 for stage in stages for v in stage)):
        raise ValueError("literal pilot has at most four stages, sheet axes one or two, total degree at most eight")
    return stages


def vertex_id(point, axes):
    x, y, z = (point[i] % axes[i] for i in range(3))
    return x+axes[0]*(y+axes[1]*z)


@lru_cache(None)
def _mesh(axes):
    vertices = [[x, y, z] for z in range(axes[2]) for y in range(axes[1]) for x in range(axes[0])]
    records = [{} for _ in range(4)]
    orientations = {}
    for z, y, x in product(range(axes[2]), range(axes[1]), range(axes[0])):
        for order in permutations(range(3)):
            point = [x, y, z]
            lifts = [tuple(point)]
            for axis in order:
                point = list(point)
                point[axis] += 1
                lifts.append(tuple(point))
            entered = tuple(vertex_id(p, axes) for p in lifts)
            tetra = tuple(sorted(entered))
            if len(set(entered)) != 4 or tetra in orientations:
                raise ArithmeticError("native full tetrahedron collapsed or duplicated")
            orientations[tetra] = literal.permutation_sign(order)*literal.permutation_sign(entered)
            positions = dict(zip(entered, lifts))
            for size in range(1, 5):
                for cell in combinations(tetra, size):
                    shift = [positions[cell[0]][a]-vertices[cell[0]][a] for a in range(3)]
                    normalized = [[positions[v][a]-shift[a] for a in range(3)] for v in cell]
                    if cell in records[size-1] and records[size-1][cell] != normalized:
                        raise ArithmeticError("a retained simplex has incompatible integer lifts")
                    records[size-1][cell] = normalized
    levels = [sorted(level) for level in records]
    indices = [{cell: i for i, cell in enumerate(level)} for level in levels]
    simplices = []
    for degree, level in enumerate(levels):
        simplices.append([{"vertices": list(cell), "ordered_lifted_grid": records[degree][cell],
                           "boundary": [[indices[degree-1][cell[:i]+cell[i+1:]], (-1)**i]
                                        for i in range(len(cell))] if degree else []}
                          for cell in level])
    model = {"axes": list(axes), "vertices_grid": vertices, "simplices": simplices,
             "fundamental_chain": [orientations[cell] for cell in levels[3]],
             "orientation": "dx-wedge-dy-wedge-dz", "triangulation": "periodic-Freudenthal-all-six-axis-orders"}
    if signed.chain_apply(boundary_columns(model, 3), model["fundamental_chain"], len(levels[2])) != [0]*len(levels[2]):
        raise ArithmeticError("native oriented tetrahedra do not form the torus fundamental cycle")
    for degree in (2, 3):
        if any(signed.compose_columns(boundary_columns(model, degree-1), boundary_columns(model, degree))):
            raise ArithmeticError("native signed incidence does not square to zero")
    return model


def freudenthal_mesh(axes=DEFAULT_AXES):
    """Unrestricted finite axes >=3; return a caller-owned actual mesh."""
    return deepcopy(_mesh(_axes(axes)))


def cells(model):
    return [[tuple(row["vertices"]) for row in level] for level in model["simplices"]]


def boundary_columns(model, degree):
    if type(degree) is not int or degree not in (1, 2, 3):
        raise ValueError("actual native boundary degrees one through three required")
    return [row["boundary"] for row in model["simplices"][degree]]


def cell_map(source, target, images):
    indices = [{cell: i for i, cell in enumerate(level)} for level in cells(target)]
    maps = []
    for degree, level in enumerate(cells(source)):
        columns = []
        for cell in level:
            entered = tuple(images[v] for v in cell)
            image = tuple(sorted(entered))
            if len(set(entered)) != len(cell) or image not in indices[degree]:
                raise ValueError("native covering map must preserve a full noncollapsed simplex")
            columns.append([[indices[degree][image], literal.permutation_sign(entered)]])
        maps.append(columns)
    return maps


def lattice_cover(axes=DEFAULT_AXES, sheets=(2, 1, 1)):
    """Actual R3/(pM,qN,rK) -> R3/(M,N,K), retaining signs and full lifts."""
    axes, sheets = _axes(axes), _axes(sheets, 1)
    source_axes = tuple(a*s for a, s in zip(axes, sheets))
    target, source = _mesh(axes), _mesh(source_axes)
    images = [vertex_id(point, axes) for point in source["vertices_grid"]]
    projection = cell_map(source, target, images)
    source_cells, target_cells = cells(source), cells(target)
    transfers, receipts = [], []
    degree = prod(sheets)
    expected_sheets = set(product(*(range(v) for v in sheets)))
    for k, level in enumerate(projection):
        transfer = [[] for _ in target_cells[k]]
        rows = [[] for _ in target_cells[k]]
        for source_index, column in enumerate(level):
            target_index, sign = column[0]
            sigma, tau = source_cells[k][source_index], target_cells[k][target_index]
            anchor = next(v for v in sigma if images[v] == tau[0])
            address = [source["vertices_grid"][anchor][a]//axes[a] for a in range(3)]
            transfer[target_index].append([source_index, sign])
            rows[target_index].append({"source_cell": source_index, "sheet": address,
                                       "source_vertices": list(sigma), "ordering_sign": sign})
        if any(len(column) != degree for column in transfer) or any(
                {tuple(row["sheet"]) for row in entries} != expected_sheets for entries in rows):
            raise ArithmeticError("missing, collapsed or colliding full native simplex lifts")
        for tau, entries in zip(target_cells[k], rows):
            vertex_sets = [set(row["source_vertices"]) for row in entries]
            if any(a & b for a, b in combinations(vertex_sets, 2)):
                raise ArithmeticError("distinct full lifts of one simplex share a source vertex")
        transfers.append(transfer)
        receipts.append(rows)
    decks = []
    for address in sorted(expected_sheets):
        translated = [vertex_id([point[a]+address[a]*axes[a] for a in range(3)], source_axes)
                      for point in source["vertices_grid"]]
        decks.append({"sheet": list(address), "cell_columns": cell_map(source, source, translated)})
    for k in (1, 2, 3):
        ds, dt = boundary_columns(source, k), boundary_columns(target, k)
        if signed.compose_columns(dt, projection[k]) != signed.compose_columns(projection[k-1], ds):
            raise ArithmeticError("3D signed projection boundary square failed")
        if signed.compose_columns(ds, transfers[k]) != signed.compose_columns(transfers[k-1], dt):
            raise ArithmeticError("3D signed transfer boundary square failed")
    for k in range(4):
        if signed.compose_columns(projection[k], transfers[k]) != [
                [[i, degree]] for i in range(len(target_cells[k]))]:
            raise ArithmeticError("3D PT is not the integral covering degree")
        deck_sum = [signed.canonical_column({j: sum(value for deck in decks
                           for index, value in deck["cell_columns"][k][i] if index == j)
                           for j in {index for deck in decks for index, _ in deck["cell_columns"][k][i]}})
                    for i in range(len(source_cells[k]))]
        if signed.compose_columns(transfers[k], projection[k]) != deck_sum:
            raise ArithmeticError("3D TP is not the actual signed deck sum")
    if signed.chain_apply(projection[3], source["fundamental_chain"], len(target_cells[3])) != [
            degree*v for v in target["fundamental_chain"]]:
        raise ArithmeticError("3D cover lost dx wedge dy wedge dz orientation")
    return {"target_axes": list(axes), "source_axes": list(source_axes), "sheets": list(sheets), "degree": degree,
            "source": source, "target": target, "vertex_images": images,
            "projection_columns": projection, "transfer_columns": transfers,
            "sheet_receipts": receipts, "deck_maps": decks,
            "_source_cells": source_cells, "_target_cells": target_cells,
            "_target_indices": [{cell: i for i, cell in enumerate(level)} for level in target_cells]}


def interval_geometry(axes=DEFAULT_AXES, stages=DEFAULT_STAGES):
    axes, stages = _axes(axes), _stages(stages)
    dimensions = [axes]
    for stage in stages:
        dimensions.append(tuple(a*s for a, s in zip(dimensions[-1], stage)))
    n = len(stages)
    covers = {(i, j): lattice_cover(dimensions[i], tuple(b//a for a, b in zip(dimensions[i], dimensions[j])))
              for length in range(n+1) for i in range(n-length+1) for j in (i+length,)}
    for i in range(n+1):
        for j in range(i+1, n+1):
            for k in range(i, j+1):
                left, right, direct = covers[i, k], covers[k, j], covers[i, j]
                if left["source"] != right["target"] or right["source"] != direct["source"]:
                    raise ArithmeticError("actual interval carrier mismatch")
                for d in range(4):
                    if signed.compose_columns(left["projection_columns"][d], right["projection_columns"][d]) != direct["projection_columns"][d] or signed.compose_columns(right["transfer_columns"][d], left["transfer_columns"][d]) != direct["transfer_columns"][d]:
                        raise ArithmeticError("signed native interval composition failed")
    return {"axes": axes, "stages": stages, "dimensions": dimensions, "covers": covers,
            "models": [_mesh(dim) for dim in dimensions], "stage_count": n}


def zero(model):
    return {cell: {} for level in cells(model) for cell in level}


def combine(*terms):
    keys = set(terms[0][0])
    if any(set(columns) != keys for columns, _ in terms):
        raise ValueError("native Hom maps must have exactly the same actual input basis")
    return {cell: add(*[(columns[cell], value) for columns, value in terms]) for cell in terms[0][0]}


def hom_boundary(columns, degree):
    return {cell: add((tensor_boundary(chain), 1), (aw.column_boundary(columns, cell), -(-1)**degree))
            for cell, chain in columns.items()}


def map_first(chain, geometry):
    return aw.map_first(chain, geometry["vertex_images"])


def transfer_second(chain, geometry):
    source = geometry["_source_cells"]
    indices = geometry["_target_indices"]
    values = {}
    for (left, right), value in chain.items():
        d = len(right)-1
        for index, sign in geometry["transfer_columns"][d][indices[d][right]]:
            pair = (left, source[d][index])
            values[pair] = values.get(pair, 0)+value*sign
    return add((values, 1))


def action_left(columns, geometry):
    source = cells(geometry["source"])
    return {cell: add(*[(map_first(columns[source[d][index]], geometry), sign)
                       for index, sign in geometry["transfer_columns"][d][i]])
            for d, level in enumerate(cells(geometry["target"])) for i, cell in enumerate(level)}


def action_right(columns, geometry):
    return {cell: transfer_second(chain, geometry) for cell, chain in columns.items()}


def carrier_check(columns, cover, shift):
    source = cells(cover["source"])
    expected_inputs = zero(cover["target"])
    if set(columns) != set(expected_inputs):
        raise ArithmeticError("map omitted or invented native input cells")
    checked = 0
    for d, level in enumerate(cells(cover["target"])):
        for i, tau in enumerate(level):
            lifts = [set(source[d][index]) for index, _ in cover["transfer_columns"][d][i]]
            for (left, right), value in columns[tau].items():
                if type(value) is not int or not value or tuple(sorted(left)) != left or tuple(sorted(right)) != right or len(set(left)) != len(left) or len(set(right)) != len(right):
                    raise ArithmeticError("nonintegral, degenerate or misoriented tensor cell")
                if len(left)+len(right)-2 != d+shift or not set(left) <= set(tau) or sum(set(right) <= sigma for sigma in lifts) != 1:
                    raise ArithmeticError("cross-sheet, wrong-degree or non-simplex-product carrier term")
                checked += 1
    return checked


def cover_homotopy(cover):
    source, target = cells(cover["source"]), cells(cover["target"])
    L, D = {}, {}
    for d, level in enumerate(target):
        for i, tau in enumerate(level):
            lifted_H, diagonal = [], []
            for index, sign in cover["transfer_columns"][d][i]:
                sigma = source[d][index]
                lifted_H.append((map_first(aw.order_homotopy(sigma, cover["vertex_images"]), cover), sign))
                diagonal.append((map_first(aw.diagonal(sigma), cover), sign))
            L[tau] = add(*lifted_H)
            D[tau] = add((add(*diagonal), 1), (transfer_second(aw.diagonal(tau), cover), -1))
    if hom_boundary(L, 1) != D:
        raise ArithmeticError("actual 3D integral AW equation dL+Ld=D failed")
    carrier_check(L, cover, 1)
    carrier_check(D, cover, 0)
    return {"L": L, "D": D}


def carrier_fill(cycle, cover, shift):
    """Fill a degree-shift Hom cycle recursively in each ACTUAL full lift."""
    carrier_check(cycle, cover, shift)
    if any(hom_boundary(cycle, shift).values()):
        raise ArithmeticError("native carrier filler input is not a Hom cycle")
    K = {}
    source = cells(cover["source"])
    for d, level in enumerate(cells(cover["target"])):
        for i, tau in enumerate(level):
            inner = add((cycle[tau], 1), (aw.column_boundary(K, tau), (-1)**(shift+1)))
            if tensor_boundary(inner):
                raise ArithmeticError("recursive native carrier input is not a chain cycle")
            pieces = []
            for index, _ in cover["transfer_columns"][d][i]:
                sigma = source[d][index]
                sheet = {pair: value for pair, value in inner.items() if set(pair[1]) <= set(sigma)}
                anchor = next(v for v in sigma if cover["vertex_images"][v] == tau[0])
                if tensor_boundary(sheet):
                    raise ArithmeticError("a full simplex sheet has a nonzero residual boundary")
                pieces.append((aw.tensor_cone(sheet, tau[0], anchor), 1))
            K[tau] = add(*pieces)
            if tensor_boundary(K[tau]) != inner:
                raise ArithmeticError("integral sheet-local recursive cone equation failed")
    if hom_boundary(K, shift+1) != cycle:
        raise ArithmeticError("recursive higher native Hom equation failed")
    carrier_check(K, cover, shift+1)
    return K


def oriented_bracket(vertices):
    if len(set(vertices)) != len(vertices):
        return None, 0
    return tuple(sorted(vertices)), literal.permutation_sign(vertices)


def minimum_formula(geometry, i, a, b, j):
    """Closed Q formula: -epsilon [m0,m1,m2,m3] tensor sigma."""
    covers, models = geometry["covers"], geometry["models"]
    direct = covers[i, j]
    source = cells(models[j])
    Q, minima = zero(models[i]), []
    for column, tau in enumerate(cells(models[i])[3]):
        for index, epsilon in direct["transfer_columns"][3][column]:
            sigma = source[3][index]
            native_minima, common_minima = [], []
            for stage in (i, a, b, j):
                image = [covers[stage, j]["vertex_images"][v] for v in sigma]
                native = min(image)
                native_minima.append(native)
                common_minima.append(covers[i, stage]["vertex_images"][native])
            bracket, sign = oriented_bracket(tuple(common_minima))
            coefficient = -epsilon*sign
            if coefficient:
                if bracket != tau:
                    raise ArithmeticError("four transported minima are not the actual base tetrahedron")
                Q[tau][tau, sigma] = coefficient
                minima.append({"input_tetrahedron": list(tau), "source_tetrahedron": list(sigma),
                               "stage_native_minima": native_minima, "common_base_minima": common_minima,
                               "lift_sign": epsilon, "tertiary_coefficient": coefficient})
    return Q, minima


def local_gauge(cover, coefficient):
    U = zero(cover["target"])
    tau = cells(cover["target"])[3][0]
    index, _ = cover["transfer_columns"][3][0][0]
    sigma = cells(cover["source"])[3][index]
    if coefficient:
        U[tau] = {(tau, sigma): coefficient}
    carrier_check(U, cover, 3)
    return U


def catalan(n):
    return comb(2*n, n)//(n+1)


def proof_forest(n):
    if type(n) is not int or n < 1:
        raise ValueError("positive literal native stage count required")
    nodes = [{"interval": [i, j], "route_count": catalan(length-1),
              "stage_occurrence": i if length == 1 else -1,
              "splits": [{"split": k, "left": [i, k], "right": [k, j],
                          "left_action": ["B", k, j], "right_action": ["A", i, k]}
                         for k in range(i+1, j)]}
             for length in range(1, n+1) for i in range(n-length+1) for j in (i+length,)]
    return {"schema": "Native3DSecondaryProofForest-v1", "stage_count": n, "root": [0, n],
            "nodes": nodes, "route_count": catalan(n-1), "all_routes_retained": 1}


def enumerate_routes(forest, budget):
    if type(forest) is not dict or forest != proof_forest(forest.get("stage_count")):
        raise ValueError("complete canonical native proof forest required")
    literal.integer(budget, 0, 64)
    if budget < forest["route_count"]:
        raise ValueError("declared route expansion budget is insufficient")
    @lru_cache(None)
    def build(i, j):
        if j == i+1:
            return ({"interval": [i, j], "stage": i},)
        return tuple({"interval": [i, j], "split": k, "left": left, "right": right}
                     for k in range(i+1, j) for left in build(i, k) for right in build(k, j))
    return deepcopy(list(build(*forest["root"])))


def native_chart(geometry, gauge=0):
    if type(gauge) is not int:
        raise ValueError("literal integral local boundary gauge required")
    n, covers = geometry["stage_count"], geometry["covers"]
    primary = {key: cover_homotopy(cover) for key, cover in covers.items()}
    L = {key: data["L"] for key, data in primary.items()}
    W, E, pairs = {}, {}, {}
    U = local_gauge(covers[0, 2], gauge) if n >= 2 else zero(geometry["models"][0])
    for length in range(n+1):
        for i in range(n-length+1):
            j = i+length
            terms = [(action_left(action_right(L[r, r+1], covers[r+1, j]), covers[i, r]), 1)
                     for r in range(i, j)]
            W[i, j] = combine(*terms) if terms else zero(geometry["models"][i])
            E[i, j] = combine((L[i, j], 1), (W[i, j], -1))
            if any(hom_boundary(E[i, j], 1).values()):
                raise ArithmeticError("weighted primary residual is not closed")
            for k in range(i+1, j):
                R = combine((L[i, j], 1), (action_left(L[k, j], covers[i, k]), -1),
                            (action_right(L[i, k], covers[k, j]), -1))
                if any(chain for cell, chain in R.items() if len(cell) < 3):
                    raise ArithmeticError("native canonical primary edge composition is not strict")
                J = carrier_fill(R, covers[i, j], 1)
                canonical = J
                if (i, k, j) == (0, 1, 2) and gauge:
                    J = combine((J, 1), (hom_boundary(U, 3), 1))
                if hom_boundary(J, 2) != R:
                    raise ArithmeticError("declared exact secondary gauge changed its primary boundary")
                pairs[i, k, j] = {"R": R, "J": J, "canonical_J": canonical}
    comparisons = {}
    for i, a, b, j in combinations(range(n+1), 4):
        left = combine((pairs[i, a, j]["J"], 1), (action_left(pairs[a, b, j]["J"], covers[i, a]), 1))
        right = combine((pairs[i, b, j]["J"], 1), (action_right(pairs[i, a, b]["J"], covers[b, j]), 1))
        Omega = combine((left, 1), (right, -1))
        Q = carrier_fill(Omega, covers[i, j], 2)
        canonical_Q, minima = minimum_formula(geometry, i, a, b, j)
        canonical_Omega = combine((pairs[i, a, j]["canonical_J"], 1),
                    (action_left(pairs[a, b, j]["canonical_J"], covers[i, a]), 1),
                    (pairs[i, b, j]["canonical_J"], -1),
                    (action_right(pairs[i, a, b]["canonical_J"], covers[b, j]), -1))
        if hom_boundary(canonical_Q, 3) != canonical_Omega:
            raise ArithmeticError("four-stage minimum formula lost a native tertiary boundary or sign")
        gauge_Q = combine((Q, 1), (canonical_Q, -1))
        if not gauge and Q != canonical_Q:
            raise ArithmeticError("recursive Q disagrees with explicit native minimum formula")
        comparisons[i, a, b, j] = {"left": left, "right": right, "Omega": Omega, "Q": Q,
                                  "canonical_Omega": canonical_Omega, "canonical_Q": canonical_Q,
                                  "gauge_Q": gauge_Q, "distinct_minimum_receipts": minima}
    return {"geometry": geometry, "L": L, "D": {key: data["D"] for key, data in primary.items()},
            "weighted": W, "primary_residual": E, "pairs": pairs, "comparisons": comparisons,
            "gauge": gauge, "gauge_U": U, "forest": proof_forest(n)}


def evaluate_route(tree, chart):
    if type(tree) is not dict or type(tree.get("interval")) is not list or len(tree["interval"]) != 2:
        raise ValueError("literal full binary native interval tree required")
    i, j = tree["interval"]
    n, covers = chart["geometry"]["stage_count"], chart["geometry"]["covers"]
    if any(type(v) is not int for v in (i, j)) or not 0 <= i < j <= n:
        raise ValueError("actual nonempty native interval required")
    if j == i+1:
        if set(tree) != {"interval", "stage"} or type(tree["stage"]) is not int or tree["stage"] != i:
            raise ValueError("native stage occurrence is not a valid atomic leaf")
        return zero(chart["geometry"]["models"][i])
    k = tree.get("split")
    if set(tree) != {"interval", "split", "left", "right"} or type(k) is not int or not i < k < j or type(tree["left"]) is not dict or type(tree["right"]) is not dict or tree["left"].get("interval") != [i, k] or tree["right"].get("interval") != [k, j]:
        raise ValueError("actual native split and both correctly addressed children required")
    left, right = evaluate_route(tree["left"], chart), evaluate_route(tree["right"], chart)
    F = combine((chart["pairs"][i, k, j]["J"], 1), (action_left(right, covers[i, k]), 1),
                (action_right(left, covers[k, j]), 1))
    if hom_boundary(F, 2) != chart["primary_residual"][i, j]:
        raise ArithmeticError("route reconstruction erased a primary residual or outer action")
    carrier_check(F, covers[i, j], 2)
    return F


def fold_fibres(chart, budget):
    forest = chart["forest"]
    if not budget:
        return {"forest": forest, "expanded": False, "routes": [], "fibres": [],
                "all_routes_retained": True, "unexpanded_is_not_no_path": True}
    routes, groups, maps = [], {}, {}
    for tree in enumerate_routes(forest, budget):
        value = evaluate_route(tree, chart)
        key, route_id = map_summary(value)["sha256"], digest(tree)
        if key in maps and value != maps[key]:
            raise ArithmeticError("digest collision cannot identify mathematical proof fibres")
        maps[key] = value
        groups.setdefault(key, []).append(route_id)
        routes.append({"route_id": route_id, "tree": tree, "secondary_sha256": key})
    if len({r["route_id"] for r in routes}) != forest["route_count"]:
        raise ArithmeticError("distinct native proof routes were discarded")
    return {"forest": forest, "expanded": True, "routes": routes,
            "fibres": [{"secondary_sha256": key, "route_ids": ids, "columns": encode_columns(maps[key])}
                       for key, ids in groups.items()], "all_routes_retained": True,
            "all_secondary_maps_equal": len(groups) == 1, "proof_routes_quotiented": False}


def differential(model, degree, values):
    levels = cells(model)
    if degree not in range(4) or len(values) != len(levels[degree]):
        raise ValueError("actual native graded cochain length required")
    if degree == 3:
        return []
    entered = dict(zip(levels[degree], values))
    return [sum((-1)**i*entered[cell[:i]+cell[i+1:]] for i in range(len(cell)))
            for cell in levels[degree+1]]


def cochain_pair(columns, base, p, a, q, b, source, shift):
    n = p+q-shift
    if n not in range(4):
        return []
    if p not in range(4) or q not in range(4):
        return [0]*len(cells(base)[n])
    aa, bb = dict(zip(cells(base)[p], a)), dict(zip(cells(source)[q], b))
    return [sum(value*aa.get(left, 0)*bb.get(right, 0) for (left, right), value in columns[cell].items())
            for cell in cells(base)[n]]


def cochain_identity(columns, boundary, base, source, p, a, q, b, shift):
    pair = lambda C, pp, aa, qq, bb: cochain_pair(C, base, pp, aa, qq, bb, source, shift)
    K = pair(columns, p, a, q, b)
    da, db = differential(base, p, a), differential(source, q, b)
    first, second = pair(columns, p+1, da, q, b), pair(columns, p, a, q+1, db)
    values = cochain_pair(boundary, base, p, a, q, b, source, shift-1)
    dK = differential(base, p+q-shift, K) if p+q-shift in range(4) else [0]*len(values)
    rhs = [u+(-1)**p*v-(-1)**shift*w for u, v, w in zip(first, second, dK)]
    if rhs != values:
        raise ArithmeticError("native nonclosed cochain comparison lost a finite differential jet or Koszul sign")
    return {"values": values, "K": K, "K_da_b": first, "K_a_db": second, "dK": dK,
            "koszul_sign": (-1)**p, "input_differential_sign": -(-1)**shift,
            "full_nonclosed_identity": True}


def fixture(mode="tertiary-comparison", axes=DEFAULT_AXES, stages=DEFAULT_STAGES, gauge=0, route_budget=None):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown native three-dimensional mode")
    axes, stages = _axes(axes), _stages(stages, bounded=True)
    for axis in axes:
        literal.integer(axis, 3, 4)
    literal.integer(gauge, -2, 2)
    if len(stages) < 3:
        raise ValueError("literal 3D comparison pilot needs at least three stage occurrences")
    if route_budget is None:
        route_budget = catalan(len(stages)-1) if mode == "fold-fibres" else 0
    literal.integer(route_budget, 0, 64)
    geometry = _geometry(axes, stages)
    p, q = {"graded-transfer": (1, 2), "tertiary-comparison": (2, 3), "fold-fibres": (3, 3)}[mode]
    base, source = geometry["models"][0], geometry["models"][-1]
    return {"schema": SCHEMA, "baseline": BASELINE, "receiver": OUTPUT_INTERFACE, "mode": mode,
            "axes": list(axes), "stages": [list(stage) for stage in stages], "coefficient": "Z",
            "carrier_models": deepcopy(geometry["models"]), "p": p, "q": q,
            "cochain_a": [(7*i+3) % 13-6 for i in range(len(cells(base)[p]))],
            "cochain_b": [(5*i+2) % 11-5 for i in range(len(cells(source)[q]))],
            "secondary_gauge": gauge, "route_budget": route_budget,
            "orientation": "all-carriers-dx-wedge-dy-wedge-dz",
            "cover_rule": "actual-lattice-inclusions-independent-periodic-Freudenthal-meshes",
            "sheet_rule": "unique-compatible-full-simplex-lifts-with-permutation-signs",
            "primary_rule": "integral-recursive-AW-cone-at-least-target-image-vertex",
            "secondary_rule": "recursive-dJ-Jd=R-in-each-actual-simplex-product",
            "tertiary_rule": "recursive-dQ+Qd=Omega-and-explicit-four-minima-formula",
            "gauge_rule": "J(0,1,2)+=dU+Ud-on-first-native-tetrahedron-and-first-full-lift",
            "fibre_rule": "retain-all-stage-occurrences-all-splits-and-all-distinct-map-fibres",
            "authority": "guarded native written proof plus bounded exact companion",
            "automatic_promotions": 0}


@lru_cache(None)
def _geometry(axes, stages):
    return interval_geometry(axes, stages)


@lru_cache(None)
def _chart(axes, stages, gauge):
    return native_chart(_geometry(axes, stages), gauge)


def analyze(packet):
    literal.literal(packet)
    if type(packet) is not dict or type(packet.get("axes")) is not list or type(packet.get("stages")) is not list:
        raise ValueError("literal native three-dimensional covering input required")
    expected = fixture(packet.get("mode"), packet.get("axes"), packet.get("stages"), packet.get("secondary_gauge"), packet.get("route_budget"))
    variable = {"p", "q", "cochain_a", "cochain_b"}
    if set(packet) != set(expected) or any(packet[key] != value for key, value in expected.items() if key not in variable):
        raise ValueError("changed native carrier, incidence, orientation, choice, coefficient or authority")
    packet = deepcopy(packet)
    p, q = (literal.integer(packet[key], 0, 3) for key in ("p", "q"))
    base, source = packet["carrier_models"][0], packet["carrier_models"][-1]
    for name, model, degree in (("cochain_a", base, p), ("cochain_b", source, q)):
        if type(packet[name]) is not list or len(packet[name]) != len(cells(model)[degree]):
            raise ValueError("one literal integral coefficient per actual entered cell required")
        for value in packet[name]:
            literal.integer(value, -64, 64)
    axes, stages = tuple(packet["axes"]), tuple(tuple(stage) for stage in packet["stages"])
    chart = _chart(axes, stages, packet["secondary_gauge"])
    n, root = len(stages), (0, len(stages))
    a, b = packet["cochain_a"], packet["cochain_b"]
    comparison_receipts = []
    for key, data in chart["comparisons"].items():
        i, _, _, j = key
        receipt = {"segments": list(key), "Omega": map_summary(data["Omega"]), "Q": map_summary(data["Q"]),
                   "canonical_Omega": map_summary(data["canonical_Omega"]), "canonical_Q": map_summary(data["canonical_Q"]),
                   "Omega_columns": encode_columns(data["Omega"]), "Q_columns": encode_columns(data["Q"]),
                   "canonical_chosen_associator_strict": not any(data["canonical_Omega"].values()),
                   "distinct_minimum_receipts": data["distinct_minimum_receipts"],
                   "native_tertiary_equation": True, "global_H6_used": False}
        if (i, j) == root:
            receipt["tertiary_nonclosed_cochain_comparison"] = cochain_identity(data["Q"], data["Omega"], base, source, p, a, q, b, 3)
        comparison_receipts.append(receipt)
    fibres = fold_fibres(chart, packet["route_budget"])
    result = {"interface": OUTPUT_INTERFACE, "profile": packet["mode"], "degrees": [p, q],
              "actual_carrier_dimensions": [list(dim) for dim in chart["geometry"]["dimensions"]],
              "native_cell_counts": [[len(level) for level in cells(model)] for model in chart["geometry"]["models"]],
              "signed_cover_maps": [{"interval": list(key), "degree": cover["degree"],
                   "projection_sha256": digest(cover["projection_columns"]), "transfer_sha256": digest(cover["transfer_columns"]),
                   "full_sheet_receipts_sha256": digest(cover["sheet_receipts"])} for key, cover in chart["geometry"]["covers"].items()],
              "graded_projection": cochain_identity(chart["L"][root], chart["D"][root], base, source, p, a, q, b, 1),
              "primary_residual": {**map_summary(chart["primary_residual"][root]),
                   "columns": encode_columns(chart["primary_residual"][root]),
                   "primary_strict": not any(chart["primary_residual"][root].values())},
              "retained_pairwise_comparisons": [{"interval_split": list(key), "R": map_summary(data["R"]),
                   "J": map_summary(data["J"]), "R_columns": encode_columns(data["R"]), "J_columns": encode_columns(data["J"])}
                   for key, data in chart["pairs"].items()],
              "tertiary_comparisons": comparison_receipts, "proof_fibres": fibres,
              "identity_stage_occurrences": [i for i, stage in enumerate(stages) if prod(stage) == 1],
              "secondary_gauge": packet["secondary_gauge"], "secondary_gauge_U": encode_columns(chart["gauge_U"]),
              "strict_signed_incidence_and_cover_composition": True,
              "local_degree_six_boundary_injective": True, "global_degree_six_boundary_injective": False,
              "arbitrary_cover_receiver": False, "algebraic_cycle_producer": False,
              "standing_hard_gate_discharged": False, "formally_verified": False,
              "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


receive_packet = analyze
execute = analyze


def certificate():
    controls = []
    axes_stages = [(tuple(2 if a == axis else 1 for a in range(3))) for axis in range(3)]
    for order in permutations(range(3)):
        stages = tuple(axes_stages[axis] for axis in order)
        chart = _chart(DEFAULT_AXES, stages, 0)
        comparison = chart["comparisons"][0, 1, 2, 3]
        controls.append({"axis_order": list(order), "stages": [list(stage) for stage in stages],
                         "primary_E": map_summary(chart["primary_residual"][0, 3]),
                         "Omega": map_summary(comparison["Omega"]), "Q": map_summary(comparison["Q"]),
                         "distinct_minimum_receipts": comparison["distinct_minimum_receipts"]})
    return {"schema": "Theory342Native3DCoverEvidence-v1", "baseline": BASELINE,
            "foundation": FOUNDATION, "blind_sha256": BLIND_SHA256,
            "mode_summaries": {mode: analyze(fixture(mode))["analysis"]["result"] for mode in MODES},
            "six_axis_order_controls": controls,
            "repeated_axis_zero_control": analyze(fixture("fold-fibres", stages=((2, 1, 1), (1, 2, 1), (2, 1, 1))))["analysis"]["result"],
            "gauge_control": analyze(fixture("fold-fibres", stages=((2, 1, 1), (1, 2, 1), (2, 1, 1)), gauge=1))["analysis"]["result"],
            "identity_occurrence_control": analyze(fixture("fold-fibres", stages=((1, 1, 1),)*4))["analysis"]["result"],
            "bounds": {"base_axes": [3, 4], "stage_count": [3, 4], "stage_sheet_axes": [1, 2],
                       "total_sheet_degree": [1, 8], "cochain_degrees": [0, 3], "cell_coefficients": [-64, 64],
                       "secondary_gauge": [-2, 2], "route_expansion_budget": [0, 64]},
            "authority": "all-finite-guarded native written proof separate from bounded companion and independent tests",
            "automatic_promotions": 0}


_certificate = certificate


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
