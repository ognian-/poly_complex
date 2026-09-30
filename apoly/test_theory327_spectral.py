from copy import deepcopy
from fractions import Fraction as F
import unittest

import theory327_spectral as r


def add(*matrices):
    return [[sum(a[i][j] for a in matrices) for j in range(len(matrices[0][0]))]
            for i in range(len(matrices[0]))]


def scale(a, c):
    return [[c*x for x in row] for row in a]


def commutator(a, b):
    return add(r.matmul(a, b), scale(r.matmul(b, a), -1))


class MixedResponseTests(unittest.TestCase):
    def test_actual_domain_and_quantitative_gap(self):
        p = r.analysis(r.fixture())
        self.assertEqual(F(p["ground_overlap_uniform_lower"]), F(21917, 65536))
        self.assertGreater(F(p["ground_overlap_uniform_lower"]), F(1, 3))
        self.assertGreater(F(p["internal_gap_uniform_lower"]), F(1, 16))
        gap = F(p["inherited"]["cluster"]["outer_gap_lower"])
        self.assertEqual(F(p["Hessian_absolute_entry_upper"][0][0]), 1/gap)
        self.assertEqual(F(p["Hessian_absolute_entry_upper"][0][2]), 2/gap)
        self.assertEqual(F(p["projector_second_mixed_HS_upper"][1][2]), 16/gap**2)
        self.assertFalse(p["projector_second_bound_uses_internal_gap"])

    def test_zero_floor_has_no_uniform_internal_gap(self):
        p = r.fixture()
        p["minimum_coupling"] = "0"
        self.assertEqual(r.analysis(p)["internal_gap_uniform_lower"], "0")
        self.assertFalse(r.analysis(p)["zero_coupling_uniform_internal_gap_claimed"])

    def test_literal_point_must_belong_to_gap_annulus(self):
        p = r.fixture()
        p["operator"]["request"]["coupling"] = "0"
        self.assertRaises(ValueError, r.analysis, p)
        p["minimum_coupling"] = "0"
        self.assertEqual(r.analysis(p)["internal_gap_uniform_lower"], "0")

    def test_degenerate_cluster_exact_second_jet(self):
        h = [[F(1), 0, 0], [0, F(1), 0], [0, 0, F(7)]]
        z = [[F(1), 2, 3], [2, 0, 4], [3, 4, 5]]
        w = [[F(2), 0, 1], [0, -1, 2], [1, 2, 3]]
        p = [[F(1), 0, 0], [0, F(1), 0], [0, 0, F(0)]]
        jet = r.finite_projection_jet([1, 1, 7], z, w)
        dz, dw, dd = [jet[k] for k in ("P_z", "P_w", "P_zw")]
        zeros = [[F(0)]*3 for _ in range(3)]
        self.assertEqual(add(r.matmul(p, dd), r.matmul(dd, p), scale(dd, -1),
                             r.matmul(dz, dw), r.matmul(dw, dz)), zeros)
        self.assertEqual(add(commutator(h, dd), commutator(z, dw), commutator(w, dz)), zeros)
        self.assertEqual(dd, r.finite_projection_jet([1, 1, 7], w, z)["P_zw"])
        self.assertEqual(jet["sum_mixed_Hessian"], -F(11, 3))
        self.assertLessEqual(r.finite_projection_jet([1, 1, 7], z, z)["sum_mixed_Hessian"], 0)

    def test_strict_hostiles(self):
        p = r.fixture()
        p["supplied_internal_gap"] = "1"
        self.assertRaises(ValueError, r.analysis, p)
        p = r.fixture()
        p["minimum_coupling"] = "1/2"
        self.assertRaises(ValueError, r.analysis, p)
        p = r.fixture()
        p["operator"]["request"]["coupling_operator"] = "arbitrary-matrix"
        self.assertRaises(ValueError, r.analysis, p)


