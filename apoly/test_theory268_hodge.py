import unittest
from theory268_hodge import toric_packet, chart_checks

class InteriorTests(unittest.TestCase):
    def test_actual_fan(self):
        p=toric_packet(4)
        self.assertEqual(p['normalized_indices'],[1]*10)
        self.assertEqual([x['remaining_index'] for x in p['stages']],[3,2,1])
    def test_other_weights(self):
        for m in (1,2,3,5,7):
            self.assertEqual(toric_packet(m)['maximal_cones'],3*m-2)
    def test_charts(self): self.assertTrue(chart_checks()['double_zero_hostile_singular'])
    def test_typed_weight(self):
        for m in (True,0,33,'4',4.0):
            with self.assertRaises(ValueError):toric_packet(m)

if __name__=='__main__':unittest.main()
