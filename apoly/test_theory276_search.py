import json
import unittest

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdapterRegistry
from theory276_search import MixedArityDriver, DESIGN, portfolio, request


class MixedArityTests(unittest.TestCase):
    def fixture(self, costs=(), cap=2):
        driver = object.__new__(MixedArityDriver)
        driver.policy = "mixed-arity"
        driver.repaired = True
        driver.overlay = {}
        driver.overlay_role = 0
        driver.roles = [{"name": word, "positive_tokens": [word]} for word in ("alpha", "beta", "gamma")]
        adapters = [{"name": f"a{i}", "axis": "receiver", "source": f"s{i}",
                     "target": "target", "cost": cost, "guard": "synthetic directed comparison",
                     "residual": "not a native map"} for i, cost in enumerate(costs)]
        driver.registry = CoherentAdapterRegistry(adapters)
        records = [driver._overlay_record({"id": word, "name": word,
                                           "fiber": {"receiver": f"s{i}" if i < len(costs) else "target",
                                                     "authority": "proposal", "quantifier": "finite"}})
                   for i, word in enumerate(("alpha", "beta", "gamma"))]
        driver._record_cache = {row.id: row for row in records}
        query = AtlasSearchQueryV3.from_dict({"name": "synthetic-controls",
                   "channels": [["alpha"], ["beta"], ["gamma"]], "required_tokens": ["alpha", "beta", "gamma"],
                   "axes": {"receiver": "target", "authority": "proposal", "quantifier": "finite"},
                   "relaxable_axes": ["receiver"], "max_adapter_cost": cap, "max_adapter_hops": 1,
                   "beam_width": 4, "top_per_channel": 2, "max_inputs": 3})
        return driver, records, query

    def test_unary_and_three_arities_preserved(self):
        driver, records, query = self.fixture()
        got = driver._joins([["alpha"], ["beta"], ["gamma"]], query)
        self.assertEqual([row["arity"] for row in got[:3]], [1, 2, 3])
        driver._joins([["alpha"], [], []], query)
        self.assertEqual(driver.join_trace["attempted"][0]["ids"], ["alpha"])

    def test_order_distinct_not_quotiented(self):
        driver, records, query = self.fixture()
        driver._joins([["alpha", "beta"], ["alpha", "beta"], []], query)
        attempted = driver.join_trace["attempted"]
        pairs = {tuple(r["ids"]) for r in attempted if r["arity"] == 2}
        self.assertEqual(pairs, {("alpha", "beta"), ("beta", "alpha")})
        self.assertTrue(driver.join_trace["excluded"])

    def test_binary_aggregate_overflow(self):
        driver, rows, query = self.fixture([2, 2])
        self.assertTrue(all(driver._repair(r, query)["admissible"] for r in rows))
        candidate = driver._candidate(rows[:2], query)
        self.assertFalse(candidate["admissible"])
        self.assertIn("aggregate-adapter-cost", [x["reason"] for x in candidate["forbidden"]])
        driver.policy = "t275-matched"
        self.assertTrue(driver._candidate(rows[:2], query)["admissible"])

    def test_ternary_aggregate_boundary(self):
        driver, rows, query = self.fixture([1, 1, 1])
        self.assertTrue(driver._candidate(rows[:2], query)["admissible"])
        self.assertFalse(driver._candidate(rows, query)["admissible"])

    def test_authority_quantifier_hard(self):
        driver, rows, query = self.fixture()
        for axis in ("authority", "quantifier"):
            original = rows[0].axes[axis]
            rows[0].axes[axis] = "wrong"
            self.assertFalse(driver._candidate(rows[:1], query)["admissible"])
            rows[0].axes[axis] = original
            with self.assertRaises(ValueError):
                CoherentAdapterRegistry([{"name": "bad", "axis": axis, "source": "wrong",
                    "target": original, "cost": 0, "guard": "fixture", "residual": "fixture"}])

    def test_guard_only_and_positive_denial_limitation(self):
        driver, rows, query = self.fixture()
        axes = rows[0].axes
        guard = driver._overlay_record({"id": "guard", "name": "unrelated", "fiber": axes,
                                        "guards": ["alpha beta gamma not supplied"]})
        self.assertFalse(driver._candidate([guard], query)["admissible"])
        denial = driver._overlay_record({"id": "denial", "name": "alpha is not supplied", "fiber": axes})
        out = driver._candidate([denial], query)
        self.assertTrue(out["admissible"])
        self.assertEqual(out["missing"], ["beta", "gamma"])
        self.assertEqual(out["role_content"]["tier"], "role-partial")

    def test_unary_multi_role_not_all_tokens(self):
        driver, rows, query = self.fixture()
        driver.roles = [{"name": "first", "positive_tokens": ["alpha", "absent"]},
                        {"name": "second", "positive_tokens": ["alpha", "other"]}]
        out = driver._candidate(rows[:1], query)
        self.assertEqual(out["role_content"]["tier"], "role-complete")
        self.assertEqual(out["missing"], ["beta", "gamma"])
        self.assertFalse(out["native_execution_authority"])

    def test_design_equal_budgets_and_six_fresh(self):
        design = json.loads(DESIGN.read_text())
        self.assertEqual(sum(q["fresh"] for q in design["questions"]), 6)
        for question in design["questions"]:
            self.assertEqual(len(question["roles"]), len(question["channels"]))
            req = request(question, design["budget"])
            self.assertEqual(req["beam_width"], 4)
            self.assertEqual(req["max_inputs"], 3)
            self.assertEqual(req["axes"], {})

    def test_current_static_score_dispatch(self):
        driver, rows, query = self.fixture()
        driver.policy = "current-v3"
        self.assertEqual(driver._token_score(rows[0], query), 7)


if __name__ == "__main__":
    unittest.main()
