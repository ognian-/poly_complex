import unittest
from theory311_prym import invariants,point_count
class PrymTest(unittest.TestCase):
    def test_native_invariants(self):
        p=invariants();self.assertEqual(p['j'],2048);self.assertEqual(p['even_component_pivot'],'1/2')
    def test_distinct_ordinary_fields(self):
        self.assertEqual([point_count(p) for p in (7,11)],[10,16])
    def test_hostile_reduction_inputs(self):
        for p in (True,2,3,5,9,7.0):
            with self.assertRaises(ValueError):point_count(p)
if __name__=='__main__':unittest.main()
