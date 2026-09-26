import unittest
from theory258_constructors import GuardError
from theory283_native import unit_poles,engine

def packet(left,right,c=[1,10]):return {'left':left,'right':right,'contour':c,'branch':0,'coefficient':'Q'}
class NativeTests(unittest.TestCase):
    def test_opposed_and_same_side(self):
        a=unit_poles([packet([[0,1]]*3,[[0,1]])])['value']
        b=unit_poles([packet([[0,1]]*4,[])])['value']
        self.assertFalse(a['vertical_strip_nonempty']);self.assertTrue(b['vertical_strip_nonempty'])
        self.assertEqual(a['opposed_collisions'][0]['multiplicity'],4);self.assertEqual(b['opposed_collisions'],[])
    def test_empty_strip_without_collision(self):
        a=unit_poles([packet([[1,2]],[[0,1]])])['value']
        self.assertFalse(a['vertical_strip_nonempty']);self.assertEqual(a['opposed_collisions'],[])
        self.assertIsNone(a['general_contour_exists'])
    def test_full_collisions(self):
        a=unit_poles([packet([[2,1]],[[0,1]])])['value']
        self.assertEqual([v['position'] for v in a['opposed_collisions']],[[0,1],[1,1],[2,1]])
    def test_hostile(self):
        b=packet([[0,1]],[[1,5]])
        for d in [{'left':[[True,1]]},{'right':[[1,0]]},{'left':[[33,1]]},{'branch':True},
                  {'branch':5},{'contour':0.1},{'coefficient':'R'},{'extra':'ghost'},{'left':[]}]:
            if d=={'left':[]}:d={'left':[],'right':[]}
            with self.assertRaises(GuardError):unit_poles([{**b,**d}])
    def test_inheritance(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(86,92))
        self.assertIn('free-matrix-trace-exact',e._rules)
if __name__=='__main__':unittest.main()
