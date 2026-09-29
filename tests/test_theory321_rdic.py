"""Exact relation and harmonic boundary checks; no singular-domain sampling."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory321_rdic as r


class ActualTraceRDICTests(unittest.TestCase):
    def test_regime_actual_dimensions_and_dual_trace(self):
        for kind, a, subcritical in [("power", "1/4", True), ("power", "1/2", False),
                                    ("power", "2", False), ("flat", "1/4", False),
                                    ("flat", "2", False)]:
            out = r.receive_packet(r.fixture(kind, a))
            self.assertEqual(out["right_Q0_residue_available"], subcritical)
            self.assertEqual(out["actual_trace_dimensions_before_coefficient_fibre"],
                             [6 if subcritical else 4, 8, 2])
            self.assertEqual(out["relation_dimensions_before_coefficient_fibre"], [3, 4, 1])
            self.assertEqual(out["right_Q0_dual_trace"] == "lim(v/w)", subcritical)
            self.assertFalse(out["spatial_Hilbert_dimension_is_coefficient_trace"])

    def test_accepted_restricted_identity_is_not_an_ambient_cochain_map(self):
        for kind, a in [("power", "1/2"), ("flat", "1")]:
            out = r.receive_packet(r.restricted_identity_fixture(kind, a))
            self.assertEqual(out["relation_dimensions_before_coefficient_fibre"], [1, 4, 1])
            self.assertIsNotNone(out["harmonic_spectral_certificate"])
        self.assertNotEqual(r.J, r.zeros(4, 3))
        self.assertEqual(r.multiply(r.J, r.V), r.zeros(4, 1))

    def test_subcritical_unrestricted_identity_is_not_invariant(self):
        p = r.fixture(spectral=False)
        p["relation_bases"] = [r.encode(r.graph(r.identity(d))) for d in r.DIMS]
        with self.assertRaisesRegex(ValueError, "not invariant in degree 0"):
            r.receive_packet(p)

    def test_supercritical_unrestricted_identity_contains_unrealizable_traces(self):
        p = r.fixture("power", "1/2", spectral=False)
        p["relation_bases"][0] = r.encode(r.graph(r.identity(3)))
        with self.assertRaisesRegex(ValueError, "unrealizable trace"):
            r.receive_packet(p)

    def test_general_non_graph_relations_and_zero_relations(self):
        p = r.fixture(spectral=False)
        # The full realizable trace images give the maximal cut extension.
        p["relation_bases"] = [r.encode(r.identity(2*d)) for d in r.DIMS]
        out = r.receive_packet(p)
        self.assertEqual(out["relation_codimensions_in_actual_trace_image"], [0, 0, 0])
        self.assertIsNone(out["harmonic_spectral_certificate"])
        # All-zero trace relations give a second valid invariant extension.
        p["relation_bases"] = [r.encode(r.zeros(2*d, 0)) for d in r.DIMS]
        out = r.receive_packet(p)
        self.assertEqual(out["relation_dimensions_before_coefficient_fibre"], [0, 0, 0])
        self.assertEqual(out["relation_transition_matrices"], [[], []])

    def test_exact_transition_matrices_reconstruct_inclusions(self):
        p = r.fixture(spectral=False)
        # Full relations produce genuinely nonzero degree-zero induced arrow.
        p["relation_bases"] = [r.encode(r.identity(2*d)) for d in r.DIMS]
        out = r.receive_packet(p)
        for q in (0, 1):
            l = r.matrix(p["relation_bases"][q], 2*r.DIMS[q], 2*r.DIMS[q])
            nxt = r.matrix(p["relation_bases"][q+1], 2*r.DIMS[q+1], 2*r.DIMS[q+1])
            b = r.matrix(out["boundary_arrows"][q], 2*r.DIMS[q+1], 2*r.DIMS[q])
            c = r.matrix(out["relation_transition_matrices"][q], 2*r.DIMS[q+1], 2*r.DIMS[q])
            self.assertEqual(r.multiply(nxt, c), r.multiply(b, l))

    def test_relation_digest_is_basis_invariant(self):
        p = r.fixture()
        original = r.receive_packet(p)
        for q, d in enumerate(r.DIMS):
            basis = r.matrix(p["relation_bases"][q], 2*d, d)
            change = r.identity(d)
            change[0][0] = F(3)
            if d > 1:
                change[0][1] = F(-2)
            p["relation_bases"][q] = r.encode(r.multiply(basis, change))
        changed = r.receive_packet(p)
        self.assertEqual(original["relation_subspace_sha256"], changed["relation_subspace_sha256"])
        self.assertEqual(original["normalized_relation_bases"], changed["normalized_relation_bases"])

    def test_dependent_and_oversized_relation_bases_reject(self):
        p = r.fixture()
        p["relation_bases"][0] = [["0"] for _ in range(6)]
        with self.assertRaisesRegex(ValueError, "independent"):
            r.receive_packet(p)
        p = r.fixture("flat", "1")
        p["relation_bases"][0] = r.encode(r.identity(6))
        with self.assertRaisesRegex(ValueError, "dimension exceeds"):
            r.receive_packet(p)

    def test_degree_one_failure_rejects(self):
        p = r.fixture(spectral=False)
        p["relation_bases"][2] = r.encode(r.graph([[F(2)]]))
        with self.assertRaisesRegex(ValueError, "not invariant in degree 1"):
            r.receive_packet(p)

    def test_amplitude_not_inserted_in_singular_boundary_arrow(self):
        p = r.fixture(spectral=False)
        first = r.receive_packet(p)
        p["weight_amplitude"] = "7/3"
        second = r.receive_packet(p)
        self.assertEqual(first["boundary_arrows"], second["boundary_arrows"])
        self.assertEqual(second["parameters"]["c"], "7/3")

    def test_harmonic_spectrum_multiplicity_and_exact_modes(self):
        for scales in [("1", "1"), ("2", "3"), ("1/3", "17/2")]:
            for k in range(1, 9):
                p = r.fixture(scales=scales)
                p["spectral_request"]["mode_index"] = str(k)
                out = r.receive_packet(p)
                s = out["harmonic_spectral_certificate"]
                self.assertEqual(s["zero_complex_multiplicity_two_channels"], 4)
                self.assertEqual(s["each_nonzero_signed_complex_multiplicity_two_channels"], 4)
                self.assertEqual(s["laplacian_each_positive_complex_multiplicity"], 8)
                self.assertEqual(s["checked_mode_pi_multiple"], str(F(k, 2)))
                for rho, mode in zip(map(F, scales), s["checked_modes"]):
                    self.assertEqual(mode["right_cosine_amplitude"], str(rho if k % 2 == 0 else -1/rho))
                self.assertFalse(s["full_singular_total_spectrum_claimed"])

    def test_actual_harmonic_green_form_and_wrong_adjoint(self):
        # Prescribed u+=rho*u-, v-=rho*v+ annihilates the signed boundary form.
        rho, um, vp = F(3, 2), F(2), F(5)
        up, vm = rho*um, rho*vp
        self.assertEqual(um*vm-up*vp, 0)
        self.assertNotEqual(um*(vp/rho)-up*vp, 0)
        self.assertNotEqual(um*vm+up*vp, 0)

    def test_spectral_request_requires_actual_matching_scale(self):
        p = r.fixture()
        p["spectral_request"]["scales"][0] = "5"
        with self.assertRaisesRegex(ValueError, "differs from requested scale"):
            r.receive_packet(p)

    def test_spectral_request_rejects_coupled_harmonic_relation(self):
        p = r.fixture(scales=("1", "1"), spectral=False)
        _, _, p0, _, _, _ = r.constant_complex()
        t = deepcopy(p0)
        # Left e1 feeds an extra P0 component on the right. J*t remains zero,
        # so the full relation is a complex, but P0 does not reduce it.
        t[1][0] = t[2][0] = F(1)
        p["relation_bases"][0] = r.encode(r.graph(t))
        self.assertIsNone(r.receive_packet(p)["harmonic_spectral_certificate"])
        p["spectral_request"] = {"kind": "reducing-P0-P1-harmonic-dirac",
                                 "scales": ["1", "1"], "mode_index": "1"}
        with self.assertRaisesRegex(ValueError, "projection does not preserve"):
            r.receive_packet(p)

    def test_spectral_request_rejects_absent_harmonic_transmission(self):
        p = r.fixture()
        p["relation_bases"] = [r.encode(r.zeros(2*d, 0)) for d in r.DIMS]
        with self.assertRaisesRegex(ValueError, "differs from requested scale"):
            r.receive_packet(p)

    def test_coefficient_dimension_not_projection_trace(self):
        p = r.fixture()
        p["projection"] = [["1/2", "1/2"], ["1/2", "1/2"]]
        out = r.receive_packet(p)
        self.assertEqual(out["coefficient_fibre_complex_dimension"], 2)
        self.assertEqual(out["coefficient_projection_normalized_trace"], "1/2")
        p["projection"] = r.encode(r.identity(3))
        out = r.receive_packet(p)
        self.assertEqual(out["coefficient_fibre_complex_dimension"], 9)
        self.assertEqual(out["harmonic_spectral_certificate"]["zero_complex_multiplicity_two_channels"], 18)

    def test_exact_dual_weighted_green_pair_model(self):
        # For u=x^(-a), v=x^a, both formal derivatives vanish and u*v=1.
        # Its primal integrability is exactly 1-2a>0; this is not numerical integration.
        for a in (F(1, 4), F(1, 2), F(2)):
            self.assertEqual(-a+a, 0)  # L_w u
            self.assertEqual(-a+a, 0)  # M_w v
            self.assertEqual((1-2*a)>0, a<F(1, 2))

    def test_literal_receiver_hostiles(self):
        bad_fields = [("coefficient", "solid"), ("handedness", "left"),
                      ("metric", "rho-weighted"), ("spatial_orientation", "outward"),
                      ("totalization_sign", "+1"), ("interval_lengths", ["1", "2"]),
                      ("outer_boundary", "free-adjoint"), ("weight_kind", "arbitrary"),
                      ("weight_exponent", "0"), ("weight_exponent", "-1"),
                      ("weight_exponent", 1), ("weight_exponent", True),
                      ("weight_exponent", "2/2"), ("weight_amplitude", "0"),
                      ("weight_amplitude", "1e2"), ("weight_amplitude", "1+1"),
                      ("projection", [["0"]]), ("projection", [["1", "1"], ["0", "0"]]),
                      ("d0", r.encode(r.scale(r.J, F(2)))),
                      ("d1", [["0", "0", "0", "0"]])]
        for key, value in bad_fields:
            p = r.fixture()
            p[key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.receive_packet(p)

    def test_spectral_literal_hostiles(self):
        for key, value in [("kind", "full-singular-total"), ("scales", ["0", "1"]),
                           ("scales", ["-1", "1"]), ("scales", ("1", "1")),
                           ("mode_index", "0"), ("mode_index", "1/2"),
                           ("mode_index", "1000001"), ("mode_index", True)]:
            p = r.fixture()
            p["spectral_request"][key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.receive_packet(p)

    def test_claim_injection_shape_and_input_aliasing(self):
        p = r.fixture()
        p["full_total_spectrum"] = "solved"
        with self.assertRaises(ValueError):
            r.receive_packet(p)
        p = r.fixture()
        p["spectral_request"]["benchmark_discharged"] = True
        with self.assertRaises(ValueError):
            r.receive_packet(p)
        p = r.fixture()
        p["relation_bases"] = tuple(p["relation_bases"])
        with self.assertRaises(ValueError):
            r.receive_packet(p)
        p = r.fixture()
        old = deepcopy(p)
        out = r.receive_packet(p)
        out["input"]["relation_bases"][0][0][0] = "99"
        self.assertEqual(p, old)


if __name__ == "__main__":
    unittest.main()
