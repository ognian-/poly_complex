import unittest
from fractions import Fraction as F
from copy import deepcopy
import theory343_pole as m

class JointWall(unittest.TestCase):
    def test_modes(self):
        for mode in m.MODES:self.assertTrue(m.receive_packet(m.fixture(mode))['accepted'])
    def test_uniform_scaled_crossover(self):
        for t in (F(1,100),F(1,10000)):
            for b,q in ((F(2),F(3)),(F(1,3),F(7,5))):
                for e2 in (F(0),t/10,t,10*t,F(4)):
                    self.assertEqual(t**4*m.leading_model(t,e2,b,q),b/(1+b*e2/(q*t)))
                    self.assertGreaterEqual((b*e2+q*t)**2,4*b*q*e2*t)
    def test_same_measure_distinct_fixed_threshold(self):
        p=m.fixture();a=m.receive_packet(p)['analysis']['result'];p['epsilon']=['0','0'];b=m.receive_packet(p)['analysis']['result']
        self.assertEqual(a['determinant_scale'],b['determinant_scale']);self.assertEqual((a['fixed_epsilon_threshold'],b['fixed_epsilon_threshold']),(3,4))
    def test_fractional_diagonal_orders(self):
        self.assertEqual([m.phase(r)['diagonal_heat_exponent'] for r in (F(0),F(1,4),F(1,2),F(2))],['3','7/2','4','4'])
    def test_moments_recurrence(self):
        for z in (F(1,3),F(1),F(5)):
            for k in range(4,12):
                a,b=m.moment_polynomial(k,z),m.moment_polynomial(k+1,z)
                self.assertEqual(F(b['rational_part']),F(1,k-3)-z*F(a['rational_part']))
                self.assertEqual(F(b['log_coefficient']),-z*F(a['log_coefficient']))
    def test_endpoint_divergence_not_continuation(self):
        p=m.fixture('Mellin-kernel');p['epsilon']=['0','0'];p['model_moment']=4
        self.assertEqual(m.receive_packet(p)['analysis']['result']['model_moment']['status'],'divergent-at-z-zero-k4')
    def test_exact_nonuniform_fixed_formula_separator(self):
        t=F(1,10000);e2=t;exact=m.leading_model(t,e2,F(2),F(3));wrong=F(3)/e2*t**-3
        self.assertEqual(exact/wrong,F(2,5))
    def test_complex_epsilon(self):
        p=m.fixture();p['epsilon']=['0','1/5'];r=m.receive_packet(p)['analysis']['result']
        self.assertEqual(r['model']['crossover_u'],'8/3')
    def test_hard_guards(self):
        for key,v in [('model_b0','0'),('model_time','2'),('scaling_order','-1'),('model_moment',True),('epsilon',[True,'0']),('boundary','both'),('automatic_promotions',1)]:
            p=m.fixture();p[key]=v
            with self.assertRaises(ValueError):m.receive_packet(p)
    def test_no_symbolic_model_promotion(self):
        p=m.fixture();p['actual_full_Schur_is_Fox_H']=True
        with self.assertRaises(ValueError):m.receive_packet(p)
    def test_detachment(self):
        p=m.fixture();old=deepcopy(p);r=m.receive_packet(p);r['analysis']['input']['epsilon'][0]='0';self.assertEqual(p,old)

if __name__=='__main__':unittest.main()
