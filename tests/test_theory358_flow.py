import copy
from fractions import Fraction as Q
import unittest

import theory348_integral as native
import theory349_integral as period
import theory358_flow as flow


class SharpNativeFlow(unittest.TestCase):
    def packet(self, edge, t, dense=False):
        f, h, integer = flow.family_input(edge, t, dense)
        return dict(schema="Theory358NativeFlowInput-v1", edge=edge,
                    parameter=str(t), input_cochain=flow.encode(f),
                    given_primitive=flow.encode(h),
                    given_integer_cochain=flow.encode(integer), automatic_promotions=0)

    def check(self, packet):
        result = flow.receive_packet(packet)["analysis"]["result"]["construction"]
        f = flow.decode(3, result["input_cochain"])
        g = flow.decode(3, result["output_cochain"])
        h = flow.decode(2, result["coboundary_primitive"])
        integer = flow.decode(3, result["integral_correction"], integral=True)
        self.assertEqual(g, native.add((f, 1), (period.arithmetic_delta(2, h), 1), (integer, 1)))
        self.assertEqual(native.inf_norm(g), abs(Q(packet["parameter"]))/8)
        cycle = flow.decode(3, result["lower_cycle"], integral=True)
        self.assertEqual(native.boundary(3, cycle, native.RETAINED), {})
        self.assertEqual(sum(abs(v) for v in cycle.values()), 8)
        self.assertEqual(abs(period.centered(native.evaluate(f, cycle))), abs(Q(packet["parameter"])))
        self.assertTrue(all((period.periods(g)[a]-v).denominator == 1
                            for a, v in period.periods(f).items()))

    def test_all324_signed_address_orbits(self):
        for edge in range(324):
            self.check(self.packet(edge, Q(1, 7)))

    def test_dense_input_and_integer_branch(self):
        self.check(flow.fixture())

    def test_zero_negative_and_center_seam(self):
        for edge, t in [(0, Q(0)), (80, Q(-2, 7)), (323, Q(1, 2)), (17, Q(-1, 2))]:
            self.check(self.packet(edge, t, dense=True))

    def test_unrelated_period_class_rejected(self):
        packet = self.packet(3, Q(1, 10))
        packet["input_cochain"].append([7, "1/11"])
        with self.assertRaisesRegex(ValueError, "outside proved"):
            flow.receive_packet(packet)

    def test_guarded_coefficient_and_authority(self):
        for key, value in [("parameter", "3/4"), ("automatic_promotions", True),
                           ("given_integer_cochain", [[0, "1/2"]]), ("edge", True)]:
            packet = self.packet(3, Q(1, 10))
            packet[key] = value
            with self.assertRaises(ValueError):
                flow.receive_packet(packet)

    def test_missing_native_input_and_ambient_cell_rejected(self):
        for packet in [{"source_card": "work2", "automatic_promotions": 0},
                       dict(flow.fixture(), original_C4_added=1)]:
            with self.assertRaises(ValueError):
                flow.receive_packet(packet)


if __name__ == "__main__":
    unittest.main()
