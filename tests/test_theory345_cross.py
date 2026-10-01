from copy import deepcopy
import unittest
import theory345_cross as m

class Observers(unittest.TestCase):
    def test_actualfan_allboundedparameters(self):
        for a in range(-8,9):
            p=m.fixture();p['a']=a
            r=m.receive_packet(p)['analysis']['result']
            self.assertEqual(len(r['recovered_maximal_cones']),4)
    def test_independent_chart_dual_pairings(self):
        for a in (-3,0,1,2,7):
            vs=m.rays(a)
            for i in range(4):
                v,w=vs[i],vs[(i+1)%4];u,z=m.dual_basis(v,w)
                self.assertEqual((sum(x*y for x,y in zip(u,v)),sum(x*y for x,y in zip(u,w))), (1,0))
                self.assertEqual((sum(x*y for x,y in zip(z,v)),sum(x*y for x,y in zip(z,w))), (0,1))
    def test_betti_loss_not_weight_loss(self):
        a=m.receive_packet(m.fixture())['analysis']['result']
        p=m.fixture();p['a']=0;b=m.receive_packet(p)['analysis']['result']
        self.assertEqual(a['ordinary_Betti'],b['ordinary_Betti'])
        self.assertNotEqual(a['tangent_weight_monomials'],b['tangent_weight_monomials'])
    def test_duality_and_repair_not_automatic(self):
        r=m.categorical_control()
        self.assertFalse(r['self_dual'])
        obj=(('Jst',0,0),('Jts',0,0))
        self.assertEqual(m.dual_object(obj),tuple(sorted(obj)))
        self.assertFalse(r['native_sheaf_or_module_category_constructed'])
    def test_complete_and_namespaceguards(self):
        for key,v in [('fan','local orthant'),('a',True),('observer','sum weights'),('automatic_promotions',1)]:
            p=m.fixture();p[key]=v
            with self.assertRaises(ValueError):m.receive_packet(p)
        with self.assertRaises(ValueError):m.dual_basis((1,0),(0,2))

if __name__=='__main__':unittest.main()
