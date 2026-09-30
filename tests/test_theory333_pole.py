"""Independent signed cone, transverse jets, orientations and hostile guards."""
from copy import deepcopy
from fractions import Fraction as Q
import unittest

import theory333_pole as p

G = p.Gaussian


def add(*rows):
    out = {}
    for row in rows:
        for key, c in row.items():
            out[key] = out.get(key, Q(0))+c
    return {k: c for k, c in out.items() if c}


def neg(row):
    return {k: -c for k, c in row.items()}


def independent_d(row):
    rule = {"q": {"P": Q(1), "R": Q(1)}, "P": {"H": Q(-1)},
            "R": {"H": Q(1)}, "S": {"Omega": Q(1)}, "E": {"K": Q(1)},
            "H": {}, "Omega": {}, "K": {}}
    return add(*({out: c*coefficient for out, coefficient in rule[key].items()}
                 for key, c in row.items()))


def independent_cone_d(row):
    a, b, c = row
    return neg(independent_d(a)), neg(independent_d(b)), add(independent_d(c), neg(b), a)


def read_cone(row):
    return tuple({k: Q(v) for k, v in row[key].items()} for key in ("source", "filtered", "primitive"))


class SignedActualConeTests(unittest.TestCase):
    def test_actual_current_differential_squares_zero_generatorwise(self):
        for gen, degree in p.GENERATOR_DEGREES.items():
            row = {gen: Q(1)}
            self.assertEqual(p.d(row), independent_d(row))
            self.assertEqual(independent_d(independent_d(row)), {})
            for image in p.d(row):
                self.assertEqual(p.GENERATOR_DEGREES[image], degree+1)

    def test_cone_square_zero_on_each_actual_basis_slot(self):
        for gen in p.GENERATOR_DEGREES:
            for slot in range(3):
                row = [{}, {}, {}]
                row[slot] = {gen: Q(1)}
                self.assertEqual(p.cone_d(tuple(row)), independent_cone_d(row))
                self.assertEqual(independent_cone_d(independent_cone_d(row)), ({}, {}, {}))

    def test_all_actual_closed_cones_and_oriented_homotopies(self):
        result = p.analyze(p.fixture())["analysis"]["result"]["signed_local_cone"]
        cones = {k: read_cone(row) for k, row in result["closed_cones"].items()}
        pairs = {"remove_eta": ("raw", "eta_subtracted"),
                 "remove_dq": ("eta_subtracted", "distributionally_exact_subtracted"),
                 "exact_to_smooth": ("distributionally_exact_subtracted", "smooth"),
                 "raw_to_smooth": ("raw", "smooth")}
        for row in cones.values():
            self.assertEqual(independent_cone_d(row), ({}, {}, {}))
        for key, (left, right) in pairs.items():
            lhs = tuple(add(a, neg(b)) for a, b in zip(cones[left], cones[right]))
            self.assertEqual(independent_cone_d(read_cone(result["homotopies"][key])), lhs)
        self.assertEqual(read_cone(result["homotopy_boundaries"]["exact_to_smooth"]),
                         ({}, {"H": Q(-1)}, {"R": Q(-1)}))

    def test_omitted_supported_contact_or_unchanged_curvature_leaves_defect(self):
        # Curvature Omega-H requires primitive S-R; dropping R leaves +H.
        bad = ({}, {"Omega": Q(1), "H": Q(-1)}, {"S": Q(1)})
        self.assertEqual(independent_cone_d(bad), ({}, {}, {"H": Q(1)}))
        # Keeping Omega with primitive S-R and zero source leaves -H.
        bad = ({}, {"Omega": Q(1)}, {"S": Q(1), "R": Q(-1)})
        self.assertEqual(independent_cone_d(bad), ({}, {}, {"H": Q(-1)}))

    def test_filtered_current_filler_does_not_cast_scalar_or_geometric_source(self):
        result = p.analyze(p.fixture())["analysis"]["result"]["signed_local_cone"]
        self.assertTrue(result["local_F1_current_homotopy_supplied"])
        self.assertFalse(result["scalar_q_leg_filtered_as_F1"])
        self.assertFalse(result["geometric_chain_filter_Tate_global_adapter_supplied"])
        self.assertIn("NOT ordinary", result["source_native_realization"]["H_source"])


