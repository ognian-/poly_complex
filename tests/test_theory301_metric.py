import unittest
import sympy as s
from theory301_metric import forward,inverse,finite_probe,evidence

class ActiveMetric(unittest.TestCase):
    def test_passive_ambiguity_removed(self):
        self.assertTrue(evidence()['passive_collision_separated'])
    def test_inverse_uses_response_only(self):
        data=forward([(-2,3),(5,s.Rational(2,7))],[3,7],2)
        answer=inverse(data['epsilon'],data['codes'],data['constant_block'],data['poles'])
        self.assertEqual(answer['apices'],((-2,3),(5,s.Rational(2,7))))
    def test_single_apex(self):
        data=finite_probe([(0,1)],[2])
        self.assertEqual((data['bound'],data['used']),(1,1))
    def test_literal_matrix_packet(self):
        d=forward([(0,1)],[1],1)
        answer=inverse(1,[1],d['constant_block'].tolist(),[(q,A.tolist()) for q,A in d['poles']])
        self.assertEqual(answer['apices'],((0,1),))
    def test_forced_collision(self):
        data=finite_probe([(0,s.Rational(1,4)),(1,s.Rational(1,6))],[1,2])
        self.assertEqual(data['collision_probes'],[1])
        self.assertEqual(data['chosen_epsilon'],2)
    def test_many_native_families(self):
        for m in range(1,7):
            points=[(s.Rational(i-2,i+1),s.Rational(i+1,m+1)) for i in range(m)]
            result=finite_probe(points,list(range(1,m+1)))
            self.assertEqual(result['inverse']['apices'],tuple(points))
            self.assertLessEqual(result['used'],result['bound'])
    def test_wrong_constant_block(self):
        d=forward([(0,1),(1,2)],[1,2],1)
        with self.assertRaises(ValueError):inverse(1,[1,2],d['constant_block']+s.eye(2),d['poles'])
    def test_wrong_code_assignment(self):
        d=forward([(0,1),(1,2)],[1,2],1)
        with self.assertRaises(ValueError):inverse(1,[2,3],d['constant_block'],d['poles'])
    def test_non_rank_one_residue(self):
        d=forward([(0,1)],[1],1)
        with self.assertRaises(ValueError):inverse(1,[1],d['constant_block'],[(s.Rational(1,4),s.eye(2))])
    def test_collision_rejected(self):
        d=forward([(0,s.Rational(1,4)),(1,s.Rational(1,6))],[1,2],1)
        with self.assertRaises(ValueError):inverse(1,[1,2],d['constant_block'],d['poles'])
    def test_bad_native_inputs(self):
        for codes,e in [([1,1],1),([0,2],1),([1,2],0),([1,2],-1),([True,2],1),([1,2],0.5)]:
            with self.assertRaises(ValueError):forward([(0,1),(1,2)],codes,e)
    def test_wrong_probe_count(self):
        with self.assertRaises(ValueError):finite_probe([(0,1),(1,2)],[1,2],[1])
    def test_arbitrary_list_bound_sharp(self):
        codes=[2,3,5]
        apices=[(i,s.Rational(c+1,2*c)) for i,c in enumerate(codes)]
        probes=[s.Rational(1,codes[i]*codes[j]) for i in range(3) for j in range(i+1,3)]+[1]
        result=finite_probe(apices,codes,probes)
        self.assertEqual((result['used'],result['bound']),(4,4))

if __name__=='__main__':unittest.main()
