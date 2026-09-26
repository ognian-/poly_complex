import unittest
from theory258_constructors import GuardError
from theory279_native import character_kernel,engine

class KernelNativeTests(unittest.TestCase):
    def base(self):return {'weights':[1,2,1],'N':7,'matrix':[[1,0],[2,7]],'coefficient':'Z'}
    def test_actual_dynamic_example(self):
        r=character_kernel([self.base()]);self.assertEqual(r['status'],'constructed')
        v=r['value'];self.assertEqual(v['rank'],42);self.assertEqual(v['character_orders'],[7]*3)
        self.assertEqual(int(v['pdet']),7**56);self.assertFalse(v['analytic_limit_executed'])
    def test_empty_product(self):
        p=self.base();p['matrix']=[[1,0],[0,7]]
        r=character_kernel([p])['value'];self.assertEqual(r['rank'],0);self.assertEqual(r['pdet'],'1')
    def test_hard_guards(self):
        for patch in [{'N':True},{'N':33},{'N':7.0},{'coefficient':'Q'},{'extra':1},
          {'weights':[1,True,1]},{'weights':[1,0,1]},{'weights':[1,1.5,1]},
          {'matrix':[[1,0],[0,0]]},{'matrix':[[True,0],[0,1]]},{'matrix':[[33,0],[0,1]]}]:
            p=self.base();p.update(patch)
            with self.assertRaises(GuardError):character_kernel([p])
    def test_explicit_type(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(82,88))
        self.assertIn('torus-fold-exact',e._rules)

if __name__=='__main__':unittest.main()
