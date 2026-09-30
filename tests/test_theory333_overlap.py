"""Independent signed boundary reconstructions and literal face-domain controls."""
from copy import deepcopy
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
import unittest

import theory333_overlap as h


@lru_cache(maxsize=1)
def full_certificate():
    return h.certificate()


def monomial(n, degree, polynomial_degree=0):
    return h.Form(n, degree, {tuple(range(degree)):
        {tuple(int(j == n-1)*polynomial_degree for j in range(n)): Q(1)}})


def engine_for(packet):
    n, boxes, centers, sources, targets, probes = h.cover_data(packet)
    engine = h.FaceCoherence(centers, sources, targets, packet["mode"])
    a, b = (h.parent.old.parse_form(packet[key], n) for key in ("alpha", "beta"))
    return engine, a, b, probes


def independent_boundary(engine, face, a, b, simplex):
    target = Q(0)
    if simplex.dimension:
        for j in range(simplex.dimension+1):
            sub = simplex.restrict(tuple(i for i in range(simplex.dimension+1) if i != j))
            target += (-1)**j*engine.operation(face, a, b, sub)
    sign = -1 if len(face) % 2 else 1
    return (target-sign*engine.operation(face, h.forms.de_rham(a), b, simplex)
            -sign*(-1)**a.degree*engine.operation(face, a, h.forms.de_rham(b), simplex))


