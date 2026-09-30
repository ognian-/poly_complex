import unittest
from copy import deepcopy
import theory337_uniform as m

class FiltrationTests(unittest.TestCase):
    def test_modes(self):
        for mode in m.MODES:self.assertEqual(m.receive_packet(m.fixture(mode))['automatic_promotions'],0)
    def test_actual_cocycle(self):
        for ell in (2,3,5):
            p=m.fixture();p['ell']=ell
            rows=m.receive_packet(p)['result']['point_checks']
            self.assertTrue(all(r['cocycle_checked'] for r in rows))
            r=rows[1];self.assertTrue(r['tau_phi_psi']);self.assertFalse(r['tau_phi_chi'])
    def test_shift_nonzero(self):
        p=m.fixture();p['phi']=dict(slope=1,offset=1)
        r=m.receive_packet(p)['result'];self.assertTrue(r['pair_kernel_difference_nonzero'])
        self.assertEqual(len(r['nonzero_row_witnesses']),5)
    def test_same_zero(self):
        p=m.fixture();p['phi']=deepcopy(p['psi'])
        r=m.receive_packet(p)['result'];self.assertFalse(r['pair_kernel_difference_nonzero'])
        self.assertTrue(all(not x['tau_phi_psi'] for x in r['point_checks']))
    def test_affine_crossing_not_eventual_equality(self):
        p=m.fixture();p['phi']=dict(slope=2,offset=0);p['psi']=dict(slope=1,offset=2)
        r=m.receive_packet(p)['result'];self.assertTrue(r['pair_kernel_difference_nonzero'])
        self.assertFalse(next(x for x in r['point_checks'] if x['outer']==2)['tau_phi_psi'])
        self.assertTrue(r['nonzero_row_witnesses'])
    def test_constant_control(self):
        p=m.fixture('eventual-equality');p['point']='infinity'
        r=m.receive_packet(p)['result'];self.assertFalse(r['pair_kernel_difference_nonzero'])
        self.assertFalse(next(x for x in r['point_checks'] if x['outer']==5)['tau_phi_psi'])
    def test_escape_infinity(self):
        p=m.fixture();p['point']='infinity'
        self.assertTrue(all(not x['tau_phi_psi'] for x in m.receive_packet(p)['result']['point_checks']))
    def test_derived_address_not_truncated(self):
        p=m.fixture();p['phi']=dict(slope=4,offset=8);p['outer_probes']=[32]
        self.assertEqual(m.receive_packet(p)['result']['nonzero_row_witnesses'][0]['point'],136)
    def test_multi_term_scalar(self):
        p=m.fixture();p['principal_part']=[[-2,1],[-1,1]]
        r=m.receive_packet(p)['result']['point_checks'][1]['tau_phi_psi']
        self.assertEqual(r[0]['terms'],[[-2,1],[-1,1]])
    def test_scalar_x_action_commutes_with_new_cocycle(self):
        from theory333_uniform import times_x
        v=[dict(copy_index=2,terms=[[-3,1],[-1,2]])]
        fs=[dict(slope=k,offset=0) for k in (2,1,3)]
        for power in range(4):
            a=m.differences(times_x(v,power),fs,1,3)
            b=m.differences(v,fs,1,3)
            self.assertEqual(a,([times_x(x,power) for x in b[0]],
                                [times_x(x,power) for x in b[1]]))
    def test_actual_splitting_coordinate_transport(self):
        p=m.fixture('splitting-transport')
        for row in m.receive_packet(p)['result']['point_checks']:
            self.assertEqual(row['native_kernel_row'],row['rebuilt_kernel_row'])
            self.assertTrue(row['coordinate_transport_checked'])
        row=m.receive_packet(p)['result']['point_checks'][1]
        self.assertTrue(row['support_coordinate_phi']);self.assertFalse(row['support_coordinate_psi'])
    def test_noncofinal_rejection(self):
        p=m.fixture();p['phi']['slope']=0
        with self.assertRaises(ValueError):m.receive_packet(p)
    def test_unknown_and_promotion(self):
        p=m.fixture();p['promote_to_global_theorem']=True
        with self.assertRaises(ValueError):m.receive_packet(p)
    def test_bool_and_category(self):
        for key,val in [('point',True),('category','solid')]:
            p=m.fixture();p[key]=val
            with self.assertRaises(ValueError):m.receive_packet(p)
    def test_copying(self):
        p=m.fixture();before=deepcopy(p);r=m.receive_packet(p)
        self.assertEqual(p,before);r['input']['phi']['slope']=4;self.assertEqual(p,before)
    def test_exhaustive_small_affine_rows(self):
        count=0
        for k in (1,2,3):
            for l in (1,2,3):
                for b in range(3):
                    for d in range(3):
                        p=m.fixture();p['phi']=dict(slope=k,offset=b);p['psi']=dict(slope=l,offset=d)
                        r=m.receive_packet(p)['result'];self.assertEqual(r['pair_kernel_difference_nonzero'],(k,b)!=(l,d))
                        for x in r['nonzero_row_witnesses']:
                            self.assertEqual(x['point'],max(k*x['outer']+b,l*x['outer']+d))
                        count+=1
        self.assertEqual(count,81)

if __name__=='__main__':unittest.main()
