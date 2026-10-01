"""Independent exact controls for operator-covariance companion, not analysis."""
from copy import deepcopy
from fractions import Fraction as Q
import json
import unittest

import theory342_pole as p


class ForcingCovarianceTests(unittest.TestCase):
    def test_actual_profiles_and_frozen_guards(self):
        for mode in p.MODES:
            result = p.receive_packet(p.fixture(mode))["analysis"]["result"]
            self.assertEqual(result["isometry_det"], "1")
            self.assertEqual(result["basis_profile"]["Schur_heat_exponent"], 3)
            self.assertFalse(result["standing_hard_gate_changed"])
            self.assertFalse(result["cutoff_integrals_actual_eigencomponents_or_effective_chart_supplied"])
            self.assertFalse(result["finite_controls"]["finite_controls_are_actual_Abel_eigencomponents"])

    def test_rational_rotation_and_translation(self):
        packet = p.fixture()
        packet["chart_translation"] = ["1/3", "-1/2", "0", "0", "2", "0"]
        packet["boundary"] = "absolute"
        result = p.receive_packet(packet)["analysis"]["result"]
        self.assertEqual(result["translation"], packet["chart_translation"])
        r = p.orthogonal_chart(packet["chart_matrix"])
        for i in range(6):
            for j in range(6):
                self.assertEqual(sum(r[i][k]*r[j][k] for k in range(6)), int(i == j))

    def test_nonisometry_and_orientation_hostiles(self):
        for value in ("2", "-1"):
            packet = p.fixture()
            packet["chart_matrix"] = [[str(int(i == j)) for j in range(6)] for i in range(6)]
            packet["chart_matrix"][0][0] = value
            with self.assertRaises(ValueError):
                p.receive_packet(packet)
        packet = p.fixture()
        packet["chart_matrix"][0][0] = 0.6
        with self.assertRaises(ValueError):
            p.receive_packet(packet)

    def test_complex_minors_and_independent_Gram_determinant(self):
        b, q = [p.Gaussian(1), p.I, p.Gaussian(2, 1)], [p.Gaussian(2), p.Gaussian(1, -1), p.I]
        matrices = [p.basis(p.fixture()["force_basis"])[0],
            [[p.Gaussian(1, 1), p.Gaussian(2)], [p.I, p.Gaussian(1, -1)]],
            [[p.Gaussian(), p.Gaussian(2)], [p.Gaussian(3), p.I]]]
        for c in matrices:
            det = c[0][0]*c[1][1]-c[0][1]*c[1][0]
            bp, qp = p.mix_forces(b, q, c)
            for i in range(3):
                for j in range(3):
                    self.assertEqual(bp[i]*qp[j]-qp[i]*bp[j], det*(b[i]*q[j]-q[i]*b[j]))
            w = [Q(1), Q(3, 4), Q(1, 2)]
            def inner(v, z):
                return sum((a*p.heat.conjugate(bb)*ww for a, bb, ww in zip(v, z, w)), p.Gaussian())
            def gram_det(v, z):
                return inner(v, v).real*inner(z, z).real-p.metric.norm(inner(v, z))
            self.assertEqual(gram_det(bp, qp), p.metric.norm(det)*gram_det(b, q))

    def test_measure_atom_collision_keeps_multiplicity(self):
        b = [p.Gaussian(1), p.Gaussian(2), p.I]
        q = [p.I, p.Gaussian(1), p.Gaussian(3)]
        result = p.exterior_atoms(b, q, [1, 1, 1])
        expected = sum(p.metric.norm(b[i]*q[j]-q[i]*b[j]) for i in range(3) for j in range(i+1, 3))
        self.assertEqual(result, {2: expected})

    def test_singular_basis_rejected(self):
        packet = p.fixture("force-basis")
        packet["force_basis"] = [[["1", "0"], ["2", "0"]], [["2", "0"], ["4", "0"]]]
        with self.assertRaises(ValueError):
            p.receive_packet(packet)

    def test_swapped_basis_changes_actual_Schur_threshold_not_Delta(self):
        packet = p.fixture("force-basis")
        packet["force_basis"] = [[["0", "0"], ["1", "0"]], [["1", "0"], ["0", "0"]]]
        profile = p.receive_packet(packet)["analysis"]["result"]["basis_profile"]
        self.assertEqual(profile["Delta_heat_exponent"], 7)
        self.assertEqual(profile["Schur_heat_exponent"], 4)
        self.assertEqual(profile["Schur_leading_coefficient"], "C_B0")
        self.assertEqual(profile["determinant_scale"], "1")
        self.assertEqual(profile["Schur_Mellin_initial_half_plane"], "Re(s)>4")

    def test_schur_scale_all_first_row_cases(self):
        c = [[p.Gaussian(2), p.I], [p.Gaussian(), p.Gaussian(3)]]
        self.assertEqual(p.basis_profile(c)["Schur_leading_scale"], "9")
        c = [[p.Gaussian(), p.Gaussian(2)], [p.Gaussian(3), p.I]]
        profile = p.basis_profile(c)
        self.assertEqual(profile["Schur_leading_scale"], "9")
        self.assertEqual(profile["first_force_normal_order"], 2)

    def test_full_cutoff_residual_including_quadratic_piece(self):
        b, q, db, dq = [p.Gaussian(1), p.I], [p.I, p.Gaussian(2)], [p.Gaussian(3), p.I], [p.Gaussian(1, 1), p.Gaussian(4)]
        delta = p.cutoff_exterior_delta(b, q, db, dq)
        omitted_quadratic = False
        for i in range(2):
            for j in range(2):
                direct = (b[i]+db[i])*(q[j]+dq[j])-(q[i]+dq[i])*(b[j]+db[j])-(b[i]*q[j]-q[i]*b[j])
                self.assertEqual(delta[i, j], direct)
                self.assertEqual(delta[i, j], -delta[j, i])
                omitted_quadratic |= db[i]*dq[j]-dq[i]*db[j] != p.Gaussian()
        self.assertTrue(omitted_quadratic)

    def test_spectral_projection_residual_factor_half(self):
        b, q = [p.Gaussian(1), p.I], [p.I, p.Gaussian(2)]
        db, dq = [p.Gaussian(1), p.Gaussian()], [p.Gaussian(), p.Gaussian(1)]
        delta = p.cutoff_exterior_delta(b, q, db, dq)
        old = {(i, j): b[i]*q[j]-q[i]*b[j] for i in range(2) for j in range(2)}
        direct = sum(p.metric.norm(old[k]+delta[k])-p.metric.norm(old[k]) for k in old)/2
        cross = sum((old[k]*p.heat.conjugate(delta[k]) for k in old), p.Gaussian())
        residual = cross.real+sum(p.metric.norm(delta[k]) for k in old)/2
        self.assertEqual(direct, residual)

    def test_norm_only_hostile_and_coefficient_guards(self):
        c = p.finite_controls()["norm_only_hostile"]
        self.assertNotEqual(c["first_atoms"], c["second_atoms"])
        packet = p.fixture()
        for key, value in (("chart_transport", "same cube no domain transport"),
                           ("cutoff_transport", "keep only leading coefficient"),
                           ("boundary", "mixed"), ("automatic_promotions", 1)):
            changed = deepcopy(packet)
            changed[key] = value
            with self.assertRaises(ValueError):
                p.receive_packet(changed)

    def test_certificate_json_and_determinism(self):
        a, b = p.certificate(), p.certificate()
        self.assertEqual(a, b)
        json.dumps(a, sort_keys=True)
        self.assertEqual(a["swapped_basis"]["leading_pole_guaranteed"], 4)


if __name__ == "__main__":
    unittest.main()
