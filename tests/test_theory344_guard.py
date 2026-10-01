import unittest
import theory342_pole as old
from theory344_inherited_guard import forcing

class CurrentBoundary(unittest.TestCase):
    def test_unbound_rotation_rejected_not_repaired_by_receipt(self):
        with self.assertRaisesRegex(ValueError,'no actual4D'):forcing(old.fixture('chart-isometry'))
    def test_valid_constant_pair_algebra_retained(self):
        r=forcing(old.fixture('force-basis'))['analysis']['result']
        self.assertFalse(r['inherited_chart_binding'])
        self.assertIn('historical_unbound_chart_claims',r)
        self.assertIn('same fixed actual4D',r['domain_transport'])
    def test_literal_guard(self):
        p=old.fixture('cutoff-residual');p['chart_translation'][0]=0.0
        with self.assertRaises(ValueError):forcing(p)
    def test_valid_cutoff_has_no_current_six_dimensional_chart_claim(self):
        r=forcing(old.fixture('cutoff-residual'))['analysis']['result']
        self.assertNotIn('isometry_det',r)
        self.assertNotIn('translation',r)
        self.assertEqual(len(r['historical_unbound_chart_claims']['translation']),6)
        self.assertIn('deltaOmega',r['cutoff_measure_residual'])
        self.assertIn('withheld',r['authority'])
    def test_current_engine_refuses_native_rotation_in_both_extension_modes(self):
        from theory344_interfaces import engine
        from theory303_probe import example_payloads
        from theory342_interfaces import SPECS
        row=next(r for r in SPECS if r[0]=='forcing-covariance')
        given,question,target=example_payloads(('guard',row[0],row[1],row[2],old.fixture('chart-isometry')))
        for enabled in (True,False):
            e=engine(given,include_new=enabled)
            self.assertEqual(e._rules[row[0]].contract_id,'T344-inherited4D-chart-boundary-v1')
            self.assertIn('apoly/theory344_inherited_guard.py',e._pins)
            self.assertEqual(e.translate(question)['goal'],target)
            outcome=e.execute(e.plan(target),goal=target,reviewer='Theory344 main',evidence='actual4D boundary',checker_budget=1)
            self.assertEqual(outcome['status'],'no-certificate')
    def test_current_engine_retains_actual_force_pair_algebra(self):
        from theory344_interfaces import engine
        from theory303_probe import example_payloads
        from theory342_interfaces import SPECS
        row=next(r for r in SPECS if r[0]=='forcing-covariance')
        given,question,target=example_payloads(('basis',row[0],row[1],row[2],old.fixture('force-basis')))
        e=engine(given)
        outcome=e.execute(e.plan(target),goal=target,reviewer='Theory344 main',evidence='fixed4D force pair',checker_budget=1)
        self.assertEqual(outcome['status'],'constructed')

if __name__=='__main__':unittest.main()
