import unittest
from theory310_normalization import normalize
class Normalization(unittest.TestCase):
    def setUp(self):self.v={'coefficient':'Q','receiver':'literal-rank-one-idempotent','matrix':[[2,1],[-2,-1]],'pivot':[0,1]}
    def test_nonsymmetric(self):
        self.assertEqual(normalize(self.v)['u'],['1','-1'])
        self.assertEqual(normalize(self.v)['v'],['2','1'])
    def test_all_pivots(self):
        for i in range(2):
            for j in range(2):self.assertTrue(normalize({**self.v,'pivot':[i,j]})['vu_equals_one'])
    def test_hostiles(self):
        changes=[{'matrix':[[0,0],[0,1]],'pivot':[0,0]}, {'matrix':[[1,0],[0,1]]},
          {'matrix':[[2,0],[0,0]]},{'matrix':[[True,0],[0,0]]},{'matrix':[[1.0,0],[0,0]]},
          {'coefficient':'Z'},{'receiver':'Prym'},{'pivot':[True,0]}]
        for delta in changes:
            with self.subTest(delta=delta),self.assertRaises(ValueError):normalize({**self.v,**delta})
