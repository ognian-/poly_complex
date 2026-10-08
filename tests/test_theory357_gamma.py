import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory357_gamma as gamma


class ActualGammaReceivers(unittest.TestCase):
    def test_infinite_mean_observer_retains_positive_test_domain(self):
        out = gamma.receive_packet(gamma.fixture())["analysis"]["result"]["construction"]
        self.assertIn("infinity", out["unweighted_first_moment"])
        self.assertIn("a>0", out["domain"])
        packet = gamma.fixture(); packet["a0"] = "0"
        with self.assertRaises(ValueError): gamma.receive_packet(packet)

    def test_ancilla_actual_entangled_density_and_reference(self):
        packet = gamma.fixture("finite-ancilla"); packet["epsilon"] = "0"
        out = gamma.receive_packet(packet)["analysis"]["result"]["construction"]
        self.assertEqual(out["carrier"], "M162(C)=M81(C) tensor M2(C)")
        self.assertEqual(len(out["rho"]), 4)
        self.assertEqual(len(out["E_n_rho"]), 324)
        self.assertEqual(out["fixed_algebra_dimension"], 324)
        self.assertEqual(out["rho"][0][2], ["81", "0"])
        self.assertTrue(out["exact_idempotence_checked"])

    def test_ancilla_block_separation_and_adjoint(self):
        x = {(0, 1): gamma.clock.Q3(0, 1), (1, 0): gamma.clock.Q3(-1, -1)}
        E = gamma.ancillary_expectation(x, 2)
        self.assertEqual(gamma.ancillary_expectation(E, 2), E)
        self.assertEqual(gamma.adjoint(E), E)
        self.assertTrue(all(i % 2 != j % 2 for i, j in E))

    def test_ancilla_bounds_and_normalization_hostiles(self):
        for key, value in [("ancilla", True), ("ancilla", 0), ("epsilon", "-1"),
                           ("coefficient", "R"), ("automatic_promotions", True)]:
            packet = gamma.fixture("finite-ancilla"); packet[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError): gamma.receive_packet(packet)

    def test_corrected_difference_matches_actual_polynomial(self):
        packet = gamma.fixture("semigroup-difference"); packet["M"] = 1; packet["Q"] = 2
        out = gamma.receive_packet(packet)["analysis"]["result"]["construction"]
        self.assertEqual(out["nonnegative_coefficients"], [1, 1, 1, 1])
        self.assertTrue(out["exact_polynomial_checked"])
        self.assertFalse(out["analytic_norm_equivalence_supplied"])


if __name__ == "__main__": unittest.main()