class FaceUnionConstruction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = full_certificate()

    def test_ring_actual_nerve_rank_and_empty_total_intersection(self):
        result = self.certificate["modes"]["ring-prism"]["analysis"]["result"]
        self.assertEqual(result["nerve"]["faces"], [[0], [1], [2], [3], [0, 1], [0, 3], [1, 2], [2, 3]])
        self.assertEqual(result["nerve"]["chain_dimensions"], [4, 4, 0, 0])
        self.assertEqual(result["nerve"]["boundary_ranks_d1_d2_d3"], [3, 0, 0])
        self.assertEqual(result["nerve"]["rational_betti"], [1, 1, 0, 0])
        d1 = result["nerve"]["boundaries_d1_d2_d3"][0]
        # Ordered edges 01,03,12,23 give the non-boundary oriented cycle.
        cycle = (1, -1, 1, 1)
        self.assertTrue(all(sum(a*b for a, b in zip(row, cycle)) == 0 for row in d1))
        self.assertFalse(result["total_intersection_nonempty"])
        self.assertFalse(result["global_source_reference_required"])
        self.assertTrue(any(row["cochain"] for row in result["J"]))
        self.assertEqual(result["N"]+result["Q"], [])

    def test_ring_face_union_radial_paths_stay_in_actual_union(self):
        n, boxes, _, sources, _, _ = h.cover_data(h.fixture("ring-prism"))
        for face, r in sources.items():
            for member in face:
                # An interior point far from the common overlap; its radial
                # path stays in its own convex member, not necessarily X_I.
                x = tuple((2*lo+hi)/3 for lo, hi in boxes[member])
                for t in (Q(0), Q(1, 7), Q(1, 2), Q(1)):
                    point = tuple((1-t)*a+t*b for a, b in zip(r, x))
                    self.assertTrue(h.inside(point, boxes, (member,)))
        self.assertFalse(any(h.inside((Q(0), Q(0)), boxes, (i,)) for i in range(4)))
        self.assertEqual(n, 2)

    def test_ring_old_global_source_receiver_rejects_same_cover(self):
        p = h.fixture("ring-prism")
        old = h.parent.fixture()
        old["dimension"], old["open_boxes"], old["basepoints"] = p["dimension"], p["open_boxes"], p["basepoints"]
        old["source_reference"] = ["0", "0"]
        with self.assertRaises(ValueError):
            h.parent.receive_packet(old)
        p["mode"] = "common-reference"
        with self.assertRaises(ValueError):
            h.receive_packet(p)

    def test_source_restriction_is_correct_variance_not_continuation(self):
        a = monomial(3, 1, 1)
        local = h.LocalForm((0, 1, 2), a)
        smaller = local.restrict((0, 2)).restrict((2,))
        self.assertEqual(smaller.source_face, (2,))
        self.assertIs(smaller.form, a)
        self.assertEqual(local.restrict((2,)).form, smaller.form)
        with self.assertRaises(ValueError):
            smaller.restrict((0, 2))
        with self.assertRaises(ValueError):
            local.restrict(())

    def test_Hom_restriction_boundary_and_composition_squares(self):
        e, a, b, probes = engine_for(h.fixture("facewise-prism"))
        result = self.certificate["modes"]["facewise-prism"]["analysis"]["result"]
        self.assertEqual(len(result["restriction_squares"]), 50)
        self.assertTrue(all(not r["Hom_boundary_square"] for r in result["restriction_squares"]))
        for large in ((0, 1, 2), (0, 1, 2, 3)):
            s = h.SingularSimplex.affine(probes[large][:3])
            direct = e.hom_restrict((0,), large, a, b, s)
            via = e.hom_restrict((0,), (0, 1), a, b, s)
            self.assertEqual(direct, via)
        with self.assertRaises(ValueError):
            e.hom_restrict((0, 1), (0,), a, b, s)

    def test_all_degree_pairs_native_pair_and_nonclosed_input(self):
        e, _, _, probes = engine_for(h.fixture("ring-prism"))
        for p in range(3):
            for q in range(3):
                a, b = monomial(2, p, 1), monomial(2, q, 1)
                for face in ((0,), (1,), (0, 1)):
                    residual = h.parent.rows_for(lambda s: independent_boundary(e, face, a, b, s)-(
                        h.E(a, b, s) if len(face) == 1 else e.residual(face, a, b, s)),
                        p+q-len(face)+1, probes[face])
                    self.assertEqual(residual, [], (p, q, face))

    def test_triple_quadruple_nonclosed_differentials_and_total_signs(self):
        e, a, b, probes = engine_for(h.fixture("facewise-prism"))
        result = self.certificate["modes"]["facewise-prism"]["analysis"]["result"]
        self.assertEqual(len(result["coherence_checks"]), 15)
        self.assertTrue(result["beta_nonclosed"])
        face = (0, 1, 2, 3)
        s = h.SingularSimplex.affine((probes[face][0],))
        defect = e.residual(face, a, b, s)
        self.assertNotEqual(defect, Q(0))
        self.assertNotEqual(e.operation(face, a, h.forms.de_rham(b), s), Q(0))
        self.assertEqual(independent_boundary(e, face, a, b, s), defect)
        self.assertEqual(-defect+independent_boundary(e, face, a, b, s), Q(0))
        self.assertEqual(-defect-independent_boundary(e, face, a, b, s), -2*defect)
        self.assertNotEqual(-2*defect, Q(0))
        self.assertEqual(result["total_sign"], h.SIGN)

    def test_source_projector_omission_retains_nonzero_residual(self):
        rows = self.certificate["projector_omission_hostile"]["bare_prism_Hom_residuals"]
        self.assertTrue(any(row["residual"] for row in rows))
        e, _, b, probes = engine_for(h.fixture("facewise-prism"))
        a = h.parent.old.parse_form(self.certificate["projector_omission_hostile"]["alpha"], 3)
        for row in rows:
            face = tuple(row["cover_face"])
            residual = h.parent.rows_for(lambda s: independent_boundary(e, face, a, b, s)-e.residual(face, a, b, s),
                                        0, probes[face])
            self.assertEqual(residual, [])

    def test_all_face_constant_first_inputs_killed_and_Cech_square_zero(self):
        e, _, _, probes = engine_for(h.fixture("facewise-prism"))
        a, b = monomial(3, 0), monomial(3, 3, 1)
        for face in probes:
            killed = h.parent.rows_for(lambda s: e.operation(face, a, b, s), 3-len(face), probes[face])
            self.assertEqual(killed, [], face)
        a, b = monomial(3, 2, 1), monomial(3, 1, 1)
        for face in ((0, 1, 2), (0, 1, 2, 3)):
            s = h.SingularSimplex.affine((probes[face][0],))
            second = sum((-1)**j*e.residual(face[:j]+face[j+1:], a, b, s) for j in range(len(face)))
            self.assertEqual(second, Q(0))

    def test_common_reference_alternative_retained_but_not_for_ring(self):
        result = self.certificate["modes"]["common-reference"]["analysis"]["result"]
        self.assertTrue(result["total_intersection_nonempty"])
        self.assertTrue(any(row["cochain"] for row in result["J"]))
        self.assertTrue(all(not row["cochain"] for row in result["N"]+result["Q"]))
        self.assertIn("delta(B_j-B_i)=0 literally", result["higher_zero_reason"])
        self.assertFalse(result["arbitrary_Cech_input_transfer"])

    def test_two_three_four_cover_counts_and_actual_face_probes(self):
        for count in (2, 3, 4):
            p = h.fixture("facewise-prism")
            p["open_boxes"], p["basepoints"] = p["open_boxes"][:count], p["basepoints"][:count]
            p["face_receivers"] = [r for r in p["face_receivers"] if max(r["face"]) < count]
            result = h.analyze(p)["analysis"]["result"]
            self.assertEqual(result["cover_count"], count)
            self.assertEqual(len(result["coherence_checks"]), 2**count-1)


