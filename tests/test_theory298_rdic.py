import unittest
import sympy as s
from theory298_rdic import compose,chain,moment,examples,right_quaternions

class CompatibleRDIC(unittest.TestCase):
    def test_nested_projection_and_additive_loss(self):
        r=compose([[1,0,0],[0,1,0]],[[s.Rational(3,5),s.Rational(4,5)]])
        self.assertEqual(r['ordinary_kernel_dimensions'],[1,1,2])
        self.assertEqual(r['lost_first']*r['lost_second_pullback'],s.zeros(3))
    def test_noncoisometry_rejected(self):
        with self.assertRaises(ValueError):compose([[2,0]],[[1]])
    def test_middle_type_rejected(self):
        with self.assertRaises(ValueError):compose([[1,0]],s.eye(2))
    def test_hidden_homology(self):
        r=examples()['masked_chain_hostile']
        self.assertEqual(r['final_curvature'],s.zeros(1))
        self.assertNotEqual(r['source_betti'],r['final_betti'])
    def test_source_chain_required(self):
        with self.assertRaises(ValueError):chain([[1,1]],[[1],[1]],[[1]],[[1,0]],[[1]],[[1]],[[1]],[[1]])
    def test_noncentral_positive_receiver(self):
        r=examples()['noncentral_full_moment_example']
        self.assertEqual(r['moment_before'],r['moment_after'])
        self.assertEqual(r['relative_gauge_complex_commutant_dimension'],4)
    def test_relative_receiver_not_full_gauge(self):
        r=examples()['relative_only_moment']
        self.assertFalse(r['full_moment_preserved'])
        self.assertEqual(r['relative_moment_residual'],s.zeros(2))
        self.assertGreater(r['commutator_energy'],0)
    def test_nonisometry_rejected(self):
        with self.assertRaises(ValueError):moment(s.eye(2),[2*s.eye(2)])
    def test_nonunital_isometry_still_relative(self):
        c1=s.Matrix([[1,0],[0,0]]);c2=s.Matrix([[0,1],[0,0]])
        r=moment(s.diag(1,2),[c1,c2])
        self.assertFalse(r['bistochastic'])
        self.assertEqual(r['relative_moment_residual'],s.zeros(2))
    def test_right_opposite_hamilton(self):
        i,j,k=right_quaternions()
        self.assertEqual(i*i,-s.eye(4));self.assertEqual(i*j,-k)

if __name__=='__main__':unittest.main()
