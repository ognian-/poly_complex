"""Compact-Lie receiver boundary controls and variable-input execution."""
from copy import deepcopy
import unittest

from apoly import theory346_lie as lie


class CompactLieReceiver(unittest.TestCase):
    def test_boundary_guards_before_execution(self):
        for field, value in (("trace", "full-manifold"),
                             ("coefficient_domain", "F2"),
                             ("flux_class", "zero"),
                             ("realization", "metadata-only"),
                             ("automatic_promotions", True),
                             ("flux_parameter", "1+1"),
                             ("metric_parameters", ["1", "1", "1"]),
                             ("metric_parameters", [True, "1", "0"]),
                             ("metric_parameters", [1.0, "1", "0"])):
            packet = lie.fixture()
            packet[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                lie.receive_packet(packet)

    def test_coefficients_are_literals(self):
        for value in ("__import__('os').system('false')", "x", "1e3", "1/0", "9"*81):
            with self.subTest(value=value), self.assertRaises(ValueError):
                lie.rational(value)
        self.assertEqual(lie.rational("-7/47"), lie.s.Rational(-7, 47))
        for value in (lie.s.Integer(2)**1000,lie.s.Rational(1,2**1000)):
            with self.subTest(value=value),self.assertRaises(ValueError):
                lie.rational(value)

    def test_actual_variable_receiver(self):
        packet = lie.fixture()
        packet["metric_parameters"] = ["1", "1", "0"]
        packet["flux_parameter"] = "0"
        result = lie.receive_packet(packet)
        self.assertEqual(result["analysis"]["result"]["flow_jet_r"], "0")
        self.assertEqual(result["analysis"]["result"]["family_ordinary_spectrum"]["full_invariant_gap"], "1/2")
        packet["metric_parameters"][0] = "2"
        self.assertEqual(result["analysis"]["input"]["metric_parameters"][0], "1")

    def test_full_exact_sector_flux(self):
        a, b, _, _ = lie.forms()
        h = a+b+lie.exact_basis()[:, 1]
        self.assertEqual(lie.check_flux(h), h)
        self.assertEqual(lie.exact_basis().rank(), 9)


if __name__ == "__main__":
    unittest.main()
