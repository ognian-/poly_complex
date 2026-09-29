from copy import deepcopy
import importlib
import unittest
from unittest.mock import patch
import theory323_services as services
import theory323_interfaces as native
import theory322_interfaces as parent
from theory303_probe import example_payloads

class NativeTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.mods={f.__name__:importlib.import_module('theory323_'+f.__name__) for _,_,_,f in native.SPECS}
 def test_literal_purity(self):
  for m in self.mods.values():
   p=m.fixture();r=m.receive_packet(p)
   self.assertEqual(p,m.fixture());self.assertEqual(r['input'],p);self.assertEqual(r['automatic_promotions'],0)
 def test_unknown_fields(self):
  for m in self.mods.values():
   with self.assertRaises(ValueError):m.receive_packet({**m.fixture(),'asserted_theorem':True})
 def test_wrong_coefficient(self):
  for m in self.mods.values():
   with self.assertRaises(ValueError):m.receive_packet({**m.fixture(),'coefficient':'F2'})
 def test_missing_fields(self):
  for m in self.mods.values():
   for k in m.fixture():
    p=m.fixture();p.pop(k)
    with self.assertRaises(ValueError):m.receive_packet(p)
 def test_no_implicit_benchmark_discharge(self):
  h=self.mods['hodge'];self.assertFalse(h.receive_packet(h.fixture())['native_octic_map_supplied'])
  self.assertFalse(h.receive_packet(h.fixture('detector'))['regulator_nonzero_at_supplied_parameter_certified'])
  f=self.mods['fold'];self.assertTrue(f.receive_packet(f.fixture())['inherited_filtered_quasiisomorphism_obstructed'])
 def test_negative_specialization(self):
  m=self.mods['specialization'];p=m.fixture();r=m.receive_packet(p)
  self.assertFalse(r['same_length_implies_same_algebra']);self.assertFalse(r['trace_or_metric_canonical'])
  self.assertEqual(m.receive_packet({**p,'parameter':'0'})['fibre_kernel_trace'],'2/3')
 def test_execution_and_budget(self):
  for n,i,o,fn in native.SPECS:
   p=self.mods[fn.__name__].fixture();data=(fn.__name__,n,i,o,p)
   given,request,goal=example_payloads(data,p);e=native.engine(given)
   self.assertEqual(e.translate(request)['goal'],goal)
   plan=e.plan(goal)
   self.assertEqual(e.execute(plan,goal=goal,reviewer='tests',evidence='literal',checker_budget=1)['status'],'constructed')
  e=native.engine(given);self.assertEqual(e.execute(e.plan(goal),goal=goal,reviewer='tests',evidence='literal',checker_budget=0)['status'],'budget-stop')
 def test_parent_rules_and_pins(self):
  a=parent.engine([]);b=native.engine([])
  self.assertEqual((len(b._rules),len(b._interfaces)),(257,269))
  for k,v in a._rules.items():self.assertEqual(v,b._rules[k])
  for k,v in a._interfaces.items():self.assertEqual(v,b._interfaces[k])
  for k,v in parent.pins().items():self.assertEqual(v,native.pins()[k])
 def test_closure_guard(self):
  with patch.object(services,'DEPENDENCY_SHA','0'*64):
   with self.assertRaises(ValueError):services.specialization(self.mods['specialization'].fixture())
 def test_result_copies(self):
  m=self.mods['specialization'];r=services.specialization(m.fixture());r['A'][0][0]='wrong'
  self.assertEqual(services.specialization(m.fixture())['A'][0][0],'0')
if __name__=='__main__':unittest.main()
