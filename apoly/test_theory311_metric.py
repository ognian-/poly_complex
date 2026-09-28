"""Literal rational checks and independent native Sage reconstruction."""
import json
import sys
import unittest
from unittest.mock import patch
from fractions import Fraction as Q
from itertools import product

from theory257_adjudication import ROOT, file_sha
from theory304_lattice import unpack_matrix
from theory310_metric import rational_rank
from test_theory310_metric import multiply, transpose, identity, determinant


def unpack(value):
    if 'denominator' in value:
        d = value['denominator']
        return [[Q(x, d) for x in row] for row in unpack_matrix(value['numerator'])]
    return [[Q(x) for x in row] for row in unpack_matrix(value)]


def inverse(A):
    n = len(A)
    B = [list(row)+eye for row, eye in zip(A, identity(n))]
    for j in range(n):
        pivot = next(i for i in range(j, n) if B[i][j])
        B[j], B[pivot] = B[pivot], B[j]
        c = B[j][j]
        B[j] = [Q(x)/c for x in B[j]]
        for i in range(n):
            if i != j:
                c = B[i][j]
                B[i] = [a-c*b for a, b in zip(B[i], B[j])]
    return [row[n:] for row in B]


def block(A, rows, columns):
    return [[A[i][j] for j in columns] for i in rows]


def krylov_rank(L, E):
    B, out = E, [[] for _ in E]
    for _ in L:
        out = [a+b for a, b in zip(out, B)]
        B = multiply(L, B)
    return rational_rank(out)


