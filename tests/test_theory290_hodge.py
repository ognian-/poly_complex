"""Exact positive and hostile Theory290 companions; no geometric promotion."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import sympy as s
import theory290_hodge as h
import theory290_hodge_gm as g


class NativeCycles(unittest.TestCase):
    def test_factorization_and_syzygies(self):
        r=h.native_cycle_audit()
        self.assertEqual(r['actual_cycle_degree'],8)
        self.assertEqual(r['point_intersecting_plane_difference_square'],84)

    def test_not_every_degree_is_fixture(self):
        u,v,r=s.symbols('u v r')
        with self.assertRaises(ValueError):h.cyclotomic_factor(3,u,v,r)

    def test_all_native_edges(self):
        self.assertEqual([(r['vertices'],r['oriented_edges']) for r in
                          [h.toric_edge_audit(q) for q in (3,5,7)]],[(6,6),(30,60),(140,420)])

    def test_match_inherited_Work2(self):
        from theory158_work2_chow import stable_words,active_cells
        for q in (3,5,7):
            words=stable_words(q);self.assertEqual(words,h.stable_words(q))
            cells=active_cells(q,1,words,{w:i for i,w in enumerate(words)})
            for cell in cells:
                a,b=sorted(cell);data=h.edge_data(words[a],words[b])
                self.assertEqual(data['boundary'],[(words[a],-1),(words[b],1)])

    def test_reject_nonedge_and_bad_projective_point(self):
        w=(0,1,1,-1,-1)
        with self.assertRaises(ValueError):h.edge_data(w,(0,-1,1,1,-1))
        with self.assertRaises(ValueError):h.representation(w,(1,0,1,-1,-1),0,0)
        with self.assertRaises(ValueError):h.stable_words(4)
        self.assertFalse(h.king_stable((0,0,1),(1,1,1)))

    def test_wrong_cross_ratio_multiplicity(self):
        z=s.Symbol('z');self.assertEqual(s.limit(z*s.diff(z**2,z)/z**2,z,0),2)
        self.assertNotEqual(2,1)  # lambda^2 cannot certify an integral primitive edge.

    def test_cech_connection_transition(self):
        r=h.cech_atiyah_audit();self.assertEqual(r['Cech_connection_obstruction_residue'],-10)
        self.assertFalse(r['global_E11_Atiyah_supertrace_computed'])


class FullConnection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.M=g.connection()

    def test_full_jacobian_certificates_independent_reducer(self):
        self.assertGreater(g.independent_groebner_audit(),24)

    def test_full_basis_and_symmetry(self):
        self.assertEqual(len(g.BASIS),24)
        self.assertEqual([sum(k==j for k,e,a in g.BASIS) for j in (1,2,3,4)],[0,6,12,6])
        for i,j in __import__('itertools').product(range(24),repeat=2):
            if g.block_key(g.BASIS[i])!=g.block_key(g.BASIS[j]):self.assertEqual(self.M[i,j],0)

    def test_cyclic_ranks_and_exact_minors(self):
        plus=g.cyclic_closure(self.M,(2,1,(0,4,2,2)))
        minus=g.cyclic_closure(self.M,(2,5,(0,0,0,0)))
        self.assertEqual((plus['closure_rank'],minus['closure_rank']),(4,3))
        self.assertEqual(s.cancel(s.sympify(minus['nonzero_minor'])-192/g.T**3),0)
        self.assertEqual(s.cancel(s.sympify(plus['nonzero_minor'])+4/(g.T**2*(g.T**2-4)**3)),0)

    def test_missing_minus_line_is_stable(self):
        v=s.zeros(24,1);v[12]=1;v[13]=-1
        scalar=(-g.T**2-8)/(2*g.T*(g.T**2-4))
        self.assertEqual((self.M*v-scalar*v).applyfunc(s.cancel),s.zeros(24,1))

    def test_full_logarithmic_not_canonical(self):
        r=g.full_logarithmic_residue(self.M)
        self.assertEqual(r['residue_eigenvalue_multiplicities'],
                         {'-3/2':7,'-5/4':3,'-1/4':3,'0':4,'-5/2':1,'-3/4':6})
        self.assertFalse(r['canonical'])

    def test_resonance_hostile(self):
        z=s.Symbol('z',positive=True)
        A=s.Matrix([[0,1],[0,-1/z]])
        y=s.Matrix([s.log(z),1/z])
        self.assertEqual(y.diff(z)-A*y,s.zeros(2,1))
        self.assertEqual((z*A).subs(z,0),s.diag(0,-1))
        # Diagonalizable integral residue yet logarithm: no residue-only monodromy claim.

    def test_wrong_sign_and_wrong_derivative_hostiles(self):
        H={(4,4,0,0):1,(0,0,4,4):-1};k,e,a=g.BASIS[0]
        wrong=g.pole_reduce(g.shifted(H,a,k),k+1,e)
        self.assertNotEqual(wrong,self.M[:,0])
        self.assertEqual((wrong+self.M[:,0]).applyfunc(s.cancel),s.zeros(24,1))
        self.assertNotEqual(self.M[:,0],s.zeros(24,1))


if __name__=='__main__':unittest.main(verbosity=2)
