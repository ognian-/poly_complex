"""Bounded exact companions, not formal geometric/analytic verification."""
from copy import deepcopy
from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest

# Run the stdlib-only receiver without triggering apoly's optional Sage imports.
_spec = importlib.util.spec_from_file_location("theory325_hodge", Path(__file__).with_name("theory325_hodge.py"))
h = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(h)


class Theory325HodgeTests(unittest.TestCase):
    def test_literal_modes_and_no_promotion(self):
        for mode in h.RECEIVERS:
            out = h.receive_packet(h.fixture(mode))
            self.assertTrue(out["accepted"])
            a = out["analysis"]
            self.assertEqual(a["automatic_promotions"], 0)
            self.assertFalse(a["numeric_regulator_nonzero_certified"])
            self.assertFalse(a["categorical_equivalence_supplied"])

    def test_geometry_central_real_and_complex(self):
        p = h.fixture()
        for real, imag, count, nonexact in [("0", "0", 1, False),
                                           ("-1/8", "0", 2, True),
                                           ("1/16", "1/16", 2, False)]:
            p.update(epsilon_real=real, epsilon_imag=imag)
            r = h.analysis(p)["result"]
            self.assertEqual(len(r["critical_fibres"]), count)
            self.assertEqual(r["given_real_form_nonexact_certified"], nonexact)
            self.assertLess(F(r["second_critical_value_distance_upper"]), F(1, 2))
            self.assertGreater(F(r["excluded_t_a_distance_lower"]), F(1, 2))

    def test_saturated_integer_basis_reconstruction(self):
        basis = [h.COMPONENTS[0], h.COMPONENTS[1], h.COMPONENTS[2], h.GAMMA]
        for w in ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1],
                  [9, -5, 7, 11], h.BETA):
            coeff = h.primitive_decomposition(w)
            reconstructed = [sum(c*v[i] for c, v in zip(coeff, basis)) for i in range(4)]
            self.assertEqual(reconstructed, w)
            self.assertEqual(coeff[-1], h.quotient_coordinate(w))
        self.assertEqual(h.quotient_coordinate(h.BETA), 2)

    def test_transvection_trace_and_hostile_crossing(self):
        vectors = [(1, 0), (0, 1), (1, 1), (2, 3), (-1, 2)]
        for v in vectors:
            self.assertEqual(h.det(h.twist(v)), 1)
            for w in vectors:
                k = v[0]*w[1]-v[1]*w[0]
                self.assertEqual(h.trace_product(v, w), 2-4*k*k)
        self.assertEqual(h.trace_product((1, 0), (0, 1)), -2)
        self.assertEqual(h.mm(h.twist((1, 0)), h.twist((1, 0))), [[1, 4], [0, 1]])

    def test_produced_period_lower_bound(self):
        self.assertEqual(h.period_lower_coefficient(F(1, 8)), F(272, 1029))
        self.assertGreater(h.period_lower_coefficient(F(1, 8)), F(1, 4))
        for radius in ("1/8", "1/16", "1/1024"):
            p = h.fixture("period")
            p["radius"] = radius
            p["coefficient_order"] = 64
            r = h.analysis(p)["result"]
            self.assertLessEqual(F(r["finite_tail_companion"]),
                                 F(r["difference_relative_tail_upper"]))
            self.assertEqual(r["period_zero_at_center_order"], 1)
            self.assertGreater(F(r["Hodge_coefficient_quadratic_lower"]), F(49, 65536))

    def test_binomial_generating_coefficients(self):
        self.assertEqual([h.binomial_coefficient(n) for n in range(5)],
                         [F(1), F(1, 2), F(3, 8), F(5, 16), F(35, 128)])
        for n in range(1, 20):
            self.assertEqual(h.binomial_coefficient(n)/h.binomial_coefficient(n-1),
                             F(2*n-1, 2*n))

    def test_pf_exact_identity(self):
        for a in (F(-1), F(-15, 16), F(-17, 16), F(3)):
            for x in (F(-3), F(-1, 2), F(1, 2), F(2), F(4)):
                if x not in (0, 1, a):
                    self.assertEqual(h.pf_identity(x, a), 0)

    def test_regulator_residual_and_zero_multiplicity(self):
        p = h.fixture("regulator")
        for m in (-7, -1, 0, 1, 7):
            p["loop_multiplicity"] = m
            r = h.analysis(p)["result"]
            self.assertEqual(r["zero_cycle"], m == 0)
            self.assertFalse(r["effective_regulator_radius_supplied"])
            self.assertFalse(r["countermodel_is_fixed_geometric_cycle"])

    def test_strict_fields_and_types(self):
        for mode in h.RECEIVERS:
            p = h.fixture(mode)
            for key in ("family", "coefficient", "orientation", "quotient", "receiver"):
                q = deepcopy(p)
                q[key] = "wrong"
                self.assertFalse(h.receive_packet(q)["accepted"])
            q = deepcopy(p)
            q["analytic_certificate"] = {"M": 1}
            self.assertFalse(h.receive_packet(q)["accepted"])
            q = deepcopy(p)
            del q["family"]
            self.assertFalse(h.receive_packet(q)["accepted"])
        for value in (True, 1, "01", "2/16", "nan", "1/0"):
            with self.assertRaises(ValueError):
                h.rational(value)

    def test_hostile_evidence(self):
        e = h.evidence()
        self.assertEqual(len(e["hostile_controls"]), 9)
        self.assertTrue(all(x["rejected"] for x in e["hostile_controls"]))


if __name__ == "__main__":
    unittest.main()
