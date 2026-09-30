from copy import deepcopy
import unittest
import theory339_uniform as u

class NativeShears(unittest.TestCase):
    def test_default_actual_restriction(self):
        r=u.receive_packet(u.fixture())['analysis']['result']
        self.assertEqual(r['section_change_on_named_embedded_D'],[dict(copy_index=0,terms=[[-2,1],[-1,1]])])
        self.assertEqual(r['shear_image'],[dict(copy_index=0,terms=[[-2,1],[-1,2]])])
        self.assertEqual(r['composed_shear'],r['sum_shear'])
        self.assertFalse(r['chosen_global_p_or_section_executed'])
    def test_x_kills_selected_socle_but_not_all_shears(self):
        p=u.fixture();p.update(shear_a=[[1,1]],v=[dict(copy_index=0,terms=[[-1,1]])])
        self.assertFalse(u.receive_packet(p)['analysis']['result']['selected_vector_moves'])
        p['v']=[dict(copy_index=0,terms=[[-2,1]])]
        self.assertTrue(u.receive_packet(p)['analysis']['result']['selected_vector_moves'])
    def test_many_copywise_polynomial_restrictions(self):
        for ell in (2,3,5):
            for j in (0,3,31):
                for e in (-1,-3,-8):
                    p=u.fixture();p.update(ell=ell,shear_a=[[0,1],[2,ell-1]],shear_b=[[1,1]],
                      k=[dict(copy_index=j,terms=[[-1,1]])],v=[dict(copy_index=j,terms=[[e,ell-1]])])
                    r=u.receive_packet(p)['analysis']['result']
                    expected=[]
                    terms={e:ell-1}
                    if e+2<0:terms[e+2]=1
                    expected=[dict(copy_index=j,terms=[[n,c] for n,c in sorted(terms.items()) if c])]
                    self.assertEqual(r['section_change_on_named_embedded_D'],expected)
                    self.assertEqual(r['inverse_recovers'],[p['k'],p['v']])
    def test_composition_all_small_scalars(self):
        for a in range(3):
            for b in range(3):
                p=u.fixture();p.update(shear_a=[[0,a]],shear_b=[[0,b]])
                r=u.receive_packet(p)['analysis']['result']
                self.assertEqual(r['composed_shear'],r['sum_shear'])
    def test_all_modes_keep_choice_and_infinite_guards(self):
        for m in u.MODES:
            r=u.receive_packet(u.fixture(m))['analysis']['result']
            self.assertFalse(r['finite_checks_prove_infinite_class_nonzero'])
            self.assertFalse(r['arbitrary_compact_onto_continuous_solid_or_unbounded_claim'])
            self.assertFalse(r['compact_global_support_classification_reused_for_noncompact'])
    def test_casts_and_extra_fields_rejected(self):
        for field,value in [('category','solid'),('choice','canonical'),('topology','finite-support'),
          ('canonical_scope','no continuous section'),('promote_to_global_theorem',True),('ell',True)]:
            p=u.fixture();p[field]=value
            with self.assertRaises(ValueError):u.receive_packet(p)
    def test_malformed_polynomials_and_probes(self):
        for field,value in [('shear_a',[[0,1],[0,2]]),('shear_a',[[-1,1]]),
          ('shear_a',[[0,True]]),('probe_points',[1,1]),('probe_points',[True]),
          ('v',[dict(copy_index=0,terms=[[0,1]])])]:
            p=u.fixture();p[field]=value
            with self.assertRaises(ValueError):u.receive_packet(p)
    def test_aliases_and_no_mutation(self):
        p=u.fixture();before=deepcopy(p);out=u.receive_packet(p)
        out['analysis']['input']['v'][0]['terms'][0][1]=0
        self.assertEqual(p,before);self.assertIs(u.execute,u.receive_packet);self.assertIs(u.analyze,u.receive_packet)
        self.assertEqual(u.certificate()['automatic_promotions'],0)
    def test_finite_D2_A_linearity_filter_is_not_all_field_linear_maps(self):
        from itertools import product
        for ell in (2,3,5):
            commuting=[]
            for a,b,c,d in product(range(ell),repeat=4):
                if (0,a,0,c)==(c,d,0,0):commuting.append((a,b,c,d))
            self.assertEqual(len(commuting),ell**2)
            self.assertEqual(set(commuting),{(a,b,0,a) for a,b in product(range(ell),repeat=2)})
    def test_selected_D2_shear_matrix_and_typed_cardinality(self):
        r=u.receive_packet(u.fixture())['analysis']['result']
        self.assertEqual(r['selected_D2_shear_matrix'],[[1,0,1,1],[0,1,0,1],[0,0,1,0],[0,0,0,1]])
        self.assertEqual((r['D2_A_linear_Hom_cardinality'],r['D2_k_linear_Hom_cardinality']),(9,81))

if __name__=='__main__':unittest.main()
