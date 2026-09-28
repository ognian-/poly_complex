import unittest
import sympy as s
from theory304_massey import Heisenberg, construct, lattice_scaling, receipt


class MasseyTests(unittest.TestCase):
    def test_differential_and_leibniz_exhaustive(self):
        A = Heisenberg(True)
        for i in range(16):
            u = {i: 1}
            self.assertEqual(A.differential(A.differential(u)), {})
            for j in range(16):
                v = {j: 1}
                lhs = A.differential(A.wedge(u, v))
                rhs = A.add(A.wedge(A.differential(u), v),
                            A.scale(A.wedge(u, A.differential(v)), (-1)**i.bit_count()))
                self.assertEqual(lhs, rhs)
                self.assertEqual(A.wedge(u, v), A.scale(A.wedge(v, u), (-1)**(i.bit_count()*j.bit_count())))

    def test_heisenberg_full_indeterminacy(self):
        r = receipt()['heisenberg']
        self.assertEqual(r['betti_numbers'], [1, 2, 2, 1])
        self.assertEqual(r['triple']['representative'], {'ac': '1'})
        self.assertEqual(r['triple']['indeterminacy_dimension'], 0)
        self.assertTrue(r['triple']['nontrivial'])

    def test_circle_full_indeterminacy(self):
        r = receipt()['circle_product']
        self.assertEqual(r['betti_numbers'], [1, 3, 4, 3, 1])
        self.assertEqual(r['triple']['indeterminacy_dimension'], 2)
        self.assertTrue(r['triple']['nontrivial'])

    def test_other_order_and_zero_input(self):
        A = Heisenberg()
        r = A.triple([[1, 0, 0], [0, 1, 0], [1, 0, 0]])
        self.assertEqual(r['representative'], {'ac': '-2'})
        self.assertTrue(r['nontrivial'])
        self.assertFalse(A.triple([[0, 0, 0], [1, 0, 0], [0, 1, 0]])['nontrivial'])

    def test_all_defining_system_directions(self):
        A = Heisenberg(True)
        a, b, c = {1: 1}, {2: 1}, {4: 1}
        boundaries, h2, B = A.cohomology(2)
        _, _, original = A.cohomology(1)
        directions = []
        for w in original.columnspace():
            directions.extend([A.vector(A.wedge(a, A.form(w, 1)), 2),
                               A.vector(A.wedge(A.form(w, 1), b), 2)])
        M = s.Matrix.hstack(*(boundaries + directions))
        self.assertEqual(M.rank() - len(boundaries), 2)
        self.assertEqual(M.row_join(A.vector(A.wedge(a, c), 2)).rank(), M.rank()+1)

    def test_integrable_complex_structure(self):
        A = Heisenberg(True)
        omega = {1: 1, 2: s.I}
        omega_bar = {1: 1, 2: -s.I}
        self.assertEqual(A.differential({4: 1, 8: s.I}),
                         A.scale(A.wedge(omega, omega_bar), s.I/2))

    def test_nonzero_representative_can_have_zero_in_set(self):
        A = Heisenberg(True)
        # For <a,0,b>, U=0,V=t gives the nonzero class at, while U=V=0 gives zero.
        result = A.triple([[1, 0, 0, 0], [0, 0, 0, 0], [0, 1, 0, 0]])
        self.assertTrue(result['zero_in_massey_set'])
        self.assertEqual(result['indeterminacy_dimension'], 2)
        self.assertFalse(result['nontrivial'])

    def test_scaling_group_law_and_holomorphic_guard(self):
        def mul(u, v):
            return (u[0]+v[0], u[1]+v[1], u[2]+v[2]+u[0]*v[1], u[3]+v[3])
        def scale(u, factors):
            return tuple(x*y for x, y in zip(u, factors))
        for factors in ([2, 2, 4, 4], [2, 1, 2, 2], [-1, -1, 1, 1]):
            u, v = (2, -3, 4, 1), (-1, 2, 3, -2)
            self.assertEqual(scale(mul(u, v), factors), mul(scale(u, factors), scale(v, factors)))
        self.assertEqual(lattice_scaling([2, 2, 4, 4])['covering_degree'], 64)
        self.assertTrue(lattice_scaling([2, 2, 4, 4])['holomorphic_for_fixed_J'])
        self.assertFalse(lattice_scaling([2, 2, 4, 4])['is_lattice_automorphism'])
        self.assertFalse(lattice_scaling([2, 1, 2, 2])['holomorphic_for_fixed_J'])

    def test_guard_rejections(self):
        valid = {'coefficient': 'Q', 'circle': False, 'triple': [[1, 0, 0], [1, 0, 0], [0, 1, 0]]}
        for key, value in [('coefficient', 'Z'), ('circle', 1), ('atlas_record', 'invented'),
                           ('triple', [[1.0, 0, 0], [1, 0, 0], [0, 1, 0]]),
                           ('triple', [[0, 0, 1], [1, 0, 0], [0, 1, 0]]),
                           ('scaling', [2, 2, 4, 4])]:
            with self.assertRaises(ValueError):
                construct(dict(valid, **{key: value}))
        with self.assertRaisesRegex(ValueError, 'exact'):
            Heisenberg(True).triple([[1, 0, 0, 0], [0, 0, 0, 1], [0, 1, 0, 0]])
        for factors in ([2, 2, 3, 4], [0, 1, 0, 1], [1.0, 1, 1, 1], [65, 1, 65, 1]):
            with self.assertRaises(ValueError):
                lattice_scaling(factors)


if __name__ == '__main__':
    unittest.main()
