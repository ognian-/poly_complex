"""Independent exact polynomial and guard checks for the Theory326 receivers."""
from copy import deepcopy
from fractions import Fraction as F
import unittest

import theory326_spectral as r


def inner(v, w):
    return sum((x*y/F(i+j+1) for i, x in enumerate(v) for j, y in enumerate(w)), F(0))


def add(v, w):
    return [(v[i] if i < len(v) else F(0))+(w[i] if i < len(w) else F(0))
            for i in range(max(len(v), len(w)))]


def scale(v, c):
    return [c*x for x in v]


def multiply(v, w):
    out = [F(0)]*(len(v)+len(w)-1)
    for i, x in enumerate(v):
        for j, y in enumerate(w):
            out[i+j] += x*y
    return out


def actual_image(w, singular, a):
    out = [F(0)]*(len(w)+2)
    for j, x in enumerate(w):
        if j >= 2:
            out[j-2] += (-j*(j-1)+(2 if singular else 0))*x
        out[j+2] += a*x
    return out


class CoupledActualOperatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet = r.analysis(r.fixture())

    def test_independent_actual_domain_and_coupling_residual(self):
        p = self.packet
        low, high = map(F, p["uniform_unit_potential_window"])
        polynomials, norms, slopes, variances, means = [], [], [], [], []
        for scalar in p["inherited_scalar_certificates"]:
            witness = scalar["trial_witnesses"][scalar["response"]["witness_index"]]
            w = list(map(F, witness["polynomial"]))
            singular = scalar["kind"] == "singular"
            self.assertEqual(w[0], 0)
            if singular:
                self.assertEqual(w[1], 0)
                self.assertEqual(sum((i+1)*x for i, x in enumerate(w)), 0)
            else:
                self.assertEqual(sum(w), 0)
            norm = inner(w, w)
            polynomials.append(w)
            norms.append(norm)
            slopes.append(inner(w, [F(0), F(0)]+w)/norm)
            vals = []
            for a in (low, high):
                aw = actual_image(w, singular, a)
                mean = inner(w, aw)/norm
                vals.append(inner(aw, aw)/norm-mean**2)
            variances.append(max(vals))
            means.append(inner(w, actual_image(w, singular, high))/norm)
        ws, wo = polynomials
        cross_squared = inner(ws, [F(0)]+wo)**2/(norms[0]*norms[1])
        extra = sum(slopes)-2*cross_squared
        c = p["cluster"]
        self.assertGreater(cross_squared, 0)
        self.assertGreater(extra, 0)
        self.assertEqual(F(c["normalized_trial_coupling_overlap_squared"]), cross_squared)
        self.assertEqual(F(c["coupling_residual_coefficient"]), extra)
        self.assertEqual(F(c["residual_Hilbert_Schmidt_squared_upper"]), sum(variances)+extra/16)
        self.assertEqual(F(c["trial_compression_uniform_upper"]), max(means)+F(17, 4))
        self.assertEqual(F(c["third_eigenvalue_uniform_lower"]), F(127, 4))
        self.assertEqual(F(c["outer_gap_lower"]), F(55, 2)-max(means))
        self.assertGreater(F(c["outer_gap_lower"]), 5)
        self.assertEqual(F(c["positive_physical_spectrum_lower"]), F(19, 4))

    def test_actual_coupling_not_domain_endomorphism_or_fake_block_sum(self):
        p = self.packet
        self.assertTrue(p["original_sector_projection_commutator_nonzero"])
        self.assertFalse(p["coupling_maps_operator_domain_to_itself_required"])
        # An actual singular polynomial has nonzero t*w endpoint at 1, so it
        # cannot be assumed to land in the regular operator domain.
        w = [F(0), F(0), F(1), F(0), F(-3, 5)]
        self.assertEqual(sum((i+1)*x for i, x in enumerate(w)), 0)
        self.assertEqual(sum([F(0)]+w), F(2, 5))
        # V(w,0) has nonzero second component, proving [J,H] !=0 at e!=0.
        self.assertGreater(inner([F(0)]+w, [F(0)]+w), 0)
        self.assertFalse(p["new_first_order_Dirac_realization_claimed"])

    def test_response_and_rank_use_exterior_gap_only(self):
        c = self.packet["cluster"]
        gap = F(c["outer_gap_lower"])
        residual = F(c["residual_Hilbert_Schmidt_squared_upper"])
        self.assertEqual(F(c["outside_cluster_trial_mass_upper"]), residual/gap**2)
        self.assertGreaterEqual(F(c["trace_response_error_upper"])**2, 8*residual/gap**2)
        self.assertEqual(list(map(F, c["uniform_potential_second_response_interval"])), [-1/gap, 0])
        self.assertEqual(list(map(F, c["uniform_coupling_second_response_interval"])), [-4/gap, 0])
        self.assertEqual(F(c["potential_projector_derivative_HS_upper"]), 1/gap)
        self.assertEqual(F(c["coupling_projector_derivative_HS_upper"]), 2/gap)
        self.assertEqual(c["rank_before_coefficient_fibre"], 2)
        self.assertEqual(c["rank_after_coefficient_fibre"], 4)
        self.assertFalse(c["internal_gap_required"])
        self.assertTrue(self.packet["uncoupled_crossing"]["entire_enclosure_inside_shift_window"])
        lo, hi = map(F, c["d_unit_sum_d_unit_potential_interval"])
        self.assertTrue(0 < lo < hi < 2)

    def test_coupling_sign_and_zero_limits_preserve_honest_bounds(self):
        negative, zero = r.fixture(), r.fixture()
        negative["request"]["coupling"] = "-1/4"
        zero["request"]["coupling"] = "0"
        pn, pz = r.analysis(negative), r.analysis(zero)
        self.assertEqual(pn["cluster"], self.packet["cluster"])
        self.assertEqual(pn["block_square_heat_trace_interval"], self.packet["block_square_heat_trace_interval"])
        self.assertFalse(pz["original_sector_projection_commutator_nonzero"])
        inherited = r.prior.analysis(r.prior.fixture())
        self.assertEqual(pz["block_square_heat_trace_interval"], inherited["block_square_heat_trace_interval"])

    def test_heat_full_trace_tail_sorting_and_multiplicity(self):
        p = self.packet
        inherited = r.prior.analysis(r.prior.fixture())
        lo = F(p["heat_comparison_exp_minus_interval"][0])
        baseline = list(map(F, inherited["block_square_heat_trace_interval"]))
        self.assertEqual(list(map(F, p["block_square_heat_trace_interval"])), [lo*baseline[0], baseline[1]/lo])
        tail = F(p["ordered_after_2N_heat_tail_upper"])
        self.assertEqual(tail, F(inherited["block_heat_omitted_tail_upper"])/lo)
        self.assertEqual(F(p["heat_tail_derivative_unit_potential_absolute_upper"]), tail/3)
        self.assertFalse(p["ordered_heat_cutoff_differentiable_everywhere_claimed"])
        self.assertEqual(p["coefficient_fibre_complex_dimension"], 2)
        self.assertNotEqual(F(p["coefficient_projection_normalized_trace"]), 2)
        self.assertFalse(p["coefficient_trace_used_as_spatial_multiplicity"])
        # Exact proxy for the ordering lemma: removing largest 2N heat weights
        # leaves no larger remainder than removing N from each of two sectors.
        sector_a, sector_b = [F(9), F(8), F(7), F(6)], [F(5), F(4), F(3), F(2)]
        self.assertLessEqual(sum(sorted(sector_a+sector_b, reverse=True)[4:]),
                             sum(sector_a[2:])+sum(sector_b[2:]))

    def test_strict_coupling_guards(self):
        changes = [("coupling", "2"), ("coupling", "1/4 "), ("coupling", True),
                   ("coupling_radius", "0"), ("coupling_radius", "2"),
                   ("coupling_operator", "arbitrary-symmetric-matrix"),
                   ("boundary", "formal-robin"), ("shift_radius", "8"),
                   ("precision_bits", "25"), ("heat_terms", "33"),
                   ("heat_time", "100")]
        for key, value in changes:
            with self.subTest(key=key, value=value):
                spec = r.fixture()
                spec["request"][key] = value
                with self.assertRaises(ValueError):
                    r.analysis(spec)
        p = r.fixture()
        p["request"]["supplied_gap"] = "10"
        with self.assertRaises(ValueError):
            r.analysis(p)

    def test_physical_dilation(self):
        spec = r.fixture()
        spec["request"].update({"length": "2", "amplitude": "1/4", "heat_time": "4/3"})
        p = r.analysis(spec)
        self.assertEqual(p["block_square_heat_trace_interval"], self.packet["block_square_heat_trace_interval"])
        self.assertEqual(p["cluster"]["outer_gap_lower"], self.packet["cluster"]["outer_gap_lower"])
        self.assertEqual(F(p["cluster"]["positive_physical_spectrum_lower"]), F(19, 16))
        self.assertEqual(F(p["cluster"]["physical_potential_Taylor_remainder_coefficient"]),
                         F(self.packet["cluster"]["physical_potential_Taylor_remainder_coefficient"])/4)


