import unittest
from theory258_constructors import GuardError
from theory282_native import free_matrix,engine

class NativeTests(unittest.TestCase):
    def test_exact(self):
        r=free_matrix([{'c':2,'moment_order':2,'coefficient':'Z'}])['value']
        self.assertEqual(r['moment'],{'numerator':836,'denominator':1})
        self.assertFalse(r['source_record_binding']);self.assertFalse(r['analytic_limit_executed'])
    def test_hostile(self):
        b={'c':2,'moment_order':2,'coefficient':'Z'}
        for d in [{'c':True},{'c':0},{'c':5},{'moment_order':True},{'moment_order':-1},{'coefficient':'Q'},{'extra':'ghost'}]:
            with self.assertRaises(GuardError):free_matrix([{**b,**d}])
    def test_inheritance(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(85,91))
        self.assertIn('dihedral-trace-exact',e._rules)
if __name__=='__main__':unittest.main()
