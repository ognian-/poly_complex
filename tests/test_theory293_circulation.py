import unittest
from copy import deepcopy
from theory293_circulation import lift,example,pilot,path_lifting_condition

class CirculationTests(unittest.TestCase):
    def test_false_composite(self):
        r=lift(example());self.assertEqual(r['failed_step'],1)
    def test_actual_transport(self):
        self.assertEqual(lift(example(True))['witness'],['ab','bc','cd'])
    def test_native_only(self):
        p=example(True);p['graph']['edges'][-1]['authority']='proposal'
        with self.assertRaises(ValueError):lift(p)
    def test_noncomposable(self):
        p=example();p['word']=['q','p']
        with self.assertRaises(ValueError):lift(p)
    def test_wrong_vertical(self):
        p=example(True);p['graph']['edges'][-1]['target']='d'
        with self.assertRaises(ValueError):lift(p)
    def test_square_pentagon(self):
        for n in (4,5):
            p=pilot(n);self.assertEqual(p['boundary_betti'],[1,1,0]);self.assertEqual(p['filled_betti'],[1,0,0])
    def test_local_lifting(self):
        self.assertFalse(path_lifting_condition(example()['graph'])['all_paths_lift_from_each_start'])
        self.assertTrue(path_lifting_condition(example(True)['graph'])['all_paths_lift_from_each_start'])
    def test_empty_word(self):
        p=example(True);p.update(start='b',word=[],target='c')
        self.assertEqual(lift(p)['witness'],['bc'])

if __name__=='__main__':unittest.main()
