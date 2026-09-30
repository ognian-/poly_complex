from copy import deepcopy
import unittest

import theory328_artin as r


class NonperfectArtinTests(unittest.TestCase):
    def test_countable_witness_actual_quotient_bonds(self):
        for ell in (2, 3, 5):
            for old, new in ((1, 2), (3, 8), (8, 17)):
                self.assertEqual(r.reduce_witness(r.witness_stage(new, ell), old), r.witness_stage(old, ell))
        p = r.receive_packet(r.fixture())
        self.assertFalse(p["module_perfect"])
        self.assertTrue(p["module_flat"])
        self.assertFalse(p["Theory271_solid_exchange_refuted"])

    def test_no_fixed_finite_copy_bound_captures_the_witness(self):
        # A finite observation is not an infinite proof: test arbitrary supplied
        # finite bounds as concrete instances of the written general argument.
        for copy_bound in (0, 1, 5, 20):
            stage = r.witness_stage(copy_bound+2, 2)
            outside = [row for row in stage if row["copy_index"] > copy_bound]
            self.assertTrue(outside)
            self.assertTrue(all(any(row["polynomial_coefficients_mod_x_to_order"]) for row in outside))

    def test_actual_sheet_polynomial_trace_square(self):
        for ell, n in ((2, 0), (2, 2), (3, 1), (5, 1)):
            p = r.receive_packet({**r.fixture("native"), "ell": ell, "level": n})
            self.assertTrue(p["trace_quotient_square"])
            self.assertTrue(p["generator_acts_as_one_plus_x"])
            self.assertFalse(p["source_constructibility_hypothesis_satisfied"])
            self.assertFalse(p["source_perfect_transform_theorem_invoked_for_infinite_coefficients"])

    def test_native_trace_not_replication_pullback(self):
        old, new, ell = 2, 4, 2
        trace = r.fibre_trace(old, new)
        # Replication sends the first old sheet to two new sheets; trace
        # therefore multiplies it by ell=0, not by the identity.
        replication = [[int(j % old == i) for i in range(old)] for j in range(new)]
        self.assertEqual(r.matmul_mod(trace, replication, ell), [[0, 0], [0, 0]])
        quotient = r.polynomial_quotient(old, new)
        self.assertEqual(quotient, [[1, 0, 0, 0], [0, 1, 0, 0]])

    def test_defect_can_be_masked_by_circle_koszul(self):
        # Modulo a finite-support correction, divide the general witness by x.
        # The missing j=0 component is the removable direct-sum correction.
        n, ell = 8, 2
        z = r.witness_stage(n, ell)
        remainder = z[1:]
        preimage = [{"copy_index": row["copy_index"],
                     "polynomial_coefficients_mod_x_to_order": row["polynomial_coefficients_mod_x_to_order"][1:]+[0]}
                    for row in remainder]
        times_x = [{"copy_index": row["copy_index"],
                    "polynomial_coefficients_mod_x_to_order": [0]+row["polynomial_coefficients_mod_x_to_order"][:-1]}
                   for row in preimage]
        self.assertEqual(times_x, remainder)

    def test_strict_receiver_site_rank_and_type_hostiles(self):
        for key, value in (("base_ring", "Theory271-B"), ("module", "finite-free"),
                           ("variance", "pullback"), ("ell", 4), ("order", True)):
            with self.assertRaises(ValueError):
                r.receive_packet({**r.fixture(), key: value})
        for key, value in (("site", "perfectoid-etale"), ("coefficient_rank", "finite"),
                           ("variance", "pullback"), ("tau", "unspecified-untilt"),
                           ("level", 1.0), ("probe_copies", True)):
            with self.assertRaises(ValueError):
                r.receive_packet({**r.fixture("native"), key: value})
        for mode in ("completion", "native"):
            with self.assertRaises(ValueError):
                r.receive_packet({**r.fixture(mode), "automatic_descent": True})
            p = r.fixture(mode)
            old = deepcopy(p)
            r.receive_packet(p)
            self.assertEqual(p, old)


if __name__ == "__main__":
    unittest.main()
