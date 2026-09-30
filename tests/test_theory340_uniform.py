import itertools
import unittest
from copy import deepcopy
import theory340_uniform as m

class TransportTests(unittest.TestCase):
    def test_modes(self):
        for mode in m.MODES:self.assertTrue(m.receive_packet(m.fixture(mode))['accepted'])
    def test_actual_vector_composition(self):
        p=m.fixture();f,g=p['f'],p['g'];gf=m.compose(g,f,3)
        for k in itertools.product(range(3),repeat=2):
            for v in itertools.product(range(3),repeat=2):
                self.assertEqual(m.action(g,*m.action(f,k,v,3),3),m.action(gf,k,v,3))
    def test_dense_matrix_independent(self):
        p=m.fixture();F=m.block_matrix(p['f'],3);G=m.block_matrix(p['g'],3)
        dense=[[sum(G[i][k]*F[k][j] for k in range(4))%3 for j in range(4)] for i in range(4)]
        self.assertEqual(dense,m.block_matrix(m.compose(p['g'],p['f'],3),3))
        X=[[0,0,0,0],[1,0,0,0],[0,0,0,0],[0,0,1,0]]
        product=lambda a,b:[[sum(a[i][k]*b[k][j] for k in range(4))%3 for j in range(4)] for i in range(4)]
        self.assertEqual(product(F,X),product(X,F))
    def test_gauge_square_exhaustive_B1(self):
        for vals in itertools.product(range(2),repeat=9):
            f=dict(beta=[vals[0]],alpha=[vals[1]],h=[vals[2]])
            g=dict(beta=[vals[3]],alpha=[vals[4]],h=[vals[5]])
            u,v,w=[[x] for x in vals[6:]]
            self.assertEqual(m.compose(m.gauge(g,v,w,2),m.gauge(f,u,v,2),2),
              m.gauge(m.compose(g,f,2),u,w,2))
    def test_loop_exact_enumeration(self):
        for B in (1,2,3):
            polys=list(map(list,itertools.product(range(2),repeat=B)))
            for c in polys:
                for h in polys:
                    f=dict(beta=c,alpha=[0]*B,h=h);r=m.loop_obstruction(f,2)
                    solutions=[u for u in polys if not any(m.gauge(f,u,u,2)['h'])]
                    self.assertEqual(len(solutions),r['solution_count'])
                    self.assertEqual(bool(solutions),r['section_preserving_gauge_exists'])
    def test_B2_controls(self):
        p=m.fixture();bad=m.loop_obstruction(p['loop'],3)
        self.assertFalse(bad['section_preserving_gauge_exists'])
        p['loop']['h']=[0,1];good=m.loop_obstruction(p['loop'],3)
        self.assertEqual(good['solution_count'],3);self.assertEqual(good['chosen_gauge'],[2,0])
    def test_identity_loop_invariant(self):
        f=dict(beta=[1,0],alpha=[1,0],h=[1,2])
        for u in itertools.product(range(3),repeat=2):self.assertEqual(m.gauge(f,u,u,3),f)
    def test_equal_nonidentity_actions_not_identity(self):
        f=dict(beta=[2,0],alpha=[2,0],h=[1,0]);r=m.loop_obstruction(f,3)
        self.assertTrue(r['same_coefficient_action_loop'])
        self.assertFalse(r['identity_action_loop'])
        self.assertFalse(r['section_preserving_gauge_exists'])
    def test_associativity(self):
        p=m.fixture();f,g=p['f'],p['g'];h=p['loop']
        self.assertEqual(m.compose(h,m.compose(g,f,3),3),m.compose(m.compose(h,g,3),f,3))
    def test_hard_guards(self):
        for key,value in [('category','solid'),('choice','canonical'),('coefficient','field-linear'),('B',True),('ell',4)]:
            p=deepcopy(m.fixture());p[key]=value
            with self.assertRaises(ValueError):m.receive_packet(p)
        p=m.fixture();p['f']['extra']=0
        with self.assertRaises(ValueError):m.receive_packet(p)

if __name__=='__main__':unittest.main()