class LiteralPortableGluing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = json.loads((ROOT/'theory311-metric.json').read_text())
        cls.receivers = cls.p['receiver_packets']

    def test_frozen_sources_and_predeclaration(self):
        for item in self.p['sources']+[self.p['producer']]:
            self.assertEqual(file_sha(ROOT/item['path']), item['sha256'])
        self.assertEqual(file_sha(ROOT/'theory311-metric-experiment-design.json'),
                         self.p['port_experiment']['design_sha256'])
        design = json.loads((ROOT/'theory311-metric-experiment-design.json').read_text())
        self.assertEqual(design['per_receiver_per_strategy_budget']['exact_joint_hidden_Krylov_rank_queries'], 4)
        self.assertFalse(design['per_receiver_per_strategy_budget']['candidate_reordering_after_test_feedback'])

    def test_native_energy_and_metric_changes_are_distinct(self):
        source = json.loads((ROOT/'theory173-k7-incidence-carrier.json').read_text())['boundary_matrices']['4']
        A = [[0]*20 for _ in range(120)]
        for i, j, value in source['entries']:
            A[i][j] = value
        old = multiply(transpose(A), A)
        K = [row+[0] for row in old]+[[0]*20+[2]]
        c = [1]+[0]*19+[-1]
        K = [[x+c[i]*c[j] for j, x in enumerate(row)] for i, row in enumerate(K)]
        scaled, mass, joined = [self.receivers[k] for k in
                                ('native_scaled_metric', 'native_one_mass_changed', 'coupled_scaled_receiver')]
        self.assertEqual(unpack(scaled['matrices']['K']), K)
        self.assertEqual(unpack(mass['matrices']['K']), K)
        self.assertEqual(unpack(scaled['matrices']['G']), [[2*x for x in row] for row in identity(21)])
        changed = identity(21)
        changed[1][1] = 2
        self.assertEqual(unpack(mass['matrices']['G']), changed)
        joined_K = [row+[0] for row in K]+[[0]*21+[3]]
        c = [int(i == 1)-int(i == 21) for i in range(22)]
        joined_K = [[x+c[i]*c[j] for j, x in enumerate(row)] for i, row in enumerate(joined_K)]
        self.assertEqual(unpack(joined['matrices']['K']), joined_K)
        self.assertEqual([(r['observed_rank'],r['hidden_rank']) for r in (scaled,mass,joined)], [(11,10),(18,3),(19,3)])

    def test_primitive_spectral_lattice_and_smith_certificates(self):
        for name, record in self.receivers.items():
            with self.subTest(receiver=name):
                m = {k:unpack(v) for k,v in record['matrices'].items()}
                n, r = record['dimension'], record['observed_rank']
                self.assertEqual(multiply(m['Finv'],m['F']), identity(n))
                self.assertEqual(multiply(m['observed_integer_left_inverse'],m['observed']),identity(r))
                self.assertEqual(multiply(m['hidden_integer_left_inverse'],m['hidden']),identity(n-r))
                self.assertEqual(multiply(multiply(m['smith_U'],m['F']),m['smith_V']),m['smith_D'])
                self.assertEqual(abs(determinant(m['smith_U'])),1)
                self.assertEqual(abs(determinant(m['smith_V'])),1)
                self.assertEqual(abs(determinant(m['F'])),record['gluing_index'])
                for native, split in [('G','Gsplit'),('K','Ksplit')]:
                    self.assertEqual(multiply(multiply(transpose(m['F']),m[native]),m['F']),m[split])
                    self.assertEqual(block(m[split],range(r),range(r,n)),[[0]*(n-r) for _ in range(r)])
                    self.assertEqual(multiply(multiply(transpose(m['Finv']),m[split]),m['Finv']),m[native])
                self.assertEqual(multiply(transpose(m['hidden']),m['E']),[[0]*len(m['E'][0]) for _ in range(n-r)])
                self.assertEqual(multiply(transpose(m['F']),m['E']),m['Esplit'])

    def test_ambient_discriminant_annihilator_and_reconstruction(self):
        for record in list(self.receivers.values())+[self.p['hostile_nonunimodular']]:
            m = {k:unpack(v) for k,v in record['matrices'].items()}
            n = record['dimension']
            C, B, Gs = m['Finv'],m['ambient_dual_split_basis'],m['Gsplit']
            self.assertEqual(multiply(multiply(transpose(C),Gs),C),m['G'])
            self.assertEqual(multiply(multiply(transpose(C),Gs),B),identity(n))
            self.assertEqual(multiply(Gs,B),transpose(m['F']))
            self.assertEqual(multiply(multiply(m['G'],m['F']),B),identity(n))
            self.assertEqual(multiply(multiply(m['ambient_smith_U'],m['G']),m['ambient_smith_V']),m['ambient_smith_D'])
            self.assertEqual(abs(determinant(m['ambient_smith_U'])),1)
            self.assertEqual(abs(determinant(m['ambient_smith_V'])),1)
            self.assertEqual(determinant(m['G']),record['ambient_discriminant_order'])
            self.assertEqual(determinant(Gs),record['gluing_index']**2*record['ambient_discriminant_order'])
            self.assertEqual(record['annihilator_order'],record['gluing_index']*record['ambient_discriminant_order'])

    def test_complete_small_hostile_quotient_and_dual_variance(self):
        p = self.p['hostile_nonunimodular']
        m = {k:unpack(v) for k,v in p['matrices'].items()}
        self.assertEqual(m['F'],[[1,1],[1,-2]])
        self.assertEqual(m['Gsplit'],[[3,0],[0,6]])
        all_classes = {(Q(i,3),Q(j,6)) for i,j in product(range(3),range(6))}
        generator = (Q(2,3),Q(1,3))  # F^-1 e0
        glue = {tuple((a*x)%1 for x in generator) for a in range(3)}
        annihilator = {v for v in all_classes if (3*v[0]*generator[0]+6*v[1]*generator[1])%1 == 0}
        self.assertEqual((len(all_classes),len(glue),len(annihilator)),(18,3,6))
        self.assertTrue(glue.issubset(annihilator))
        e0 = p['ports'][0]
        self.assertEqual(e0['metric_raised_native_state'],['1/2','0'])
        self.assertEqual(e0['metric_raised_split_state'],['1/3','1/6'])
        raised = tuple(map(Q,e0['metric_raised_split_state']))
        self.assertIn(raised,annihilator)
        self.assertNotIn(raised,glue)
        self.assertIn(tuple((2*x)%1 for x in raised),glue)
        self.assertFalse(e0['native_gluing_label_applicable'])
        self.assertTrue(p['ports'][1]['native_gluing_label_applicable'])

    def test_equal_budget_prefixes_independent_fraction_krylov(self):
        design = json.loads((ROOT/'theory311-metric-experiment-design.json').read_text())
        orders = {x['id']:x['ordered_native_coordinate_indices'] for x in design['strategies']}
        for result in self.p['port_experiment']['results']:
            record = self.receivers[result['receiver']]
            m = {k:unpack(v) for k,v in record['matrices'].items()}
            n,r = record['dimension'],record['observed_rank']
            Gh = block(m['Gsplit'],range(r,n),range(r,n))
            Kh = block(m['Ksplit'],range(r,n),range(r,n))
            L = multiply(inverse(Gh),Kh)
            selected,actual = [],[]
            for i in orders[result['strategy']]:
                selected.append(i)
                E = block(m['ambient_dual_split_basis'],range(r,n),selected)
                actual.append(krylov_rank(L,E))
            self.assertEqual(actual,result['hidden_rank_prefixes'])
            self.assertEqual(result['exact_rank_queries'],4)
            self.assertEqual(result['selected_ports'],4)
            if result['receiver'] != 'native_scaled_metric':
                eigenvalue = 12 if result['receiver'] == 'native_one_mass_changed' else 6
                self.assertEqual(L,[[eigenvalue*x for x in row] for row in identity(3)])

    def test_named_changed_receiver_port_service_preserves_variance(self):
        from theory311_metric_service import changed_receiver_port_certificate as service
        for name,record in self.receivers.items():
            n = record['dimension']
            ports = [[int(j==i) for j in range(n)] for i in [1,2,7,12]]
            answer = service(dict(coefficient='Z',receiver=name,ports=ports))
            self.assertEqual(answer['hidden_dimensions_remaining'],0)
            self.assertEqual(answer['native_state_dimension'],n)
            self.assertTrue(answer['ambient_discriminant_correction_retained'])
            for port in answer['ports']:
                self.assertEqual(not any(port['ambient_discriminant_labels']),port['native_integral_state'])
                self.assertEqual(port['native_gluing_labels'] is not None,port['native_integral_state'])
            # The first coordinate mass is2 in all three named receivers.
            self.assertFalse(answer['ports'][0]['native_integral_state'])
            self.assertEqual(answer['ports'][0]['raised_native_state'][1],'1/2')

    def test_service_hostile_schema_and_warm_dependency_freshness(self):
        import theory311_metric_service as service
        request = dict(coefficient='Z',receiver='native_one_mass_changed',ports=[[0]*21])
        for change in ({'coefficient':'Q'},{'receiver':[]},{'receiver':'unseen'},
                       {'ports':[]},{'ports':[[0]*21]*5},{'ports':[[True]+[0]*20]},
                       {'ports':[[0.0]*21]},{'ports':[[9]+[0]*20]},
                       {'ports':[[0]*22]},{'extra':1}):
            with self.assertRaises(ValueError):
                service.changed_receiver_port_certificate({**request,**change})
        service.changed_receiver_port_certificate(request)
        original = service.file_sha
        def altered(path):
            return '0'*64 if path==ROOT/'apoly/theory310_metric.py' else original(path)
        with patch.object(service,'file_sha',side_effect=altered):
            with self.assertRaisesRegex(ValueError,'pinned metric dependency changed'):
                service.changed_receiver_port_certificate(request)
        with patch.object(service,'PACKET_SHA256','0'*64):
            with self.assertRaisesRegex(ValueError,'packet byte digest mismatch'):
                service.changed_receiver_port_certificate(request)


