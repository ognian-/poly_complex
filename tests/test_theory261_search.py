"""Object-addressed controls frozen before the search implementation."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
from theory258_constructors import GuardError
from theory260_equipment import discrete_category, discrete_profunctor
from theory260_planner import prof_json
from theory261_search import (GoalBinding, InterfaceSpec, ObjectRegistry, Rule,
                              SearchEngine, digest, ref, slot, step)


def chain(rank=1):
    return {"ranks": [rank], "boundaries": [], "coefficient": "Q"}


def entry(name, sort="RationalChain", value=None, **kw):
    return {"id": name, "type": sort, "value": chain() if value is None else value, **kw}


def reviewed(engine, goal, **kw):
    return engine.search(goal, reviewer="Theory261 unit-test author",
                         evidence="explicit bounded fixture", **kw)


class IdentityTests(unittest.TestCase):
    def test_wrong_object_same_sort_and_composite_binding(self):
        c = discrete_category((0,))
        p = prof_json(discrete_profunctor(c, c, {(0, 0): (0,)}))
        q = prof_json(discrete_profunctor(c, c, {(0, 0): (0, 1)}))
        engine = SearchEngine(ObjectRegistry([entry("P", "FiniteProfunctor", p),
                                              entry("Q", "FiniteProfunctor", q)]))
        direct = engine.bind("representability", ["P"])
        composite = engine.bind("composite-representability", ["P", "Q"])
        self.assertEqual(reviewed(engine, direct)["status"], "constructed")
        result = reviewed(engine, composite)
        self.assertEqual(result["status"], "obstructed")
        self.assertEqual(result["checker_calls"], 2)
        self.assertEqual(result["certificate"]["expression"],
                         step("representability", step("coend-composition", ref("P"), ref("Q"))))
        self.assertNotEqual(composite.to_dict(),
                            engine.bind("composite-representability", ["Q", "P"]).to_dict())

    def test_detached_registry_and_stale_payload_digest(self):
        supplied = entry("C", names=["complex"])
        registry = ObjectRegistry([supplied])
        supplied["value"]["ranks"][0] = 17
        supplied["names"].append("other")
        self.assertEqual(registry.get("C")["value"], chain())
        self.assertEqual(registry.resolve("complex"), "C")
        with self.assertRaises(GuardError):
            registry.resolve("other")
        with self.assertRaises(GuardError):
            ObjectRegistry([entry("C", digest="0" * 64)])

    def test_rehashed_wrong_goal_and_stale_registry_fail(self):
        engine = SearchEngine(ObjectRegistry([entry("C"), entry("D", value=chain(2))]))
        goal = engine.bind("rational-homology", ["C"])
        packet = engine.plan(goal)
        wrong = engine.plan(engine.bind("rational-homology", ["D"]))
        with self.assertRaises(GuardError):
            engine.execute(wrong, goal=goal, reviewer="test", evidence="fixture")
        other = SearchEngine(ObjectRegistry([entry("C", value=chain(3)), entry("D", value=chain(2))]))
        with self.assertRaises(GuardError):
            other.execute(packet, goal=goal, reviewer="test", evidence="fixture")
        forged = deepcopy(packet)
        forged["candidates"][0]["steps"][-1]["inputs"] = ["D"]
        forged["digest"] = digest({k: v for k, v in forged.items() if k != "digest"})
        with self.assertRaises(GuardError):
            engine.execute(forged, goal=goal, reviewer="test", evidence="fixture")

    def test_sort_only_and_unverified_raw_certificate_rejected(self):
        with self.assertRaises(GuardError):
            ObjectRegistry([entry("J", "FormalJet", {"status": "constructed"})])
        with self.assertRaises(GuardError):
            SearchEngine(ObjectRegistry([])).plan(GoalBinding("RationalHomology", ()))

    def test_raw_json_aliases_and_duplicate_ids_are_rejected(self):
        for value in ({1: "integer-key"}, {"tuple": (1, 2)}, {"nan": float("nan")}):
            with self.assertRaises(GuardError):
                ObjectRegistry([entry("C", value=value)])
        with self.assertRaises(GuardError):
            ObjectRegistry([entry("C"), entry("C")])

    def test_profile_cannot_compare_different_partitions(self):
        partition = {"order": [[1]], "partition": [0]}
        engine = SearchEngine(ObjectRegistry([entry("P", "PosetPartition", partition),
                                              entry("Q", "PosetPartition", partition)]))
        goal = GoalBinding("PreservationProfile", (step("preservation-profile", step("incidence-restriction", ref("P")),
                                                        step("finality", step("poset-quotient-functor", ref("Q")))),))
        with self.assertRaises(GuardError):
            engine.plan(goal)


class TranslationTests(unittest.TestCase):
    def setUp(self):
        self.engine = SearchEngine(ObjectRegistry([entry("C", names=["the chain", "shared"]),
                                                   entry("D", names=["shared"])]))

    def test_known_names_and_structured_question(self):
        translated = self.engine.translate("Compute rational homology of the chain.")
        self.assertEqual(translated["status"], "bound")
        self.assertEqual(translated["goal"], self.engine.bind("rational-homology", ["C"]).to_dict())
        structured = self.engine.translate({"interface": "rational-homology", "inputs": ["C"]})
        self.assertEqual(structured["status"], "bound")

    def test_unresolved_and_ambiguous_names(self):
        self.assertEqual(self.engine.translate("Compute rational homology of absent.")["status"],
                         "unresolved-input")
        self.assertEqual(self.engine.translate("Compute rational homology of shared.")["status"],
                         "ambiguous-input")
        self.assertEqual(self.engine.translate("Differentiate x squared minus two.")["status"],
                         "unresolved-input")
        self.assertEqual(self.engine.translate("Let C be a contractible chain; prove Hodge.")["status"],
                         "unsupported-question")

    def test_wrong_sort_abstains(self):
        self.assertEqual(self.engine.translate("Is C representable?")["status"], "type-mismatch")

    def test_malformed_structured_requests_abstain(self):
        for request in ({"interface": [], "inputs": ["C"]},
                        {"interface": "rational-homology", "inputs": "C"},
                        {"interface": "rational-homology", "inputs": ["C"], "payload": {}}):
            self.assertEqual(self.engine.translate(request)["status"], "unsupported-question")


class BudgetAndAlternativeTests(unittest.TestCase):
    def test_jet_derivative_budget_and_guard_retention(self):
        payload = {"coefficient": "Q", "terms": [[0, 2, 1], [1, 0, -1]],
                   "basepoint": [1, 1], "order": 4}
        engine = SearchEngine(ObjectRegistry([entry("f", "PolynomialRootInput", payload)]))
        goal = engine.bind("formal-derivative", ["f"])
        short = reviewed(engine, goal, checker_budget=1)
        self.assertEqual(short["status"], "budget-stop")
        self.assertIsNone(short["certificate"])
        self.assertEqual(len(short["partial_constructions"]), 1)
        result = reviewed(engine, goal, checker_budget=2)
        self.assertEqual(result["status"], "constructed")
        self.assertEqual(result["result"]["coefficients"], ["1/2", "-1/4", "3/16", "-5/32"])
        self.assertIn("scope", result["result"])

    def test_extension_alternatives_stop_and_shared_prefix(self):
        counts = {"prefix": 0, "reject": 0, "accept": 0, "unused": 0}
        def receiver(name, status="constructed"):
            def run(values):
                counts[name] += 1
                return {"status": status, "value": {"source": values[0], "guard": name}}
            return run
        rules = [Rule("prefix", ("ToyRaw",), "ToyMid", receiver("prefix"), "toy-prefix-v1"),
                 Rule("reject", ("ToyMid",), "ToyAnswer", receiver("reject", "rejected"), "toy-reject-v1"),
                 Rule("accept", ("ToyMid",), "ToyAnswer", receiver("accept"), "toy-accept-v1"),
                 Rule("unused", ("ToyMid",), "ToyAnswer", receiver("unused"), "toy-unused-v1")]
        interface = InterfaceSpec("toy", ("ToyRaw",), "ToyAnswer", (
            step("reject", step("prefix", slot(0))),
            step("accept", step("prefix", slot(0))),
            step("unused", step("prefix", slot(0)))))
        engine = SearchEngine(ObjectRegistry([entry("T", "ToyRaw", {"v": 1})],
                                             extra_raw_types=("ToyRaw",)),
                              extra_rules=rules, extra_interfaces=[interface])
        result = reviewed(engine, engine.bind("toy", ["T"]), checker_budget=4)
        self.assertEqual(result["status"], "constructed")
        self.assertEqual(result["checker_calls"], 3)
        self.assertEqual(counts, {"prefix": 1, "reject": 1, "accept": 1, "unused": 0})
        self.assertEqual(len(result["unexecuted_alternatives"]), 1)
        self.assertEqual(result["events"][1]["result"]["value"]["guard"], "reject")
        self.assertEqual(result["automatic_promotions"], 0)

    def test_planning_budget_is_bounded_not_negative(self):
        engine = SearchEngine(ObjectRegistry([entry("C")]))
        goal = engine.bind("rational-homology", ["C"])
        result = reviewed(engine, goal, checker_budget=0)
        self.assertEqual(result["status"], "budget-stop")
        self.assertFalse(result["certificate"])
        self.assertTrue(result["reopening_conditions"])

    def test_intermediate_obstruction_is_not_a_goal_certificate(self):
        def obstruction(values):
            return {"status": "obstructed", "value": {"guard": "upstream only"}}
        def unreachable(values):
            self.fail("a nonconstructed intermediate must not feed a downstream receiver")
        engine = SearchEngine(ObjectRegistry([entry("C")]), extra_rules=[
            Rule("upstream-obstruction", ("RationalChain",), "Mid", obstruction, "test-upstream-v1"),
            Rule("downstream", ("Mid",), "Answer", unreachable, "test-downstream-v1")])
        goal = GoalBinding("Answer", (step("downstream", step("upstream-obstruction", ref("C"))),))
        result = reviewed(engine, goal)
        self.assertEqual(result["status"], "no-certificate")
        self.assertIsNone(result["certificate"])
        self.assertEqual(result["checker_calls"], 1)

    def test_step_budget_preserves_unevaluated_target(self):
        c = discrete_category((0,))
        p = prof_json(discrete_profunctor(c, c, {(0, 0): (0,)}))
        engine = SearchEngine(ObjectRegistry([entry("P", "FiniteProfunctor", p)]))
        goal = engine.bind("composite-representability", ["P", "P"])
        result = reviewed(engine, goal, max_steps=1)
        self.assertEqual(result["status"], "budget-stop")
        self.assertEqual(result["checker_calls"], 0)
        self.assertEqual(result["planning_residuals"][0]["reason"], "step-budget")
        self.assertEqual(result["planning_residuals"][0]["expression"], goal.alternatives[0])

    def test_extension_rule_cannot_shadow_parent(self):
        def receiver(values):
            return {"status": "constructed", "value": values[0]}
        with self.assertRaises(GuardError):
            SearchEngine(ObjectRegistry([entry("C")]), extra_rules=[
                Rule("representability", ("RationalChain",), "Answer", receiver, "shadow-v1")])


if __name__ == "__main__":
    unittest.main()
