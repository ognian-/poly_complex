import json
import unittest

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdapterRegistry
from theory274_search import control_query, control_rows
from theory275_search import DESIGN, RoleContentDriver, positive


class RoleContentTests(unittest.TestCase):
    def fixture(self):
        driver = object.__new__(RoleContentDriver)
        driver.repaired = True
        driver.registry = CoherentAdapterRegistry([])
        driver.roles = [{"name": "alpha", "positive_tokens": ["alpha"]},
                        {"name": "beta", "positive_tokens": ["beta"]}]
        driver.overlay_role = 0
        driver.overlay = {}
        driver._record_cache = {}
        rows = [{"id": "a", "name": "alpha", "features": ["alpha"]},
                {"id": "b", "name": "beta", "features": ["beta"]},
                {"id": "o", "name": "alpha beta", "features": ["alpha beta"]}]
        records = [driver._overlay_record(row) for row in rows]
        driver._record_cache = {row.id: row for row in records}
        driver.overlay = {"o": records[2]}
        query = AtlasSearchQueryV3.from_dict({"name": "ordered-role-fixture", "channels": [["alpha"], ["beta"]],
                                             "required_tokens": ["alpha", "beta"],
                                             "top_per_channel": 2, "beam_width": 4})
        return driver, records, query

    def test_denial_does_not_fill_content(self):
        driver, _, query = self.fixture()
        row = driver._overlay_record({"id": "denial", "name": "other", "guards": ["alpha beta not supplied"]})
        out = driver._candidate([row], query)
        self.assertEqual(out["matched"], [])
        self.assertEqual(out["guard_only_matched"], ["alpha", "beta"])
        self.assertFalse(out["admissible"])

    def test_distinct_real_reserves_and_single_overlay_role(self):
        driver, records, query = self.fixture()
        pools = driver._rank_channels(records, query)
        self.assertEqual(pools[0][0], "a")
        self.assertEqual(pools[1][0], "b")
        self.assertIn("o", pools[0])
        self.assertNotIn("o", pools[1])
        joins = driver._joins(pools, query)
        self.assertEqual(joins[0]["ids"], ["a", "b"])
        self.assertTrue(joins[0]["all_non_overlay"])

    def test_order_is_not_quotiented(self):
        driver, _, query = self.fixture()
        driver.roles = [{"name": "source", "positive_tokens": ["alpha", "beta"]},
                        {"name": "target", "positive_tokens": ["alpha", "beta"]}]
        joins = driver._joins([["a", "b"], ["a", "b"]], query)
        self.assertEqual({tuple(row["ids"]) for row in joins}, {("a", "b"), ("b", "a")})
        self.assertNotEqual(joins[0]["ordered_roles"], joins[1]["ordered_roles"])

    def test_hard_axes_remain_hard(self):
        driver, _, _ = self.fixture()
        for axis, wrong in (("authority", "proved"), ("quantifier", "universal")):
            row = control_rows()[1]
            row["fiber"][axis] = wrong
            self.assertFalse(driver._repair(driver._overlay_record(row), control_query())["admissible"])
            with self.assertRaises(ValueError):
                CoherentAdapterRegistry([{"name": "bad", "axis": axis,
                                          "source": wrong, "target": "proposal", "cost": 1,
                                          "guard": "fixture", "residual": "fixture"}])

    def test_design_has_fresh_questions_and_equal_budget(self):
        design = json.loads(DESIGN.read_text())
        self.assertGreaterEqual(sum(q.get("new_question", False) for q in design["questions"]), 2)
        self.assertEqual(design["budget"]["top_per_channel"], 2)
        self.assertTrue(all(len(q["roles"]) == len(q["channels"]) == 2 for q in design["questions"]))


if __name__ == "__main__":
    unittest.main()
