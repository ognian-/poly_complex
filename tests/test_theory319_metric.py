import unittest
from theory319_metric import fixture,receive_packet,jet
from fractions import Fraction as Q
class Metric(unittest.TestCase):
    def test_old_coefficient(self):self.assertEqual(receive_packet({**fixture(),'epsilon':'1'})['sharp_quartic'],'4/7')
    def test_rank_jump(self):
        r=receive_packet({**fixture(),'epsilon':'0','point':['1','0','9/8']});self.assertEqual(r['energy'],'0');self.assertFalse(r['point_is_marked_stop']);self.assertEqual(r['repair']['rank'],1)
    def test_positive_repair(self):
        r=receive_packet(fixture());self.assertEqual(r['repair']['rank'],3);self.assertGreater(Q(r['repair']['physical_floor']),0)
    def test_no_physical_floor(self):self.assertEqual(receive_packet({**fixture(),'epsilon':'0'})['repair']['physical_floor'],'0')
    def test_jet_identity(self):
        for mu in [Q(0),Q(1,4),Q(1),Q(4)]:
            for a,b in [(Q(0),Q(0)),(Q(-1,2),Q(3)),(Q(2),Q(-1))]:
                f1,f2,f3=-a+b+1,-a-3*b-1,2*a+1
                self.assertEqual((5+2*mu)*jet(mu,a,b)-4*mu,(mu*(f1-3*f2)**2+(2*mu*f1-3*f3)**2+(2*mu*f2-f3)**2)/4)
    def test_guards(self):
        for d in [{'epsilon':True},{'epsilon':'-1'},{'radius':'1/2'},{'coefficient':'C'},{'point':['2','0','1']},{'bound_proved':True}]:
            with self.assertRaises(ValueError):receive_packet({**fixture(),**d})
if __name__=='__main__':unittest.main()
