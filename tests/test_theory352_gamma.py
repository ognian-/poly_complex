"""Independent algebra and hostile guards for the principal Gamma construction."""
from copy import deepcopy
from fractions import Fraction as F
import json
import unittest

import theory352_gamma as n


def coefficients(rows):
    return {tuple(sorted(row["powers"].items())): F(row["coefficient"]) for row in rows}


class PrincipalGamma(unittest.TestCase):
    def test_actual_off_diagonal_matrix_and_trace_response(self):
        packet = n.fixture("positive-response")
        packet.update(parameter_kind="a", parameter="2/3", x="3/2")
        result = n.receive_packet(packet)["analysis"]["result"]["construction"]
        fibre = result["actual_fibre"]
        # Independently form the determinant and adjugate, retaining the off-diagonal entries.
        p, r, q = F(31, 12), F(1, 3), F(29, 6)
        determinant = p*q-r*r
        self.assertEqual(fibre["matrix"], [[str(p), str(r)], [str(r), str(q)]])
        self.assertEqual(F(fibre["determinant"]), F(99, 8))
        self.assertEqual(F(fibre["normalized_trace"]), (p+q)/2)
        self.assertEqual(F(fibre["normalized_logdet_derivative_density"]), (p+q-2*r)/(4*determinant))
        self.assertEqual(F(fibre["normalized_logdet_derivative_density"]), F(3, 22))
        self.assertEqual(F(fibre["normalized_logdet_second_derivative_density"]), -F(9, 242))
        self.assertEqual(fibre["actual_A0_Aa_commutator"], [["0", "-3/4"], ["3/4", "0"]])
        self.assertEqual(result["determinant"]["c"], "sqrt(1/2)")
        self.assertIn("Gamma(0,i*(sqrt(1/2)))", result["determinant"]["F"])

    def test_independent_rank_one_normalization_on_many_exact_fibres(self):
        # det(A0+aV)/det(A0)=1+3a/(4x²). Differentiating its half-log
        # independently gives densities r/(2(1+ar)) and -r²/(2(1+ar)²).
        for a in (F(1, 1000000), F(2, 3), F(256, 3)):
            for x in (F(1, 1000000), F(3, 2), F(8)):
                fibre = n.exact_fibre(a, x)
                r = F(3, 4)/(x*x)
                with self.subTest(a=a, x=x):
                    self.assertEqual(fibre["normalized_logdet_derivative_density"], r/(2*(1+a*r)))
                    self.assertEqual(fibre["normalized_logdet_second_derivative_density"], -r*r/(2*(1+a*r)**2))
                    self.assertEqual(fibre["determinant"]/(2*x**4), 1+a*r)

    def test_exact_symbolic_log_cancellation_and_a_chain_constants(self):
        algebra = n.symbolic_checks()
        self.assertTrue(all(algebra["checks"].values()))
        self.assertEqual(coefficients(algebra["D_c"]), {(("C", 1),): -F(1)})
        self.assertEqual(coefficients(algebra["D_cc"]), {(("B", 1),): -F(1)})
        self.assertEqual(coefficients(algebra["F_a"]), {(("C", 1), ("c", -1)): -F(3, 8)})
        self.assertEqual(coefficients(algebra["F_aa"]), {
            (("B", 1), ("c", -2)): -F(9, 64),
            (("C", 1), ("c", -3)): F(9, 64)})
        # The factor1/2 in the J2 expression is independently visible here.
        self.assertEqual(coefficients(algebra["integral_J2"]), {
            (("B", 1), ("c", -2)): F(1, 2),
            (("C", 1), ("c", -3)): -F(1, 2)})

    def test_branch_hostile_is_an_exact_complex_product(self):
        algebra = n.symbolic_checks()
        self.assertEqual(coefficients(algebra["hostile_D_jump"]), {
            (("pi", 1), ("sin", 1)): F(2)})
        # At c=pi/2, e^(ic)=i: i*(-2*pi*i)=2*pi, formally using pi as an atom.
        pi = n.monomial("pi")
        real, imaginary = n.complex_product((n.Laurent(), n.Laurent.coerce(1)),
                                             (n.Laurent(), -2*pi))
        self.assertEqual(real, 2*pi)
        self.assertEqual(imaginary, n.Laurent())
        construction = n.receive_packet(n.fixture("branch-control"))["analysis"]["result"]["construction"]
        self.assertEqual(construction["selected_analytic_construction"]["hostile_increment_change"], "2*pi*sin(c)")
        self.assertFalse(construction["branch_control"]["changed_branch_packet_accepted"])

    def test_c_and_a_ingress_are_exact_and_derived_arithmetic_is_uncapped(self):
        c_packet = n.fixture(); c_packet.update(parameter="1/2", x="3/2")
        a_packet = n.fixture(); a_packet.update(parameter_kind="a", parameter="1/3", x="3/2")
        c_result = n.receive_packet(c_packet)["analysis"]["result"]["construction"]
        a_result = n.receive_packet(a_packet)["analysis"]["result"]["construction"]
        self.assertEqual(c_result["actual_fibre"], a_result["actual_fibre"])
        self.assertEqual(c_result["determinant"]["c_squared"], "1/4")
        self.assertEqual(c_result["determinant"]["c"], "1/2")
        packet = n.fixture(); packet["parameter"] = "999983/1000000"
        derived = F(n.receive_packet(packet)["analysis"]["result"]["construction"]["actual_fibre"]["a"])
        self.assertGreater(derived.numerator, 10**6)
        self.assertGreater(derived.denominator, 10**6)
        packet["parameter"] = "8"
        result = n.receive_packet(packet)["analysis"]["result"]
        self.assertEqual(F(result["construction"]["actual_fibre"]["a"]), F(256, 3))
        self.assertFalse(result["ingress_budget"]["derived_arithmetic_capped"])

    def test_endpoint_and_disjoint_strips_are_preserved(self):
        construction = n.receive_packet(n.fixture())["analysis"]["result"]["construction"]
        self.assertTrue(construction["endpoint"]["continuous"])
        self.assertFalse(construction["endpoint"]["finite_right_derivative"])
        self.assertFalse(construction["endpoint"]["Lipschitz_at_zero"])
        self.assertEqual(construction["endpoint"]["a_log_a_coefficient"], "3/16")
        strips = construction["inherited_heat_mellin_strips"]
        self.assertEqual(strips["heat"], "0<Re(s)<1/2")
        self.assertEqual(strips["endpoint_first_response"], "-1<Re(s)<-1/2")
        self.assertTrue(strips["disjoint"])
        self.assertFalse(strips["original_strip_endpoint_differentiation_valid"])
        for kind in ("a", "c"):
            packet = n.fixture(); packet.update(parameter_kind=kind, parameter="0")
            with self.assertRaises(ValueError): n.receive_packet(packet)

    def test_actual_operator_branch_and_authority_casts_are_rejected(self):
        changes = (("operator", "A_a=A0+aI"), ("receiver", "M2(C)"),
            ("trace", "ordinary-matrix-trace"), ("domain", "compact-resolvent-domain"),
            ("branch", "unmatched-Gamma-minus-2pi-i"), ("coefficient", "Q"),
            ("grading", "dimension-two"), ("automatic_promotions", True),
            ("automatic_promotions", 1), ("input_sort", "SourceGammaMetadata"))
        for key, value in changes:
            packet = n.fixture(); packet[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError): n.receive_packet(packet)
        packet = n.fixture(); packet["source_tag"] = "source-proved"
        with self.assertRaises(ValueError): n.receive_packet(packet)

    def test_ingress_bounds_and_literal_types(self):
        for key, value in (("parameter", "-1"), ("parameter", "9"),
            ("parameter", "2/2"), ("parameter", "1/1000001"),
            ("parameter", "1000001/1000000"), ("parameter", "1"*65),
            ("parameter", True), ("parameter", 1), ("parameter", 0.5),
            ("parameter", "1+2j"), ("parameter_kind", "float-c"),
            ("parameter_kind", True), ("x", "0"), ("x", "9"), ("x", 1.0)):
            packet = n.fixture(); packet[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError): n.receive_packet(packet)
        for mode in (True, [], "heat-FoxH"):
            with self.assertRaises(ValueError): n.fixture(mode)
        with self.assertRaises(ValueError): n.receive_packet([])

    def test_modes_are_serializable_expression_constructions(self):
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
            self.assertTrue(construction["general_positive_a_analytic_formula"])
            for flag in ("formal_verification", "numerical_Gamma_evaluation",
                "numerical_quadrature_performed", "certified_numerical_evaluation",
                "heat_FoxH_formula", "normalized_RDIC_identity", "standing_hard_gate_discharged"):
                self.assertFalse(construction[flag])
            json.dumps(received)
        certificate = n.encode(n.certificate())
        self.assertEqual(certificate["companion_family_count"], 1)
        self.assertEqual(len(certificate["exact_parameter_examples"]), 4)
        json.dumps(certificate)


if __name__ == "__main__":
    unittest.main()
