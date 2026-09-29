import unittest
from fractions import Fraction as Q
from theory322_specialization import fixture, receive_packet, matrix_power

class SpecializationTest(unittest.TestCase):
    def test_regular_basis_independently(self):
        for r in range(2,9):
            for k in range(1,r+1):
                p={**fixture(),'rank':r,'power':k,'parameter':'2/3'}
                a=receive_packet(p)
                # Polynomial quotient reduction, not repeated matrix multiplication.
                expected=[[str(Q(2,3)**((j+k)//r)) if i==(j+k)%r else '0'
                           for j in range(r)] for i in range(r)]
                self.assertEqual(a['power_matrix'],expected)
    def test_kernel_jump(self):
        a=receive_packet({**fixture(),'parameter':'0'})
        b=receive_packet(fixture())
        self.assertEqual(a['fibre_kernel_trace'],'1/3')
        self.assertEqual(b['fibre_kernel_trace'],'0')
        self.assertEqual(a['diffuse_kernel_trace'],'0')
    def test_moments(self):
        a=receive_packet(fixture())
        self.assertEqual(a['diffuse_moments_0_through_4'],
                         [str(Q(1)+Q(1,3)*Q(1,2)**(2*j)/Q(2*j+1)) for j in range(5)])
    def test_trace_mass(self):
        for r in range(2,9):
            for k in range(1,r+1):
                a=receive_packet({**fixture(),'rank':r,'power':k})
                self.assertEqual(sum(Q(x[1]) for x in a['fibre_spectral_measure']),Q(r,3))
    def test_closure_jump(self):
        self.assertEqual(receive_packet(fixture())['generated_star_algebra_dimension'],16)
        self.assertEqual(receive_packet({**fixture(),'parameter':'1'})['generated_star_algebra_dimension'],4)
    def test_metric_and_determinant(self):
        a=receive_packet(fixture())
        self.assertEqual(a['evaluation_metric_condition_exponent'],'3/2')
        self.assertFalse(a['evaluation_metric_extends_positively_at_zero'])
        self.assertEqual(a['laplacian_logdet_coefficients'],['2/3','-2/3'])
    def test_evaluation_metric_similarity(self):
        for r in range(2,8):
            q=Q(1,2); t=q**r
            a=receive_packet({**fixture(),'rank':r,'parameter':str(t)})
            c=[[Q(x) for x in row] for row in a['companion']]
            transformed=[[q**i*c[i][j]/q**j for j in range(r)] for i in range(r)]
            self.assertEqual(transformed,[[q if i==(j+1)%r else Q(0)
                                           for j in range(r)] for i in range(r)])
    def test_hard_guards(self):
        for delta in ({'rank':True},{'power':0},{'epsilon':'0'},{'trace_weight':'-1'},
                      {'metric':'root-evaluation'},{'parameter_measure':'dt'},
                      {'retain_multiplicity':1},{'trace':'normalized'},{'extra':1}):
            with self.assertRaises(ValueError):receive_packet({**fixture(),**delta})
    def test_no_input_mutation(self):
        p=fixture(); receive_packet(p);self.assertEqual(p,fixture())

if __name__=='__main__':unittest.main()
