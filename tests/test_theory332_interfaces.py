"""Actual wrapper copy, goal, budget and hard-guard boundaries."""
import importlib
import unittest
from copy import deepcopy
from theory332_interfaces import SPECS,engine
from theory303_probe import example_payloads

class Boundaries(unittest.TestCase):
    def test_inventory(self):
        e=engine([])
        self.assertEqual((len(e._rules),len(e._interfaces)),(308,320))

    def test_supplied_execute_and_no_mutation(self):
        for f,name,ins,out in [('overlap',*SPECS[0][:3]),('pole',*SPECS[1][:3]),('uniform',*SPECS[2][:3])]:
            m=importlib.import_module('theory332_'+f);p=m.fixture();before=deepcopy(p)
            g,r,goal=example_payloads((f,name,ins,out,p));e=engine(g)
            self.assertEqual(e.translate(r)['goal'],goal)
            result=e.execute(e.plan(goal),goal=goal,reviewer='main',evidence='actual literal proof',checker_budget=1)
            self.assertEqual(result['status'],'constructed');self.assertEqual(result['checker_calls'],1)
            self.assertEqual(p,before)

    def test_global_cast_rejected(self):
        for family,row in zip(('overlap','pole','uniform'),SPECS):
            p=importlib.import_module('theory332_'+family).fixture();p['promote_to_global_theorem']=True
            g,_,goal=example_payloads((family,*row[:3],p));e=engine(g)
            result=e.execute(e.plan(goal),goal=goal,reviewer='main',evidence='hostile',checker_budget=1)
            self.assertEqual(result['status'],'no-certificate')

    def test_zero_budget(self):
        p=importlib.import_module('theory332_pole').fixture()
        g,_,goal=example_payloads(('pole',*SPECS[1][:3],p));e=engine(g)
        result=e.execute(e.plan(goal),goal=goal,reviewer='main',evidence='budget',checker_budget=0)
        self.assertEqual(result['status'],'budget-stop')

if __name__=='__main__':unittest.main()
