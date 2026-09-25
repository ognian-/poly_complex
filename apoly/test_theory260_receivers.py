"""Fresh receiver tests, including families and direct independent witness replay."""
from copy import deepcopy
from fractions import Fraction
from itertools import product
import random
import unittest

from theory258_constructors import columns, identity, inverse, matrix, zero
from theory260_receivers import construct


def mul(a, b):
    """Independent list-based matrix multiplication used for nonempty fixtures."""
    return [[sum((Fraction(x)*Fraction(y) for x, y in zip(row, col)), Fraction(0))
             for col in zip(*b)] for row in a]


def standard_filtered(n, indices=None):
    indices = list(range(n+1)) if indices is None else indices
    return {"dimension": n, "filtration": [
        {"index": j, "basis": [[int(i == k) for i in range(n)] for k in range(j)]}
        for j in indices]}


def polynomial_replay(terms, coefficients, x0):
    """Naive formal powers and convolution, separate from receiver primitives."""
    n = len(coefficients)
    def conv(a, b):
        c = [Fraction(0)]*n
        for i in range(n):
            for j in range(n-i):
                c[i+j] += a[i]*b[j]
        return c
    xs = [Fraction(x0)] + [Fraction(0)]*(n-1)
    if n > 1:
        xs[1] = Fraction(1)
    ys = list(map(Fraction, coefficients))
    total = [Fraction(0)]*n
    for i, j, value in terms:
        term = [Fraction(1)] + [Fraction(0)]*(n-1)
        for _ in range(i):
            term = conv(term, xs)
        for _ in range(j):
            term = conv(term, ys)
        total = [a+Fraction(value)*b for a, b in zip(total, term)]
    return total


class FilteredReceiverTests(unittest.TestCase):
    def test_nontrivial_lifts_not_merely_dimension_labels(self):
        source = {"dimension": 2, "filtration": [
            {"index": -2, "basis": [[1, 1]]}, {"index": 3, "basis": [[2, 2], [0, 1]]}]}
        target = {"dimension": 2, "filtration": [
            {"index": -2, "basis": [[1, 0]]}, {"index": 3, "basis": [[3, 0], [1, 1]]}]}
        out = construct("filtered_associated_graded", {
            "coefficient": "Q", "source": source, "target": target, "map": [[2, 1], [-1, 1]]})
        self.assertEqual(out["status"], "constructed")
        self.assertEqual([g["map"] for g in out["associated_graded"]], [[["3"]], [["1"]]])
        self.assertEqual(out["associated_graded"][1]["lower_filtration_coefficients"], [["0"]])
        for g in out["associated_graded"]:
            lhs = mul([[2, 1], [-1, 1]], g["source_representatives"])
            new = mul(g["target_representatives"], g["map"])
            lower = mul(g["target_previous_basis"], g["lower_filtration_coefficients"])
            if g["index"] == 3:
                self.assertEqual(lhs, [[a+b for a, b in zip(x, y)] for x, y in zip(new, lower)])

    def test_filtered_composition_random_conjugated_families(self):
        rng = random.Random(26001)
        for n in range(1, 6):
            for _ in range(7):
                bases = []
                spaces = []
                for _ in range(3):
                    base = matrix([[int(i == j) if i <= j else rng.randrange(-3, 4)
                                    for j in range(n)] for i in range(n)], n, n)
                    bases.append(base)
                    spaces.append({"dimension": n, "filtration": [
                        {"index": j*2-3, "basis": [[str(x) for x in base.column(k)] for k in range(j)]}
                        for j in range(n+1)]})
                upper = [matrix([[rng.randrange(-3, 4) if i <= j else 0
                                  for j in range(n)] for i in range(n)], n, n) for _ in range(2)]
                maps = [bases[j+1]*upper[j]*inverse(bases[j]) for j in (0, 1)]
                payloads = [{"coefficient": "Q", "source": spaces[j], "target": spaces[j+1],
                             "map": maps[j].encoded()} for j in (0, 1)]
                out = construct("filtered_map_composition", {"first": payloads[0], "second": payloads[1]})
                self.assertEqual(out["status"], "constructed")
                for j, g in enumerate(out["associated_graded"][1:]):
                    self.assertEqual(Fraction(g["map"][0][0]), upper[1].data[j][j]*upper[0].data[j][j])

    def test_failure_annihilator_is_a_real_witness(self):
        space = standard_filtered(2)
        out = construct("filtered_associated_graded", {
            "coefficient": "Q", "source": space, "target": space, "map": [[1, 0], [2, 1]]})
        self.assertEqual(out["status"], "obstructed")
        defect = out["obstruction"]
        functional = list(map(Fraction, defect["target_filtration_annihilator"]))
        self.assertEqual(sum(x*y for x, y in zip(functional, [1, 0])), 0)
        self.assertEqual(sum(x*Fraction(y) for x, y in zip(functional, defect["image"])),
                         Fraction(defect["nonzero_value"]))
        self.assertNotEqual(Fraction(defect["nonzero_value"]), 0)

    def test_zero_dimensions_repeated_spaces_and_rank_changes(self):
        a = standard_filtered(0)
        out = construct("filtered_associated_graded", {"coefficient": "Q", "source": a, "target": a, "map": []})
        self.assertEqual(out["associated_graded"][0]["source_rank"], 0)
        b = {"dimension": 1, "filtration": [{"index": 0, "basis": [[1]]}]}
        out = construct("filtered_associated_graded", {"coefficient": "Q", "source": a, "target": b, "map": [[]]})
        self.assertEqual(out["associated_graded"][0]["map"], [[]])

    def test_filtration_hostiles(self):
        a = standard_filtered(2)
        p = {"coefficient": "Q", "source": deepcopy(a), "target": deepcopy(a), "map": [[1, 0], [0, 1]]}
        variants = []
        q = deepcopy(p); q["source"]["filtration"][1]["basis"] = [[1, 0], [2, 0]]; variants.append(q)
        q = deepcopy(p); q["source"]["filtration"][2]["basis"] = [[0, 1]]; variants.append(q)
        q = deepcopy(p); q["source"]["filtration"][2]["index"] = 1; variants.append(q)
        q = deepcopy(p); q["target"]["filtration"][2]["index"] = 4; variants.append(q)
        q = deepcopy(p); q["map"][0][0] = 1.0; variants.append(q)
        q = deepcopy(p); q["map"][0][0] = True; variants.append(q)
        q = deepcopy(p); q["coefficient"] = "Z"; variants.append(q)
        for q in variants:
            self.assertEqual(construct("filtered_associated_graded", q)["status"], "rejected")


