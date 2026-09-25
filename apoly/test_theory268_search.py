import unittest
from copy import deepcopy
from theory268_search import fan,central,denominator,rowswap,engine
from theory258_constructors import GuardError

class NativeTests(unittest.TestCase):
    def test_fan(self): self.assertEqual(fan([{'m':4}])['value']['certificate']['maximal_cones'],10)
    def test_character(self):
        p=fan([{'m':4}])['value']
        self.assertTrue(central([p,{'character':[1,0,0,1]}])['value']['reduced'])
        self.assertFalse(central([p,{'character':[2,0,0,2]}])['value']['reduced'])
        with self.assertRaises(GuardError):central([p,{'character':[1,0,0,0]}])
    def test_forgery(self):
        p=fan([{'m':3}])['value'];p['certificate']['maximal_cones']=42
        with self.assertRaises(GuardError):central([p,{'character':[1,0,0,1]}])
    def test_denominator(self):
        p=denominator([{'kind':'global_to_rowwise','proposed_bound':11,'p':3}])['value']
        self.assertEqual(p['row'],12)
        with self.assertRaises(GuardError):denominator([{'kind':'global_to_rowwise','proposed_bound':11,'p':9}])
    def test_paid_swap(self):
        p=rowswap([{'state':[[1],[2]],'i':0,'j':1}])['value']
        self.assertEqual(p['target'],[[2],[1]])
        self.assertEqual(p['atomic_length'],5)
    def test_missing(self):
        self.assertNotEqual(engine([]).translate({'interface':'toric-interior-fan','inputs':['absent']})['status'],'bound')

if __name__=='__main__':unittest.main()
