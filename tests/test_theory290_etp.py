import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import theory290_etp as e

class FullETPTests(unittest.TestCase):
    def test_full_dimensions(self):
        self.assertEqual(len(e.matrix('general')),4694**2)
        self.assertEqual(len(e.matrix('finite')),4694**2)
    def test_model_class_separator(self):
        self.assertFalse(e.query(63,1692,'general')['truth'])
        self.assertTrue(e.query(63,1692,'finite')['truth'])
    def test_unknown_is_not_false(self):
        for a,b in [(677,255),(2910,47)]:
            self.assertIsNone(e.query(a,b,'finite')['truth'])
    def test_no_conjecture_import(self):
        self.assertTrue(all('?' not in p['kind'] for scope in ('general','finite') for p in e.entries(scope)))
    def test_explicit_reference_is_not_receiver(self):
        q=e.query(4,3)
        self.assertTrue(q['direct_source_entries'])
        self.assertFalse(q['native_binding'])
        self.assertFalse(q['local_lean_replayed'])
    def test_countermodel_not_just_status(self):
        r=e.countermodel([[0,2,1],[2,1,0],[1,0,2]],3,4512)
        self.assertTrue(r['valid_countermodel'])
        self.assertNotEqual(r['counterexample']['lhs'],r['counterexample']['rhs'])
    def test_strict_query(self):
        for x in [True,0,4695,'4']:
            with self.assertRaises(ValueError):e.query(x,3)
        with self.assertRaises(ValueError):e.query(4,3,'rings')
        with self.assertRaises(ValueError):e.service({'premise':4,'conclusion':3,'model_class':'general','cast':'Hodge'})
    def test_closed_table(self):
        for t in [[[0,1],[1,2]],[[True]],[[0],[0]]]:
            with self.assertRaises(ValueError):e.countermodel(t,3,4512)
    def test_no_native_full_import(self):
        self.assertEqual(e.manifest()['automatic_promotions'],0)
        self.assertEqual(e.manifest()['matrix_entries_per_scope'],22033636)

if __name__=='__main__':unittest.main()
