"""Exact finite companions and hostile bounds; no numerical spectral proof."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory322_rdic as r


def decode_polynomial(encoded):
    out = [r.q()] * (max((x["lambda_power"] for x in encoded), default=0)+1)
    for term in encoded:
        out[term["lambda_power"]] = r.q(F(term["rational"]), F(term["sqrt233_coefficient"]))
    return r.trim(out)


class SingularAndUnequalRDICTests(unittest.TestCase):
    def test_both_literal_singular_projections(self):
        plus, ep, gp, cp = r.reducing_pair("+")
        minus, em, gm, cm = r.reducing_pair("-")
        self.assertTrue(all(cp.values()) and all(cm.values()))
        self.assertEqual(r.qa(plus, minus), r.q(29))
        self.assertEqual(r.qm(plus, minus), r.q(152))
        _, _, p0, _, _, _ = r.constant_complex()
        self.assertEqual(r.qadd(ep, em), r.qmatrix(r.subtract(r.identity(3), p0)))
        self.assertEqual(r.qmul(ep, em), r.qmatrix([[0]*3 for _ in range(3)]))
        self.assertEqual(r.qmul(gp, gm), r.qmatrix([[0]*4 for _ in range(4)]))

    def test_singular_actual_domain_and_zero_class(self):
        for branch in ("+", "-"):
            out = r.receive_packet(r.fixture(branch=branch))
            s = out["spectral_certificate"]
            self.assertEqual(s["cohomology_complex_dimensions"], [0, 2, 0])
            self.assertEqual(s["Dirac_zero_complex_multiplicity"], 2)
            self.assertEqual(s["D0_domain"], "H1; u(0)=0")
            self.assertEqual(s["D1_adjoint_domain"], "H1_0(0,ell)")
            self.assertTrue(s["selected_reducing_pair_total_spectrum_characterized"])
            self.assertFalse(s["calibration_is_full_vertically_coupled_spectrum"])
            self.assertFalse(s["full_two_sided_original_spectrum_claimed"])
            self.assertFalse(s["truncated_polynomial_roots_are_eigenvalue_certificates"])

    def test_exact_low_order_singular_and_regular_series(self):
        out = r.receive_packet(r.fixture())
        s = out["spectral_certificate"]
        kappa = r.q(F(s["kappa_beta_squared"]["rational"]), F(s["kappa_beta_squared"]["sqrt233_coefficient"]))
        a = [decode_polynomial(x) for x in s["A_coefficients"]]
        b = [decode_polynomial(x) for x in s["B_coefficients"]]
        self.assertEqual(a[0], [r.q(1)])
        self.assertEqual(a[1], [r.q(), r.q(F(-1, 10))])
        self.assertEqual(a[2], [r.qm(kappa, r.q(F(1, 28))), r.q(), r.q(F(1, 280))])
        self.assertEqual(b[1], [r.q(), r.q(F(-1, 6))])
        self.assertEqual(b[2], [r.qm(kappa, r.q(F(1, 20))), r.q(), r.q(F(1, 120))])

    def test_independent_formal_ODE_coefficient_substitution(self):
        # Assemble -y''+potential*y-lambda*y explicitly by x exponents.
        # This checks the Frobenius denominators, not just output flags.
        for branch in ("+", "-"):
            packet = r.fixture(branch=branch)
            packet["request"]["weight_amplitude"] = "5/3"
            s = r.receive_packet(packet)["spectral_certificate"]
            kappa = r.q(F(s["kappa_beta_squared"]["rational"]), F(s["kappa_beta_squared"]["sqrt233_coefficient"]))
            for label, initial_power, inverse_square in (("A_coefficients", 2, 2), ("B_coefficients", 1, 0)):
                coefficients = [decode_polynomial(x) for x in s[label]]
                residual = {}

                def put(power, polynomial):
                    residual[power] = r.padd(residual.get(power, [r.q()]), polynomial)

                for j, p in enumerate(coefficients):
                    power = initial_power+2*j
                    put(power-2, r.pscale(p, r.q(-power*(power-1)+inverse_square)))
                    put(power+2, r.pscale(p, kappa))
                    put(power, r.pscale(r.plambda(p), r.q(-1)))
                for power, polynomial in residual.items():
                    if power < initial_power+2*(len(coefficients)-1):
                        self.assertEqual(polynomial, [r.q()], (branch, label, power))

    def test_companion_length_and_amplitude_are_actual_parameters(self):
        p = r.fixture()
        first = r.receive_packet(p)["spectral_certificate"]
        p["request"]["length"] = "2"
        longer = r.receive_packet(p)["spectral_certificate"]
        self.assertEqual(first["A_coefficients"], longer["A_coefficients"])
        self.assertNotEqual(first["truncated_Delta_s"], longer["truncated_Delta_s"])
        p["request"]["weight_amplitude"] = "2"
        stronger = r.receive_packet(p)["spectral_certificate"]
        self.assertEqual(F(stronger["kappa_beta_squared"]["rational"]), 4*F(first["kappa_beta_squared"]["rational"]))
        self.assertNotEqual(longer["A_coefficients"], stronger["A_coefficients"])

    def test_square_zero_sign_and_nonharmonic_coupling_on_monomials(self):
        # u=x^n: -(beta*x*u)'+beta*x*L u =0 for every n.
        for n in range(2, 12):
            beta = F(7, 3)
            self.assertEqual(-beta*(n+1)+beta*(n+1), 0)
            self.assertNotEqual(beta*(n+1)+beta*(n+1), 0)
            # L(beta*x*a)-beta*x*a'=2*beta*a, not zero.
            self.assertEqual(beta*(n+2)-beta*n, 2*beta)

    def test_equal_and_unequal_exact_polynomial_control(self):
        for rho in ("1", "2", "1/3"):
            unequal = r.receive_packet(r.fixture("harmonic", rho=rho))["spectral_certificate"]
            p = {x["z_power"]: F(x["coefficient"]) for x in unequal["secular_polynomial"]}
            self.assertEqual(sum(p.values()), 0)  # k=0 is handled separately as kernel.
            self.assertEqual(sum(c*((-1)**(e//2)) for e, c in p.items()), -4)  # z=i, k=pi/2.
            equal_packet = r.fixture("harmonic", length="2", rho=rho)
            equal = r.receive_packet(equal_packet)["spectral_certificate"]
            ep = {x["z_power"]: F(x["coefficient"]) for x in equal["secular_polynomial"]}
            self.assertEqual(sum(c*((-1)**(e//2)) for e, c in ep.items()), 0)
            self.assertEqual(equal["equal_length_gap"], "pi/(2*left_length)")
            self.assertIsNone(equal["one_to_two_family"])

    def test_one_to_two_complete_response_has_strict_gap_change(self):
        cosines = []
        for rho in ("1/2", "1", "2", "7"):
            s = r.receive_packet(r.fixture("harmonic", rho=rho))["spectral_certificate"]
            family = s["one_to_two_family"]
            self.assertTrue(family["exact_factorization_checked"])
            self.assertTrue(family["theta_derivative_strictly_positive"])
            self.assertGreater(F(family["theta_derivative_squared"]), 0)
            cosines.append(F(family["cos_2theta"]))
            if rho == "1":
                self.assertEqual(family["cos_2theta"], "-1/2")
                self.assertEqual(family["rho_equals_one_theta"], "pi/3")
        self.assertTrue(all(a > b for a, b in zip(cosines, cosines[1:])))

    def test_general_commensurate_lengths_keep_simultaneous_zero_modes(self):
        p = r.fixture("harmonic")
        p["request"]["left_length"] = "2/3"
        p["request"]["right_length"] = "5/6"
        p["request"]["cochain_degree"] = "1"
        s = r.receive_packet(p)["spectral_certificate"]
        self.assertEqual(s["primitive_length"], "1/6")
        self.assertEqual(s["integer_lengths"], [4, 5])
        self.assertTrue(s["real_frequency_and_unit_circle_guard"])
        polynomial = {x["z_power"]: F(x["coefficient"]) for x in s["secular_polynomial"]}
        self.assertEqual(sum(c*((-1)**e) for e, c in polynomial.items()), 0)

    def test_fixed_metric_signed_Green_form(self):
        rho, um, vp = F(3, 2), F(5, 7), F(11)
        up, vm = rho*um, rho*vp
        self.assertEqual(um*vm-up*vp, 0)
        self.assertNotEqual(um*(vp/rho)-up*vp, 0)
        self.assertNotEqual(um*vm+up*vp, 0)

    def test_fibre_trace_is_not_spatial_spectrum_multiplicity(self):
        p = r.fixture()
        p["projection"] = [["1/2", "1/2"], ["1/2", "1/2"]]
        out = r.receive_packet(p)
        self.assertEqual(out["coefficient_fibre_complex_dimension"], 2)
        self.assertEqual(out["coefficient_projection_normalized_trace"], "1/2")
        self.assertFalse(out["spatial_Hilbert_dimension_is_coefficient_trace"])
        self.assertEqual(out["spectral_certificate"]["Dirac_zero_complex_multiplicity"], 2)
        p["projection"] = r.encode(r.identity(3))
        self.assertEqual(r.receive_packet(p)["spectral_certificate"]["Dirac_zero_complex_multiplicity"], 9)

    def test_top_level_hostiles(self):
        changes = [("coefficient", "solid"), ("metric", "rho-weighted"),
                   ("spatial_measure", "atomic-alpha"), ("handedness", "left"),
                   ("totalization_sign", "+1"), ("projection", [["0"]]),
                   ("projection", [["1", "1"], ["0", "0"]]),
                   ("d0", [["0"]*3 for _ in range(4)]),
                   ("d1", [["0"]*4]), ("schema", True), ("request", []),
                   ("projection", [["1"]]*5)]
        for key, value in changes:
            p = r.fixture()
            p[key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.receive_packet(p)

    def test_singular_hostile_guards(self):
        changes = [("branch", "all"), ("branch", True), ("weight_kind", "flat"),
                   ("weight_exponent", "1/2"), ("weight_exponent", 1),
                   ("weight_amplitude", "0"), ("weight_amplitude", "-1"),
                   ("length", "0"), ("length", "1e2"), ("length", "2/2"),
                   ("boundary", "ordinary-Neumann-at-zero"),
                   ("boundary", "two-sided-identity"), ("series_terms", "1"),
                   ("series_terms", "17"), ("series_terms", "3/2"),
                   ("series_terms", True), ("kind", "full-singular-total")]
        for key, value in changes:
            p = r.fixture()
            p["request"][key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.receive_packet(p)

    def test_harmonic_hostile_guards(self):
        changes = [("rho", "0"), ("rho", "-2"), ("rho", 2),
                   ("left_length", "0"), ("right_length", "-1"),
                   ("right_length", "1000"), ("cochain_degree", "2"),
                   ("cochain_degree", 0), ("orientation", "outward"),
                   ("boundary", "free-adjoint-outer")]
        for key, value in changes:
            p = r.fixture("harmonic")
            p["request"][key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.receive_packet(p)

    def test_claim_injection_missing_fields_and_no_aliasing(self):
        for kind in ("singular", "harmonic"):
            p = r.fixture(kind)
            original = deepcopy(p)
            out = r.receive_packet(p)
            out["input"]["projection"][0][0] = "999"
            self.assertEqual(p, original)
            p["request"]["truncation_is_full_spectrum"] = True
            with self.assertRaises(ValueError):
                r.receive_packet(p)
            p = r.fixture(kind)
            p["benchmark_discharged"] = True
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


if __name__ == "__main__":
    unittest.main()
