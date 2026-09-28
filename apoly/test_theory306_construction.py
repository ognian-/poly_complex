import unittest
from theory306_construction import construct,fixture,Trace
class ConstructionTest(unittest.TestCase):
    def test_actual(self):
        r=construct(fixture());self.assertEqual(len(r['directions']),2)
        self.assertTrue(any(x['op']=='sqrt' for x in r['operations']))
    def test_move_erasure(self):
        p=fixture();p['allowed'].remove('sqrt')
        with self.assertRaises(ValueError):construct(p)
    def test_non_native(self):
        p=fixture();p['a']=10
        with self.assertRaises(ValueError):construct(p)
    def test_address(self):
        with self.assertRaises(ValueError):Trace(['add']).op('add',0,0)
    def test_negative_root(self):
        t=Trace(['rational','sqrt']);j=t.op('rational',-1)
        with self.assertRaises(ValueError):t.op('sqrt',j)
if __name__=='__main__':unittest.main()
