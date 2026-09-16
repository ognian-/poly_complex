#!/usr/bin/env python3
import unittest
from theory169_governance import build_panel

class Theory169GovernanceTests(unittest.TestCase):
    def test_freeze(self):
        panel=build_panel();self.assertEqual(panel["failures"],0);self.assertEqual(panel["scope"]["count"],160)
        self.assertEqual(len(panel["prospective_fixture"]["clients"]),12)
        self.assertGreater(len(set(panel["prospective_fixture"]["observer_costs"].values())),1)

if __name__=="__main__":unittest.main()
