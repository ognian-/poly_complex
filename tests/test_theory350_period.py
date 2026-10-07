"""Independent incidence and hostile checks for the coupled Latin-period theorem."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import json
import unittest

import theory350_period as n

POINTS = tuple(product(range(3), repeat=4))
INDEX = {v: i for i, v in enumerate(POINTS)}
AXES = tuple(tuple(combinations(range(4), degree)) for degree in range(5))


def boundary(degree, chain):
    result = {}
    for address, coefficient in chain.items():
        origin, slot = divmod(address, len(AXES[degree]))
        point, axes = POINTS[origin], AXES[degree][slot]
        for i, axis in enumerate(axes):
            face = axes[:i] + axes[i + 1:]
            shifted = tuple((v + int(j == axis)) % 3 for j, v in enumerate(point))
            for endpoint, sign in ((shifted, (-1) ** i), (point, -(-1) ** i)):
                target = len(AXES[degree - 1]) * INDEX[endpoint] + AXES[degree - 1].index(face)
                result[target] = result.get(target, 0) + sign * coefficient
    return {a: q for a, q in result.items() if q}


def pair(cochain, chain):
    return sum((cochain.get(a, 0) * q for a, q in chain.items()), Q(0))


def periods(cochain):
    values = {("attachment", vertex): pair(cochain, boundary(4, {vertex: 1})) for vertex in range(81)}
    for missing in range(4):
        axes = tuple(a for a in range(4) if a != missing)
        chain = {4 * INDEX[v] + AXES[3].index(axes): 1 for v in POINTS if v[missing] == 0}
        values[("torus", axes)] = pair(cochain, chain)
    return values


def delta2(cochain):
    return {a: q for a in range(324) if (q := pair(cochain, boundary(3, {a: 1})))}


class CoupledLatinPeriodGeometry(unittest.TestCase):
    def test_original_restricted_hostile_has_exact_fourfold_smaller_lift(self):
        original = n.family_input(Q(1, 6))
        self.assertEqual(original, n.prior.restricted_sharp_class()["cochain"])
        receipt = n.lift(original)
        self.assertEqual(receipt["actual_norm"], Q(55, 648))
        self.assertEqual(n.prior.UPPER / receipt["actual_norm"], 4)
        self.assertFalse(receipt["full_rank84_optimum_claimed"])
        self.assertEqual(receipt["retained_four_cells"], 0)
        # Original axis1 values are all zero. A common circle shift plus integers
        # would leave their three phases equal, whereas this curl lift does not.
        addresses = next(n.prior.circles(1))
        phases = {n.prior.phase(-receipt["lifted_cochain"].get(a, 0)) for a in addresses}
        self.assertGreater(len(phases), 1)

    def test_full_class_comparison_and_literal_primitive_for_all_axes(self):
        for axis in range(4):
            for parameter, polarity in ((Q(0), 1), (Q(1, 2), -1), (Q(-7, 31), 1)):
                original = n.family_input(parameter, axis, polarity)
                receipt = n.lift(original, axis, root=axis)
                output, comparison = receipt["lifted_cochain"], receipt["class_comparison"]
                before, after = periods(original), periods(output)
                self.assertEqual(before, comparison["input_periods"])
                self.assertEqual(after, comparison["output_periods"])
                self.assertTrue(all((after[k] - before[k]).denominator == 1 for k in before))
                self.assertEqual(delta2(comparison["coboundary_primitive"]), comparison["literal_coboundary"])
                self.assertTrue(all(type(q) is int for q in comparison["integral_period_cochain"].values()))
                self.assertEqual(periods(comparison["integral_period_cochain"]), comparison["integral_period_difference"])
                self.assertEqual(comparison["original_attachment_defect"], comparison["repaired_attachment_defect"])
                self.assertEqual(max(map(abs, output.values())), Q(1, 12) + abs(n.prior.centered(parameter)) / 108)
                self.assertEqual([pair(output, z) for z in receipt["actual_layer_cycles"]], receipt["actual_layer_pairings"])

    def test_every_actual_layer_cycle_and_affine_maximum_independent_set(self):
        receipts = n.independence_receipts()
        self.assertEqual(len(receipts), 24)
        seen = set()
        for receipt in receipts:
            vertices = receipt["negative_vertices"]
            seen.add(vertices)
            self.assertEqual(len(vertices), 27)
            vertex_set = set(vertices)
            for vertex in vertices:
                for axis in range(4):
                    for step in (1, 2):
                        neighbor = tuple((v + step * int(j == axis)) % 3 for j, v in enumerate(POINTS[vertex]))
                        self.assertNotIn(INDEX[neighbor], vertex_set)
            for chain in receipt["literal_layer_cycles"]:
                self.assertEqual(sum(map(abs, chain.values())), 108)
                self.assertEqual(boundary(3, chain), {})
        self.assertEqual(len(seen), 24)

    def test_order3_latin_square_rigidity_is_independently_exhausted(self):
        latin = []
        for rows in product(tuple(permutations(range(3))), repeat=3):
            if all(len({rows[y][x] for y in range(3)}) == 3 for x in range(3)):
                latin.append(rows)
        self.assertEqual(len(latin), 12)
        affine = {tuple(tuple((a + sx * x + sy * y) % 3 for x in range(3)) for y in range(3))
                  for a in range(3) for sx, sy in product((-1, 1), repeat=2)}
        self.assertEqual(set(latin), affine)

    def test_pair_cut_threshold_uses_actual_signed_incidence(self):
        for axis in range(4):
            other = INDEX[tuple(int(j == axis) for j in range(4))]
            cut_cycle = boundary(4, {0: 1, other: 1})
            self.assertEqual(sum(map(abs, cut_cycle.values())), 14)
            self.assertEqual(boundary(3, cut_cycle), {})
            self.assertEqual(Q(4, 3) / 14, n.ADJACENT_NEGATIVE_THRESHOLD)
        self.assertLess(n.FAMILY_MAXIMUM, n.ADJACENT_NEGATIVE_THRESHOLD)
        self.assertLess(n.FAMILY_MAXIMUM, n.prior.LOWER)

    def test_producer_depends_on_period_class_not_entered_coefficients(self):
        original = n.family_input(Q(7, 31), axis=2)
        primitive = {0: Q(1, 7), 11: Q(-2, 13), 145: Q(19, 41)}
        coboundary = delta2(primitive)
        perturbed = n.prior.add((original, 1), (coboundary, 1), ({31: 7, 300: -11}, 1))
        receipt = n.lift(perturbed, axis=2, root=80)
        self.assertEqual(receipt["lifted_cochain"], n.lift(original, axis=2)["lifted_cochain"])
        self.assertEqual(delta2(receipt["class_comparison"]["coboundary_primitive"]),
                         receipt["class_comparison"]["literal_coboundary"])
        actual = n.candidate_check(receipt["lifted_cochain"], perturbed, axis=2)
        self.assertTrue(actual["same_period_class"])
        self.assertEqual(actual["literal_cycle_lower_bound"], receipt["actual_norm"])
        wrong = dict(receipt["lifted_cochain"])
        wrong[0] = wrong.get(0, 0) + Q(1, 7)
        self.assertFalse(n.candidate_check(wrong, perturbed, axis=2)["same_period_class"])
        high = n.candidate_check(perturbed, perturbed, axis=2)
        self.assertFalse(high["below_adjacent_negative_threshold"])

    def test_json_transport_and_scope_hostiles(self):
        packet = json.loads(json.dumps(n.fixture()))
        result = n.receive_packet(packet)
        self.assertTrue(result["accepted"])
        self.assertEqual(result["analysis"]["result"]["output_sort"], n.OUTPUT_SORT)
        self.assertEqual(json.loads(json.dumps(result)), result)
        self.assertEqual(result["automatic_promotions"], 0)
        hostile = []
        for field, value in (("receiver", n.old.COMPLETED), ("axis", True), ("axis", 4),
                             ("root", True), ("schema", "wrong"), ("mode", "wrong")):
            wrong = deepcopy(packet)
            wrong[field] = value
            hostile.append(wrong)
        wrong = deepcopy(packet)
        wrong["cochain"].append(deepcopy(wrong["cochain"][0]))
        hostile.append(wrong)
        wrong = deepcopy(packet)
        wrong["cochain"][0][1] = 0.1
        hostile.append(wrong)
        wrong = deepcopy(packet)
        wrong["cochain"][0][1] = "1/7"
        hostile.append(wrong)
        wrong = deepcopy(packet)
        wrong["cochain"].append([n.prior.edge_address(1, (0, 0, 0, 0)), "1/7"])
        hostile.append(wrong)
        for wrong in hostile:
            with self.assertRaises(ValueError):
                n.receive_packet(wrong)
        with self.assertRaises(ValueError):
            n.lift(n.prior.radial_class()["cochain"])


if __name__ == "__main__":
    unittest.main()
