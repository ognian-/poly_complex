"""Independent rational controls; no analytic period certificates."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory324_hodge as r


class Theory324HodgeTests(unittest.TestCase):
    def test_actual_specialization_intersections(self):
        d, n, beta = [0, 1, 1, 1], [0, 0, 1, 0], [0, 1, 0, -1]
        self.assertEqual(r.pairing(d, d), -2)
        self.assertEqual(r.pairing(n, n), -2)
        self.assertEqual(r.pairing(d, n), 0)
        for old in ([1, 0, 0, 0], d, n, [1, 1, 1, 1]):
            self.assertEqual(r.pairing(beta, old), 0)
        self.assertEqual(r.pairing(beta, beta), -4)
        # Omitting the actual new exceptional changes the specialization.
        self.assertEqual(r.pairing([0, 1, 0, 1], [0, 1, 0, 1]), -4)

    def test_nearby_projection_is_not_full_central_quotient(self):
        out = r.analysis(r.fixture())
        self.assertEqual(out["projected_class"], ["0", "1", "0", "-1"])
        self.assertEqual(out["projected_square"], "-4")
        self.assertEqual(out["nearby_NF_rank"], 19)
        self.assertEqual(out["nearby_NF_Gram_determinant"], "256")
        self.assertEqual(out["local_root_extension_index"], "2")
        self.assertEqual(out["full_central_NS_quotient_of_beta"], "0; different receiver")

    def test_projection_all_basis_vectors_and_divisor_shifts(self):
        for i in range(4):
            p = r.fixture(); p["central_class"] = [str(int(i == j)) for j in range(4)]
            out = r.analysis(p)
            self.assertEqual(F(out["projected_beta_coefficient"]), (F(1)/2 if i == 1 else -F(1)/2 if i == 3 else 0))
        for a, b, c in [(2, -3, 7), (0, 1, 0), (-4, 0, 2)]:
            p = r.fixture()
            p["central_class"] = list(map(str, [a, b+1, b+c, b-1]))
            out = r.analysis(p)
            self.assertEqual(out["projected_beta_coefficient"], "1")
            self.assertEqual(out["old_coefficients"], list(map(str, [a, b, c])))

    def test_cycle_scaling_zero_and_sign(self):
        for m in (-5, 0, 1, 9):
            p = r.fixture(); p["loop_multiplicity"] = m
            out = r.analysis(p)
            self.assertEqual(out["literal_cycle_projected_square"], -4*m*m)
            self.assertEqual(out["literal_cycle_boundary_nonzero_mod_nearby_N"], m != 0)
            p = r.fixture("splitting"); p["loop_multiplicity"] = m
            out = r.analysis(p)
            self.assertEqual(out["lifted_boundary_square"], -8*m*m)
            self.assertEqual(out["boundary_retracted"], [["0"], [str(m)], ["0"], [str(-m)]])

    def test_marked_retraction_family_and_conjugation(self):
        for k in (-7, 0, 1, 6):
            p = r.fixture("splitting"); p["marked_k"] = k
            out = r.analysis(p)
            self.assertEqual(out["retraction"], [[str(k), str(k-1)]])
            self.assertTrue(out["integral_retraction"])
            self.assertFalse(out["swap_invariant"])
            self.assertFalse(out["self_adjoint"])
            p["marked_k"] = 1-k
            self.assertEqual(out["swap_conjugate_projector"], r.analysis(p)["projector"])
            self.assertEqual(out["specialization_forward_defect"], [])
            self.assertEqual(out["specialization_retraction_defect"], [])

    def test_symmetric_average_unique_half_integer_solution(self):
        p = r.fixture("splitting"); p.update(coefficient="Q", splitting="symmetric", marked_k=0)
        out = r.analysis(p)
        self.assertEqual(out["retraction"], [["1/2", "-1/2"]])
        self.assertTrue(out["swap_invariant"])
        self.assertTrue(out["self_adjoint"])
        self.assertFalse(out["integral_retraction"])
        self.assertFalse(out["equivariant_integral_middle_factor_retraction_exists"])
        p["coefficient"] = "Z"
        with self.assertRaises(ValueError): r.analysis(p)

    def test_hodge_coefficient_algebra_on_positive_plane(self):
        # Independent real signature (2,1) calculation. Take beta norm -4
        # and its positive-plane components x,y; the remaining component
        # has squared length 4+x²+y². This verifies c=1+(x²+y²)/4.
        for x, y in [(F(0), F(0)), (F(3, 5), F(4, 5)), (F(7), F(-2))]:
            positive_norm = x*x+y*y
            beta_v = -4-positive_norm
            self.assertEqual(-beta_v/4, 1+positive_norm/4)
            self.assertGreaterEqual(-beta_v/4, 1)
        # This is an algebraic check, not a sampled proof of analytic bounds.

    def test_regulator_never_turns_nonCM_into_nonzero(self):
        for a in ("3", "2", "-9/10", "7/3"):
            p = r.fixture("regulator"); p["parameter"] = a
            out = r.analysis(p)
            self.assertEqual(out["coefficient_lower_bound"], "1")
            self.assertFalse(out["regulator_nonzero_at_supplied_parameter_certified"])
            self.assertFalse(out["effective_neighborhood_certified"])
            self.assertFalse(out["numeric_remainder_bound_certified"])
            self.assertFalse(out["period_lattice_quotient_decided"])
        p["parameter"] = "3"
        self.assertTrue(r.analysis(p)["nonCM_witness_from_nonintegral_rational_j"])
        p["parameter"] = "2"
        self.assertFalse(r.analysis(p)["nonCM_witness_from_nonintegral_rational_j"])

    def test_malformed_or_unbounded_values(self):
        for value in (True, 1.0, "1", 1000001):
            p = r.fixture(); p["loop_multiplicity"] = value
            with self.assertRaises(ValueError): r.analysis(p)
        for value in (True, 3, "6/2", "0", "1", "-1", "1/0", "9"*65):
            p = r.fixture("regulator"); p["parameter"] = value
            with self.assertRaises(ValueError): r.analysis(p)
        for value in ([], ["0"]*5, [True, "1", "0", "-1"], ["0", "2/2", "0", "-1"]):
            p = r.fixture(); p["central_class"] = value
            with self.assertRaises(ValueError): r.analysis(p)

    def test_domain_and_authority_forgery_reject(self):
        for mode in r.RECEIVERS:
            for key, value in [("quotient", "full central NS"), ("family", "native octic"),
                               ("component_order", list(reversed(r.ORDER))),
                               ("field", "Q without i"), ("central_parameter", "1"),
                               ("requested_claim", "proved nonzero regulator at a=3")]:
                p = r.fixture(mode); p[key] = value
                with self.assertRaises(ValueError, msg=(mode, key)): r.analysis(p)
            for key in ("remainder_bound", "effective_radius", "period_certificate", "benchmark_discharged"):
                p = r.fixture(mode); p[key] = "1"
                with self.assertRaises(ValueError): r.analysis(p)
        p = r.fixture(); p["specialization_columns"][2][1] = "0"
        with self.assertRaises(ValueError): r.analysis(p)
        p = r.fixture("splitting"); p["symmetry"] = "trivial action on source"
        with self.assertRaises(ValueError): r.analysis(p)

    def test_copy_isolation_and_unknown_receivers(self):
        for mode in r.RECEIVERS:
            p = r.fixture(mode); saved = deepcopy(p); out = r.analysis(p)
            out["input"]["component_order"][0] = "tampered"
            self.assertEqual(p, saved)
        for p in (None, [], {"receiver": []}, {"receiver": "unknown"}):
            with self.assertRaises(ValueError): r.analysis(p)


if __name__ == "__main__":
    unittest.main()
