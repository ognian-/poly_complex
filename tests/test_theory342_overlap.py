"""Independent Boolean-cube geometry, integer lifts and signed boundary oracle.

The geometry oracle uses chains of cube corners instead of axis permutations.
The comparison oracle reconstructs AW, L and J without calling runtime maps;
Q is extracted from a boundary coefficient, not from the four-minima formula.
"""
from copy import deepcopy
from functools import lru_cache
from itertools import combinations, permutations, product
import json
import unittest

import theory342_overlap as native


def sign(sequence):
    return -1 if sum(a > b for i, a in enumerate(sequence) for b in sequence[i+1:]) % 2 else 1


def add(*terms):
    values = {}
    for column, scalar in terms:
        for key, coefficient in column.items():
            values[key] = values.get(key, 0)+scalar*coefficient
    return {key: coefficient for key, coefficient in values.items() if coefficient}


def boundary(chain):
    result = {}
    for (left, right), coefficient in chain.items():
        for position in range(len(left)) if len(left) > 1 else ():
            term = (left[:position]+left[position+1:], right)
            result[term] = result.get(term, 0)+(-1)**position*coefficient
        for position in range(len(right)) if len(right) > 1 else ():
            term = (left, right[:position]+right[position+1:])
            result[term] = result.get(term, 0)+(-1)**(len(left)-1+position)*coefficient
    return add((result, 1))


def input_boundary(columns, cell):
    return add(*[(columns[cell[:i]+cell[i+1:]], (-1)**i) for i in range(len(cell))]) if len(cell) > 1 else {}


def hom_boundary(columns, shift):
    return {cell: add((boundary(column), 1), (input_boundary(columns, cell), -(-1)**shift))
            for cell, column in columns.items()}


def left_cone(chain, vertex):
    result = {}
    for (left, right), value in chain.items():
        if vertex not in left:
            term = (tuple(sorted((vertex,)+left)), right)
            result[term] = result.get(term, 0)+sign((vertex,)+left)*value
    return add((result, 1))


def tensor_cone(chain, a, b):
    result = left_cone(chain, a)
    for (left, right), value in chain.items():
        if len(left) == 1 and b not in right:
            term = ((a,), tuple(sorted((b,)+right)))
            result[term] = result.get(term, 0)+sign((b,)+right)*value
    return add((result, 1))


def vid(point, axes):
    return point[0] % axes[0]+axes[0]*(point[1] % axes[1]+axes[1]*(point[2] % axes[2]))


def determinant(columns):
    a, b, c = columns
    return a[0]*(b[1]*c[2]-b[2]*c[1])-b[0]*(a[1]*c[2]-a[2]*c[1])+c[0]*(a[1]*b[2]-a[2]*b[1])