class StrictReceivers(unittest.TestCase):
    def test_missing_face_and_incorrect_target_restriction_receiver_rejected(self):
        p = h.fixture("ring-prism")
        p["face_receivers"] = [row for row in p["face_receivers"] if row["face"] != [0, 1]]
        with self.assertRaises(ValueError):
            h.receive_packet(p)
        p = h.fixture("ring-prism")
        # This probe lies in U0 but not X01. Source restriction V01->U0
        # does not permit target evaluation outside the actual intersection.
        edge = next(row for row in p["face_receivers"] if row["face"] == [0, 1])
        edge["simplex_vertices"] = [["0", "-2"], ["1/2", "-2"], ["0", "-3/2"]]
        with self.assertRaises(ValueError):
            h.receive_packet(p)

    def test_schema_variance_domains_and_resource_hostiles(self):
        for key, value in (("dimension", True), ("dimension", 4), ("automatic_promotions", False),
                ("ordering", "reverse-AW"), ("total_sign", "K+J-N+Q"),
                ("input_kind", "arbitrary-Cech-cochain-input"), ("output", "global-Kahler-arrow"),
                ("source_reference", ["0", "0"]), ("unknown", 1)):
            p = h.fixture()
            p[key] = value
            with self.assertRaises(ValueError, msg=key):
                h.analyze(p)
        for change in (
                lambda p: p["basepoints"][0].__setitem__(1, "0"),
                lambda p: p["face_receivers"][0].__setitem__("source_point", ["0", "0"]),
                lambda p: p["face_receivers"][0].__setitem__("target_point", ["0", "0"]),
                lambda p: p["face_receivers"].pop(),
                lambda p: p["face_receivers"][1].__setitem__("face", [0]),
                lambda p: p["face_receivers"][-1].__setitem__("face", [0, 2]),
                lambda p: p["face_receivers"][0]["face"].__setitem__(0, False),
                lambda p: p["face_receivers"][0]["simplex_vertices"].__setitem__(1, ["0", "0"]),
                lambda p: p["alpha"]["terms"][0]["exponent"].__setitem__(0, True),
                lambda p: p["beta"]["terms"].append(deepcopy(p["beta"]["terms"][0]))):
            p = h.fixture()
            change(p)
            with self.assertRaises(ValueError):
                h.receive_packet(p)

    def test_no_mutation_no_float_modes_and_JSON_replay(self):
        self.assertEqual(h.MODES, ("ring-prism", "facewise-prism", "common-reference"))
        p = h.fixture()
        before = deepcopy(p)
        result = h.analyze(p)
        result["analysis"]["input"]["face_receivers"][0]["source_point"][0] = "changed"
        result["analysis"]["result"]["K"][0]["cover_face"][0] = 99
        self.assertEqual(p, before)
        self.assertEqual(h.fixture(), before)
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertFalse(result["standing_hard_gate_discharged"])
        serialized = json.dumps(full_certificate(), sort_keys=True)
        self.assertNotIn("NaN", serialized)
        path = Path(__file__).resolve().parents[1]/"theory333-overlap.json"
        if path.exists():
            self.assertEqual(json.loads(path.read_text()), full_certificate())


if __name__ == "__main__":
    unittest.main()
