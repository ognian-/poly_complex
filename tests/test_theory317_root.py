import unittest
from copy import deepcopy
from fractions import Fraction as Q
import theory317_metric as m
import theory317_spectral as s
import theory317_quotient as q
import theory317_corner as c

class Theory317Root(unittest.TestCase):
    def test_metric_all_residues(self):
        for n in range(22):
            a=m.minimize(n,'joint')
            self.assertEqual(a,m.minimize(n,'x0-first'));self.assertEqual(a,m.minimize(n,'x1-first'))
    def test_metric_large_signed(self):
        for n in [-(2**100),2**100,0,-13,67]:
            a=m.receive_packet({**m.fixture(),'boundary':n});b=m.receive_packet({**m.fixture(),'boundary':n+22})
            self.assertEqual(a['correction'],b['correction'])
    def test_metric_guards(self):
        for change in [{'boundary':True},{'boundary':1.0},{'coefficient':'Q'},{'extra':0}]:
            with self.assertRaises(ValueError):m.receive_packet({**m.fixture(),**change})
    def test_metric_ties_retained(self):
        self.assertEqual(m.nearest(Q(1,2)),[0,1]);self.assertEqual(m.nearest(Q(-1,2)),[-1,0])
    def test_power_strip(self):
        a=s.receive_packet(s.fixture());self.assertEqual(a['Mellin_strip']['upper'],'1/3');self.assertTrue(a['determinant_class'])
    def test_flat_threshold(self):
        for b,yes in [('1/2',True),('1',False),('2',False)]:
            a=s.receive_packet({**s.fixture(),'family':'flat','exponent':b})
            self.assertEqual(a['determinant_class'],yes);self.assertEqual(a['positive_gap'],0)
    def test_constant_weight(self):
        a=s.receive_packet({**s.fixture(),'exponent':0});self.assertEqual(a['positive_gap'],8);self.assertTrue(a['uniform_integrated_repair'])
    def test_spectral_guards(self):
        for change in [{'exponent':'2**10'},{'exponent':-1},{'t':0},{'family':'flat','exponent':0},{'coefficient':'C'},{'t':True}]:
            with self.assertRaises(ValueError):s.receive_packet({**s.fixture(),**change})
    def test_laurent_exact(self):
        a=q.receive_packet(q.fixture());self.assertTrue(a['global_primitive_exists']);self.assertEqual(a['cover_degree'],2)
    def test_laurent_period(self):
        a=q.receive_packet({**q.fixture(),'terms':[{'exponent':[0,0],'coefficients':[1,0]}]})
        self.assertTrue(a['closed']);self.assertFalse(a['global_primitive_exists']);self.assertEqual(a['residue_target'],['1','-1/2'])
    def test_laurent_nonclosed(self):
        a=q.receive_packet({**q.fixture(),'terms':[{'exponent':[1,1],'coefficients':[1,0]}]})
        self.assertFalse(a['closed']);self.assertIsNone(a['exact_part_primitive'])
    def test_laurent_negative_exponent(self):
        a=q.receive_packet({**q.fixture(),'terms':[{'exponent':[-1,-1],'coefficients':[-1,-1]}]})
        self.assertTrue(a['global_primitive_exists'])
    def test_laurent_hard_guards(self):
        for change in [{'terms':[{'exponent':[1,0],'coefficients':[1,0]}]},{'basis':[[1,0],[0,0]]},{'coefficient':'F2'}]:
            with self.assertRaises(ValueError):q.receive_packet({**q.fixture(),**change})
    def test_corner_balance(self):
        a=c.receive_packet(c.fixture());self.assertEqual(c.rank(c.relation_rows()),3)
        self.assertFalse(a['standard_metric_preserved']);self.assertFalse(a['same_object_product_on_pM_supplied'])
    def test_corner_frame(self):
        a=c.receive_packet({**c.fixture(),'frame':[[0,-1],[1,0]]});self.assertTrue(a['standard_metric_preserved'])
        with self.assertRaises(ValueError):c.receive_packet({**c.fixture(),'frame':[[1,0],[0,0]]})
    def test_alias_isolation(self):
        p=q.fixture();a=q.receive_packet(p);a['input']['terms'][0]['coefficients'][0]=999
        self.assertEqual(p,q.fixture())
        a=s.receive_packet(s.fixture());a['positive_eigenvalues'].append((99,99))
        self.assertEqual(len(s.receive_packet(s.fixture())['positive_eigenvalues']),4)
if __name__=='__main__':unittest.main()
