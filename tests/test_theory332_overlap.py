"""Exact native prism/Hom controls; no finite check proves the smooth theorem."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path
import unittest

import theory332_overlap as h


def monomial(n, degree, polynomial_degree=0):
    axes = tuple(range(degree))
    exponent = tuple(int(j == n-1)*polynomial_degree for j in range(n))
    return h.Form(n, degree, {axes: {exponent: Q(1)}})


def independent_boundary(engine, face, a, b, simplex):
    target = Q(0)
    if simplex.dimension:
        for j in range(simplex.dimension+1):
            target += (-1)**j*engine.operation(face, a, b, simplex.restrict(
                tuple(i for i in range(simplex.dimension+1) if i != j)))
    sign = -1 if len(face) % 2 else 1
    return (target-sign*engine.operation(face, h.forms.de_rham(a), b, simplex)
            -sign*(-1)**a.degree*engine.operation(face, a, h.forms.de_rham(b), simplex))


class PolynomialSingularPrisms(unittest.TestCase):
    def test_nonlinear_pullback_exact_moments_and_orientation(self):
        simplex = h.SingularSimplex(2, ({(2, 0): Q(1)}, {(0, 1): Q(1)}))
        area = monomial(2, 2)
        # Pullback is 2u du dv; integrate over u+v<=1.
        self.assertEqual(h.integral(area, simplex), Q(1, 3))
        opposite = simplex.restrict((0, 2, 1))
        self.assertEqual(h.integral(area, opposite), Q(-1, 3))
        zero = h.SingularSimplex.affine(((Q(0), Q(0)),))
        self.assertEqual(h.integral(monomial(2, 0), zero), Q(1))

    def test_actual_prism_not_affine_vertex_cone_and_stokes(self):
        edge = h.SingularSimplex.affine(((Q(1), Q(0)), (Q(0), Q(1))))
        q = (Q(0), Q(0))
        prism = edge.prism(q, 0)
        self.assertTrue(any(sum(e) == 2 for p in prism.coordinates for e in p))
        omega = h.Form(2, 1, {(1,): {(1, 0): Q(1)}})  # x dy
        for s in (edge, prism, edge.prism(q, 1)):
            lhs = h.integral(h.forms.de_rham(omega), s)
            rhs = sum((-1)**j*h.integral(omega, s.restrict(tuple(
                i for i in range(s.dimension+1) if i != j))) for j in range(s.dimension+1))
            if s.dimension == 2:
                self.assertEqual(lhs, rhs)

    def test_prism_chain_homotopy_orientation(self):
        vertices = ((Q(1), Q(0)), (Q(0), Q(1)))
        s = h.SingularSimplex.affine(vertices)
        q = (Q(-1), Q(-1))
        omega = h.Form(2, 1, {(1,): {(1, 0): Q(1)}})
        # I(d omega)(P s)+I(omega)(P boundary s)=I(omega)(s)-constant^*.
        first = sum((-1)**j*h.integral(h.forms.de_rham(omega), s.prism(q, j)) for j in range(2))
        second = sum((-1)**j*h.integral(omega, s.restrict((1-j,)).prism(q, 0)) for j in range(2))
        self.assertEqual(first+second, h.integral(omega, s))
        self.assertNotEqual(first, Q(0))


class NativeHomCoherence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet = h.fixture()
        cls.receipt = h.receive_packet(cls.packet)

    def setup_engine(self, mode="prism"):
        p = h.fixture(mode)
        n, boxes, centers, r, refs, vertices = h.cover_data(p)
        a, b = (h.old.parse_form(p[key], n) for key in ("alpha", "beta"))
        return h.Coherence(centers, r, refs, mode), a, b, vertices

    def test_guard_reduction_is_actual_and_all_four_equations_hold(self):
        result = self.receipt["analysis"]["result"]
        self.assertFalse(result["original_centers_in_all_members"])
        self.assertTrue(result["native_pair_triple_quadruple_coherence"])
        self.assertEqual(len(result["coherence_checks"]), 15)
        self.assertTrue(all(not row["partial_minus_named_residual"] for row in result["coherence_checks"]))
        self.assertTrue(result["beta_nonclosed"])
        self.assertFalse(result["arbitrary_Cech_input_transfer"])
        self.assertFalse(result["all_arity_A_infinity_morphism"])
        # Old common-center backend rejects this actual cover.
        prior = h.old.fixture("overlap")
        for key in ("open_boxes", "basepoints"):
            prior[key] = deepcopy(self.packet[key][:3])
        with self.assertRaises(ValueError):
            h.old.receive_packet(prior)

    def test_nonzero_projector_correction_is_not_optional(self):
        engine, a, b, vertices = self.setup_engine()
        face = (0, 1, 3)
        point = h.SingularSimplex.affine((vertices[0],))
        self.assertEqual(engine.projector_correction(face, a, b, point), Q(1, 3))
        class Unrepaired(h.Coherence):
            def projector_correction(self, face, alpha, beta, simplex):
                return Q(0)
        bad = Unrepaired(engine.centers, engine.source_reference, engine.references)
        # The lost source term appears on the next Hom boundary, not by
        # replacing a constant by a scalar equality on only the displayed input.
        area_xz = h.Form(3, 2, {(0, 2): {(0, 0, 0): Q(1)}})
        controls = ((area_xz, b), (a, h.forms.de_rham(b)), (a, b))
        residuals = []
        for aa, bb in controls:
            degree = aa.degree+bb.degree-len(face)+1
            residuals += h.rows_for(lambda s: independent_boundary(bad, face, aa, bb, s)
                                   -bad.residual(face, aa, bb, s), degree, vertices)
        self.assertTrue(residuals)

    def test_quadruple_nonclosed_witness_requires_Q_and_sign(self):
        engine, a, b, vertices = self.setup_engine()
        face = (0, 1, 2, 3)
        point = h.SingularSimplex.affine((vertices[0],))
        q_on_db = engine.operation(face, a, h.forms.de_rham(b), point)
        self.assertEqual(q_on_db, Q(-2, 3))
        defect = engine.residual(face, a, b, point)
        self.assertEqual(defect, Q(-2, 3))
        self.assertEqual(independent_boundary(engine, face, a, b, point), defect)
        # Total F3=-Q, so switching to +Q doubles the uncorrected -delta N.
        self.assertEqual(-defect-independent_boundary(engine, face, a, b, point), Q(4, 3))

    def test_all_degree_pairs_and_nonclosed_forms_bounded_companion(self):
        engine, _, _, vertices = self.setup_engine()
        # Every degree pair on a genuine two-cover; sparse x-polynomials
        # introduce nonclosed inputs. Triple/quad witnesses are separate.
        for p in range(4):
            for q in range(4):
                a, b = monomial(3, p, 1), monomial(3, q, 0)
                for face in ((0,), (1,), (0, 1)):
                    degree = p+q-len(face)+1
                    residual = h.rows_for(lambda s: independent_boundary(engine, face, a, b, s)
                        -(h.E(a, b, s) if len(face) == 1 else engine.residual(face, a, b, s)), degree, vertices)
                    self.assertEqual(residual, [], (p, q, face))

    def test_strict_reference_gauge_preserves_K_and_zero_higher_reason(self):
        result = h.receive_packet(h.fixture("reference"))["analysis"]["result"]
        self.assertEqual(result["K"], self.receipt["analysis"]["result"]["K"])
        self.assertTrue(any(row["cochain"] for row in result["J"]))
        self.assertTrue(all(not row["cochain"] for row in result["N"]+result["Q"]))
        self.assertEqual(result["higher_zero_reason"], "delta(B_j-B_i)=0 literally")

    def test_two_three_and_four_cover_mode_recipes(self):
        for count in (2, 3):
            p = h.fixture("reference")
            p["open_boxes"], p["basepoints"] = p["open_boxes"][:count], p["basepoints"][:count]
            p["overlap_references"] = [row for row in p["overlap_references"] if max(row["face"]) < count]
            self.assertEqual(h.receive_packet(p)["analysis"]["result"]["cover_count"], count)


class StrictReceivers(unittest.TestCase):
    def test_schema_sign_coefficient_and_support_hostiles_raise(self):
        for key, value in (("dimension", True), ("dimension", 4), ("automatic_promotions", False),
                           ("ordering", "reverse-AW"), ("total_sign", "K+J-N+Q"),
                           ("input_kind", "arbitrary-Cech-cochain-input"), ("output", "global-Kahler-arrow"),
                           ("unknown", 1), ("source_reference", ["2", "0", "0"])):
            p = h.fixture()
            p[key] = value
            with self.assertRaises(ValueError, msg=key):
                h.receive_packet(p)
        for mutate in (
                lambda p: p["basepoints"][0].__setitem__(0, "2"),
                lambda p: p["overlap_references"][0].__setitem__("point", ["2", "0", "0"]),
                lambda p: p["overlap_references"].pop(),
                lambda p: p["overlap_references"].__setitem__(1, deepcopy(p["overlap_references"][0])),
                lambda p: p["overlap_references"][0]["face"].__setitem__(0, False),
                lambda p: p["simplex_vertices"].__setitem__(1, deepcopy(p["simplex_vertices"][0])),
                lambda p: p["alpha"]["terms"][0]["exponent"].__setitem__(0, True),
                lambda p: p["beta"]["terms"].append(deepcopy(p["beta"]["terms"][0]))):
            p = h.fixture()
            mutate(p)
            with self.assertRaises(ValueError):
                h.receive_packet(p)

    def test_no_aliasing_or_promotion_and_modes_are_declared(self):
        self.assertEqual(h.MODES, ("prism", "reference"))
        p = h.fixture("reference")
        before = deepcopy(p)
        r = h.receive_packet(p)
        r["analysis"]["input"]["basepoints"][0][0] = "mutated"
        r["analysis"]["result"]["K"][0]["cover_face"][0] = 99
        self.assertEqual(p, before)
        self.assertEqual(h.fixture("reference"), before)
        self.assertEqual(r["automatic_promotions"], 0)
        self.assertFalse(r["standing_hard_gate_discharged"])

    def test_frozen_receipt_exact_replay_when_present(self):
        path = Path(__file__).resolve().parents[1]/"theory332-overlap.json"
        if path.exists():
            self.assertEqual(json.loads(path.read_text()), h.certificate())


if __name__ == "__main__":
    unittest.main()
