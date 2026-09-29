"""Independent exact tests and hostile receiver/analytic-claim boundaries."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory323_hodge as r


class Hodge323Tests(unittest.TestCase):
    def test_product_cycle_and_codimensions(self):
        out = r.receive_packet(r.fixture())
        self.assertEqual(out["dimensions"]["Y"], 6)
        self.assertEqual(out["higher_codimension"], 4)
        self.assertEqual(out["retraction_codimension_arithmetic"], [4, 2, -4, 2])
        self.assertEqual([x["coefficient"] for x in out["product_supports"]], [1, -1, 1, -1])
        self.assertEqual(out["boundary_by_marked_plane"], {"A": [0, 0], "B": [0, 0]})
        self.assertFalse(out["regulator_nonzero_at_supplied_parameter_certified"])
        self.assertFalse(out["native_octic_map_supplied"])

    def test_symmetric_and_marked_retractions(self):
        out = r.receive_packet(r.fixture())
        I = [[F(1)], [F(-1)]]
        R = [[F(1, 2), F(-1, 2)]]
        A = [[F(1), F(0)]]
        for retract in (R, A):
            self.assertEqual(r.inherited.multiply(retract, I), [[1]])
            p = r.inherited.multiply(I, retract)
            self.assertEqual(r.inherited.multiply(p, p), p)
        self.assertEqual(out["symmetric_projector"], [["1/2", "-1/2"], ["-1/2", "1/2"]])
        self.assertEqual(out["marked_integral_projector"], [["1", "0"], ["-1", "0"]])
        self.assertEqual(r.inherited.multiply(R, [[1], [1]]), [[0]])
        self.assertNotEqual(r.inherited.multiply(A, [[1], [1]]), [[0]])

    def test_primitive_chow_annihilator_independent_expansion(self):
        eta = {(0, "A"): F(1), (0, "B"): F(-1)}
        self.assertEqual(r.chow_product({(0, "h"): F(1)}, eta), {})
        self.assertEqual(r.chow_product(eta, eta), {(0, "p"): F(2)})
        self.assertEqual(r.chow_product(eta, {(0, "A"): F(1)}), {(0, "p"): F(1)})
        ell, h = {(1, "1"): F(1)}, {(0, "h"): F(1)}
        for ell_power in range(4):
            term = eta
            for _ in range(ell_power): term = r.chow_product(term, ell)
            for _ in range(3-ell_power): term = r.chow_product(term, h)
            self.assertEqual(term, {})

    def test_norm_identity_on_independent_values(self):
        for a in (F(-1), F(-99, 100), F(3), F(2), F(7, 3)):
            for x in (F(-3), F(0), F(1), F(2), F(5, 3)):
                z2 = (x-a)*(a*x-1)
                self.assertEqual(z2+(x-a)**2, (a+1)*(x-a)*(x-1))
        self.assertEqual(r.norm_identity(), {})

    def test_local_A1_expansion(self):
        for eps in (F(0), F(1, 10), F(-1, 7)):
            for rr in (F(0), F(1), F(2, 3)):
                # Constant-in-z part of z^2-(x-a)(a*x-1).
                x, a = rr-1, eps-1
                self.assertEqual(-(x-a)*(a*x-1), rr*rr-eps*eps-eps*rr*rr+eps*eps*rr)
        out = r.receive_packet(r.fixture("degeneration"))
        self.assertEqual(out["quadratic_determinant"], -1)
        self.assertEqual(out["new_exceptional_orders_N_D"], [1, 1])
        self.assertEqual(out["new_exceptional_function_order"], 0)

    def test_I4_full_boundary_and_nonzero_pairing(self):
        for m in (-3, 0, 1, 4):
            p = r.fixture("degeneration"); p["component_multiplicities"] = [m, m]
            out = r.receive_packet(p)
            self.assertEqual(out["vertical_valuation_vector"], [0, m, 0, -m])
            self.assertEqual(out["central_beta_square"], -4*m*m)
            self.assertEqual(out["boundary_nonzero_in_cohomology"], m != 0)
            matrix = out["central_I4_intersection_matrix"]
            self.assertEqual(r.inherited.multiply(matrix, [[1]]*4), [[0]]*4)
            self.assertEqual(r.inherited.multiply(matrix, [[0], [m], [0], [-m]]),
                             [[0], [-2*m], [0], [2*m]])

    def test_explicit_cut_and_membrane_residual(self):
        for a in ("2", "3", "7/3"):
            for sample in ("-2/3", "0", "1/2"):
                p = r.fixture("detector")
                p["surface_packet"]["parameter"], p["cut_sample"] = a, sample
                out = r.receive_packet(p)
                self.assertLess(F(out["cut_sample"]["f_and_g"]), 0)
                self.assertEqual(out["cut_D_endpoints"], list(reversed(out["cut_E_endpoints"])))
                self.assertFalse(out["membrane_evaluated"])
                self.assertFalse(out["period_lattice_quotient_decided"])
                self.assertFalse(out["regulator_nonzero_at_supplied_parameter_certified"])
                self.assertFalse(out["regulator_indec_at_supplied_parameter_certified"])
        self.assertEqual(r.receive_packet(r.fixture("detector"))["elliptic_j_invariant"], "21952/9")

    def test_product_guard_hostiles(self):
        bad = [("coefficient", "Z"), ("primitive_class", "q^*(A+B)"),
               ("source_grading", "CH^2(S_a,0)_Q"), ("target_grading", "CH^3(Y,1)_Q"),
               ("retraction_normalization", "1"),
               ("requested_claim", "nonzero at a=3"), ("product", "native octic")]
        for key, value in bad:
            p = r.fixture(); p[key] = value
            with self.assertRaises(ValueError, msg=(key, value)): r.receive_packet(p)
        p = r.fixture(); p["surface_packet"]["component_multiplicities"] = [1, 0]
        with self.assertRaises(ValueError): r.receive_packet(p)
        p = r.fixture(); p["quadric_packet"]["cycle_coefficients"] = ["1", "1"]
        with self.assertRaises(ValueError): r.receive_packet(p)
        p = r.fixture(); p["quadric_packet"]["plane_B"] = p["quadric_packet"]["plane_A"]
        with self.assertRaises(ValueError): r.receive_packet(p)

    def test_degeneration_guards(self):
        bad = [("component_multiplicities", [1, 0]), ("component_multiplicities", [True, True]),
               ("component_multiplicities", [1000001, 1000001]),
               ("central_parameter", "1"), ("function", "1"),
               ("resolution", "singular model"),
               ("component_order", ["C_plus", "C_minus", "E_old", "E_new"])]
        for key, value in bad:
            p = r.fixture("degeneration"); p[key] = value
            with self.assertRaises(ValueError, msg=(key, value)): r.receive_packet(p)

    def test_detector_branches_domains_and_injected_bounds_reject(self):
        bad = [("log_branch", "arg in (0,2*pi)"), ("cut_sample", "1"),
               ("cut_sample", "2/4"), ("cut_sample", True),
               ("cut_orientation", "reverse D only"),
               ("membrane_boundary", "D cut without E"),
               ("requested_claim", "nonCM certifies nonzero regulator")]
        for key, value in bad:
            p = r.fixture("detector"); p[key] = value
            with self.assertRaises(ValueError, msg=(key, value)): r.receive_packet(p)
        for a in ("-1", "0", "1", "-3/2", "6/2", "9"*65):
            p = r.fixture("detector"); p["surface_packet"]["parameter"] = a
            with self.assertRaises(ValueError): r.receive_packet(p)
        for key in ("remainder_bound", "period_nonzero", "regulator_certificate"):
            p = r.fixture("detector"); p[key] = "1"
            with self.assertRaises(ValueError): r.receive_packet(p)

    def test_unknown_fields_types_and_copy_isolation(self):
        for mode in ("product", "degeneration", "detector"):
            p = r.fixture(mode); p["benchmark_discharged"] = True
            with self.assertRaises(ValueError): r.receive_packet(p)
            p = r.fixture(mode); saved = deepcopy(p); out = r.receive_packet(p)
            out["input"]["coefficient"] = "Z"
            self.assertEqual(p, saved)
        for p in (None, [], {"receiver": "unknown"}):
            with self.assertRaises(ValueError): r.receive_packet(p)


if __name__ == "__main__":
    unittest.main()
