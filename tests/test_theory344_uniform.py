import unittest
from copy import deepcopy
from itertools import product
import theory344_uniform as m


class Noninvertible(unittest.TestCase):
    def test_modes_and_choices(self):
        counts = [9, 0, 9, 9]
        for mode, count in zip(m.MODES, counts):
            r = m.receive_packet(m.fixture(mode))['analysis']['result']
            self.assertEqual(r['finite_section_choices']['solution_count'], count)
            self.assertFalse(r['native_inverse_assumed'])

    def test_each_loop_one_but_parallel_none(self):
        p = m.fixture('parallel-choice')
        for e in p['arrows']:
            q = deepcopy(p); q['arrows'] = [e]
            self.assertEqual(m.receive_packet(q)['analysis']['result']['finite_section_choices']['solution_count'], 1)
        r = m.receive_packet(p)['analysis']['result']['finite_section_choices']
        w = r['obstruction_witness']
        self.assertIsNotNone(w)
        self.assertFalse(r['simultaneous_sections_exist'])

    def test_all_scalar_zero_and_invertible_profiles(self):
        for ell in (2, 3):
            for d, dp in product(range(ell), repeat=2):
                s, t = m.intrinsic([[[d]]], ell, 1), m.intrinsic([[[dp]]], ell, 1)
                r = m.induced(s, t, [[[0]]], [[[0]]], ell, 1)
                self.assertTrue(r['ordinary_coefficient_actions_verified'])

    def test_rectangular_zero_module_maps(self):
        s = m.intrinsic([[[0]]], 2, 1)
        t = m.intrinsic([[[1], [0]], [[0], [1]]], 2, 1)
        self.assertTrue(m.induced(s, t, [[[0]], [[0]]], [[[0]], [[0]]], 2, 1)['ordinary_coefficient_actions_verified'])

    def test_zero_image_has_one_section(self):
        p = m.fixture(); p['objects'] = [dict(id='z', D=[[[0, 0], [0, 0]]])]; p['arrows'] = []
        r = m.receive_packet(p)['analysis']['result']['finite_section_choices']
        self.assertEqual(r['solution_count'], 1)

    def test_nonsplit_image_stays_obstruction(self):
        p = m.fixture(); p['objects'] = [dict(id='x', D=[[[0, 1]]])]; p['arrows'] = []
        self.assertEqual(m.receive_packet(p)['analysis']['result']['finite_section_choices']['status'], 'unsplit-image-obstruction')

    def test_composition_defect_cocycle(self):
        p = m.fixture('finite-tower'); ell, B = p['ell'], p['B']
        obs = {v['id']: m.intrinsic(v['D'], ell, B) for v in p['objects']}
        a, b = p['arrows']; T, P = a['source_map'], a['target_map']; U, Q = b['source_map'], b['target_map']
        da = m.induced(obs['v0'], obs['v1'], T, P, ell, B)['canonical_section_defect']
        db = m.induced(obs['v1'], obs['v2'], U, Q, ell, B)['canonical_section_defect']
        dc = m.induced(obs['v0'], obs['v2'], m.multiply(U,T,ell,B), m.multiply(Q,P,ell,B), ell,B)['canonical_section_defect']
        rhs = m.prior.add(m.multiply(U, da, ell, B), m.multiply(db, T, ell, B), ell)
        self.assertEqual(dc, rhs)

    def test_noninvertible_pointed_products(self):
        polys = list(map(list, product(range(2), repeat=2)))
        T = [[[1,0], [0,0]], [[0,1], [0,0]]]
        elems = list(map(list, product(polys, repeat=3)))
        for a,b in product(elems, repeat=2):
            self.assertEqual(m.prior.square_zero_map(T, m.prior.square_zero_product(a,b,2,2),2,2),
                             m.prior.square_zero_product(m.prior.square_zero_map(T,a,2,2), m.prior.square_zero_map(T,b,2,2),2,2))

    def test_changed_square_rejected(self):
        p = m.fixture(); p['arrows'][0]['source_map'][0][0][0] = 2
        with self.assertRaisesRegex(ValueError, 'commuting square'): m.receive_packet(p)

    def test_guards_and_occurrences(self):
        for key,value in [('ell',True), ('B',2.0), ('coefficient','Q'), ('realization','solid'), ('automatic_promotions',1)]:
            p=m.fixture();p[key]=value
            with self.assertRaises(ValueError):m.receive_packet(p)
        p=m.fixture('parallel-choice');p['arrows'][1]['id']=p['arrows'][0]['id']
        with self.assertRaises(ValueError):m.receive_packet(p)

    def test_literal_detachment(self):
        p=m.fixture(); old=deepcopy(p);r=m.receive_packet(p);r['analysis']['input']['B']=1
        self.assertEqual(p,old)


if __name__=='__main__':unittest.main()
