"""Actual strict literals, receiver translation, rejection and checker budgets."""
import importlib,unittest
from copy import deepcopy
from theory336_interfaces import SPECS,engine
from theory303_probe import example_payloads

class Boundaries(unittest.TestCase):
    def test_inventory(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(320,332))
    def test_native(self):
        for family,row in zip(('overlap','pole','uniform'),SPECS):
            p=importlib.import_module('theory336_'+family).fixture();before=deepcopy(p)
            given,req,goal=example_payloads((family,*row[:3],p));e=engine(given)
            self.assertEqual(e.translate(req)['goal'],goal)
            out=e.execute(e.plan(goal),goal=goal,reviewer='root',evidence='native written proof',checker_budget=1)
            self.assertEqual(out['status'],'constructed');self.assertEqual(out['checker_calls'],1)
            self.assertEqual(p,before)
    def test_global_cast(self):
        for family,row in zip(('overlap','pole','uniform'),SPECS):
            p=importlib.import_module('theory336_'+family).fixture();p['promote_to_global_theorem']=True
            given,_,goal=example_payloads((family,*row[:3],p));e=engine(given)
            self.assertEqual(e.execute(e.plan(goal),goal=goal,reviewer='root',evidence='hostile',checker_budget=1)['status'],'no-certificate')
    def test_budget(self):
        p=importlib.import_module('theory336_pole').fixture()
        given,_,goal=example_payloads(('pole',*SPECS[1][:3],p));e=engine(given)
        self.assertEqual(e.execute(e.plan(goal),goal=goal,reviewer='root',evidence='budget',checker_budget=0)['status'],'budget-stop')

if __name__=='__main__':unittest.main()
