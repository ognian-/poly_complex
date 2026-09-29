import unittest
from theory318_corner import receive_packet,fixture,relations,rank
class Corner(unittest.TestCase):
    def test_quotient(self):self.assertEqual(rank(relations()[1]),15)
    def test_nonassociative(self):
        r=receive_packet(fixture());self.assertFalse(r['ordinary_composites_equal_at_input']);self.assertEqual(r['pentagon_signs'][0],r['pentagon_signs'][1])
    def test_zero_coefficient_path(self):
        r=receive_packet({**fixture(),'coefficient_indices':[1,2,1,1]});self.assertEqual(r['parenthesization_coefficients'],[0]*5)
    def test_guards(self):
        for b in [{'grades':[True,2,3,4]},{'coefficient_indices':[0,1,1,1]},{'receiver':'same-object-pM'},{'extra':0}]:
            with self.assertRaises(ValueError):receive_packet({**fixture(),**b})
if __name__=='__main__':unittest.main()
