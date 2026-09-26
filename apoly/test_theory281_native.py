import unittest
from theory258_constructors import GuardError
from theory281_native import dihedral,engine

class NativeTests(unittest.TestCase):
    def test_exact(self):
        r=dihedral([{'n':7,'a':2,'moment_order':2,'coefficient':'Z'}])['value']
        self.assertEqual(r['finite_moment'],[560,1]);self.assertEqual(r['rank'],6)
        self.assertEqual(r['pseudodeterminant'],4**6*7**4)
        self.assertFalse(r['source_record_binding']);self.assertFalse(r['analytic_limit_executed'])
    def test_hostile(self):
        base={'n':7,'a':2,'moment_order':2,'coefficient':'Z'}
        for delta in [{'n':True},{'n':2},{'a':0},{'moment_order':True},{'coefficient':'Q'},{'extra':'ghost'}]:
            with self.assertRaises(GuardError):dihedral([{**base,**delta}])
    def test_inheritance(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(84,90))
        self.assertIn('relation-lattice-moment-exact',e._rules)

if __name__=='__main__':unittest.main()
