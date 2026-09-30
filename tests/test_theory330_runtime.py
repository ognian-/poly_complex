"""Actual supplied service boundaries and retained parent runtime."""
import unittest
from copy import deepcopy
from unittest.mock import patch
from theory330_services import verify,geometry,metric,DEPENDENCY_PATH
from theory330_interfaces import engine,SPECS
from theory330_probe import fixtures
from theory257_adjudication import ROOT

class Runtime(unittest.TestCase):
    def test_current_counts_and_inherited_rules(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(300,312))
        p=engine([],include_new=False)
        self.assertEqual((len(p._rules),len(p._interfaces)),(295,307))
        self.assertTrue(set(p._rules)<=set(e._rules))
    def test_exact_services_and_no_aliasing(self):
        verify()
        for (_,_,_,f),p in zip(SPECS,fixtures()):
            original=deepcopy(p);result=f(p)
            self.assertEqual(p,original)
            if 'automatic_promotions' in result:self.assertEqual(result['automatic_promotions'],0)
            else:
                self.assertTrue(result['accepted'])
                self.assertEqual(result['analysis']['automatic_promotions'],0)
            with self.assertRaises(ValueError):f({**p,'global_promotion':True})
    def test_manifest_drift_rejected(self):
        import theory330_services as s
        with patch.object(s,'DEPENDENCY_SHA','0'*64):
            with self.assertRaises(ValueError):geometry(fixtures()[0])
    def test_inherited_dependency_drift_rejected(self):
        import theory330_services as s
        old=s.file_sha
        with patch.object(s,'file_sha',side_effect=lambda p:'0'*64 if str(p).endswith('theory329_work2.py') else old(p)):
            with self.assertRaises(ValueError):geometry(fixtures()[0])
    def test_literal_goal_and_old_promotion_rejected(self):
        p=fixtures()[0];r=geometry(p);p['cycle_coefficients'][0]='8'
        self.assertEqual(r['cycle_action'][0],'-1')
        for v in [None,[],True,{'mode':'bogus'}]:
            with self.assertRaises((ValueError,TypeError)):geometry(v)
if __name__=='__main__':unittest.main()