HAVE_SAGE = 'sage.all' in sys.modules


@unittest.skipUnless(HAVE_SAGE,'independent direct-Sage native reconstruction')
class SagePortableGluing(unittest.TestCase):
    def test_fresh_native_prefix_ranks_without_producer_split(self):
        from sage.all import QQ,matrix
        packet = json.loads((ROOT/'theory311-metric.json').read_text())
        design = json.loads((ROOT/'theory311-metric-experiment-design.json').read_text())
        for name,record in packet['receiver_packets'].items():
            m = {k:matrix(QQ,unpack(v)) for k,v in record['matrices'].items()}
            n = record['dimension']
            L = m['G'].inverse()*m['K']
            for strategy in design['strategies']:
                loads = m['E']
                actual = []
                for i in strategy['ordered_native_coordinate_indices']:
                    loads = loads.augment(matrix.identity(QQ,n).matrix_from_columns([i]))
                    current = m['G'].inverse()*loads
                    krylov = matrix(QQ,n,0)
                    for _ in range(n):
                        krylov = krylov.augment(current)
                        current = L*current
                    actual.append(int(krylov.rank())-record['observed_rank'])
                expected = next(x for x in packet['port_experiment']['results'] if x['receiver']==name and x['strategy']==strategy['id'])
                self.assertEqual(actual,expected['hidden_rank_prefixes'])

    def test_constructor_guards_and_exact_new_receiver(self):
        from sage.all import QQ,ZZ,RDF,matrix
        from theory311_metric import integral_gluing,dual_port,serialize_receiver
        K,G,E = matrix(ZZ,[[6,2],[2,2]]),matrix(ZZ,[[2,0],[0,1]]),matrix(ZZ,[[2],[1]])
        result = integral_gluing(K,G,E)
        self.assertEqual((result['index'],result['ambient_order']),(3,2))
        for bad_G in (matrix(RDF,G),matrix(QQ,[[QQ(1)/2,0],[0,1]]),matrix(ZZ,[[1,0],[0,-1]]),matrix(ZZ,[[1,1],[0,1]])):
            with self.assertRaises(ValueError):
                integral_gluing(K,bad_G,E)
        with self.assertRaises(ValueError):
            integral_gluing(K,G,matrix(QQ,[[QQ(1)/2],[1]]))
        for port in ([True,0],[0.0,1],[9,0],[0]):
            with self.assertRaises(ValueError):
                dual_port(result,port)
        # Portable boundary cases: all observed and zero observed. Retain
        # zero-row matrix dimensions instead of passing them to old packer.
        for load, expected in [(1,(1,0)),(0,(0,1))]:
            one = integral_gluing(matrix(ZZ,[[2]]),matrix(ZZ,[[2]]),matrix(ZZ,[[load]]))
            packet = serialize_receiver(one)
            self.assertEqual((packet['observed_rank'],packet['hidden_rank']),expected)
            empty = 'hidden_integer_left_inverse' if load else 'observed_integer_left_inverse'
            self.assertEqual(packet['matrices'][empty]['rows'],0)
            self.assertEqual(packet['matrices'][empty]['columns'],1)


if __name__ == '__main__':
    unittest.main()
