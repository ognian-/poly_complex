"""Fresh hostile instances from the post-blind independent T260 review.

No campaign question/key packets or historical checker generators are imported.
"""
import unittest
from copy import deepcopy

import theory260_equipment as eq
import theory260_reflection as ref
import theory260_planner as planner
from theory260_receivers import graph_cochain_transfer, graph_transfer_composition
from theory258_constructors import GuardError, identity, matrix, zero


def complex_payload(ranks, ds=None):
    return {"coefficient": "Q", "ranks": {str(k): v for k, v in ranks.items()},
            "differentials": ds or {}}


def run_plan(p, budget=4):
    return planner.execute(p, p["portfolio"][0]["id"], reviewer="T260 independent reviewer",
                           evidence="fresh supplied hostile inputs", checker_budget=budget)


def cyclic_category(n):
    return eq.FiniteCategory(("o",), tuple(range(n)), {g: "o" for g in range(n)},
                            {g: "o" for g in range(n)}, {"o": 0},
                            {(g, f): (g + f) % n for g in range(n) for f in range(n)})


class IndependentEquipmentTests(unittest.TestCase):
    def test_noninvertible_coend_balanced_unhashable_values(self):
        # The walking idempotent, not a group action: e^2=e.
        m = eq.FiniteCategory((0,), (0, 1), {0: 0, 1: 0}, {0: 0, 1: 0}, {0: 0},
                             {(g, f): max(g, f) for g in (0, 1) for f in (0, 1)})
        pnt = eq.discrete_category((0,))
        p = eq.profunctor_from_functions(pnt, m, {(0, 0): (0, 1)},
                                        lambda f, b, x: x, lambda a, g, x: max(g, x))
        q = eq.profunctor_from_functions(m, pnt, {(0, 0): (0, 1)},
                                        lambda f, b, x: max(f, x), lambda a, g, x: x)
        c = eq.coend_compose(p, q)
        self.assertEqual(sorted(map(len, c.classes[0, 0])), [1, 3])
        balanced = {raw: [max(raw[1], raw[2])] for raw in c.raw_to_class[0, 0]}
        factored = c.factor(0, 0, balanced)
        self.assertEqual(sorted(factored.values()), [[0], [1]])
        self.assertTrue(c.check_factor(0, 0, balanced, factored))
        wrong = deepcopy(balanced)
        wrong[(0, 0, 1)] = [99]
        with self.assertRaises(eq.GuardError):
            c.factor(0, 0, wrong)

    def test_noninvertible_yoneda_needs_action_not_cardinality(self):
        m = eq.FiniteCategory((0,), (0, 1), {0: 0, 1: 0}, {0: 0, 1: 0}, {0: 0},
                             {(g, f): max(g, f) for g in (0, 1) for f in (0, 1)})
        pnt = eq.discrete_category((0,))
        trivial = eq.profunctor_from_functions(pnt, m, {(0, 0): (0, 1)},
                                               lambda f, b, x: x, lambda a, g, x: x)
        self.assertEqual(eq.representability(trivial, 1)["status"], "budget_stop")
        self.assertEqual(eq.representability(trivial, 2)["status"], "not_representable")
        regular = eq.profunctor_from_functions(pnt, m, {(0, 0): (0, 1)},
                                               lambda f, b, x: x, lambda a, g, x: max(g, x))
        self.assertEqual(eq.representability(regular, 1)["status"], "represented")

    def test_empty_target_is_exact_negative_without_spending_budget(self):
        p = eq.discrete_profunctor(eq.discrete_category((0,)), eq.discrete_category(()), {})
        r = eq.representability(p, 0)
        self.assertEqual((r["status"], r["candidates_tested"]), ("not_representable", 0))

    def test_c3_connected_and_rationally_acyclic_low_does_not_certify_contractible(self):
        c = cyclic_category(3)
        f = eq.finality(eq.to_point(c))
        self.assertTrue(f["ordinary_final"])
        self.assertEqual(f["homotopy_status"], "unknown")
        data = planner.nerve_chain([planner.cat_json(c)])["value"]
        h = planner.nerve_low_homology([data])["value"]
        self.assertEqual(h["degrees"], [0, 1])
        self.assertEqual(h["rational_homology_ranks"], [1, 0])
        # Its two-skeleton has fake top homology; full nerve H_2(Q)=0.
        self.assertGreater(h["truncated_chain_calculation"]["homology_ranks"][2], 0)
        self.assertIn("H2 is not claimed", h["guard"])


