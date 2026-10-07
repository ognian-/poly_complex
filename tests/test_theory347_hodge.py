"""Native cycle identities plus independent determinant/alternating reconstruction."""
from copy import deepcopy
from itertools import combinations, permutations
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory347_hodge as h


def determinant(matrix):
    """Independent Leibniz determinant, without the module's wedge operations."""
    result = h.QI()
    for order in permutations(range(len(matrix))):
        coefficient = h.QI((-1)**sum(order[j] > order[k]
                                    for j in range(len(order))
                                    for k in range(j+1, len(order))))
        for row, column in enumerate(order):
            coefficient *= matrix[row][column]
        result += coefficient
    return result


def alternating_product(forms):
    """Independent insertion-sort exterior multiplication of a list of factors."""
    out = {(): h.ONE}
    for form in forms:
        next_out = {}
        for left, a in out.items():
            for right, b in form.items():
                word = list(left + right)
                if len(word) != len(set(word)):
                    continue
                coefficient = a * b
                for j in range(1, len(word)):
                    k = j
                    while k and word[k-1] > word[k]:
                        word[k-1], word[k] = word[k], word[k-1]
                        coefficient = -coefficient
                        k -= 1
                key = tuple(word)
                next_out[key] = next_out.get(key, h.QI()) + coefficient
        out = {m: c for m, c in next_out.items() if c}
    return out


