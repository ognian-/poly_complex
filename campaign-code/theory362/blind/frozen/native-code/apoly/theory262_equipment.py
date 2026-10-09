"""Finite Set equipment cells and right residuals, with actual universal witnesses.

P:A x B^op -> Set. Composition(P,H) means H after P. No localization,
model-category executor, automatic representability, or atlas promotion.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations, product

from theory260_equipment import (
    FiniteFunctor, FiniteProfunctor, GuardError, NaturalBijection,
    associator, coend_compose, companion, compose_functors, conjoint, frozen,
    identity_functor, profunctor_from_functions, require,
)


def _budget(value):
    require(type(value) is int and value >= 0, "nonnegative integer budget")


def _coordinates(P):
    return tuple((a, b, x) for (a, b), xs in P.fibers.items() for x in xs)


@dataclass(frozen=True)
class NaturalTransformation:
    source: FiniteProfunctor
    target: FiniteProfunctor
    components: dict  # (a,b,x) -> target element; need not be invertible

    def __post_init__(self):
        P, Q = self.source, self.target
        require(P.A == Q.A and P.B == Q.B, "transformation endpoint mismatch")
        object.__setattr__(self, "components", frozen(self.components))
        t = self.components
        require(set(t) == set(_coordinates(P)), "transformation exact domain")
        for (a, b, x), y in t.items():
            require(y in Q.fibers[a, b], "transformation target fiber")
        for (f, b, x), y in P.left.items():
            require(t[P.A.target[f], b, y] == Q.left[f, b, t[P.A.source[f], b, x]],
                    "left naturality")
        for (a, g, x), y in P.right.items():
            require(t[a, P.B.source[g], y] == Q.right[a, g, t[a, P.B.target[g], x]],
                    "right naturality")

    def as_bijection(self):
        """A separately checked upgrade; never presumed by construction."""
        return NaturalBijection(self.source, self.target, self.components)


def identity_transformation(P):
    return NaturalTransformation(P, P, {key: key[2] for key in _coordinates(P)})


def compose_transformations(first, second):
    require(first.target == second.source, "transformation composition mismatch")
    return NaturalTransformation(first.source, second.target,
        {(a, b, x): second.components[a, b, y]
         for (a, b, x), y in first.components.items()})


@dataclass(frozen=True)
class FunctorTransformation:
    source: FiniteFunctor
    target: FiniteFunctor
    components: dict  # a -> arrow F(a) -> G(a)

    def __post_init__(self):
        F, G = self.source, self.target
        require(F.A == G.A and F.B == G.B, "functor transformation endpoints")
        object.__setattr__(self, "components", frozen(self.components))
        require(set(self.components) == set(F.A.objects), "functor transformation domain")
        for a, h in self.components.items():
            require(h in F.B.hom(F.object_map[a], G.object_map[a]),
                    "functor transformation component type")
        for f in F.A.arrows:
            require(F.B.comp(G.arrow_map[f], self.components[F.A.source[f]])
                    == F.B.comp(self.components[F.A.target[f]], F.arrow_map[f]),
                    "functor transformation naturality")


def compose_functor_transformations(first, second):
    require(first.target == second.source, "functor transformation composition")
    return FunctorTransformation(first.source, second.target,
        {a: first.source.B.comp(second.components[a], first.components[a])
         for a in first.source.A.objects})


def companion_transformation(eta):
    F, G = eta.source, eta.target
    return NaturalTransformation(companion(F), companion(G),
        {(a, b, h): F.B.comp(eta.components[a], h)
         for a, b, h in _coordinates(companion(F))})


@dataclass(frozen=True)
class ProfunctorSquare:
    """P:A→B over Q:C→D with vertical F:A→C, G:B→D.

    Components P(a,b)→Q(Fa,Gb), retaining both nonidentity boundaries.
    """
    source: FiniteProfunctor
    target: FiniteProfunctor
    left_boundary: FiniteFunctor
    right_boundary: FiniteFunctor
    components: dict

    def __post_init__(self):
        P, Q, F, G = self.source, self.target, self.left_boundary, self.right_boundary
        require(F.A == P.A and F.B == Q.A and G.A == P.B and G.B == Q.B,
                "square boundary endpoint mismatch")
        object.__setattr__(self, "components", frozen(self.components))
        t = self.components
        require(set(t) == set(_coordinates(P)), "square exact domain")
        for (a, b, x), y in t.items():
            require(y in Q.fibers[F.object_map[a], G.object_map[b]], "square target fiber")
        for (f, b, x), y in P.left.items():
            require(t[P.A.target[f], b, y]
                    == Q.left[F.arrow_map[f], G.object_map[b], t[P.A.source[f], b, x]],
                    "square left naturality")
        for (a, g, x), y in P.right.items():
            require(t[a, P.B.source[g], y]
                    == Q.right[F.object_map[a], G.arrow_map[g], t[a, P.B.target[g], x]],
                    "square right naturality")


def transformation_square(alpha):
    return ProfunctorSquare(alpha.source, alpha.target,
        identity_functor(alpha.source.A), identity_functor(alpha.source.B), alpha.components)


def vertical_compose_squares(first, second):
    require(first.target == second.source, "vertical square composition mismatch")
    F, G = first.left_boundary, first.right_boundary
    return ProfunctorSquare(first.source, second.target,
        compose_functors(F, second.left_boundary), compose_functors(G, second.right_boundary),
        {(a, b, x): second.components[F.object_map[a], G.object_map[b], y]
         for (a, b, x), y in first.components.items()})


def horizontal_compose_squares(first, second):
    require(first.right_boundary == second.left_boundary,
            "horizontal square shared boundary mismatch")
    top = coend_compose(first.source, second.source)
    bottom = coend_compose(first.target, second.target)
    F, G, J = first.left_boundary, first.right_boundary, second.right_boundary
    values = {}
    for (a, c), groups in top.classes.items():
        for i, group in enumerate(groups):
            images = {bottom.raw_to_class[F.object_map[a], J.object_map[c]][
                G.object_map[b], first.components[a, b, p], second.components[b, c, q]]
                for b, p, q in group}
            require(len(images) == 1, "square must descend through every coend representative")
            values[a, c, i] = next(iter(images))
    return ProfunctorSquare(top.profunctor, bottom.profunctor, F, J, values)


def horizontal_transformations(first, second):
    square = horizontal_compose_squares(transformation_square(first), transformation_square(second))
    return NaturalTransformation(square.source, square.target, square.components)


def whisker_after(alpha, H):
    """Postcompose alpha by H: H alpha."""
    return horizontal_transformations(alpha, identity_transformation(H))


def whisker_before(X, alpha):
    """Precompose alpha by X: alpha X."""
    return horizontal_transformations(identity_transformation(X), alpha)


def bend_square(square):
    """Companion mate G_* P → Q F_*; this map need not be invertible."""
    P, Q, F, G = square.source, square.target, square.left_boundary, square.right_boundary
    source = coend_compose(P, companion(G))
    target = coend_compose(companion(F), Q)
    values = {}
    for (a, d), groups in source.classes.items():
        for i, group in enumerate(groups):
            images = {target.raw_to_class[a, d][F.object_map[a], Q.A.identities[F.object_map[a]],
                Q.right[F.object_map[a], k, square.components[a, b, p]]]
                for b, p, k in group}
            require(len(images) == 1, "mate coend descent")
            values[a, d, i] = next(iter(images))
    return NaturalTransformation(source.profunctor, target.profunctor, values)


def unbend_square(P, Q, F, G, mate):
    source, target = coend_compose(P, companion(G)), coend_compose(companion(F), Q)
    require(mate.source == source.profunctor and mate.target == target.profunctor,
            "mate endpoints do not name the supplied square")
    values = {}
    for a, b, p in _coordinates(P):
        d = G.object_map[b]
        i = source.raw_to_class[a, d][b, p, Q.B.identities[d]]
        j = mate.components[a, d, i]
        images = {Q.left[h, d, q] for c, h, q in target.classes[a, d][j]}
        require(len(images) == 1, "unmate coend descent")
        values[a, b, p] = next(iter(images))
    return ProfunctorSquare(P, Q, F, G, values)


def companion_adjunction(F):
    """Explicit companion/conjoint unit and counit, not vertical adjointness."""
    from theory260_equipment import identity_profunctor
    P, Q = companion(F), conjoint(F)
    QP, PQ = coend_compose(P, Q), coend_compose(Q, P)
    IA, IB = identity_profunctor(F.A), identity_profunctor(F.B)
    unit = NaturalTransformation(IA, QP.profunctor,
        {(a, ap, h): QP.raw_to_class[a, ap][F.object_map[ap], F.arrow_map[h],
                      F.B.identities[F.object_map[ap]]]
         for a, ap, h in _coordinates(IA)})
    values = {}
    for (b, bp), groups in PQ.classes.items():
        for j, group in enumerate(groups):
            images = {F.B.comp(q, p) for a, q, p in group}
            require(len(images) == 1, "counit balance")
            values[b, bp, j] = next(iter(images))
    counit = NaturalTransformation(PQ.profunctor, IB, values)
    return {"unit": unit, "counit": counit, "companion": P, "conjoint": Q}


@dataclass(frozen=True)
class InternalHomWitness:
    H: FiniteProfunctor
    Z: FiniteProfunctor
    profunctor: FiniteProfunctor
    coordinates: dict  # b -> ((c,h),...); phi is a tuple in this order
    evaluation: NaturalTransformation
    candidates_tested: int

    def transpose(self, X, alpha):
        require(X.A == self.Z.A and X.B == self.H.A, "transpose input endpoints")
        composite = coend_compose(X, self.H)
        require(alpha.source == composite.profunctor and alpha.target == self.Z,
                "transpose requires the named composite and target")
        result = NaturalTransformation(X, self.profunctor,
            {(a, b, x): tuple(alpha.components[a, c, composite.raw_to_class[a, c][b, x, h]]
                             for c, h in self.coordinates[b])
             for a, b, x in _coordinates(X)})
        require(self.untranspose(X, result) == alpha, "transpose round trip")
        return result

    def untranspose(self, X, beta):
        require(beta.source == X and beta.target == self.profunctor,
                "untranspose requires the named input and residual")
        return compose_transformations(whisker_after(beta, self.H), self.evaluation)


def right_internal_hom(H, Z, budget=10000):
    """Construct [H,Z](a,b)=Nat(H(b,-),Z(a,-)), or return budget_stop.

    A unit of budget is one complete proposed row-function family, including
    the empty function. A partial enumeration never yields a residual object.
    """
    _budget(budget)
    require(H.B == Z.B, "right internal Hom common target mismatch")
    A, B, C = Z.A, H.A, H.B
    coords = {b: tuple((c, h) for c in C.objects for h in H.fibers[b, c]) for b in B.objects}
    indexes = {b: {key: i for i, key in enumerate(xs)} for b, xs in coords.items()}
    fibers, used, tested = {}, 0, []
    for a, b in product(A.objects, B.objects):
        accepted = []
        for phi in product(*(Z.fibers[a, c] for c, h in coords[b])):
            if used == budget:
                return {"status": "budget_stop", "candidates_tested": used, "budget": budget,
                        "next_candidate": (a, b, phi), "completed_fibers": len(fibers),
                        "tested": tuple(tested),
                        "reopening": "increase candidate budget; no residual or absence claimed"}
            used += 1
            violation = next(({"arrow": g, "element": h,
                               "source_image": phi[indexes[b][C.source[g], H.right[b, g, h]]],
                               "target_action": Z.right[a, g, phi[indexes[b][C.target[g], h]]]}
                              for g in C.arrows for h in H.fibers[b, C.target[g]]
                              if phi[indexes[b][C.source[g], H.right[b, g, h]]]
                              != Z.right[a, g, phi[indexes[b][C.target[g], h]]]), None)
            tested.append({"fiber": (a, b), "function": phi, "accepted": violation is None,
                           "first_naturality_failure": violation})
            if violation is None:
                accepted.append(phi)
        fibers[a, b] = tuple(accepted)
    K = profunctor_from_functions(A, B, fibers,
        lambda f, b, phi: tuple(Z.left[f, c, phi[i]] for i, (c, h) in enumerate(coords[b])),
        lambda a, g, phi: tuple(phi[indexes[B.target[g]][c, H.left[g, c, h]]]
                               for c, h in coords[B.source[g]]))
    KH = coend_compose(K, H)
    values = {}
    for (a, c), groups in KH.classes.items():
        for i, group in enumerate(groups):
            images = {phi[indexes[b][c, h]] for b, phi, h in group}
            require(len(images) == 1, "evaluation must balance all intermediate arrows")
            values[a, c, i] = next(iter(images))
    evaluation = NaturalTransformation(KH.profunctor, Z, values)
    witness = InternalHomWitness(H, Z, K, frozen(coords), evaluation, used)
    return {"status": "constructed", "witness": witness, "candidates_tested": used,
            "budget": budget, "tested": tuple(tested), "scope": "supplied finite Set profunctors only"}


def search_transformation(P, Q, budget=10000):
    """Bounded exhaustive natural-map search, not invertibility search."""
    _budget(budget)
    require(P.A == Q.A and P.B == Q.B, "search transformation endpoints")
    coords, used, tested = _coordinates(P), 0, []
    for values in product(*(Q.fibers[a, b] for a, b, x in coords)):
        if used == budget:
            return {"status": "budget_stop", "candidates_tested": used, "budget": budget,
                    "next_candidate": values, "coordinate_order": coords, "tested": tuple(tested),
                    "reopening": "increase finite function-table budget; no absence claimed"}
        used += 1
        try:
            alpha = NaturalTransformation(P, Q, dict(zip(coords, values)))
        except GuardError as failure:
            tested.append({"values": values, "accepted": False, "failure": str(failure)})
            continue
        tested.append({"values": values, "accepted": True})
        return {"status": "found", "witness": alpha, "candidates_tested": used, "budget": budget,
                "coordinate_order": coords, "tested": tuple(tested)}
    return {"status": "no_natural_transformation", "candidates_tested": used, "budget": budget,
            "coordinate_order": coords, "tested": tuple(tested),
            "scope": "all component functions between the supplied finite profunctors",
            "reopening": "change the named source/target or receiver; this is not a global no-path"}


def backward_residual(H, Z, X, internal_hom_budget=10000, search_budget=10000):
    """Find a checked HX→Z through X→[H,Z], without asserting isomorphism."""
    _budget(internal_hom_budget)
    _budget(search_budget)
    require(X.A == Z.A and X.B == H.A and H.B == Z.B, "residual named endpoints")
    residual = right_internal_hom(H, Z, internal_hom_budget)
    if residual["status"] != "constructed":
        return {"status": "residual_budget_stop", "residual_construction": residual,
                "automatic_promotions": 0}
    witness = residual["witness"]
    search = search_transformation(X, witness.profunctor, search_budget)
    result = {"status": search["status"], "residual": witness,
              "residual_candidates_tested": residual["candidates_tested"],
              "residual_tested": residual["tested"],
              "search": search, "automatic_promotions": 0}
    if search["status"] == "found":
        beta = search["witness"]
        alpha = witness.untranspose(X, beta)
        require(witness.transpose(X, alpha) == beta, "residual inverse round trip")
        result.update({"residual_map": beta, "goal_map": alpha,
                       "claim": "natural comparison on named objects; no equivalence or representability"})
    return result


@dataclass(frozen=True)
class WeightedColimitWitness:
    weight: FiniteProfunctor
    diagram: FiniteProfunctor  # C→point, hence a finite covariant Set diagram
    coend: object

    @property
    def colimit(self):
        return self.coend.profunctor

    def factor_cocone(self, target, values):
        """values[(a,c,w,d)] in target(a,*); checks balance and A-naturality."""
        W, D = self.weight, self.diagram
        require(target.A == W.A and target.B == D.B, "weighted cocone target endpoints")
        point = D.B.objects[0]
        expected = {(a, c, w, d) for a in W.A.objects for c in W.B.objects
                    for w in W.fibers[a, c] for d in D.fibers[c, point]}
        require(set(values) == expected, "weighted cocone exact domain")
        factored = {}
        for a in W.A.objects:
            raw = {(c, w, d): values[a, c, w, d] for c, w, d in self.coend.raw_to_class[a, point]}
            factored.update({(a, point, i): y for i, y in self.coend.factor(a, point, raw).items()})
        return NaturalTransformation(self.colimit, target, factored)

    def expand_cocone(self, alpha):
        require(alpha.source == self.colimit, "weighted map source mismatch")
        point = self.diagram.B.objects[0]
        return {(a, c, w, d): alpha.components[a, point, i]
                for a in self.weight.A.objects
                for (c, w, d), i in self.coend.raw_to_class[a, point].items()}

    def check_unique_factor(self, target, values, proposed):
        require(proposed == self.factor_cocone(target, values), "not the unique natural cocone factor")
        return True


def weighted_colimit(W, D):
    require(len(D.B.objects) == 1 and len(D.B.arrows) == 1,
            "Set diagram must have terminal point target")
    return WeightedColimitWitness(W, D, coend_compose(W, D))


def restrict_diagram(J, D):
    """Strict precomposition of a finite Set diagram by the supplied functor."""
    require(J.B == D.A, "diagram restriction endpoints")
    require(len(D.B.objects) == 1 and len(D.B.arrows) == 1,
            "Set diagram must have terminal point target")
    return profunctor_from_functions(J.A, D.B,
        {(a, b): D.fibers[J.object_map[a], b] for a in J.A.objects for b in D.B.objects},
        lambda f, b, x: D.left[J.arrow_map[f], b, x],
        lambda a, g, x: D.right[J.object_map[a], g, x])


@dataclass(frozen=True)
class LeftKanWitness(WeightedColimitWitness):
    index_functor: FiniteFunctor

    @property
    def unit(self):
        J, D = self.index_functor, self.diagram
        point = D.B.objects[0]
        return NaturalTransformation(D, restrict_diagram(J, self.colimit),
            {(c, point, x): self.coend.raw_to_class[J.object_map[c], point][
                c, J.B.identities[J.object_map[c]], x]
             for c in J.A.objects for x in D.fibers[c, point]})

    def factor_kan(self, target, eta):
        """Nat(D,target J) → Nat(Lan_J D,target), including the actual unit."""
        J, D = self.index_functor, self.diagram
        require(eta.source == D and eta.target == restrict_diagram(J, target),
                "Kan cocone must target the supplied restricted diagram")
        point = D.B.objects[0]
        values = {(a, c, h, x): target.left[h, point, eta.components[c, point, x]]
                  for a in J.B.objects for c in J.A.objects
                  for h in J.B.hom(J.object_map[c], a) for x in D.fibers[c, point]}
        answer = self.factor_cocone(target, values)
        require(self.restrict_factor(answer) == eta, "Kan unit factorization")
        return answer

    def restrict_factor(self, alpha):
        require(alpha.source == self.colimit, "Kan factor source mismatch")
        J, D = self.index_functor, self.diagram
        point = D.B.objects[0]
        eta = self.unit
        return NaturalTransformation(D, restrict_diagram(J, alpha.target),
            {(c, point, x): alpha.components[J.object_map[c], point, eta.components[c, point, x]]
             for c in J.A.objects for x in D.fibers[c, point]})


def left_kan(J, D):
    """Native finite Set Lan_J D as the J-conjoint weighted coend."""
    require(J.A == D.A, "left Kan diagram domain mismatch")
    weighted = weighted_colimit(conjoint(J), D)
    return LeftKanWitness(weighted.weight, D, weighted.coend, J)


def weighted_fubini(W, V, D):
    """Compare the two finite iterated weighted coends by actual reassociation."""
    WV = coend_compose(W, V)
    VD = weighted_colimit(V, D)
    left = weighted_colimit(WV.profunctor, D)
    right = weighted_colimit(W, VD.colimit)
    comparison = associator(W, V, D)
    require(comparison.source == left.colimit and comparison.target == right.colimit,
            "weighted Fubini endpoints")
    return {"left": left, "right": right, "comparison": comparison,
            "weight_composite": WV, "inner_colimit": VD}


@dataclass(frozen=True)
class FamilyRepresentation:
    source: FiniteProfunctor
    families: dict  # a -> tuple((representing object, universal element),...)
    coproduct: FiniteProfunctor
    comparison: NaturalBijection
    transport: dict  # (f,j) -> (target summand, arrow r_j→r'_k)


def certify_family_representation(P, families):
    """Supplied finite sums of representables, with reconstructed A-action.

    The cut motivation is separate from Leoncini. No cut equivalence claimed.
    """
    require(set(families) == set(P.A.objects), "family exact object domain")
    families = {a: tuple(tuple(pair) for pair in pairs) for a, pairs in families.items()}
    fibers, theta, inv = {}, {}, {}
    for a in P.A.objects:
        for pair in families[a]:
            require(len(pair) == 2, "family pair arity")
            r, u = pair
            require(r in P.B.objects and u in P.fibers[a, r], "family universal-element type")
        for b in P.B.objects:
            xs = tuple((j, h) for j, (r, u) in enumerate(families[a]) for h in P.B.hom(b, r))
            ys = [P.right[a, h, families[a][j][1]] for j, h in xs]
            require(len(set(ys)) == len(ys) and set(ys) == set(P.fibers[a, b]),
                    "family Yoneda map not bijective; overlap or uncovered element")
            fibers[a, b] = xs
            theta.update({(a, b, x): y for x, y in zip(xs, ys)})
            inv.update({(a, b, y): x for x, y in zip(xs, ys)})
    S = profunctor_from_functions(P.A, P.B, fibers,
        lambda f, b, x: inv[P.A.target[f], b, P.left[f, b, theta[P.A.source[f], b, x]]],
        lambda a, g, x: (x[0], P.B.comp(x[1], g)))
    transport = {(f, j): inv[P.A.target[f], r, P.left[f, r, u]]
                 for f in P.A.arrows for j, (r, u) in enumerate(families[P.A.source[f]])}
    return FamilyRepresentation(P, frozen(families), S, NaturalBijection(S, P, theta), frozen(transport))


def family_representability(P, max_family_size=4, budget=10000):
    """Bounded subset search for row sums; the size bound remains explicit."""
    _budget(budget)
    _budget(max_family_size)
    families, used = {}, 0
    for a in P.A.objects:
        candidates = tuple((r, u) for r in P.B.objects for u in P.fibers[a, r])
        found = False
        for size in range(min(max_family_size, len(candidates)) + 1):
            for choices in combinations(candidates, size):
                if used == budget:
                    return {"status": "budget_stop", "candidates_tested": used, "budget": budget,
                            "max_family_size": max_family_size, "next_candidate": (a, choices),
                            "reopening": "increase candidate budget or supplied family-size bound"}
                used += 1
                if all((lambda ys: len(set(ys)) == len(ys) and set(ys) == set(P.fibers[a, b]))(
                        [P.right[a, h, u] for r, u in choices for h in P.B.hom(b, r)])
                       for b in P.B.objects):
                    families[a], found = choices, True
                    break
            if found:
                break
        if not found:
            return {"status": "no_family_within_bound", "candidates_tested": used, "budget": budget,
                    "max_family_size": max_family_size, "exhausted_source_object": a,
                    "scope": "finite sums up to stated size in supplied target",
                    "reopening": "increase family-size bound or change target/receiver"}
    return {"status": "family_represented", "witness": certify_family_representation(P, families),
            "candidates_tested": used, "budget": budget, "max_family_size": max_family_size}
