"""Literal receivers and runtime guards, not a proof oracle for their geometry."""
from copy import deepcopy
import importlib
import json
import unittest
from unittest.mock import patch
import theory322_services as services
import theory322_interfaces as native
import theory321_interfaces as parent
from theory257_adjudication import ROOT
from theory303_probe import example_payloads

class NativeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mods={f.__name__:importlib.import_module('theory322_'+f.__name__) for _,_,_,f in native.SPECS}
    def test_literals(self):
        for mod in self.mods.values():
            p=mod.fixture();a=mod.receive_packet(p)
            self.assertEqual(a['input'],p);self.assertEqual(a['automatic_promotions'],0)
            self.assertEqual(p,mod.fixture())
    def test_unknown_fields(self):
        for mod in self.mods.values():
            with self.assertRaises(ValueError):mod.receive_packet({**mod.fixture(),'asserted_theorem':True})
    def test_missing_fields(self):
        for mod in self.mods.values():
            for key in mod.fixture():
                p=mod.fixture();p.pop(key)
                with self.assertRaises(ValueError):mod.receive_packet(p)
    def test_wrong_receiver(self):
        for mod in self.mods.values():
            with self.assertRaises(ValueError):mod.receive_packet({**mod.fixture(),'receiver':'unbound'})
    def test_non_dictionary(self):
        for mod in self.mods.values():
            for bad in (None,[],True,0,'source'):
                with self.assertRaises(ValueError):mod.receive_packet(bad)
    def test_higher_cycle_authority(self):
        mod=self.mods['hodge'];a=mod.receive_packet(mod.fixture('higher'))
        self.assertFalse(a['regulator_nonzero_at_supplied_parameter_certified'])
        self.assertFalse(a['numeric_generality_test_available'])
    def test_specialization_negative_results(self):
        mod=self.mods['specialization'];a=mod.receive_packet(mod.fixture())
        for k in ('weak_convergence_preserves_kernel','evaluation_metric_extends_positively_at_zero',
                  'universal_nearby_cycle_functor','atom_inferred_without_measure'):
            self.assertFalse(a[k])
    def test_quadric_not_octic(self):
        mod=self.mods['hodge'];a=mod.receive_packet(mod.fixture())
        self.assertFalse(a['native_octic_map_supplied']);self.assertFalse(a['Weil_receiver_supplied'])
    def require_frozen(self):
        if services.DEPENDENCY_SHA=='PENDING': self.skipTest('new mathematical closure not frozen yet')
    def run_native(self,row,budget=1):
        n,ins,out,fn=row;p=self.mods[fn.__name__].fixture()
        data=(fn.__name__,n,ins,out,p);given,request,goal=example_payloads(data,p)
        e=native.engine(given);self.assertEqual(e.translate(request)['goal'],goal)
        plan=e.plan(goal)
        return e.execute(plan,goal=goal,reviewer='Theory322 tests',evidence='literal receiver',checker_budget=budget)
    def test_all_native_execution(self):
        self.require_frozen()
        for row in native.SPECS:self.assertEqual(self.run_native(row)['status'],'constructed')
    def test_zero_budget(self):
        self.require_frozen();self.assertEqual(self.run_native(native.SPECS[0],0)['status'],'budget-stop')
    def test_counts_and_old_rules(self):
        self.require_frozen();old=parent.engine([]);new=native.engine([])
        self.assertEqual((len(new._rules),len(new._interfaces)),(253,265))
        self.assertTrue(set(old._rules)<=set(new._rules));self.assertTrue(set(old._interfaces)<=set(new._interfaces))
        for k in old._rules:self.assertEqual(old._rules[k],new._rules[k])
        for k in old._interfaces:self.assertEqual(old._interfaces[k],new._interfaces[k])
    def test_prior_source_pins(self):
        self.require_frozen();old=parent.pins();new=native.pins()
        self.assertTrue(all(new[k]==v for k,v in old.items()))
    def test_changed_closure_rejected(self):
        self.require_frozen()
        with patch.object(services,'DEPENDENCY_SHA','0'*64):
            with self.assertRaises(ValueError):services.specialization(self.mods['specialization'].fixture())
    def test_changed_dependency_rejected(self):
        self.require_frozen()
        old=services.file_sha
        with patch.object(services,'file_sha',lambda p:'0'*64 if p.name=='theory322_specialization.py' else old(p)):
            with self.assertRaises(ValueError):services.specialization(self.mods['specialization'].fixture())
    def test_warm_results_not_mutable(self):
        self.require_frozen();p=self.mods['specialization'].fixture()
        a=services.specialization(p);a['companion'][0][0]='wrong'
        self.assertEqual(services.specialization(p)['companion'][0][0],'0')

if __name__=='__main__':unittest.main()
