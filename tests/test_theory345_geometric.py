import hashlib
import json
from copy import deepcopy
from fractions import Fraction
from itertools import product
from pathlib import Path
import unittest

import theory345_geometric as m


class NamedGeometric(unittest.TestCase):
    def result(self,packet):
        return m.receive_packet(packet)['analysis']['result']

    def test_all_modes_json_literals_detached(self):
        for mode in m.MODES:
            p=m.fixture(mode); original=deepcopy(p)
            r=m.receive_packet(p)
            json.dumps(r,sort_keys=True)
            m.literal(r)
            self.assertEqual(r['automatic_promotions'],0)
            r['analysis']['input']['source_pins']['cox']['arxiv']='changed'
            self.assertEqual(p,original)
        self.assertEqual(len(m.certificate()['literal_fixtures']),5)

    def test_conic_characteristic_branch_and_same_normal(self):
        for p in (0,2,3,5,101):
            q=m.fixture(); q['characteristic']=p
            r=self.result(q)
            self.assertEqual(r['E_line_degrees'],[0,2] if p==2 else [1,1])
            self.assertEqual(r['normal_bundle'],'O_P1(4)')
            self.assertTrue(r['unramified_everywhere'])
            self.assertFalse(r['formal_verification'])
        q=m.fixture();q['characteristic']=2
        r=self.result(q)
        self.assertEqual(r['normal_surjection'],[[0,0,1],[0,0,0],[1,0,0]])
        self.assertEqual(r['inverse_image_chart_differentials'],[['1','0'],['0','1']])

    def test_actual_projective_image_change(self):
        for p in (0,2,3,5):
            q=m.fixture();q['characteristic']=p
            q['image_transform']=[[1,1,0],[0,1,1],[0,0,1]]
            r=self.result(q)
            self.assertEqual(r['normal_line_degree'],4)
            self.assertNotEqual(r['map_polynomials'],m.conic_constructor(p)['map_polynomials'])
        q=m.fixture();q['image_transform']=[['1/2',0,0],[0,1,0],[0,0,1]]
        self.assertEqual(self.result(q)['image_transform_inverse'][0][0],'2')

    def test_all_GL3_F2_conic_presentations(self):
        accepted=0
        for entries in product(range(2),repeat=9):
            G=[list(entries[3*i:3*i+3]) for i in range(3)]
            try:
                r=m.conic_constructor(2,G)
            except ValueError:
                continue
            accepted+=1
            self.assertEqual(r['normal_line_degree'],4)
            # Supplemental finite checks, not the global unramified proof.
            for s,t in ((1,0),(0,1),(1,1)):
                A=[]
                for row in r['psi']:
                    A.append([sum(c*s**(len(a)-1-i)*t**i for i,c in enumerate(a))%2
                              for a in row])
                self.assertEqual(m.matrix_rank(A,2),2)
        self.assertEqual(accepted,168)

    def test_singular_transform_not_geometric_map_admission(self):
        q=m.fixture();q['image_transform']=[[1,0,0],[0,0,0],[0,0,1]]
        with self.assertRaisesRegex(ValueError,'invertible'): self.result(q)
        q=m.fixture();q['characteristic']=2;q['image_transform']=[[2,0,0],[0,1,0],[0,0,1]]
        with self.assertRaisesRegex(ValueError,'invertible'): self.result(q)

    def test_frobenius_differential_zero_not_normal_bundle(self):
        for p in (2,3,5):
            q=m.fixture();q['characteristic']=p;q['map_kind']='frobenius-veronese'
            with self.assertRaisesRegex(ValueError,'Frobenius differential is zero'): self.result(q)
        q=m.fixture();q['map_kind']='generic-toric-curve'
        with self.assertRaises(ValueError):self.result(q)

    def test_actual_determinantal_jump_and_empty_scheme(self):
        r=self.result(m.fixture('rank-minors'))
        self.assertEqual(r['maximal_minors'],[['0','1']])
        self.assertEqual(r['determinantal_ideal_generator'],['0','1'])
        self.assertEqual(r['fibre_rank'],1)
        self.assertEqual(r['actual_pure_codimension'],1)
        self.assertTrue(r['expected_codimension_hypothesis_holds'])
        self.assertFalse(r['fundamental_cycle_automatically_identified'])
        self.assertIsNone(r['normal_bundle_cohomology_binding'])
        q=m.fixture('rank-minors');q['matrix']=[[[1],[0]],[[0],[1]]]
        r=self.result(q)
        self.assertFalse(r['geometric_jump_nonempty'])
        self.assertEqual(r['determinantal_ideal_generator'],['1'])
        self.assertIsNone(r['actual_pure_codimension'])

    def test_excess_codimension_not_Porteous_cycle(self):
        q=m.fixture('rank-minors');q['matrix'].append([[0],[0]])
        r=self.result(q)
        self.assertEqual(r['actual_pure_codimension'],1)
        self.assertEqual(r['expected_porteous_codimension'],2)
        self.assertFalse(r['expected_codimension_hypothesis_holds'])
        self.assertFalse(r['fundamental_cycle_automatically_identified'])

    def test_scheme_multiplicity_not_reduced_point_sampling(self):
        q=m.fixture('rank-minors');q['matrix']=[[[1],[0]],[[0],[0,0,1]]]
        r=self.result(q)
        self.assertEqual(r['determinantal_ideal_generator'],['0','0','1'])
        self.assertEqual(r['determinantal_scheme_length'],2)

    def test_geometric_roots_not_prime_field_samples(self):
        q=m.fixture('rank-minors');q['characteristic']=3;q['point']=0
        q['matrix']=[[[1],[0]],[[0],[1,0,1]]]
        r=self.result(q)
        self.assertTrue(r['geometric_jump_nonempty'])
        self.assertFalse(r['first_jump_at_point'])
        for z in range(3):
            q['point']=z
            self.assertFalse(self.result(q)['first_jump_at_point'])

    def test_Bezout_actual_minor_scheme(self):
        for p in (0,2,3,5):
            q=m.fixture('rank-minors');q['characteristic']=p
            q['point']='0' if not p else 0
            q['matrix']=[[[1],[0]],[[0],[0,1]],[[0],[1,1]]]
            r=self.result(q)
            self.assertEqual(r['determinantal_ideal_generator'],['1'] if not p else [1])
            self.assertEqual(len(r['ideal_bezout_coefficients']),3)

    def test_generic_rank_and_bad_polynomial_rejected(self):
        q=m.fixture('rank-minors');q['matrix']=[[[1],[0]],[[0],[0]]]
        with self.assertRaisesRegex(ValueError,'generic rank2'):self.result(q)
        q=m.fixture('rank-minors');q['matrix'][0][0]=[1,0,0,0]
        with self.assertRaises(ValueError):self.result(q)

    def test_constant_model_and_rational_projector_in_char2(self):
        for p in (0,2,3,5):
            q=m.fixture('chow-specialization');q['characteristic']=p
            r=self.result(q)
            self.assertTrue(r['model']['smooth'])
            self.assertTrue(r['model']['proper'])
            self.assertEqual(r['generic_fibre_cycles'],r['special_fibre_cycles'])
            self.assertEqual(r['generic_fibre_cycles'][0][1],'1/2')
            self.assertTrue(r['specialized_split_relation'])
            self.assertFalse(r['Hodge_lift_constructed'])
            self.assertFalse(r['general_supersingular_Tate_claim'])

    def test_actual_correspondence_ring_composition_associative(self):
        for i,j,k in product(range(6),repeat=3):
            a,b,c=(m.basis_vector(v,6) for v in (i,j,k))
            self.assertEqual(m.cycle_compose(a,m.cycle_compose(b,c)),
                             m.cycle_compose(m.cycle_compose(a,b),c))
        for i,j,k in product(range(6),range(6),range(4)):
            a,b,z=m.basis_vector(i,6),m.basis_vector(j,6),m.basis_vector(k)
            self.assertEqual(m.cycle_action(m.cycle_compose(a,b),z),
                             m.cycle_action(a,m.cycle_action(b,z)))

    def test_diagonal_and_each_orthogonal_projector_supplied(self):
        q=m.fixture('chow-specialization')
        cycles=[m.DELTA]+[m.basis_vector(i,6) for i in (0,2,3,5)]
        for c in cycles:
            q.update(projector=m.wire(c),inclusion=m.wire([2*x for x in c]),
                     retraction=m.wire([x/2 for x in c]))
            self.assertTrue(self.result(q)['specialized_split_relation'])

    def test_idempotence_split_and_binding_not_labels(self):
        q=m.fixture('chow-specialization');q['projector'][1]='1'
        with self.assertRaisesRegex(ValueError,'idempotent'):self.result(q)
        q=m.fixture('chow-specialization');q['retraction']=['0']*6
        with self.assertRaisesRegex(ValueError,r'beta\*alpha'):self.result(q)
        q=m.fixture('chow-specialization');q['inclusion']=m.wire(m.DELTA)
        with self.assertRaisesRegex(ValueError,'bind the projector'):self.result(q)

    def test_actual_degree_two_graph_push_pull_all_chars(self):
        for p in (0,2,3,5):
            q=m.fixture('degree-two-transfer');q['characteristic']=p
            r=self.result(q)
            self.assertEqual(r['finite_flat_degree'],2)
            self.assertEqual(r['push_pull'],r['degree_multiple'])
            self.assertEqual(r['graph_push_pull'],m.wire([2*x for x in m.DELTA]))
            self.assertEqual(r['separable'],p!=2)
            self.assertFalse(r['unramified'])
            self.assertEqual(r['rational_split_retraction_cycle'][0],'1/2')

    def test_degree_two_pullback_and_pushforward_variance(self):
        for i in range(4):
            q=m.fixture('degree-two-transfer');q['cycle']=m.wire(m.basis_vector(i))
            r=self.result(q)
            self.assertEqual(r['pullback'][i],['1','2','1','2'][i])
            self.assertEqual(r['pushforward'][i],['2','1','2','1'][i])

    def test_Kahler_exact_products_and_actual_positive_path(self):
        q=m.fixture('kahler-cone');q.update(a='1/2',b='3/2')
        r=self.result(q)
        self.assertEqual(r['cup_square'],'3/2')
        self.assertEqual(r['mixed_with_chi'],'2')
        self.assertEqual(r['intersections_with_V_H'],['3/2','1/2'])
        self.assertTrue(r['positive_form_constructed'])
        self.assertEqual(r['positive_path_to_chi_coefficients'][-1],['1','1'])
        self.assertFalse(r['nonlinear_Hessian_solution_constructed'])

    def test_Kahler_negative_branch_top_square_hostile(self):
        r=m.kahler_constructor('-1','-1')
        self.assertEqual(r['cup_square'],'2')
        self.assertEqual(r['mixed_with_chi'],'-2')
        self.assertTrue(r['negative_branch_positive_square'])
        self.assertFalse(r['component_containing_chi'])
        self.assertEqual(r['curve_obstructions'],['V','H'])
        q=m.fixture('kahler-cone');q.update(a='-1',b='-1')
        with self.assertRaisesRegex(ValueError,'positive-component'):self.result(q)

    def test_Kahler_zero_and_indefinite_wrong_components(self):
        values=('0','-2','-1/2','1/3','2')
        for a,b in product(values,repeat=2):
            r=m.kahler_constructor(a,b)
            self.assertEqual(r['component_containing_chi'],Fraction(a)>0 and Fraction(b)>0)
            self.assertEqual(r['component_containing_chi'],r['top_and_mixed_positive'])
            q=m.fixture('kahler-cone');q.update(a=a,b=b)
            if r['component_containing_chi']:
                self.assertTrue(self.result(q)['positive_form_constructed'])
            else:
                with self.assertRaises(ValueError):self.result(q)

    def test_exact_literal_characteristic_coefficients_and_authority(self):
        for p in (True,-1,1,4,102):
            q=m.fixture();q['characteristic']=p
            with self.assertRaises(ValueError):self.result(q)
        for mode in m.MODES:
            for key,value in (('automatic_promotions',1),('authority','formally-proved'),
                              ('realization','arbitrary-global-geometry')):
                q=m.fixture(mode);q[key]=value
                with self.assertRaises(ValueError):self.result(q)
            q=m.fixture(mode);q['Hodge_lift']={'assertion':'exists'}
            with self.assertRaises(ValueError):self.result(q)
            q=m.fixture(mode);q['source_pins']['cox']['arxiv']='2609.39309v2'
            with self.assertRaises(ValueError):self.result(q)
        for x in (True,0.5,'0.5','01','1/0'):
            q=m.fixture('kahler-cone');q['a']=x
            with self.assertRaises(ValueError):self.result(q)
        q=m.fixture('chow-specialization');q['coefficient']='integral-or-Hodge-classes'
        with self.assertRaises(ValueError):self.result(q)
        q=m.fixture('kahler-cone');q['branch']='positive-top-square-only'
        with self.assertRaises(ValueError):self.result(q)

    def test_pinned_primary_source_bytes_used_by_this_new_slice(self):
        mirror=Path(__file__).resolve().parents[1].parent/'poly-assist'/'sources'/'arxiv'
        entries=[('cox','source.tar','archive_sha256'),
                 ('cox','source/3general_resolution.tex','resolution_sha256'),
                 ('cox','source/5jumping_loci.tex','minors_sha256'),
                 ('chow','source.tar','archive_sha256'),('chow','source/main.tex','tex_sha256'),
                 ('kahler','source.tar','archive_sha256'),('kahler','source/main.tex','tex_sha256')]
        for name,path,key in entries:
            pin=m.SOURCE_PINS[name]
            raw=(mirror/pin['arxiv']/path).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(),pin[key])


if __name__=='__main__':unittest.main()
