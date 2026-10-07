"""Independent incidence/period reconstruction and decisive norm controls."""
from copy import deepcopy
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path
import unittest

import theory349_integral as n

POINTS = tuple(product(range(3), repeat=4))
INDEX = {point: i for i, point in enumerate(POINTS)}
AXES = tuple(tuple(combinations(range(4), degree)) for degree in range(5))


def independent_boundary(degree, chain):
    result = {}
    for address, coefficient in chain.items():
        origin, slot = divmod(address, len(AXES[degree]))
        point, axes = POINTS[origin], AXES[degree][slot]
        for index, axis in enumerate(axes):
            face = tuple(a for a in axes if a != axis)
            upper = tuple((value + int(a == axis)) % 3 for a, value in enumerate(point))
            for endpoint, sign in ((upper, (-1) ** index), (point, -(-1) ** index)):
                target = len(AXES[degree - 1]) * INDEX[endpoint] + AXES[degree - 1].index(face)
                result[target] = result.get(target, 0) + sign * coefficient
    return {address: value for address, value in result.items() if value}


def pair(cochain, chain):
    return sum((cochain.get(address, 0) * value for address, value in chain.items()), Fraction(0))


def independent_periods(cochain):
    result = {("attachment", vertex): pair(cochain, independent_boundary(4, {vertex: 1}))
              for vertex in range(81)}
    for axes in AXES[3]:
        torus = {4 * INDEX[point] + AXES[3].index(axes): 1 for point in POINTS
                 if all(point[axis] == 0 for axis in range(4) if axis not in axes)}
        result[("torus", axes)] = pair(cochain, torus)
    return result


def independent_delta2(primitive):
    return {address: value for address in range(324)
            if (value := pair(primitive, independent_boundary(3, {address: 1})))}


