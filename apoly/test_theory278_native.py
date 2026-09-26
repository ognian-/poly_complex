import unittest
from theory258_constructors import GuardError
from theory278_native import torus_fold,engine

class TorusFoldNativeTests(unittest.TestCase):
    def base(self):return {'weights':[1,1,1],'N':3,'matrix':[[1,0],[0,3]],'coefficient':'Z'}
    def test_finite_collapse_but_equal_group_coefficient(self):
        r=torus_fold([self.base()]);self.assertEqual(r['status'],'constructed');v=r['value']
        self.assertEqual(v['pulled']['rank'],0);self.assertEqual(v['standard']['rank'],2)
        self.assertEqual(v['finite_fiber_cardinality'],3)
        self.assertEqual(v['pulled']['group_first_trace'],v['standard']['group_first_trace'])
        self.assertFalse(v['infinite_law_proved_by_execution'])
    def test_coprime_spectrum(self):
        p=self.base();p['N']=4
        v=torus_fold([p])['value']
        self.assertEqual(v['pulled']['characteristic_polynomial'],v['standard']['characteristic_polynomial'])
        self.assertTrue(v['invertible_on_finite_quotient'])
    def test_guards(self):
        for patch in [{'matrix':[[1,0],[0,0]]},{'matrix':[[True,0],[0,1]]},
                      {'matrix':[[4,0],[0,1]]},{'matrix':[[1,0,1],[0,1]]},
                      {'weights':[0,1,1]},{'weights':[1.5,1,1]},
                      {'weights':[4,1,1]},{'N':True},{'N':5},{'coefficient':'Q'},{'extra':1}]:
            p=self.base();p.update(patch)
            with self.assertRaises(GuardError):torus_fold([p])
    def test_explicit_new_type_only(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(81,87))
        self.assertIn('weighted-root-exact',e._rules)

if __name__=='__main__':unittest.main()
