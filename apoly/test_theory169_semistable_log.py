#!/usr/bin/env python3
import unittest
from theory169_semistable_log import build_panel,jsonable

class Theory169SemistableLogTests(unittest.TestCase):
    def test_filtered_log_model(self):
        panel=jsonable(build_panel());self.assertEqual(panel["failures"],0)
        self.assertEqual(panel["log_Koszul"]["betti"],[2,4,2]);self.assertEqual(panel["diagonal"]["relative_complex_betti"],[0,2,2])

if __name__=="__main__":unittest.main()