class JetReceiverTests(unittest.TestCase):
    def test_square_root_exact_rational_coefficients(self):
        p = {"coefficient": "Q", "terms": [[0, 2, 1], [0, 0, -1], [1, 0, -1]],
             "basepoint": [0, 1], "order": 9}
        out = construct("implicit_polynomial_jet", p)
        expected = [Fraction(1)]
        for k in range(1, 10):
            expected.append(expected[-1]*(Fraction(1, 2)-(k-1))/k)
        self.assertEqual(list(map(Fraction, out["coefficients"])), expected)
        self.assertEqual(polynomial_replay(p["terms"], out["coefficients"], 0), [0]*10)
        self.assertFalse(out["global_branch_claim"])

    def test_general_simple_root_family_and_two_local_branches(self):
        for root, slope, nonlinear in product((-3, 1, 4), (-2, 1, 3), (-1, 0, 2)):
            # F = slope*(y-root) + nonlinear*(y-root)^2 - x - x*y.
            terms = [[0, 1, slope-2*nonlinear*root], [0, 0, nonlinear*root*root-slope*root],
                     [0, 2, nonlinear], [1, 0, -1], [1, 1, -1]]
            out = construct("implicit_polynomial_jet", {
                "coefficient": "Q", "terms": terms, "basepoint": [0, root], "order": 7})
            self.assertEqual(out["status"], "constructed")
            self.assertEqual(Fraction(out["partial_y"]), slope)
            self.assertEqual(polynomial_replay(terms, out["coefficients"], 0), [0]*8)
        outputs = [construct("implicit_polynomial_jet", {"coefficient": "Q",
            "terms": [[0, 2, 1], [0, 0, -1], [1, 0, -1]], "basepoint": [0, root], "order": 5})
            for root in (1, -1)]
        self.assertEqual(list(map(Fraction, outputs[0]["coefficients"])),
                         [-Fraction(x) for x in outputs[1]["coefficients"]])

    def test_nonzero_x_basepoint_and_order_zero(self):
        for order in (0, 1, 6):
            p = {"coefficient": "Q", "terms": [[0, 1, 1], [3, 0, -1]], "basepoint": [2, 8], "order": order}
            out = construct("implicit_polynomial_jet", p)
            self.assertEqual(list(map(Fraction, out["coefficients"])), ([8, 12, 6, 1]+[0]*6)[:order+1])

    def test_reparameterization_really_composes_and_respects_truncation(self):
        out = construct("formal_jet_reparameterization", {
            "coefficient": "Q", "coefficients": [1, 2, 3, 4, 5], "parameter": [0, 2, 1, 0, 0], "order": 4})
        self.assertEqual(list(map(Fraction, out["coefficients"])), [1, 4, 14, 44, 131])
        bad = construct("formal_jet_reparameterization", {
            "coefficient": "Q", "coefficients": [1, 2], "parameter": [1, 0], "order": 1})
        self.assertEqual(bad["status"], "rejected")

    def test_singular_and_nonroot_and_inexact_hostiles(self):
        cases = [([[0, 2, 1], [2, 0, -1]], [0, 0]), ([[0, 2, 1], [1, 0, -1]], [0, 0]),
                 ([[0, 1, 1]], [0, 1]), ([[0, 1, 1.0]], [0, 0]), ([[0, True, 1]], [0, 0])]
        for terms, point in cases:
            out = construct("implicit_polynomial_jet", {"coefficient": "Q", "terms": terms, "basepoint": point, "order": 3})
            self.assertEqual(out["status"], "rejected")


