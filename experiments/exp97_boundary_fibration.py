"""Experiment 97 -- boundary fibration and relative Pachner reduction.

This no-argument Work-82 gate is deterministic, exact, and fail-fast.  The
expected side is rebuilt below from primitive signed tetrahedron supports.
In particular, the production boundary-fibre verifier is not used to invent
``tau(S)``, orient a replacement cluster, enumerate a move occurrence,
canonicalize an interior relabelling, or decide a breadth-first-search edge.

The experiment distinguishes three statements deliberately:

* a replayed finite vertical path is exact evidence;
* a pinned relative-Pachner/Casali import gives conditional existence once
  its serialized hypotheses are discharged; and
* exhausting a finite queue prefix is ``UNKNOWN``, never a disconnection
  theorem and never an efficient path bound.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import FrozenInstanceError, replace
import hashlib
import itertools
import json
from pathlib import Path
import re
import sys
from typing import Iterable, Sequence
from unittest import mock

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import audit4_contracts as ac  # noqa: E402
from apoly import proof_recognition as pr  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp97 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def rejects_either(thunk, text: str = "") -> bool:
    try:
        thunk()
    except (TypeError, ValueError) as error:
        return not text or text in str(error)
    return False


# ---------------------------------------------------------------------------
# Independent signed-complex oracle
# ---------------------------------------------------------------------------


Support = tuple[int, ...]
RawTet = tuple[int, int, int, int]
RawTets = tuple[RawTet, ...]
SignedTet = tuple[RawTet, int]
SignedTets = tuple[SignedTet, ...]
BoundaryChain = tuple[tuple[tuple[int, int, int], int], ...]


def parity(values: Sequence[int]) -> int:
    inversions = sum(
        values[left] > values[right]
        for left in range(len(values))
        for right in range(left + 1, len(values))
    )
    return -1 if inversions % 2 else 1


def oriented_support(vertices: Sequence[int]) -> tuple[Support, int]:
    raw = tuple(vertices)
    if any(type(vertex) is not int for vertex in raw):
        raise TypeError("independent oriented simplices use exact integers")
    if len(set(raw)) != len(raw):
        raise ValueError("an oriented simplex cannot repeat a vertex")
    support = tuple(sorted(raw))
    position = {vertex: index for index, vertex in enumerate(support)}
    return support, parity(tuple(position[vertex] for vertex in raw))


def strict_signed_tets(value: Iterable[tuple[Sequence[int], int]]) -> SignedTets:
    if isinstance(value, (str, bytes)):
        raise TypeError("signed tetrahedra cannot be text")
    answer: list[SignedTet] = []
    for raw, sign in tuple(value):
        if type(raw) is not tuple or len(raw) != 4:
            raise TypeError("every oriented tetrahedron is one exact quadruple")
        if type(sign) is not int or sign not in (-1, 1):
            raise TypeError("every orientation is an exact sign")
        support, raw_sign = oriented_support(raw)
        answer.append((support, sign * raw_sign))
    result = tuple(sorted(answer))
    if not result or len(result) != len({support for support, _ in result}):
        raise ValueError("a signed complex is nonempty with unique supports")
    return result


def oriented_tuple(support: Support, sign: int) -> Support:
    if sign == 1:
        return support
    return (support[1], support[0], *support[2:])


def unsigned_tets(tets: SignedTets) -> RawTets:
    return tuple(support for support, _ in strict_signed_tets(tets))


def signed_boundary(tets: SignedTets) -> BoundaryChain:
    chain: Counter[tuple[int, int, int]] = Counter()
    for support, sign in strict_signed_tets(tets):
        for index in range(4):
            face = support[:index] + support[index + 1 :]
            chain[face] += sign * (1 if index % 2 == 0 else -1)
    return tuple(sorted((face, coefficient) for face, coefficient in chain.items()
                        if coefficient))


def boundary_supports(tets: SignedTets) -> tuple[tuple[int, int, int], ...]:
    return tuple(face for face, coefficient in signed_boundary(tets)
                 if abs(coefficient) == 1)


def signed_digest(tets: SignedTets) -> str:
    return hashlib.sha256(repr(strict_signed_tets(tets)).encode("ascii")).hexdigest()


def orient_replacement(
    old: SignedTets,
    remove: Iterable[RawTet],
    add: Iterable[RawTet],
) -> SignedTets:
    """Choose the unique signs whose local 3-chain has unchanged boundary."""

    state = dict(strict_signed_tets(old))
    removed = tuple(sorted(tuple(sorted(tet)) for tet in remove))
    additions = tuple(sorted(tuple(sorted(tet)) for tet in add))
    if any(tet not in state for tet in removed):
        raise ValueError("replacement removes an absent tetrahedron")
    if any(tet in state and tet not in removed for tet in additions):
        raise ValueError("replacement would duplicate a retained tetrahedron")
    local_before = strict_signed_tets((tet, state[tet]) for tet in removed)
    target_boundary = signed_boundary(local_before)
    matches = []
    for signs in itertools.product((-1, 1), repeat=len(additions)):
        candidate = strict_signed_tets(zip(additions, signs))
        if signed_boundary(candidate) == target_boundary:
            matches.append(candidate)
    if len(matches) != 1:
        raise ValueError("replacement cluster has no unique integral orientation")
    for tet in removed:
        del state[tet]
    state.update(dict(matches[0]))
    result = strict_signed_tets(state.items())
    if signed_boundary(result) != signed_boundary(old):
        raise AssertionError("independent replacement changed the outer chain")
    return result


def all_vertices(tets: SignedTets) -> tuple[int, ...]:
    return tuple(sorted({vertex for tet, _ in tets for vertex in tet}))


def triangle_incidence(tets: SignedTets) -> Counter[tuple[int, int, int]]:
    return Counter(face for tet, _ in tets for face in itertools.combinations(tet, 3))


def edge_incidence(tets: SignedTets) -> Counter[tuple[int, int]]:
    return Counter(edge for tet, _ in tets for edge in itertools.combinations(tet, 2))


def one_to_four(tets: SignedTets, site: RawTet, fresh: int) -> SignedTets:
    support = tuple(sorted(site))
    vertices = set(all_vertices(tets))
    if support not in dict(tets) or type(fresh) is not int or fresh in vertices:
        raise ValueError("invalid independent 1-4 occurrence")
    additions = tuple(tuple(sorted((fresh, *face)))
                      for face in itertools.combinations(support, 3))
    return orient_replacement(tets, (support,), additions)


def four_to_one(tets: SignedTets, vertex: int) -> SignedTets:
    star = tuple(tet for tet, _ in tets if vertex in tet)
    link = tuple(sorted({item for tet in star for item in tet if item != vertex}))
    expected = tuple(sorted(tuple(sorted((vertex, *face)))
                            for face in itertools.combinations(link, 3)))
    if len(link) != 4 or tuple(sorted(star)) != expected:
        raise ValueError("invalid independent 4-1 occurrence")
    return orient_replacement(tets, star, (tuple(link),))


def two_to_three(tets: SignedTets, triangle: tuple[int, int, int]) -> SignedTets:
    site = tuple(sorted(triangle))
    incident = tuple(tet for tet, _ in tets if set(site) <= set(tet))
    if len(incident) != 2:
        raise ValueError("invalid independent 2-3 triangle star")
    opposite = tuple(sorted({vertex for tet in incident for vertex in tet
                             if vertex not in site}))
    if len(opposite) != 2 or opposite in edge_incidence(tets):
        raise ValueError("the complementary 2-3 edge is not absent")
    additions = tuple(tuple(sorted((*opposite, *edge)))
                      for edge in itertools.combinations(site, 2))
    return orient_replacement(tets, incident, additions)


def three_to_two(tets: SignedTets, edge: tuple[int, int]) -> SignedTets:
    site = tuple(sorted(edge))
    incident = tuple(tet for tet, _ in tets if set(site) <= set(tet))
    link = tuple(sorted({vertex for tet in incident for vertex in tet
                         if vertex not in site}))
    expected = tuple(sorted(tuple(sorted((*site, *pair)))
                            for pair in itertools.combinations(link, 2)))
    if len(link) != 3 or tuple(sorted(incident)) != expected:
        raise ValueError("invalid independent 3-2 edge star")
    if link in triangle_incidence(tets):
        raise ValueError("the complementary 3-2 triangle is not absent")
    additions = tuple(tuple(sorted((endpoint, *link))) for endpoint in site)
    return orient_replacement(tets, incident, additions)


def enumerate_occurrences(
    tets: SignedTets,
    fixed_boundary_vertices: frozenset[int],
) -> tuple[tuple[str, tuple[int, ...], tuple[int, ...]], ...]:
    """Enumerate the independent finite dimension-three vertical schema."""

    state = strict_signed_tets(tets)
    boundary = signed_boundary(state)
    vertices = all_vertices(state)
    fresh = max(vertices) + 1
    answer: set[tuple[str, tuple[int, ...], tuple[int, ...]]] = set()
    for tet, _ in state:
        try:
            after = one_to_four(state, tet, fresh)
            if signed_boundary(after) == boundary:
                answer.add(("1-4", tet, (fresh,)))
        except ValueError:
            pass
    for vertex in vertices:
        if vertex in fixed_boundary_vertices:
            continue
        try:
            star = tuple(tet for tet, _ in state if vertex in tet)
            base = tuple(sorted({item for tet in star for item in tet
                                 if item != vertex}))
            after = four_to_one(state, vertex)
            if signed_boundary(after) == boundary and base in dict(after):
                answer.add(("4-1", (vertex,), base))
        except ValueError:
            pass
    for triangle, count in sorted(triangle_incidence(state).items()):
        if count != 2:
            continue
        try:
            after = two_to_three(state, triangle)
            if signed_boundary(after) == boundary:
                old = tuple(tet for tet, _ in state if set(triangle) <= set(tet))
                opposite = tuple(sorted({vertex for tet in old for vertex in tet
                                         if vertex not in triangle}))
                answer.add(("2-3", triangle, opposite))
        except ValueError:
            pass
    for edge, count in sorted(edge_incidence(state).items()):
        if count != 3:
            continue
        try:
            after = three_to_two(state, edge)
            if signed_boundary(after) == boundary:
                old = tuple(tet for tet, _ in state if set(edge) <= set(tet))
                link = tuple(sorted({vertex for tet in old for vertex in tet
                                     if vertex not in edge}))
                answer.add(("3-2", edge, link))
        except ValueError:
            pass
    return tuple(sorted(answer))


def apply_occurrence(
    tets: SignedTets,
    occurrence: tuple[str, tuple[int, ...], tuple[int, ...]],
) -> SignedTets:
    kind, site, inverse = occurrence
    if kind == "1-4":
        return one_to_four(tets, site, inverse[0])
    if kind == "4-1":
        return four_to_one(tets, site[0])
    if kind == "2-3":
        return two_to_three(tets, site)
    if kind == "3-2":
        return three_to_two(tets, site)
    raise ValueError("unknown independent vertical schema")


def inverse_occurrence(
    occurrence: tuple[str, tuple[int, ...], tuple[int, ...]],
) -> tuple[str, tuple[int, ...], tuple[int, ...]]:
    kind, site, inverse = occurrence
    return ({"1-4": "4-1", "4-1": "1-4", "2-3": "3-2", "3-2": "2-3"}[kind],
            inverse, site)


def transport_orientation(tets: SignedTets, mapping: dict[int, int]) -> SignedTets:
    answer = []
    for support, sign in tets:
        oriented = oriented_tuple(support, sign)
        mapped = tuple(mapping[vertex] for vertex in oriented)
        new_support, new_sign = oriented_support(mapped)
        answer.append((new_support, new_sign))
    return strict_signed_tets(answer)


def _independent_map_chain(
    chain: BoundaryChain,
    mapping: dict[int, int],
) -> BoundaryChain:
    answer: Counter[tuple[int, int, int]] = Counter()
    for face, coefficient in chain:
        mapped = tuple(mapping[vertex] for vertex in face)
        support, sign = oriented_support(mapped)
        answer[support] += coefficient * sign
    return tuple(sorted((face, coefficient) for face, coefficient in answer.items()
                        if coefficient))


def boundary_fixed_key(
    tets: SignedTets,
    fixed_boundary_vertices: frozenset[int],
) -> tuple[SignedTets, tuple[tuple[int, int], ...]]:
    """Brute canonical form fixing every literal boundary label pointwise."""

    source_interior = tuple(vertex for vertex in all_vertices(tets)
                            if vertex not in fixed_boundary_vertices)
    slots = tuple(itertools.islice(
        (index for index in itertools.count()
         if index not in fixed_boundary_vertices),
        len(source_interior),
    ))
    candidates = []
    for permutation in itertools.permutations(slots):
        mapping = {vertex: vertex for vertex in fixed_boundary_vertices}
        mapping.update(zip(source_interior, permutation))
        mapped = transport_orientation(tets, mapping)
        candidates.append((mapped, tuple(sorted(mapping.items()))))
    return min(candidates, key=lambda item: item[0])


def boundary_fixed_isomorphism(
    source: SignedTets,
    target: SignedTets,
    fixed_boundary_vertices: frozenset[int],
) -> tuple[tuple[int, int], ...] | None:
    target_vertices = set(all_vertices(target))
    target_interior = tuple(sorted(target_vertices - set(fixed_boundary_vertices)))
    source_interior = tuple(vertex for vertex in all_vertices(source)
                            if vertex not in fixed_boundary_vertices)
    if len(source_interior) != len(target_interior):
        return None
    for permutation in itertools.permutations(target_interior):
        mapping = {vertex: vertex for vertex in fixed_boundary_vertices}
        mapping.update(zip(source_interior, permutation))
        if transport_orientation(source, mapping) == target:
            return tuple(sorted(mapping.items()))
    return None


def independent_bfs(
    start: SignedTets,
    target: SignedTets,
    fixed_boundary_vertices: frozenset[int],
    max_expansions: int,
) -> tuple[str, tuple[tuple[str, tuple[int, ...], tuple[int, ...]], ...], int]:
    if type(max_expansions) is not int or max_expansions < 0:
        raise ValueError("an independent BFS budget is an exact nonnegative integer")
    target_key, _ = boundary_fixed_key(target, fixed_boundary_vertices)
    start_key, _ = boundary_fixed_key(start, fixed_boundary_vertices)
    if start_key == target_key:
        return "found", (), 0
    queue = deque(((start, ()),))
    seen = {start_key}
    expansions = 0
    while queue and expansions < max_expansions:
        state, path = queue.popleft()
        state_key, _ = boundary_fixed_key(state, fixed_boundary_vertices)
        if state_key == target_key:
            return "found", path, expansions
        expansions += 1
        for occurrence in enumerate_occurrences(state, fixed_boundary_vertices):
            after = apply_occurrence(state, occurrence)
            key, _ = boundary_fixed_key(after, fixed_boundary_vertices)
            if key not in seen:
                seen.add(key)
                queue.append((after, path + (occurrence,)))
    # Even literal exhaustion of this finite quotient/prefix is not promoted
    # to disconnection of the unbounded labelled vertical move graph.
    return "unknown", (), expansions


# ---------------------------------------------------------------------------
# Independent Work-80 semantic/boundary fixture
# ---------------------------------------------------------------------------


def tetra_sphere(name: str = "Work-82 asymmetric semantic tetrahedron") -> am.SemanticSphere:
    return am.SemanticSphere(
        (
            am.SemanticVertex(0, am.AtomicLabel.zero()),
            am.SemanticVertex(1, am.AtomicLabel.one()),
            am.SemanticVertex(2, am.AtomicLabel.neg_one()),
            am.SemanticVertex(3, am.AtomicLabel.atom(0)),
        ),
        (
            am.SemanticFace(0, (1, 2, 3)),
            am.SemanticFace(1, (0, 3, 2)),
            am.SemanticFace(2, (0, 1, 3)),
            am.SemanticFace(3, (0, 2, 1)),
        ),
        name,
    )


def independent_vertex_codes(sphere: am.SemanticSphere) -> tuple[tuple[str, int, int], ...]:
    tokens = (
        (("interior", 0),)
        + tuple(("semantic", vertex.identifier) for vertex in sphere.vertices)
        + tuple(("mesh", face.identifier) for face in sphere.faces)
    )
    rank = {"interior": 0, "semantic": 1, "mesh": 2}
    ordered = tuple(sorted(tokens, key=lambda token: (rank[token[0]], token[1])))
    return tuple((sort, identifier, code)
                 for code, (sort, identifier) in enumerate(ordered))


def independent_tau_chain(sphere: am.SemanticSphere) -> BoundaryChain:
    codes = {(sort, identifier): code
             for sort, identifier, code in independent_vertex_codes(sphere)}
    chain: Counter[tuple[int, int, int]] = Counter()
    for face in sphere.faces:
        centre = codes[("mesh", face.identifier)]
        for index, source in enumerate(face.cycle):
            target = face.cycle[(index + 1) % len(face.cycle)]
            raw = (codes[("semantic", source)], codes[("semantic", target)], centre)
            support, sign = oriented_support(raw)
            chain[support] += sign
    return tuple(sorted((face, coefficient) for face, coefficient in chain.items()
                        if coefficient))


def independent_canonical_carrier(sphere: am.SemanticSphere) -> SignedTets:
    codes = {(sort, identifier): code
             for sort, identifier, code in independent_vertex_codes(sphere)}
    apex = codes[("interior", 0)]
    oriented = []
    for face in sphere.faces:
        centre = codes[("mesh", face.identifier)]
        for index, source in enumerate(face.cycle):
            target = face.cycle[(index + 1) % len(face.cycle)]
            oriented.append(((apex, codes[("semantic", source)],
                              codes[("semantic", target)], centre), 1))
    return strict_signed_tets(oriented)


def independent_phi(sphere: am.SemanticSphere) -> sp.Expr:
    labels = {vertex.identifier: vertex.label for vertex in sphere.vertices}
    total = sp.Integer(0)
    for face in sphere.faces:
        term = sp.Integer(1)
        for vertex in face.cycle:
            term *= labels[vertex].polynomial()
        total += term
    return sp.expand(total)


def production_state_signed(state) -> SignedTets:
    """Translate, but do not verify, a production oriented-state payload."""

    raw = state.oriented_tetrahedra
    if type(raw) is not tuple:
        raise TypeError("production state lost its immutable oriented payload")
    return strict_signed_tets((tetrahedron, 1) for tetrahedron in raw)


def independent_changed_star(
    before: SignedTets,
    after: SignedTets,
) -> tuple[RawTets, RawTets]:
    left = set(unsigned_tets(before))
    right = set(unsigned_tets(after))
    return tuple(sorted(left - right)), tuple(sorted(right - left))


CANONICAL_CONE_SHELL_ORDER: tuple[RawTet, ...] = (
    (0, 1, 2, 7), (0, 1, 2, 8), (0, 1, 3, 8), (0, 1, 3, 6),
    (0, 1, 4, 6), (0, 1, 4, 7), (0, 2, 3, 8), (0, 2, 3, 5),
    (0, 2, 4, 7), (0, 2, 4, 5), (0, 3, 4, 5), (0, 3, 4, 6),
)


def independently_certify_relabelled_cone(
    target_tets: SignedTets,
    original_to_target: dict[int, int],
) -> pr.CertifiedBall:
    """Use a frozen independently found shelling, not a recognition Boolean."""

    canonical = independent_canonical_carrier(tetra_sphere())
    if transport_orientation(canonical, original_to_target) != target_tets:
        raise ValueError("target is not the declared oriented relabelled cone")
    # The first shell tetrahedron is renamed to Work 81's literal start.
    original_vertices = all_vertices(canonical)
    first = CANONICAL_CONE_SHELL_ORDER[0]
    original_to_build = dict(zip(first, (0, 1, 2, 3)))
    remaining = tuple(vertex for vertex in original_vertices if vertex not in first)
    original_to_build.update(zip(remaining, range(4, 4 + len(remaining))))
    mapped_order = tuple(tuple(sorted(original_to_build[v] for v in tet))
                         for tet in CANONICAL_CONE_SHELL_ORDER)
    if mapped_order[0] != (0, 1, 2, 3):
        raise AssertionError("frozen shelling no longer starts with the standard tetrahedron")
    steps = tuple(pr.ConstructionStep("shell-add", tet, tet)
                  for tet in mapped_order[1:])
    endpoint = pr.CarrierSnapshot.from_tetrahedra(unsigned_tets(target_tets))
    endpoint_map = tuple(sorted(
        (build, original_to_target[original])
        for original, build in original_to_build.items()
    ))
    proof = pr.certify_history(steps, endpoint, endpoint_map)
    return pr.certify_ball(proof)


def independently_certify_relabelled_one_four(
    raw_occurrence: tuple[str, tuple[int, ...], tuple[int, ...]],
    target_tets: SignedTets,
    original_to_target: dict[int, int],
) -> pr.CertifiedBall:
    """Shell C(S), replay one 1-4 step, then use an explicit endpoint map."""

    if raw_occurrence[0] != "1-4":
        raise ValueError("the frozen helper certifies exactly one 1-4 fixture")
    canonical = independent_canonical_carrier(tetra_sphere())
    expected = apply_occurrence(canonical, raw_occurrence)
    if transport_orientation(expected, original_to_target) != target_tets:
        raise ValueError("target is not the declared relabelled 1-4 fixture")
    original_vertices = all_vertices(canonical)
    first = CANONICAL_CONE_SHELL_ORDER[0]
    original_to_build = dict(zip(first, (0, 1, 2, 3)))
    remaining = tuple(vertex for vertex in original_vertices if vertex not in first)
    original_to_build.update(zip(remaining, range(4, 4 + len(remaining))))
    fresh_original = raw_occurrence[2][0]
    fresh_build = max(original_to_build.values()) + 1
    original_to_build[fresh_original] = fresh_build
    mapped_order = tuple(tuple(sorted(original_to_build[v] for v in tet))
                         for tet in CANONICAL_CONE_SHELL_ORDER)
    mapped_site = tuple(sorted(original_to_build[v] for v in raw_occurrence[1]))
    steps = (
        *(pr.ConstructionStep("shell-add", tet, tet) for tet in mapped_order[1:]),
        pr.ConstructionStep("1-4", mapped_site, (fresh_build,)),
    )
    endpoint = pr.CarrierSnapshot.from_tetrahedra(unsigned_tets(target_tets))
    endpoint_map = tuple(sorted(
        (build, original_to_target[original])
        for original, build in original_to_build.items()
    ))
    return pr.certify_ball(pr.certify_history(steps, endpoint, endpoint_map))


def independent_json_digest(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def base_panel() -> tuple[
    am.SemanticSphere, SignedTets, frozenset[int], bf.CertifiedFibreCarrier
]:
    section("A. Literal oriented fibre and canonical C(S)")
    sphere = tetra_sphere()
    macroball = am.canonical_macroball(sphere)
    expected_tau = independent_tau_chain(sphere)
    expected_carrier = independent_canonical_carrier(sphere)
    expected_boundary_vertices = frozenset(
        vertex for triangle, _ in expected_tau for vertex in triangle
    )
    expected_phi = independent_phi(sphere)
    check("A1 the independent semantic fixture is an oriented tetrahedral S2",
          len(sphere.vertices) == len(sphere.faces) == 4
          and sphere.edge_count == 6
          and expected_phi == -sp.Symbol("x_1", integer=True))
    check("A2 the independent tau chain has twelve primitive oriented triangles",
          len(expected_tau) == 12
          and len(expected_boundary_vertices) == 8
          and {abs(coefficient) for _, coefficient in expected_tau} == {1})
    check("A3 the independent canonical cone has twelve tetrahedra and exact tau boundary",
          len(expected_carrier) == 12
          and signed_boundary(expected_carrier) == expected_tau)
    check("A4 all and only the independent cone's boundary vertices occur in tau",
          set(all_vertices(expected_carrier)) - expected_boundary_vertices == {0}
          and 0 not in expected_boundary_vertices)

    base = bf.fibre_base(sphere)
    canonical = bf.C(sphere)
    check("A5 the production fibre base replays its frozen semantic snapshot",
          type(base) is bf.FibreBase and base.verifies()
          and base.rebuild_semantic() == sphere)
    check("A6 production uses the same independent dense tagged boundary coding",
          tuple((item.sort, item.source_identifier, item.code)
                for item in base.boundary_codes)
          == tuple(row for row in independent_vertex_codes(sphere)
                   if row[0] != "interior"))
    check("A7 the entire signed production boundary is literally independent tau",
          base.oriented_tau_chain == expected_tau
          and base.boundary_vertex_codes == tuple(sorted(expected_boundary_vertices)))
    check("A8 semantic Phi is frozen at the base and excludes every mesh vertex",
          sp.sympify(base.semantic_phi_srepr) == expected_phi
          and len(base.boundary_codes) == 8
          and sum(item.sort == "mesh" for item in base.boundary_codes) == 4)
    check("A9 generic C(S) is a replayable Work-81-rooted fibre carrier",
          type(canonical) is bf.CertifiedFibreCarrier
          and canonical.verifies()
          and type(canonical.root_ball) is pr.CertifiedBall
          and canonical.root_ball.verifies()
          and canonical.steps == ())
    check("A10 production C(S) has exactly the independently oriented cone chain",
          production_state_signed(canonical.current) == expected_carrier
          and canonical.current.boundary_chain == expected_tau)
    cone = pr.certify_canonical_cone(macroball)
    check("A11 the Work-81 cone and Work-82 root name one abstract carrier exactly",
          canonical.carrier == cone.abstract_carrier
          and canonical.root_ball.carrier == cone.abstract_carrier
          and canonical.current.carrier.tetrahedra == unsigned_tets(expected_carrier))
    check("A12 boundary mesh and the apex have only the frozen inert policy",
          {policy for _, policy in canonical.current.decorations.mesh_policies}
          == {am.InertPolicy.INERT_ONE.value}
          and canonical.current.decorations.interior_policies
          == ((0, am.InertPolicy.INERT_ONE.value),)
          and canonical.current.decorations.verifies(base, (0,)))
    check("A13 semantic labels occur only on the four original semantic codes",
          tuple(code for code, _, _ in canonical.current.decorations.semantic_labels)
          == tuple(item.code for item in base.boundary_codes
                   if item.sort == "semantic"))
    check("A14 C accepts either the exact sphere or its Work-80 macroball",
          bf.C(macroball).current == canonical.current
          and bf.fibre_base(macroball) == base)
    check("A15 exact wrapper types reject a raw carrier and arbitrary semantic values",
          rejects(lambda: bf.admit_certified_fibre(
              base, canonical.current.oriented_tetrahedra, canonical.carrier,
          ), TypeError, "CertifiedBall")
          and rejects(lambda: bf.fibre_base(object()), TypeError, "SemanticSphere"))
    return sphere, expected_carrier, expected_boundary_vertices, canonical


def vertical_move_panel(
    sphere: am.SemanticSphere,
    expected_carrier: SignedTets,
    boundary_vertices: frozenset[int],
    canonical: bf.CertifiedFibreCarrier,
) -> tuple[bf.VerticalMoveOccurrence, bf.VerticalMoveOccurrence]:
    section("B. Frozen M_v and all four guarded directions")
    expected_identifiers = (
        "Mv/v1/dim3/1->4/interior/literal-tau/inert",
        "Mv/v1/dim3/4->1/interior/literal-tau/inert",
        "Mv/v1/dim3/2->3/interior/literal-tau/inert",
        "Mv/v1/dim3/3->2/interior/literal-tau/inert",
    )
    expected_rows = (
        (expected_identifiers[0], "1-4", 4, 1, 1, 4,
         "present tetrahedron; canonical fresh inert interior vertex"),
        (expected_identifiers[1], "4-1", 1, 4, 4, 1,
         "interior vertex with exact tetrahedral-sphere link"),
        (expected_identifiers[2], "2-3", 3, 2, 2, 3,
         "interior face with two owners and absent opposite edge"),
        (expected_identifiers[3], "3-2", 2, 3, 3, 2,
         "interior edge with exact triangular link and absent equator"),
    )
    expected_digest = independent_json_digest(("work82-M_v-v1", expected_rows))
    production_rows = tuple((
        row.identifier, row.kind.value, row.site_size, row.inverse_site_size,
        row.changed_tetrahedra_before, row.changed_tetrahedra_after,
        row.effective_guard,
    ) for row in bf.M_V)
    check("B1 M_v is exactly the four independently frozen oriented schemata",
          production_rows == expected_rows and len(bf.M_V) == 4)
    check("B2 the schema digest is rebuilt from the exact independent JSON preimage",
          bf.M_V_DIGEST == expected_digest
          and re.fullmatch(r"[0-9a-f]{64}", bf.M_V_DIGEST) is not None)
    check("B3 the four kinds are pairwise inverse in the declared order",
          tuple(kind.inverse for kind in bf.VerticalMoveKind)
          == (bf.VerticalMoveKind.FOUR_ONE, bf.VerticalMoveKind.ONE_FOUR,
              bf.VerticalMoveKind.THREE_TWO, bf.VerticalMoveKind.TWO_THREE))

    independent_source_occurrences = enumerate_occurrences(
        expected_carrier, boundary_vertices,
    )
    kinds = Counter(kind for kind, _, _ in independent_source_occurrences)
    check("B4 independent enumeration finds the exact canonical-cone occurrence census",
          kinds == Counter({"1-4": 12, "2-3": 6, "3-2": 4})
          and len(independent_source_occurrences) == 22)
    raw14 = next(item for item in independent_source_occurrences if item[0] == "1-4")
    occurrence14 = bf.vertical_occurrence(
        canonical.current, bf.VerticalMoveKind.ONE_FOUR, raw14[1],
    )
    expected14 = apply_occurrence(expected_carrier, raw14)
    check("B5 production 1-4 chooses the same canonical fresh interior name",
          occurrence14.inverse_site == raw14[2]
          and raw14[2] == (max(all_vertices(expected_carrier)) + 1,)
          and occurrence14.guard.inverse_simplex_absent_or_fresh)
    check("B6 the complete oriented 1-4 target equals the independent replacement",
          occurrence14.verifies()
          and production_state_signed(occurrence14.target) == expected14)
    removed14, added14 = independent_changed_star(expected_carrier, expected14)
    check("B7 the 1-4 effective guard stores the exact changed star and source link",
          occurrence14.guard.removed_supports == removed14
          and occurrence14.guard.added_supports == added14
          and occurrence14.guard.site_is_interior
          and len(removed14) == 1 and len(added14) == 4)
    check("B8 1-4 preserves literal oriented tau and semantic Phi",
          occurrence14.boundary_before == occurrence14.boundary_after
          == independent_tau_chain(sphere)
          and occurrence14.decoration_transport.semantic_phi_before
          == occurrence14.decoration_transport.semantic_phi_after
          == canonical.base.semantic_phi_srepr)
    check("B9 the new vertex is recorded exactly once and remains inert",
          occurrence14.decoration_transport.created_vertices == raw14[2]
          and occurrence14.decoration_transport.deleted_vertices == ()
          and occurrence14.target.decorations.interior_policies[-1]
          == (raw14[2][0], am.InertPolicy.INERT_ONE.value))

    occurrence41 = occurrence14.inverse()
    check("B10 the displayed 4-1 inverse replays to the literal source",
          occurrence41.kind is bf.VerticalMoveKind.FOUR_ONE
          and occurrence41.site == raw14[2]
          and occurrence41.inverse_site == raw14[1]
          and occurrence41.target == canonical.current
          and occurrence41.inverse().target == occurrence14.target)
    check("B11 4-1 deletes only the inert fresh vertex and restores the old chain",
          occurrence41.decoration_transport.deleted_vertices == raw14[2]
          and occurrence41.decoration_transport.created_vertices == ()
          and production_state_signed(occurrence41.target) == expected_carrier)

    raw23 = next(item for item in independent_source_occurrences if item[0] == "2-3")
    occurrence23 = bf.vertical_occurrence(
        canonical.current, bf.VerticalMoveKind.TWO_THREE, raw23[1], raw23[2],
    )
    expected23 = apply_occurrence(expected_carrier, raw23)
    check("B12 the exact 2-3 link guard agrees with the independent two-owner star",
          occurrence23.verifies()
          and occurrence23.site == raw23[1]
          and occurrence23.inverse_site == raw23[2]
          and production_state_signed(occurrence23.target) == expected23)
    removed23, added23 = independent_changed_star(expected_carrier, expected23)
    check("B13 2-3 changes exactly two tetrahedra into three",
          occurrence23.guard.removed_supports == removed23
          and occurrence23.guard.added_supports == added23
          and len(removed23) == 2 and len(added23) == 3)
    check("B14 2-3 changes no vertex, decoration, boundary, or semantic Phi",
          occurrence23.source.interior_vertices == occurrence23.target.interior_vertices
          and occurrence23.decoration_transport.created_vertices == ()
          and occurrence23.decoration_transport.deleted_vertices == ()
          and occurrence23.boundary_before == occurrence23.boundary_after
          and occurrence23.decoration_transport.semantic_phi_before
          == occurrence23.decoration_transport.semantic_phi_after)
    occurrence32 = occurrence23.inverse()
    check("B15 the displayed 3-2 inverse has the exact independent target",
          occurrence32.kind is bf.VerticalMoveKind.THREE_TWO
          and occurrence32.site == raw23[2]
          and occurrence32.inverse_site == raw23[1]
          and occurrence32.target == canonical.current
          and production_state_signed(occurrence32.source) == expected23)
    check("B16 every one of the four directions carries one exact inverse snapshot",
          all(item.verifies() and item.inverse().inverse() == item for item in (
              occurrence14, occurrence41, occurrence23, occurrence32,
          )))
    check("B17 all four guards retain M_v digest and the named Pachner implication",
          all(item.schema_digest == bf.M_V_DIGEST
              and item.preservation_theorem == bf.PACHNER_MOVE_IMPORT
              and item.guard.digest for item in (
                  occurrence14, occurrence41, occurrence23, occurrence32,
              )))
    check("B18 no vertical edge changes the exact Work-80 semantic object",
          all(item.source.base == item.target.base == canonical.base
              for item in (occurrence14, occurrence41, occurrence23, occurrence32))
          and am.phi_semantic(sphere) == independent_phi(sphere))
    second_site = next(
        item.site for item in bf.vertical_neighbors(occurrence14.target)
        if item.kind is bf.VerticalMoveKind.ONE_FOUR
        and occurrence14.inverse_site[0] not in item.site
    )
    add_ten = bf.vertical_occurrence(
        occurrence14.target, bf.VerticalMoveKind.ONE_FOUR, second_site,
    )
    delete_nine = bf.vertical_occurrence(
        add_ten.target, bf.VerticalMoveKind.FOUR_ONE, occurrence14.inverse_site,
    )
    check("B19 canonical fresh names use max-plus-one and never recycle an interior hole",
          delete_nine.target.interior_vertices == (0, 10)
          and bf.canonical_fresh_interior_name(delete_nine.target) == 11
          and bf.vertical_occurrence(
              delete_nine.target, bf.VerticalMoveKind.ONE_FOUR,
              next(tet for tet in delete_nine.target.carrier.tetrahedra),
          ).inverse_site == (11,))
    return occurrence14, occurrence23


def path_and_guard_panel(
    canonical: bf.CertifiedFibreCarrier,
    occurrence14: bf.VerticalMoveOccurrence,
    occurrence23: bf.VerticalMoveOccurrence,
) -> tuple[bf.CertifiedFibreCarrier, bf.CertifiedFibreCarrier]:
    section("C. Certified vertical paths and fail-closed local guards")
    after14 = bf.transport_vertical(canonical, occurrence14)
    raw_after14 = enumerate_occurrences(
        production_state_signed(after14.current),
        frozenset(canonical.base.boundary_vertex_codes),
    )
    raw23_after = next(item for item in raw_after14 if item[0] == "2-3")
    occurrence23_after = bf.vertical_occurrence(
        after14.current, bf.VerticalMoveKind.TWO_THREE,
        raw23_after[1], raw23_after[2],
    )
    after_two = bf.transport_vertical(after14, occurrence23_after)
    path = bf.certify_vertical_path(canonical, (occurrence14, occurrence23_after))
    check("C1 transport retains the one Work-81 root and appends exact occurrences",
          after14.verifies() and after_two.verifies()
          and after14.root_ball == canonical.root_ball
          and after_two.root_ball == canonical.root_ball
          and len(after14.steps) == 1 and len(after_two.steps) == 2)
    check("C2 a two-edge path between distinct certified fixtures replays exactly",
          path.verifies() and path.terminal == after_two
          and path.occurrences == (occurrence14, occurrence23_after)
          and path.start.current != path.terminal.current)
    independent_after14 = apply_occurrence(
        production_state_signed(canonical.current),
        ("1-4", occurrence14.site, occurrence14.inverse_site),
    )
    independent_after_two = apply_occurrence(independent_after14, raw23_after)
    check("C3 every intermediate and terminal oriented state is independently reproduced",
          production_state_signed(after14.current) == independent_after14
          and production_state_signed(after_two.current) == independent_after_two)
    check("C4 every path state retains the literal tau chain and exact semantic base",
          all(state.boundary_chain == canonical.base.oriented_tau_chain
              and state.base == canonical.base
              for state in (canonical.current, after14.current, after_two.current)))
    check("C5 path preservation is named rather than inferred from homology",
          path.preservation_theorem == bf.VERTICAL_PATH_PRESERVATION
          and "Pachner" in path.preservation_theorem
          and "Work-81" in path.preservation_theorem)

    reverse = bf.certify_vertical_path(
        after_two, (occurrence23_after.inverse(), occurrence14.inverse()),
    )
    check("C6 the complete inverse path returns to the literal canonical state",
          reverse.verifies()
          and reverse.terminal.current == canonical.current
          and reverse.terminal.base == canonical.base)
    check("C7 a second independent one-edge fixture remains separately certified",
          occurrence23.source == canonical.current
          and bf.transport_vertical(canonical, occurrence23).verifies()
          and bf.transport_vertical(canonical, occurrence23).current
          != after14.current)

    boundary_face = canonical.base.oriented_tau_chain[0][0]
    check("C8 a boundary face passed to 2-3 is rejected as noninterior",
          rejects(lambda: bf.vertical_occurrence(
              canonical.current, bf.VerticalMoveKind.TWO_THREE, boundary_face,
          ), ValueError, "interior"))
    used = set(all_vertices(production_state_signed(canonical.current)))
    noncanonical_fresh = max(used) + 2
    check("C9 a noncanonical fresh name is rejected by the public 1-4 constructor",
          rejects(lambda: bf.vertical_occurrence(
              canonical.current, bf.VerticalMoveKind.ONE_FOUR,
              occurrence14.site, (noncanonical_fresh,),
          ), ValueError, "deterministic fresh"))

    active_policies = (
        occurrence14.target.decorations.interior_policies[:-1]
        + ((occurrence14.inverse_site[0], "active:x_999"),)
    )
    active_decorations = replace(
        occurrence14.target.decorations, interior_policies=active_policies,
    )
    active_target = replace(
        occurrence14.target, decorations=active_decorations,
    )
    check("C10 an active label on a newly created vertex fails state replay",
          not active_target.verifies()
          and not replace(occurrence14, target=active_target).verifies())
    stale_inverse = replace(
        occurrence14.inverse_occurrence, source_digest="0" * 64,
    )
    check("C11 a stale inverse digest invalidates the complete occurrence",
          not replace(occurrence14, inverse_occurrence=stale_inverse).verifies())
    changed_star = occurrence14.changed_after[:-1]
    check("C12 deleting one changed-star tetrahedron cannot forge a move",
          not replace(occurrence14, changed_after=changed_star).verifies())
    reversed_first = (
        (occurrence14.target.oriented_tetrahedra[0][1],
         occurrence14.target.oriented_tetrahedra[0][0],
         *occurrence14.target.oriented_tetrahedra[0][2:]),
        *occurrence14.target.oriented_tetrahedra[1:],
    )
    check("C13 reversing one tetrahedron orientation cannot enter the literal fibre",
          rejects(lambda: bf.FibreState.from_oriented(
              canonical.base, reversed_first,
          ), ValueError, "literal tau"))
    check("C14 a path splice onto the wrong current carrier fails closed",
          rejects(lambda: bf.transport_vertical(
              bf.transport_vertical(canonical, occurrence23), occurrence14,
          ), ValueError, "wrong certified state"))
    boolean_site = (True, *occurrence14.site[1:])
    check("C15 Boolean vertex names cannot exploit integer truthiness",
          rejects(lambda: bf.vertical_occurrence(
              canonical.current, bf.VerticalMoveKind.ONE_FOUR, boolean_site,
          ), TypeError, "exact nonnegative"))
    # Mutable finite Sequences are accepted as inputs but frozen immediately.
    mutable = [occurrence14]
    frozen_path = bf.certify_vertical_path(canonical, mutable)
    mutable.clear()
    check("C16 later mutation of a supplied path list cannot alter its snapshot",
          frozen_path.verifies() and frozen_path.occurrences == (occurrence14,))
    return after14, after_two


def isomorphism_and_reindex_panel(
    sphere: am.SemanticSphere,
    expected_carrier: SignedTets,
    canonical: bf.CertifiedFibreCarrier,
    after14: bf.CertifiedFibreCarrier,
) -> None:
    section("D. Boundary-fixed terminal maps and explicit semantic reindexing")
    source = production_state_signed(after14.current)
    boundary = frozenset(canonical.base.boundary_vertex_codes)
    rename = {vertex: vertex for vertex in boundary}
    rename.update({0: 10, 9: 11})
    renamed_signed = transport_orientation(source, rename)
    renamed_state = bf.FibreState.from_oriented(
        canonical.base,
        tuple(oriented_tuple(support, sign) for support, sign in renamed_signed),
    )
    explicit_map = tuple(sorted(rename.items()))
    terminal_iso = bf.boundary_fixed_isomorphism(
        after14.current, renamed_state, explicit_map,
    )
    check("D1 an explicit interior renaming gives a replayable oriented simplicial isomorphism",
          terminal_iso.verifies()
          and terminal_iso.vertex_map == explicit_map
          and production_state_signed(renamed_state) == renamed_signed)
    check("D2 the terminal map fixes every literal boundary code pointwise",
          all(dict(terminal_iso.vertex_map)[vertex] == vertex for vertex in boundary)
          and set(dict(terminal_iso.vertex_map)) == set(all_vertices(source)))
    found_iso = bf.find_boundary_fixed_isomorphism(after14.current, renamed_state)
    check("D3 exact finite isomorphism search returns a full replayable certificate",
          type(found_iso) is bf.BoundaryFixedSimplicialIsomorphism
          and found_iso.verifies()
          and found_iso.source == after14.current
          and found_iso.target == renamed_state)
    source_canonical = bf.canonicalize_interior(after14.current)
    target_canonical = bf.canonicalize_interior(renamed_state)
    expected_source_key, _ = boundary_fixed_key(source, boundary)
    expected_target_key, _ = boundary_fixed_key(renamed_signed, boundary)
    check("D4 production canonicalization agrees with the brute boundary-fixed oracle",
          source_canonical.verifies() and target_canonical.verifies()
          and production_state_signed(source_canonical.canonical) == expected_source_key
          and production_state_signed(target_canonical.canonical) == expected_target_key)
    check("D5 differently named isomorphic states have one identical canonical key",
          source_canonical.canonical_key == target_canonical.canonical_key
          and expected_source_key == expected_target_key)

    forged_boundary_map = list(explicit_map)
    index1 = next(i for i, pair in enumerate(forged_boundary_map) if pair[0] == 1)
    index2 = next(i for i, pair in enumerate(forged_boundary_map) if pair[0] == 2)
    forged_boundary_map[index1] = (1, 2)
    forged_boundary_map[index2] = (2, 1)
    check("D6 a terminal map that moves literal boundary vertices fails closed",
          rejects(lambda: bf.boundary_fixed_isomorphism(
              after14.current, renamed_state, tuple(forged_boundary_map),
          ), ValueError, "boundary-fixed"))
    collapsed = tuple((left, 10 if left in (0, 9) else right)
                      for left, right in explicit_map)
    check("D7 a nonbijective interior map cannot be terminal evidence",
          rejects(lambda: bf.boundary_fixed_isomorphism(
              after14.current, renamed_state, collapsed,
          ), ValueError, "repeat"))
    orientation_reversed = list(renamed_state.oriented_tetrahedra)
    first = orientation_reversed[0]
    orientation_reversed[0] = (first[1], first[0], first[2], first[3])
    check("D8 an orientation-reversed target cannot even form a fibre state",
          rejects(lambda: bf.FibreState.from_oriented(
              canonical.base, tuple(orientation_reversed),
          ), ValueError, "literal tau"))

    identity_semantic = am.OrientedCellularIsomorphism(
        tuple((vertex.identifier, vertex.identifier) for vertex in sphere.vertices),
        tuple((face.identifier, face.identifier) for face in sphere.faces),
    )
    identity_reindex = bf.certify_boundary_reindex(
        canonical.base, canonical.base, identity_semantic,
    )
    check("D9 even identity boundary transport is an explicit signed-chain certificate",
          identity_reindex.verifies()
          and identity_reindex.boundary_vertex_map
          == tuple((vertex, vertex) for vertex in canonical.base.boundary_vertex_codes)
          and identity_reindex.mapped_oriented_tau_chain
          == canonical.base.oriented_tau_chain)

    symmetric = am.SemanticSphere(
        tuple(am.SemanticVertex(i, am.AtomicLabel.one()) for i in range(4)),
        sphere.faces,
        "symmetric automorphism fixture",
    )
    symmetric_base = bf.fibre_base(symmetric)
    cycle_iso = am.OrientedCellularIsomorphism(
        ((0, 1), (1, 2), (2, 0), (3, 3)),
        ((0, 1), (1, 2), (2, 0), (3, 3)),
    )
    automorphism = bf.certify_boundary_automorphism(symmetric_base, cycle_iso)
    check("D10 a nontrivial oriented semantic automorphism replays explicitly",
          cycle_iso.verifies(symmetric, symmetric)
          and automorphism.verifies()
          and automorphism.reindex.boundary_vertex_map
          != tuple((v, v) for v in symmetric_base.boundary_vertex_codes))
    forged_cycle = am.OrientedCellularIsomorphism(
        cycle_iso.vertex_map,
        ((0, 2), (1, 1), (2, 0), (3, 3)),
    )
    check("D11 a forged face action cannot masquerade as an automorphism",
          not forged_cycle.verifies(symmetric, symmetric)
          and rejects(lambda: bf.certify_boundary_automorphism(
              symmetric_base, forged_cycle,
          ), ValueError, "orientation-preserving"))

    vertex_map = ((0, 10), (1, 3), (2, 40), (3, 21))
    face_map = ((0, 70), (1, 2), (2, 55), (3, 9))
    sparse_target = am.reindex_semantic_sphere(
        sphere, vertex_map, face_map, "sparse non-order-preserving copy",
    )
    sparse_iso = am.OrientedCellularIsomorphism(vertex_map, face_map)
    sparse_base = bf.fibre_base(sparse_target)
    sparse_reindex = bf.certify_boundary_reindex(
        canonical.base, sparse_base, sparse_iso,
    )
    check("D12 sparse semantic reindexing carries a total sort-preserving boundary map",
          sparse_reindex.verifies()
          and sparse_iso.verifies(sphere, sparse_target)
          and set(dict(sparse_reindex.boundary_vertex_map))
          == set(canonical.base.boundary_vertex_codes)
          and set(dict(sparse_reindex.boundary_vertex_map).values())
          == set(sparse_base.boundary_vertex_codes))
    independently_mapped_tau = tuple(sorted(_independent_map_chain(
        canonical.base.oriented_tau_chain,
        dict(sparse_reindex.boundary_vertex_map),
    )))
    check("D13 the sparse certificate's signed chain is independently transported",
          sparse_reindex.mapped_oriented_tau_chain == independently_mapped_tau
          == sparse_base.oriented_tau_chain)
    reindexed_state = bf.certify_fibre_reindex(
        canonical.current, sparse_reindex, ((0, 0),),
    )
    check("D14 a carrier crosses literal bases only through the explicit reindex certificate",
          reindexed_state.verifies()
          and reindexed_state.source == canonical.current
          and reindexed_state.target.base == sparse_base
          and reindexed_state.total_vertex_map
          == sparse_reindex.boundary_vertex_map + ((0, 0),))
    check("D15 changing a boundary-reindex digest invalidates all dependent transport",
          not replace(sparse_reindex, digest="0" * 64).verifies()
          and not replace(
              reindexed_state,
              boundary_reindex=replace(sparse_reindex, digest="0" * 64),
          ).verifies())

    swap = {vertex: vertex for vertex in all_vertices(expected_carrier)}
    swap[1], swap[2] = 2, 1
    swapped_signed = transport_orientation(expected_carrier, swap)
    swapped_ball = independently_certify_relabelled_cone(swapped_signed, swap)
    check("D16 the attack fixture is a genuine certified ball abstractly isomorphic to C(S)",
          swapped_ball.verifies()
          and swapped_ball.carrier
          == pr.CarrierSnapshot.from_tetrahedra(unsigned_tets(swapped_signed))
          and signed_boundary(swapped_signed) != canonical.base.oriented_tau_chain)
    check("D17 abstractly isomorphic but literally different boundary data are rejected",
          rejects(lambda: bf.admit_certified_fibre(
              canonical.base,
              tuple(oriented_tuple(support, sign) for support, sign in swapped_signed),
              swapped_ball,
          ), ValueError, "literal tau"))
    recognized = pr.recognize_trusted(canonical.carrier)
    check("D18 an opaque RecognizedBall cannot enter the certified fibre",
          type(recognized) is pr.RecognizedBall
          and rejects(lambda: bf.admit_certified_fibre(
              canonical.base, canonical.current.oriented_tetrahedra, recognized,
          ), TypeError, "CertifiedBall"))
    raw_nonmanifold = pr.CarrierSnapshot.from_tetrahedra((
        (0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 2, 5),
    ))
    check("D19 a raw nonmanifold snapshot is not local positive certification",
          rejects(lambda: bf.admit_certified_fibre(
              canonical.base, canonical.current.oriented_tetrahedra, raw_nonmanifold,
          ), TypeError, "CertifiedBall"))
    reversed_sphere = am.reverse_orientation(sphere, "reversed attack")
    reversed_base = bf.fibre_base(reversed_sphere)
    check("D20 orientation reversal is not an oriented boundary reindexing",
          not identity_semantic.verifies(sphere, reversed_sphere)
          and rejects(lambda: bf.certify_boundary_reindex(
              canonical.base, reversed_base, identity_semantic,
          ), ValueError, "orientation-preserving"))
    forged_target_decorations = replace(
        reindexed_state.target.decorations,
        interior_policies=((0, "active:x_999"),),
    )
    forged_decoration_target = replace(
        reindexed_state.target, decorations=forged_target_decorations,
    )
    check("D21 target decorations are part of exact fibre-reindex replay",
          not forged_decoration_target.verifies()
          and replace(
              reindexed_state, target=forged_decoration_target,
          ).verifies() is False)
    forged_digest_target = replace(
        reindexed_state.target, digest="0" * 64,
    )
    check("D22 a forged target state digest invalidates the reindex certificate",
          not forged_digest_target.verifies()
          and replace(
              reindexed_state, target=forged_digest_target,
          ).verifies() is False)
    boolean_interior_map = ((True, 0),)
    check("D23 Boolean aliases cannot masquerade as exact integer map pairs",
          replace(
              reindexed_state,
              interior_vertex_map=boolean_interior_map,
              total_vertex_map=(
                  sparse_reindex.boundary_vertex_map + boolean_interior_map
              ),
          ).verifies() is False)
    malformed_short = ((0,),)
    malformed_long = ((0, 0, 0),)
    check("D24 malformed map pairs fail closed without reaching dictionary coercion",
          replace(
              reindexed_state,
              interior_vertex_map=malformed_short,
              total_vertex_map=sparse_reindex.boundary_vertex_map + malformed_short,
          ).verifies() is False
          and replace(
              reindexed_state,
              interior_vertex_map=malformed_long,
              total_vertex_map=sparse_reindex.boundary_vertex_map + malformed_long,
          ).verifies() is False)


def adapter_panel(
    canonical: bf.CertifiedFibreCarrier,
    after_two: bf.CertifiedFibreCarrier,
) -> bf.RelativeConnectivityExistence:
    section("E. Exact Casali/Pachner adapter and typed debts")
    source_rows = {row.identifier: row for row in ac.source_manifest()}
    adapter_rows = {row.identifier: row for row in ac.source_adapter_manifest()}
    check("E1 the exact Work-79 Casali and Pachner pins remain uniquely present",
          set((bf.CASALI_SOURCE_ID, bf.PACHNER_SOURCE_ID)) <= set(source_rows)
          and source_rows[bf.CASALI_SOURCE_ID].adapter_identifier
          == bf.CASALI_ADAPTER_ID
          and source_rows[bf.PACHNER_SOURCE_ID].adapter_identifier
          == bf.PACHNER_ADAPTER_ID)
    check("E2 the Casali source-local statement names same manifold and fixed boundary",
          "same compact PL manifold" in
          source_rows[bf.CASALI_SOURCE_ID].source_local_statement
          and "agree on the boundary" in
          source_rows[bf.CASALI_SOURCE_ID].source_local_statement
          and len(source_rows[bf.CASALI_SOURCE_ID].hypotheses) == 3)
    check("E3 the Pachner source-local statement remains an ambient PL-equivalence theorem",
          "PL-homeomorphic triangulated manifolds" in
          source_rows[bf.PACHNER_SOURCE_ID].source_local_statement
          and "boundary move convention" in
          source_rows[bf.PACHNER_SOURCE_ID].hypotheses[-1])

    casali_pin = bf.reviewed_external_pin(bf.CASALI_SOURCE_ID)
    pachner_pin = bf.reviewed_external_pin(bf.PACHNER_SOURCE_ID)
    check("E4 external theorem pins replay against exact Work-79 source payloads",
          casali_pin.verifies() and pachner_pin.verifies()
          and casali_pin.source_identifier == bf.CASALI_SOURCE_ID
          and pachner_pin.source_identifier == bf.PACHNER_SOURCE_ID)
    check("E5 source pins remain visibly external rather than local path witnesses",
          "Work-79 pin" in casali_pin.imported_statement
          and "Work-79 pin" in pachner_pin.imported_statement
          and not hasattr(casali_pin, "path")
          and not hasattr(pachner_pin, "occurrences"))
    translation = bf.vertical_move_translation()
    check("E6 the source move convention translates to exactly M_v in dimension three",
          translation.verifies()
          and translation.schema_identifiers == tuple(row.identifier for row in bf.M_V)
          and translation.schema_digest == bf.M_V_DIGEST
          and translation.dimension == 3
          and len(translation.source_operations) == 4)
    seam = bf.RelativeBallIdentificationSeam()
    check("E7 PL-ball uniqueness is an explicit relative-boundary implication seam",
          seam.verifies()
          and seam.relative_boundary_required is True
          and seam.implication == bf.PL_BALL_UNIQUENESS_IMPLICATION
          and "homeomorphic" in seam.implication)
    request = bf.reviewed_adapter_request()
    check("E8 the reviewed request holds only typed source imports and topology seams",
          request.verifies_available()
          and request.relative_ball_identification == seam
          and request.casali_import == casali_pin
          and request.pachner_import == pachner_pin
          and request.move_translation == translation)

    with mock.patch.object(
        pr, "recognize_b3_decision",
        side_effect=AssertionError("relative adapter touched opaque recognition"),
    ) as backend_spy:
        adapter = bf.build_relative_pachner_adapter(after_two, canonical, request)
    check("E9 local adapter replay never calls the retained opaque recognizer",
          backend_spy.call_count == 0
          and type(adapter) is bf.RelativePachnerAdapter
          and adapter.verifies())
    expected_predicates = (
        "boundary_fibration.same_pl_ball",
        "boundary_fibration.boundary_literal_tau",
        "boundary_fibration.replay_relative_bistellar",
        "boundary_fibration.inert_decoration_transport",
        "source_trust.casali_pin",
        "boundary_fibration.finite_pl_triangulation",
        "boundary_fibration.explicit_pl_homeomorphism",
        "boundary_fibration.pachner_move_translation",
        "source_trust.pachner_pin",
    )
    check("E10 all nine exact Work-79 local predicates replay in frozen order",
          tuple(row.predicate_id for row in adapter.replays) == expected_predicates
          and tuple(row.predicate_id for row in adapter.replays)
          == bf.ALL_ADAPTER_PREDICATES)
    manifest_obligations = {
        obligation.local_predicate_id: obligation
        for adapter_row in adapter_rows.values()
        if adapter_row.identifier in {bf.CASALI_ADAPTER_ID, bf.PACHNER_ADAPTER_ID}
        for obligation in adapter_row.obligations
    }
    check("E11 every replay retains its exact obligation and evidence-kind binding",
          all(
              row.obligation_identifier
              == manifest_obligations[row.predicate_id].identifier
              and row.evidence_kind
              is manifest_obligations[row.predicate_id].required_evidence
              and re.fullmatch(r"[0-9a-f]{64}", row.evidence_digest)
              for row in adapter.replays
          ))
    check("E12 the adapter records all six requested local bridge themes",
          "certified PL B3" in adapter.replays[0].assertion
          and "signed boundaries" in adapter.replays[1].assertion
          and "four guarded" in adapter.replays[2].assertion
          and "inert" in adapter.replays[3].assertion
          and "finite replayed PL" in adapter.replays[5].assertion
          and "PL-ball uniqueness" in adapter.replays[6].assertion)
    existence = bf.relative_connectivity_existence(adapter)
    check("E13 the imported conclusion is replayable finite-path existence only",
          existence.verifies()
          and existence.source_digest == after_two.current.digest
          and existence.target_digest == canonical.current.digest
          and existence.move_schema_digest == bf.M_V_DIGEST)
    check("E14 existence is not an explicit path or an algorithmic bound",
          not hasattr(existence, "path")
          and not hasattr(existence, "occurrences")
          and not hasattr(existence, "bound")
          and existence.imported_implication == bf.CASALI_FIXED_BOUNDARY_IMPORT)
    rebuilt_canonical, canonical_adapter = bf.canonical_relative_reduction(after_two)
    check("E15 the canonical specialization returns C(S) plus an adapter, not a path",
          rebuilt_canonical.current == canonical.current
          and type(canonical_adapter) is bf.RelativePachnerAdapter
          and canonical_adapter.verifies()
          and not hasattr(canonical_adapter, "path"))

    missing_uniqueness = replace(request, relative_ball_identification=None)
    uniqueness_debt = bf.build_relative_pachner_adapter(
        after_two, canonical, missing_uniqueness,
    )
    check("E16 omitting the PL-ball uniqueness seam yields the first typed debt",
          type(uniqueness_debt) is bf.AdapterDebt
          and uniqueness_debt.verifies()
          and uniqueness_debt.failed_predicate_id
          == "boundary_fibration.same_pl_ball"
          and uniqueness_debt.satisfied_replays == ())
    missing_translation = replace(request, move_translation=None)
    translation_debt = bf.build_relative_pachner_adapter(
        after_two, canonical, missing_translation,
    )
    check("E17 omitting move translation preserves earlier replays and serializes debt",
          type(translation_debt) is bf.AdapterDebt
          and translation_debt.verifies()
          and translation_debt.failed_predicate_id
          == "boundary_fibration.replay_relative_bistellar"
          and tuple(row.predicate_id for row in translation_debt.satisfied_replays)
          == expected_predicates[:2])
    missing_casali = replace(request, casali_import=None)
    casali_debt = bf.build_relative_pachner_adapter(
        after_two, canonical, missing_casali,
    )
    check("E18 omitting the Casali source pin is a source-trust debt, not disconnection",
          type(casali_debt) is bf.AdapterDebt
          and casali_debt.verifies()
          and casali_debt.failed_predicate_id == "source_trust.casali_pin"
          and "Conditional[VerticalConnectivity" in casali_debt.conditional_result)
    missing_pachner = replace(request, pachner_import=None)
    pachner_debt = bf.build_relative_pachner_adapter(
        after_two, canonical, missing_pachner,
    )
    check("E19 omitting the Pachner source pin reaches the final exact trust debt",
          type(pachner_debt) is bf.AdapterDebt
          and pachner_debt.verifies()
          and pachner_debt.failed_predicate_id == "source_trust.pachner_pin"
          and len(pachner_debt.satisfied_replays) == 8)
    other_sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(i, am.AtomicLabel.one()) for i in range(4)),
        tetra_sphere().faces,
        "different literal fibre base",
    )
    other = bf.C(other_sphere)
    boundary_debt = bf.build_relative_pachner_adapter(canonical, other, request)
    check("E20 distinct literal fibre bases yield boundary adapter debt",
          type(boundary_debt) is bf.AdapterDebt
          and boundary_debt.verifies()
          and boundary_debt.failed_predicate_id
          == "boundary_fibration.boundary_literal_tau"
          and len(boundary_debt.satisfied_replays) == 1)
    forged_replay = replace(adapter.replays[0], evidence_digest="0" * 64)
    check("E21 a forged local-evidence digest invalidates the adapter",
          not replace(adapter, replays=(forged_replay, *adapter.replays[1:])).verifies())
    wrong_pin = replace(casali_pin, source_payload_digest="f" * 64)
    check("E22 a source citation with a changed payload digest fails closed",
          not wrong_pin.verifies()
          and not replace(request, casali_import=wrong_pin).verifies_available())
    check("E23 a debt cannot be promoted to imported existence",
          rejects(lambda: bf.relative_connectivity_existence(casali_debt),
                  TypeError, "fully replayed"))
    check("E24 exact imports retain both source nonclaims about semantics and bounds",
          "decorated macrofaces" in
          source_rows[bf.CASALI_SOURCE_ID].explicit_nonclaim
          and "path bounds" in
          source_rows[bf.PACHNER_SOURCE_ID].explicit_nonclaim)
    return existence


def bfs_panel(
    canonical: bf.CertifiedFibreCarrier,
    after14: bf.CertifiedFibreCarrier,
    after_two: bf.CertifiedFibreCarrier,
    occurrence14: bf.VerticalMoveOccurrence,
    existence: bf.RelativeConnectivityExistence,
) -> None:
    section("F. Deterministic BFS: replayable FOUND or honest UNKNOWN")
    source_signed = production_state_signed(canonical.current)
    boundary = frozenset(canonical.base.boundary_vertex_codes)
    independent_neighbors = enumerate_occurrences(source_signed, boundary)
    production_neighbors = bf.vertical_neighbors(canonical.current)
    production_sites = tuple((item.kind.value, item.site, item.inverse_site)
                             for item in production_neighbors)
    check("F1 production enumerates the complete independent canonical-cone neighbours",
          len(production_neighbors) == 22
          and set(production_sites) == set(independent_neighbors))
    check("F2 every emitted successor is replayable, boundary-fixed, and M_v-typed",
          all(item.verifies()
              and item.source == canonical.current
              and item.target.boundary_chain == canonical.base.oriented_tau_chain
              and item.schema_digest == bf.M_V_DIGEST
              for item in production_neighbors))
    check("F3 successor ordering is M_v order followed by lexicographic sites",
          tuple(item.kind for item in production_neighbors[:12])
          == (bf.VerticalMoveKind.ONE_FOUR,) * 12
          and tuple(item.site for item in production_neighbors[:12])
          == tuple(sorted(item.site for item in production_neighbors[:12])))
    finite_branching = bf.finite_branching_certificate()
    check("F4 finite branching freezes schema order, max-plus-one names, and the quotient rule",
          finite_branching.verifies()
          and finite_branching.schema_digest == bf.M_V_DIGEST
          and finite_branching.fresh_name_rule
          == "max-used-unified-integer-code-plus-one"
          and finite_branching.quotient_rule
          == "exact-boundary-fixed-interior-permutation-minimum")

    trivial_budget = bf.BFSBudget(max_depth=0, max_states=1, max_queue=1)
    trivial = bf.bounded_vertical_bfs(canonical, canonical, trivial_budget)
    check("F5 zero-depth search recognizes the trivial path before charging expansion",
          trivial.verifies()
          and trivial.decision is bf.BFSDecision.FOUND
          and trivial.path.verifies()
          and trivial.path.occurrences == ()
          and trivial.expanded_states == 0)
    check("F6 even the trivial hit carries an explicit terminal isomorphism",
          trivial.terminal_isomorphism.verifies()
          and dict(trivial.terminal_isomorphism.vertex_map)
          == {vertex: vertex for vertex in all_vertices(source_signed)}
          and trivial.truncation is None)

    depth_miss = bf.bounded_vertical_bfs(canonical, after14, trivial_budget)
    check("F7 depth-zero truncation is UNKNOWN with no fabricated negative evidence",
          depth_miss.verifies()
          and depth_miss.decision is bf.BFSDecision.UNKNOWN
          and depth_miss.truncation is bf.BFSTruncation.DEPTH_LIMIT
          and depth_miss.path is None
          and depth_miss.terminal_isomorphism is None)
    state_miss = bf.bounded_vertical_bfs(
        canonical, after14,
        bf.BFSBudget(max_depth=1, max_states=1, max_queue=100),
    )
    check("F8 state-limit exhaustion is also UNKNOWN and records exact effort",
          state_miss.verifies()
          and state_miss.decision is bf.BFSDecision.UNKNOWN
          and state_miss.truncation is bf.BFSTruncation.STATE_LIMIT
          and state_miss.expanded_states == 1
          and state_miss.enqueued_states == 1)
    queue_miss = bf.bounded_vertical_bfs(
        canonical, after_two,
        bf.BFSBudget(max_depth=2, max_states=100, max_queue=1),
    )
    check("F9 queue-limit exhaustion remains UNKNOWN, never disconnected",
          queue_miss.verifies()
          and queue_miss.decision is bf.BFSDecision.UNKNOWN
          and queue_miss.truncation is bf.BFSTruncation.QUEUE_LIMIT
          and queue_miss.path is None)

    found = bf.bounded_vertical_bfs(
        canonical, after14,
        bf.BFSBudget(max_depth=1, max_states=100, max_queue=100),
    )
    check("F10 a sufficient finite budget returns one replayable 1-4 path",
          found.verifies()
          and found.decision is bf.BFSDecision.FOUND
          and found.path.verifies()
          and len(found.path.occurrences) == 1
          and found.path.terminal.current == occurrence14.target)
    check("F11 the found occurrence agrees with independent orientation and site data",
          production_state_signed(found.path.terminal.current)
          == apply_occurrence(
              source_signed,
              ("1-4", occurrence14.site, occurrence14.inverse_site),
          )
          and found.path.occurrences[0].site == occurrence14.site)
    independent_status, independent_path, independent_expansions = independent_bfs(
        source_signed, production_state_signed(after14.current), boundary, 2,
    )
    check("F12 the independent quotient BFS also finds a one-edge path",
          independent_status == "found"
          and len(independent_path) == 1
          and independent_expansions == 1)
    check("F13 FOUND carries a boundary-fixed terminal map, not hash equality alone",
          found.terminal_isomorphism.verifies()
          and found.terminal_isomorphism.source == found.path.terminal.current
          and found.terminal_isomorphism.target == after14.current
          and found.truncation is None)

    raw14 = ("1-4", occurrence14.site, occurrence14.inverse_site)
    expected14 = apply_occurrence(source_signed, raw14)
    rename = {vertex: vertex for vertex in all_vertices(expected14)}
    rename[0] = 10
    rename[occurrence14.inverse_site[0]] = 11
    renamed_signed = transport_orientation(expected14, rename)
    renamed_ball = independently_certify_relabelled_one_four(
        raw14, renamed_signed, rename,
    )
    renamed_target = bf.admit_certified_fibre(
        canonical.base,
        tuple(oriented_tuple(support, sign) for support, sign in renamed_signed),
        renamed_ball,
    )
    renamed_found = bf.bounded_vertical_bfs(
        canonical, renamed_target,
        bf.BFSBudget(max_depth=1, max_states=100, max_queue=100),
    )
    check("F14 BFS finds a target whose interior names differ from its explored state",
          renamed_found.verifies()
          and renamed_found.decision is bf.BFSDecision.FOUND
          and renamed_found.path.terminal.current != renamed_target.current
          and len(renamed_found.path.occurrences) == 1)
    check("F15 the nonliteral terminal equality is discharged by a nonidentity map",
          renamed_found.terminal_isomorphism.verifies()
          and any(left != right for left, right
                  in renamed_found.terminal_isomorphism.vertex_map)
          and all(dict(renamed_found.terminal_isomorphism.vertex_map)[vertex] == vertex
                  for vertex in boundary))

    check("F16 BFS decisions have exactly FOUND and UNKNOWN, no disconnection value",
          tuple(item.value for item in bf.BFSDecision) == ("FOUND", "UNKNOWN")
          and rejects(lambda: bf.BFSDecision("DISCONNECTED"), ValueError))
    check("F17 a truncated transcript cannot be relabelled FOUND without a path",
          not replace(depth_miss, decision=bf.BFSDecision.FOUND).verifies())
    check("F18 a FOUND transcript cannot discard or forge its terminal map",
          not replace(found, terminal_isomorphism=None).verifies()
          and not replace(
              found,
              terminal_isomorphism=replace(
                  found.terminal_isomorphism,
                  vertex_map=(
                      (found.terminal_isomorphism.vertex_map[0][0],
                       found.terminal_isomorphism.vertex_map[1][1]),
                      *found.terminal_isomorphism.vertex_map[1:],
                  ),
              ),
          ).verifies())
    check("F19 effort counts and transcript digests are deterministic evidence",
          not replace(found, expanded_states=found.expanded_states + 1).verifies()
          and not replace(found, transcript_digest="0" * 64).verifies())
    check("F20 Boolean and zero-size BFS limits fail exact admission",
          rejects(lambda: bf.BFSBudget(True, 1, 1), ValueError, "exact")
          and rejects(lambda: bf.BFSBudget(1, 0, 1), ValueError, "positive")
          and rejects(lambda: bf.BFSBudget(1, 1, 0), ValueError, "positive"))
    check("F21 BFS refuses to cross distinct semantic fibre bases",
          rejects(lambda: bf.bounded_vertical_bfs(
              canonical,
              bf.C(am.SemanticSphere(
                  tuple(am.SemanticVertex(i, am.AtomicLabel.one()) for i in range(4)),
                  tetra_sphere().faces,
                  "other BFS fibre",
              )),
              bf.BFSBudget(1, 10, 10),
          ), ValueError, "cannot cross"))

    completeness = bf.ExplicitPathEnumerationCompletenessSeam(
        bf.EXPLICIT_PATH_ENUMERATION_COMPLETENESS,
        bf.M_V_DIGEST,
        "vertical_neighbors-complete-for-every-ground-M_v-occurrence",
        "boundary-fixed-isomorphism-equivariant-path-lift",
    )
    check("F22 universal enumeration coverage remains one explicit named premise",
          completeness.verifies()
          and "not inferred" in completeness.theorem
          and not hasattr(bf, "explicit_path_enumeration_completeness"))
    implication = bf.eventual_bfs_discovery(existence, completeness)
    check("F23 eventual discovery consumes existence, finite branching, and coverage separately",
          implication.verifies()
          and implication.existence == existence
          and implication.finite_branching.verifies()
          and implication.enumeration_completeness == completeness)
    check("F24 eventual discovery still supplies no practical numerical bound",
          implication.practical_bound is None
          and "no path-length" in implication.implication
          and not hasattr(implication, "path"))
    check("F25 omission or forgery of enumeration completeness fails closed",
          rejects(lambda: bf.eventual_bfs_discovery(existence), TypeError)
          and rejects(lambda: bf.eventual_bfs_discovery(existence, object()),
                      TypeError, "universal path-enumeration")
          and not replace(
              completeness, schema_digest="f" * 64,
          ).verifies())
    forced_digest = "c" * 64
    with mock.patch.object(
        bf,
        "_canonical_state_key_digest",
        return_value=forced_digest,
    ):
        collision_found = bf.bounded_vertical_bfs(
            canonical, after14,
            bf.BFSBudget(max_depth=1, max_states=100, max_queue=100),
        )
        collision_replays_under_instrumentation = collision_found.verifies()
    check("F26 forced SHA-256 metadata collision cannot merge distinct canonical states",
          collision_replays_under_instrumentation
          and collision_found.decision is bf.BFSDecision.FOUND
          and len(collision_found.path.occurrences) == 1
          and collision_found.path.terminal.current == after14.current
          and len(collision_found.visited_canonical_keys) == 2
          and collision_found.visited_canonical_keys[0]
          != collision_found.visited_canonical_keys[1]
          and collision_found.visited_canonical_digests
          == (forced_digest, forced_digest))


def lean_code_without_comments_or_strings(source: str) -> str:
    without_blocks = re.sub(r"/-.*?-/", "", source, flags=re.DOTALL)
    without_lines = re.sub(r"--[^\n]*", "", without_blocks)
    return re.sub(r'"(?:\\.|[^"\\])*"', '""', without_lines)


def repository_panel() -> None:
    section("G. Lean boundary, source pins, repository artifacts, and ledger phase")
    required_files = (
        "apoly/boundary_fibration.py",
        "env-lean/EnvLean/BoundaryFibration.lean",
        "experiments/exp97_boundary_fibration.py",
        "work-82.md",
        "audit-4.md",
        "audit-4-coverage.md",
        "theorem-ledger.json",
    )
    check("G1 every Work-82 implementation, log, and cumulative surface exists",
          all((ROOT / path).is_file() for path in required_files))
    audit_text = (ROOT / "audit-4.md").read_text(encoding="utf-8")
    check("G2 the reviewed audit plan names all three Work-82 implementation artifacts",
          all(path in audit_text for path in required_files[:3])
          and "Work 82" in audit_text
          and "literal boundary `tau(S)`" in audit_text)
    work_text = (ROOT / "work-82.md").read_text(encoding="utf-8")
    check("G3 the Work log retains exact vertical-connectivity nonclaims",
          all(fragment in work_text for fragment in (
              "does not prove horizontal connectivity",
              "path-length or intermediate-size bound",
              "opaque `RecognizedBall`",
              "treat search exhaustion",
              "exact Work-79 pins",
          )))
    check("G4 every public production export resolves with no duplicate names",
          len(bf.__all__) == len(set(bf.__all__))
          and all(hasattr(bf, name) for name in bf.__all__))

    lean_path = ROOT / "env-lean/EnvLean/BoundaryFibration.lean"
    lean_text = lean_path.read_text(encoding="utf-8")
    lean_code = lean_code_without_comments_or_strings(lean_text)
    check("G5 Lean fibre membership stores literal tau boundary equality",
          "structure Carrier" in lean_code
          and "certified.carrier.boundaryTriangles = tau sphere.boundary"
          in lean_code
          and "def C" in lean_code)
    check("G5b Lean states are genuine general tetrahedra, not cone-shaped aliases",
          "structure OrientedTetrahedron" in lean_code
          and "structure SimplicialSnapshot" in lean_code
          and "generalSnapshot_represents_multiple_interiors" in lean_code
          and "fourInteriorTetrahedron_ne_liftCone" in lean_code
          and "def liftWork81Snapshot" in lean_code)
    check("G5c the Work-81 lift and general simplicial certificate seam are explicit",
          "structure SimplicialCertificateReplayEnvironment" in lean_code
          and "structure CertifiedSimplicialBall" in lean_code
          and "work81LiftReplays" in lean_code
          and "canonicalWork81Certificate" in lean_code)
    check("G6 Lean freezes exactly four inverse-closed vertical schemata",
          "def Mv : List VerticalSchema" in lean_code
          and "[.oneFour, .fourOne, .twoThree, .threeTwo]" in lean_code
          and "theorem Mv_inverse_closed" in lean_code)
    check("G7 Lean occurrences expose local, boundary, inverse, and inert guards",
          all(fragment in lean_code for fragment in (
              "kernel.interiorOccurrence",
              "kernel.changedStarLegal",
              "target.boundaryTriangles = source.boundaryTriangles",
              "allNewInteriorVerticesInert",
              "applyMove target raw.inverseMove = some source",
          )))
    check("G8 Lean paths preserve Phi and PL-ball status only through named adapters",
          "theorem semanticPhi_preserved" in lean_code
          and "theorem preserves_isPLBall" in lean_code
          and "SimplicialBistellarPreservationAdapter" in lean_code
          and "SimplicialCertificateSoundnessAdapter" in lean_code)
    check("G9 Lean terminal maps and semantic reindexing are explicit records",
          all(f"structure {name}" in lean_code for name in (
              "BoundaryFixedTerminalIso", "BoundaryReindexCertificate",
              "ReindexedCarrierCertificate",
          ))
          and "forward_exact" in lean_code and "backward_exact" in lean_code)
    check("G10 Lean serializes the PL-ball uniqueness seam and both Work-79 pins",
          "structure PLBallUniquenessAdapter" in lean_code
          and "structure RelativeSourceBridge" in lean_code
          and "pinCasaliAdapter" in lean_code
          and "pinPachnerAdapter" in lean_code)
    check("G10b Lean locks every exact Work-79 adapter predicate identifier",
          "theorem predicateIds_exact" in lean_code
          and all(f'\"{identifier}\"' in lean_text for identifier in (
              "boundary_fibration.same_pl_ball",
              "boundary_fibration.boundary_literal_tau",
              "boundary_fibration.replay_relative_bistellar",
              "boundary_fibration.inert_decoration_transport",
              "boundary_fibration.finite_pl_triangulation",
              "boundary_fibration.explicit_pl_homeomorphism",
              "boundary_fibration.pachner_move_translation",
              "source_trust.casali_pin",
              "source_trust.pachner_pin",
          )))
    check("G11 Lean keeps source debts as data and connectivity relative",
          "inductive AdapterDebtKind" in lean_code
          and "missingPLBallUniqueness" in lean_code
          and "missingSourceImport" in lean_code
          and "theorem verticalConnectivity_relative" in lean_code)
    check("G12 Lean bounded outcomes contain only found and unknown constructors",
          re.search(
              r"inductive BoundedSearchOutcome[\s\S]*?\| found[\s\S]*?\| unknown",
              lean_code,
          ) is not None
          and "disconnected" not in lean_code.lower())
    check("G13 enumeration completeness and practical bounds have no inhabitants",
          "def ExplicitPathEnumerationComplete" in lean_code
          and "(enumerates : ExplicitPathEnumerationComplete" in lean_code
          and "def UnconditionalVerticalCoverage" in lean_code
          and "def HasUniformPracticalBound" in lean_code
          and not re.search(
              r"(?:theorem|def)\s+\w+[^:]*:\s*(?:UnconditionalVerticalCoverage|HasUniformPracticalBound)",
              lean_code,
          ))
    check("G14 Lean introduces no sorry, admit, custom axiom, or opaque proof declaration",
          not re.search(r"\b(?:sorry|admit)\b", lean_code)
          and not re.search(r"(?m)^\s*(?:axiom|opaque)\s+", lean_code))
    check("G15 Lean prints the axiom dependencies of all central boundary theorems",
          lean_text.count("#print axioms EnvLean.BoundaryFibration.") >= 20)
    aggregate = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    check("G16 the aggregate Lean target imports BoundaryFibration",
          "import EnvLean.BoundaryFibration" in aggregate)

    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    record = next(item for item in ledger["records"]
                  if item["id"] == "geometry.boundary-fibration")
    artifacts = ledger["artifact_index"]["geometry.boundary-fibration"]
    implementation_evidence = {
        "apoly/boundary_fibration.py",
        "env-lean/EnvLean/BoundaryFibration.lean",
        "experiments/exp97_boundary_fibration.py",
        "work-82.md",
    }
    ledger_phase_consistent = (
        record["status"] == "open"
        and ledger["updated_after_work"] == 81
        and set(record["evidence"]) == {"audit-4.md", "audit-4-coverage.md"}
        and set(artifacts) == {"audit-4.md", "audit-4-coverage.md"}
    ) or (
        record["status"] in {"definition", "computed", "proved", "conditional"}
        and ledger["updated_after_work"] >= 82
        and implementation_evidence <= set(record["evidence"])
        and implementation_evidence <= set(artifacts)
    )
    check("G17 the ledger row exists without requiring premature self-promotion",
          "fixed-semantic-boundary carrier fibre" in record["object"]
          and ledger_phase_consistent
          and all((ROOT / path).is_file() for path in artifacts))
    coverage_text = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage_line = next(line for line in coverage_text.splitlines()
                      if line.startswith("| 82 | `exp97` |"))
    check("G18 cumulative coverage retains exactly one phase-aware Work-82 row",
          coverage_text.count("| 82 | `exp97` |") == 1
          and "vertical fibre" in stage_line
          and ("planned" in stage_line or "live" in stage_line
               or "complete" in stage_line))
    check("G19 source and experiment digests are exact lowercase SHA-256 values",
          all(re.fullmatch(r"[0-9a-f]{64}", hashlib.sha256(
              (ROOT / path).read_bytes(),
          ).hexdigest()) for path in required_files[:3]))


print("Experiment 97 -- boundary fibration and relative Pachner reduction", flush=True)
_sphere, _canonical_signed, _boundary_vertices, _canonical = base_panel()
_occurrence14, _occurrence23 = vertical_move_panel(
    _sphere, _canonical_signed, _boundary_vertices, _canonical,
)
_after14, _after_two = path_and_guard_panel(
    _canonical, _occurrence14, _occurrence23,
)
isomorphism_and_reindex_panel(
    _sphere, _canonical_signed, _canonical, _after14,
)
_existence = adapter_panel(_canonical, _after_two)
bfs_panel(_canonical, _after14, _after_two, _occurrence14, _existence)
repository_panel()


EXPECTED_CHECKS = 146
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
print(f"\nExperiment 97 complete: {PASS} PASS, 0 FAIL", flush=True)
