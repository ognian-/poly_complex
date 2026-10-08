"""Actual indexed 4D torus covers, local AW hierarchy and pentagon cells.

The global mesh is constructive. Default executions check the explicitly
addressed simplex closure, not all global Hom columns. The all-finite native
argument is separate in theory343-overlap.md. No digest proves admission.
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

BASELINE = "384ff2f444a2b35aecf5aff5aaba4991aaaea181"
FOUNDATION = "f15b1c50c96c401e3232a5c4019dfb87cc44d49b"
BLIND_SHA256 = "08d580ac227a432459d80010647640d8b9bca596e26296b44239eae7bd98d7b2"
SCHEMA = "NativeFourDimensionalCoverInput"
OUTPUT_INTERFACE = "NativeFourDimensionalCoverComparison"
MODES = ("graded-transfer", "quaternary-comparison", "fold-fibres")
DEFAULT_AXES = (3, 3, 3, 3)
DEFAULT_STAGES = ((1, 1, 1, 2), (1, 1, 2, 1), (1, 2, 1, 1), (2, 1, 1, 1))
CELL_FACTORS = (1, 15, 50, 60, 24)
OCCURRENCE_CELL_BUDGET = 400000
add, tensor_boundary, digest = aw.add, aw.tensor_boundary, signed.digest


def axes_guard(values, minimum=3):
    if type(values) not in (tuple, list) or len(values) != 4 or any(
            type(v) is not int or v < minimum for v in values):
        raise ValueError("four literal integral native axes with their lower bound required")
    return tuple(values)


def stage_guard(values):
    if type(values) not in (tuple, list) or not values:
        raise ValueError("nonempty ordered stage occurrences required")
    return tuple(axes_guard(stage, 1) for stage in values)


def dimensions(axes, stages):
    result = [axes_guard(axes)]
    for stage in stage_guard(stages):
        result.append(tuple(a*s for a, s in zip(result[-1], stage)))
    return tuple(result)


def bounded(axes, stages):
    axes, stages = axes_guard(axes), stage_guard(stages)
    if any(v > 4 for v in axes) or len(stages) != 4 or any(v > 2 for s in stages for v in s) or prod(prod(s) for s in stages) > 16:
        raise ValueError("pilot: base axes3..4, exactly4 stages, sheet axes1..2, degree<=16")
    if 150*sum(prod(dim) for dim in dimensions(axes, stages)) > OCCURRENCE_CELL_BUDGET:
        raise ValueError("declared400000 occurrence-cell construction budget exceeded")
    return axes, stages


def vertex_id(point, axes):
    result, weight = 0, 1
    for value, axis in zip(point, axes):
        result += (value % axis)*weight
        weight *= axis
    return result


def vertex_point(vertex, axes):
    result = []
    for axis in axes:
        result.append(vertex % axis)
        vertex //= axis
    if vertex:
        raise ValueError("vertex outside actual native carrier")
    return tuple(result)


@lru_cache(maxsize=16)
def mesh(axes):
    """All actual cells; coordinates/lifts/boundaries reconstructed by index.

    The cached object is internal. Use cell_record/occurrence_recipe for
    caller-owned data. There are no arbitrary higher-dimensional fake cells.
    """
    axes = axes_guard(axes)
    levels, top = [set() for _ in range(5)], {}
    for origin in product(*(range(a) for a in axes)):
        for order in permutations(range(4)):
            point, entered = list(origin), [vertex_id(origin, axes)]
            for coordinate in order:
                point[coordinate] += 1
                entered.append(vertex_id(point, axes))
            cell = tuple(sorted(entered))
            if len(set(entered)) != 5 or cell in top:
                raise ArithmeticError("native4-simplex collapsed or duplicated")
            top[cell] = literal.permutation_sign(order)*literal.permutation_sign(entered)
            for size in range(1, 6):
                levels[size-1].update(combinations(cell, size))
    levels = tuple(tuple(sorted(level)) for level in levels)
    if tuple(len(level) for level in levels) != tuple(f*prod(axes) for f in CELL_FACTORS):
        raise ArithmeticError("actual4D Freudenthal cell counts differ")
    fundamental_boundary = {}
    for cell, coefficient in top.items():
        for position in range(5):
            face = cell[:position]+cell[position+1:]
            fundamental_boundary[face] = fundamental_boundary.get(face, 0)+(-1)**position*coefficient
    if any(fundamental_boundary.values()):
        raise ArithmeticError("oriented4D torus fundamental chain has nonzero boundary")
    return {"axes": axes, "cells": levels,
            "indices": tuple({cell: i for i, cell in enumerate(level)} for level in levels),
            "fundamental_chain": tuple(top[cell] for cell in levels[4])}


def normalized_lift(model, cell):
    degree = len(cell)-1
    if degree not in range(5) or cell not in model["indices"][degree]:
        raise ValueError("actual sorted native simplex required")
    axes, anchor = model["axes"], vertex_point(cell[0], model["axes"])
    result = []
    for vertex in cell:
        point = vertex_point(vertex, axes)
        differences = []
        for a, b, period in zip(anchor, point, axes):
            residue = (b-a) % period
            if residue not in (0, 1, period-1):
                raise ArithmeticError("native simplex lacks its unique unit-grid lift")
            differences.append(-1 if residue == period-1 else residue)
        result.append(tuple(a+d for a, d in zip(anchor, differences)))
    return tuple(result)


def cell_record(model, degree, index):
    literal.integer(degree, 0, 4)
    literal.integer(index, 0, len(model["cells"][degree])-1)
    cell = model["cells"][degree][index]
    return {"degree": degree, "index": index, "vertices": list(cell),
            "ordered_lifted_grid": [list(p) for p in normalized_lift(model, cell)],
            "boundary": [[model["indices"][degree-1][cell[:i]+cell[i+1:]], (-1)**i]
                         for i in range(len(cell))] if degree else [],
            "orientation_coefficient": model["fundamental_chain"][index] if degree == 4 else 0}


def occurrence_recipe(axes, stages):
    dims = dimensions(axes, stages)
    return {"schema": "Theory343IndexedCarrierOccurrences-v1", "generator": "static-periodic-Freudenthal4-all24",
            "basis_order": "degree-then-lexicographic-sorted-vertex-tuple", "vertex_order": "x+M(y+N(z+K*w))",
            "orientation": "dx-wedge-dy-wedge-dz-wedge-dw", "incidence": "signed-vertex-deletion",
            "lift_rule": "first-ordered-vertex-anchor-and-unique-minus1-zero-plus1-differences",
            "occurrence_count": len(dims),
            "occurrences": [{"occurrence": i, "axes": list(dim), "cell_counts": [f*prod(dim) for f in CELL_FACTORS]}
                            for i, dim in enumerate(dims)]}


def reconstruct_occurrences(recipe, axes, stages):
    literal.literal(recipe)
    if recipe != occurrence_recipe(axes, stages):
        raise ValueError("altered orientation/incidence/occurrence/indexed native carrier recipe")
    # Retain occurrence positions even when several refer to identical meshes.
    return tuple(mesh(dim) for dim in dimensions(axes, stages))


def cover(source, target):
    if any(b % a for a, b in zip(target["axes"], source["axes"])):
        raise ValueError("actual lattice inclusion required")
    return {"source": source, "target": target,
            "sheets": tuple(b//a for a, b in zip(target["axes"], source["axes"])),
            "images": tuple(vertex_id(vertex_point(v, source["axes"]), target["axes"]) for v in range(prod(source["axes"])))}


def project_cell(geometry, cell):
    entered = tuple(geometry["images"][v] for v in cell)
    result = tuple(sorted(entered))
    if len(set(entered)) != len(cell) or result not in geometry["target"]["indices"][len(cell)-1]:
        raise ArithmeticError("cover collapsed or lost an actual native simplex")
    return result, literal.permutation_sign(entered)


def full_lifts(geometry, cell):
    points = normalized_lift(geometry["target"], cell)
    result = []
    for address in product(*(range(a) for a in geometry["sheets"])):
        entered = tuple(vertex_id(tuple(point[a]+address[a]*geometry["target"]["axes"][a] for a in range(4)),
                                  geometry["source"]["axes"]) for point in points)
        sigma, epsilon = tuple(sorted(entered)), literal.permutation_sign(entered)
        if sigma not in geometry["source"]["indices"][len(cell)-1] or project_cell(geometry, sigma) != (cell, epsilon):
            raise ArithmeticError("missing/incorrect signed full native lift")
        result.append((sigma, epsilon, address))
    if len({row[0] for row in result}) != prod(geometry["sheets"]) or any(
            set(a[0]) & set(b[0]) for a, b in combinations(result, 2)):
        raise ArithmeticError("colliding full lifts or non-disjoint sheet vertices")
    return tuple(result)


def map_first(chain, geometry):
    return aw.map_first(chain, geometry["images"])


def transfer_second(chain, geometry):
    return add(*[({(left, sigma): coefficient*epsilon}, 1)
                 for (left, right), coefficient in chain.items()
                 for sigma, epsilon, _ in full_lifts(geometry, right)])


def faces(cell):
    return tuple((cell[:i]+cell[i+1:], (-1)**i) for i in range(len(cell))) if len(cell) > 1 else ()


def closure(cell):
    return tuple(face for size in range(1, len(cell)+1) for face in combinations(cell, size))


def input_boundary(function, cell):
    return add(*[(function(face), sign) for face, sign in faces(cell)])


def hom_column(function, degree, cell):
    return add((tensor_boundary(function(cell)), 1), (input_boundary(function, cell), -(-1)**degree))


def carrier_check(chain, geometry, cell, shift):
    lifts = [set(sigma) for sigma, _, _ in full_lifts(geometry, cell)]
    for (left, right), value in chain.items():
        if type(value) is not int or not value or left != tuple(sorted(set(left))) or right != tuple(sorted(set(right))):
            raise ArithmeticError("nonintegral or misoriented tensor basis term")
        if len(left)+len(right)-2 != len(cell)-1+shift or not set(left) <= set(cell) or sum(set(right) <= sigma for sigma in lifts) != 1:
            raise ArithmeticError("wrong-degree, cross-sheet or non-native product carrier")


class Chart:
    """Exact lazy GLOBAL map recipes; only requested columns are materialized."""
    def __init__(self, axes=DEFAULT_AXES, stages=DEFAULT_STAGES, gauge=0):
        self.axes, self.stages = axes_guard(axes), stage_guard(stages)
        self.models = tuple(mesh(dim) for dim in dimensions(axes, stages))
        self.covers = {(i, j): cover(self.models[j], self.models[i]) for i in range(len(self.models)) for j in range(i, len(self.models))}
        self.checked_addresses, self.gauge = set(), gauge
        # Instance-owned caches: a process-wide bound-method LRU would retain
        # every past Chart and all its carrier data indefinitely.
        self.L = lru_cache(None)(self._L)
        self.J = lru_cache(None)(self._J)
        self.canonical_Q = lru_cache(None)(self._canonical_Q)
        self.S = lru_cache(None)(self._S)

    def mark(self, name, points, cell):
        self.checked_addresses.add((name, tuple(points), len(cell)-1, self.models[points[0]]["indices"][len(cell)-1][cell]))

    def A(self, function, i, k, cell):
        geometry = self.covers[i, k]
        return add(*[(map_first(function(sigma), geometry), epsilon) for sigma, epsilon, _ in full_lifts(geometry, cell)])

    def B(self, chain, k, j):
        return transfer_second(chain, self.covers[k, j])

    def _L(self, i, j, cell):
        self.mark("L", (i, j), cell)
        geometry = self.covers[i, j]
        result = add(*[(map_first(aw.order_homotopy(sigma, geometry["images"]), geometry), epsilon)
                       for sigma, epsilon, _ in full_lifts(geometry, cell)])
        carrier_check(result, geometry, cell, 1)
        return result

    def D(self, i, j, cell):
        geometry = self.covers[i, j]
        return add((add(*[(map_first(aw.diagonal(sigma), geometry), epsilon) for sigma, epsilon, _ in full_lifts(geometry, cell)]), 1),
                   (self.B(aw.diagonal(cell), i, j), -1))

    def R(self, i, k, j, cell):
        return add((self.L(i, j, cell), 1), (self.A(lambda sigma: self.L(k, j, sigma), i, k, cell), -1),
                   (self.B(self.L(i, k, cell), k, j), -1))

    def fill(self, cycle, previous, shift, i, j, cell):
        geometry = self.covers[i, j]
        inner = add((cycle, 1), (input_boundary(previous, cell), (-1)**(shift+1)))
        if tensor_boundary(inner):
            raise ArithmeticError("recursive Hom filler omitted an input-face term")
        result = []
        for sigma, _, _ in full_lifts(geometry, cell):
            sheet = {pair: coefficient for pair, coefficient in inner.items() if set(pair[1]) <= set(sigma)}
            anchor = next(v for v in sigma if geometry["images"][v] == cell[0])
            if tensor_boundary(sheet):
                raise ArithmeticError("sheet-local filler has a nonzero residual boundary")
            result.append((aw.tensor_cone(sheet, cell[0], anchor), 1))
        filled = add(*result)
        if tensor_boundary(filled) != inner:
            raise ArithmeticError("integral carrier cone failed")
        carrier_check(filled, geometry, cell, shift+1)
        return filled

    def _J(self, i, k, j, cell):
        self.mark("J", (i, k, j), cell)
        return self.fill(self.R(i, k, j, cell), lambda face: self.J(i, k, j, face), 1, i, j, cell)

    def Omega(self, i, a, b, j, cell):
        return add((self.J(i, a, j, cell), 1), (self.A(lambda sigma: self.J(a, b, j, sigma), i, a, cell), 1),
                   (self.J(i, b, j, cell), -1), (self.B(self.J(i, a, b, cell), b, j), -1))

    def _canonical_Q(self, i, a, b, j, cell):
        self.mark("Q", (i, a, b, j), cell)
        return self.fill(self.Omega(i, a, b, j, cell), lambda face: self.canonical_Q(i, a, b, j, face), 2, i, j, cell)

    def gauge_V(self, cell):
        root_cell = self.models[0]["cells"][4][0]
        if cell != root_cell or not self.gauge:
            return {}
        sigma = full_lifts(self.covers[0, 3], root_cell)[0][0]
        return {(root_cell, sigma): self.gauge}

    def Q(self, i, a, b, j, cell):
        result = self.canonical_Q(i, a, b, j, cell)
        if (i, a, b, j) == (0, 1, 2, 3) and self.gauge:
            result = add((result, 1), (hom_column(self.gauge_V, 4, cell), 1))
        return result

    def P(self, i, a, b, c, j, cell):
        return add((self.A(lambda sigma: self.Q(a, b, c, j, sigma), i, a, cell), 1),
                   (self.Q(i, b, c, j, cell), -1), (self.Q(i, a, c, j, cell), 1),
                   (self.Q(i, a, b, j, cell), -1), (self.B(self.Q(i, a, b, c, cell), c, j), 1))

    def _S(self, i, a, b, c, j, cell):
        self.mark("S", (i, a, b, c, j), cell)
        return self.fill(self.P(i, a, b, c, j, cell), lambda face: self.S(i, a, b, c, j, face), 3, i, j, cell)

    def minimum_component(self, points, cell):
        i, j, r = points[0], points[-1], len(points)-1
        result, receipts = {}, []
        for sigma, epsilon, address in full_lifts(self.covers[i, j], cell):
            native, common = [], []
            for stage in points:
                minimum = min(self.covers[stage, j]["images"][v] for v in sigma)
                native.append(minimum)
                common.append(self.covers[i, stage]["images"][minimum])
            if len(set(common)) != len(common):
                continue
            bracket = tuple(sorted(common))
            coefficient = (1 if r == 1 else -1)*epsilon*literal.permutation_sign(common)
            result[bracket, sigma] = coefficient
            receipts.append({"input_cell": list(cell), "full_source_cell": list(sigma), "sheet_address": list(address),
                             "stage_native_minima": native, "common_base_minima": common, "lift_sign": epsilon,
                             "bracket_coefficient": coefficient})
        return result, receipts

    def weighted(self, i, j, cell):
        return add(*[(self.A(lambda sigma, r=r: self.B(self.L(r, r+1, sigma), r+1, j), i, r, cell), 1)
                     for r in range(i, j)])

    def E(self, i, j, cell):
        return add((self.L(i, j, cell), 1), (self.weighted(i, j, cell), -1))

    def route(self, tree, cell):
        validate_tree(tree, len(self.stages))
        i, j = tree["interval"]
        if j == i+1:
            return {}
        k = tree["split"]
        return add((self.J(i, k, j, cell), 1), (self.A(lambda sigma: self.route(tree["right"], sigma), i, k, cell), 1),
                   (self.B(self.route(tree["left"], cell), k, j), 1))

    def iter_columns(self, name, points, budget):
        model = self.models[points[0]]
        count = sum(len(level) for level in model["cells"])
        if type(budget) is not int or budget < count:
            raise ValueError("full-column iterator needs an explicit sufficient native column budget")
        function = getattr(self, name)
        for level in model["cells"]:
            for cell in level:
                yield cell, deepcopy(function(*points, cell))


def catalan(n):
    return comb(2*n, n)//(n+1)


def proof_forest(n):
    if type(n) is not int or n < 1:
        raise ValueError("positive literal stage occurrence count required")
    return {"schema": "Theory343SecondaryProofForest-v1", "stage_count": n, "root": [0, n],
            "route_count": catalan(n-1), "all_routes_retained": 1,
            "nodes": [{"interval": [i, j], "stage_occurrence": i if j == i+1 else -1,
                       "route_count": catalan(j-i-1), "splits": [{"split": k, "left": [i, k], "right": [k, j],
                         "left_action": ["B", k, j], "right_action": ["A", i, k]} for k in range(i+1, j)]}
                      for length in range(1, n+1) for i in range(n-length+1) for j in (i+length,)]}


def validate_tree(tree, n):
    if type(tree) is not dict or type(tree.get("interval")) is not list or len(tree["interval"]) != 2:
        raise ValueError("addressed native full binary tree required")
    i, j = tree["interval"]
    if any(type(v) is not int for v in (i, j)) or not 0 <= i < j <= n:
        raise ValueError("actual native stage interval required")
    if j == i+1:
        if set(tree) != {"interval", "stage"} or type(tree["stage"]) is not int or tree["stage"] != i:
            raise ValueError("missing/altered atomic stage occurrence")
        return
    k = tree.get("split")
    if set(tree) != {"interval", "split", "left", "right"} or type(k) is not int or not i < k < j:
        raise ValueError("all native split children required")
    validate_tree(tree["left"], n)
    validate_tree(tree["right"], n)
    if tree["left"]["interval"] != [i, k] or tree["right"]["interval"] != [k, j]:
        raise ValueError("incorrect child interval addresses")


def enumerate_routes(forest, budget):
    if type(forest) is not dict or forest != proof_forest(forest.get("stage_count")):
        raise ValueError("incomplete/altered native proof forest")
    if type(budget) is not int or budget < forest["route_count"] or budget > 64:
        raise ValueError("explicit sufficient route budget<=64 required")
    def build(i, j):
        if j == i+1:
            return [{"interval": [i, j], "stage": i}]
        return [{"interval": [i, j], "split": k, "left": left, "right": right}
                for k in range(i+1, j) for left in build(i, k) for right in build(k, j)]
    return build(*forest["root"])


def coefficient_recipe(model, degree, kind="affine", entries=None):
    result = {"schema": "Theory343IndexedIntegralCochain-v1", "axes": list(model["axes"]), "degree": degree,
              "coefficient_count": len(model["cells"][degree]), "cell_order": "lexicographic-sorted-vertex-tuple", "kind": kind}
    if kind == "affine":
        result.update(multiplier=7, offset=3, modulus=13, center=6)
    elif kind == "sparse":
        result.update(default=0, entries=entries or [])
    elif kind == "chunks":
        result.update(chunks=entries or [])
    else:
        raise ValueError("static indexed coefficient recipe kind required")
    return result


def reconstruct_cochain(recipe, model, degree):
    literal.literal(recipe)
    count = len(model["cells"][degree])
    if type(recipe) is list:
        if len(recipe) != count:
            raise ValueError("one literal coefficient per ordered native cell required")
        return tuple(literal.integer(v, -64, 64) for v in recipe)
    if type(recipe) is not dict:
        raise ValueError("literal cochain or static indexed cochain recipe required")
    kind = recipe.get("kind")
    header = coefficient_recipe(model, degree, kind)
    fixed = {"schema", "axes", "degree", "coefficient_count", "cell_order", "kind"}
    if set(recipe) != set(header) or any(recipe[k] != header[k] for k in fixed):
        raise ValueError("stale/altered coefficient axes, degree, count, order or extra fields")
    if kind == "affine":
        multiplier, offset, modulus, center = (literal.integer(recipe[k], *limits) for k, limits in
            (("multiplier", (-64, 64)), ("offset", (-64, 64)), ("modulus", (1, 129)), ("center", (-64, 64))))
        if -center < -64 or modulus-1-center > 64:
            raise ValueError("indexed affine coefficient range exceeds integral native bounds")
        return tuple((multiplier*i+offset) % modulus-center for i in range(count))
    if kind == "sparse":
        default = literal.integer(recipe["default"], -64, 64)
        values, previous = [default]*count, -1
        if type(recipe["entries"]) is not list:
            raise ValueError("ordered explicit sparse coefficient addresses required")
        for row in recipe["entries"]:
            if type(row) is not list or len(row) != 2:
                raise ValueError("literal coefficient index/value row required")
            index, value = literal.integer(row[0], 0, count-1), literal.integer(row[1], -64, 64)
            if index <= previous:
                raise ValueError("duplicate/reordered sparse coefficient address")
            values[index], previous = value, index
        return tuple(values)
    values = []
    if type(recipe["chunks"]) is not list:
        raise ValueError("indexed coefficient chunks required")
    for row in recipe["chunks"]:
        if type(row) is not list or len(row) != 2 or type(row[0]) is not int or row[0] != len(values) or type(row[1]) is not list or not row[1]:
            raise ValueError("complete contiguous coefficient chunks required")
        values.extend(literal.integer(v, -64, 64) for v in row[1])
        if len(values) > count:
            raise ValueError("coefficient chunks exceed actual native basis")
    if len(values) != count:
        raise ValueError("missing indexed coefficient occurrence")
    return tuple(values)


def default_cell(model):
    # The seam cube is a real native cube; its axis word is independent of
    # the stages. Other axis-order tests request their own actual cell.
    origin, points = [a-1 for a in model["axes"]], []
    points.append(vertex_id(origin, model["axes"]))
    for axis in range(4):
        origin[axis] += 1
        points.append(vertex_id(origin, model["axes"]))
    return tuple(sorted(points))


def fixture(mode="quaternary-comparison", axes=DEFAULT_AXES, stages=DEFAULT_STAGES, gauge=0, route_budget=None):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown native4D mode")
    axes, stages = bounded(axes, stages)
    literal.integer(gauge, -2, 2)
    if route_budget is None:
        route_budget = 5 if mode == "fold-fibres" else 0
    literal.integer(route_budget, 0, 64)
    models = tuple(mesh(dim) for dim in dimensions(axes, stages))
    cell = models[0]["cells"][4][0] if gauge else default_cell(models[0])
    sigma = full_lifts(cover(models[-1], models[0]), cell)[0][0]
    # Locate the lift with five distinct minima rather than assuming first
    # sheet addresses match the nonzero higher comparison.
    if not gauge:
        candidate = tuple(sorted(vertex_id(tuple((axes[a]-1)+(1 if a < k else 0) for a in range(4)), models[-1]["axes"])
                                 for k in range(5)))
        if candidate in models[-1]["indices"][4] and project_cell(cover(models[-1], models[0]), candidate)[0] == cell:
            sigma = candidate
    p, q = {"graded-transfer": (1, 3), "quaternary-comparison": (3, 4), "fold-fibres": (4, 4)}[mode]
    a = coefficient_recipe(models[0], p)
    b = coefficient_recipe(models[-1], q)
    if mode != "graded-transfer":
        acell = cell[1:] if p == 3 else cell
        a = coefficient_recipe(models[0], p, "sparse", [[models[0]["indices"][p][acell], 1]])
        b = coefficient_recipe(models[-1], q, "sparse", [[models[-1]["indices"][q][sigma], 1]])
    return {"schema": SCHEMA, "baseline": BASELINE, "foundation": FOUNDATION, "receiver": OUTPUT_INTERFACE,
            "mode": mode, "axes": list(axes), "stages": [list(s) for s in stages], "carrier_occurrences": occurrence_recipe(axes, stages),
            "coefficient": "Z", "p": p, "q": q, "cochain_a": a, "cochain_b": b,
            "checked_top_cell_index": models[0]["indices"][4][cell], "comparison_gauge": gauge, "route_budget": route_budget,
            "orientation": "all-carriers-dx-wedge-dy-wedge-dz-wedge-dw",
            "cover_rule": "actual-lattice-inclusions-signed-full-simplex-lifts",
            "comparison_rule": "recursive-integral-AW-J-Q-S-with-all-input-faces",
            "scope": "exact-addressed-simplex-closure-not-global-Hom-exhaustion",
            "authority": "guarded-native-written-proof-plus-bounded-exact-local-companion", "automatic_promotions": 0}


def evaluate(chain, base, source, p, a, q, b):
    if p not in range(5) or q not in range(5):
        return 0
    return sum(coefficient*a[base["indices"][p][left]]*b[source["indices"][q][right]]
               for (left, right), coefficient in chain.items() if len(left)-1 == p and len(right)-1 == q)


def cochain_differential(model, degree, values):
    if degree == 4:
        return ()
    return tuple(sum(sign*values[model["indices"][degree][face]] for face, sign in faces(cell)) for cell in model["cells"][degree+1])


def cochain_identity(function, shift, base, source, p, a, q, b, checked):
    da, db = cochain_differential(base, p, a), cochain_differential(source, q, b)
    degree, rows = p+q-shift+1, []
    for cell in checked:
        if len(cell)-1 != degree:
            continue
        boundary_value = evaluate(hom_column(function, shift, cell), base, source, p, a, q, b)
        first = evaluate(function(cell), base, source, p+1, da, q, b)
        second = evaluate(function(cell), base, source, p, a, q+1, db)
        dK = sum(sign*evaluate(function(face), base, source, p, a, q, b) for face, sign in faces(cell))
        if boundary_value != first+(-1)**p*second-(-1)**shift*dK:
            raise ArithmeticError("nonclosed indexed cochain jet lost Hom/Koszul/input sign")
        rows.append({"degree": degree, "cell_index": base["indices"][degree][cell], "vertices": list(cell),
                     "boundary_value": boundary_value, "K_da_b": first, "K_a_db": second, "dK": dK})
    return {"checked_rows": rows, "above_or_below_native_dimension": degree not in range(5),
            "koszul_sign": (-1)**p, "input_differential_sign": -(-1)**shift,
            "all_coefficients_reconstructed": True, "full_nonclosed_equation_on_addressed_columns": True}


def scope_maps(function, checked):
    return {cell: function(cell) for cell in checked}


def summary(columns):
    return {**aw.map_summary(columns), "columns": aw.encode_columns(columns), "complete_global_input_basis": False}


def pentagon(chart, checked):
    leaf = lambda i: {"interval": [i, i+1], "stage": i}
    def join(left, right):
        return {"interval": [left["interval"][0], right["interval"][1]], "split": left["interval"][1], "left": left, "right": right}
    a, b, c, d = (leaf(i) for i in range(4))
    trees = [join(join(join(a, b), c), d), join(join(a, join(b, c)), d), join(a, join(join(b, c), d)),
             join(a, join(b, join(c, d))), join(join(a, b), join(c, d))]
    edge_functions = [lambda cell: chart.B(chart.Q(0, 1, 2, 3, cell), 3, 4),
                      lambda cell: chart.Q(0, 1, 3, 4, cell),
                      lambda cell: chart.A(lambda sigma: chart.Q(1, 2, 3, 4, sigma), 0, 1, cell),
                      lambda cell: chart.Q(0, 2, 3, 4, cell), lambda cell: chart.Q(0, 1, 2, 4, cell)]
    endpoints = [(0, 1), (1, 2), (2, 3), (0, 4), (4, 3)]
    route_maps = [scope_maps(lambda cell, tree=tree: chart.route(tree, cell), checked) for tree in trees]
    edges = []
    for number, (function, (start, finish)) in enumerate(zip(edge_functions, endpoints)):
        for cell in checked:
            if hom_column(function, 3, cell) != add((route_maps[finish][cell], 1), (route_maps[start][cell], -1)):
                raise ArithmeticError("addressed pentagon rotation lost its outer native action")
        edges.append({"edge": number, "source_route": start, "target_route": finish, "Q": summary(scope_maps(function, checked))})
    upper = scope_maps(lambda cell: add(*[(edge_functions[k](cell), 1) for k in (0, 1, 2)]), checked)
    lower = scope_maps(lambda cell: add(*[(edge_functions[k](cell), 1) for k in (3, 4)]), checked)
    groups = []
    for number, columns in enumerate(route_maps):
        existing = next((group for group in groups if group["value"] == columns), None)
        if existing is None:
            groups.append({"value": columns, "routes": [number]})
        else:
            existing["routes"].append(number)
    return {"routes": [{"route_number": n, "route_id": digest(tree), "full_global_map_recipe": tree,
                        "addressed_secondary_map": summary(route_maps[n])} for n, tree in enumerate(trees)],
            "rotation_edges": edges, "upper_path": summary(upper), "lower_path": summary(lower),
            "slice_value_groups": [{"route_numbers": group["routes"], "addressed_value": summary(group["value"])} for group in groups],
            "slice_equality_is_not_full_map_equality": True, "all_five_routes_retained": True,
            "pentagon_attached_by_S_not_quotiented": True}


def analyze(packet):
    # Same operational envelope as shared services, without modifying it.
    from theory316_services import literal as envelope
    envelope(packet)
    literal.literal(packet)
    if type(packet) is not dict:
        raise ValueError("literal indexed native4D input required")
    expected = fixture(packet.get("mode"), packet.get("axes"), packet.get("stages"), packet.get("comparison_gauge"), packet.get("route_budget"))
    variable = {"p", "q", "cochain_a", "cochain_b", "checked_top_cell_index"}
    if set(packet) != set(expected) or any(packet[k] != v for k, v in expected.items() if k not in variable):
        raise ValueError("altered coefficient, orientation, native occurrence, rule, authority or promotion")
    axes, stages = tuple(packet["axes"]), tuple(tuple(s) for s in packet["stages"])
    models = reconstruct_occurrences(packet["carrier_occurrences"], axes, stages)
    p, q = (literal.integer(packet[k], 0, 4) for k in ("p", "q"))
    a, b = reconstruct_cochain(packet["cochain_a"], models[0], p), reconstruct_cochain(packet["cochain_b"], models[-1], q)
    index = literal.integer(packet["checked_top_cell_index"], 0, len(models[0]["cells"][4])-1)
    top, chart = models[0]["cells"][4][index], Chart(axes, stages, packet["comparison_gauge"])
    checked = closure(top)
    L, J = lambda cell: chart.L(0, 4, cell), lambda cell: chart.J(0, 1, 4, cell)
    Q, S = lambda cell: chart.Q(0, 1, 2, 4, cell), lambda cell: chart.S(0, 1, 2, 3, 4, cell)
    for cell in checked:
        if hom_column(L, 1, cell) != chart.D(0, 4, cell) or hom_column(J, 2, cell) != chart.R(0, 1, 4, cell):
            raise ArithmeticError("native AW/secondary addressed identity failed")
        if hom_column(Q, 3, cell) != chart.Omega(0, 1, 2, 4, cell) or hom_column(S, 4, cell) != chart.P(0, 1, 2, 3, 4, cell):
            raise ArithmeticError("native4D Q or pentagon S equation failed")
        formula, _ = chart.minimum_component((0, 1, 2, 3, 4), cell)
        if chart.gauge:
            formula = add((formula, 1), (chart.B(chart.gauge_V(cell), 3, 4), 1))
        if S(cell) != formula:
            raise ArithmeticError("recursive S disagrees with signed5-minimum formula/gauge")
    coherence = pentagon(chart, checked)
    forest = proof_forest(4)
    if packet["route_budget"]:
        routes = enumerate_routes(forest, packet["route_budget"])
        if {digest(t) for t in routes} != {r["route_id"] for r in coherence["routes"]}:
            raise ArithmeticError("pentagon omitted an actual Catalan proof route")
    Smap, Pmap = scope_maps(S, checked), scope_maps(lambda cell: chart.P(0, 1, 2, 3, 4, cell), checked)
    result = {"interface": OUTPUT_INTERFACE, "profile": packet["mode"], "degrees": [p, q],
              "carrier_occurrences": deepcopy(packet["carrier_occurrences"]), "checked_scope": {"top_cell_index": index,
                "top_cell": list(top), "closure_cell_addresses": [[len(cell)-1, models[0]["indices"][len(cell)-1][cell]] for cell in checked],
                "closure_cell_count": len(checked), "global_Hom_exhaustion": False},
              "native_top_cell_record": cell_record(models[0], 4, index),
              "L": summary(scope_maps(L, checked)), "D": summary(scope_maps(lambda cell: chart.D(0, 4, cell), checked)),
              "primary_residual_E": summary(scope_maps(lambda cell: chart.E(0, 4, cell), checked)),
              "quaternary_S": summary(Smap), "pentagon_residual_P": summary(Pmap),
              "distinct_minimum_receipts": chart.minimum_component((0, 1, 2, 3, 4), top)[1],
              "graded_projection": cochain_identity(L, 1, models[0], models[-1], p, a, q, b, checked),
              "quaternary_nonclosed_cochain_comparison": cochain_identity(S, 4, models[0], models[-1], p, a, q, b, checked),
              "evaluated_S": [[len(cell)-1, models[0]["indices"][len(cell)-1][cell], evaluate(S(cell), models[0], models[-1], p, a, q, b)]
                              for cell in checked if len(cell)-1 == p+q-4],
              "proof_forest": forest, "coherence": coherence, "route_expansion_requested": bool(packet["route_budget"]),
              "materialized_column_addresses": [[name, list(points), degree, cell_index] for name, points, degree, cell_index in sorted(chart.checked_addresses)],
              "costs": {"occurrence_cell_count": 150*sum(prod(m["axes"]) for m in models),
                "unique_materialized_mesh_cell_count": sum(sum(len(level) for level in model["cells"]) for model in {id(m): m for m in models}.values()),
                "source_total_cells": sum(len(level) for level in models[-1]["cells"]),
                "reconstructed_coefficient_counts": [len(a), len(b)], "materialized_global_Hom_matrices": 0},
              "local_degree_eight_boundary_injective": True, "global_degree_eight_boundary_injective": False,
              "global_H8_control": {"recipe": "tensor-product-of-two-oriented-native-fundamental4-chains", "coefficient_rule": "product-of-retained-signed-top-coefficients",
                "nonzero_terms": len(models[0]["cells"][4])*len(models[-1]["cells"][4]), "boundary_zero_from_two_factor_cycles": True,
                "no_degree_nine_native_chains": True, "materialized": False},
              "all_finite_written_proof_separate_from_execution_slice": True, "arbitrary_cover_receiver": False,
              "formally_verified": False, "algebraic_cycle_producer": False, "standing_hard_gate_discharged": False, "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": deepcopy(packet), "result": result},
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


receive_packet = analyze
execute = analyze


def certificate():
    return {"schema": "Theory343Native4DEvidence-v1", "baseline": BASELINE, "foundation": FOUNDATION,
            "blind_sha256": BLIND_SHA256, "mode_summaries": {mode: analyze(fixture(mode))["analysis"]["result"] for mode in MODES},
            "bounds": {"base_axes": [3, 4], "stage_occurrences": 4, "stage_sheet_axes": [1, 2], "total_degree": [1, 16],
              "occurrence_cells": OCCURRENCE_CELL_BUDGET, "coefficient_range": [-64, 64], "cochain_degrees": [0, 4], "route_budget": [0, 64]},
            "authority": "native-written-proof-and-explicitly-bounded-exact-local-companion", "automatic_promotions": 0}


_certificate = certificate


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