class MultiplicativeReceiverTests(unittest.TestCase):
    def test_multiplicative_not_additive_triangle(self):
        out = construct("multiplicative_graph_descent", {
            "coefficient": "Q*", "vertices": 3, "edges": [[0, 1, 2], [1, 2, 3], [0, 2, 6]]})
        self.assertEqual(out["potential"], ["1", "2", "6"])
        self.assertEqual(out["cycle_products"], ["1"])
        bad = construct("multiplicative_graph_descent", {
            "coefficient": "Q*", "vertices": 3, "edges": [[0, 1, 2], [1, 2, 3], [0, 2, 5]]})
        self.assertEqual(bad["status"], "obstructed")
        self.assertEqual(bad["cycle_products"], ["5/6"])
        self.assertEqual(bad["obstruction"]["edge_exponents"], [-1, -1, 1])

    def test_random_coboundaries_disconnected_loops_and_parallel_edges(self):
        rng = random.Random(26002)
        for n in range(1, 10):
            for _ in range(5):
                potential = [Fraction(rng.choice([-5, -2, 1, 3, 7]), rng.randrange(1, 5)) for _ in range(n)]
                edges = [[rng.randrange(n), rng.randrange(n)] for _ in range(2*n)]
                payload = {"coefficient": "Q*", "vertices": n,
                           "edges": [[u, v, str(potential[v]/potential[u])] for u, v in edges]}
                out = construct("multiplicative_graph_descent", payload)
                self.assertEqual(out["status"], "constructed")
                p = list(map(Fraction, out["potential"]))
                for (u, v), supplied in zip(edges, payload["edges"]):
                    self.assertEqual(p[v]/p[u], Fraction(supplied[2]))
                for component in out["components"]:
                    self.assertEqual(p[min(component)], 1)

    def test_orientation_inverts_not_negates_and_products_cancel(self):
        a = {"coefficient": "Q*", "vertices": 2, "edges": [[0, 1, -2], [1, 0, "-1/2"], [0, 0, 3]]}
        b = {"coefficient": "Q*", "vertices": 2, "edges": [[0, 1, 1], [1, 0, 1], [0, 0, "1/3"]]}
        self.assertEqual(construct("multiplicative_graph_descent", a)["cycle_products"], ["1", "3"])
        out = construct("multiplicative_cocycle_product", {"first": a, "second": b})
        self.assertEqual(out["status"], "constructed")
        self.assertTrue(out["pointwise_product_and_cycle_coordinates_verified"])

    def test_empty_graph_and_guards(self):
        self.assertEqual(construct("multiplicative_graph_descent", {
            "coefficient": "Q*", "vertices": 0, "edges": []})["potential"], [])
        p = {"coefficient": "Q*", "vertices": 1, "edges": [[0, 0, 1]]}
        for value in (0, 1.0, True):
            q = deepcopy(p); q["edges"][0][2] = value
            self.assertEqual(construct("multiplicative_graph_descent", q)["status"], "rejected")
        q = deepcopy(p); q["coefficient"] = "Q"
        self.assertEqual(construct("multiplicative_graph_descent", q)["status"], "rejected")


