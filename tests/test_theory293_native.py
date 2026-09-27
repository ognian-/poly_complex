import unittest
from theory293_native import cycle_assembly
class NativeTests(unittest.TestCase):
    def test_cycle(self):
        r=cycle_assembly({'carrier':'Fermat-octic-T0-e-Hodge4','coefficient':'Q','basis':'A,B,C,D','coordinates':[0,0,1,'1/2']})
        self.assertEqual(r['self_intersection'],'40');self.assertFalse(r['first_Hodge_response_vanishes'])
    def test_unknown(self):
        with self.assertRaises(ValueError):cycle_assembly({'carrier':'unknown','coefficient':'Q','basis':'A,B,C,D','coordinates':[1,0,0,0]})
if __name__=='__main__':unittest.main()