class RetainedTopPeriodGeometry(unittest.TestCase):
    def test_radial_sharp_period_class_on_all81_translates(self):
        for root in range(81):
            receipt = n.radial_class(root)
            cochain = receipt["cochain"]
            periods = independent_periods(cochain)
            self.assertEqual(periods, receipt["periods"])
            self.assertEqual(max(map(abs, cochain.values())), Fraction(10, 81))
            for vertex in range(81):
                self.assertEqual(periods[("attachment", vertex)], Fraction(1, 81) - int(vertex == root))
            self.assertEqual(sum(periods[("attachment", vertex)] for vertex in range(81)), 0)
        # The oriented fluxes at root0 are nonzero and cannot be dropped.
        for missing in range(4):
            self.assertEqual(n.radial_class()["periods"][("torus", tuple(a for a in range(4) if a != missing))],
                             Fraction((-1) ** missing, 3))
        self.assertGreater(n.LOWER, Fraction(1, 16))

    def test_exact_universal_lifts_and_retained_primitives(self):
        fixtures = [{}, n.exact_fixture()["cochain"], n.radial_class()["cochain"]]
        for denominator in (2, 3, 7, 31, 97):
            fixtures.append({address: Fraction((address * address * 11 + address * 7 + 17) % 113 - 56,
                                               denominator)
                             for address in range(324)
                             if (address * address * 11 + address * 7 + 17) % 113 != 56})
        for cochain in fixtures:
            result = n.lift(cochain)
            self.assertLessEqual(result["actual_norm"], Fraction(55, 162))
            before, after = independent_periods(cochain), independent_periods(result["lifted_cochain"])
            for label in before:
                self.assertEqual((after[label] - before[label]).denominator, 1)
            self.assertEqual(independent_delta2(result["coboundary_primitive"]), result["literal_coboundary"])
            self.assertTrue(all(type(value) is int for value in result["integral_period_cochain"].values()))
            self.assertEqual(independent_periods(result["integral_period_cochain"]), result["integral_period_difference"])
            for axis in result["axis_receipts"]:
                self.assertEqual(axis["shift_sum"].denominator, 1)
                self.assertEqual(len(axis["circles"]), 27)
                self.assertGreaterEqual(min(n.measure(circle["feasible"]) for circle in axis["circles"]),
                                        Fraction(1, 27))
                self.assertEqual(axis["final_sumset"], [(Fraction(0), Fraction(1))])

    def test_distinct_simple_alternate_proof_route(self):
        for cochain in (n.exact_fixture()["cochain"], n.radial_class()["cochain"],
                        n.restricted_sharp_class()["cochain"]):
            result = n.simple_lift(cochain)
            self.assertLessEqual(result["norm"], Fraction(19, 54))
            before, after = independent_periods(cochain), independent_periods(result["lifted_cochain"])
            self.assertTrue(all((after[label] - before[label]).denominator == 1 for label in before))
            self.assertTrue(all(axis["total_shift"].denominator == 1 for axis in result["axis_receipts"]))
        self.assertLess(n.UPPER, Fraction(19, 54))

    def test_restricted_sharpness_does_not_imply_full_norm(self):
        result = n.restricted_sharp_class()
        self.assertEqual(result["construction"]["actual_norm"], Fraction(55, 162))
        self.assertFalse(result["unrestricted_retained_distance_claimed"])
        triple = tuple(Fraction(value, 3) + Fraction(1, 162) for value in range(3))
        for radius in (Fraction(1, 3), n.UPPER - Fraction(1, 1000000)):
            sets = [n.feasible_shifts(triple, radius)] * 27
            with self.assertRaises(ArithmeticError):
                n.choose_zero_sum(sets)
        shifts, sums = n.choose_zero_sum([n.feasible_shifts(triple)] * 27)
        self.assertEqual(sum(shifts).denominator, 1)
        self.assertEqual(sums[-1], [(Fraction(0), Fraction(1))])

    def test_actual_polynomial_period_and_attachment_defect_survive(self):
        examples = n.polynomial_examples()
        closed, defective = examples
        self.assertEqual(closed["period_phases_before"], closed["period_phases_after"])
        self.assertEqual(closed["period_phases_before"][("torus", (1, 2, 3))], Fraction(1, 2))
        self.assertFalse(closed["original_completed_delta"])
        self.assertTrue(closed["native_class_modZ_admits_completed_extension"])
        self.assertEqual(defective["period_phases_before"], defective["period_phases_after"])
        self.assertEqual(len(defective["original_completed_delta"]), 81)
        self.assertEqual(set(defective["original_completed_delta"].values()), {Fraction(1, 5), Fraction(-2, 5)})
        self.assertFalse(defective["native_class_modZ_admits_completed_extension"])
        self.assertEqual(defective["repaired_completed_delta"], defective["original_completed_delta"])

    def test_explicit_receivers_coefficients_and_entered_sharp_witness(self):
        self.assertEqual(n.receive_packet(n.fixture())["analysis"]["result"]["construction"]["retained_four_cells"], 0)
        for field, value in (("receiver", n.old.COMPLETED), ("root", True), ("mode", "unknown")):
            packet = deepcopy(n.fixture())
            packet[field] = value
            with self.assertRaises(ValueError):
                n.receive_packet(packet)
        for invalid in ({0: 0.5}, {0: True}, {324: 1}):
            packet = deepcopy(n.fixture())
            packet["cochain"] = invalid
            with self.assertRaises(ValueError):
                n.receive_packet(packet)
        packet = n.fixture(n.MODES[1])
        cochain = n.decode_cochain(packet["cochain"])
        cochain[0] = cochain.get(0, 0) + Fraction(1, 101)
        packet["cochain"] = n.cochain_rows(cochain)
        with self.assertRaises(ValueError):
            n.receive_packet(packet)

    def test_admitted_independent_denominators_do_not_bound_derived_arithmetic(self):
        path = Path(__file__).resolve().parents[1] / "theory349-integral-admitted-input.json"
        packet = json.loads(path.read_text())
        cochain = {int(address): Fraction(value) for address, value in packet["cochain"].items()}
        self.assertEqual(len(cochain), 324)
        self.assertLessEqual(max(value.denominator.bit_length() for value in cochain.values()), 31)
        n.old.chain_guard(3, cochain, n.RETAINED, integral=False)
        construction = n.lift(cochain)
        self.assertGreater(max(value.denominator.bit_length()
                               for value in construction["lifted_cochain"].values()), 256)
        before, after = independent_periods(cochain), independent_periods(construction["lifted_cochain"])
        self.assertEqual(len(before), 85)
        for label in before:
            self.assertEqual((after[label] - before[label]).denominator, 1)
        self.assertEqual(independent_delta2(construction["coboundary_primitive"]),
                         construction["literal_coboundary"])
        self.assertEqual(independent_periods(construction["integral_period_cochain"]),
                         construction["integral_period_difference"])
        self.assertLessEqual(construction["actual_norm"], n.UPPER)
        simple = n.simple_lift(cochain)
        self.assertLessEqual(simple["norm"], Fraction(19, 54))
        self.assertTrue(all((value - before[label]).denominator == 1
                           for label, value in independent_periods(simple["lifted_cochain"]).items()))
        # Exact derived serialization does not inherit the decimal conversion cap.
        huge = Fraction(1, 10 ** 5000 + 1)
        self.assertEqual(n.encode(huge), "1/1" + "0" * 4999 + "1")
        native = n.fixture()
        native["cochain"] = n.cochain_rows(cochain)
        n.literal_envelope(native)
        received = n.receive_packet(json.loads(json.dumps(native)))
        decoded_result = received["analysis"]["result"]["construction"]
        native_lift = {address: Fraction(value) for address, value in decoded_result["lifted_cochain"]}
        native_primitive = {address: Fraction(value) for address, value in decoded_result["coboundary_primitive"]}
        native_delta = {address: Fraction(value) for address, value in decoded_result["literal_coboundary"]}
        self.assertEqual(native_lift, construction["lifted_cochain"])
        self.assertEqual(independent_delta2(native_primitive), native_delta)
        self.assertTrue(all((value - before[label]).denominator == 1
                           for label, value in independent_periods(native_lift).items()))

    def test_native_json_envelope_and_ingress_guards(self):
        for mode in n.MODES:
            packet = json.loads(json.dumps(n.fixture(mode)))
            n.literal_envelope(packet)
            result = n.receive_packet(packet)
            self.assertTrue(result["accepted"])
            self.assertEqual(result["analysis"]["input"], packet)
            self.assertEqual(result["analysis"]["result"]["output_sort"], n.OUTPUT_SORT)
            self.assertEqual(result["analysis"]["result"]["mode"], mode)
            self.assertEqual(result["automatic_promotions"], 0)
            self.assertEqual(json.loads(json.dumps(result)), result)
        for rows in ([[0, "0"]], [[0, "1"], [0, "2"]], [[True, "1"]], [[324, "1"]],
                     [[0, "1.5"]], [[0, "1/0"]], [[0, str(1 << 256)]], [[0, True]], [[0, 0.5]]):
            packet = n.fixture()
            packet["cochain"] = rows
            with self.assertRaises(ValueError):
                n.receive_packet(packet)
        admitted = n.fixture()
        admitted["cochain"] = [[0, str((1 << 256) - 1)]]
        self.assertTrue(n.receive_packet(admitted)["accepted"])


if __name__ == "__main__":
    unittest.main()
