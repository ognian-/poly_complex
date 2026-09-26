import unittest
from theory258_constructors import GuardError
from theory277_native import weighted_root,engine

class WeightedNativeTests(unittest.TestCase):
    def test_equal_cover_different_group_moments(self):
        rows=[weighted_root([{'weights':w,'N':3,'coefficient':'Z'}])
              for w in [[2,2,2],[3,2,1],[4,1,1]]]
        self.assertTrue(all(r['status']=='constructed' for r in rows))
        vals=[r['value'] for r in rows]
        self.assertEqual([r['pdet'] for r in vals],['531441']*3)
        self.assertEqual([r['group_trace_first_moment'] for r in vals],[90,120,168])
        self.assertEqual([r['finite_normalized_first_moment'] for r in vals],[162]*3)
        self.assertTrue(all(not r['analytic_law_proved_by_this_execution'] for r in vals))
    def test_guards(self):
        for patch in [{'weights':[True,1,1]},{'weights':[0,1,1]},
                      {'weights':[7,1,1]},{'N':6},{'N':True},{'coefficient':'Q'},
                      {'weights':['2',1,1]},{'extra':1}]:
            p={'weights':[2,1,1],'N':3,'coefficient':'Z'};p.update(patch)
            with self.assertRaises(GuardError):weighted_root([p])
    def test_explicit_engine_growth_only(self):
        e=engine([])
        self.assertEqual((len(e._rules),len(e._interfaces)),(80,86))
        self.assertIn('weighted-root-exact',e._rules)

if __name__=='__main__':unittest.main()