class CyclicLogApproximationTests(unittest.TestCase):
    def test_log_intervals_by_independent_positive_tail(self):
        # No binary reduction: a separate, slower atanh sum encloses these
        # arguments and checks intersection against the fast implementation.
        for x in (F(1), F(2), F(3, 2), F(7, 4), F(5, 4)):
            z = (x-1)/(x+1)
            partial = sum((2*z**(2*j+1)/F(2*j+1) for j in range(80)), F(0))
            tail = 2*z**161/(161*(1-z*z))
            lo, hi = r.log_interval(x)
            self.assertLessEqual(lo, partial)
            self.assertGreaterEqual(hi, partial+tail)
            inverse_low, inverse_high = r.log_interval(1/x)
            self.assertLessEqual(inverse_low, -lo)
            self.assertGreaterEqual(inverse_high, -hi)
        lo, hi = r.log_interval(F(2))
        self.assertTrue(F(69, 100) < lo < hi < F(7, 10))
        self.assertEqual(r.log_interval(F(1)), (0, 0))
        with self.assertRaises(ValueError):
            r.log_interval(F(0))

    def test_exact_formula_radial_gate_and_rate_both_sides(self):
        for n in (1, 2, 8, 32, 64):
            for radius in (1+F(1, n*n), 1/(1+F(1, n*n))):
                p = r.trace_analysis({**r.trace_fixture(), "degree": n, "radius": str(radius)})
                self.assertEqual(F(p["finite_determinant"]), (radius**n-1)**2)
                self.assertEqual(F(p["gate_quantity"]), 1-min(radius, 1/radius)**n)
                self.assertTrue(p["polynomial_separation_gate_passed"])
                self.assertTrue(p["polynomial_rate_claimed"])
                errlo, errhi = map(F, p["absolute_error_interval"])
                self.assertTrue(0 <= errlo <= errhi)
                self.assertLessEqual(errhi, F(p["certified_error_upper"])+F(1, 1 << 20))
                finite, diffuse = [list(map(F, p[k])) for k in ("normalized_logdet_interval", "diffuse_logdet_interval")]
                self.assertLessEqual(finite[0], diffuse[1]-errlo)
                self.assertGreaterEqual(finite[1], diffuse[0]-errhi)
                self.assertEqual(p["finite_kernel_trace"], "0")

    def test_exceptional_kernel_and_empty_product(self):
        for n in (1, 2, 7, 32):
            p = r.trace_analysis({**r.trace_fixture(), "degree": n, "radius": "1"})
            self.assertEqual(F(p["finite_determinant"]), 0)
            self.assertEqual(F(p["finite_reduced_determinant"]), n*n)
            self.assertEqual(F(p["finite_kernel_trace"]), F(1, n))
            self.assertTrue(p["kernel_exception_handled_separately"])
            self.assertIsNone(p["polynomial_separation_gate_passed"])
            self.assertEqual(p["absolute_error_interval"], p["normalized_logdet_interval"])
        self.assertEqual(r.trace_analysis({**r.trace_fixture(), "degree": 1, "radius": "1"})["normalized_logdet_interval"], ["0", "0"])

    def test_failed_gate_not_misreported_and_superexponential_hostile(self):
        p = r.trace_analysis({**r.trace_fixture(), "degree": 8, "radius": str(1+F(1, 2**64))})
        self.assertFalse(p["polynomial_separation_gate_passed"])
        self.assertFalse(p["polynomial_rate_claimed"])
        self.assertFalse(p["gate_failure_is_divergence_claim"])
        for n in (1, 8, 32):
            h = r.hostile_sampling(n)
            self.assertEqual(F(h["finite_determinant"]), F(h["radius_power_minus_one"])**2)
            self.assertEqual(F(h["normalized_logdet_log2_coefficient"]), -2*n)
            self.assertEqual(h["finite_kernel_trace"], "0")
            self.assertFalse(h["algebraic_radius_misrepresented_as_rational"])

    def test_deck_action_obstruction_survives_spectral_equality(self):
        # n=2,z=1,r=3/2; D=diag(1,-1), U=[[0,1],[1,0]].
        radius = F(3, 2)
        A = [[-F(1), radius], [radius, -F(1)]]
        D = [[F(1), F(0)], [F(0), -F(1)]]
        def mm(a, b):
            return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        da, ad = mm(D, A), mm(A, D)
        commutator = [[da[i][j]-ad[i][j] for j in range(2)] for i in range(2)]
        self.assertEqual(commutator, [[0, 3], [-3, 0]])
        L = mm(A, A)
        conjugate = mm(mm(D, L), D)
        self.assertEqual(sum(L[i][i] for i in range(2)), sum(conjugate[i][i] for i in range(2)))
        self.assertEqual(L[0][0]*L[1][1]-L[0][1]*L[1][0],
                         conjugate[0][0]*conjugate[1][1]-conjugate[0][1]*conjugate[1][0])

    def test_trace_guard_rejections(self):
        for key, value in (("degree", True), ("degree", 129), ("radius", "0"),
                           ("radius", "1/1"), ("radius", 1), ("base_phase", True),
                           ("trace", "normalized-Haar"), ("kernel_convention", "ordinary-determinant"),
                           ("gate_constant", "0"), ("gate_power", 0), ("precision_bits", 33)):
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    r.trace_analysis({**r.trace_fixture(), key: value})


