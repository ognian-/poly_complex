"""Independent attacks on discovery, execution, caps, and CLI additions.

This suite does not edit production sources, populate catalogues, or publish
atlas evidence. Run with the repository's audited SymPy Python environment.
"""
from copy import deepcopy
from hashlib import sha256
import json
import io
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import atlas_search as cli
import theory269_search as native
from theory258_constructors import GuardError

ROOT = Path(__file__).resolve().parents[1]
AC_INPUT = {"source": [[-1], [1, 2]], "target": [[1], [2]],
            "atoms": 3, "peak": 5, "work": 20, "budget": 384}


def raw(oid, sort, value):
    return {"id": oid, "type": sort, "value": deepcopy(value)}


def execute_one(value, *, checker_budget=1, accepted=None):
    engine = native.engine([raw("ac", "OrientedACSearchInput", value)])
    goal = engine.bind("oriented-AC-search", ["ac"]).to_dict()
    if accepted is not None:
        goal["accepted_statuses"] = accepted
    packet = engine.plan(goal)
    return engine.execute(packet, goal=deepcopy(goal), reviewer="independent guard review",
                          evidence="explicit finite native caps and literal ordered target inspected",
                          checker_budget=checker_budget)


def occurrences(expression):
    if "object" in expression:
        return [expression["object"]]
    return [oid for child in expression["inputs"] for oid in occurrences(child)]


