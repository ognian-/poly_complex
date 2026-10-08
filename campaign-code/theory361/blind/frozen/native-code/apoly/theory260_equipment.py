"""Exact finite ordinary Set-profunctors; no enriched localization or promotion.

Convention: P:A x B^op -> Set; composition(P,Q) means Q after P.
All labels are hashable; supplied sequences have deterministic order. Tables
are copied and read-only after validation. Search bounds concern universal
elements only, never turn an unfinished search into nonrepresentability.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from types import MappingProxyType


class GuardError(ValueError):
    """Malformed finite categorical input, distinct from a mathematical no."""


def require(condition, message):
    if not condition:
        raise GuardError(message)


def frozen(table):
    return MappingProxyType(dict(table))


def distinct(values, name):
    values = tuple(values)
    require(len(set(values)) == len(values), "duplicate " + name)
    return values


@dataclass(frozen=True)
class FiniteCategory:
    objects: tuple
    arrows: tuple
    source: dict
    target: dict
    identities: dict
    composition: dict  # (g,f) -> g after f

    def __post_init__(self):
        object.__setattr__(self, "objects", distinct(self.objects, "objects"))
        object.__setattr__(self, "arrows", distinct(self.arrows, "arrows"))
        for key in ("source", "target", "identities", "composition"):
            object.__setattr__(self, key, frozen(getattr(self, key)))
        O, E = set(self.objects), set(self.arrows)
        require(set(self.source) == E == set(self.target), "arrow endpoint domain")
        require(set(self.source.values()) <= O and set(self.target.values()) <= O,
                "arrow endpoint outside objects")
        require(set(self.identities) == O, "identity domain")
        for a, i in self.identities.items():
            require(i in E and self.source[i] == a == self.target[i], "identity type")
        pairs = {(g, f) for g in E for f in E if self.target[f] == self.source[g]}
        require(set(self.composition) == pairs, "composition must cover exactly composable pairs")
        for (g, f), h in self.composition.items():
            require(h in E and self.source[h] == self.source[f]
                    and self.target[h] == self.target[g], "composite endpoint")
        for f in E:
            require(self.comp(self.identities[self.target[f]], f) == f
                    == self.comp(f, self.identities[self.source[f]]), "identity law")
        for h, g, f in product(self.arrows, repeat=3):
            if (h, g) in pairs and (g, f) in pairs:
                require(self.comp(h, self.comp(g, f)) == self.comp(self.comp(h, g), f),
                        "associativity law")

    def comp(self, g, f):
        return self.composition[g, f]

    def hom(self, a, b):
        return tuple(f for f in self.arrows if self.source[f] == a and self.target[f] == b)


@dataclass(frozen=True)
class FiniteFunctor:
    A: FiniteCategory
    B: FiniteCategory
    object_map: dict
    arrow_map: dict

    def __post_init__(self):
        object.__setattr__(self, "object_map", frozen(self.object_map))
        object.__setattr__(self, "arrow_map", frozen(self.arrow_map))
        require(set(self.object_map) == set(self.A.objects), "functor object domain")
        require(set(self.arrow_map) == set(self.A.arrows), "functor arrow domain")
        require(set(self.object_map.values()) <= set(self.B.objects), "functor object target")
        require(set(self.arrow_map.values()) <= set(self.B.arrows), "functor arrow target")
        for a in self.A.objects:
            require(self.arrow_map[self.A.identities[a]] == self.B.identities[self.object_map[a]],
                    "functor identity law")
        for f in self.A.arrows:
            require(self.B.source[self.arrow_map[f]] == self.object_map[self.A.source[f]]
                    and self.B.target[self.arrow_map[f]] == self.object_map[self.A.target[f]],
                    "functor arrow type")
        for (g, f), h in self.A.composition.items():
            require(self.arrow_map[h] == self.B.comp(self.arrow_map[g], self.arrow_map[f]),
                    "functor composition law")


def identity_functor(C):
    return FiniteFunctor(C, C, {a: a for a in C.objects}, {f: f for f in C.arrows})


def compose_functors(F, G):
    require(F.B == G.A, "functor composition endpoint mismatch")
    return FiniteFunctor(F.A, G.B, {a: G.object_map[F.object_map[a]] for a in F.A.objects},
                         {f: G.arrow_map[F.arrow_map[f]] for f in F.A.arrows})


@dataclass(frozen=True)
class FiniteProfunctor:
    A: FiniteCategory
    B: FiniteCategory
    fibers: dict  # (a,b) -> finite tuple
    left: dict  # (f:a->a', b, p in P(a,b)) -> P(a',b)
    right: dict  # (a, g:b->b', p in P(a,b')) -> P(a,b)

    def __post_init__(self):
        object.__setattr__(self, "fibers", frozen({k: distinct(v, "fiber elements")
                                                  for k, v in self.fibers.items()}))
        object.__setattr__(self, "left", frozen(self.left))
        object.__setattr__(self, "right", frozen(self.right))
        require(set(self.fibers) == set(product(self.A.objects, self.B.objects)), "fiber domain")
        lk = {(f, b, p) for f in self.A.arrows for b in self.B.objects
              for p in self.fibers[self.A.source[f], b]}
        rk = {(a, g, p) for a in self.A.objects for g in self.B.arrows
              for p in self.fibers[a, self.B.target[g]]}
        require(set(self.left) == lk, "left action domain")
        require(set(self.right) == rk, "right action domain")
        for (f, b, _), q in self.left.items():
            require(q in self.fibers[self.A.target[f], b], "left action target")
        for (a, g, _), q in self.right.items():
            require(q in self.fibers[a, self.B.source[g]], "right action target")
        for (a, b), elements in self.fibers.items():
            for p in elements:
                require(self.left[self.A.identities[a], b, p] == p
                        == self.right[a, self.B.identities[b], p], "action identity law")
        for (g, f), h in self.A.composition.items():
            for b in self.B.objects:
                for p in self.fibers[self.A.source[f], b]:
                    require(self.left[h, b, p] == self.left[g, b, self.left[f, b, p]],
                            "left action composition")
        for (h, g), k in self.B.composition.items():
            for a in self.A.objects:
                for p in self.fibers[a, self.B.target[h]]:
                    require(self.right[a, k, p] == self.right[a, g, self.right[a, h, p]],
                            "right action composition")
        for f in self.A.arrows:
            for g in self.B.arrows:
                for p in self.fibers[self.A.source[f], self.B.target[g]]:
                    require(self.right[self.A.target[f], g, self.left[f, self.B.target[g], p]]
                            == self.left[f, self.B.source[g], self.right[self.A.source[f], g, p]],
                            "left/right actions must commute")


def profunctor_from_functions(A, B, fibers, left, right):
    """Materialize total action tables; FiniteProfunctor checks every law."""
    return FiniteProfunctor(A, B, fibers,
        {(f, b, p): left(f, b, p) for f in A.arrows for b in B.objects
         for p in fibers[A.source[f], b]},
        {(a, g, p): right(a, g, p) for a in A.objects for g in B.arrows
         for p in fibers[a, B.target[g]]})


@dataclass(frozen=True)
class NaturalBijection:
    source: FiniteProfunctor
    target: FiniteProfunctor
    forward: dict  # (a,b,p) -> q
    inverse: dict | None = None

    def __post_init__(self):
        P, Q = self.source, self.target
        require(P.A == Q.A and P.B == Q.B, "natural bijection endpoint mismatch")
        expected = {(a, b, p) for (a, b), xs in P.fibers.items() for p in xs}
        require(set(self.forward) == expected, "natural bijection domain")
        inv = {}
        for (a, b), xs in P.fibers.items():
            ys = [self.forward[a, b, p] for p in xs]
            require(len(set(ys)) == len(ys) and set(ys) == set(Q.fibers[a, b]),
                    "component is not a bijection")
            inv.update({(a, b, self.forward[a, b, p]): p for p in xs})
        for (f, b, p), q in P.left.items():
            require(self.forward[P.A.target[f], b, q]
                    == Q.left[f, b, self.forward[P.A.source[f], b, p]], "left naturality")
        for (a, g, p), q in P.right.items():
            require(self.forward[a, P.B.source[g], q]
                    == Q.right[a, g, self.forward[a, P.B.target[g], p]], "right naturality")
        if self.inverse is not None:
            require(dict(self.inverse) == inv, "incorrect supplied inverse")
        object.__setattr__(self, "forward", frozen(self.forward))
        object.__setattr__(self, "inverse", frozen(inv))


def companion(F):
    """F_* (a,b)=B(b,F(a)), not its opposite variance."""
    return profunctor_from_functions(F.A, F.B,
        {(a, b): F.B.hom(b, F.object_map[a]) for a in F.A.objects for b in F.B.objects},
        lambda f, b, h: F.B.comp(F.arrow_map[f], h),
        lambda a, g, h: F.B.comp(h, g))


def conjoint(F):
    """F^* (b,a)=B(F(a),b), the ordinary horizontal right adjoint."""
    return profunctor_from_functions(F.B, F.A,
        {(b, a): F.B.hom(F.object_map[a], b) for b in F.B.objects for a in F.A.objects},
        lambda g, a, h: F.B.comp(g, h),
        lambda b, f, h: F.B.comp(h, F.arrow_map[f]))


def identity_profunctor(C):
    return companion(identity_functor(C))


def components(vertices, edges):
    """Undirected components, preserving input order, including isolated vertices."""
    parent = {v: v for v in vertices}

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for x, y in edges:
        parent[root(y)] = root(x)
    groups = {}
    for v in vertices:
        groups.setdefault(root(v), []).append(v)
    return tuple(tuple(group) for group in groups.values())


@dataclass(frozen=True)
class CoendComposite:
    first: FiniteProfunctor
    second: FiniteProfunctor
    profunctor: FiniteProfunctor
    classes: dict
    raw_to_class: dict
    relations: dict

    def factor(self, a, c, balanced_map):
        """Unique induced function from this quotient to any supplied codomain.

        The codomain values only need equality; checking generator balance is
        sufficient. Returned dict maps every quotient class to its value.
        """
        raw = self.raw_to_class[a, c]
        require(set(balanced_map) == set(raw), "balanced map domain")
        require(all(balanced_map[x] == balanced_map[y] for x, y in self.relations[a, c]),
                "map is not balanced over intermediate arrows")
        result = {i: balanced_map[group[0]] for i, group in enumerate(self.classes[a, c])}
        require(all(result[i] == balanced_map[x] for x, i in raw.items()), "quotient factorization")
        return result

    def check_factor(self, a, c, balanced_map, proposed):
        """Check both existence and uniqueness for a proposed quotient map."""
        require(dict(proposed) == self.factor(a, c, balanced_map), "not the unique induced map")
        return True


def coend_compose(P, Q):
    require(P.B == Q.A, "profunctor composition endpoint mismatch")
    A, B, C = P.A, P.B, Q.B
    classes, indexes, relations = {}, {}, {}
    for a, c in product(A.objects, C.objects):
        raw = tuple((b, p, q) for b in B.objects for p in P.fibers[a, b] for q in Q.fibers[b, c])
        edges = tuple(((B.source[g], P.right[a, g, p], q),
                       (B.target[g], p, Q.left[g, c, q]))
                      for g in B.arrows for p in P.fibers[a, B.target[g]]
                      for q in Q.fibers[B.source[g], c])
        classes[a, c] = components(raw, edges)
        indexes[a, c] = frozen({x: i for i, group in enumerate(classes[a, c]) for x in group})
        relations[a, c] = edges

    def l(f, c, i):
        images = {indexes[A.target[f], c][b, P.left[f, b, p], q]
                  for b, p, q in classes[A.source[f], c][i]}
        require(len(images) == 1, "left action must descend to quotient")
        return next(iter(images))

    def r(a, h, i):
        images = {indexes[a, C.source[h]][b, p, Q.right[b, h, q]]
                  for b, p, q in classes[a, C.target[h]][i]}
        require(len(images) == 1, "right action must descend to quotient")
        return next(iter(images))

    R = profunctor_from_functions(A, C, {ac: tuple(range(len(groups))) for ac, groups in classes.items()}, l, r)
    return CoendComposite(P, Q, R, frozen(classes), frozen(indexes), frozen(relations))


def _quotient_bijection(coend, target, formula):
    forward = {}
    for (a, b), groups in coend.classes.items():
        for i, group in enumerate(groups):
            images = {formula(a, b, raw) for raw in group}
            require(len(images) == 1, "comparison must respect coend equivalence")
            forward[a, b, i] = next(iter(images))
    return NaturalBijection(coend.profunctor, target, forward)


def unitors(P):
    left = coend_compose(identity_profunctor(P.A), P)
    right = coend_compose(P, identity_profunctor(P.B))
    return (_quotient_bijection(left, P, lambda a, b, x: P.left[x[1], b, x[2]]),
            _quotient_bijection(right, P, lambda a, b, x: P.right[a, x[2], x[1]]))


def companion_comparison(F, G):
    require(F.B == G.A, "companion comparison endpoint mismatch")
    result = coend_compose(companion(F), companion(G))
    return _quotient_bijection(result, companion(compose_functors(F, G)),
                               lambda a, c, x: G.B.comp(G.arrow_map[x[1]], x[2]))


def associator(P, Q, R):
    PQ, QR = coend_compose(P, Q), coend_compose(Q, R)
    left = coend_compose(PQ.profunctor, R)
    right = coend_compose(P, QR.profunctor)
    forward = {}
    for (a, d), groups in left.classes.items():
        for i, group in enumerate(groups):
            images = {right.raw_to_class[a, d][b, p, QR.raw_to_class[b, d][c, q, r]]
                      for c, pq, r in group for b, p, q in PQ.classes[a, c][pq]}
            require(len(images) == 1, "associator must respect both quotient relations")
            forward[a, d, i] = next(iter(images))
    return NaturalBijection(left.profunctor, right.profunctor, forward)


def representability(P, budget=10000):
    """Complete bounded universal-element search, with explicit Yoneda maps.

    A test spends one unit for each (source object, representing object,
    universal-element candidate). Negative output means one row is exhausted;
    budget_stop is inconclusive and records reopening by a larger budget.
    """
    require(type(budget) is int and budget >= 0, "nonnegative integer search budget")
    used, choices, row_maps, tested = 0, {}, {}, []
    for a in P.A.objects:
        found = False
        for r in P.B.objects:
            for u in P.fibers[a, r]:
                if used >= budget:
                    return {"status": "budget_stop", "candidates_tested": used, "budget": budget,
                            "next_candidate": (a, r, u), "tested": tuple(tested),
                            "reopening": "increase universal-element budget; no absence claim"}
                used += 1
                maps = {(b, h): P.right[a, h, u] for b in P.B.objects for h in P.B.hom(b, r)}
                bad = next((b for b in P.B.objects
                            if len(P.B.hom(b, r)) != len(P.fibers[a, b])
                            or set(maps[b, h] for h in P.B.hom(b, r)) != set(P.fibers[a, b])), None)
                # Object labels may include None, so do not use it as sentinel.
                good = all(len(P.B.hom(b, r)) == len(P.fibers[a, b])
                           and set(maps[b, h] for h in P.B.hom(b, r)) == set(P.fibers[a, b])
                           for b in P.B.objects)
                tested.append({"source": a, "representing": r, "element": u,
                               "bijective": good, "failing_fiber": bad})
                if good:
                    choices[a], row_maps[a], found = (r, u), maps, True
                    break
            if found:
                break
        if not found:
            return {"status": "not_representable", "candidates_tested": used, "budget": budget,
                    "exhausted_source_object": a, "tested": tuple(tested),
                    "scope": "all universal elements in supplied finite target category exhausted"}
    objects = {a: ru[0] for a, ru in choices.items()}
    arrows = {}
    for f in P.A.arrows:
        a, ap = P.A.source[f], P.A.target[f]
        r, u = choices[a]
        value = P.left[f, r, u]
        lifts = [h for h in P.B.hom(r, objects[ap]) if row_maps[ap][r, h] == value]
        require(len(lifts) == 1, "Yoneda reconstruction must give unique arrow")
        arrows[f] = lifts[0]
    F = FiniteFunctor(P.A, P.B, objects, arrows)
    iso = NaturalBijection(companion(F), P,
                           {(a, b, h): value for a, maps in row_maps.items() for (b, h), value in maps.items()})
    return {"status": "represented", "candidates_tested": used, "budget": budget,
            "universal_elements": frozen(choices), "functor": F, "bijection": iso,
            "tested": tuple(tested)}


def comma_category(F, b):
    """b downarrow F. Arrows (x,y,f) satisfy F(f) after x.arrow = y.arrow."""
    require(b in F.B.objects, "comma base object outside target")
    objects = tuple((a, h) for a in F.A.objects for h in F.B.hom(b, F.object_map[a]))
    arrows = tuple((x, y, f) for x in objects for y in objects for f in F.A.hom(x[0], y[0])
                   if F.B.comp(F.arrow_map[f], x[1]) == y[1])
    source = {e: e[0] for e in arrows}
    target = {e: e[1] for e in arrows}
    return FiniteCategory(objects, arrows, source, target,
        {x: (x, x, F.A.identities[x[0]]) for x in objects},
        {(g, f): (f[0], g[1], F.A.comp(g[2], f[2])) for g in arrows for f in arrows if f[1] == g[0]})


def terminal_certificate(C):
    """Explicit unique arrows to a terminal object, or None (not noncontractibility)."""
    for t in C.objects:
        if all(len(C.hom(x, t)) == 1 for x in C.objects):
            return {"object": t, "unique_arrows": {x: C.hom(x, t)[0] for x in C.objects}}
    return None


def finality(F):
    """Ordinary finality exact; nerve homotopy-finality deliberately partial."""
    panels = []
    for b in F.B.objects:
        C = comma_category(F, b)
        comps = components(C.objects, tuple((C.source[e], C.target[e]) for e in C.arrows))
        terminal = terminal_certificate(C)
        panels.append({"base": b, "comma": C, "components": comps,
                       "ordinary_final": len(comps) == 1, "terminal": terminal})
    ordinary = all(p["ordinary_final"] for p in panels)
    homotopy = ("not_homotopy_final" if not ordinary else
                "certified_homotopy_final" if all(p["terminal"] is not None for p in panels) else "unknown")
    return {"ordinary_final": ordinary, "homotopy_status": homotopy, "panels": tuple(panels),
            "homotopy_guard": "terminal comma objects certify; empty/disconnected disprove; otherwise unknown",
            "automatic_promotions": 0}


def functor_comparison(F):
    """Exact full-faithfulness/isotropy and essential-surjectivity checks."""
    failures = []
    for a, ap in product(F.A.objects, repeat=2):
        hs = F.A.hom(a, ap)
        image = tuple(F.arrow_map[h] for h in hs)
        target = F.B.hom(F.object_map[a], F.object_map[ap])
        if len(set(image)) != len(image) or set(image) != set(target):
            failures.append({"source_pair": (a, ap), "source_hom": hs, "target_hom": target, "image": image})
    missing = []
    for b in F.B.objects:
        equivalent = False
        for a in F.A.objects:
            fa = F.object_map[a]
            for f in F.B.hom(fa, b):
                for g in F.B.hom(b, fa):
                    if F.B.comp(g, f) == F.B.identities[fa] and F.B.comp(f, g) == F.B.identities[b]:
                        equivalent = True
        if not equivalent:
            missing.append(b)
    return {"fully_faithful": not failures, "essentially_surjective": not missing,
            "equivalence": not failures and not missing, "hom_failures": tuple(failures),
            "missing_essential_objects": tuple(missing)}


def discrete_category(objects):
    objects = tuple(objects)
    arrows = tuple(("id", a) for a in objects)
    return FiniteCategory(objects, arrows, {e: e[1] for e in arrows}, {e: e[1] for e in arrows},
                           {a: ("id", a) for a in objects}, {(e, e): e for e in arrows})


def poset_category(objects, leq):
    objects = tuple(objects)
    arrows = tuple((a, b) for a in objects for b in objects if leq(a, b))
    # Category validation also detects nonreflexive/nontransitive inputs.
    require(all(a == b or not leq(b, a) for a, b in arrows), "poset antisymmetry")
    return FiniteCategory(objects, arrows, {e: e[0] for e in arrows}, {e: e[1] for e in arrows},
        {a: (a, a) for a in objects}, {(g, f): (f[0], g[1]) for g in arrows for f in arrows if f[1] == g[0]})


def c2_action_groupoid(objects, involution):
    objects = tuple(objects)
    require(set(involution) == set(objects), "C2 action domain")
    require(set(involution.values()) <= set(objects), "C2 action target")
    require(all(involution[involution[x]] == x for x in objects), "C2 action involution")
    arrows = tuple((x, g) for x in objects for g in (0, 1))
    source = {e: e[0] for e in arrows}
    target = {(x, g): involution[x] if g else x for x, g in arrows}
    return FiniteCategory(objects, arrows, source, target, {x: (x, 0) for x in objects},
        {(h, g): (g[0], (g[1] + h[1]) % 2) for h in arrows for g in arrows if target[g] == source[h]})


def to_point(C):
    point = discrete_category(("*",))
    return FiniteFunctor(C, point, {a: "*" for a in C.objects}, {f: ("id", "*") for f in C.arrows})


def discrete_profunctor(A, B, fibers):
    require(all(f == A.identities[A.source[f]] for f in A.arrows)
            and all(g == B.identities[B.source[g]] for g in B.arrows), "discrete categories required")
    return profunctor_from_functions(A, B, fibers, lambda f, b, p: p, lambda a, g, p: p)


def obstruction_receipt():
    """Small exact new comparison inputs; imports T259 only for a necessary bridge."""
    from theory259_incidence import incidence_fold
    from theory259_receivers import action_groupoid_comparison
    D2 = discrete_category((0, 1))
    fold = incidence_fold({"order": [[1, 0], [0, 1]], "partition": [0, 0]})
    d2 = finality(to_point(D2))
    free = c2_action_groupoid((0, 1), {0: 1, 1: 0})
    trivial = c2_action_groupoid((0,), {0: 0})
    ff, tf = to_point(free), to_point(trivial)
    point = ff.B
    four = discrete_profunctor(point, point, {("*", "*"): tuple(range(4))})
    negative = representability(four)
    native = []
    for action in ([[0, 1], [1, 0]], [[0], [0]]):
        payload = {"source": {"group": {"table": [[0, 1], [1, 0]], "identity": 0}, "action": action},
                   "target": {"group": {"table": [[0]], "identity": 0}, "action": [[0]]},
                   "object_map": [0] * len(action[0]), "group_map": [0, 0]}
        old = action_groupoid_comparison(payload)
        native.append({"input": payload, "fully_faithful": old["fully_faithful"],
                       "equivalence": old["supplied_functor_is_equivalence"],
                       "coarse_orbit_map_bijective": old["coarse_orbit_map_bijective"]})
    require(native[0]["equivalence"] and not native[1]["equivalence"], "native comparison bridge")
    return {"schema": "Theory260FiniteEquipmentObstructions-v1", "automatic_promotions": 0,
        "authority": "exact supplied finite tables and independently derived ordinary proofs",
        "discrete_two_to_point": {"zeta_restriction": fold["status"],
            "restricted_zeta": fold["restricted_zeta"], "ordinary_final": d2["ordinary_final"],
            "homotopy_status": d2["homotopy_status"], "comma_component_count": len(d2["panels"][0]["components"])},
        "c2_free_to_point": {"isotropy_orders": [len(free.hom(a, a)) for a in free.objects],
            "comparison": functor_comparison(ff), "homotopy_status": finality(ff)["homotopy_status"]},
        "c2_trivial_to_point": {"isotropy_orders": [len(trivial.hom(a, a)) for a in trivial.objects],
            "comparison": functor_comparison(tf), "ordinary_final": finality(tf)["ordinary_final"],
            "homotopy_status": finality(tf)["homotopy_status"]},
        "multiplicity_four": {"boolean_support_is_graph_of_function": True,
            "fiber_cardinality": 4, "representable_fiber_cardinality": 1,
            "representability": negative["status"], "candidates_tested": negative["candidates_tested"]},
        "theory259_comparison_bridge": native,
        "nonclaims": ["no Quillen functor implementation", "no localization implementation",
                      "no global atlas equipment", "no homotopy decision from ordinary connectedness"]}


def equipment_receipt():
    """JSON-compatible recovery packet retaining actual finite witness tables."""
    point = discrete_category(("*",))
    C = c2_action_groupoid((0,), {0: 0})
    P = profunctor_from_functions(point, C, {("*", 0): (0, 1)},
        lambda f, b, p: p, lambda a, g, p: (p + g[1]) % 2)
    Q = profunctor_from_functions(C, point, {(0, "*"): (0, 1)},
        lambda f, b, p: (p + f[1]) % 2, lambda a, g, p: p)
    K = coend_compose(P, Q)
    parity = {x: (x[1] + x[2]) % 2 for x in K.raw_to_class["*", "*"]}
    represented = representability(P)
    assoc = associator(P, Q, P)
    tables = lambda d: list(d.items())
    return {"schema": "Theory260FiniteEquipmentRecovery-v1", "baseline": "b1482742c",
        "source": "https://arxiv.org/html/2609.28435v1",
        "source_scope": "3.0.1, 3.12-3.15, 4.16, 4.22; general enriched statements are source-scoped",
        "automatic_promotions": 0, "authority": "ordinary finite exact tables plus prose proof; no Lean claim",
        "c2_category": {"objects": C.objects, "arrows": C.arrows,
            "source": tables(C.source), "target": tables(C.target),
            "identities": tables(C.identities), "composition": tables(C.composition)},
        "balanced_product": {"P_fibers": tables(P.fibers), "P_left": tables(P.left), "P_right": tables(P.right),
            "Q_fibers": tables(Q.fibers), "Q_left": tables(Q.left), "Q_right": tables(Q.right),
            "classes": K.classes["*", "*"], "relations": K.relations["*", "*"],
            "raw_to_class": tables(K.raw_to_class["*", "*"]), "balanced_parity_map": tables(parity),
            "unique_factor": tables(K.factor("*", "*", parity))},
        "representation": {"status": represented["status"],
            "universal_elements": tables(represented["universal_elements"]),
            "functor_objects": tables(represented["functor"].object_map),
            "functor_arrows": tables(represented["functor"].arrow_map),
            "natural_bijection": tables(represented["bijection"].forward),
            "inverse": tables(represented["bijection"].inverse)},
        "associator": {"forward": tables(assoc.forward), "inverse": tables(assoc.inverse)},
        "unitors": [{"forward": tables(iso.forward), "inverse": tables(iso.inverse)} for iso in unitors(P)],
        "obstructions": obstruction_receipt(),
        "verification_command": "PYTHONPATH=apoly python -m unittest test_theory260_equipment -v"}


if __name__ == "__main__":
    import json
    print(json.dumps(equipment_receipt(), indent=2, sort_keys=True))
