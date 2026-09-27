"""The supplied example's independent goal must match its declared interface."""
import json
import unittest
from copy import deepcopy
from theory257_adjudication import ROOT
from theory284_native import engine


class EndpointFixtureTests(unittest.TestCase):
    def test_literal_goal_contract(self):
        def read(name):
            return json.loads((ROOT/'search-examples'/('t284-frame-'+name+'.json')).read_text())
        translated=engine(read('inputs')).translate(read('request'))
        self.assertEqual(translated['status'],'bound')
        self.assertEqual(translated['checker_calls'],0)
        self.assertEqual(translated['goal'],read('goal'))
        old=deepcopy(read('goal')); old['accepted_statuses']=['constructed']
        self.assertNotEqual(translated['goal'],old)


if __name__ == '__main__': unittest.main()
