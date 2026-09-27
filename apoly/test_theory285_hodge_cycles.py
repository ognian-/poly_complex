import unittest
from fractions import Fraction
from theory285_hodge import determinant, in_lattice, resolution_fan
from theory285_cycles import face_equations


class Theory285HodgeCyclesTests(unittest.TestCase):
    def test_lattice_and_smooth_fan(self):
        rays, cones, stages, stars = resolution_fan()
        self.assertEqual(len(cones), 10)
        self.assertEqual([max(s['cone_indices_in_N']) for s in stages], [3, 2, 1])
        self.assertEqual([stars[v]['toric_picard_rank'] for v in ('v1', 'v2', 'v3')], [1, 2, 2])
        self.assertTrue(all(4 * abs(determinant([rays[r] for r in c])) == 1 for c in cones))

    def test_wrong_lattice_hostile(self):
        self.assertFalse(in_lattice((Fraction(1, 4),)*4))
        self.assertTrue(in_lattice((Fraction(3, 4),)+(Fraction(1, 4),)*3))

    def test_native_projective_faces(self):
        equation, faces, doubles = face_equations()
        self.assertEqual(len(faces), 4)
        self.assertEqual(len(doubles), 4)
        self.assertTrue(all(value != '0' for value in doubles.values()))


if __name__ == '__main__':
    unittest.main()
