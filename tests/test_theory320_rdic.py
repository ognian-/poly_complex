"""Independent boundary algebra and strict receiver hostiles; no domain sampling."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory320_rdic as r


class TransmissionRDICTests(unittest.TestCase):
    def test_regular_invertible_match(self):
        p = r.fixture("regular")
        out = r.receive_packet(p)
        self.assertEqual(out["interface_ranks"], [3, 4, 1])
        self.assertEqual(out["boundary_d0_plus"], r.encode(r.scale(r.J, F(2))))
        t0 = r.matrix(p["interface_maps"][0], 3, 3)
        self.assertNotEqual(r.multiply(r.transpose(t0), t0), r.identity(3))
        self.assertEqual(out["regular_adjoint_derivative_interface"],
                         "v_minus=(T^q)^*v_plus; outer v=0")
        self.assertFalse(out["global_smooth_parallel_transport_claimed"])

    def test_singular_actual_harmonic_match(self):
        out = r.receive_packet(r.fixture())
        self.assertTrue(out["canonical_harmonic_matching"])
        self.assertEqual(out["interface_ranks"], [1, 4, 1])
        self.assertTrue(out["right_weighted_Q0_residue_can_be_nonzero"])
        self.assertTrue(out["matching_adds_Q0_residue_constraint"])
        self.assertTrue(out["right_weighted_Q0_residue_forced_zero_by_matching"])
        self.assertFalse(out["spatial_operator_right_Linfinity_linear"])
        self.assertFalse(out["vertical_trace_dimensions_transferred"])
        self.assertFalse(out["total_cohomology_computed"])
        self.assertTrue(out["contains_minimal_cut_extension"])
        self.assertTrue(out["contained_in_maximal_cut_extension"])

    def test_weighted_residue_threshold_is_not_ordinary_trace(self):
        cases = [("power", "1/4"), ("power", "1/2"),
                 ("power", "1"), ("flat", "1/4"), ("flat", "2")]
        outputs = [r.receive_packet(r.fixture("singular", k, a)) for k, a in cases]
        self.assertEqual([o["right_weighted_Q0_residue_can_be_nonzero"] for o in outputs],
                         [True, False, False, False, False])
        self.assertTrue(all(o["singular_Q0_finite_ordinary_trace_must_be_zero"]
                            for o in outputs))
        self.assertTrue(all(o["interface_ranks"] == [1, 4, 1] for o in outputs))

    def test_singular_boundary_arrow_has_no_extra_amplitude(self):
        p = r.fixture()
        p["right_amplitude"] = "7/3"
        out = r.receive_packet(p)
        self.assertEqual(out["boundary_d0_plus"], r.encode(r.J))
        self.assertEqual(out["parameters"]["c_plus"], "7/3")

    def test_general_boundary_cochain_maps_are_checked(self):
        p = r.fixture()
        # Zero map is allowed: right traces vanish; left remains unconstrained.
        p["interface_maps"] = [r.encode(r.zeros(d, d)) for d in (3, 4, 1)]
        out = r.receive_packet(p)
        self.assertEqual(out["interface_ranks"], [0, 0, 0])
        self.assertFalse(out["canonical_harmonic_matching"])
        # A noncanonical harmonic boundary map may feed left e1 into P0.
        _, _, p0, _, _, _ = r.constant_complex()
        a = deepcopy(p0)
        a[1][0] = a[2][0] = F(1)
        p = r.fixture()
        p["interface_maps"][0] = r.encode(a)
        self.assertEqual(r.receive_packet(p)["interface_ranks"], [1, 4, 1])

    def test_regular_general_cochain_map_and_equal_weight_identity(self):
        p = r.fixture("regular")
        p["left_amplitude"] = p["right_amplitude"] = "3/2"
        p["interface_maps"] = [r.encode(r.identity(d)) for d in (3, 4, 1)]
        self.assertEqual(r.receive_packet(p)["interface_ranks"], [3, 4, 1])
        p["interface_maps"] = [r.encode(r.scale(r.identity(d), F(3))) for d in (3, 4, 1)]
        self.assertEqual(r.receive_packet(p)["interface_ranks"], [3, 4, 1])

    def test_regular_identity_cannot_cross_unequal_weights(self):
        p = r.fixture("regular")
        p["interface_maps"][0] = r.encode(r.identity(3))
        with self.assertRaisesRegex(ValueError, "degree-zero boundary chain"):
            r.receive_packet(p)

    def test_rank_jump_rejects_invertible_degree_zero_match(self):
        for exponent in ("1/4", "1/2", "2"):
            p = r.fixture("singular", "power", exponent)
            p["interface_maps"][0] = r.encode(r.identity(3))
            with self.assertRaisesRegex(ValueError, "degree-zero boundary chain"):
                r.receive_packet(p)

    def test_degree_one_chain_identity_is_not_optional(self):
        for mode in ("regular", "singular"):
            p = r.fixture(mode)
            p["interface_maps"][2] = [["2"]]
            with self.assertRaisesRegex(ValueError, "degree-one boundary chain"):
                r.receive_packet(p)

    def test_independent_signed_totalization_and_trace_map(self):
        # Power a=1, u=e1 on the positive stratum, w=x. At x=1/2,
        # nabla0 u=e1/x and derivative(wJu)=Je1: mixed terms cancel.
        e1 = [[F(1)], [F(0)], [F(0)]]
        u = F(1, 2)
        vertical_covariant = r.multiply(r.scale(r.J, u), r.scale(e1, 1/u))
        spatial_vertical = r.multiply(r.J, e1)
        self.assertEqual(r.subtract(vertical_covariant, spatial_vertical), r.zeros(4, 1))
        self.assertNotEqual(r.add(vertical_covariant, spatial_vertical), r.zeros(4, 1))
        # Subcritical u=e1/w has weighted residue e1, so its output trace
        # Je1 cannot match any left d0=0 trace.
        self.assertNotEqual(spatial_vertical, r.zeros(4, 1))
        _, _, p0, p1, k, sec = r.constant_complex()
        self.assertEqual(r.multiply(r.J, p0), r.zeros(4, 3))
        self.assertEqual(r.add(r.add(p1, r.multiply(r.J, k)), r.multiply(sec, r.S)),
                         r.identity(4))

    def test_regular_signed_green_relation_exactly(self):
        p = r.fixture("regular")
        t = r.matrix(p["interface_maps"][0], 3, 3)
        am, vp = [[F(2)], [F(-1)], [F(3)]], [[F(5)], [F(4)], [F(-2)]]
        ap, vm = r.multiply(t, am), r.multiply(r.transpose(t), vp)
        scalar = lambda x, y: r.multiply(r.transpose(x), y)[0][0]
        self.assertEqual(scalar(am, vm)-scalar(ap, vp), 0)
        self.assertNotEqual(scalar(am, vm)+scalar(ap, vp), 0)

    def test_weighted_residue_and_cutoff_estimate_inputs_exactly(self):
        # For f=x^b, w=c*x^a, residue-zero u=x^(b+1)/(a+b+1).
        # This algebra verifies L_w u=f on a finite rational family;
        # convergence and minimal-domain claims are the written proof.
        for a in (F(1, 4), F(1, 2), F(2)):
            for b in (F(0), F(1), F(3)):
                coefficient = F(1)/(a+b+1)
                self.assertEqual((b+1)*coefficient+a*coefficient, 1)
        # Integrability exponent for the nonzero-residue homogeneous term.
        self.assertEqual([1-2*a > 0 for a in (F(1, 4), F(1, 2), F(2))],
                         [True, False, False])

    def test_projection_and_coefficient_fibre_dimension(self):
        p = r.fixture()
        p["projection"] = [["1/2", "1/2"], ["1/2", "1/2"]]
        self.assertEqual(r.receive_packet(p)["coefficient_fibre_dimension"], 2)
        p["projection"] = r.encode(r.identity(3))
        self.assertEqual(r.receive_packet(p)["coefficient_fibre_dimension"], 9)
        for bad in ([["0"]], [["1", "1"], ["0", "0"]], []):
            p["projection"] = bad
            with self.assertRaises(ValueError):
                r.receive_packet(p)

    def test_literal_receiver_and_domain_guards(self):
        bad_fields = [("coefficient", "solid"), ("handedness", "left"),
                      ("metric", "weighted-recompletion"), ("outer_boundary", "Dirichlet"),
                      ("spatial_orientation", "outward"), ("totalization_sign", "+1"),
                      ("mode", "arbitrary"), ("weight_kind", "constant"),
                      ("weight_exponent", "0"), ("left_amplitude", "1"),
                      ("right_amplitude", "0"), ("weight_exponent", "2/2"),
                      ("weight_exponent", 1), ("weight_exponent", True),
                      ("weight_exponent", "1e-2"), ("right_amplitude", "1+1")]
        for key, value in bad_fields:
            p = r.fixture()
            p[key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.receive_packet(p)
        for key, value in [("weight_kind", "power"), ("weight_exponent", "1"),
                           ("left_amplitude", "0")]:
            p = r.fixture("regular")
            p[key] = value
            with self.assertRaises(ValueError):
                r.receive_packet(p)

    def test_wrong_arrows_shape_and_claim_injection(self):
        for key, value in [("d0", [["0"]*3 for _ in range(4)]),
                           ("d1", [["0", "0", "0", "0"]]),
                           ("interface_maps", []), ("projection", (("1",),))]:
            p = r.fixture()
            p[key] = value
            with self.assertRaises(ValueError):
                r.receive_packet(p)
        p = r.fixture()
        p["total_cohomology_vanishes"] = True
        with self.assertRaises(ValueError):
            r.receive_packet(p)
        p = r.fixture()
        p["interface_maps"] = tuple(p["interface_maps"])
        with self.assertRaises(ValueError):
            r.receive_packet(p)

    def test_returned_input_does_not_alias(self):
        p = r.fixture()
        saved = deepcopy(p)
        out = r.receive_packet(p)
        out["input"]["interface_maps"][0][0][0] = "13"
        self.assertEqual(p, saved)


if __name__ == "__main__":
    unittest.main()
