import importlib
import unittest
from copy import deepcopy
from theory341_interfaces import SPECS, engine
from theory303_probe import example_payloads


class Boundaries(unittest.TestCase):
    def test_inventory(self):
        e = engine([])
        self.assertEqual((len(e._rules), len(e._interfaces)), (335, 347))

    def test_literals(self):
        for family, row in zip(('overlap', 'pole', 'uniform'), SPECS):
            p = importlib.import_module('theory341_'+family).fixture()
            before = deepcopy(p)
            given, request, goal = example_payloads((family, *row[:3], p))
            e = engine(given)
            self.assertEqual(e.translate(request)['goal'], goal)
            r = e.execute(e.plan(goal), goal=goal, reviewer='root',
                          evidence='reviewed actual receiver', checker_budget=1)
            self.assertEqual(r['status'], 'constructed')
            self.assertEqual(r['checker_calls'], 1)
            self.assertEqual(p, before)

    def test_global_cast(self):
        for family, row in zip(('overlap', 'pole', 'uniform'), SPECS):
            p = importlib.import_module('theory341_'+family).fixture()
            p['promote_to_global_theorem'] = True
            given, _, goal = example_payloads((family, *row[:3], p))
            e = engine(given)
            self.assertEqual(e.execute(e.plan(goal), goal=goal, reviewer='root',
                                      evidence='hostile', checker_budget=1)['status'], 'no-certificate')

    def test_budget(self):
        p = importlib.import_module('theory341_uniform').fixture()
        given, _, goal = example_payloads(('uniform', *SPECS[2][:3], p))
        e = engine(given)
        self.assertEqual(e.execute(e.plan(goal), goal=goal, reviewer='root',
                                  evidence='budget', checker_budget=0)['status'], 'budget-stop')


if __name__ == '__main__':
    unittest.main()
