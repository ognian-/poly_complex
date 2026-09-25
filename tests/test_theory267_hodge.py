import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
from theory267_hodge import support_descent,quadric_packet,octic_packet

class SupportTests(unittest.TestCase):
    def test_lost_exceptional(self):
        p=support_descent([[0,1]],[[1,0]])
        self.assertFalse(p['descends_to_image'])
        self.assertEqual(p['witness_value'],'1')
    def test_descended(self):
        p=support_descent([[0,1],[0,2]],[[0,3]])
        self.assertTrue(p['descends_to_image'])
        self.assertEqual(p['chosen_extension_to_target'],[['3','0']])
    def test_injective_and_zero(self):
        self.assertTrue(support_descent([[1,0],[0,1]],[[3,7]])['descends_to_image'])
        self.assertTrue(support_descent([[0,0]],[[0,0]])['descends_to_image'])
        self.assertFalse(support_descent([[0,0]],[[0,1]])['descends_to_image'])
    def test_guards(self):
        for c,e in [([[True,0]],[[1,0]]),([[1.0]],[[1]]),([[1]],[[1,2]]),([[1],[1,2]],[[1]]),([['1/0']],[[1]]),([['0/0']],[[1]])]:
            with self.assertRaises(ValueError):support_descent(c,e)
        with self.assertRaises(ValueError):octic_packet(-2)
        with self.assertRaises(ValueError):octic_packet(True)
    def test_geometry(self):
        self.assertEqual(quadric_packet()['original_boundary'],'0')
        self.assertEqual(octic_packet()['central_singular_lines'],16)

if __name__=='__main__':unittest.main()
