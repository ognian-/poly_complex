"""Nonmutating successor preparation controls; no capture/opening is invoked."""
from pathlib import Path
from unittest.mock import patch
import ast,copy,importlib.util,unittest
P=Path(__file__).resolve().parent;spec=importlib.util.spec_from_file_location('successor_overlay',P/'transition_with_namespace_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Controls(unittest.TestCase):
 def test_all_authorized_successors_have_exact_twelve_engine_roles(self):
  for n in (396,397,398):
   with self.subTest(campaign=n):
    out=m.engine(n);self.assertEqual(len(out),12)
    for path,raw in out.items():self.assertTrue(path.startswith(f'campaign-code/theory{n}/'));ast.parse(raw)
    self.assertFalse(any(path.endswith('preflight_v3.py')or path.endswith('run_publication_v13.py')for path in out))
 def test_seven_unaffected_roles_are_byte_identical(self):
  for n in (396,397,398):
   old=m.original.engine(n);new=m.engine(n);shared=set(old)&set(new);self.assertEqual(len(shared),7)
   for p in shared:self.assertEqual(old[p],new[p])
 def test_future_runner_uses_repaired_versions(self):
  out=m.engine(396);driver=out['campaign-code/theory396/publication-prep/run_publication_v14.py'].decode();self.assertIn('from preflight_v4 import',driver)
  for name in ('publish_scoped_math_v9.py','assemble_records_v11.py','finalize_continuity_v6.py'):self.assertIn(name,driver)
 def test_future_namespace_is_packet_specific_and_not_precreated(self):
  out=m.engine(396);pre=out['campaign-code/theory396/publication-prep/preflight_v4.py'].decode();self.assertIn("D = 'campaign-code/theory396/'",pre);self.assertIn("BLIND_NAMESPACE=D+'publication-prep/blind-reference-namespace-v1.json'",pre);self.assertFalse(any(p.endswith('.json')for p in out))
 def test_historical_runtime_and_sort_identities_unchanged(self):
  pub=m.engine(396)['campaign-code/theory396/publication-prep/publish_scoped_math_v9.py'].decode();self.assertIn('apoly/policy_bound_search_393.py',pub);self.assertIn('WrittenReceiverSpecification390',pub)
 def test_campaign_tokens_are_simultaneous(self):self.assertEqual(m.translate_395('x=(394,395,396);s="Theory394 Theory395 Theory396 t395-record apoly/theory395_fixed.py"',396).strip(),'x=(395,396,397);s="Theory395 Theory396 Theory397 t396-record apoly/theory395_fixed.py"')
 def test_predecessor_and_goal_guards_are_exact_original_functions(self):
  functions={k:getattr(m.original.base,k)for k in ('capture','preview','state_gate','goal_gate','dynamic_counts','compact_successor')};base=m.configured_base()
  for k,v in functions.items():self.assertIs(getattr(base,k),v)
  self.assertIs(base.engine,m.engine)
 def test_wrong_campaigns_rejected(self):
  for n in (395,399,True,'396',396.0):
   with self.subTest(n=n),self.assertRaises(ValueError):m.engine(n)
 def test_stale_source_pin_rejected(self):
  manifest=copy.deepcopy(m.manifest);manifest['overlays'][0]['source']['bytes']+=1
  with patch.object(m,'manifest',manifest),self.assertRaises(ValueError):m.engine(396)
 def test_twelve_roles_do_not_imply_actual_campaign_opening(self):
  with patch.object(m.original.base,'capture',side_effect=AssertionError('capture forbidden')),patch.object(m.original.base,'preview',side_effect=AssertionError('preview forbidden')):self.assertEqual(len(m.engine(396)),12)
if __name__=='__main__':unittest.main(verbosity=2)
