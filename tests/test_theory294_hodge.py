"""Exact native two-parameter identities, source reconstruction and hostiles."""
from pathlib import Path
import sys
import unittest
import sympy as q

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from apoly import theory294_hodge as h


class NativeConnection(unittest.TestCase):
    def test_literal_projector_preserves_family(self):
        self.assertTrue(h.projector_audit()["both_perturbations_invariant"])
        self.assertEqual(h.projector_audit()["group_order"], 512)

    def test_regular_flat_connection_and_origin_reconstruction(self):
        Ns, Nt = h.regular_connection()
        self.assertEqual(Ns.diff(h.U), q.zeros(24))
        self.assertEqual(Nt.diff(h.S), q.zeros(24))
        self.assertEqual(h.clean_matrix(Ns*Nt-Nt*Ns), q.zeros(24))
        self.assertEqual(Ns.subs(h.S, 0), h.direct_fermat_connection((4, 4, 0, 0, 0, 0)))
        self.assertEqual(Nt.subs(h.U, 0), h.direct_fermat_connection((0, 0, 0, 4, 4, 0)))

    def test_tensor_normalization_is_actual_not_assumed(self):
        self.assertTrue(h.normalized_block_audit()["tensor_identity_exact"])

    def test_old_line_overlap(self):
        Ns, Nt = h.regular_connection()
        old_line = (Ns-Nt).subs({h.S: h.prior.T, h.U: -h.prior.T})
        self.assertEqual(h.clean_matrix(old_line-h.prior.regular_chart()[1]), q.zeros(24))


class ExactGerms(unittest.TestCase):
    def test_scalar_gauge_and_common_ratio(self):
        data = h.projective_coordinate()
        self.assertFalse(data["finite_jet_used_as_proof"])
        self.assertEqual(data["series_through_degree7"].coeff(h.S, 3), q.Rational(11, 192))
        # Independent scalar hypergeometric recurrence gives the same ratio.
        for p in (1, 3):
            coeff = [q.Integer(1), q.Integer(0)]+[q.Integer(0)]*6
            odd = [q.Integer(0), q.Integer(1)]+[q.Integer(0)]*6
            for n in range(6):
                factor = (n+q.Rational(p, 4))**2/(4*(n+2)*(n+1))
                coeff[n+2] = factor*coeff[n]
                odd[n+2] = factor*odd[n]
            ratio = q.series(sum(v*h.S**n for n, v in enumerate(odd))/sum(v*h.S**n for n, v in enumerate(coeff)), h.S, 0, 8).removeO()
            self.assertEqual(ratio, data["series_through_degree7"])

    def test_complete_rational_cases(self):
        cases = {(0, 0, 0, 0): "whole-base", (1, 2, 0, 0): "old-AB-control",
                 (0, 0, 1, 2): "old-CD-control", (1, 0, 1, 0): "reduced-isolated-origin",
                 (1, 0, 1, -1): "new-smooth-mixed-curve"}
        for coefficients, expected in cases.items():
            self.assertEqual(h.marked_hodge_germ(coefficients)["kind"], expected)

    def test_mixed_curve_is_not_its_tangent_line(self):
        data = h.marked_hodge_germ((1, 0, 1, -1))
        self.assertNotEqual(data["nonzero_cubic_coefficient"], 0)
        self.assertNotEqual(data["tangent_slope"], 1)
        self.assertNotEqual(data["tangent_slope"], -1)
        self.assertEqual(h.mixed_hodge_plane(1)["intersection_Gram"], 96*q.eye(2))

    def test_coefficient_and_order_guards(self):
        for coefficients in ((1, 0, 1), (1.0, 0, 1, -1), (q.sqrt(2), 0, 1, 0)):
            with self.assertRaises(ValueError):
                h.marked_hodge_germ(coefficients)
        for invalid in (0, -1, True, 1.0):
            with self.assertRaises(ValueError):
                h.binary_horizontal_jets(1, invalid)
        for invalid in (True, 2):
            with self.assertRaises(ValueError):
                h.binary_connection(invalid)

    def test_old_producer_has_exact_scope_obstruction(self):
        data = h.diagonal_producer_obstruction()
        self.assertEqual(data["necessary_parameter_equation"], h.S**2-h.U**2)
        self.assertTrue(data["not_a_general_cycle_obstruction"])


