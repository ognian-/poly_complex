"""Independent Boolean4-cube, integral lift, AW and pentagon boundary oracles.

The comparison oracle never calls runtime L/J/Q/S or its minimum formula.
It reconstructs Q on4-inputs recursively and S from a boundary coefficient.
"""
from copy import deepcopy
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod
import json
import unittest

import theory343_overlap as native
from theory316_services import literal as envelope
from theory261_search import ObjectRegistry


def sign(sequence):
    return -1 if sum(a > b for i, a in enumerate(sequence) for b in sequence[i+1:]) % 2 else 1


def add(*terms):
    result = {}
    for chain, coefficient in terms:
        for term, value in chain.items():
            result[term] = result.get(term, 0)+coefficient*value
    return {term: value for term, value in result.items() if value}


def faces(cell):
    return [(cell[:i]+cell[i+1:], (-1)**i) for i in range(len(cell))] if len(cell) > 1 else []


def boundary(chain):
    result = {}
    for (left, right), coefficient in chain.items():
        for face, epsilon in faces(left):
            result[face, right] = result.get((face, right), 0)+epsilon*coefficient
        for face, epsilon in faces(right):
            result[left, face] = result.get((left, face), 0)+(-1)**(len(left)-1)*epsilon*coefficient
    return add((result, 1))


def input_boundary(function, cell):
    return add(*[(function(face), epsilon) for face, epsilon in faces(cell)])


def hom(function, degree, cell):
    return add((boundary(function(cell)), 1), (input_boundary(function, cell), -(-1)**degree))


def left_cone(chain, vertex):
    result = {}
    for (left, right), coefficient in chain.items():
        if vertex not in left:
            entered = (vertex,)+left
            result[tuple(sorted(entered)), right] = result.get((tuple(sorted(entered)), right), 0)+sign(entered)*coefficient
    return add((result, 1))


def cone(chain, a, b):
    result = left_cone(chain, a)
    for (left, right), coefficient in chain.items():
        if len(left) == 1 and b not in right:
            entered = (b,)+right
            term = ((a,), tuple(sorted(entered)))
            result[term] = result.get(term, 0)+sign(entered)*coefficient
    return add((result, 1))


def point(vertex, axes):
    answer = []
    for period in axes:
        answer.append(vertex % period)
        vertex //= period
    return tuple(answer)


def vid(coordinates, axes):
    return sum((coordinates[a] % axes[a])*prod(axes[:a]) for a in range(4))


@lru_cache(None)
def boolean_geometry(axes):
    """Chains of Boolean subsets, not production coordinate permutations."""
    levels, records, orientations = [set() for _ in range(5)], {}, {}
    one = [mask for mask in range(1, 15) if mask.bit_count() == 1]
    two = [mask for mask in range(1, 15) if mask.bit_count() == 2]
    three = [mask for mask in range(1, 15) if mask.bit_count() == 3]
    chains = [(0, a, b, c, 15) for a in one for b in two for c in three if a & b == a and b & c == b]
    for origin in product(*(range(a) for a in axes)):
        for masks in chains:
            positions = [tuple(origin[a]+((mask >> a) & 1) for a in range(4)) for mask in masks]
            entered = tuple(vid(p, axes) for p in positions)
            top = tuple(sorted(entered))
            increments = tuple((masks[k+1] ^ masks[k]).bit_length()-1 for k in range(4))
            orientations[top] = sign(increments)*sign(entered)
            table = dict(zip(entered, positions))
            for size in range(1, 6):
                for cell in combinations(top, size):
                    levels[size-1].add(cell)
                    anchor = point(cell[0], axes)
                    lift = tuple(tuple(anchor[a]+table[v][a]-table[cell[0]][a] for a in range(4)) for v in cell)
                    if cell in records:
                        assert records[cell] == lift
                    records[cell] = lift
    return tuple(tuple(sorted(level)) for level in levels), records, orientations