class IndependentTransferTests(unittest.TestCase):
    def test_noncompatible_bondings_transfer_composition(self):
        # Vertices (root,endpoint), edges (interval,loop). Cochain maps
        # F0=[[1,0],[1-a,a]], F1=[[a,b],[0,c]] commute with d.
        graph = {"vertices": 2, "edges": [[0, 1], [0, 0]]}
        def payload(a, b, c):
            return {"coefficient": "Z", "source": graph, "target": graph,
                    "degree0": [[1, 0], [1-a, a]], "degree1": [[a, b], [0, c]]}
        f, g = payload(5, 2, -3), payload(-2, 7, 4)
        self.assertFalse(graph_cochain_transfer(f)["strict_forest_compatible"])
        self.assertFalse(graph_cochain_transfer(g)["strict_forest_compatible"])
        r = graph_transfer_composition({"first": f, "second": g})
        self.assertTrue(r["transfer_composition_verified"])
        self.assertEqual(r["cochain_homology_map"], [[[1]], [[-12]]])
        self.assertFalse(r["strict_forest_compatible"])
        self.assertTrue(r["ordinary_limit_equivalence_requires_strict_tower_compatibility"])


class IndependentReflectionTests(unittest.TestCase):
    def test_naturality_of_both_double_cone_comparisons(self):
        c = ref.complex_input(complex_payload({-2: 1, -1: 2, 0: 1},
                            {"-2": [[1], [0]], "-1": [[0, 1]]}))
        scale = lambda n, k: matrix([[k*int(i == j) for j in range(c.rank(n))]
                                    for i in range(c.rank(n))], c.rank(n), c.rank(n))
        f = ref.Arrow(c, c, {n: scale(n, 2) for n in c.ranks}).check()
        fp = ref.Arrow(c, c, {n: scale(n, 6) for n in c.ranks}).check()
        # a=3, b=9 gives f' a = b f, with nonzero differential blocks.
        for other in (False, True):
            b, j, r, h = (ref.other_roundtrip if other else ref.roundtrip)(f)
            bp, jp, rp, hp = (ref.other_roundtrip if other else ref.roundtrip)(fp)
            for n in b.degrees():
                if other:
                    ranks = [c.rank(n), c.rank(n), c.rank(n+1)]
                    blocks = [scale(n, 3), scale(n, 9), scale(n+1, 3)]
                    outer = scale(n, 9)
                else:
                    ranks = [c.rank(n-1), c.rank(n), c.rank(n)]
                    blocks = [scale(n-1, 9), scale(n, 3), scale(n, 9)]
                    outer = scale(n, 3)
                m = ref.block(ranks, ranks, {(i, i): v for i, v in enumerate(blocks)})
                self.assertEqual(m*j[n], jp[n]*outer)
                self.assertEqual(rp[n]*m, outer*r[n])
                # Extra SDR side conditions were not relied on by the implementation assertions.
                self.assertEqual(r[n-1]*h[n], zero(r[n-1].rows, h[n].cols)) if n-1 in r else None
                self.assertEqual(h[n]*j[n], zero(h[n].rows, j[n].cols))
                if n-1 in h:
                    self.assertEqual(h[n-1]*h[n], zero(h[n-1].rows, h[n].cols))

    def test_strict_arrow_inverse_is_not_falsely_claimed(self):
        c = ref.complex_input(complex_payload({0: 1}))
        f = ref.Arrow(c, c, {0: identity(1)}).check()
        b, j, r, h = ref.roundtrip(f)
        self.assertNotEqual(b.f(0), f.f(0)*r[0])
        self.assertEqual(b.f(0)*j[0], f.f(0))

    def test_raw_degree_cap_still_rejects_outside_domain(self):
        c = complex_payload({-33: 1})
        self.assertEqual(ref.construct({"source": c, "target": c, "map": {}})["status"], "rejected")


