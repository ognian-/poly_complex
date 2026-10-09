"""Independent literal incidence, source-data, geometry and hostile checks."""
from fractions import Fraction as Q
from hashlib import sha256
import re
import unittest

import theory346_combinatorial as native
from theory346_metric import eye, mul, rref, transpose, zero


B1 = [[0,0]]
B2 = [[-2,-1,2,1,-1,-1,-2,2,0,0],[-1,0,1,0,0,0,-1,1,-1,1]]
B3 = [[1,0,0,-1,0],[-1,1,0,0,0],[1,0,0,0,-1],[-1,1,0,0,0],
      [0,-1,1,0,0],[0,1,-1,0,0],[0,0,-1,1,0],[0,0,-1,0,1],
      [0,0,0,1,-1],[0,0,0,1,-1]]


class E6IndependentChecks(unittest.TestCase):
    def test_pinned_source_literal_face_rows(self):
        source=native.SOURCE.read_text()
        self.assertEqual(sha256(source.encode()).hexdigest(),native.SOURCE_SHA)
        data=source.split(r'\label{data:E6}',1)[1].split(r'\label{data:C}',1)[0]
        rows=re.findall(r'^([0-4]) & ([+-]) & \\code\{([^}]+)\} & \\code\{([^}]+)\} & \\code\{([^}]+)\}',data,re.M)
        self.assertEqual(len(rows),5)
        for t,orientation,targets,permutations,edges in rows:
            t=int(t)
            self.assertEqual(tuple(map(int,targets.split())),native.TARGETS[t])
            self.assertEqual(tuple(permutations.split()),native.PERMUTATIONS[t])
            self.assertEqual(1 if orientation=='+' else -1,native.ORIENTATIONS[t])
            self.assertEqual(tuple((int(v[0]),1 if v[1]=='+' else -1) for v in edges.split()),native.PRINTED_EDGES[t])

    def test_independent_literal_boundaries_and_integral_primitive_minors(self):
        c=native.construct_e6()
        self.assertEqual(c['boundaries'],[B1,B2,B3])
        self.assertEqual(mul(B1,B2),zero(1,10))
        self.assertEqual(mul(B2,B3),zero(2,5))
        self.assertEqual([len(rref(b)[1]) for b in (B1,B2,B3)],[0,2,4])
        self.assertEqual(native.determinant([[r[j] for j in (1,8)] for r in B2]),1)
        self.assertEqual(native.determinant([[B3[i][j] for j in (1,2,3,4)] for i in (0,1,2,4)]),-1)
        self.assertEqual(mul(B3,[[1]]*5),zero(10,1))

    def test_occurrences_and_link_surface(self):
        c=native.construct_e6()
        self.assertEqual(c['valences'],[24,6])
        self.assertEqual(c['dimensions'],[1,2,10,5])
        self.assertEqual(c['vertex_link'],dict(vertices=4,edges=30,triangles=20,
            euler_characteristic=-6,genus=4,connected=True,orientable=True,
            corner_link_circles=4,edge_link_circles=2))
        self.assertEqual(sum(c['valences']),6*5)

    def test_nonregular_genuine_geometry_and_native_flow_sign(self):
        packet=native.receive_packet(native.fixture())['analysis']['result']
        for t in packet['geometry']:
            self.assertLess(Q(t['gram_determinant']),0)
            for a in t['angles']:
                n=Q(a['numerator']);r1,r2=map(Q,a['radicands'])
                self.assertGreater(r1*r2-n*n,0)
                self.assertTrue(a['exact_dual_face_cosine_identity'])
        self.assertLess(Q(55,104),1-2*Q(41,104)**2)
        self.assertLess(packet['flow_vector']['curvature'][1],0)

    def test_regular_explicit_klein_guard(self):
        # Four affine Klein vertices sqrt(3/5)*(+++,+--,-+-,--+)
        # have squared norm9/5 and pair product -3/5.  Polar-plane
        # unit spacelike normals therefore have product -2.
        r2=Q(9,5)
        self.assertGreater(r2,1)
        self.assertLess(r2/3,1)
        self.assertEqual((-1-r2/3)/(r2-1),-2)
        p=native.receive_packet(native.fixture(('2','2')))['analysis']['result']
        for t in p['geometry']:
            for a in t['angles']:
                n=Q(a['numerator']);r1,r2=map(Q,a['radicands'])
                self.assertEqual(n*n*9,4*r1*r2)
                self.assertGreater(n,0)

    def test_metric_is_native_and_harmonic_projector_moves(self):
        p=native.receive_packet(native.fixture())['analysis']['result']
        q=native.receive_packet(native.fixture(('2','2')))['analysis']['result']
        self.assertEqual([g[i][i] for i in range(2) for g in p['grams'][1:2]],['12/5','21/5'])
        self.assertEqual(p['hodge']['betti'],[1,0,4,1])
        self.assertEqual([d['gap_lower'] for d in p['hodge']['degrees']],[None,'45/109','2880/8251','192/85'])
        self.assertNotEqual(p['hodge']['degrees'][3]['harmonic_projector'],q['hodge']['degrees'][3]['harmonic_projector'])
        for k,d in enumerate(p['hodge']['degrees']):
            g=[[Q(x) for x in r] for r in p['grams'][k]]
            L=[[Q(x) for x in r] for r in d['laplacian']]
            P=[[Q(x) for x in r] for r in d['harmonic_projector']]
            self.assertEqual(mul(P,P),P)
            self.assertEqual(mul(L,P),zero(len(g),len(g)))
            self.assertEqual(mul(g,P),transpose(mul(g,P)))

    def test_continuous_local_flow_box_and_source_antecedents(self):
        box=native.genuine_local_flow_box()
        self.assertLess(Q(box['max_cosh_displacement_upper']),Q(box['box_radius']))
        self.assertTrue(all(Q(m['strict_squared_margin_lower'])>0 for m in box['exact_squared_margin_lowers']))
        guard=native.source_box_guard()
        self.assertLess(Q(guard['b24_square_upper']),Q(3,2))
        self.assertEqual(sum(x['count'] for x in guard['occurrence_types']),6)
        self.assertTrue(guard['finite_source_antecedents_verified'])
        self.assertFalse(guard['global_rigidity_and_convergence_independently_proved'])

    def test_hostile_wrong_receiver_and_degenerate_metric(self):
        cases=[]
        for key,value in [('automatic_promotions',1),('automatic_promotions',False),
                          ('trace','normalized-von-Neumann'),('coefficient','complex-de-Rham'),
                          ('realization','compact-manifold-N'),('cosh_lengths',['1','17/10']),
                          ('cosh_lengths',['4','17/10'])]:
            p=native.fixture();p[key]=value;cases.append(p)
        for p in cases:
            with self.assertRaises(ValueError): native.receive_packet(p)
        with self.assertRaises(ValueError):native.hyperideal_assignment([Q(2),Q(100)])
        with self.assertRaises(ValueError):native.cell_grams([Q(1),Q(1)])
        hostile=native.regular_collapse_hostile()
        self.assertFalse(hostile['zero_curvature_limit_in_positive_domain'])


if __name__ == '__main__': unittest.main()