def integer_lift(cell, axes):
    """Find unit neighbors of the anchor by deck translation, independently."""
    anchor = point(cell[0], axes)
    answer = []
    for vertex in cell:
        coordinates = point(vertex, axes)
        result = []
        for a, c, period in zip(anchor, coordinates, axes):
            options = [c+period*shift for shift in (-1, 0, 1) if abs(c+period*shift-a) <= 1]
            assert len(options) == 1
            result.append(options[0])
        answer.append(tuple(result))
    return tuple(answer)


class Oracle:
    def __init__(self, axes=native.DEFAULT_AXES, stages=native.DEFAULT_STAGES):
        self.dims = [tuple(axes)]
        for stage in stages:
            self.dims.append(tuple(a*s for a, s in zip(self.dims[-1], stage)))
        self.L = lru_cache(None)(self._L)
        self.J = lru_cache(None)(self._J)
        self.Q = lru_cache(None)(self._Q)

    def images(self, i, j):
        return tuple(vid(point(v, self.dims[j]), self.dims[i]) for v in range(prod(self.dims[j])))

    def lifts(self, i, j, cell):
        periods, source = self.dims[i], self.dims[j]
        result = []
        for address in product(*(range(b//a) for a, b in zip(periods, source))):
            entered = tuple(vid(tuple(p[a]+periods[a]*address[a] for a in range(4)), source) for p in integer_lift(cell, periods))
            result.append((tuple(sorted(entered)), sign(entered)))
        return tuple(result)

    def project(self, chain, i, j):
        images, result = self.images(i, j), {}
        for (left, right), coefficient in chain.items():
            entered = tuple(images[v] for v in left)
            term = (tuple(sorted(entered)), right)
            result[term] = result.get(term, 0)+sign(entered)*coefficient
        return add((result, 1))

    def A(self, function, i, k, cell):
        return add(*[(self.project(function(sigma), i, k), coefficient) for sigma, coefficient in self.lifts(i, k, cell)])

    def B(self, chain, k, j):
        return add(*[({(left, sigma): coefficient*epsilon}, 1) for (left, right), coefficient in chain.items()
                     for sigma, epsilon in self.lifts(k, j, right)])

    def diagonal(self, cell, order):
        return {(tuple(sorted(order[:k+1])), tuple(sorted(order[k:]))): sign(order)*sign(order[:k+1])*sign(order[k:])
                for k in range(len(order))}

    def _L(self, i, j, cell):
        images = self.images(i, j)
        @lru_cache(None)
        def H(sigma):
            if len(sigma) == 1:
                return {}
            order = tuple(sorted(sigma, key=images.__getitem__))
            inner = add((self.diagonal(sigma, sigma), 1), (self.diagonal(sigma, order), -1), (input_boundary(H, sigma), -1))
            assert not boundary(inner)
            result = cone(inner, order[0], order[0])
            assert boundary(result) == inner
            return result
        return add(*[(self.project(H(sigma), i, j), epsilon) for sigma, epsilon in self.lifts(i, j, cell)])

    def R(self, i, k, j, cell):
        return add((self.L(i, j, cell), 1), (self.A(lambda sigma: self.L(k, j, sigma), i, k, cell), -1),
                   (self.B(self.L(i, k, cell), k, j), -1))

    def _J(self, i, k, j, cell):
        inner = add((self.R(i, k, j, cell), 1), (input_boundary(lambda face: self.J(i, k, j, face), cell), 1))
        assert not boundary(inner)
        assert not any(len(left) == 1 for left, _ in inner)
        result = left_cone(inner, cell[0])
        assert hom(lambda face: result if face == cell else self.J(i, k, j, face), 2, cell) == self.R(i, k, j, cell)
        return result

    def Omega(self, i, a, b, j, cell):
        return add((self.J(i, a, j, cell), 1), (self.A(lambda sigma: self.J(a, b, j, sigma), i, a, cell), 1),
                   (self.J(i, b, j, cell), -1), (self.B(self.J(i, a, b, cell), b, j), -1))

    def _Q(self, i, a, b, j, cell):
        inner = add((self.Omega(i, a, b, j, cell), 1), (input_boundary(lambda face: self.Q(i, a, b, j, face), cell), -1))
        assert not boundary(inner)
        assert not any(len(left) < 3 for left, _ in inner)
        result = left_cone(inner, cell[0])
        assert boundary(result) == inner
        return result

    def P(self, cell):
        return add((self.A(lambda sigma: self.Q(1, 2, 3, 4, sigma), 0, 1, cell), 1),
                   (self.Q(0, 2, 3, 4, cell), -1), (self.Q(0, 1, 3, 4, cell), 1),
                   (self.Q(0, 1, 2, 4, cell), -1), (self.B(self.Q(0, 1, 2, 3, cell), 3, 4), 1))

    def boundary_coefficient_S(self, cell):
        if len(cell) != 5:
            return {}
        P = self.P(cell)
        result = {(cell, sigma): P[cell[1:], sigma] for sigma, _ in self.lifts(0, 4, cell) if P.get((cell[1:], sigma), 0)}
        assert boundary(result) == P
        return result


class Native4DComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chart = native.Chart()
        cls.top = native.default_cell(cls.chart.models[0])
        cls.checked = native.closure(cls.top)
        cls.oracle = Oracle()

    def test_actual_boolean4_mesh_every_face_lift_boundary_and_orientation(self):
        for axes in ((3, 3, 3, 3), (4, 3, 3, 3)):
            model = native.mesh(axes)
            levels, lifts, top = boolean_geometry(axes)
            self.assertEqual(model["cells"], levels)
            self.assertEqual(tuple(len(level) for level in levels), tuple(prod(axes)*f for f in (1, 15, 50, 60, 24)))
            self.assertEqual(model["fundamental_chain"], tuple(top[cell] for cell in levels[4]))
            for degree, level in enumerate(levels):
                for index, cell in enumerate(level):
                    row = native.cell_record(model, degree, index)
                    self.assertEqual(tuple(tuple(p) for p in row["ordered_lifted_grid"]), lifts[cell])
                    if degree >= 2:
                        twice = {}
                        for face, first in faces(cell):
                            for lower, second in faces(face):
                                twice[lower] = twice.get(lower, 0)+first*second
                        self.assertFalse(any(twice.values()))

    def test_actual_integral_full_lifts_signs_faces_projection_and_composition(self):
        for (i, j), geometry in self.chart.covers.items():
            selected = tuple(sorted(self.chart.covers[i, 4]["images"][v] for v in (518, 519, 525, 561, 777)))
            for cell in native.closure(selected):
                self.assertEqual(tuple((sigma, epsilon) for sigma, epsilon, _ in native.full_lifts(geometry, cell)), self.oracle.lifts(i, j, cell))
                for sigma, epsilon, _ in native.full_lifts(geometry, cell):
                    self.assertEqual(native.project_cell(geometry, sigma), (cell, epsilon))
                    projected = {}
                    for face, coefficient in faces(sigma):
                        image, eps = native.project_cell(geometry, face)
                        projected[image] = projected.get(image, 0)+coefficient*eps
                    self.assertEqual(projected, {face: coefficient*epsilon for face, coefficient in faces(cell)})
                for k in range(i, j+1):
                    composite = []
                    for middle, eps1 in self.oracle.lifts(i, k, cell):
                        composite.extend((sigma, eps1*eps2) for sigma, eps2 in self.oracle.lifts(k, j, middle))
                    self.assertEqual(sorted(composite), sorted(self.oracle.lifts(i, j, cell)))

    def test_independent_full_AW_J_Q4D_and_boundary_coefficient_S(self):
        for cell in self.checked:
            self.assertEqual(self.chart.L(0, 4, cell), self.oracle.L(0, 4, cell))
            for cuts in combinations(range(5), 3):
                if cuts[0] == 0:
                    self.assertEqual(self.chart.J(*cuts, cell), self.oracle.J(*cuts, cell))
            for cuts in combinations(range(5), 4):
                if cuts[0] == 0:
                    self.assertEqual(self.chart.Q(*cuts, cell), self.oracle.Q(*cuts, cell))
            self.assertEqual(self.chart.P(0, 1, 2, 3, 4, cell), self.oracle.P(cell))
            self.assertEqual(self.chart.S(0, 1, 2, 3, 4, cell), self.oracle.boundary_coefficient_S(cell))
        Q = lambda cell: self.chart.Q(0, 1, 2, 4, cell)
        self.assertTrue(input_boundary(Q, self.top))
        self.assertEqual({(len(left)-1, len(right)-1) for left, right in Q(self.top)}, {(3, 4), (4, 3)})

    def test_nonzero_S_all_ten_boundary_terms_and_full_right_minima(self):
        S = self.chart.S(0, 1, 2, 3, 4, self.top)
        sigma = (518, 519, 525, 561, 777)
        self.assertEqual(S, {(self.top, sigma): -1})
        self.assertEqual(len(boundary(S)), 10)
        self.assertEqual(boundary(S), self.chart.P(0, 1, 2, 3, 4, self.top))
        for cuts in combinations(range(5), 4):
            if cuts[0] == 0:
                Q = self.chart.Q(*cuts, self.top)
                right_full = {pair: v for pair, v in Q.items() if len(pair[1]) == 5}
                self.assertEqual(right_full, self.chart.minimum_component(cuts, self.top)[0])
        self.assertEqual(self.chart.minimum_component((0, 1, 2, 3, 4), self.top)[1][0]["common_base_minima"], [0, 54, 72, 78, 80])

    def test_all24_axis_orders_have_actual_nonzero_witness_not_one_selected_cell_guess(self):
        for word in permutations(range(4)):
            stages = tuple(tuple(2 if a == axis else 1 for a in range(4)) for axis in word)
            chart = native.Chart(stages=stages)
            coordinates, entered = [2]*4, [80]
            for axis in reversed(word):
                coordinates[axis] += 1
                entered.append(vid(coordinates, (3, 3, 3, 3)))
            cell = tuple(sorted(entered))
            with self.subTest(word=word):
                S = chart.S(0, 1, 2, 3, 4, cell)
                self.assertEqual(len(S), 1)
                self.assertEqual(S, chart.minimum_component((0, 1, 2, 3, 4), cell)[0])
                self.assertEqual(hom(lambda face: chart.S(0, 1, 2, 3, 4, face), 4, cell), chart.P(0, 1, 2, 3, 4, cell))
                self.assertEqual(len(boundary(S)), 10)

    def test_zero_repeated_and_identity_controls_preserve_occurrences_and_boundary_gauge(self):
        for stages in (((2, 1, 1, 1), (1, 2, 1, 1), (1, 1, 2, 1), (2, 1, 1, 1)), ((1, 1, 1, 1),)*4):
            packet = native.fixture("fold-fibres", stages=stages)
            result = native.analyze(packet)["analysis"]["result"]
            self.assertEqual(result["quaternary_S"]["signed_entries"], 0)
            self.assertEqual(result["pentagon_residual_P"]["signed_entries"], 0)
            self.assertEqual(len(result["coherence"]["routes"]), 5)
            self.assertEqual(len(result["carrier_occurrences"]["occurrences"]), 5)
        identity = ((1, 1, 1, 1),)*4
        result = native.analyze(native.fixture("fold-fibres", stages=identity, gauge=1))["analysis"]["result"]
        self.assertEqual(result["quaternary_S"]["signed_entries"], 1)
        self.assertEqual(result["pentagon_residual_P"]["signed_entries"], 10)
        self.assertEqual(result["primary_residual_E"]["signed_entries"], 0)

    def test_all25_nonclosed_indexed_cochain_degree_pairs_and_nonvacuous_profiles(self):
        base, source = self.chart.models[0], self.chart.models[4]
        for p, q in product(range(5), repeat=2):
            a = native.reconstruct_cochain(native.coefficient_recipe(base, p), base, p)
            b = native.reconstruct_cochain(native.coefficient_recipe(source, q), source, q)
            for degree, function in ((1, lambda cell: self.chart.L(0, 4, cell)), (3, lambda cell: self.chart.Q(0, 1, 2, 4, cell)),
                                     (4, lambda cell: self.chart.S(0, 1, 2, 3, 4, cell))):
                receipt = native.cochain_identity(function, degree, base, source, p, a, q, b, self.checked)
                self.assertTrue(receipt["full_nonclosed_equation_on_addressed_columns"])
        result = native.analyze(native.fixture())["analysis"]["result"]
        row = result["quaternary_nonclosed_cochain_comparison"]["checked_rows"][0]
        self.assertEqual([row[k] for k in ("boundary_value", "K_da_b", "K_a_db", "dK")], [-1, -1, 0, 0])
        folded = native.analyze(native.fixture("fold-fibres"))["analysis"]["result"]
        self.assertEqual(folded["evaluated_S"], [[4, 119, -1]])
        self.assertTrue(folded["quaternary_nonclosed_cochain_comparison"]["above_or_below_native_dimension"])
        graded = native.analyze(native.fixture("graded-transfer"))["analysis"]["result"]
        self.assertEqual(graded["graded_projection"]["checked_rows"][0]["boundary_value"], -130)

    def test_full_pentagon_5routes_5edges_2paths_Sattachment_and_primary_residual(self):
        result = native.analyze(native.fixture("fold-fibres"))["analysis"]["result"]
        coherence = result["coherence"]
        self.assertEqual(len(coherence["routes"]), 5)
        self.assertEqual(len({route["route_id"] for route in coherence["routes"]}), 5)
        self.assertEqual(len(coherence["rotation_edges"]), 5)
        self.assertEqual([group["route_numbers"] for group in coherence["slice_value_groups"]], [[0], [1], [2], [3], [4]])
        self.assertTrue(result["primary_residual_E"]["signed_entries"])
        for tree in native.enumerate_routes(result["proof_forest"], 5):
            F = lambda cell: self.chart.route(tree, cell)
            for cell in self.checked:
                self.assertEqual(hom(F, 2, cell), self.chart.E(0, 4, cell))
        wrong = deepcopy(result["proof_forest"])
        wrong["nodes"][-1]["splits"].pop()
        with self.assertRaises(ValueError):
            native.enumerate_routes(wrong, 5)
        with self.assertRaises(ValueError):
            native.enumerate_routes(result["proof_forest"], 4)
        tree = deepcopy(coherence["routes"][0]["full_global_map_recipe"])
        tree["left"]["left"]["left"]["stage"] = 1
        with self.assertRaises(ValueError):
            self.chart.route(tree, self.top)

    def test_wrong_Hom_Koszul_coefficient_carrier_and_global_acyclicity_controls(self):
        Q = lambda cell: self.chart.Q(0, 1, 2, 4, cell)
        wrong = add((boundary(Q(self.top)), 1), (input_boundary(Q, self.top), -1))
        self.assertNotEqual(wrong, self.chart.Omega(0, 1, 2, 4, self.top))
        wrong_tensor = {}
        for (left, right), coefficient in Q(self.top).items():
            for face, epsilon in faces(left):
                wrong_tensor[face, right] = wrong_tensor.get((face, right), 0)+epsilon*coefficient
            for face, epsilon in faces(right):
                wrong_tensor[left, face] = wrong_tensor.get((left, face), 0)+epsilon*coefficient
        self.assertNotEqual(add((wrong_tensor, 1)), boundary(Q(self.top)))
        S = self.chart.S(0, 1, 2, 3, 4, self.top)
        self.assertNotEqual(boundary(add((S, -1))), self.chart.P(0, 1, 2, 3, 4, self.top))
        hostile = {(self.top, (0, 1, 6, 36, 216)): 1}
        with self.assertRaises(ArithmeticError):
            native.carrier_check(hostile, self.chart.covers[0, 4], self.top, 4)
        # An exact, nonzero global top cycle: check both factor boundaries,
        # retaining the product by recipe rather than Cartesian expansion.
        for model in (self.chart.models[0], self.chart.models[4]):
            total = {}
            for cell, coefficient in zip(model["cells"][4], model["fundamental_chain"]):
                for face, epsilon in faces(cell):
                    total[face] = total.get(face, 0)+coefficient*epsilon
            self.assertFalse(any(total.values()))
            self.assertTrue(any(model["fundamental_chain"]))
            self.assertEqual(len(model["cells"]), 5)

    def test_lossless_occurrence_and_coefficients_under_unchanged_input_envelope(self):
        for mode in native.MODES:
            packet = native.fixture(mode)
            envelope(packet)
            self.assertLess(len(json.dumps(packet).encode()), 1_000_000)
            ObjectRegistry([{"id": "input", "type": native.SCHEMA, "value": packet}], extra_raw_types={native.SCHEMA})
        packet = native.fixture()
        source, q = self.chart.models[4], 4
        full = native.reconstruct_cochain(packet["cochain_b"], source, q)
        self.assertEqual(len(full), 31104)
        self.assertEqual(sum(full), 1)
        packet["cochain_b"] = list(full)
        with self.assertRaises(ValueError):
            envelope(packet)
        values = tuple((5*i+2) % 11-5 for i in range(len(full)))
        chunks = [[start, list(values[start:start+4000])] for start in range(0, len(values), 4000)]
        recipe = native.coefficient_recipe(source, q, "chunks", chunks)
        packet["cochain_b"] = recipe
        envelope(packet)
        self.assertEqual(native.reconstruct_cochain(recipe, source, q), values)
        wrong = deepcopy(recipe)
        wrong["chunks"].pop()
        with self.assertRaises(ValueError):
            native.reconstruct_cochain(wrong, source, q)
        self.assertEqual(native.reconstruct_occurrences(native.occurrence_recipe(self.chart.axes, self.chart.stages), self.chart.axes, self.chart.stages), self.chart.models)

    def test_hostile_recipe_occurrence_orientation_coefficient_and_budget_rejections(self):
        packet = native.fixture()
        for field, value in (("coefficient", "Q"), ("orientation", "reversed"), ("automatic_promotions", 1), ("p", True),
                             ("authority", "proved-by-digest"), ("extra", 0), ("checked_top_cell_index", 1944)):
            wrong = deepcopy(packet)
            wrong[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                native.analyze(wrong)
        for change in ("missing", "reorder", "incidence", "orientation"):
            wrong = deepcopy(packet)
            recipe = wrong["carrier_occurrences"]
            if change == "missing":
                recipe["occurrences"].pop()
            elif change == "reorder":
                recipe["occurrences"].reverse()
            else:
                recipe[change] = "hostile"
            with self.subTest(change=change), self.assertRaises(ValueError):
                native.analyze(wrong)
        for value in (True, 1.0, 65):
            wrong = deepcopy(packet)
            wrong["cochain_b"]["entries"][0][1] = value
            with self.assertRaises(ValueError):
                native.analyze(wrong)
        for field, value in (("degree", 3), ("coefficient_count", 1), ("cell_order", "reverse"), ("extra", 0)):
            wrong = deepcopy(packet)
            wrong["cochain_b"][field] = value
            with self.assertRaises(ValueError):
                native.analyze(wrong)
        with self.assertRaises(ValueError):
            native.fixture(axes=(4, 4, 4, 4))
        with self.assertRaises(ValueError):
            next(self.chart.iter_columns("S", (0, 1, 2, 3, 4), 1))


if __name__ == "__main__":
    unittest.main()
