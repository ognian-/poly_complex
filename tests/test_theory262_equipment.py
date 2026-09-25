"""Exact positive and hostile checks for finite cells and residual witnesses."""
import sys
import unittest
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))

from theory260_equipment import (
    GuardError, FiniteFunctor, associator, c2_action_groupoid, coend_compose,
    companion, discrete_category, discrete_profunctor, identity_functor,
    identity_profunctor, poset_category, profunctor_from_functions,
    representability, to_point, unitors,
)
from theory262_equipment import (
    FunctorTransformation, NaturalTransformation, ProfunctorSquare,
    backward_residual, bend_square, certify_family_representation,
    companion_adjunction, companion_transformation, compose_functor_transformations,
    compose_transformations, family_representability, horizontal_compose_squares,
    horizontal_transformations, identity_transformation, left_kan, right_internal_hom,
    restrict_diagram, search_transformation, transformation_square, unbend_square,
    vertical_compose_squares, weighted_colimit, weighted_fubini, whisker_after, whisker_before,
)


def transformation_from_iso(iso, reverse=False):
    return NaturalTransformation(iso.target, iso.source, iso.inverse) if reverse else \
        NaturalTransformation(iso.source, iso.target, iso.forward)


def all_natural_maps(P, Q):
    """Independent brute component functions, accepted by public checker."""
    keys = tuple((a, b, x) for (a, b), xs in P.fibers.items() for x in xs)
    for values in product(*(Q.fibers[a, b] for a, b, x in keys)):
        try:
            yield NaturalTransformation(P, Q, dict(zip(keys, values)))
        except GuardError:
            pass


