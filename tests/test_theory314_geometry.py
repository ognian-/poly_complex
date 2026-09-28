from fractions import Fraction as Q
import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apoly'))
from theory313_geometry import boundary, sphere
from theory314_geometry import (CORNER, ZERO, INFINITY, admissibility, ball,
    cap, certificate, edge_square_in_star, faces, minimum_vertex_push,
    ordinary, receive_cap_packet, subdivide, total, transported_thom)


class Geometry314Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = certificate()

    def test_literal_nonproduct_support(self):
        self.assertTrue(edge_square_in_star(Q(3, 5), Q(3, 10)))
        self.assertTrue(edge_square_in_star(Q(3, 10), Q(3, 5)))
        self.assertFalse(edge_square_in_star(Q(3, 5), Q(3, 5)))

    def test_subdivision_is_oriented_chain_map(self):
        # Generic 2-simplex: the reverse-order sign is essential here.
        simplex = {((0, 0), (1, 0), (4, 0)): 1}
        self.assertEqual(boundary(subdivide(simplex)), subdivide(boundary(simplex)))
        self.assertEqual(minimum_vertex_push(subdivide(simplex)), simplex)
        self.assertEqual(minimum_vertex_push(subdivide(boundary(simplex))), boundary(simplex))

    def test_ball_is_admissible_with_nonzero_boundary(self):
        B = ball()
        self.assertEqual(len(B), 2304)
        self.assertTrue(boundary(B))
        self.assertFalse(boundary(boundary(B)))
        self.assertTrue(all(r['passes'] for r in admissibility(B, 4)))
        self.assertTrue(all(r['passes'] for r in admissibility(boundary(B), 3)))
        self.assertTrue(self.receipt['deleted_support_disjoint'])

    def test_both_mixed_face_boundary_terms_are_nonzero(self):
        B = ball()
        for factor in (0, 1):
            face = cap(B, factor, ZERO)
            self.assertTrue(boundary(face))
            self.assertEqual(boundary(face), cap(boundary(B), factor, ZERO))
            self.assertFalse(cap(B, factor, INFINITY))
        state = {((0, 1), ()): B}
        self.assertTrue(faces(ordinary(state)))
        self.assertEqual(faces(ordinary(state)), ordinary(faces(state)))
        self.assertFalse(total(total(state)))
        self.assertTrue(total(total(state, False), False))

    def test_integral_corner_and_scope(self):
        B = ball()
        expected = {((CORNER,),): 1}
        self.assertEqual(cap(cap(B, 0, ZERO), 1, ZERO), expected)
        self.assertEqual(cap(cap(B, 1, ZERO), 0, ZERO), expected)
        self.assertFalse(self.receipt['arbitrary_simplicial_caps_commute'])
        self.assertFalse(self.receipt['native_chow_return'])
        self.assertTrue(any(not row['passes'] for row in
                            self.receipt['hostile_single_simplex']['boundary_admissibility']))

    def test_thom_receiver_guards(self):
        for factor in (True, 0.0, -1, 2):
            with self.assertRaises(ValueError):
                transported_thom((), factor, ZERO)
        for pole in (True, 4.0, 3, 6):
            with self.assertRaises(ValueError):
                transported_thom((), 0, pole)

    def test_tables_are_integral_and_immutable_cache(self):
        self.assertGreater(self.receipt['cap_boundary_checks'], 10000)
        self.assertTrue(self.receipt['transported_cocycle_tables'])
        for entry in self.receipt['chain'] + self.receipt['boundary']:
            self.assertIs(type(entry[1]), int)
        B = ball()
        B.clear()
        self.assertEqual(len(ball()), 2304)

    def test_actual_derived_precursor_and_nested_alias_rejection(self):
        from theory312_geometric_work2 import witness
        from theory313_services import thom
        raw = {'status': 'constructed', **witness(-2, 3, 5, -7),
               'output_kind': 'literal algebraic graph-square recipe',
               'automatic_promotions': 0}
        precursor = thom(raw)
        result = receive_cap_packet(precursor, include_tables=False)
        self.assertEqual(result['parameters'], [-2, 3, 5, -7])
        self.assertEqual(result['output_sort'], 'NativeNonProductAdmissibleThomBall')
        self.assertEqual(result['precursor_sort'], 'NativeThomCapGraphSquare')
        for alias in (True, 1.0):
            forged = copy.deepcopy(precursor)
            forged['corners'][0]['multiplicity'] = alias
            with self.assertRaises(ValueError):
                receive_cap_packet(forged)
        forged = copy.deepcopy(precursor)
        forged['unreviewed'] = 'Chow return'
        with self.assertRaises(ValueError):
            receive_cap_packet(forged)
        with self.assertRaises(ValueError):
            receive_cap_packet(raw)
        with self.assertRaises(ValueError):
            receive_cap_packet({**precursor, 'parameters': [True, 3, 5, -7]})
        with self.assertRaises(ValueError):
            receive_cap_packet({**precursor, 'parameters': tuple(precursor['parameters'])})

    def test_frozen_receipt_matches_native_construction(self):
        path = Path(__file__).resolve().parents[1] / 'theory314-geometry.json'
        frozen = json.loads(path.read_text())
        self.assertEqual(json.dumps(frozen, sort_keys=True),
                         json.dumps(self.receipt, sort_keys=True))


if __name__ == '__main__':
    unittest.main()
