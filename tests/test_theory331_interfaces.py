import unittest
from copy import deepcopy
from theory331_interfaces import SPECS,engine
from theory331_services import verify
from theory303_probe import example_payloads

class BoundaryRealizationInterfaces(unittest.TestCase):
 def test_current_inventory_and_dependency_closure(self):
  verify();e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(305,317))
 def test_all_strict_supplied_operations(self):
  for n,i,o,fn in SPECS:
   p=__import__('theory331_'+fn.__name__).fixture();r=fn(p)
   self.assertEqual(type(r),dict);self.assertEqual(r.get('automatic_promotions',0),0)
 def test_bad_global_extra_rejected(self):
  for n,i,o,fn in SPECS:
   p=__import__('theory331_'+fn.__name__).fixture();p['promote_to_global_theorem']=True
   with self.assertRaises(ValueError):fn(p)
 def test_budget_and_native_execution(self):
  n,i,o,fn=SPECS[0];p=__import__('theory331_geometry').fixture()
  given,request,goal=example_payloads((fn.__name__,n,i,o,p),p);e=engine(given);plan=e.plan(goal)
  self.assertEqual(e.execute(plan,goal=goal,reviewer='test',evidence='fixture only',checker_budget=0)['status'],'budget-stop')
  self.assertEqual(e.execute(plan,goal=goal,reviewer='test',evidence='fixture only',checker_budget=1)['status'],'constructed')
 def test_copy_no_alias(self):
  p=__import__('theory331_work2').fixture();r=SPECS[1][3](p);snap=deepcopy(r)
  p['deck_map'][0]=99;self.assertEqual(r,snap)
 def test_current_configuration_not_historical(self):
  import json
  from theory257_adjudication import ROOT
  from theory331_live_search_current import CURRENT
  cfg=json.loads((ROOT/'search-current.json').read_text())
  self.assertEqual(cfg['data'],CURRENT);self.assertEqual(cfg['backend'],'theory331_live_search_current')

if __name__=='__main__':unittest.main()