class Equipment262Tests(unittest.TestCase):
    def setUp(self):
        self.point = discrete_category(("*",))
        self.interval = poset_category((0, 1), lambda a, b: a <= b)
        self.c2 = c2_action_groupoid((0,), {0: 0})

    def finite_set(self, size):
        return discrete_profunctor(self.point, self.point, {("*", "*"): tuple(range(size))})

    def constant(self, A, B, size):
        return profunctor_from_functions(A, B,
            {(a, b): tuple(range(size)) for a in A.objects for b in B.objects},
            lambda f, b, x: x, lambda a, g, x: x)

    def action(self, right, trivial=False):
        A, B = (self.point, self.c2) if right else (self.c2, self.point)
        return profunctor_from_functions(A, B,
            {(a, b): (0, 1) for a in A.objects for b in B.objects},
            lambda f, b, x: x if right or trivial else (x + f[1]) % 2,
            lambda a, g, x: (x + g[1]) % 2 if right and not trivial else x)

    def test_noninvertible_transformation_immutable_and_guards(self):
        P, Q = self.finite_set(2), self.finite_set(1)
        values = {("*", "*", x): 0 for x in (0, 1)}
        alpha = NaturalTransformation(P, Q, values)
        values["*", "*", 0] = 99
        self.assertEqual(alpha.components["*", "*", 0], 0)
        with self.assertRaises(TypeError):
            alpha.components["*", "*", 0] = 1
        with self.assertRaisesRegex(GuardError, "not a bijection"):
            alpha.as_bijection()
        with self.assertRaisesRegex(GuardError, "exact domain"):
            NaturalTransformation(P, Q, {})
        with self.assertRaisesRegex(GuardError, "target fiber"):
            NaturalTransformation(P, Q, {("*", "*", x): 2 for x in (0, 1)})

    def test_naturality_not_cardinality_in_both_directions(self):
        for right in (False, True):
            P, Q = self.action(right), self.action(right, trivial=True)
            values = {(a, b, x): x for (a, b), xs in P.fibers.items() for x in xs}
            with self.assertRaisesRegex(GuardError, "naturality"):
                NaturalTransformation(P, Q, values)

    def test_functor_transformations_and_companions(self):
        I = identity_functor(self.interval)
        T = FiniteFunctor(self.interval, self.interval, {0: 1, 1: 1},
                          {f: (1, 1) for f in self.interval.arrows})
        eta = FunctorTransformation(I, T, {0: (0, 1), 1: (1, 1)})
        one = FunctorTransformation(T, T, {0: (1, 1), 1: (1, 1)})
        self.assertEqual(compose_functor_transformations(eta, one), eta)
        alpha = companion_transformation(eta)
        with self.assertRaises(GuardError):
            alpha.as_bijection()
        with self.assertRaisesRegex(GuardError, "component type"):
            FunctorTransformation(I, T, {0: (1, 1), 1: (1, 1)})

    def test_transformation_composition_whiskering_and_interchange(self):
        P, Q, R = self.finite_set(2), self.finite_set(3), self.finite_set(1)
        alpha = NaturalTransformation(P, Q, {("*", "*", x): x + 1 for x in (0, 1)})
        beta = NaturalTransformation(Q, R, {("*", "*", x): 0 for x in range(3)})
        one = identity_transformation(P)
        self.assertEqual(compose_transformations(one, alpha), alpha)
        self.assertEqual(whisker_before(P, alpha), horizontal_transformations(one, alpha))
        self.assertEqual(whisker_after(alpha, P), horizontal_transformations(alpha, one))
        lhs = compose_transformations(horizontal_transformations(alpha, alpha),
                                      horizontal_transformations(beta, beta))
        ab = compose_transformations(alpha, beta)
        self.assertEqual(lhs, horizontal_transformations(ab, ab))
        with self.assertRaisesRegex(GuardError, "composition mismatch"):
            compose_transformations(beta, alpha)

    def test_nonidentity_square_boundaries_and_mate_roundtrip(self):
        P, Q = identity_profunctor(self.interval), self.finite_set(2)
        F = to_point(self.interval)
        square = ProfunctorSquare(P, Q, F, F,
            {(a, b, x): 0 for (a, b), xs in P.fibers.items() for x in xs})
        mate = bend_square(square)
        self.assertEqual(unbend_square(P, Q, F, F, mate), square)
        self.assertEqual(bend_square(unbend_square(P, Q, F, F, mate)), mate)
        with self.assertRaises(GuardError):
            mate.as_bijection()
        with self.assertRaisesRegex(GuardError, "boundary endpoint"):
            ProfunctorSquare(P, Q, identity_functor(self.interval), F, square.components)
        bad = dict(square.components)
        bad[0, 0, (0, 0)] = 1
        with self.assertRaisesRegex(GuardError, "square .* naturality"):
            ProfunctorSquare(P, Q, F, F, bad)

    def test_square_pasting_shared_boundaries(self):
        P, Q, R = identity_profunctor(self.interval), self.finite_set(2), self.finite_set(1)
        F = to_point(self.interval)
        first = ProfunctorSquare(P, Q, F, F,
            {(a, b, x): 0 for (a, b), xs in P.fibers.items() for x in xs})
        second = transformation_square(NaturalTransformation(Q, R, {("*", "*", x): 0 for x in (0, 1)}))
        vertical = vertical_compose_squares(first, second)
        self.assertEqual(set(vertical.components.values()), {0})
        horizontal = horizontal_compose_squares(first, first)
        self.assertEqual(horizontal.left_boundary, F)
        lhs = vertical_compose_squares(horizontal, horizontal_compose_squares(second, second))
        self.assertEqual(lhs, horizontal_compose_squares(vertical, vertical))
        with self.assertRaisesRegex(GuardError, "shared boundary"):
            horizontal_compose_squares(first, second)

    def test_companion_adjunction_actual_triangles(self):
        for F in (identity_functor(self.interval), to_point(self.interval), to_point(self.c2)):
            adj = companion_adjunction(F)
            P, Q, eta, eps = (adj[k] for k in ("companion", "conjoint", "unit", "counit"))
            path = [transformation_from_iso(unitors(P)[0], True), whisker_after(eta, P),
                    transformation_from_iso(associator(P, Q, P)), whisker_before(P, eps),
                    transformation_from_iso(unitors(P)[1])]
            composite = path[0]
            for step in path[1:]:
                composite = compose_transformations(composite, step)
            self.assertEqual(composite, identity_transformation(P))
            path = [transformation_from_iso(unitors(Q)[1], True), whisker_before(Q, eta),
                    transformation_from_iso(associator(Q, P, Q), True), whisker_after(eps, Q),
                    transformation_from_iso(unitors(Q)[0])]
            composite = path[0]
            for step in path[1:]:
                composite = compose_transformations(composite, step)
            self.assertEqual(composite, identity_transformation(Q))

    def test_internal_hom_point_functions_and_evaluation(self):
        H, Z = self.finite_set(2), self.finite_set(3)
        result = right_internal_hom(H, Z, 9)
        K = result["witness"]
        self.assertEqual(result["candidates_tested"], 9)
        self.assertEqual(len(K.profunctor.fibers["*", "*"]), 9)
        self.assertEqual(len(K.evaluation.components), 18)
        with self.assertRaises(GuardError):
            K.evaluation.as_bijection()

    def test_internal_hom_filters_inequivariant_functions(self):
        H = self.action(True)
        Z = self.action(True, trivial=True)
        result = right_internal_hom(H, Z, 4)
        self.assertEqual(result["candidates_tested"], 4)
        self.assertEqual(result["witness"].profunctor.fibers["*", "*"], ((0, 0), (1, 1)))

    def test_internal_hom_nontrivial_A_B_C_actions(self):
        H = identity_profunctor(self.c2)
        Z = identity_profunctor(self.c2)
        K = right_internal_hom(H, Z, 4)["witness"]
        self.assertEqual(len(K.profunctor.fibers[0, 0]), 2)
        alpha = transformation_from_iso(unitors(Z)[1])
        beta = K.transpose(Z, alpha)
        beta.as_bijection()
        self.assertEqual(K.untranspose(Z, beta), alpha)
        # Contravariant B-action swaps the two equivariant functions.
        swap = next(g for g in self.c2.arrows if g[1] == 1)
        phi = K.profunctor.fibers[0, 0][0]
        self.assertNotEqual(K.profunctor.right[0, swap, phi], phi)

    def test_exhaustive_transpose_bijection_on_nontrivial_actions(self):
        fixtures = [(self.finite_set(2), self.finite_set(2), self.finite_set(1)),
                    (self.action(False), self.finite_set(2), self.action(True)),
                    (self.action(True), self.action(True, True), self.finite_set(2))]
        for H, Z, X in fixtures:
            K = right_internal_hom(H, Z, 100)["witness"]
            HX = coend_compose(X, H).profunctor
            goals = list(all_natural_maps(HX, Z))
            residuals = list(all_natural_maps(X, K.profunctor))
            self.assertEqual(len(goals), len(residuals))
            self.assertEqual(len({tuple(K.transpose(X, a).components.items()) for a in goals}), len(goals))
            for a in goals:
                self.assertEqual(K.untranspose(X, K.transpose(X, a)), a)
            for b in residuals:
                self.assertEqual(K.transpose(X, K.untranspose(X, b)), b)

    def test_internal_hom_budgets_and_empty_fibers(self):
        H, Z = self.finite_set(2), self.finite_set(2)
        for budget in (0, 1, 3):
            r = right_internal_hom(H, Z, budget)
            self.assertEqual(r["status"], "budget_stop")
            self.assertNotIn("witness", r)
            self.assertEqual(r["candidates_tested"], budget)
        self.assertEqual(right_internal_hom(H, Z, 4)["status"], "constructed")
        empty = self.finite_set(0)
        self.assertEqual(right_internal_hom(H, empty, 0)["witness"].profunctor.fibers["*", "*"], ())
        self.assertEqual(right_internal_hom(empty, empty, 1)["witness"].profunctor.fibers["*", "*"], ((),))
        self.assertEqual(right_internal_hom(empty, empty, 0)["status"], "budget_stop")
        for bad in (-1, True, 2.5):
            with self.assertRaises(GuardError):
                right_internal_hom(H, Z, bad)

    def test_empty_categories_and_none_labels(self):
        E, N = discrete_category(()), discrete_category((None,))
        H = discrete_profunctor(E, N, {})
        Z = discrete_profunctor(N, N, {(None, None): ()})
        K = right_internal_hom(H, Z, 0)["witness"]
        self.assertEqual(dict(K.profunctor.fibers), {})
        H = discrete_profunctor(N, E, {})
        Z = discrete_profunctor(N, E, {})
        K = right_internal_hom(H, Z, 1)["witness"]
        self.assertEqual(K.profunctor.fibers[None, None], ((),))

    def test_transpose_rejects_wrong_named_composite(self):
        H, Z, X = self.finite_set(2), self.finite_set(2), self.finite_set(2)
        K = right_internal_hom(H, Z)["witness"]
        with self.assertRaisesRegex(GuardError, "named composite"):
            K.transpose(X, identity_transformation(Z))
        with self.assertRaisesRegex(GuardError, "named input"):
            K.untranspose(X, identity_transformation(X))

    def test_backward_residual_success_scoped_negative_and_budgets(self):
        H, Z, X = self.finite_set(2), self.finite_set(2), self.finite_set(2)
        result = backward_residual(H, Z, X, 4, 1)
        self.assertEqual(result["status"], "found")
        self.assertEqual(result["automatic_promotions"], 0)
        with self.assertRaises(GuardError):
            result["goal_map"].as_bijection()
        self.assertEqual(backward_residual(H, Z, X, 3, 1)["status"], "residual_budget_stop")
        self.assertEqual(backward_residual(H, Z, X, 4, 0)["status"], "budget_stop")
        self.assertEqual(backward_residual(H, self.finite_set(0), X, 0, 0)["status"],
                         "no_natural_transformation")

    def test_search_transformation_action_negative_and_budget(self):
        # A map from a trivial point action into a free action cannot be equivariant.
        P = self.constant(self.point, self.c2, 1)
        Q = self.action(True)
        self.assertEqual(search_transformation(P, Q, 1)["status"], "budget_stop")
        self.assertEqual(search_transformation(P, Q, 2)["status"], "no_natural_transformation")

    def test_weighted_colimit_balance_and_unique_factor(self):
        W, D = self.action(True), self.action(False)
        L = weighted_colimit(W, D)
        target = self.finite_set(2)
        values = {("*", 0, w, d): (w + d) % 2 for w, d in product((0, 1), repeat=2)}
        alpha = L.factor_cocone(target, values)
        self.assertEqual(L.expand_cocone(alpha), values)
        self.assertTrue(L.check_unique_factor(target, values, alpha))
        bad = dict(values)
        bad["*", 0, 0, 0] = 1
        with self.assertRaisesRegex(GuardError, "not balanced"):
            L.factor_cocone(target, bad)
        wrong = NaturalTransformation(L.colimit, target,
            {key: 1 - value for key, value in alpha.components.items()})
        with self.assertRaisesRegex(GuardError, "unique"):
            L.check_unique_factor(target, values, wrong)

    def test_weighted_cocone_A_naturality_and_domain_guards(self):
        W = self.constant(self.interval, self.point, 1)
        D = self.finite_set(1)
        L = weighted_colimit(W, D)
        target = self.constant(self.interval, self.point, 2)
        with self.assertRaisesRegex(GuardError, "left naturality"):
            L.factor_cocone(target, {(a, "*", 0, 0): a for a in (0, 1)})
        with self.assertRaisesRegex(GuardError, "exact domain"):
            L.factor_cocone(target, {})
        with self.assertRaisesRegex(GuardError, "terminal point"):
            weighted_colimit(self.finite_set(1), self.action(True))

    def test_pointwise_left_kan_on_a_real_arrow(self):
        J = FiniteFunctor(self.point, self.interval, {"*": 0}, {("id", "*"): (0, 0)})
        L = left_kan(J, self.finite_set(2))
        self.assertEqual([len(L.colimit.fibers[a, "*"]) for a in (0, 1)], [2, 2])
        self.assertEqual([L.colimit.left[(0, 1), "*", x] for x in (0, 1)], [0, 1])
        J1 = FiniteFunctor(self.point, self.interval, {"*": 1}, {("id", "*"): (1, 1)})
        L1 = left_kan(J1, self.finite_set(2))
        self.assertEqual([len(L1.colimit.fibers[a, "*"]) for a in (0, 1)], [0, 2])

    def test_kan_unit_universal_bijection_and_not_just_fiber_counts(self):
        J = FiniteFunctor(self.point, self.interval, {"*": 0}, {("id", "*"): (0, 0)})
        D = self.finite_set(2)
        K = left_kan(J, D)
        T = profunctor_from_functions(self.interval, self.point,
            {(0, "*"): (0, 1), (1, "*"): (0,)},
            lambda f, b, x: 0 if f == (0, 1) else x, lambda a, g, x: x)
        etas = list(all_natural_maps(D, restrict_diagram(J, T)))
        factors = list(all_natural_maps(K.colimit, T))
        self.assertEqual(len(etas), 4)
        self.assertEqual(len(factors), 4)
        for eta in etas:
            self.assertEqual(K.restrict_factor(K.factor_kan(T, eta)), eta)
        for alpha in factors:
            self.assertEqual(K.factor_kan(T, K.restrict_factor(alpha)), alpha)
        self.assertEqual(K.factor_kan(K.colimit, K.unit), identity_transformation(K.colimit))

    def test_finite_weighted_fubini_nontrivial_coend_relations(self):
        W, V, D = self.action(True), identity_profunctor(self.c2), self.action(False)
        result = weighted_fubini(W, V, D)
        iso = result["comparison"]
        self.assertEqual(len(iso.forward), 2)
        for key, image in iso.forward.items():
            self.assertEqual(iso.inverse[key[0], key[1], image], key[2])
        self.assertTrue(any(len(group) > 1 for groups in result["left"].coend.classes.values()
                            for group in groups))

    def test_family_representation_branching_and_nonbijective_transport(self):
        B = discrete_category(("b", "c"))
        P = discrete_profunctor(self.point, B, {("*", b): (0,) for b in B.objects})
        self.assertEqual(representability(P)["status"], "not_representable")
        result = family_representability(P, 2, 4)
        self.assertEqual(result["status"], "family_represented")
        self.assertEqual(len(result["witness"].families["*"]), 2)
        # Two summands at stage zero coalesce under the source arrow.
        Q = profunctor_from_functions(self.interval, self.point,
            {(0, "*"): (0, 1), (1, "*"): (0,)},
            lambda f, b, x: 0 if f == (0, 1) else x, lambda a, g, x: x)
        witness = certify_family_representation(Q, {0: (("*", 0), ("*", 1)), 1: (("*", 0),)})
        self.assertEqual(witness.transport[(0, 1), 0][0], 0)
        self.assertEqual(witness.transport[(0, 1), 1][0], 0)
        witness.comparison  # Native bijection already checked; summand transport is not bijective.

    def test_family_overlap_hostile_and_size_budget_scope(self):
        P = self.finite_set(1)
        with self.assertRaisesRegex(GuardError, "overlap"):
            certify_family_representation(P, {"*": (("*", 0), ("*", 0))})
        Q = self.finite_set(2)
        self.assertEqual(family_representability(Q, 1, 3)["status"], "no_family_within_bound")
        self.assertEqual(family_representability(Q, 2, 3)["status"], "budget_stop")
        self.assertEqual(family_representability(Q, 2, 4)["status"], "family_represented")
        self.assertEqual(family_representability(self.finite_set(0), 0, 1)["status"], "family_represented")
        with self.assertRaises(GuardError):
            family_representability(P, True, 4)

    def test_family_transport_nonidentity_arrow_and_actual_overlap(self):
        P = identity_profunctor(self.interval)
        witness = certify_family_representation(P, {a: ((a, (a, a)),) for a in (0, 1)})
        self.assertEqual(witness.transport[(0, 1), 0], (0, (0, 1)))
        # B is the opposite of the branching-with-common-upper-bound poset.
        B = poset_category((0, 1, 2), lambda a, b: a == b or a == 2)
        Q = self.constant(self.point, B, 1)
        with self.assertRaisesRegex(GuardError, "overlap"):
            certify_family_representation(Q, {"*": ((0, 0), (1, 0))})
        free_action_obstruction = self.constant(self.point, self.c2, 1)
        self.assertEqual(family_representability(free_action_obstruction, 3, 2)["status"],
                         "no_family_within_bound")


if __name__ == "__main__":
    unittest.main()