class NativeJetSeparatorTests(unittest.TestCase):
    def test_dR_signs_and_closedness_with_actual_germ_nu_derivative(self):
        for nu in (G(), G(Q(1, 1024), Q(-1, 1024))):
            g = p.prior.coefficient_germs(G(Q(-1), Q(1, 16)), nu)
            self.assertEqual(p.contact_H(g), {((0, 1), 3): -g["A"][-4]/6,
                                             ((0, 1), 1): -g["A"][-2],
                                             ((1, 2), 2): g["dA_dnu"][-4]/6,
                                             ((1, 2), 0): g["dA_dnu"][-2]})
            self.assertEqual(p.contact_dH(g), {})
            self.assertNotEqual(g["A"][-4], G())

    def test_sigma_cubed_zero_trace_has_nonzero_thirdjet_action(self):
        for a in (G(Q(-1), Q(1, 16)), G(Q(-31, 32), Q(1, 32))):
            g = p.prior.coefficient_germs(a, G())
            # dR coefficient -A4/6, delta''' action -6, complex volume -4.
            self.assertEqual(p.test_action(g, {(3, 0): G(1)}), -4*g["A"][-4])
            self.assertNotEqual(p.test_action(g, {(3, 0): G(1)}), G())
        result = p.receive_packet(p.fixture("separator"))["analysis"]["result"]
        self.assertEqual(result["test_ordinary_divisor_action"], ["0", "0"])
        self.assertTrue(result["entered_test_separates_order0_source"])

    def test_lower_and_antiholomorphic_jets_do_not_fabricate_a_witness(self):
        for powers in ([2, 0], [0, 3], [1, 1], [2, 1]):
            packet = p.fixture("separator")
            packet["test_jet"][0]["powers"] = powers
            result = p.analyze(packet)["analysis"]["result"]
            self.assertEqual(result["test_H_action_over_pi_R0"], ["0", "0"])
            self.assertFalse(result["entered_test_separates_order0_source"])
            self.assertEqual(result["H_transverse_distribution_order"], 3)

    def test_linear_and_complex_cubic_test_coefficients_are_entered(self):
        packet = p.fixture("separator")
        packet["test_jet"] = [{"powers": [1, 0], "coefficient": ["2/3", "1/5"]},
                              {"powers": [3, 0], "coefficient": ["-1/2", "2/7"]}]
        g = p.prior.coefficient_germs(G(Q(-1), Q(1, 16)), G())
        expected = -4*(g["A"][-2]*G(Q(2, 3), Q(1, 5))+g["A"][-4]*G(Q(-1, 2), Q(2, 7)))
        self.assertEqual(p.analyze(packet)["analysis"]["result"]["test_H_action_over_pi_R0"],
                         p.prior.prior.parent.gaussian_json(expected))

    def test_exact_current_separation_is_not_a_nonzero_hodge_class(self):
        result = p.analyze(p.fixture("separator"))["analysis"]["result"]
        self.assertTrue(result["H_is_exact_in_full_local_current_complex"])
        self.assertFalse(result["H_is_nonzero_cohomological_or_Hodge_obstruction"])
        self.assertFalse(result["H_is_ordinary_divisor_integration_current"])


class ConstantChartCovarianceTests(unittest.TestCase):
    def test_scalar_Q_is_same_under_exact_complex_scale(self):
        a, nu = G(Q(-1), Q(1, 16)), G(Q(1, 1024))
        g = p.prior.coefficient_germs(a, nu)
        for c in (G(2, 1), G(Q(1, 2), Q(-1, 2)), G(-1)):
            new = p.rescale_germs(g, c)
            for sigma in (G(Q(1, 7), Q(1, 13)), G(Q(-1, 11))):
                tau = c*sigma
                before = -g["A"][-4]/(3*sigma**3)-g["A"][-2]/sigma
                after = -new["A"][-4]/(3*tau**3)-new["A"][-2]/tau
                self.assertEqual(before, after)
            old_curv, new_curv = p.prior.curvature_modes(g), p.prior.curvature_modes(new)
            self.assertEqual(new_curv, {power: c**(-power-1)*v for power, v in old_curv.items()})

    def test_rescale_does_not_assert_nonlinear_reregularization(self):
        result = p.analyze(p.fixture("rescale"))["analysis"]["result"]
        self.assertTrue(result["transported_scalar_Q_is_same_current"])
        self.assertFalse(result["nonlinear_reregularization_or_canonical_global_PV_claimed"])


class StrictCurrentConeGuards(unittest.TestCase):
    def test_hard_sign_filter_source_branch_scope_and_authority_hostiles(self):
        for key, value in (("cone_differential", "D=(dA,dB,dC+B-A)"),
                           ("filter", "q-in-F1;KLM-p-Tate-identified"),
                           ("source_receiver", "all-distributional-jets-are-algebraic-cycles"),
                           ("sheet", "independent-root-sign"),
                           ("wedge_order", "unsigned-volume"),
                           ("current_convention", "unspecified-renormalization"),
                           ("output", "global-Hodge-obstruction"),
                           ("automatic_promotions", False), ("unknown", 0)):
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=key):
                p.analyze(packet)

    def test_jet_literal_types_trace_budget_uniqueness_and_order(self):
        bads = ([{"powers": [0, 0], "coefficient": ["1", "0"]}],
                [{"powers": [True, 0], "coefficient": ["1", "0"]}],
                [{"powers": [4, 0], "coefficient": ["1", "0"]}],
                [{"powers": [1, 0], "coefficient": ["0", "0"]}],
                [{"powers": [1, 0], "coefficient": [1, "0"]}],
                [{"powers": [1, 0], "coefficient": ["1", "0"]}]*2,
                [{"powers": [3, 0], "coefficient": ["1", "0"]},
                 {"powers": [1, 0], "coefficient": ["1", "0"]}])
        for value in bads:
            packet = p.fixture("separator")
            packet["test_jet"] = value
            with self.assertRaises(ValueError):
                p.analyze(packet)

    def test_domain_scale_modes_and_nested_no_mutation(self):
        for key, value in (("parameter", ["-1", "0"]), ("parameter", ["-1", "-1/16"]),
                           ("normal_coordinate", ["1", "0"]), ("normal_coordinate", ["0/1", "0"])):
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                p.analyze(packet)
        for value in (["0", "0"], ["5", "0"], ["1/8", "0"]):
            packet = p.fixture("rescale")
            packet["chart_scale"] = value
            with self.assertRaises(ValueError):
                p.analyze(packet)
        for mode in ("cone", "separator", "rescale"):
            packet = p.fixture(mode)
            original = deepcopy(packet)
            result = p.receive_packet(packet)
            self.assertEqual(packet, original)
            result["analysis"]["input"]["parameter"][0] = "0"
            result["analysis"]["result"]["R_Q"][0]["coefficient_over_pi_R0"][0] = "9"
            self.assertEqual(packet, original)
            self.assertEqual(p.fixture(mode), original)
        for mode in ("global", None, True):
            with self.assertRaises(ValueError):
                p.fixture(mode)


if __name__ == "__main__":
    unittest.main()