class CubicCorrectionTests(unittest.TestCase):
    def test_exact_constants_and_native_boundary(self):
        p = r.contraction_analysis(r.contraction_fixture())
        self.assertEqual(F(p["quadratic_Lipschitz_constant"]), F(3, 16))
        self.assertEqual(F(p["contraction_constant"]), F(9, 1120))
        self.assertEqual(F(p["solution_correction_upper"]), F(12, 1111))
        s, o = [list(map(F, x)) for x in p["trial_polynomials"]]
        self.assertEqual(s[0], 0)
        self.assertEqual(s[1], 0)
        self.assertEqual(sum((i+1)*x for i, x in enumerate(s)), 0)
        self.assertEqual(sum(o), 0)
        self.assertFalse(p["infinite_inverse_numerically_applied"])
        self.assertFalse(p["KE_metric_constructed"])

    def test_forcing_independent_polynomial_evaluation(self):
        p = r.contraction_analysis(r.contraction_fixture())
        for t in (F(1, 3), F(1, 2), F(4, 5)):
            def ev(c):
                return sum(F(x)*t**i for i, x in enumerate(c))
            us, uo = [ev(c) for c in p["trial_polynomials"]]
            for sector, idx, own, other in (("singular", 0, us, uo), ("regular", 1, uo, us)):
                c = list(map(F, p["trial_polynomials"][idx]))
                second = sum(i*(i-1)*x*t**(i-2) for i, x in enumerate(c) if i >= 2)
                h = -second+(2*own/t**2 if sector == "singular" else 0)+t*t*own+t*other/4
                self.assertEqual(ev(p["forcing_polynomials"][idx]), h+(us*us+uo*uo)*own+ev(p["residual_polynomials"][idx]))

    def test_failed_ball_and_changed_nonlinearity_reject(self):
        p = r.contraction_fixture()
        p["ball_radius"] = "1/10000"
        self.assertRaises(ValueError, r.contraction_analysis, p)
        p = r.contraction_fixture()
        p["nonlinearity"] = "componentwise-square"
        self.assertRaises(ValueError, r.contraction_analysis, p)


class EquivariantTorusTests(unittest.TestCase):
    def test_actual_chain_and_action_on_basis(self):
        n, rx, ry = 3, F(3, 2), F(4, 3)
        # Independent dictionary group algebra; right translations commute
        # with every left deck translation, not with the old diagonal action.
        def translate(v, dx, dy):
            return {((x+dx)%n, (y+dy)%n): c for (x, y), c in v.items()}
        def combine(v, w, a=1, b=1):
            return {k: a*v.get(k, 0)+b*w.get(k, 0) for k in set(v)|set(w)}
        def ax(v):
            return combine(translate(v, 1, 0), v, rx, -1)
        def ay(v):
            return combine(translate(v, 0, 1), v, ry, -1)
        for x in range(n):
            for y in range(n):
                v = {(x, y): F(1)}
                self.assertTrue(all(c == 0 for c in combine(ay(ax(v)), ax(ay(v)), 1, -1).values()))
                self.assertEqual(ax(translate(v, 1, 2)), translate(ax(v), 1, 2))
                self.assertEqual(ay(translate(v, 1, 2)), translate(ay(v), 1, 2))

    def test_critical_reduced_determinant_and_kernel(self):
        p = r.trace_analysis(r.trace_fixture())
        self.assertEqual(F(p["finite_determinant"]), 0)
        self.assertEqual(F(p["finite_reduced_determinant"]), 21143266346926080000)
        self.assertEqual(p["kernel_dimensions"], [1, 2, 1])
        self.assertEqual(F(p["normalized_degree_zero_kernel_trace"]), F(1, 36))
        self.assertTrue(p["deck_equivariant_in_every_degree"])
        self.assertIsNotNone(p["finite_to_Haar_log_error_upper"])

    def test_n2_weighted_spectrum_independent(self):
        p = {**r.trace_fixture(), "degree": 2, "radius_x": "3/2", "radius_y": "5/4"}
        a = r.trace_analysis(p)
        product = F(1)
        for sx in (-1, 1):
            for sy in (-1, 1):
                product *= (F(3, 2)*sx-1)**2+(F(5, 4)*sy-1)**2
        self.assertEqual(F(a["finite_determinant"]), product)
        self.assertEqual(a["kernel_dimensions"], [0, 0, 0])
        self.assertGreater(F(a["uniform_positive_gap_lower"]), 0)

    def test_kernel_convention_and_old_action_reject(self):
        for key, value in (("kernel_convention", "ordinary-determinant"), ("deck_action", "diagonal-character")):
            p = {**r.trace_fixture(), key: value}
            self.assertRaises(ValueError, r.trace_analysis, p)
        p = {**r.trace_fixture(), "dimension": 1}
        self.assertRaises(ValueError, r.trace_analysis, p)


if __name__ == "__main__":
    unittest.main()