@lru_cache(None)
def geometry(axes):
    records = [{} for _ in range(4)]
    top = {}
    for origin in product(*(range(axis) for axis in axes)):
        corners = {bits: tuple(origin[a]+((bits >> a) & 1) for a in range(3)) for bits in range(8)}
        for first, second in permutations(range(1, 7), 2):
            if first.bit_count() != 1 or second.bit_count() != 2 or first & second != first:
                continue
            positions = [corners[bits] for bits in (0, first, second, 7)]
            entered = tuple(vid(point, axes) for point in positions)
            tetra = tuple(sorted(entered))
            increments = [tuple(positions[i+1][a]-positions[i][a] for a in range(3)) for i in range(3)]
            top[tetra] = determinant(increments)*sign(entered)
            table = dict(zip(entered, positions))
            for size in range(1, 5):
                for face in combinations(tetra, size):
                    root = (face[0] % axes[0], (face[0]//axes[0]) % axes[1], face[0]//(axes[0]*axes[1]))
                    points = tuple(tuple(root[a]+table[v][a]-table[face[0]][a] for a in range(3)) for v in face)
                    if face in records[size-1]:
                        assert records[size-1][face] == points
                    records[size-1][face] = points
    return tuple(tuple(sorted(level)) for level in records), records, top


@lru_cache(None)
def actual_lifts(axes, sheets, cell):
    """Lift target integer coordinates directly, never invert production P."""
    points = geometry(axes)[1][len(cell)-1][cell]
    source_axes = tuple(a*s for a, s in zip(axes, sheets))
    result = []
    for address in product(*(range(axis) for axis in sheets)):
        entered = tuple(vid(tuple(point[a]+address[a]*axes[a] for a in range(3)), source_axes) for point in points)
        result.append((tuple(sorted(entered)), sign(entered)))
    return tuple(result)


def cover_key(cover):
    return tuple(cover["target_axes"]), tuple(cover["sheets"])


def image_table(cover):
    axes, source = tuple(cover["target_axes"]), tuple(cover["source_axes"])
    return [vid((v % source[0], v//source[0] % source[1], v//(source[0]*source[1])), axes)
            for v in range(source[0]*source[1]*source[2])]


def aw(cell, order):
    result = {}
    for cut in range(len(order)):
        front, back = order[:cut+1], order[cut:]
        result[tuple(sorted(front)), tuple(sorted(back))] = sign(order)*sign(front)*sign(back)
    return result


def map_first(chain, images):
    result = {}
    for (left, right), coefficient in chain.items():
        entered = tuple(images[v] for v in left)
        term = (tuple(sorted(entered)), right)
        result[term] = result.get(term, 0)+sign(entered)*coefficient
    return add((result, 1))


@lru_cache(None)
def independent_L(axes, sheets):
    source = tuple(a*s for a, s in zip(axes, sheets))
    images = [vid((v % source[0], v//source[0] % source[1], v//(source[0]*source[1])), axes)
              for v in range(source[0]*source[1]*source[2])]
    @lru_cache(None)
    def H(cell):
        if len(cell) == 1:
            return {}
        entered = tuple(sorted(cell, key=images.__getitem__))
        previous = add(*[(H(cell[:i]+cell[i+1:]), (-1)**i) for i in range(len(cell))])
        cycle = add((aw(cell, cell), 1), (aw(cell, entered), -1), (previous, -1))
        assert not boundary(cycle)
        return tensor_cone(cycle, entered[0], entered[0])
    return {cell: add(*[(map_first(H(sigma), images), coefficient)
                        for sigma, coefficient in actual_lifts(axes, sheets, cell)])
            for level in geometry(axes)[0] for cell in level}


def A(columns, cover):
    axes, sheets = cover_key(cover)
    images = image_table(cover)
    return {cell: add(*[(map_first(columns[sigma], images), coefficient)
                       for sigma, coefficient in actual_lifts(axes, sheets, cell)])
            for level in geometry(axes)[0] for cell in level}


def B(columns, cover):
    axes, sheets = cover_key(cover)
    return {cell: add(*[({(left, sigma): coefficient*value}, 1)
                       for (left, right), value in chain.items()
                       for sigma, coefficient in actual_lifts(axes, sheets, right)])
            for cell, chain in columns.items()}


def combine(*terms):
    return {cell: add(*[(columns[cell], coefficient) for columns, coefficient in terms]) for cell in terms[0][0]}


def independent_J(R):
    result = {}
    for cell in sorted(R, key=lambda face: (len(face), face)):
        inner = add((R[cell], 1), (input_boundary(result, cell), 1))
        assert not boundary(inner)
        assert not any(len(left) == 1 for left, _ in inner)
        result[cell] = left_cone(inner, cell[0])
    assert hom_boundary(result, 2) == R
    return result


def boundary_coefficient_Q(Omega, cover):
    axes, sheets = cover_key(cover)
    result = {cell: {} for level in geometry(axes)[0] for cell in level}
    for tau in geometry(axes)[0][3]:
        for sigma, _ in actual_lifts(axes, sheets, tau):
            coefficient = Omega[tau].get((tau[1:], sigma), 0)
            if coefficient:
                result[tau][tau, sigma] = coefficient
    assert hom_boundary(result, 3) == Omega
    return result


def route_trees(i, j):
    if j == i+1:
        return [{"interval": [i, j], "stage": i}]
    return [{"interval": [i, j], "split": k, "left": left, "right": right}
            for k in range(i+1, j) for left in route_trees(i, k) for right in route_trees(k, j)]


class Native3DCover(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chart = native._chart(native.DEFAULT_AXES, native.DEFAULT_STAGES, 0)
        cls.covers = cls.chart["geometry"]["covers"]

    def test_boolean_cube_oracle_reconstructs_all_faces_lifts_and_orientations(self):
        for axes in ((3, 3, 3), (4, 3, 3), (6, 6, 6)):
            model = native.freudenthal_mesh(axes)
            levels, lifts, top = geometry(axes)
            self.assertEqual(tuple(tuple(level) for level in native.cells(model)), levels)
            self.assertEqual([len(level) for level in levels], [prod_axes*factor for factor in (1, 7, 12, 6)] if (prod_axes := axes[0]*axes[1]*axes[2]) else [])
            for degree, rows in enumerate(model["simplices"]):
                for row in rows:
                    self.assertEqual(tuple(tuple(point) for point in row["ordered_lifted_grid"]), lifts[degree][tuple(row["vertices"])])
            self.assertEqual(model["fundamental_chain"], [top[cell] for cell in levels[3]])
            charges = {}
            for tau, coefficient in top.items():
                for position in range(4):
                    face = tau[:position]+tau[position+1:]
                    charges[face] = charges.get(face, 0)+(-1)**position*coefficient
            self.assertFalse(any(charges.values()))

    def test_signed_full_lifts_reconstructed_from_target_integer_coordinates(self):
        negative = 0
        for cover in self.covers.values():
            axes, sheets = cover_key(cover)
            source = geometry(tuple(cover["source_axes"]))[0]
            for d, level in enumerate(geometry(axes)[0]):
                indices = {cell: i for i, cell in enumerate(source[d])}
                expected = [sorted([indices[sigma], coefficient] for sigma, coefficient in actual_lifts(axes, sheets, tau)) for tau in level]
                self.assertEqual(expected, cover["transfer_columns"][d])
                negative += sum(coefficient < 0 for column in expected for _, coefficient in column)
        self.assertGreater(negative, 0)

    def test_all_interval_L_R_J_reconstructed_without_runtime_comparison_maps(self):
        L = {key: independent_L(*cover_key(cover)) for key, cover in self.covers.items()}
        self.assertEqual(L, self.chart["L"])
        for (i, k, j), data in self.chart["pairs"].items():
            R = combine((L[i, j], 1), (A(L[k, j], self.covers[i, k]), -1), (B(L[i, k], self.covers[k, j]), -1))
            self.assertEqual(data["R"], R)
            self.assertEqual(data["J"], independent_J(R))
            self.assertEqual(hom_boundary(data["J"], 2), R)
            self.assertFalse(any(hom_boundary(R, 1).values()))

    def test_nonzero_canonical_associator_and_tertiary_boundary_oracle(self):
        pairs = self.chart["pairs"]
        Omega = combine((pairs[0, 1, 3]["J"], 1), (A(pairs[1, 2, 3]["J"], self.covers[0, 1]), 1),
                        (pairs[0, 2, 3]["J"], -1), (B(pairs[0, 1, 2]["J"], self.covers[2, 3]), -1))
        data = self.chart["comparisons"][0, 1, 2, 3]
        Q = boundary_coefficient_Q(Omega, self.covers[0, 3])
        self.assertEqual(data["Omega"], Omega)
        self.assertEqual(data["Q"], Q)
        self.assertEqual(Q[(0, 18, 24, 26)], {((0, 18, 24, 26), (86, 87, 93, 129)): -1})
        self.assertEqual(sum(len(column) for column in Omega.values()), 8)
        self.assertEqual(sum(len(column) for column in Q.values()), 1)
        self.assertFalse(any(hom_boundary(Omega, 2).values()))
        self.assertEqual(hom_boundary(Q, 3), Omega)
        self.assertEqual(boundary(Q[(0, 18, 24, 26)]), Omega[(0, 18, 24, 26)])
        self.assertEqual(data["distinct_minimum_receipts"][0]["common_base_minima"], [0, 18, 24, 26])

    def test_all_six_axis_orders_guard_vanishing_and_nonvanishing(self):
        stages = [tuple(2 if a == axis else 1 for a in range(3)) for axis in range(3)]
        outcomes = {}
        for order in permutations(range(3)):
            chart = native._chart(native.DEFAULT_AXES, tuple(stages[a] for a in order), 0)
            data = chart["comparisons"][0, 1, 2, 3]
            self.assertEqual(boundary_coefficient_Q(data["Omega"], chart["geometry"]["covers"][0, 3]), data["Q"])
            outcomes[order] = sum(len(column) for column in data["Q"].values())
            for receipt in data["distinct_minimum_receipts"]:
                self.assertEqual(len(set(receipt["common_base_minima"])), 4)
        self.assertEqual(outcomes, {order: 1 for order in permutations(range(3))})
        repeated = native._chart(native.DEFAULT_AXES, ((2, 1, 1), (1, 2, 1), (2, 1, 1)), 0)
        self.assertFalse(any(repeated["comparisons"][0, 1, 2, 3]["Q"].values()))

    def test_exact_secondary_gauge_is_labeled_and_tertiary_not_fitted(self):
        stages = ((2, 1, 1), (1, 2, 1), (2, 1, 1))
        canonical = native._chart(native.DEFAULT_AXES, stages, 0)
        gauged = native._chart(native.DEFAULT_AXES, stages, 1)
        U = gauged["gauge_U"]
        changed = combine((canonical["pairs"][0, 1, 2]["J"], 1), (hom_boundary(U, 3), 1))
        self.assertEqual(gauged["pairs"][0, 1, 2]["J"], changed)
        self.assertEqual(gauged["pairs"][0, 1, 2]["R"], canonical["pairs"][0, 1, 2]["R"])
        data = gauged["comparisons"][0, 1, 2, 3]
        expected_Q = {cell: add((chain, -1)) for cell, chain in B(U, gauged["geometry"]["covers"][2, 3]).items()}
        self.assertFalse(any(data["canonical_Q"].values()))
        self.assertEqual(data["Q"], expected_Q)
        self.assertTrue(any(data["Omega"].values()))
        self.assertEqual(hom_boundary(expected_Q, 3), data["Omega"])

    def test_folding_keeps_two_distinct_secondary_values_and_complete_proof_fibres(self):
        forest = self.chart["forest"]
        trees = native.enumerate_routes(forest, 2)
        self.assertEqual(trees, route_trees(0, 3))
        values = [native.evaluate_route(tree, self.chart) for tree in trees]
        self.assertNotEqual(values[0], values[1])
        for value in values:
            self.assertEqual(hom_boundary(value, 2), self.chart["primary_residual"][0, 3])
        self.assertEqual(combine((values[0], 1), (values[1], -1)), self.chart["comparisons"][0, 1, 2, 3]["Omega"])
        packed = native.fold_fibres(self.chart, 2)
        self.assertEqual(len(packed["routes"]), 2)
        self.assertEqual(len(packed["fibres"]), 2)
        self.assertFalse(packed["proof_routes_quotiented"])
        self.assertTrue(any(self.chart["primary_residual"][0, 3].values()))
        self.assertEqual(sum(len(chain) for chain in self.chart["primary_residual"][0, 3].values()), 586)
        unexpanded = native.fold_fibres(self.chart, 0)
        self.assertEqual(unexpanded["forest"], packed["forest"])
        self.assertFalse(unexpanded["expanded"])
        with self.assertRaises(ValueError):
            native.enumerate_routes(forest, 1)
        erased = deepcopy(forest)
        erased["nodes"][-1]["splits"].pop()
        with self.assertRaises(ValueError):
            native.enumerate_routes(erased, 2)

    def test_identity_occurrences_keep_all_five_distinct_Catalan_proofs(self):
        chart = native._chart(native.DEFAULT_AXES, ((1, 1, 1),)*4, 0)
        packed = native.fold_fibres(chart, 5)
        self.assertEqual(len(packed["routes"]), 5)
        self.assertEqual(len(packed["fibres"]), 1)
        self.assertEqual(len(packed["fibres"][0]["route_ids"]), 5)
        self.assertEqual(packed["forest"]["stage_count"], 4)
        self.assertEqual([node["stage_occurrence"] for node in packed["forest"]["nodes"] if node["stage_occurrence"] >= 0], [0, 1, 2, 3])
        self.assertFalse(any(chart["primary_residual"][0, 4].values()))
        result = native.analyze(native.fixture("fold-fibres", stages=((1, 1, 1),)*4))["analysis"]["result"]
        self.assertEqual(result["identity_stage_occurrences"], [0, 1, 2, 3])

    def test_every_nonclosed_graded_pair_retains_all_finite_differential_jets(self):
        base, source = self.chart["geometry"]["models"][0], self.chart["geometry"]["models"][-1]
        for p, q in product(range(4), repeat=2):
            a = [(3*i+2) % 7-3 for i in range(len(native.cells(base)[p]))]
            b = [(5*i+1) % 11-5 for i in range(len(native.cells(source)[q]))]
            native.cochain_identity(self.chart["L"][0, 3], self.chart["D"][0, 3], base, source, p, a, q, b, 1)
            for data in self.chart["comparisons"].values():
                native.cochain_identity(data["Q"], data["Omega"], base, source, p, a, q, b, 3)
        packet = native.fixture("tertiary-comparison")
        result = native.analyze(packet)["analysis"]["result"]
        self.assertTrue(result["tertiary_comparisons"][0]["tertiary_nonclosed_cochain_comparison"]["full_nonclosed_identity"])
        self.assertTrue(any(result["tertiary_comparisons"][0]["tertiary_nonclosed_cochain_comparison"]["values"]))
        self.assertTrue(any(result["tertiary_comparisons"][0]["tertiary_nonclosed_cochain_comparison"]["K_da_b"]))
        graded = native.analyze(native.fixture("graded-transfer"))["analysis"]["result"]
        self.assertEqual(graded["degrees"], [1, 2])
        self.assertTrue(any(graded["graded_projection"]["values"]))
        self.assertTrue(any(graded["graded_projection"]["K_da_b"]))

    def test_wrong_hom_sign_wrong_koszul_sign_and_wrong_outer_action_are_detected(self):
        data = self.chart["pairs"][0, 1, 3]
        wrong = {cell: add((boundary(chain), 1), (input_boundary(data["J"], cell), 1)) for cell, chain in data["J"].items()}
        self.assertNotEqual(wrong, data["R"])
        tau = (0, 18, 24, 26)
        Q = self.chart["comparisons"][0, 1, 2, 3]["Q"][tau]
        correct = boundary(Q)
        right_wrong = {term: -value if len(term[0]) == 4 else value for term, value in correct.items()}
        self.assertNotEqual(correct, right_wrong)
        self.assertTrue(boundary(right_wrong))
        terms = self.chart["pairs"][0, 1, 2]["J"]
        self.assertNotEqual(B(terms, self.covers[2, 3]), terms)

    def test_local_top_injection_does_not_mean_global_H6_vanishes(self):
        tau, sigma = (0, 1, 2, 3), (10, 11, 12, 13)
        self.assertEqual(len(boundary({(tau, sigma): 7})), 8)
        self.assertEqual(boundary({(tau, sigma): 7})[(tau[1:], sigma)], 7)
        top = geometry((3, 3, 3))[2]
        global_top = {(left, right): a*b for left, a in top.items() for right, b in top.items()}
        self.assertTrue(global_top)
        self.assertFalse(boundary(global_top))
        bad = deepcopy(self.chart["comparisons"][0, 1, 2, 3]["Q"])
        bad[(0, 18, 24, 26)] = {((0, 18, 24, 26), (0, 1, 2, 3)): 1}
        with self.assertRaises(ArithmeticError):
            native.carrier_check(bad, self.covers[0, 3], 3)

    def test_literal_boundary_rejects_geometry_authority_and_coefficient_mutations(self):
        packet = native.fixture("tertiary-comparison")
        mutations = [("coefficient", "Q"), ("automatic_promotions", 1), ("orientation", "unsigned"),
                     ("secondary_gauge", True), ("p", 4), ("q", 1.0), ("route_budget", -1),
                     ("axes", [2, 3, 3]), ("stages", [[2, 2, 2]]*3)]
        for key, value in mutations:
            entered = deepcopy(packet)
            entered[key] = value
            with self.assertRaises(ValueError, msg=key):
                native.receive_packet(entered)
        for replacement in (True, 0.5, 65):
            entered = deepcopy(packet)
            entered["cochain_a"][0] = replacement
            with self.assertRaises(ValueError):
                native.execute(entered)
        entered = deepcopy(packet)
        entered["carrier_models"][0]["simplices"][3][0]["boundary"][0][1] *= -1
        with self.assertRaises(ValueError):
            native.analyze(entered)
        entered = deepcopy(packet)
        entered["extra"] = 0
        with self.assertRaises(ValueError):
            native.analyze(entered)
        for axes in ((2, 3, 3), (3, True, 3)):
            with self.assertRaises(ValueError):
                native.freudenthal_mesh(axes)


if __name__ == "__main__":
    unittest.main()
