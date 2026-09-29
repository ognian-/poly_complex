"""Focused new integration checks, no replay of historical campaign claims."""
import unittest
from unittest.mock import patch
from copy import deepcopy
import importlib
from theory324_interfaces import engine,SPECS
from theory324_services import verify

class NativeIntegration(unittest.TestCase):
 def test_rule_prefixes(self):
  e=engine([]);old=engine([],include_new=False)
  self.assertEqual((len(e._rules),len(e._interfaces)),(261,273))
  self.assertEqual((len(old._rules),len(old._interfaces)),(257,269))
  self.assertTrue(set(old._rules)<=set(e._rules))
 def test_services_match_receivers(self):
  for _,_,_,fn in SPECS:
   m=importlib.import_module('theory324_'+fn.__name__)
   expected=(m.analysis if fn.__name__=='rdic' else m.receive_packet)(m.fixture())
   self.assertEqual(fn(m.fixture()),expected)
 def test_literal_fields(self):
  for _,_,_,fn in SPECS:
   m=importlib.import_module('theory324_'+fn.__name__)
   with self.assertRaises(ValueError):fn({**m.fixture(),'asserted_theorem':True})
 def test_coefficient_guards(self):
  for _,_,_,fn in SPECS:
   m=importlib.import_module('theory324_'+fn.__name__)
   p=m.fixture();self.assertIn('coefficient',p)
   with self.assertRaises(ValueError):fn({**p,'coefficient':'F2'})
 def test_dependency_guard(self):
  verify()
  with patch('theory324_services.file_sha',return_value='0'*64):
   with self.assertRaises(ValueError):verify()
 def test_current_wrapper_frozen(self):
  import json
  from theory257_adjudication import ROOT
  rows=json.loads((ROOT/'theory324-runtime-dependencies.json').read_text())['pins']
  self.assertIn('apoly/theory324_live_search_current.py',{r['path'] for r in rows})
 def test_chart_separate_enforced_closure(self):
  from theory324_chart_guard import code_closure_status
  self.assertEqual(code_closure_status()['code_paths'],11)
