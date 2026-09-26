import json
import unittest

from theory274_search import DESIGN, build_case, control_query, control_rows, mount
from atlas_search_driver_v2 import SearchRecordV2
from atlas_search_driver_v3 import CoherentAdaptiveAtlasSearchDriver, CoherentAdapterRegistry


class Theory274SearchTests(unittest.TestCase):
    def test_same_query_contract(self):
        design = json.loads(DESIGN.read_text())
        for question in design["questions"]:
            query, overlay, adapters = build_case(question, design["budget"])
            self.assertEqual(len(query["channels"]), 2)
            self.assertEqual(query["adaptive_axes"], [])
            self.assertEqual(query["relaxable_axes"], ["receiver"])
            self.assertTrue(overlay)
            self.assertTrue(all(a["axis"] == "receiver" for a in adapters))

    def test_hard_axes_never_repair(self):
        driver = object.__new__(CoherentAdaptiveAtlasSearchDriver)
        driver.registry = CoherentAdapterRegistry([])
        query = control_query()
        for axis, wrong in (("authority", "proved"), ("quantifier", "universal")):
            row = control_rows()[1]
            row["fiber"][axis] = wrong
            record = driver._overlay_record(row)
            self.assertFalse(driver._repair(record, query)["admissible"])

    def test_guard_provenance_can_exclude_false_positive(self):
        driver = object.__new__(CoherentAdaptiveAtlasSearchDriver)
        record = driver._overlay_record({"id": "x", "name": "other",
                                        "guards": ["completion not supplied"], "features": []})
        self.assertIn("completion", record.guard_tokens)
        self.assertNotIn("completion", record.label_tokens | record.feature_tokens | record.route_tokens)


if __name__ == "__main__":
    unittest.main()
