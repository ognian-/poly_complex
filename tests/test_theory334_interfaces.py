"""Literal receiver, goal, budget and authority boundaries."""
import importlib
import unittest
from copy import deepcopy
from theory334_interfaces import SPECS,engine
from theory303_probe import example_payloads

class Boundaries(unittest.TestCase):
    def test_inventory(self):
        e=engine([])
        self.assertEqual((len(e._rules),len(e._interfaces)),(314,326))

    def test_native_literals(self):
        for family,row in zip(('overlap','pole','uniform'),SPECS):
            p=importlib.import_module('theory334_'+family).fixture();before=deepcopy(p)
            g,r,goal=example_payloads((family,*row[:3],p));e=engine(g)
            self.assertEqual(e.translate(r)['goal'],goal)
            ans=e.execute(e.plan(goal),goal=goal,reviewer='main',evidence='local argument',checker_budget=1)
            self.assertEqual(ans['status'],'constructed');self.assertEqual(ans['checker_calls'],1)
            self.assertEqual(p,before)

    def test_global_cast_rejected(self):
        for family,row in zip(('overlap','pole','uniform'),SPECS):
            p=importlib.import_module('theory334_'+family).fixture();p['promote_to_global_theorem']=True
            g,_,goal=example_payloads((family,*row[:3],p));e=engine(g)
            self.assertEqual(e.execute(e.plan(goal),goal=goal,reviewer='main',evidence='hostile',checker_budget=1)['status'],'no-certificate')

    def test_budget(self):
        p=importlib.import_module('theory334_pole').fixture()
        g,_,goal=example_payloads(('pole',*SPECS[1][:3],p));e=engine(g)
        self.assertEqual(e.execute(e.plan(goal),goal=goal,reviewer='main',evidence='budget',checker_budget=0)['status'],'budget-stop')

if __name__=='__main__':unittest.main()
