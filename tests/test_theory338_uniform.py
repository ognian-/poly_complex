import unittest
from copy import deepcopy
import theory338_uniform as m

class Divisibility(unittest.TestCase):
    def test_modes(self):
        for mode in m.MODES:self.assertTrue(m.receive_packet(m.fixture(mode))['accepted'])
    def test_all_finite_preimages(self):
        for ell in (2,3,5):
            for n in range(1,9):
                p=m.fixture();p['ell']=ell;p['division_power']=n
                p['vector']=[dict(copy_index=j,terms=[[e,(j-e)%ell] for e in (-1,-2,-5)]) for j in (0,3,8)]
                r=m.receive_packet(p)['analysis']['result']
                self.assertEqual(r['vector'],r['multiplied_back'])
    def test_zero(self):
        p=m.fixture();p['vector']=[]
        self.assertEqual(m.receive_packet(p)['analysis']['result']['division_preimage'],[])
    def test_Rx_not_A_linear(self):
        d=[dict(copy_index=0,terms=[[-1,1]])]
        self.assertNotEqual(m.shift(m.times_x(d,1),1),m.times_x(m.shift(d,1),1))
    def test_k_linear(self):
        a=[dict(copy_index=0,terms=[[-1,1]])];b=[dict(copy_index=0,terms=[[-2,2]])]
        self.assertEqual(m.shift(m.arithmetic._add(a,b,3),2),m.arithmetic._add(m.shift(a,2),m.shift(b,2),3))
    def test_input_immutable(self):
        p=m.fixture();before=deepcopy(p);m.receive_packet(p);self.assertEqual(p,before)
    def test_realization_casts(self):
        for k in ('category','choice','topologies','parameter','coefficient'):
            p=m.fixture();p[k]='wrong'
            with self.assertRaises(ValueError):m.receive_packet(p)
    def test_not_chosen_section(self):
        r=m.receive_packet(m.fixture())['analysis']['result']
        self.assertFalse(r['chosen_infinite_A_linear_comparison_section_constructed'])
        self.assertFalse(r['Rx_is_A_linear_quotient_section'])
        self.assertTrue(r['Rx_descends_as_k_linear_quotient_operator'])
    def test_comparison_degree(self):
        r=m.receive_packet(m.fixture('comparison-complex'))['analysis']['result']
        self.assertIn('degree0 kerF',r['comparison_complex']);self.assertIn('degree1 cokerF',r['comparison_complex'])
    def test_bounded_literal(self):
        p=m.fixture();p['division_power']=0
        with self.assertRaises(ValueError):m.receive_packet(p)

if __name__=='__main__':unittest.main()
