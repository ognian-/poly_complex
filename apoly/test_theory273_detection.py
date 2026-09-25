import unittest
from copy import deepcopy
from fractions import Fraction as Q
from theory273_detection import check,convolution,GOOD
from theory258_constructors import GuardError,rational_chain_contraction

class DetectionTests(unittest.TestCase):
    def test_projector_and_relation_receiver(self):
        self.assertFalse(check()['hostile_projection_descends'])
    def test_wrong_coefficient(self):
        c=deepcopy(GOOD);c['coefficient']='Z'
        with self.assertRaises(GuardError):rational_chain_contraction(c)
    def test_character_not_half_involution(self):
        half=(Q(1,2),Q(-1,2),Q(0),Q(0))
        self.assertNotEqual(convolution(half,half),half)
    def test_rational_rank_is_not_integral_torsion(self):
        r=rational_chain_contraction({'coefficient':'Q','ranks':[1,1],'boundaries':[[[2]]]})
        self.assertEqual(r['homology_ranks'],[0,0]);self.assertFalse(r['integral_torsion_claim'])

if __name__=='__main__':unittest.main()
