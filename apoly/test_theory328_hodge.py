"""New composed native identities; no broad retrospective validation replay."""
from copy import deepcopy
from fractions import Fraction as Q
import unittest
import theory328_hodge as h


class NativeHodgeTests(unittest.TestCase):
    def test_literal_Kummer_lift(self):
        self.assertTrue(h.kummer_checks()["literal_product_and_parity_identities"])
        self.assertFalse(h.kummer_checks()["regularized_Asakura_scalar_or_numeric_bound_produced"])

    def test_native_composition_all_small_words(self):
        self.assertEqual(h.native_checks(3)["native_words_checked"], 584)

    def test_changed_gauges_and_crossed_arity_four(self):
        for q in (Q(0), Q(1), Q(-1, 3)):
            self.assertTrue(h.native_checks(2, q)["chain_square_comparison_and_anchored_coproduct"])
        self.assertEqual(h.native_checks(4)["native_words_checked"], 648)

    def test_finite_inclusion_intertwines(self):
        for word in (("c0",), ("c0", "c0", "c0"), ("e", "ci", "v")):
            lhs = h.native.extend(h.native.bar_inclusion(word), h.native_log_transfer)
            rhs = h.native.extend(h.finite.bar_log(word), h.native.bar_inclusion)
            self.assertEqual(lhs, rhs)

    def test_actual_singular_integration_separator(self):
        packet = h.singular_integration_obstruction()
        self.assertNotEqual(Q(packet["de_Rham_integral_f_wedge_omega"]),
                            Q(packet["AW_integrated_f_cup_omega"]))

    def test_receiver_and_authority_hostiles(self):
        for field, value in (("comparison", "identity-prefix-full-singular-comparison"),
                             ("periods", ["1", "1"]), ("coefficient", "Q-only-Tate-period"),
                             ("max_arity", True), ("gauge", "2/4"), ("promotion", True)):
            packet = h.fixture()
            packet[field] = value
            self.assertFalse(h.receive_packet(packet)["accepted"], field)
        packet = h.fixture("membrane")
        packet["normalization"] = "evaluated-Asakura-regular-data"
        self.assertFalse(h.receive_packet(packet)["accepted"])

    def test_copy_and_zero_promotions(self):
        packet = h.fixture("membrane")
        original = deepcopy(packet)
        output = h.receive_packet(packet)
        self.assertTrue(output["accepted"])
        output["analysis"]["input"]["receiver"] = "changed"
        self.assertEqual(packet, original)
        self.assertEqual(output["analysis"]["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
