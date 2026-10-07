"""Independent incidence/sign reconstruction and hostile Theory347 controls."""
from copy import deepcopy
from fractions import Fraction
from itertools import combinations, product
import unittest

import theory347_primary as n


POINTS = tuple(product(range(3), repeat=4))
POINT_INDEX = {point: i for i, point in enumerate(POINTS)}
AXES = tuple(tuple(combinations(range(4), degree)) for degree in range(4))


def independent_faces(degree, address):
    origin, axis_index = divmod(address, len(AXES[degree]))
    vertex, axes = POINTS[origin], AXES[degree][axis_index]
    result = {}
    for k, axis in enumerate(axes):
        face = axes[:k] + axes[k + 1:]
        successor = tuple((value + int(i == axis)) % 3 for i, value in enumerate(vertex))
        for point, coefficient in ((successor, (-1) ** k), (vertex, -(-1) ** k)):
            index = len(AXES[degree - 1]) * POINT_INDEX[point] + AXES[degree - 1].index(face)
            result[index] = result.get(index, 0) + coefficient
    return {address: value for address, value in result.items() if value}


def independent_delta(degree, f):
    result = {}
    for address in range(n.cubical.CELL_COUNTS[degree + 1]):
        value = sum(coefficient * f.get(index, 0)
                    for index, coefficient in independent_faces(degree + 1, address).items())
        if value:
            result[address] = value
    return result


def independent_exterior_product(left, right, characteristic=0):
    # List-word reduction instead of the implementation's exponent formula.
    result = {}
    for (a, b), c in left.items():
        for (d, e), f in right.items():
            word = [0] * a + [1] * b + [0] * d + [1] * e
            if word.count(0) > 1 or word.count(1) > 1:
                continue
            parity = sum(word[i] > word[j] for i in range(len(word)) for j in range(i + 1, len(word)))
            key = (word.count(0), word.count(1))
            value = result.get(key, 0) + (-1) ** parity * c * f
            result[key] = value % characteristic if characteristic else Fraction(value)
    return {key: value for key, value in result.items() if value}


def independent_left_map(d, vector, characteristic=0):
    result = []
    for row in d:
        terms = {}
        for coefficient, entry in zip(vector, row):
            for key, value in independent_exterior_product(coefficient, entry, characteristic).items():
                total = terms.get(key, 0) + value
                terms[key] = total % characteristic if characteristic else total
        result.append({key: value for key, value in terms.items() if value})
    return result


class IntegralDual(unittest.TestCase):
    def test_actual_signed_dual_and_two_nonzero_integral_coboundary_corrections(self):
        for degree in (1, 2):
            f, witness = n.correction_fixture(degree)
            result = n.integral_correction(degree, f, witness)
            df = independent_delta(degree, f)
            self.assertTrue(df)
            self.assertEqual(df, independent_delta(degree, witness))
            self.assertEqual(df, independent_delta(degree, result["corrected_integral_cochain"]))
            self.assertTrue(all(type(v) is int for v in result["corrected_integral_cochain"].values()))
            self.assertEqual(result["bound"], Fraction(degree) + Fraction(1, 2 * 3 ** degree))
            self.assertLessEqual(result["error"], result["bound"])
            self.assertFalse(independent_delta(degree, result["flat_lift"]))
            self.assertEqual(independent_delta(degree - 1, result["quotient_primitive"]),
                             {address: -value for address, value in result["zero_period_cocycle"].items()})
            self.assertEqual(result["four_cells_adjoined"], 0)
        for degree in (1, 2, 3):
            for address, column in enumerate(n.boundary_columns(degree)):
                self.assertEqual(column, independent_faces(degree, address))

    def test_sharp_lifting_volume_via_independent_primitive_torus_evaluation(self):
        for degree in (1, 2):
            axes = AXES[degree][0]
            cochain = n.flat_cochain(degree, {axes: Fraction(1, 2)})
            cycle = []
            for position in product(range(3), repeat=degree):
                point = tuple(position[axes.index(axis)] if axis in axes else 0 for axis in range(4))
                cycle.append(len(AXES[degree]) * POINT_INDEX[point] + AXES[degree].index(axes))
            self.assertEqual(len(cycle), 3 ** degree)
            self.assertEqual(sum(cochain.get(i, 0) for i in cycle), Fraction(1, 2))
            self.assertEqual(n.inf_norm(cochain), Fraction(1, 2 * len(cycle)))
            self.assertFalse(independent_delta(degree, cochain))
            # Half period mod Z has distance1/2 from every integer period.
            self.assertEqual(min(abs(Fraction(1, 2) + winding) for winding in range(-3, 4)), Fraction(1, 2))

    def test_integral_witness_nonliftable_and_degree_three_guards(self):
        for witness in ([0], [1], [-1], [100]):
            with self.assertRaisesRegex(ValueError, "integral-valued"):
                n.validate_integral_witness([[2]], [Fraction(1, 2)], witness)
        self.assertEqual(n.validate_integral_witness([[2]], [Fraction(3)], [3]), [6])
        f, witness = n.correction_fixture(2)
        invalid = dict(witness)
        invalid[0] = invalid.get(0, 0) + 1
        with self.assertRaisesRegex(ValueError, "witness"):
            n.integral_correction(2, f, invalid)
        with self.assertRaises(ValueError):
            n.integral_correction(3, {}, {})
        with self.assertRaises(ValueError):
            n.delta(3, {})
        with self.assertRaises(ValueError):
            n.cochain_guard(1, {0: 0.5})
        with self.assertRaises(ValueError):
            n.cochain_guard(1, {0: True})