class GraphTransferTests(unittest.TestCase):
    def test_graph_changing_compatible_restriction(self):
        source = {"vertices": 4, "edges": [[0, 1], [1, 2], [2, 0]]}
        target = {"vertices": 3, "edges": source["edges"]}
        out = construct("graph_cochain_transfer", {"coefficient": "Z", "source": source, "target": target,
            "degree0": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]],
            "degree1": [[1, 0, 0], [0, 1, 0], [0, 0, 1]]})
        self.assertEqual(out["status"], "constructed")
        self.assertTrue(out["strict_forest_compatible"])
        self.assertEqual(out["cochain_homology_map"], [[[1, 0]], [[1]]])

    def test_rotation_obstructs_strict_forest_naturality_but_not_transfer(self):
        graph = {"vertices": 3, "edges": [[0, 1], [1, 2], [2, 0]]}
        rotate = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
        p = {"coefficient": "Z", "source": graph, "target": graph, "degree0": rotate, "degree1": rotate}
        out = construct("graph_cochain_transfer", p)
        self.assertEqual(out["cochain_homology_map"], [[[1]], [[1]]])
        self.assertFalse(out["strict_forest_compatible"])
        composed = construct("graph_transfer_composition", {"first": p, "second": p})
        self.assertTrue(composed["transfer_composition_verified"])
        third = construct("graph_transfer_composition", {"first": composed["native_cochain_map"], "second": p})
        self.assertTrue(third["strict_forest_compatible"])

    def test_homotopic_maps_family_transfer_and_full_witness(self):
        rng = random.Random(26003)
        for n in range(1, 6):
            graph = {"vertices": n, "edges": [[j, j+1] for j in range(n-1)] + [[n-1, 0], [0, 0]]}
            edges = graph["edges"]
            d = matrix([[int(v == head)-int(v == tail) for v in range(n)] for tail, head in edges], len(edges), n, True)
            for _ in range(5):
                k = rng.randrange(-3, 4)
                h = matrix([[rng.randrange(-2, 3) for _ in edges] for _ in range(n)], n, len(edges), True)
                f0 = matrix([[k*int(i == j) for j in range(n)] for i in range(n)], n, n, True) + h*d
                f1 = matrix([[k*int(i == j) for j in range(len(edges))] for i in range(len(edges))], len(edges), len(edges), True) + d*h
                out = construct("graph_cochain_transfer", {"coefficient": "Z", "source": graph, "target": graph,
                    "degree0": f0.encoded(True), "degree1": f1.encoded(True)})
                self.assertEqual(out["cochain_homology_map"], [[[k]], [[k, 0], [0, k]]])
                homotopy = matrix(out["cochain_homotopy_to_split_map"], n, len(edges), True)
                self.assertEqual(f0 + -matrix(out["split_cochain_map"][0], n, n, True), homotopy*d)
                self.assertEqual(f1 + -matrix(out["split_cochain_map"][1], len(edges), len(edges), True), d*homotopy)

    def test_interval_swap_has_no_integral_equivariant_root_projection(self):
        graph = {"vertices": 2, "edges": [[0, 1]]}
        out = construct("graph_cochain_transfer", {"coefficient": "Z", "source": graph, "target": graph,
            "degree0": [[0, 1], [1, 0]], "degree1": [[-1]]})
        self.assertEqual(out["status"], "constructed")
        self.assertFalse(out["strict_forest_compatible"])
        self.assertEqual(out["strict_forest_compatibility_defects"]["projection_degree0"], [[-1, 1]])

    def test_bad_square_empty_graph_and_identity(self):
        graph = {"vertices": 2, "edges": [[0, 1]]}
        out = construct("graph_cochain_transfer", {"coefficient": "Z", "source": graph, "target": graph,
            "degree0": [[1, 0], [0, 1]], "degree1": [[2]]})
        self.assertEqual(out["status"], "obstructed")
        empty = {"vertices": 0, "edges": []}
        out = construct("graph_cochain_transfer", {"coefficient": "Z", "source": empty, "target": empty,
            "degree0": [], "degree1": []})
        self.assertTrue(out["strict_forest_compatible"])


if __name__ == "__main__":
    unittest.main()
