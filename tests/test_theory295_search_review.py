"""Independent guarded-service and inherited-contract regression review."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction
import unittest
from unittest.mock import patch

import theory294_native as old
from theory294_live_search_current import CURRENT as BASE
import theory295_native as current
import theory295_live_search_current as facade
from theory295_search_check import fixtures


class SearchBoundaryReview(unittest.TestCase):
    def test_inherited_contracts_once_and_exact_predecessor_mode(self):
        rules, interfaces, _ = current.inherited_declarations()
        self.assertTrue(all(n == 1 for n in Counter(r.name for r in rules+current.OLD_RULES+current.RULES).values()))
        self.assertTrue(all(n == 1 for n in Counter(i.name for i in interfaces+current.OLD_INTERFACES+current.INTERFACES).values()))
        previous, disabled, enabled = old.engine([]), current.engine([], include_new=False), current.engine([])
        self.assertEqual(previous._rules_digest, disabled._rules_digest)
        self.assertEqual(set(enabled._rules)-set(previous._rules), {r.name for r in current.RULES})
        for rule in old.RULES:
            self.assertEqual(enabled._rules[rule.name].contract_id, rule.contract_id)

    def test_no_expression_parser_or_inexact_numbers(self):
        base = fixtures()[0][4]
        for bad in (True, 1.0, "1e2", "1+2", '__import__("os")', "sqrt(2)", "1/0", "9"*25, Fraction(1, 2), {"n": 1}):
            value = deepcopy(base)
            value["boundary_matrix"][0][0] = bad
            with self.subTest(value=bad), self.assertRaises(ValueError):
                current.lattice_service(value)

    def test_matrix_and_integrality_guards(self):
        base = fixtures()[0][4]
        for bad in ([], [[]], [[1], [1, 2]], [[1]]*9, [[1]*9]):
            value = deepcopy(base)
            value["boundary_matrix"] = bad
            with self.subTest(matrix=bad), self.assertRaises(ValueError):
                current.lattice_service(value)
        for key, bad in (("coefficient", "Q"), ("receiver", "directed-native-pasting"),
                         ("target", [[1, 2], [3, 4]]), ("target", [["1/2"], [-1]])):
            value = deepcopy(base)
            value[key] = bad
            with self.subTest(field=key), self.assertRaises(ValueError):
                current.lattice_service(value)
        answer = current.lattice_service(base)
        self.assertTrue(answer["rational_chain_exists"])
        self.assertFalse(answer["integral_chain_exists"])
        self.assertFalse(answer["native_directed_pasting_inferred"])

    def test_collision_requires_both_compact_r_bounds(self):
        base = fixtures()[1][4]
        self.assertIn("r1", current.collision_service(base)["input"])
        for key, bad in (("r1", "1/2"), ("r1", "1e999"), ("r1", True),
                         ("eta", 0.1), ("shift", "1/2"), ("shift", "1/20"),
                         ("v1", 0), ("r0", -1), ("receiver", "subfactor-tube-trace")):
            value = deepcopy(base)
            value[key] = bad
            with self.subTest(field=key, value=bad), self.assertRaises(ValueError):
                current.collision_service(value)
        value = deepcopy(base)
        value.pop("r1")
        with self.assertRaises(ValueError):
            current.collision_service(value)

    def test_native_constructors_preserve_inner_residual(self):
        for tag, name, input_type, _, value in fixtures():
            engine = current.engine([{"id": "input", "type": input_type, "value": value}])
            goal = engine.translate({"interface": name, "inputs": ["input"]})["goal"]
            result = engine.execute(engine.plan(goal), goal=goal, reviewer="independent regression review",
                                    evidence="bounded literal receiver with retained theorem guards", checker_budget=1)
            self.assertEqual(result["status"], "constructed")
            self.assertEqual(result["checker_calls"], 1)
            if tag == "lattice":
                self.assertFalse(result["result"]["integral_chain_exists"])

    def test_facade_constructs_one_native_engine_and_closes(self):
        calls = []
        original = facade.engine

        def counted(*args, **kwargs):
            calls.append(1)
            return original(*args, **kwargs)

        # Explicit frozen T294 data is intentional: publication of T295 data
        # is a separate parent integration check, not assumed by this test.
        with patch.object(facade, "engine", side_effect=counted):
            live = facade.AtlasObjectBoundSearch(use_catalogue=False, config=BASE)
            self.assertEqual(len(calls), 1)
            self.assertFalse(live.source_materialized)
            live.verify()
            live.close()
            with self.assertRaises(ValueError):
                live.verify()


if __name__ == "__main__":
    unittest.main(verbosity=2)