class ExteriorSyzygies(unittest.TestCase):
    def test_independent_left_signs_compositions_and_square_relations(self):
        d1, d2, d3 = n.exterior_differentials()
        for characteristic in (0, 2, 3, 5):
            for left, right in product(n.EXTERIOR_BASIS, repeat=2):
                expected = independent_exterior_product({left: 1}, {right: 1}, characteristic)
                self.assertEqual(n.polynomial_multiply({left: 1}, {right: 1}, characteristic, exterior=True), expected)
            for earlier, later in ((d1, d2), (d2, d3)):
                for column in zip(*later):
                    for basis in n.EXTERIOR_BASIS:
                        vector = [independent_exterior_product({basis: 1}, value, characteristic) for value in column]
                        self.assertFalse(any(independent_left_map(earlier, vector, characteristic)))
            receipt = n.exterior_certificate(characteristic)
            self.assertEqual(receipt["image_ranks"], [3, 5, 7])
            self.assertEqual(receipt["exact_at_free_ranks"], [2, 3])
            self.assertFalse(receipt["integral_generic_theorem"])
            self.assertFalse(n.polynomial_multiply(n.X_POLY, n.X_POLY, characteristic, exterior=True))
            self.assertTrue(n.polynomial_multiply(n.X_POLY, n.X_POLY, characteristic, exterior=False))

    def test_signed_left_quotient_and_reversed_sign_falsifier(self):
        self.assertEqual(n.left_quotient((1, 1), 1, (1, 0), 1), {(0, 1): Fraction(-1)})
        self.assertEqual(n.polynomial_multiply(n.left_quotient((1, 1), 1, (1, 0), 1), n.X_POLY), {(1, 1): 1})
        d1, _, _ = n.exterior_differentials()
        bad = independent_left_map(d1, [n.Y_POLY, {(1, 0): -1}])[0]
        self.assertEqual(bad, {(1, 1): -2})
        self.assertFalse(independent_left_map(d1, [n.Y_POLY, {(1, 0): -1}], 2)[0])
        for bad_field in (1, 4, "Z", False):
            with self.assertRaises(ValueError):
                n.exterior_certificate(bad_field)

    def test_augmented_square_relations_are_actual_PBW_lifts(self):
        receipt = n.exterior_certificate()
        presentation = receipt["augmented_PBW_presentation"]
        for vector in receipt["lifted_syzygies"]:
            self.assertFalse(any(n.apply_left(presentation, vector, exterior=False)))
        # Removing square coordinates makes the first/third proposed lifts fail.
        for vector in (receipt["lifted_syzygies"][0], receipt["lifted_syzygies"][2]):
            self.assertTrue(any(n.apply_left([presentation[0][:2]], vector[:2], exterior=False)))


class ChosenProjectors(unittest.TestCase):
    def test_actual_category_choice_fibres_and_parallel_obstruction(self):
        receipt = n.dual_projector_certificate()
        self.assertEqual(receipt["category_naturality_checks"], 28)
        self.assertEqual(receipt["choices"], 4)
        self.assertEqual(receipt["simultaneous_parallel_fibre"], [])
        self.assertFalse(receipt["canonical_selector_inferred"])
        compatible0 = [row["k"] for row in receipt["parallel_choices"] if row["compatibility"][0]]
        compatible_epsilon = [row["k"] for row in receipt["parallel_choices"] if row["compatibility"][1]]
        self.assertEqual(compatible0, [[0, 0]])
        self.assertEqual(compatible_epsilon, [[0, 1]])
        self.assertNotEqual(receipt["normalization_choices"][0]["representable"]["chosen_matrices"]["X"],
                            receipt["normalization_choices"][1]["representable"]["chosen_matrices"]["X"])

    def test_noncommutative_ring_and_bad_splitting_guard(self):
        receipt = n.noncommutative_projector_certificate()
        self.assertEqual(receipt["checked_module_vectors"], 4096)
        self.assertNotEqual(*receipt["noncommuting_witness"])
        r = n.normalization
        data = deepcopy(n.dual_projector_certificate()["normalization_choices"][0]["representable"]["chosen_matrices"])
        data["X"][0][0] = r.ZERO
        with self.assertRaisesRegex(ValueError, "guard"):
            n.check_GXY(data, r.radd, r.rmul, r.ZERO, r.ONE)


class LiteralInterface(unittest.TestCase):
    def test_all_modes_and_invalid_authority_variance_coefficients(self):
        for mode in n.MODES:
            packet = n.fixture(mode)
            receipt = n.receive_packet(packet)
            self.assertTrue(receipt["accepted"])
            self.assertEqual(receipt["analysis"]["result"]["output_sort"], n.OUTPUT_SORT)
            self.assertFalse(receipt["analysis"]["result"]["standing_hard_gate_discharged"])
            for field, value in (("automatic_promotions", False), ("coefficient", "Z"), ("extra", 0)):
                bad = deepcopy(packet)
                bad[field] = value
                with self.assertRaises(ValueError):
                    n.receive_packet(bad)
        for field, value in (("module_convention", "right"), ("square_relations", []),
                             ("ordered_variables", ["y", "x"])):
            packet = n.fixture("exterior-syzygy")
            packet[field] = value
            with self.assertRaises(ValueError):
                n.receive_packet(packet)


if __name__ == "__main__":
    unittest.main()
