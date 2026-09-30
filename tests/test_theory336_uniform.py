import unittest
from copy import deepcopy
import theory336_uniform as m

class NativeTests(unittest.TestCase):
    def test_modes(self):
        for mode in m.MODES:self.assertTrue(m.receive_packet(m.fixture(mode))['result']['both_lifts_native'])
    def test_witness(self):
        r=m.receive_packet(m.fixture('producer-interaction'))['result']
        self.assertTrue(r['nonzero_kernel_difference']);self.assertEqual(len(r['nonzero_row_witnesses']),4)
    def test_equality(self):self.assertTrue(m.receive_packet(m.fixture('one-factor-control'))['result']['one_factor_equality'])
    def test_generic_not_adjudicated_is_not_zero(self):
        r=m.receive_packet(m.fixture())['result']
        self.assertIsNone(r['nonzero_kernel_difference']);self.assertIsNone(r['one_factor_equality'])
        self.assertEqual(r['kernel_difference_status'],'not-adjudicated-in-general')
    def test_infinity(self):
        p=m.fixture();p['product_point']['prefix']=['infinity',0]
        self.assertTrue(all(not r['q'] for r in m.receive_packet(p)['result']['point_checks']))
    def test_weighted(self):
        p=m.fixture();p['factors']=[dict(weights=[2,3],offset=1,terms=[[-1,1]]),dict(weights=[1,1],offset=3,terms=[[-1,2]])]
        self.assertEqual(m.receive_packet(p)['result']['point_checks'][0]['bound'],3)
    def test_collisions_add(self):
        fs=[dict(weights=[2,1],offset=0,terms=[[-1,1]]),dict(weights=[1,1],offset=1,terms=[[-1,2]])]
        self.assertEqual(m.values(fs,[1,0],0,3)[0],[])
    def test_large_derived_index(self):
        p=m.fixture();p['product_point']['prefix']=[128,128]
        self.assertEqual(m.receive_packet(p)['result']['point_checks'][0]['q'][0]['copy_index'],256)
    def test_unknown(self):
        p=m.fixture();p['global']=True
        with self.assertRaises(ValueError):m.receive_packet(p)
    def test_bool(self):
        p=m.fixture();p['coordinates']=[True]
        with self.assertRaises(ValueError):m.receive_packet(p)
    def test_zero_weight(self):
        p=m.fixture();p['factors'][0]['weights'][0]=0
        with self.assertRaises(ValueError):m.receive_packet(p)
    def test_false_nonzero_cast(self):
        p=m.fixture('producer-interaction');p['factors'][0]['weights']=[2,1]
        with self.assertRaises(ValueError):m.receive_packet(p)
    def test_category(self):
        p=m.fixture();p['category']='solid'
        with self.assertRaises(ValueError):m.receive_packet(p)

if __name__=='__main__':unittest.main()