class NativeContractionTests(unittest.TestCase):
    def test_forcing_and_exact_actual_residual_reconstruction(self):
        p = r.contraction_analysis(r.contraction_fixture())
        us, uo = [list(map(F, v)) for v in p["trial_polynomials"]]
        self.assertEqual(us[0], 0)
        self.assertEqual(us[1], 0)
        self.assertEqual(sum((i+1)*x for i, x in enumerate(us)), 0)
        self.assertEqual(sum(uo), 0)
        hs = add(actual_image(us, True, F(1)), scale([F(0)]+uo, F(1, 4)))
        ho = add(actual_image(uo, False, F(1)), scale([F(0)]+us, F(1, 4)))
        fs, fo = [list(map(F, v)) for v in p["forcing_polynomials"]]
        residual_s = add(add(hs, multiply(us, us)), scale(fs, -F(1)))
        residual_o = add(add(ho, multiply(uo, uo)), scale(fo, -F(1)))
        self.assertEqual(residual_s[:3], [0, -F(1, 8), F(1, 8)])
        self.assertTrue(all(x == 0 for x in residual_s[3:]))
        self.assertTrue(all(x == 0 for x in residual_o))
        self.assertEqual(F(p["alpha1"]), F(1, 32))

    def test_contraction_constants_and_error_rate(self):
        p = r.contraction_analysis(r.contraction_fixture())
        self.assertEqual(F(p["coercivity_lower"]), F(35, 4))
        self.assertEqual(F(p["inverse_Linfinity_bound"]), F(12, 35))
        self.assertEqual(F(p["contraction_constant"]), F(3, 70))
        self.assertEqual(F(p["invariant_ball_image_radius_upper"]), F(27, 2240))
        self.assertEqual(F(p["solution_correction_norm_upper"]), F(3, 268))
        errors = list(map(F, p["iteration_error_bounds"]))
        for left, right in zip(errors, errors[1:]):
            self.assertEqual(right/left, F(3, 70))
        self.assertTrue(p["iteration_exists_on_actual_infinite_dimensional_receiver"])
        self.assertFalse(p["iterates_numerically_evaluated"])
        self.assertFalse(p["source_global_KE_theorem_reproved"])
        self.assertFalse(p["output_is_Kahler_Einstein_metric"])

    def test_nonzero_shift_coupling_and_zero_trial_are_supported(self):
        p = r.contraction_analysis({**r.contraction_fixture(), "shift": "-4", "coupling": "-1",
                                    "trial_scale": "0"})
        self.assertEqual(F(p["coercivity_lower"]), 4)
        self.assertEqual(F(p["inverse_Linfinity_bound"]), F(3, 4))
        self.assertTrue(all(F(x) == 0 for poly in p["trial_polynomials"] for x in poly))
        self.assertTrue(p["unique_in_certified_ball"])

    def test_honest_ball_domain_and_source_guard_rejections(self):
        for key, value in (("domain", "formal-Robin"), ("norm", "source-KE-H5"),
                           ("potential", "-1"), ("trial_scale", "-1/32"),
                           ("coupling", "2"), ("ball_radius", "1/1000"),
                           ("residual_scale", "1"), ("iteration_bound", 17),
                           ("potential", "1/1")):
            with self.subTest(key=key, value=value):
                with self.assertRaises(ValueError):
                    r.contraction_analysis({**r.contraction_fixture(), key: value})
        p = r.contraction_fixture()
        p["supplied_inverse_norm"] = "1/10"
        with self.assertRaises(ValueError):
            r.contraction_analysis(p)


if __name__ == "__main__":
    unittest.main()
