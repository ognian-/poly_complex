import unittest
from copy import deepcopy
from itertools import product
import theory343_uniform as m

class Transport(unittest.TestCase):
    def test_modes(self):
        for mode in m.MODES:
            self.assertTrue(m.receive_packet(m.fixture(mode))['accepted'])
    def test_profiles_under_nonidentity_square(self):
        p=m.fixture();r=m.receive_packet(p)['analysis']['result']
        self.assertEqual(r['intrinsic_profiles']['kernel_lengths'],[2])
        self.assertEqual(r['section_on_image_count'],9)
        self.assertNotEqual(r['section'],r['transported_section'])
    def test_all_image_sections_and_fixed_point_obstruction(self):
        ell,B=2,2;D=[[[1,0],[0,0]]];T=[[[1,0],[0,0]],[[0,1],[1,0]]]
        sections=[]
        for k in product(range(ell),repeat=B):
            S=[[[1,0]],[list(k)]]
            self.assertEqual(m.mul(m.mul(D,S,ell,B),D,ell,B),D)
            shifted=m.mul(T,S,ell,B)
            self.assertNotEqual(shifted,S)
            self.assertEqual(m.mul(T,shifted,ell,B),S)
            sections.append(S)
        self.assertEqual(len(sections),4)
    def test_transport_composition(self):
        p=m.fixture();r=m.receive_packet(p)['analysis']['result'];ell,B=p['ell'],p['B']
        T2=m.mul(p['source_map'],p['source_map'],ell,B)
        direct=m.mul(T2,r['section'],ell,B)
        step=m.mul(p['source_map'],r['transported_section'],ell,B)
        self.assertEqual(direct,step)
    def test_truncation_stops_false_lift(self):
        r=m.receive_packet(m.fixture('truncation-separator'))['analysis']['result']
        self.assertFalse(r['chosen_section_exists'])
        self.assertTrue(r['reduction']['section_exists'])
        self.assertEqual(r['reduction']['intrinsic_profiles']['image_lengths'],[])
    def test_all_two_by_two_F2_x2_presentations_conjugate(self):
        T=[[[1,0],[0,1]],[[0,0],[1,0]]];ell,B=2,2
        polys=list(map(list,product(range(2),repeat=2)))
        for entries in product(polys,repeat=4):
            D=[list(entries[:2]),list(entries[2:])]
            Dp=m.mul(D,T,ell,B)
            f,g=m.fingerprint(D,ell,B),m.fingerprint(Dp,ell,B)
            for key in ('kernel_lengths','image_lengths','cokernel_lengths'):
                self.assertEqual(f[key],g[key])
    def test_wrong_square(self):
        p=m.fixture();p['D_target'][0][1][0]=1
        with self.assertRaisesRegex(ValueError,'commuting'):m.receive_packet(p)
    def test_wrong_inverse(self):
        p=m.fixture();p['source_inverse']=p['source_map']
        with self.assertRaisesRegex(ValueError,'inverse'):m.receive_packet(p)
    def test_wrong_action_not_just_field_rank(self):
        p=m.fixture();p['source_map'][1][0][1]=2
        with self.assertRaises(ValueError):m.receive_packet(p)
    def test_torsor_wrong_direction(self):
        p=m.fixture('section-torsor');p['kernel_direction'][0][0][0]=1
        with self.assertRaisesRegex(ValueError,'kernel'):m.receive_packet(p)
    def test_hard_guards(self):
        for key,value in [('ell',True),('B',2.0),('truncation',False),('automatic_promotions',1),('coefficient','Q')]:
            p=m.fixture();p[key]=value
            with self.assertRaises(ValueError):m.receive_packet(p)
    def test_detachment(self):
        p=m.fixture();q=deepcopy(p);r=m.receive_packet(p);r['analysis']['input']['D'][0][0][0]=2
        self.assertEqual(p,q)
    def test_zero_image_torsor_one_section(self):
        p=m.fixture();p['D']=p['D_target']=m.zero(1,2,2)
        r=m.receive_packet(p)['analysis']['result']
        self.assertEqual(r['section_on_image_count'],1)
    def test_square_zero_lift_all_small_products(self):
        ell,B=2,2
        polys=list(map(list,product(range(ell),repeat=B)))
        elems=[list(v) for v in product(polys,repeat=3)]
        D=[[[1,0],[0,0]]]; T=[[[1,0],[0,0]],[[0,1],[1,0]]]
        for a,b in product(elems,repeat=2):
            ab=m.square_zero_product(a,b,ell,B)
            for A in (D,T):
                self.assertEqual(m.square_zero_map(A,ab,ell,B),
                    m.square_zero_product(m.square_zero_map(A,a,ell,B),
                        m.square_zero_map(A,b,ell,B),ell,B))
        r=m.receive_packet(m.fixture('square-zero-lift'))['analysis']['result']
        self.assertEqual(r['pointed_square_zero']['section_target'],
            'R_B plus im(D);not all R_B plus R_B^m')
        self.assertFalse(r['pointed_square_zero']['historical_record_to_port_binding'])
    def test_square_zero_pointed_map_not_ambient_section(self):
        ell,B=2,2
        D=[[[1,0]],[[0,0]]]; S=[[[1,0],[0,0]]]
        target=[[0,0],[0,0],[1,0]]
        self.assertNotEqual(m.square_zero_map(D,m.square_zero_map(S,target,ell,B),ell,B),target)
        with self.assertRaises(ValueError):m.square_zero_map(D,[[1,0]],ell,B)

if __name__=='__main__':unittest.main()