class IndependentNativeSearchTest(unittest.TestCase):
    def test_actual_multistep_macro_and_its_two_distinct_budgets(self):
        supplied = [raw("fan", "ToricResolutionInput", {"m": 2}),
                    raw("char", "ToricCharacterInput", {"character": [1, 0, 0, 1]})]
        engine = native.engine(supplied)
        expected = {"output_type": "ToricCentralMultiplicity", "label": "toric-central-multiplicity",
                    "accepted_statuses": ["constructed", "obstructed"], "alternatives": [
                        {"rule": "toric-central-multiplicity", "inputs": [
                            {"rule": "toric-interior-fan", "inputs": [{"object": "fan"}]},
                            {"object": "char"}]}]}
        rows = native.discover(engine, "ToricCentralMultiplicity")["requests"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["translation"]["goal"], expected)
        one_step = engine.search(expected, reviewer="independent", evidence="explicit two-step goal",
                                 max_steps=1, checker_budget=2)
        self.assertEqual(one_step["status"], "budget-stop")
        self.assertEqual(one_step["checker_calls"], 0)
        one_check = engine.search(expected, reviewer="independent", evidence="explicit two-step goal",
                                  max_steps=2, checker_budget=1)
        self.assertEqual(one_check["status"], "budget-stop")
        self.assertEqual(one_check["checker_calls"], 1)
        self.assertEqual(len(one_check["partial_constructions"]), 1)
        done = engine.search(expected, reviewer="independent", evidence="explicit two-step goal",
                             max_steps=2, checker_budget=2)
        self.assertEqual(done["status"], "constructed")
        self.assertEqual(done["checker_calls"], 2)
        self.assertTrue(done["result"]["reduced"])

    def test_discovery_never_executes_even_invalid_claimed_payload(self):
        engine = native.engine([raw("bad", "EndpointChartInput", {"block": "invented"})])
        with patch.object(native, "endpoint_chart", side_effect=AssertionError("discovery called checker")):
            found = native.discover(engine, "EndpointChartCertificate")
        self.assertEqual(found["checker_calls"], 0)
        self.assertEqual(found["requests"][0]["translation"]["status"], "bound")
        self.assertFalse(found["requests"][0]["payload_guards_checked"])
        goal = found["requests"][0]["translation"]["goal"]
        result = engine.search(goal, reviewer="independent", evidence="invalid payload hostile", checker_budget=1)
        self.assertEqual(result["status"], "no-certificate")
        self.assertEqual(result["events"][0]["result"]["status"], "rejected")
        self.assertIsNone(result["certificate"])

    def test_coinpositions_and_missing_position_debt(self):
        supplied = [raw("map-B", "FilteredMap", {}), raw("map-A", "FilteredMap", {}),
                    raw("rhs-Z", "GradedRHS", {}), raw("rhs-X", "GradedRHS", {}),
                    raw("rhs-Y", "GradedRHS", {})]
        result = native.discover(native.engine(supplied), "AffineFibre", 64)
        requests = [r for r in result["requests"] if r["request"]["interface"] == "filtered-fibre"]
        expected = [[a, b] for a in ("map-A", "map-B") for b in ("rhs-X", "rhs-Y", "rhs-Z")]
        self.assertEqual([r["request"]["inputs"] for r in requests], expected)
        for row in requests:
            self.assertEqual(occurrences(row["translation"]["goal"]["alternatives"][0]),
                             row["request"]["inputs"])
        missing = native.discover(native.engine(supplied[:2]), "AffineFibre")
        hole = next(h for h in missing["holes"] if h["interface"] == "filtered-fibre")
        self.assertEqual(hole["missing"], [{"position": 1, "sort": "GradedRHS"}])

    def test_repeated_occurrence_is_not_silently_distinct(self):
        supplied = [raw("p", "FiniteProfunctor", {}), raw("q", "FiniteProfunctor", {})]
        engine = native.engine(supplied)
        result = native.discover(engine, "Representability", 64)
        rows = [r for r in result["requests"] if r["request"]["interface"] == "composite-representability"]
        self.assertEqual([r["request"]["inputs"] for r in rows],
                         [["p", "p"], ["p", "q"], ["q", "p"], ["q", "q"]])
        self_same = rows[0]["translation"]["goal"]
        plan = engine.plan(self_same)
        self.assertEqual(plan["candidates"][0]["occurrences"], ["p", "p"])
        self.assertEqual(set(plan["input_bindings"]), {"p"})
        empty = native.discover(native.engine([]), "Representability")
        hole = next(h for h in empty["holes"] if h["interface"] == "composite-representability")
        self.assertEqual(hole["missing"], [{"position": 0, "sort": "FiniteProfunctor"},
                                          {"position": 1, "sort": "FiniteProfunctor"}])

    def test_deterministic_cap_retains_true_pre_cap_count(self):
        supplied = [raw(str(i), "EndpointChartInput", {}) for i in range(12)]
        engine = native.engine(supplied)
        full = native.discover(engine, "EndpointChartCertificate", 64)
        small = native.discover(engine, "EndpointChartCertificate", 3)
        self.assertEqual(small["sort_matching_combinations_before_cap"], 12)
        self.assertTrue(small["truncated"])
        self.assertEqual(small["requests"], full["requests"][:3])
        self.assertEqual([r["request"]["inputs"] for r in small["requests"]], [["0"], ["1"], ["10"]])
        self.assertFalse(full["truncated"])
        unknown = native.discover(engine, "UnregisteredProof")
        self.assertEqual(unknown["matched_interfaces"], [])
        self.assertEqual(unknown["checker_calls"], 0)

    def test_alias_ambiguity_is_visible_not_converted_to_a_binding(self):
        supplied = [raw("p", "EndpointChartInput", {}),
                    {**raw("q", "EndpointChartInput", {}), "names": ["p"]}]
        result = native.discover(native.engine(supplied), "EndpointChartCertificate")
        by_name = {r["request"]["inputs"][0]: r["translation"]["status"] for r in result["requests"]}
        self.assertEqual(by_name, {"p": "ambiguous-input", "q": "bound"})
        self.assertEqual(result["sort_matching_combinations_before_cap"], 2)

    def test_native_quota_and_outer_checker_quota_are_both_noncertificates(self):
        local_stop = execute_one({**AC_INPUT, "budget": 0})
        self.assertEqual(local_stop["status"], "budget-stop")
        self.assertEqual(local_stop["checker_calls"], 1)
        self.assertIsNone(local_stop["certificate"])
        event = local_stop["events"][0]["result"]
        self.assertEqual(event["status"], "budget-stop")
        self.assertEqual(event["value"]["status"], "budget_stop")
        self.assertEqual(event["value"]["online_native_calls"], 0)
        self.assertTrue(event["value"]["reopening"])
        outer_stop = execute_one(AC_INPUT, checker_budget=0)
        self.assertEqual(outer_stop["status"], "budget-stop")
        self.assertEqual(outer_stop["checker_calls"], 0)
        self.assertEqual(outer_stop["events"], [])
        self.assertIsNone(outer_stop["certificate"])

    def test_actual_capped_obstruction_preserves_caps_and_goal_acceptance(self):
        supplied = {**AC_INPUT, "atoms": 0, "budget": 0}
        result = execute_one(supplied)
        self.assertEqual(result["status"], "obstructed")
        self.assertEqual(result["result"]["status"], "capped_infeasible")
        self.assertEqual(result["result"]["limits"],
                         {"max_path_length": 0, "max_total_relator_length": 5, "max_work": 20})
        self.assertEqual(result["result"]["online_native_calls"], 0)
        self.assertTrue(result["result"]["exact_ordered_goal_only"])
        self.assertIn("change finite atom/peak/work caps", result["result"]["reopening"])
        rejected_goal = execute_one(supplied, accepted=["constructed"])
        self.assertIsNone(rejected_goal["certificate"])
        self.assertEqual(rejected_goal["status"], "no-certificate")

    def test_found_certificate_and_wrong_orientation(self):
        result = execute_one(AC_INPUT)
        self.assertEqual(result["status"], "constructed")
        cert = result["result"]["certificate"]
        self.assertEqual(cert["target"], [[1], [2]])
        self.assertLessEqual(cert["atomic_length"], 3)
        self.assertLessEqual(cert["peak_total_length"], 5)
        hostile = execute_one({**AC_INPUT, "source": [[2], [1]], "atoms": 0, "budget": 0})
        self.assertEqual(hostile["status"], "obstructed")

    def test_exact_payload_shape_types_and_caps(self):
        for key in ("atoms", "peak", "work", "budget"):
            for value in (True, -1, 1.5, None):
                with self.assertRaises(GuardError):
                    native.oriented([{**AC_INPUT, key: value}])
        for key, value in (("atoms", 9), ("peak", 17), ("work", 257), ("budget", 4097)):
            with self.assertRaises(GuardError):
                native.oriented([{**AC_INPUT, key: value}])
        for state in ([[True], [2]], [[0], [2]], [[3], [2]], [[1]], [[1, -1], [2]]):
            with self.assertRaises(GuardError):
                native.oriented([{**AC_INPUT, "source": state}])
        with self.assertRaises(GuardError):
            native.oriented([{**AC_INPUT, "promote": True}])
        for size, period in ((True, 2), (0, 2), (9, 2), (2, False), (2, 0), (2, 5)):
            with self.assertRaises(GuardError):
                native.roos([{"size": size, "period": period}])
        for kind in ("EndpointChartCertificate", "FiniteJordanRoosCertificate", "OrientedACSearchResult"):
            with self.assertRaises(GuardError):
                native.engine([raw("forged", kind, {})])

    def test_registry_and_goal_mutation_fail_closed(self):
        supplied = [raw("ac", "OrientedACSearchInput", AC_INPUT)]
        engine = native.engine(supplied)
        supplied[0]["value"]["budget"] = 0
        self.assertEqual(engine.registry.get("ac")["value"]["budget"], 384)
        goal = engine.bind("oriented-AC-search", ["ac"]).to_dict()
        packet = engine.plan(goal)
        changed = deepcopy(goal)
        changed["label"] = "a different independently requested goal"
        with self.assertRaises(GuardError):
            engine.execute(packet, goal=changed, reviewer="review", evidence="guard hostile", checker_budget=1)
        engine.registry._records["ac"]["value"]["budget"] = 0
        with self.assertRaises(GuardError):
            native.discover(engine, "OrientedACSearchResult")

    def test_CLI_addition_preserves_old_commands_and_limit_ranges(self):
        parser = cli.parser()
        args = parser.parse_args(["interfaces", "--output-sort", "EndpointChartCertificate", "--given", "-", "--limit", "64"])
        self.assertEqual(args.limit, 64)
        self.assertFalse(args.catalogue)
        old = {"info": ["info"], "query": ["query", "question"],
               "native": ["native", "--request", "r.json", "--given", "g.json"],
               "chart": ["chart", "--request", "c.json"], "grammar": ["grammar", "--id", "P1"],
               "coordinates": ["coordinates", "--id", "coord"]}
        for name, arguments in old.items():
            self.assertEqual(parser.parse_args(arguments).command, name)
        for value in (0, 65, True, 1.5):
            with self.assertRaises(GuardError):
                native.discover(native.engine([]), "EndpointChartCertificate", value)
        with self.assertRaises(ValueError):
            cli.dispatch(parser.parse_args(["query", "test", "--limit", "17"]), {})

    def test_CLI_discovery_does_not_propose_or_execute_and_historical_rejects(self):
        class FakeLive:
            def __init__(self, **kwargs):
                self.kwargs = kwargs
                self.closed = False
                self.called = []
            def interfaces(self, sort, limit):
                self.called.append((sort, limit))
                return {"checker_calls": 0, "output_sort": sort, "requests": []}
            def propose(self, *args, **kwargs):
                raise AssertionError("discovery must not propose a native execution envelope")
            def run(self, *args, **kwargs):
                raise AssertionError("discovery must not execute")
            def close(self):
                self.closed = True
        instances = []
        def create(**kwargs):
            instance = FakeLive(**kwargs)
            instances.append(instance)
            return instance
        args = cli.parser().parse_args(["interfaces", "--output-sort", "NamedSort", "--given", "objects"])
        with patch.object(cli, "read_json", return_value=[]), \
             patch.object(cli, "load_backend", return_value=SimpleNamespace(AtlasObjectBoundSearch=create)):
            result = cli.dispatch(args, {"data": {}})
        self.assertEqual(result["checker_calls"], 0)
        self.assertFalse(instances[0].kwargs["use_catalogue"])
        self.assertTrue(instances[0].closed)
        self.assertEqual(instances[0].called, [("NamedSort", 16)])
        old = SimpleNamespace(close=lambda: None)
        with patch.object(cli, "read_json", return_value=[]), \
             patch.object(cli, "load_backend", return_value=SimpleNamespace(AtlasObjectBoundSearch=lambda **_: old)):
            with self.assertRaisesRegex(ValueError, "historical backend has no interface discovery"):
                cli.dispatch(args, {"data": {}})

    def test_live_prepublication_binding_and_issued_envelope_boundary(self):
        from theory268_live_search import CURRENT as historical_data
        from theory269_live_search import AtlasObjectBoundSearch
        given = [raw("input", "EndpointChartInput", {"block": "first", "chart": "slope"})]
        live = AtlasObjectBoundSearch(given=given, use_catalogue=False, config=historical_data)
        try:
            self.assertEqual(set(live.native.registry.snapshot()["objects"]), {"input"})
            discovered = live.interfaces("EndpointChartCertificate")
            self.assertEqual(discovered["checker_calls"], 0)
            self.assertEqual(live._issued, {})
            goal = {"output_type": "EndpointChartCertificate", "label": "endpoint-chart",
                    "accepted_statuses": ["constructed", "obstructed"], "alternatives": [
                        {"rule": "endpoint-chart", "inputs": [{"object": "input"}]}]}
            envelope = live.propose({"interface": "endpoint-chart", "inputs": ["input"]})
            self.assertEqual(envelope["translation"]["goal"], goal)
            result = live.run(envelope, goal=goal, reviewer="independent integration",
                              evidence="explicit input and local polynomial identity goal inspected", checker_budget=1)
            self.assertEqual(result["status"], "constructed")
            self.assertTrue(result["result"]["exact_substitution_checked"])
            self.assertIn("not a global resolution", result["result"]["authority"])
            changed = deepcopy(envelope)
            changed["automatic_promotions"] = 1
            with self.assertRaisesRegex(ValueError, "not issued unchanged"):
                live.run(changed, goal=goal, reviewer="independent", evidence="mutation hostile", checker_budget=1)
        finally:
            live.close()


if __name__ == "__main__":
    unittest.main()
