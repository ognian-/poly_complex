"""Hostile exact tests for the finite ordinary equipment kernel."""
import unittest
from itertools import permutations, product

from theory260_equipment import (
    GuardError, FiniteCategory, FiniteFunctor, FiniteProfunctor, NaturalBijection,
    associator, c2_action_groupoid, coend_compose, comma_category, companion,
    companion_comparison, conjoint, discrete_category, discrete_profunctor,
    finality, functor_comparison, identity_functor, identity_profunctor,
    obstruction_receipt, poset_category, profunctor_from_functions,
    representability, terminal_certificate, to_point, unitors,
)


class FiniteEquipmentTests(unittest.TestCase):
    def setUp(self):
        self.point = discrete_category(("*",))
        self.interval = poset_category((0, 1), lambda a, b: a <= b)
        self.c2 = c2_action_groupoid((0,), {0: 0})

    def bisets(self):
        P = profunctor_from_functions(self.point, self.c2, {("*", 0): (0, 1)},
            lambda f, b, p: p, lambda a, g, p: (p + g[1]) % 2)
        Q = profunctor_from_functions(self.c2, self.point, {(0, "*"): (0, 1)},
            lambda f, b, p: (p + f[1]) % 2, lambda a, g, p: p)
        return P, Q

    def test_category_guards_and_immutable_tables(self):
        C = self.interval
        with self.assertRaisesRegex(GuardError, "composition must cover"):
            FiniteCategory(C.objects, C.arrows, C.source, C.target, C.identities, {})
        with self.assertRaises(TypeError):
            C.source[(0, 0)] = 1
        # Valid identity table and typed total multiplication, but not associative.
        table = {(g, f): (f if g == 0 else g if f == 0 else 2 if g == f == 1 else 0)
                 for g, f in product(range(3), repeat=2)}
        with self.assertRaisesRegex(GuardError, "associativity"):
            FiniteCategory(("x",), (0, 1, 2), {g: "x" for g in range(3)},
                {g: "x" for g in range(3)}, {"x": 0}, table)

    def test_functor_rejects_wrong_arrow_variance(self):
        with self.assertRaisesRegex(GuardError, "functor arrow type"):
            FiniteFunctor(self.interval, self.interval, {0: 1, 1: 0},
                           {(0, 0): (1, 1), (1, 1): (0, 0), (0, 1): (0, 1)})

    def test_profunctor_guards(self):
        P = companion(identity_functor(self.interval))
        bad = dict(P.right)
        bad.pop(next(iter(bad)))
        with self.assertRaisesRegex(GuardError, "right action domain"):
            FiniteProfunctor(P.A, P.B, P.fibers, P.left, bad)
        with self.assertRaisesRegex(GuardError, "must commute"):
            profunctor_from_functions(self.c2, self.c2, {(0, 0): (0, 1, 2)},
                lambda f, b, p: (1, 0, 2)[p] if f[1] else p,
                lambda a, g, p: (0, 2, 1)[p] if g[1] else p)
        with self.assertRaisesRegex(GuardError, "right action composition"):
            profunctor_from_functions(self.point, self.c2, {("*", 0): (0, 1, 2)},
                lambda f, b, p: p, lambda a, g, p: (p + 1) % 3 if g[1] else p)

    def test_coend_is_actual_quotient_not_cartesian_count(self):
        P, Q = self.bisets()
        K = coend_compose(P, Q)
        self.assertEqual(len(K.raw_to_class["*", "*"]), 4)
        self.assertEqual(len(K.profunctor.fibers["*", "*"]), 2)
        self.assertEqual(sorted(map(len, K.classes["*", "*"])), [2, 2])
        parity = {x: (x[1] + x[2]) % 2 for x in K.raw_to_class["*", "*"]}
        factor = K.factor("*", "*", parity)
        self.assertTrue(K.check_factor("*", "*", parity, factor))
        with self.assertRaisesRegex(GuardError, "not the unique"):
            K.check_factor("*", "*", parity, {i: 1 - x for i, x in factor.items()})
        with self.assertRaisesRegex(GuardError, "not balanced"):
            K.factor("*", "*", {x: x[1] for x in parity})
        # Exhaust all functions from this raw four-set to a two-set.
        raw = tuple(parity)
        balanced = 0
        for ys in product((0, 1), repeat=4):
            m = dict(zip(raw, ys))
            if all(m[x] == m[y] for x, y in K.relations["*", "*"]):
                balanced += 1
                answer = K.factor("*", "*", m)
                matches = [dict(zip(range(2), values)) for values in product((0, 1), repeat=2)
                           if all(values[i] == m[x] for x, i in K.raw_to_class["*", "*"].items())]
                self.assertEqual(matches, [answer])
        self.assertEqual(balanced, 4)

    def test_discrete_composition_retains_multiplicity(self):
        B = discrete_category((0, 1))
        P = discrete_profunctor(self.point, B, {("*", 0): (0, 1), ("*", 1): (2,)})
        Q = discrete_profunctor(B, self.point, {(0, "*"): (0, 1, 2), (1, "*"): (3, 4)})
        K = coend_compose(P, Q)
        self.assertEqual(len(K.profunctor.fibers["*", "*"]), 8)
        self.assertTrue(all(len(xs) == 1 for xs in K.classes["*", "*"]))

    def test_units_and_associator_are_natural_bijections(self):
        P, Q = self.bisets()
        for W in (P, Q, companion(identity_functor(self.interval))):
            for iso in unitors(W):
                self.assertEqual(iso.target, W)
                for (a, b, x), y in iso.forward.items():
                    self.assertEqual(iso.inverse[a, b, y], x)
        for triple in ((P, Q, P), (Q, P, Q), (identity_profunctor(self.interval),) * 3):
            iso = associator(*triple)
            self.assertTrue(iso.forward)
            self.assertEqual(len(iso.forward), len(iso.inverse))

    def test_companion_comparison_nontrivial_arrows(self):
        F = identity_functor(self.interval)
        G = to_point(self.interval)
        for f, g in ((F, F), (F, G), (identity_functor(self.c2), to_point(self.c2))):
            iso = companion_comparison(f, g)
            self.assertEqual(len(iso.forward), len(iso.inverse))
        # The conjoint has the genuinely reversed endpoints.
        J = conjoint(G)
        self.assertEqual(J.A, G.B)
        self.assertEqual(J.B, G.A)
        self.assertEqual(representability(J)["functor"].object_map["*"], 1)

    def test_reconstruct_functor_and_both_naturalities(self):
        for C in (self.interval, self.c2):
            P = companion(identity_functor(C))
            result = representability(P)
            self.assertEqual(result["status"], "represented")
            self.assertEqual(result["functor"], identity_functor(C))
            self.assertEqual(result["bijection"].target, P)
        P, _ = self.bisets()
        self.assertEqual(representability(P)["status"], "represented")

    def test_natural_bijection_rejects_fiberwise_only_match(self):
        regular, _ = self.bisets()
        trivial = profunctor_from_functions(self.point, self.c2, {("*", 0): (0, 1)},
            lambda f, b, p: p, lambda a, g, p: p)
        with self.assertRaisesRegex(GuardError, "right naturality"):
            NaturalBijection(regular, trivial, {("*", 0, p): p for p in (0, 1)})
        result = representability(trivial)
        self.assertEqual(result["status"], "not_representable")
        self.assertEqual(result["candidates_tested"], 2)

    def test_representability_search_budget_is_not_negative(self):
        P = companion(identity_functor(self.interval))
        self.assertEqual(representability(P, budget=0)["status"], "budget_stop")
        self.assertEqual(representability(P, budget=1)["status"], "budget_stop")
        self.assertEqual(representability(P, budget=10)["status"], "represented")
        with self.assertRaises(GuardError):
            representability(P, budget=-1)

    def test_none_object_label_is_not_failure_sentinel(self):
        C = discrete_category((None,))
        P = discrete_profunctor(C, C, {(None, None): (0, 1)})
        self.assertEqual(representability(P)["status"], "not_representable")

    def test_comma_orientation_terminal_and_empty(self):
        for target, expected in ((1, True), (0, False)):
            F = FiniteFunctor(self.point, self.interval, {"*": target}, {("id", "*"): (target, target)})
            result = finality(F)
            self.assertEqual(result["ordinary_final"], expected)
            self.assertEqual(result["homotopy_status"],
                             "certified_homotopy_final" if expected else "not_homotopy_final")
        C = comma_category(identity_functor(self.interval), 0)
        cert = terminal_certificate(C)
        self.assertIsNotNone(cert)
        self.assertTrue(all(C.target[e] == cert["object"] for e in cert["unique_arrows"].values()))

    def test_connected_not_terminal_is_unknown_not_negative(self):
        V = poset_category((0, 1, 2), lambda a, b: a == b or a == 0)
        result = finality(to_point(V))
        self.assertTrue(result["ordinary_final"])
        self.assertEqual(result["homotopy_status"], "unknown")
        # V has an initial object and is contractible; the conservative engine
        # intentionally does not call absence of a terminal witness a negative.

    def test_isotropy_and_ordinary_finality_are_separate(self):
        free = c2_action_groupoid((0, 1), {0: 1, 1: 0})
        ff = to_point(free)
        tf = to_point(self.c2)
        self.assertTrue(functor_comparison(ff)["equivalence"])
        self.assertFalse(functor_comparison(tf)["fully_faithful"])
        self.assertTrue(finality(tf)["ordinary_final"])
        self.assertEqual(finality(tf)["homotopy_status"], "unknown")
        self.assertEqual(finality(ff)["homotopy_status"], "certified_homotopy_final")

    def test_empty_categories_and_empty_coends(self):
        E = discrete_category(())
        P = discrete_profunctor(self.point, E, {})
        Q = discrete_profunctor(E, self.point, {})
        K = coend_compose(P, Q)
        self.assertEqual(K.profunctor.fibers["*", "*"], ())
        self.assertEqual(K.factor("*", "*", {}), {})
        self.assertEqual(representability(P)["status"], "not_representable")
        self.assertEqual(representability(Q)["status"], "represented")
        self.assertFalse(finality(to_point(E))["ordinary_final"])
        self.assertTrue(finality(identity_functor(E))["ordinary_final"])
        self.assertEqual(finality(identity_functor(E))["homotopy_status"], "certified_homotopy_final")
        for iso in unitors(P):
            self.assertEqual(dict(iso.forward), {})

    def test_requested_obstructions(self):
        receipt = obstruction_receipt()
        self.assertEqual(receipt["discrete_two_to_point"]["zeta_restriction"], "constructed")
        self.assertFalse(receipt["discrete_two_to_point"]["ordinary_final"])
        self.assertEqual(receipt["discrete_two_to_point"]["comma_component_count"], 2)
        self.assertEqual(receipt["multiplicity_four"]["representability"], "not_representable")
        self.assertTrue(receipt["multiplicity_four"]["boolean_support_is_graph_of_function"])
        self.assertEqual(receipt["c2_free_to_point"]["isotropy_orders"], [1, 1])
        self.assertEqual(receipt["c2_trivial_to_point"]["isotropy_orders"], [2])

    def test_all_c2_actions_through_three_points(self):
        # Eight labelled actions, including the empty action. The orbit formula
        # is an independent direct invariant of the simultaneous involution.
        actions = [sigma for n in range(4) for sigma in permutations(range(n))
                   if all(sigma[sigma[i]] == i for i in range(n))]
        self.assertEqual(len(actions), 8)
        Ps, Qs = [], []
        for sigma in actions:
            points = tuple(range(len(sigma)))
            P = profunctor_from_functions(self.point, self.c2, {("*", 0): points},
                lambda f, b, p: p, lambda a, g, p: sigma[p] if g[1] else p)
            Q = profunctor_from_functions(self.c2, self.point, {(0, "*"): points},
                lambda f, b, p: sigma[p] if f[1] else p, lambda a, g, p: p)
            Ps.append(P)
            Qs.append(Q)
            represented = len(sigma) == 2 and sigma == (1, 0)
            self.assertEqual(representability(P)["status"] == "represented", represented)
            unitors(P)
            unitors(Q)
        for i, j in product(range(8), repeat=2):
            K = coend_compose(Ps[i], Qs[j])
            raw = tuple(product(range(len(actions[i])), range(len(actions[j]))))
            direct = {frozenset(((p, q), (actions[i][p], actions[j][q]))) for p, q in raw}
            self.assertEqual(len(K.profunctor.fibers["*", "*"]), len(direct))
            for k in range(8):
                associator(Ps[i], Qs[j], Ps[k])


if __name__ == "__main__":
    unittest.main()
