"""Independent bounded actual-output and hostile-input audit for T268.

This tests registered native callbacks, not arbitrary atlas theorem discovery.
No production files or external corpus files are modified.
"""
from copy import deepcopy
from dataclasses import asdict
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "apoly"))

from theory258_constructors import GuardError
from theory261_search import digest
from theory268_search import central, denominator, engine, fan, rowswap
from theory268_search_experiment import deck, execute
import theory264_ac_receiver as ac


class IndependentNativeAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.requests = deck()
        cls.actual = {r["id"]: execute(r) for r in cls.requests}

    def test_all_thirteen_actual_statuses_and_call_counts(self):
        expected = {
            "fan-four": ("constructed", 1),
            "fan-three": ("constructed", 1),
            "fan-boolean-hostile": ("no-certificate", 1),
            "central-reduced": ("constructed", 2),
            "central-double": ("obstructed", 2),
            "central-nondescending": ("no-certificate", 2),
            "central-budget": ("budget-stop", 1),
            "denominator-global": ("constructed", 1),
            "denominator-row": ("constructed", 1),
            "denominator-composite-hostile": ("no-certificate", 1),
            "paid-swap": ("constructed", 1),
            "fixed-swap": ("constructed", 1),
            "missing-native": ("unresolved-input", 0),
        }
        self.assertEqual(set(self.actual), set(expected))
        for name, pair in expected.items():
            with self.subTest(name=name):
                r = self.actual[name]
                self.assertEqual((r["status"], r["checker_calls"]), pair)
                if r["execution"]:
                    self.assertEqual(r["execution"]["automatic_promotions"], 0)
        self.assertEqual(sum(r["checker_calls"] for r in self.actual.values()), 15)

    def test_actual_outputs_not_just_status_labels(self):
        val = lambda name: self.actual[name]["execution"]["result"]
        self.assertEqual(val("fan-four")["certificate"]["maximal_cones"], 10)
        self.assertEqual(val("fan-three")["certificate"]["maximal_cones"], 7)
        self.assertEqual(val("central-reduced")["multiplicities"],
                         {"e0": 1, "e1": 0, "e2": 0, "e3": 1,
                          "v1": 1, "v2": 1, "v3": 1})
        self.assertFalse(val("central-double")["reduced"])
        self.assertEqual(val("central-double")["multiplicities"]["v2"], 2)
        self.assertEqual((val("denominator-global")["row"],
                          val("denominator-global")["degree"],
                          val("denominator-global")["after_clearing_proposed_bound"]),
                         (9, 0, "1/3"))
        self.assertEqual((val("denominator-row")["row"],
                          val("denominator-row")["degree"],
                          val("denominator-row")["after_clearing_proposed_bound"]),
                         (1, 14, "1/5"))
        self.assertEqual(val("paid-swap")["target"], [[2], [1]])
        self.assertEqual(val("paid-swap")["atomic_length"], 5)
        self.assertEqual(val("fixed-swap")["moves"], [])
        self.assertEqual(val("fixed-swap")["atomic_length"], 0)

    def test_recorded_receipt_matches_fresh_native_outputs(self):
        recorded = json.loads((ROOT / "theory268-search.json").read_text())
        recorded = {r["id"]: r for r in recorded["rows"]}
        for name, fresh in self.actual.items():
            with self.subTest(name=name):
                prior = recorded[name]
                self.assertEqual((fresh["status"], fresh["checker_calls"]),
                                 (prior["status"], prior["checker_calls"]))
                fresh_result = fresh["execution"]["result"] if fresh["execution"] else None
                prior_result = prior["execution"]["result"] if prior["execution"] else None
                self.assertEqual(fresh_result, prior_result)

    def test_rejections_retain_guard_reasons(self):
        for name, text in (("fan-boolean-hostile", "integer weight"),
                           ("central-nondescending", "does not descend"),
                           ("denominator-composite-hostile", "rational prime")):
            events = self.actual[name]["execution"]["events"]
            self.assertEqual(events[-1]["result"]["status"], "rejected")
            self.assertIn(text, events[-1]["result"]["value"]["reason"])

    def test_budget_feedback_preserves_useful_partial(self):
        req = deepcopy(next(r for r in self.requests if r["id"] == "central-budget"))
        stopped = self.actual["central-budget"]["execution"]
        self.assertEqual(len(stopped["partial_constructions"]), 1)
        req["checker_budget"] = 0
        self.assertEqual(execute(req)["checker_calls"], 0)
        req["checker_budget"] = 2
        result = execute(req)
        self.assertEqual((result["status"], result["checker_calls"]), ("constructed", 2))
        self.assertEqual(result["execution"]["result"]["certificate_recomputations"], 1)

    def test_fan_exact_fields_and_weight_types(self):
        for value in (True, False, 0, -1, 33, 4.0, "4", None, [], {}):
            with self.subTest(value=value), self.assertRaises(GuardError):
                fan([{"m": value}])
        for value in ({}, {"m": 4, "trusted": True}, [], "m=4", None):
            with self.subTest(value=value), self.assertRaises(GuardError):
                fan([value])

    def test_character_guards_and_nonreduced_scope(self):
        packet = fan([{"m": 4}])["value"]
        bad = (None, [], [1, 0, 1], [1, 0, 0, 1, 0], [0, 0, 0, 0],
               [True, 0, 0, 1], [1.0, 0, 0, 1], [1, -1, 0, 0],
               [129, 0, 0, 1], [1, 0, 0, 0], "1001", {"t": 1})
        for value in bad:
            with self.subTest(value=value), self.assertRaises(GuardError):
                central([packet, {"character": value}])
        self.assertEqual(central([packet, {"character": [2, 0, 0, 2]}])["status"],
                         "obstructed")
        # An obstruction to reducedness is not rejection of the valid character.
        self.assertEqual(central([packet, {"character": [4, 0, 0, 0]}])["status"],
                         "obstructed")

    def test_forged_intermediate_recomputed_not_trusted(self):
        original = fan([{"m": 4}])["value"]
        for mutation in ("count", "rays", "height", "index", "scope", "input"):
            packet = deepcopy(original)
            if mutation == "count": packet["certificate"]["maximal_cones"] = 9
            elif mutation == "rays": packet["certificate"]["rays"]["v1"][0] = "1/0"
            elif mutation == "height": packet["certificate"]["support_heights"]["v1"] = -9
            elif mutation == "index": packet["certificate"]["normalized_indices"][0] = True
            elif mutation == "scope": packet["certificate"]["scope"] = "global octic theorem"
            else: packet["input"]["m"] = 3
            with self.subTest(mutation=mutation), self.assertRaises(GuardError):
                central([packet, {"character": [1, 0, 0, 1]}])
        with self.assertRaises(GuardError):
            engine([{"id": "forged", "type": "ToricFanCertificate", "value": original}])

    def test_denominator_wrong_types_and_domains(self):
        good = {"kind": "global_to_rowwise", "proposed_bound": 3, "p": 2}
        cases = [("p", v) for v in (True, 0, 1, 4, 9, 1009, 2.0, "2", None, [])]
        cases += [("proposed_bound", v) for v in (True, -1, 1025, 3.0, "3", None, [])]
        cases += [("kind", v) for v in (None, [], "arbitrary_denominator", 1)]
        for key, value in cases:
            p = {**good, key: value}
            with self.subTest(key=key, value=value), self.assertRaises(GuardError):
                denominator([p])
        with self.assertRaises(GuardError): denominator([{**good, "assumed_prime": True}])

    def test_ac_row_type_rank_word_and_index_guards(self):
        bad_states = (None, [], [[1]], [[1], [2], [3]], [[True], [2]],
                      [[1.0], [2]], [[0], [2]], [[3], [2]], [[1, -1], [2]],
                      ["1", [2]], [[1] * 33, []])
        for state in bad_states:
            with self.subTest(state=state), self.assertRaises(GuardError):
                rowswap([{"state": state, "i": 0, "j": 1}])
        for index in (True, -1, 2, 0.0, "0", None, []):
            with self.subTest(index=index), self.assertRaises(GuardError):
                rowswap([{"state": [[1], [2]], "i": index, "j": 1}])
        with self.assertRaises(GuardError):
            rowswap([{"state": [[1], [2]], "i": 1, "j": 1}])

    def test_paid_swap_certificates_replay_on_changed_words(self):
        for state in ([[1, 2], [2, 1]], [[1, 2, -1], [-2, 1, 2]],
                      [[1, 1], []], [[], []], [[1], [1]]):
            value = rowswap([{"state": state, "i": 0, "j": 1}])["value"]
            source = tuple(tuple(w) for w in state)
            cert = ac.replay(source, value["moves"], target=source[::-1])
            expected = json.loads(json.dumps(asdict(cert)))
            self.assertEqual(value, expected)

    def test_forged_plan_with_rehashed_digest_is_rejected(self):
        e = engine([{"id": "f", "type": "ToricResolutionInput", "value": {"m": 4}}])
        goal = e.translate({"interface": "toric-interior-fan", "inputs": ["f"]})["goal"]
        packet = e.plan(goal)
        packet["candidates"][0]["id"] = "step-forged"
        packet["digest"] = digest({k: v for k, v in packet.items() if k != "digest"})
        with self.assertRaises(GuardError):
            e.execute(packet, goal=goal, reviewer="independent hostile",
                      evidence="forged candidate identity", checker_budget=2)

    def test_registry_occurrences_detached_and_exact_goal_required(self):
        supplied = [{"id": "f", "type": "ToricResolutionInput", "value": {"m": 4}}]
        e = engine(supplied)
        supplied[0]["value"]["m"] = True
        self.assertEqual(e.registry.get("f")["value"], {"m": 4})
        self.assertEqual(e.translate("Solve the Hodge conjecture") ["status"],
                         "unsupported-question")
        self.assertEqual(e.translate({"interface": "toric-central-multiplicity", "inputs": ["f", "f"]})["status"],
                         "type-mismatch")


if __name__ == "__main__":
    unittest.main()
