import unittest
import sympy as s
from theory304_quotient import refine, construct, examples


class QuotientTests(unittest.TestCase):
    def test_two_distinct_families(self):
        cases = dict(examples())
        first = cases['contractible-tail-plus-cycle']
        self.assertEqual(first['reduced_middle_dimension'], 3)
        self.assertEqual(first['reduced_homology_dimension'], 2)
        second = cases['nonclosed-quotient-lift']
        self.assertEqual(second['reduced_homology_dimension'], 1)
        self.assertNotEqual(second['reduced_down'], s.zeros(1, 3))

    def test_support_mode(self):
        A = s.Matrix([[1, 1, 0, 0], [0, 0, 1, -1]])
        B = s.Matrix([[-1], [1], [0], [0]])
        r = refine(A, B, [0], [0], 'support')
        self.assertEqual(r['reduced_homology_dimension'], 1)
        self.assertEqual(r['reduced_middle_dimension'], 4)

    def test_dropping_residual_loses_cycle(self):
        A = s.Matrix([[0, 1, 0]])
        r = refine(A, s.zeros(3, 0), [0], [])
        self.assertEqual(r['reduced_homology_dimension'], 2)
        self.assertEqual(len(A[:, :1].nullspace()), 1)

    def test_not_subcomplex(self):
        with self.assertRaisesRegex(ValueError, 'subcomplex'):
            refine(s.eye(2), s.zeros(2, 0), [0], [])

    def test_not_chain(self):
        with self.assertRaisesRegex(ValueError, 'chain'):
            refine(s.eye(2), s.eye(2), [], [])

    def test_empty_quotient_kernel(self):
        r = refine(s.eye(2), s.zeros(2, 0), [], [])
        self.assertEqual(r['reduced_middle_dimension'], 0)

    def test_all_core(self):
        A = s.Matrix([[1, 2]])
        r = refine(A, s.zeros(2, 0), [0, 1], [0])
        self.assertEqual(r['reduced_middle_dimension'], 2)

    def test_torsion_not_promoted(self):
        r = refine(s.zeros(0, 1), s.Matrix([[2]]), [], [])
        self.assertEqual(r['reduced_homology_dimension'], 0)
        self.assertIn('integral torsion preservation', r['not_claimed'])

    def test_literal_guard(self):
        packet = {'dimensions': [1, 2, 0], 'down': [[1, 1]], 'up': [[], []],
                  'core': [], 'lower_core': [], 'mode': 'kernel'}
        self.assertEqual(construct(packet)['result']['reduced_homology_dimension'], 1)
        packet['down'][0][0] = 1.0
        with self.assertRaises(ValueError):
            construct(packet)

    def test_unknown_fields(self):
        with self.assertRaises(ValueError):
            construct({'atlas_record': 'some historical relation'})

    def test_json_rational_and_core_entry_guard(self):
        packet = {'dimensions': [1, 2, 0], 'down': [['1/2', '-3/4']],
                  'up': [[], []], 'core': [], 'lower_core': [], 'mode': 'kernel'}
        self.assertEqual(construct(packet)['result']['reduced_homology_dimension'], 1)
        for bad in ('sqrt(2)', '1/0', '1.0', '__import__("os")', True, 0.1):
            packet['down'][0][0] = bad
            with self.assertRaises(ValueError):
                construct(packet)
        with self.assertRaises(ValueError):
            refine(s.Matrix([[s.sqrt(2), 1]]), s.zeros(2, 0), [], [])


if __name__ == '__main__':
    unittest.main()
