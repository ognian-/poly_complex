import unittest
from fractions import Fraction as Q
from copy import deepcopy
from theory258_constructors import GuardError
from theory263_metric import construct as metric,fixture as mf,lip_grade,matrix
from theory263_leaf_trees import construct as leaf,fixture as lf,weighted

class MetricTest(unittest.TestCase):
    def test_triangle_repair(self):
        r=metric(mf());self.assertEqual(r['raw_between_fibres'][0][2],'10')
        self.assertEqual(r['quotient_metric'][0][2],'2');self.assertEqual(r['residual'][0][3],'8')
    def test_identity_fold(self):
        p=mf();p['partition']=[0,1,2,3];r=metric(p)
        self.assertTrue(all(x=='0' for row in r['residual'] for x in row))
    def test_all_collapsed(self):
        p=mf();p['partition']=[0]*4;r=metric(p)
        self.assertEqual(r['quotient_metric'],[['0']]);self.assertEqual(r['residual'],r['metric'])
    def test_missing_metric_grade(self):
        f=[0,Q(3,2)]
        self.assertEqual(lip_grade(f,matrix([[0,1],[1,0]])),Q(3,2))
        self.assertEqual(lip_grade(f,matrix([[0,2],[2,0]])),Q(3,4))
    def test_malformed_metric(self):
        with self.assertRaises(GuardError):metric({'metric':[[0,1,3],[1,0,1],[3,1,0]],'partition':[0,1,2]})
    def test_nonsurjective_labels(self):
        p=mf();p['partition']=[0,1,1,3]
        with self.assertRaises(GuardError):metric(p)
    def test_max_and_product_grades(self):
        d=matrix(mf()['metric']);f=[Q(x) for x in (0,1,9,10)];g=[-x for x in f]
        self.assertLessEqual(lip_grade([max(a,b) for a,b in zip(f,g)],d),max(lip_grade(f,d),lip_grade(g,d)))
        self.assertLessEqual(lip_grade([a+b for a,b in zip(f,g)],d),lip_grade(f,d)+lip_grade(g,d))

class TreeTest(unittest.TestCase):
    def test_weighted_native(self):
        r=leaf(lf());self.assertEqual(r['uniform_basis_count'],27)
        self.assertEqual(r['factorized_value'],str(120*12**3))
    def test_uniform_all_sizes(self):
        for n in range(2,7):
            w=[[int(i!=j) for j in range(n)] for i in range(n)]
            for s in range(n):
                r=weighted(n,list(range(s)),w)
                self.assertEqual(r['factorized_value'],str((n-s)**(n-2)))
    def test_signed_weights(self):
        p=lf();p['weights'][0][2]=p['weights'][2][0]=-11
        r=leaf(p);self.assertEqual(r['factorized_value'],r['independent_enumeration_value'])
    def test_zero_weights(self):
        p=lf();p['weights']=[[0]*5 for _ in range(5)]
        self.assertEqual(leaf(p)['factorized_value'],'0')
    def test_all_leaf_rejected(self):
        p=lf();p['leaves']=list(range(5))
        with self.assertRaises(GuardError):leaf(p)
    def test_symbolic_family_not_materialized(self):
        n=12;r=weighted(n,[0,1],[[int(i!=j) for j in range(n)] for i in range(n)])
        self.assertIsNone(r['independent_enumeration_value']);self.assertEqual(r['factorized_value'],str(10**10))
    def test_asymmetric_rejected(self):
        p=lf();p['weights'][0][1]=100
        with self.assertRaises(GuardError):leaf(p)

if __name__=='__main__':unittest.main()