class IndependentPlannerTests(unittest.TestCase):
    def test_exact_node_cap_and_oversized_inputs(self):
        g = {"id": "x", "type": "ModularGraph", "value": {"vertices": 0, "edges": [], "modulus": 2}}
        p = planner.plan("modular", [g], max_nodes=1)
        self.assertEqual(p["nodes_considered"], 1)
        self.assertTrue(p["node_budget_stop"])
        self.assertEqual(p["portfolio"], [])
        with self.assertRaises(GuardError):
            planner.plan("modular", [g, {**g, "id": "y"}], max_nodes=1)
        with self.assertRaises(GuardError):
            planner.plan("modular", [g], limit=True)

    def test_derived_reflection_degree_minus33_remains_executable(self):
        arrow = {"source": complex_payload({-32: 1}), "target": complex_payload({}), "map": {}}
        p = planner.plan("cohomology", [{"id": "a", "type": "CochainArrow", "value": arrow}],
                         goal="RationalHomology")
        r = run_plan(p)
        self.assertEqual(r["status"], "constructed")
        self.assertIn((-33, 1), r["result"]["cohomology"])
        self.assertEqual(r["checker_calls"], 3)

    def test_derived_reflection_doubled_rank_is_not_raw_budget_failure(self):
        # Cone degree zero is Y^0 + X^1, rank 64; valid raw ranks are each 32.
        arrow = {"source": complex_payload({1: 32}), "target": complex_payload({0: 32}), "map": {}}
        reflected = ref.construct(arrow)
        self.assertEqual(reflected["status"], "constructed")
        chain = planner.target_chain([reflected["reflected_arrow"]])["value"]
        self.assertEqual(chain["chain"]["ranks"], [64])
        self.assertEqual(chain["cochain_degrees"], [0])

    def test_step_bound_and_checker_stop_are_separate(self):
        value = {"coefficient": "Q", "terms": [[0, 1, 1], [1, 0, -1]],
                 "basepoint": [0, 0], "order": 3}
        g = [{"id": "p", "type": "PolynomialRootInput", "value": value}]
        self.assertEqual(planner.plan("differentiate", g, max_steps=1)["portfolio"], [])
        p = planner.plan("differentiate", g, max_steps=2)
        self.assertEqual(len(p["portfolio"][0]["steps"]), 2)
        r = run_plan(p, 1)
        self.assertEqual((r["status"], r["checker_calls"], r["result"]), ("budget-stop", 1, None))

    def test_preservation_profiles_never_cross_supplied_origins(self):
        inputs = [{"id": label, "type": "PosetPartition", "value": value} for label, value in
                  [("a", {"order": [[1]], "partition": [0]}),
                   ("b", {"order": [[1, 0], [0, 1]], "partition": [0, 0]})]]
        p = planner.plan("profile", inputs, goal="PreservationProfile", limit=16)
        self.assertEqual(len(p["portfolio"]), 2)
        for candidate in p["portfolio"]:
            self.assertEqual(len(candidate["ancestors"]), 1)
            self.assertEqual(len(candidate["steps"]), 4)

    def test_rehashed_fabricated_asts_are_not_executable(self):
        g = {"id": "x", "type": "ModularGraph", "value": {"vertices": 1, "edges": [], "modulus": 3}}
        original = planner.plan("modular", [g])
        def mutate_empty(p):
            p["portfolio"][0]["steps"] = []
        def mutate_type(p):
            p["portfolio"][0]["type"] = "PerfectoidRealization"
        def mutate_rule(p):
            p["portfolio"][0]["steps"][0]["rule"] = "nonexistent-rule"
        def mutate_output(p):
            p["portfolio"][0]["steps"][0]["id"] = "x"
        for mutate in (mutate_empty, mutate_type, mutate_rule, mutate_output):
            altered = deepcopy(original)
            mutate(altered)
            altered["digest"] = planner.digest({k: v for k, v in altered.items() if k != "digest"})
            with self.assertRaisesRegex(GuardError, "AST"):
                run_plan(altered)


if __name__ == "__main__":
    unittest.main()
