"""Independent rational companions and hostile gates for parameter/heat proofs."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory323_rdic as r


def dot_poly(a, b):
    # Direct double integration, not production polynomial multiplication.
    return sum((x*y/F(i+j+1) for i, x in enumerate(a) for j, y in enumerate(b)), F(0))


def decode_q(value):
    return r.old.q(F(value["rational"]), F(value["sqrt233_coefficient"]))


class ActualParameterHeatTests(unittest.TestCase):
    def test_independent_trial_integrals_and_actual_endpoint_conditions(self):
        expected = {
            "singular": ([F(10), F(61, 99)], [F(5), F(100, 99), F(6836, 127413)]),
            "regular": ([F(306, 31), F(193, 682)], [F(108, 961), F(276, 10571), F(208675, 6046612)]),
        }
        for kind in ("singular", "regular"):
            data = r.trial_data(kind)
            w = data["polynomial"]
            w_at_one, deriv_at_one = sum(w), sum(i*w[i] for i in range(len(w)))
            if kind == "singular":
                self.assertEqual(w[:2], [0, 0])
                self.assertEqual(w_at_one+deriv_at_one, 0)
            else:
                self.assertEqual(w[0], 0)
                self.assertEqual(w_at_one, 0)
            self.assertEqual(data["mean"], expected[kind][0])
            self.assertEqual(data["variance"], expected[kind][1])
            self.assertEqual(dot_poly(w, w), data["norm_squared"])
            for potential in (F(0), F(1, 3), F(7), F(23)):
                aw = [F(0)]*(len(w)+2)
                for i, c in enumerate(w):
                    if i >= 2:
                        aw[i-2] -= i*(i-1)*c
                        if kind == "singular":
                            aw[i-2] += 2*c
                    aw[i+2] += potential*c
                mean = dot_poly(w, aw)/dot_poly(w, w)
                variance = dot_poly(aw, aw)/dot_poly(w, w)-mean**2
                self.assertEqual(mean, sum(c*potential**i for i, c in enumerate(expected[kind][0])))
                self.assertEqual(variance, sum(c*potential**i for i, c in enumerate(expected[kind][1])))
                self.assertGreater(variance, 0)

    def test_exact_square_root_intervals_and_negative_branch_order(self):
        widths = []
        for bits in (4, 8, 16, 32):
            lo, hi = r.sqrt233_interval(bits)
            self.assertLess(lo*lo, 233)
            self.assertGreater(hi*hi, 233)
            widths.append(hi-lo)
            for branch in ("+", "-"):
                pilot = r.pilot(branch, F(1), F(1), bits)
                al, ah = map(F, pilot["unit_potential_rational_interval"])
                if branch == "+":
                    self.assertEqual((al, ah), ((29+lo)/2, (29+hi)/2))
                else:
                    self.assertEqual((al, ah), ((29-hi)/2, (29-lo)/2))
                self.assertLess(al, ah)
                self.assertGreater(al, 0)
        self.assertTrue(all(x > y for x, y in zip(widths, widths[1:])))

    def test_rational_Temple_intervals_and_nontrivial_actual_gap(self):
        out = r.receive_packet(r.fixture())["spectral_parameter_certificate"]
        initial = out["endpoints"][0]["ground_state_pilot"]
        for square in initial["scalar_squares"].values():
            mean, variance = F(square["mean_at_a_lower"]), F(square["variance_at_a_lower"])
            self.assertLess(mean, 36)
            interval = square["ground_square_interval"]
            self.assertEqual(F(interval["lower"]), max(F(9), mean-variance/(36-mean)))
            self.assertLess(F(interval["lower"]), F(interval["upper"]))
        gap = initial["pair_positive_gap_squared_interval"]
        self.assertGreater(F(gap["lower"]), 15)
        self.assertLess(F(gap["upper"]), 17)
        self.assertEqual(F(gap["lower"]), F(213612788616379, 14008783519744))
        self.assertEqual(F(gap["upper"]), F(360562987, 22347776))
        self.assertFalse(initial["numeric_roots_used"])

    def test_pilot_exact_dilation_and_actual_potential_invariant(self):
        p = r.fixture()
        p["request"].update(final_length="2", final_amplitude="1/4")
        s = r.receive_packet(p)["spectral_parameter_certificate"]
        self.assertTrue(s["exact_spectral_dilation"])
        self.assertFalse(s["inequalities_strict"])
        self.assertEqual(s["all_n_eigenvalue_scale"], "1/4")
        self.assertEqual(decode_q(s["all_n_additive_delta"]), r.old.q())
        first, last = [x["ground_state_pilot"] for x in s["endpoints"]]
        self.assertEqual(first["unit_potential_rational_interval"], last["unit_potential_rational_interval"])
        for kind in ("singular", "regular"):
            for bound in ("lower", "upper"):
                self.assertEqual(F(first["scalar_squares"][kind]["ground_square_interval"][bound])/4,
                                 F(last["scalar_squares"][kind]["ground_square_interval"][bound]))
        self.assertEqual(s["reduced_heat_comparison"]["base_time"], "1/12")

    def test_independent_scaling_of_differential_expression(self):
        # Under x=ell*t, ell^-2(T0+a*t^2) with a=kappa*ell^4
        # has coefficients identical to the physically rescaled square.
        ell, kappa = F(7, 3), F(11, 5)
        for degree in range(2, 9):
            for inverse_square in (0, 2):
                direct_kinetic = (-degree*(degree-1)+inverse_square)/ell**2
                direct_potential = kappa*ell**2
                scaled_kinetic = F(1, 1)/ell**2*(-degree*(degree-1)+inverse_square)
                scaled_potential = F(1, 1)/ell**2*(kappa*ell**4)
                self.assertEqual(direct_kinetic, scaled_kinetic)
                self.assertEqual(direct_potential, scaled_potential)

    def test_signed_parameter_errors_and_heat_exponents(self):
        for c1, sign in (("1/2", -1), ("1", 0), ("5/4", 1)):
            p = r.fixture(branch="-")
            p["request"].update(final_amplitude=c1, final_length="1")
            s = r.receive_packet(p)["spectral_parameter_certificate"]
            root = r.old.q(F(29, 2), F(-1, 2))
            delta = r.old.qm(root, r.old.q(F(c1)**2-1))
            self.assertEqual(decode_q(s["all_n_additive_delta"]), delta)
            self.assertEqual(decode_q(s["all_n_lower_additive_error"]), delta if sign < 0 else r.old.q())
            self.assertEqual(decode_q(s["all_n_upper_additive_error"]), delta if sign > 0 else r.old.q())
            heat = s["reduced_heat_comparison"]
            self.assertEqual(decode_q(heat["lower_exponent"]), r.old.qm(r.old.q(F(-1, 3)), delta) if sign > 0 else r.old.q())
            self.assertEqual(decode_q(heat["upper_exponent"]), r.old.qm(r.old.q(F(-1, 3)), delta) if sign < 0 else r.old.q())

    def test_heat_trace_multiplicity_and_zero_class(self):
        for kind, factor in (("singular", 4), ("harmonic", 2)):
            p = r.fixture(kind)
            p["projection"] = r.old.encode(r.old.identity(3))
            out = r.receive_packet(p)
            self.assertEqual(out["coefficient_fibre_complex_dimension"], 9)
            self.assertEqual(out["coefficient_projection_normalized_trace"], "1")
            self.assertFalse(out["coefficient_trace_used_as_spatial_multiplicity"])
            s = out["spectral_parameter_certificate"]
            self.assertEqual(s["Dirac_zero_complex_multiplicity"], 9)
            for end in s["endpoints"]:
                self.assertEqual(end["heat_envelope"]["zero_multiplicity"], 9)
                self.assertEqual(end["heat_envelope"]["positive_theta_multiplier"], factor*9)

    def test_transmission_generalized_Rayleigh_comparison_independently(self):
        p = r.fixture("harmonic")
        out = r.receive_packet(p)["spectral_parameter_certificate"]
        lo, hi = F(out["all_n_square_lower_factor"]), F(out["all_n_square_upper_factor"])
        self.assertEqual(out["energy_weight_ratios"], ["2/3", "9/5"])
        self.assertEqual(out["mass_weight_ratios"], ["3/2", "45/16"])
        self.assertEqual(lo, F(32, 135))
        self.assertEqual(hi, F(6, 5))
        for em, ep in ((F(0), F(1)), (F(1), F(0)), (F(3), F(5))):
            for nm, np in ((F(0), F(1)), (F(1), F(0)), (F(7), F(2))):
                q0, m0 = em+2*ep, nm+8*np
                q1, m1 = F(2, 3)*em+F(18, 5)*ep, F(3, 2)*nm+F(45, 2)*np
                relative = (q1/m1)/(q0/m0)
                self.assertLessEqual(lo, relative)
                self.assertLessEqual(relative, hi)
        self.assertFalse(out["physical_metric_replaced"])
        self.assertFalse(out["rho_derivative_has_claimed_universal_sign"])

    def test_transmission_dilation_exact_and_rho_one_envelope_exact(self):
        p = r.fixture("harmonic")
        p["request"].update(final_left_length="2", final_right_length="4", final_rho="2")
        out = r.receive_packet(p)["spectral_parameter_certificate"]
        self.assertTrue(out["exact_spectral_dilation"])
        self.assertEqual(out["all_n_square_lower_factor"], "1/4")
        self.assertEqual(out["all_n_square_upper_factor"], "1/4")
        p["request"].update(initial_rho="1", final_rho="1")
        out = r.receive_packet(p)["spectral_parameter_certificate"]
        for end in out["endpoints"]:
            self.assertEqual(end["rho_one_square_comparison"]["lower_factor"], "1")
            self.assertEqual(end["heat_envelope"]["lower_theta_argument"], end["heat_envelope"]["upper_theta_argument"])

    def test_pure_rho_ratio_and_two_distinct_transmission_heat_directions(self):
        p = r.fixture("harmonic")
        p["request"].update(final_left_length="1", final_right_length="2", final_rho="1")
        s = r.receive_packet(p)["spectral_parameter_certificate"]
        self.assertEqual(s["all_n_square_lower_factor"], "1/4")
        self.assertEqual(s["all_n_square_upper_factor"], "4")
        self.assertEqual(s["reduced_heat_comparison"]["lower_base_time"], "4/3")
        self.assertEqual(s["reduced_heat_comparison"]["upper_base_time"], "1/12")

    def test_hostile_common_data(self):
        for kind in ("singular", "harmonic"):
            for key, value in (("schema", True), ("receiver", "arbitrary-spectrum"),
                               ("coefficient", "solid"), ("handedness", "left"),
                               ("metric", "rho-weighted"), ("spatial_measure", "atomic"),
                               ("totalization_sign", "+1"), ("projection", [["0"]]),
                               ("projection", [["1", "1"], ["0", "0"]]),
                               ("d0", [["0"]*3]*4), ("d1", [["0"]*4]), ("request", [])):
                p = r.fixture(kind)
                p[key] = value
                with self.assertRaises(ValueError, msg=(kind, key, value)):
                    r.receive_packet(p)

    def test_hostile_singular_scope_precision_and_Temple_gate(self):
        for key, value in (("branch", "all"), ("branch", True), ("weight_kind", "flat"),
                           ("weight_exponent", "2"), ("weight_exponent", 1),
                           ("boundary", "two-sided-matching"), ("initial_amplitude", "0"),
                           ("final_amplitude", "-1"), ("initial_length", "0"),
                           ("final_length", "10"), ("final_amplitude", "20"),
                           ("sqrt_precision_bits", "3"), ("sqrt_precision_bits", "33"),
                           ("sqrt_precision_bits", "9/2"), ("sqrt_precision_bits", 16),
                           ("heat_time", "0"), ("heat_time", "1e-3"),
                           ("heat_time", "2/2"), ("heat_time", True)):
            p = r.fixture()
            p["request"][key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.receive_packet(p)

    def test_hostile_harmonic_endpoints_and_inherited_companion_bounds(self):
        for key, value in (("cochain_degree", "2"), ("cochain_degree", 0),
                           ("initial_left_length", "0"), ("final_right_length", "-1"),
                           ("initial_rho", "0"), ("final_rho", 3),
                           ("final_right_length", "1000"), ("orientation", "outward"),
                           ("boundary", "free-adjoint-outer"), ("heat_time", "-1")):
            p = r.fixture("harmonic")
            p["request"][key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.receive_packet(p)

    def test_claim_injection_missing_fields_no_aliasing_and_nonclaims(self):
        for kind in ("singular", "harmonic"):
            packet = r.fixture(kind)
            before = deepcopy(packet)
            output = r.receive_packet(packet)
            self.assertFalse(output["numeric_heat_trace_or_root_finding_performed"])
            self.assertFalse(output["native_lattice_action_supplied"])
            self.assertFalse(output["solid_or_perfectoid_adapter_supplied"])
            self.assertFalse(output["full_unrestricted_RDIC_spectrum_claimed"])
            self.assertEqual(output["automatic_promotions"], 0)
            output["input"]["projection"][0][0] = "999"
            self.assertEqual(packet, before)
            for placement in ("top", "request"):
                p = r.fixture(kind)
                destination = p if placement == "top" else p["request"]
                destination["numeric_heat_is_certified"] = True
                with self.assertRaises(ValueError):
                    r.receive_packet(p)
            p = r.fixture(kind)
            del p["request"]["boundary"]
            with self.assertRaises(ValueError):
                r.receive_packet(p)
        with self.assertRaises(ValueError):
            r.receive_packet(None)
        with self.assertRaises(ValueError):
            r.fixture("unknown")
        with self.assertRaises(ValueError):
            r.sqrt233_interval(True)


if __name__ == "__main__":
    unittest.main()