class NativeCMSurfaceTests(unittest.TestCase):
    def test_exact_surface_period_by_independent_determinant(self):
        rows = [[1, h.I, 0, 0], [1, -h.I, 0, 0],
                [0, 0, 1, h.I], [0, 0, 1, -h.I]]
        self.assertEqual(determinant(rows), h.QI(-4))
        self.assertEqual(h.native_data()["surface_period"], determinant(rows))

    def test_rational_hodge_maps_with_transported_CM_actions(self):
        # Source field multiplication L; source Hodge generator is s*L.
        L = [[0, -1], [1, 0]]
        J = [[0, 1, 0, 0], [-1, 0, 0, 0],
             [0, 0, 0, 1], [0, 0, -1, 0]]
        for s, matrix in zip(h.SIGNS, h.map_matrices()):
            jm = [[sum(J[r][k]*matrix[k][c] for k in range(4))
                   for c in range(2)] for r in range(4)]
            ml = [[sum(matrix[r][k]*s*L[k][c] for k in range(2))
                   for c in range(2)] for r in range(4)]
            self.assertEqual(jm, ml)
            self.assertTrue(all(type(x) is int for row in matrix for x in row))

    def test_all_CM_labels_and_both_conjugate_balances(self):
        self.assertEqual(h.switch_guard(), {"1": 0, "c": 0})
        for s, label, e in zip(h.SIGNS, h.LABELS, h.EPSILON):
            # Transported [i]^* is s*J and has eigenvalue label*i.
            self.assertEqual([s*h.I*e, h.QI(-s)],
                             [label*h.I, label*h.I*(e*h.I)])
            self.assertEqual(h.conjugate(h.omega(0, e)), h.omega(0, -e))
        with self.assertRaises(ValueError):
            h.switch_guard((1, 1, -1, 1))
        with self.assertRaises(ValueError):
            h.switch_guard(labels=(1, -1, 1, -1))

    def test_divisor_classes_by_all_graph_restriction_pairings(self):
        for which in ("identity", "i"):
            # a,b,c,d restrict to a,b,a,b or a,b,-b,a respectively.
            images = {0: h.generator(0), 1: h.generator(1),
                      2: h.generator(0) if which == "identity" else h.scale(h.generator(1), -1),
                      3: h.generator(1) if which == "identity" else h.generator(0)}
            for pair in combinations(range(4), 2):
                basis = {pair: h.ONE}
                rhs = h.top_integral(h.substitute(basis, images), 1)
                lhs = h.top_integral(h.wedge(h.graph_class(0, 1, which), basis), 2)
                self.assertEqual(lhs, rhs, (which, pair))

    def test_each_opposite_label_kernel_is_an_explicit_divisor_span(self):
        for e in (-1, 1):
            pure = h.wedge(h.omega(0, e), h.omega(1, -e))
            r, t, faces = h.divisor_parts(0, 1)
            self.assertEqual(pure, h.add(r, h.scale(t, e*h.I)))
            self.assertEqual(r, h.add(h.graph_class(0, 1, "i"), h.scale(faces, -1)))
            self.assertEqual(t, h.add(h.graph_class(0, 1), h.scale(faces, -1)))

    def test_full_kernel_and_pushforward_independent_alternation(self):
        data = h.native_data()
        self.assertEqual(alternating_product(data["divisor_kernels"]), data["kernel"])
        native_z = alternating_product([h.graph_class(0, 1), h.graph_class(2, 3)])
        all_terms = alternating_product([native_z] + data["divisor_kernels"])
        independently_pushed = {tuple(j-8 for j in m[8:]): c
                                for m, c in all_terms.items()
                                if m[:8] == tuple(range(8))}
        self.assertEqual(independently_pushed, data["pushed"])
        self.assertEqual(independently_pushed, h.scale(data["beta"], -4))

    def test_rational_Chow_parts_and_independent_native_cycle_products(self):
        data = h.native_data()
        self.assertEqual(len(data["direct_real"]), 8)
        self.assertEqual(len(data["direct_imaginary"]), 8)
        self.assertEqual(h.scale(data["pushed_real"], h.Fraction(-1, 4)), data["direct_real"])
        self.assertEqual(h.scale(data["pushed_imaginary"], h.Fraction(-1, 4)), data["direct_imaginary"])
        self.assertTrue(all(not c.im for c in data["pushed_real"].values()))
        self.assertTrue(all(not c.im for c in data["pushed_imaginary"].values()))
        self.assertNotEqual(data["direct_real"], data["direct_imaginary"])
        self.assertTrue(any(c.im for c in data["beta"].values()))
        self.assertEqual(h.conjugate(data["beta"]), data["alpha"])

    def test_wrong_sign_or_zero_surface_period_is_detected(self):
        data = h.native_data()
        wrong = h.product([h.wedge(h.omega(j, 1), h.omega(j+4, -1)) for j in range(4)])
        self.assertNotEqual(h.integrate_old(h.wedge(data["surface_class_z"], wrong)), data["pushed"])
        repeated = h.product([h.omega(0, 1), h.omega(0, 1), h.omega(1, -1), h.omega(1, -1)])
        self.assertEqual(h.top_integral(repeated, 2), h.QI())

    def test_six_swaps_and_output_codimension(self):
        data = h.native_data()
        self.assertEqual(data["swap_count"], 6)
        self.assertEqual(h.codimension_guard()["output_codimension"], 2)
        self.assertTrue(all(len(m) == 8 for m in data["kernel"]))
        self.assertTrue(all(len(m) == 4 for m in data["pushed"]))
        for kwargs in ({"divisor_count": 3}, {"surface_codimension": 1}, {"old_dimension": 8}):
            with self.assertRaises(ValueError):
                h.codimension_guard(**kwargs)

    def test_hostile_complex_period_does_not_supply_rational_maps(self):
        # The independent period formula (-2 i t)^2=-4 t^2 gives -8 for t^2=2.
        self.assertEqual(-4*2, -8)
        for matrix in ([[1, 0], [0, 1]], [[0, 1], [-1, 0]], [[2, 3], [-3, 2]]):
            self.assertTrue(h.rational_hodge_map_guard(matrix))
            self.assertFalse(h.rational_hodge_map_guard(matrix, "sqrt2"))
        self.assertTrue(h.rational_hodge_map_guard([[0, 0], [0, 0]], "sqrt2"))
        with self.assertRaises(TypeError):
            h.rational_hodge_map_guard([[1, 0], [0, 1+0j]], "sqrt2")

    def test_receiver_rejects_changed_geometry_labels_and_type_coercions(self):
        result = h.receive_packet(h.fixture())
        self.assertTrue(result["accepted"])
        self.assertEqual(result["analysis"]["result"]["output_sort"], h.OUTPUT_SORT)
        for field, value in (("automatic_promotions", False), ("automatic_promotions", 1),
                             ("curve", "generic CM abelian variety"), ("kernel_count", 3),
                             ("coefficient", "C"), ("orientation", "unordered"),
                             ("labels", ["1", "c", "1", "c"]),
                             ("types_at_c", h.fixture()["types_at_1"])):
            packet = deepcopy(h.fixture()); packet[field] = value
            with self.assertRaises(ValueError):
                h.receive_packet(packet)
        for value in (1.0, 1+0j, True):
            packet = h.fixture(); packet["rational_maps"][0][0][0] = value
            with self.assertRaises(ValueError):
                h.receive_packet(packet)

    def test_certificate_authority_and_exact_field(self):
        result = h.certificate()
        self.assertEqual(type(result["automatic_promotions"]), int)
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertFalse(result["formal_verification"])
        self.assertTrue(all(result["checks"].values()))
        with self.assertRaises(TypeError):
            h.QI(0.5)


if __name__ == "__main__":
    unittest.main()
