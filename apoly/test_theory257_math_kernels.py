from fractions import Fraction as F
import unittest
from theory257_math_kernels import quotient_table, cyclic_lift, fibre_kernel, p1_sdr, hall_slacks


class KernelTests(unittest.TestCase):
    def test_lax_not_strict(self):
        q=[min(i,(-i)%7) for i in range(7)]
        r=quotient_table(q,[[(i+j)%7 for j in range(7)] for i in range(7)])
        self.assertEqual(set(r['outputs'][1,1]),{0,2})
        self.assertFalse(r['descends'])

    def test_congruence_descends(self):
        r=quotient_table([i%2 for i in range(6)],[[(i+j)%6 for j in range(6)] for i in range(6)])
        self.assertTrue(r['descends'])

    def test_bad_operation_rejected(self):
        with self.assertRaises(ValueError): quotient_table([0,0],[[0,2],[1,0]])

    def test_affine_is_not_homogeneous(self):
        r=cyclic_lift(6,2,1)
        self.assertEqual(r['lifts'],[])
        self.assertEqual(r['kernel'],[0,3])
        self.assertEqual(cyclic_lift(6,2,2)['lifts'],[1,4])

    def test_fibre_kernel(self):
        r=fibre_kernel([0,0,1,1,1]); self.assertEqual(r['rank'],3)

    def test_sdr(self):
        self.assertEqual(p1_sdr()['chain_homology_ranks'],[1,0,1])

    def test_positivity_obstruction(self):
        r=hall_slacks([F(2,3),F(1,3)],[F(1,3),F(2,3)],[(0,0),(1,0),(1,1)])
        self.assertIn('-1/3',[x['slack'] for x in r])
        with self.assertRaises(ValueError): hall_slacks([F(-1)],[F(-1)],[(0,0)])


if __name__ == '__main__': unittest.main()
