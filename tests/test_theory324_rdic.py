"""Independent finite arithmetic and hostile tests for actual spectral certificates."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory324_rdic as r


def inner(a, b):
    return sum((x*y/F(i+j+1) for i, x in enumerate(a) for j, y in enumerate(b)), F(0))


def det(a):
    n = len(a)
    result = F(0)
    for p in permutations(range(n)):
        sign = (-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
        term = F(sign)
        for i in range(n):
            term *= a[i][p[i]]
        result += term
    return result


def independent_exp_small(x):
    # Distinct long direct alternating series, with no outward-rounding helper.
    term, upper = F(1), F(1)
    for n in range(1, 81):
        term *= -x/n
        upper += term
    return upper-term*x/81, upper


class ActualTrialResponseHeatTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plus = r.analysis(r.fixture())
        cls.minus = r.analysis(r.fixture(branch="-"))
        cls.single = r.analysis(r.fixture(dimension="1"))

    def test_actual_endpoint_domains_and_independent_Gram_energy(self):
        for kind in ("singular", "regular"):
            basis = r.trial_basis(kind, 4)
            gram, energy = r.matrices(basis, kind, F(11, 3))
            for i, w in enumerate(basis):
                self.assertEqual(w[0], 0)
                if kind == "singular":
                    self.assertEqual(w[1], 0)
                    self.assertEqual(sum((j+1)*x for j, x in enumerate(w)), 0)
                else:
                    self.assertEqual(sum(w), 0)
                aw = [F(0)]*(len(w)+2)
                for j, x in enumerate(w):
                    if j >= 2:
                        aw[j-2] += (-j*(j-1)+(2 if kind == "singular" else 0))*x
                    aw[j+2] += F(11, 3)*x
                for k, v in enumerate(basis):
                    self.assertEqual(gram[k][i], inner(v, w))
                    self.assertEqual(energy[k][i], inner(v, aw))
            for n in range(1, 5):
                self.assertGreater(det([row[:n] for row in gram[:n]]), 0)
                self.assertGreater(det([row[:n] for row in energy[:n]]), 0)

    def test_independent_witness_means_variances_and_actual_residuals(self):
        for square in self.plus["scalar_squares"]:
            kind = square["kind"]
            for witness in square["trial_witnesses"]:
                w = list(map(F, witness["polynomial"]))
                mean, variance = [list(map(F, witness[key])) for key in ("mean", "variance")]
                self.assertEqual(inner(w, w), F(witness["norm_squared"]))
                for a in (F(0), F(7, 3), F(23)):
                    aw = [F(0)]*(len(w)+2)
                    for j, x in enumerate(w):
                        if j >= 2:
                            aw[j-2] += (-j*(j-1)+(2 if kind == "singular" else 0))*x
                        aw[j+2] += a*x
                    m = inner(w, aw)/inner(w, w)
                    v = inner(aw, aw)/inner(w, w)-m*m
                    self.assertEqual(m, mean[0]+a*mean[1])
                    self.assertEqual(v, variance[0]+a*variance[1]+a*a*variance[2])
                    self.assertGreater(v, 0)

    def test_retains_old_trial_and_strictly_improves_fixture_gap(self):
        old = r.prior.pilot("+", F(1), F(1), 16)
        for square in self.single["scalar_squares"]:
            kind = square["kind"]
            self.assertEqual(square["physical_ground_square_interval"],
                             [old["scalar_squares"][kind]["ground_square_interval"][k] for k in ("lower", "upper")])
        lo0, hi0 = map(F, self.single["pair_positive_gap_squared_interval"])
        lo, hi = map(F, self.plus["pair_positive_gap_squared_interval"])
        self.assertGreater(lo, lo0)
        self.assertLess(hi, hi0)
        self.assertGreater(lo, F(1558, 100))
        self.assertLess(hi, F(1562, 100))
        self.assertLess(hi-lo, F(3, 100))

    def test_ritz_majorants_by_independent_Sylvester_minors(self):
        ahi = F(self.plus["unit_potential_interval"][1])
        for square in self.plus["scalar_squares"]:
            basis = [list(map(F, w)) for w in square["trial_basis"]]
            gram, energy = r.matrices(basis, square["kind"], ahi)
            for n, upper in enumerate(map(F, square["unit_ritz_upper_bounds_by_prefix_dimension"]), 1):
                a = [[upper*gram[i][j]-energy[i][j] for j in range(n)] for i in range(n)]
                for k in range(1, n+1):
                    self.assertGreater(det([row[:k] for row in a[:k]]), 0)
            self.assertFalse(square["ritz_values_are_actual_eigenvalues"])

    def test_response_residual_bound_and_Taylor_separation(self):
        alo, ahi = map(F, self.plus["unit_potential_interval"])
        for square in self.plus["scalar_squares"]:
            response = square["response"]
            witness = square["trial_witnesses"][response["witness_index"]]
            mean, variance = [list(map(F, witness[k])) for k in ("mean", "variance")]
            mh = mean[0]+ahi*mean[1]
            vmax = max(sum((v*a**k for k, v in enumerate(variance)), F(0)) for a in (alo, ahi))
            eta = F(response["excited_mass_upper_bound"])
            self.assertEqual(eta, vmax/(36-mh)**2)
            error = F(response["expectation_error_upper"])
            self.assertGreaterEqual(error*error, 4*eta)
            low, high = map(F, response["d_unit_ground_d_unit_potential_interval"])
            self.assertGreater(low, 0)
            self.assertLess(high, 1)
            self.assertEqual(low, max(F(0), mean[1]-error))
            self.assertEqual(high, min(F(1), mean[1]+error))
            upper = F(response["uniform_ground_upper_on_radius"])
            self.assertLess(upper, 36)
            self.assertEqual(F(response["quadratic_remainder_coefficient"]), 1/(4*(36-upper)))

    def test_exact_exponential_enclosures_independently(self):
        for x in (F(0), F(1, 10000), F(1, 3), F(1), F(11, 3), F(15)):
            count = max(1, int(x)+1)
            el, eu = independent_exp_small(x/count)
            exact_low, exact_high = el**count, eu**count
            for bits in (8, 16, 24):
                low, high = r.exp_minus_interval(x, bits)
                self.assertLessEqual(low, exact_low)
                self.assertGreaterEqual(high, exact_high)
                self.assertLessEqual(high-low, F(2, 1 << bits))
        self.assertEqual(r.exp_minus_interval(F(1000), 16), (F(0), F(1, 65536)))
        for x in (F(0), F(1, 3), F(23)):
            for bits in (8, 16):
                bound = r.sqrt_up(x, bits)
                self.assertGreaterEqual(bound*bound, x)
                if bound:
                    self.assertLess((bound-F(1, 1 << bits))**2, x)

    def test_heat_prefix_geometric_tail_and_response_are_composed_exactly(self):
        m = self.plus["coefficient_fibre_complex_dimension"]
        expected = [F(m), F(m)]
        derivative = [F(0), F(0)]
        tail = F(0)
        for square in self.plus["scalar_squares"]:
            heat = square["heat"]
            prefix = [sum((F(row["heat_term_interval"][i]) for row in heat["prefix"]), F(0)) for i in (0, 1)]
            self.assertEqual(prefix, list(map(F, heat["prefix_trace_interval"])))
            t = F(heat["omitted_tail_upper"])
            ratio = F(heat["tail_geometric_ratio_upper"])
            self.assertLess(ratio, 1)
            self.assertEqual(t, r.exp_minus_interval(F(75), 16)[1]/(1-r.exp_minus_interval(F(33), 16)[1]))
            for i in (0, 1):
                expected[i] += 2*m*(prefix[i]+(t if i else 0))
                derivative[i] += 2*m*F(heat["scalar_d_trace_d_unit_potential_interval"][i])
            tail += 2*m*t
        self.assertEqual(expected, list(map(F, self.plus["Dirac_square_heat_trace_interval"])))
        self.assertEqual(derivative, list(map(F, self.plus["Dirac_heat_d_unit_potential_interval"])))
        self.assertEqual(tail, F(self.plus["Dirac_heat_omitted_tail_upper"]))
        self.assertEqual(tail/3, F(self.plus["Dirac_heat_derivative_omitted_tail_absolute_upper"]))
        self.assertLess(derivative[0], derivative[1])
        self.assertLess(derivative[1], 0)
        for n in range(5, 30):
            self.assertGreaterEqual(n*n, 25+11*(n-5))

    def test_exact_dilation_and_module_ordinary_trace_separation(self):
        p = r.fixture()
        p["request"].update(length="2", amplitude="1/4", heat_time="4/3")
        out = r.analysis(p)
        self.assertEqual(out["unit_potential_interval"], self.plus["unit_potential_interval"])
        self.assertEqual(out["Dirac_square_heat_trace_interval"], self.plus["Dirac_square_heat_trace_interval"])
        self.assertEqual([4*F(x) for x in out["pair_positive_gap_squared_interval"]],
                         list(map(F, self.plus["pair_positive_gap_squared_interval"])))
        p = r.fixture()
        p["projection"] = r.old.encode(r.old.identity(3))
        out = r.analysis(p)
        self.assertEqual(out["coefficient_fibre_complex_dimension"], 9)
        self.assertEqual(out["coefficient_projection_normalized_trace"], "1")
        self.assertEqual(out["Dirac_zero_complex_multiplicity"], 9)
        self.assertFalse(out["coefficient_trace_used_as_spatial_multiplicity"])
        self.assertEqual([F(x)*F(2, 9) for x in out["Dirac_square_heat_trace_interval"]],
                         list(map(F, self.plus["Dirac_square_heat_trace_interval"])))

    def test_strict_common_data_and_operator_domain_hostiles(self):
        for key, value in (("schema", True), ("receiver", "all-extensions"), ("coefficient", "solid"),
                           ("handedness", "left"), ("metric", "rho-weighted"), ("spatial_measure", "atomic"),
                           ("totalization_sign", "+1"), ("projection", [["0"]]),
                           ("projection", [["1", "1"], ["0", "0"]]), ("d0", [["0"]*3]*4),
                           ("d1", [["0"]*4]), ("request", [])):
            p = r.fixture()
            p[key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.analysis(p)
        for kind, w in (("singular", [F(0), F(1), F(-1)]),
                        ("singular", [F(0), F(0), F(1)]), ("regular", [F(0), F(1), F(0)])):
            with self.assertRaises(ValueError):
                r.scalar_operator(w, kind)

    def test_strict_bounds_and_failed_mathematical_gates(self):
        for key, value in (("kind", "harmonic"), ("branch", "both"), ("branch", True),
                           ("weight_kind", "flat"), ("weight_exponent", "2"), ("weight_exponent", 1),
                           ("boundary", "two-sided"), ("amplitude", "0"), ("length", "-1"),
                           ("trial_dimension", "0"), ("trial_dimension", "5"), ("trial_dimension", 3),
                           ("inverse_steps", "5"), ("inverse_steps", "1/2"),
                           ("precision_bits", "7"), ("precision_bits", "25"),
                           ("heat_terms", "0"), ("heat_terms", "33"), ("heat_time", "0"),
                           ("heat_time", "1e-3"), ("heat_time", "2/2"), ("heat_time", True),
                           ("heat_time", "1/1000000000000"), ("response_radius", "0"),
                           ("response_radius", "30"), ("amplitude", "3")):
            p = r.fixture()
            p["request"][key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.analysis(p)
        p = r.fixture(dimension="1")
        p["request"].update(amplitude="5/4", response_radius="20")
        with self.assertRaisesRegex(ValueError, "response-radius uniform separation"):
            r.analysis(p)

    def test_claim_injection_aliasing_and_authority(self):
        p = r.fixture()
        original = deepcopy(p)
        out = r.analysis(p)
        out["input"]["projection"][0][0] = "999"
        self.assertEqual(p, original)
        for where in ("top", "request"):
            p = r.fixture()
            (p if where == "top" else p["request"])["benchmark_discharged"] = True
            with self.assertRaises(ValueError):
                r.analysis(p)
        p = r.fixture()
        del p["request"]["boundary"]
        with self.assertRaises(ValueError):
            r.analysis(p)
        with self.assertRaises(ValueError):
            r.analysis(None)
        for key in ("new_selfadjoint_extension_selected", "floating_point_roots_or_quadrature_used",
                    "full_unrestricted_RDIC_spectrum_claimed", "native_lattice_action_supplied",
                    "solid_or_perfectoid_adapter_supplied"):
            self.assertFalse(self.plus[key])
        self.assertEqual(self.plus["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
