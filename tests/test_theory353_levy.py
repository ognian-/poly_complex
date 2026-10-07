"""Independent exact normalization checks and hostile probability-law guards."""
from copy import deepcopy
from fractions import Fraction as F
import json
from math import comb, factorial
import unittest

import theory353_levy as n


class DiffuseLevy(unittest.TestCase):
    def test_actual_half_trace_response_and_pushforward_jacobian(self):
        packet = n.fixture("stieltjes")
        packet.update(a="2/3", x="3/2")
        result = n.receive_packet(packet)["analysis"]["result"]["construction"]
        fibre = result["exact_companions"]["actual_fibre"]
        p, r, q = F(31, 12), F(1, 3), F(29, 6)
        det = p*q-r*r
        self.assertEqual(F(fibre["determinant"]), det)
        self.assertEqual(F(fibre["normalized_Jacobi_response"]), (p+q-2*r)/(4*det))
        self.assertEqual(F(fibre["normalized_Jacobi_response"]), F(3, 22))
        self.assertEqual(F(fibre["normalized_second_response"]), -F(9, 242))
        self.assertEqual(fibre["actual_A0_V_commutator"], [["0", "-9/8"], ["9/8", "0"]])
        # Independently differentiate lambda=4x²/3 and use sqrt(lambda)=2x/sqrt(3).
        for x in (F(1, 1000000), F(2, 3), F(64)):
            companion = n.exact_companions(F(0), F(1), x, F(1))["pushforward"]
            self.assertEqual(companion["lambda_from_x"], F(4, 3)*x*x)
            self.assertEqual(companion["d_lambda_dx"], F(8, 3)*x)
            self.assertEqual(companion["rho_pullback_prefactor"]*F(8, 3)*x, F(1, 2))
        stieltjes = result["stieltjes"]
        self.assertEqual(stieltjes["thorin_total_mass"], "1/2")
        self.assertFalse(stieltjes["thorin_is_probability_density"])
        self.assertFalse(stieltjes["thorin_is_actual_eigenvalue_law"])

    def test_gamma_half_completion_and_exact_levy_normalization(self):
        for t in (F(1, 1000000), F(1, 4), F(3, 2), F(64)):
            companion = n.exact_companions(F(12), F(2, 3), F(3, 2), t)
            square = companion["square_completion"]
            b, shift, q = square["b"], square["shift"], square["upper_Gamma_argument"]
            # Compare complete polynomials, independently of the receiver's equality checks.
            for x in (F(0), F(1, 3), F(2)):
                self.assertEqual(b*(x+shift)**2-q, F(4, 3)*t*x*x+x)
            self.assertEqual(q, F(3, 16)/t)
            self.assertEqual(1/(4*t)**2/b, F(3, 64)/t**3)
        packet = n.fixture("levy"); packet["t"] = "3/2"
        levy = n.receive_packet(packet)["analysis"]["result"]["construction"]["levy"]
        self.assertEqual(levy["Gamma_half_argument"], "1/8")
        self.assertIn("Gamma(1/2,1/8)", levy["supplied_k"])
        self.assertEqual(levy["near_zero"], "k(t)~1/(2*t)")
        self.assertEqual(levy["tail"], "k(t)~sqrt(3*pi)/(8*t^(3/2))")
        self.assertEqual(levy["exact_rational_integrability_bounds"]["min_one_t_total"], "5/2")

    def test_compound_Poisson_mass_and_convolution_series_independently(self):
        companion = n.exact_companions(F(12), F(2, 3), F(3, 2), F(1))
        rows = companion["probability_series"]
        for degree, coefficient in enumerate(rows["normalized_mass_coefficients"]):
            # (1-1)^n, computed through integers/binomial coefficients, checks all
            # finite normalization coefficients without a floating exponential.
            integer_sum = sum((-1)**j*comb(degree, j) for j in range(degree+1))
            self.assertEqual(coefficient, F(integer_sum, factorial(degree)))
        for degree, coefficient in enumerate(rows["convolution_coefficients"]):
            integer_scaled = sum(comb(degree, j)*2**j*36**(degree-j)
                                 for j in range(degree+1))
            self.assertEqual(coefficient, F(integer_scaled, 3**degree*factorial(degree)))
            self.assertEqual(coefficient, F(38, 3)**degree/factorial(degree))
        law = n.receive_packet(n.fixture("normalized-law"))["analysis"]["result"]["construction"]["normalized_law"]
        self.assertEqual(law["component_mass"], "1")
        self.assertEqual(law["total_mass"], "1")
        self.assertTrue(law["almost_surely_finite"])
        self.assertIn("almost-surely finite sum", law["construction"])
        self.assertIn("mu_(u+v)", law["convolution"])

    def test_endpoint_normalization_infinite_activity_and_mean_are_distinct(self):
        for a, u in (("0", "0"), ("0", "3/2"), ("12", "0"), ("12", "3/2")):
            packet = n.fixture("normalized-law"); packet.update(a=a, u=u)
            result = n.receive_packet(packet)["analysis"]["result"]["construction"]
            law, levy = result["normalized_law"], result["levy"]
            self.assertEqual(law["Laplace_at_zero"], "1")
            self.assertEqual(law["supplied_mean"], "0" if u == "0" else "+infinity")
            self.assertEqual(law["supplied_atom_at_zero"], "1" if u == "0" else "0")
            if a == "0" or u == "0": self.assertEqual(law["supplied_Laplace"], "1")
            else: self.assertTrue(law["supplied_Laplace"].startswith("exp(-("))
            self.assertEqual(levy["total_activity"], "infinity")
            self.assertEqual(levy["first_moment"], "infinity")
            self.assertTrue(levy["small_jump_first_moment_finite"])
            self.assertTrue(levy["large_jump_activity_finite"])
            self.assertFalse(result["endpoint"]["finite_right_derivative"])
            self.assertFalse(result["endpoint"]["Lipschitz_at_zero"])
            self.assertEqual(result["endpoint"]["a_log_a_coefficient"], "3/16")
            if a == "0":
                self.assertEqual(result["stieltjes"]["Psi"], "0")
                self.assertEqual(result["stieltjes"]["derivative"], "+infinity (right derivative)")

    def test_actual_bounded_resolvent_order_and_midpoint_concavity(self):
        for a, u, x, s in ((F(0), F(0), F(1), F(1)),
                            (F(2, 3), F(3, 2), F(3, 2), F(1, 4)),
                            (F(64), F(64), F(1, 1000000), F(64))):
            operator = n.exact_companions(a, u, x, s)["bounded_resolvent"]
            left, right = operator["B_a"], operator["B_a_plus_u"]
            # Independently invert I+A rather than reading the receiver's matrix check.
            z, p, r, q = x*x, 1+x*x+a/2, a/2, 1+2*x*x+a/2
            d = p*q-r*r
            self.assertEqual(left, ((q/d, -r/d), (-r/d, p/d)))
            self.assertLessEqual(left[0][0], 1)
            for key in ("order_difference", "resolvent_order_gap", "midpoint_concavity_gap"):
                gap = operator[key]
                self.assertGreaterEqual(gap[0][0], 0)
                self.assertGreaterEqual(gap[1][1], 0)
                self.assertGreaterEqual(gap[0][0]*gap[1][1]-gap[0][1]**2, 0)
            if u > 0: self.assertNotEqual(left, right)
        result = n.receive_packet(n.fixture("bounded-resolvent"))["analysis"]["result"]["construction"]
        self.assertEqual(result["stieltjes"]["cbf_prefactor"], "1")
        self.assertIn("pi*sigma", result["stieltjes"]["source_mu_convention"])
        self.assertFalse(result["bounded_operator"]["unbounded_Psi_A_domain_supplied"])
        self.assertFalse(result["bounded_operator"]["Markov_killing_restriction_adapter"])

    def test_actual_domain_normalization_branch_and_positive_sign_casts_rejected(self):
        changes = (("operator", "A0+aI"), ("receiver", "M2(C)"),
            ("domain", "all-Hilbert-vectors"), ("trace", "ordinary-matrix-trace"),
            ("branch", "unmatched-Gamma-minus-2pi-i"), ("coefficient", "Q"),
            ("thorin_mass", "1"), ("law_mass", "1/2"), ("laplace_sign", "positive"),
            ("cbf_normalization", "sigma-density; 1/pi-prefactor"),
            ("drift", "1"), ("killing", "1"), ("law_realization", "formal-exp-only"),
            ("bounded_operator", "unbounded-Psi(A_a)"), ("automatic_promotions", True),
            ("automatic_promotions", 1), ("input_sort", "SourceThorinMetadata"))
        for key, value in changes:
            packet = n.fixture(); packet[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError): n.receive_packet(packet)
        packet = n.fixture(); packet["source_tag"] = "source-proved"
        with self.assertRaises(ValueError): n.receive_packet(packet)

    def test_strict_rational_input_budget_and_uncapped_derived_arithmetic(self):
        for key, value in (("a", "-1"), ("u", "65"), ("lambda", "0"),
            ("t", "0"), ("x", "65"), ("a", "2/2"), ("t", "1/1000001"),
            ("a", "1000001/1000000"), ("u", "1"*65), ("t", 0.5),
            ("a", True), ("u", 1), ("lambda", "1+2j")):
            packet = n.fixture(); packet[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError): n.receive_packet(packet)
        for mode in (True, [], "heat-FoxH"):
            with self.assertRaises(ValueError): n.fixture(mode)
        with self.assertRaises(ValueError): n.receive_packet([])
        packet = n.fixture(); packet.update(a="64", u="64", x="999983/1000000")
        result = n.receive_packet(packet)["analysis"]["result"]
        derived = F(result["construction"]["exact_companions"]["pushforward"]["lambda_from_x"])
        self.assertGreater(derived.numerator, 10**6)
        self.assertGreater(derived.denominator, 10**6)
        self.assertEqual(result["construction"]["exact_companions"]["bounded_resolvent"]["a_plus_u"], "128")
        self.assertFalse(result["ingress_budget"]["derived_arithmetic_capped"])
        self.assertEqual(result["ingress_budget"]["a_u_interval"], "[0,64]")

    def test_serializable_modes_authority_and_required_nonclaims(self):
        for mode in n.MODES:
            packet = n.fixture(mode); original = deepcopy(packet)
            received = n.receive_packet(packet)
            self.assertEqual(packet, original)
            self.assertTrue(received["accepted"])
            result = received["analysis"]["result"]
            self.assertEqual(result["output_sort"], n.OUTPUT_SORT)
            self.assertEqual(result["mode"], mode)
            self.assertIs(type(received["automatic_promotions"]), int)
            self.assertEqual(received["automatic_promotions"], 0)
            construction = result["construction"]
            self.assertTrue(construction["normalized_positive_law_constructed"])
            self.assertTrue(all(construction["exact_companions"]["checks"].values()))
            for flag in ("formal_verification", "numerical_Gamma_evaluation",
                "numerical_quadrature_performed", "certified_numerical_evaluation",
                "sampler_supplied", "numerical_CDF_supplied", "heat_FoxH_formula",
                "normalized_RDIC_identity", "geometric_realization", "standing_hard_gate_discharged"):
                self.assertFalse(construction[flag])
            json.dumps(received)
        certificate = n.encode(n.certificate())
        self.assertEqual(certificate["companion_family_count"], 1)
        self.assertEqual(len(certificate["exact_parameter_examples"]), 4)
        json.dumps(certificate)


if __name__ == "__main__":
    unittest.main()