class CalibratedInverse(unittest.TestCase):
    def test_independently_supplied_column(self):
        # Literal external column fixture; the inverse receives no coefficients.
        column = q.zeros(24, 1)
        z, a = h.ZETA, h.prior.a
        column[6] = 512*a*a*(z*z+q.Rational(2, 3)-3*z**3+4*z)
        column[9] = 1024*a*a*(-z*z+q.Rational(2, 3)-3*z+4*z**3)
        column[14] = 512*a*a*(z*z+q.Rational(2, 3)+3*z**3-4*z)
        column[17] = 1024*a*a*(-z*z+q.Rational(2, 3)+3*z-4*z**3)
        result = h.calibrated_class_inverse(column, comparison_reference="test fixture actual-cycle calibration, independently expanded")
        self.assertEqual(result["coefficients_A_B_C_D"], (1, q.Rational(2, 3), -3, 4))
        self.assertEqual(result["exact_residual"], q.zeros(24, 1))
        self.assertFalse(result["external_comparison_provenance_verified_by_this_function"])

    def test_rational_de_rham_is_not_rational_Betti(self):
        column = q.zeros(24, 1)
        column[6] = 1
        with self.assertRaises(ValueError):
            h.calibrated_class_inverse(column, comparison_reference="unjustified rational-polynomial claim")

    def test_full_residual_and_missing_calibration_rejected(self):
        column = h.prior.special_cycles()["initial_residue_columns"][:, 0]
        with self.assertRaises(ValueError):
            h.calibrated_class_inverse(column, comparison_reference="")
        column[0] = 1
        with self.assertRaises(ValueError):
            h.calibrated_class_inverse(column, comparison_reference="outside-sector hostile")

    def test_floating_zero_cannot_bypass_exact_input_guard(self):
        for original in ([0]*24, list(h.prior.special_cycles()["initial_residue_columns"][:, 0])):
            # Assignment into a sparse SymPy matrix may erase Float(0) before
            # the API sees it. Preserve the actual literal payload here.
            original[0] = q.Float(0)
            for column in (original, q.Matrix(original), [[entry] for entry in original]):
                with self.assertRaises(ValueError):
                    h.calibrated_class_inverse(column, comparison_reference="inexact zero hostile")
        with self.assertRaises(ValueError):
            h.calibrated_class_inverse([0.0]+[0]*23, comparison_reference="literal Python float zero")


class UnprojectedReconstruction(unittest.TestCase):
    def test_exact_period_multiplication_ranks(self):
        data = h.period_kernel_reconstruction()
        self.assertEqual([r["kernel_dimension"] for r in data["stages"]], [2, 43])
        self.assertEqual([r["multiplication_rank"] for r in data["stages"]], [19, 83])
        self.assertTrue(data["all_six_factor_annihilations_exact"])

    def test_complementary_quartic_and_projection_hostiles(self):
        data = h.period_kernel_reconstruction()
        self.assertFalse(data["degree4_period_kernel_selects_surface_uniquely"])
        self.assertNotEqual(data["actual_surface_quartic"], data["complementary_quartic"])
        self.assertNotEqual(data["projected_class_hostile_q1_product"], 0)


class IntegralBoundaries(unittest.TestCase):
    def test_actual_correspondence_denominator_not_Gram_shortcut(self):
        data = h.integral_denominator_bounds()
        self.assertEqual(data["actual_integral_multiple_of_each_marked_class"], 1024)
        self.assertEqual(data["integral_sublattice_determinant"], 2**100)
        self.assertFalse(data["A_B_C_D_integrality_established"])
        self.assertIsNone(data["exact_index"])
        # Gram32I alone permits distinct integral lattices in the same Q-space.
        self.assertEqual((2*q.eye(4)).T*(32*q.eye(4))*(2*q.eye(4)), 128*q.eye(4))
        self.assertEqual((q.eye(4)/4).T*(32*q.eye(4))*(q.eye(4)/4), 2*q.eye(4))


if __name__ == "__main__":
    unittest.main(verbosity=2)
