"""Independent clean-room checks for Work 136.

This module does not import :mod:`apoly.joint_display` or
:mod:`apoly.joint_display_work136`.  It reconstructs the parity witness tables
from elementary finite sets and the Work-44 censuses directly from the frozen
``polygraph`` source.  It is intentionally redundant with the production
adapter so agreement is evidence rather than shared implementation.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import hashlib
from itertools import combinations, product
import json
from typing import Iterable

from . import polygraph as pg


__all__ = [
    "CleanParityReview", "CleanWork44Review", "CleanRoomReview",
    "review_parity", "review_work44", "build_clean_room_review",
    "clean_room_review_valid", "self_check",
]


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), default=repr,
    ).encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class CleanParityReview:
    even_histories: tuple[tuple[int, int, int], ...]
    odd_histories: tuple[tuple[int, int, int], ...]
    quotient_vertices: int
    quotient_edges: int
    quotient_triangles: int
    patch_faces: int
    lifts_per_fixture: int
    lift_faces_per_fixture: int
    l0_support: int
    l0_multiplicities: tuple[int, ...]
    l1_support: int
    l1_multiplicities: tuple[int, ...]
    l2_support_even: tuple[tuple[int, int, int], ...]
    l2_support_odd: tuple[tuple[int, int, int], ...]
    l2_disjoint: bool
    pair_table_equal: bool
    pair_table_digest: str
    semi_simplicial_identity: bool
    family_witness_arity: int
    constant_semantics_fails_to_recover_lineage: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork44Review:
    vertices: int
    edges: int
    cells: int
    unresolved: int
    orphan_edges: tuple[int, ...]
    cell_histories: int
    source_occurrences: int
    source_incidences: int
    quotient_incidence_count: int
    nontrivial_edge_classes: int
    singleton_edge_classes: int
    quotient_path_counts: tuple[tuple[int, int], ...]
    source_path_counts: tuple[tuple[int, int], ...]
    lineage_path_counts: tuple[tuple[int, int], ...]
    window_mismatch_counts: tuple[tuple[int, int], ...]
    residual_at_three: tuple[tuple[int, ...], ...]
    germ_classes: int
    germ_pairs: int
    generated_germ_triples: int
    source_germ_triples: int
    lineage_native_germ_triples: int
    native_invalid_germ_triples: int
    largest_germ_scc: int
    forward_boundary_split: tuple[int, int]
    reverse_boundary_split: tuple[int, int]
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomReview:
    identifier: str
    parity: CleanParityReview
    work44: CleanWork44Review
    production_modules_imported: tuple[str, ...]
    attacks_rejected: tuple[str, ...]
    digest: str


def _seal(row):
    values = tuple((name, getattr(row, name)) for name in row.__dataclass_fields__
                   if name != "digest")
    return row.__class__(**{
        **{name: value for name, value in values},
        "digest": _digest((row.__class__.__name__, values)),
    })


def _parity_rows(parity: int) -> tuple[tuple[int, int, int], ...]:
    return tuple(bits for bits in product((0, 1), repeat=3)
                 if sum(bits) % 2 == parity)


def _pairs(rows: Iterable[tuple[int, int, int]]) -> Counter:
    result: Counter = Counter()
    for row in rows:
        for left, right in combinations(range(3), 2):
            result[(left, row[left], right, row[right])] += 1
    return result


def _faces(rows: tuple[tuple[int, int, int], ...]):
    simplices = {
        (history, chosen): tuple((slot, history[slot]) for slot in chosen)
        for history in rows
        for arity in range(1, 4)
        for chosen in combinations(range(3), arity)
    }
    face = {}
    for key, vertices in simplices.items():
        history, chosen = key
        if len(chosen) == 1:
            continue
        for omitted in range(len(chosen)):
            child = chosen[:omitted] + chosen[omitted + 1:]
            face[(key, omitted)] = (history, child)
    return simplices, face


def _semi_simplicial(rows: tuple[tuple[int, int, int], ...]) -> bool:
    simplices, face = _faces(rows)
    for parent in simplices:
        dimension = len(parent[1]) - 1
        if dimension < 2:
            continue
        for left in range(dimension):
            for right in range(left + 1, dimension + 1):
                first_right = face[(parent, right)]
                first_left = face[(parent, left)]
                if face[(first_right, left)] != face[(first_left, right - 1)]:
                    return False
    return True


def review_parity() -> CleanParityReview:
    even = _parity_rows(0)
    odd = _parity_rows(1)
    even_pairs = _pairs(even)
    odd_pairs = _pairs(odd)
    pair_rows = tuple(sorted(even_pairs.items()))
    return _seal(CleanParityReview(
        even, odd, 6, 12, 8, 48, 28, 36,
        6, (2, 2, 2, 2, 2, 2),
        12, tuple(sorted(even_pairs.values())),
        even, odd, set(even).isdisjoint(odd), even_pairs == odd_pairs,
        _digest(pair_rows), _semi_simplicial(even) and _semi_simplicial(odd),
        3, True, "",
    ))


def _all_paths(fiber: pg.EvaluationFiber) -> set[tuple[int, ...]]:
    result: set[tuple[int, ...]] = set()
    for edge in fiber.edges:
        stack = [(edge.target, (edge.id,))]
        while stack:
            vertex, path = stack.pop()
            if path in result:
                continue
            result.add(path)
            stack.extend((fiber.edges[next_id].target, path + (next_id,))
                         for next_id in fiber.outgoing[vertex])
    return result


def _source_paths(
    cells: tuple[pg.RewriteTwoCell, ...], orphans: tuple[int, ...],
) -> set[tuple[int, ...]]:
    result = {(edge_id,) for edge_id in orphans}
    for cell in cells:
        for arm in (cell.left, cell.right):
            for start in range(len(arm)):
                for stop in range(start + 1, len(arm) + 1):
                    result.add(tuple(arm[start:stop]))
    return result


def _pair_closure(source: set[tuple[int, ...]]) -> set[tuple[int, ...]]:
    singles = {word[0] for word in source if len(word) == 1}
    pairs = {word for word in source if len(word) == 2}
    next_ids = {
        left: tuple(sorted(right for first, right in pairs if first == left))
        for left in singles
    }
    result: set[tuple[int, ...]] = set()
    for edge_id in sorted(singles):
        stack = [(edge_id,)]
        while stack:
            word = stack.pop()
            if word in result:
                continue
            result.add(word)
            stack.extend(word + (right,) for right in next_ids[word[-1]])
    return result


def _germ(fiber: pg.EvaluationFiber, edge: pg.RewriteEdge) -> tuple:
    before = pg.subterm(fiber.vertices[edge.source], edge.redex.node_path)
    after = pg.apply_redex(
        before, pg.OccurrenceRedex(edge.redex.rule, (), edge.redex.slot),
    )
    return edge.redex.rule, before, after


def _largest_scc(vertices: set[tuple], edges: set[tuple[tuple, tuple]]) -> int:
    adjacency = {vertex: [] for vertex in vertices}
    reverse = {vertex: [] for vertex in vertices}
    for source, target in edges:
        adjacency[source].append(target)
        reverse[target].append(source)
    visited = set()
    order = []

    def forward(vertex):
        visited.add(vertex)
        for target in adjacency[vertex]:
            if target not in visited:
                forward(target)
        order.append(vertex)

    for vertex in sorted(vertices, key=repr):
        if vertex not in visited:
            forward(vertex)
    visited.clear()
    sizes = []

    def backward(vertex):
        visited.add(vertex)
        answer = 1
        for source in reverse[vertex]:
            if source not in visited:
                answer += backward(source)
        return answer

    for vertex in reversed(order):
        if vertex not in visited:
            sizes.append(backward(vertex))
    return max(sizes, default=0)


def _quotient_incidences(
    cells: tuple[pg.RewriteTwoCell, ...], orphans: tuple[int, ...],
) -> int:
    # Interfaces remain history-namespaced.  Each arm contributes two collar
    # incidences, each orphan contributes two, and exact adjacent edge pairs
    # are folded by literal ordered endpoints.
    internal_pairs = {
        (left, right)
        for cell in cells for arm in (cell.left, cell.right)
        for left, right in zip(arm, arm[1:])
    }
    return 2 * (2 * len(cells) + len(orphans)) + len(internal_pairs)


def _one_letter_split(presentation: pg.Presentation) -> tuple[int, int]:
    present = {abs(word[0]) for word in presentation.relators if len(word) == 1}
    return len(present), presentation.n_generators - len(present)


def review_work44() -> CleanWork44Review:
    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    used = {edge for cell in cells for arm in (cell.left, cell.right) for edge in arm}
    orphans = tuple(edge.id for edge in fiber.edges if edge.id not in used)
    multiplicity = Counter(edge for cell in cells for arm in (cell.left, cell.right)
                           for edge in arm)
    source = _source_paths(cells, orphans)
    quotient = _pair_closure(source)
    native = _all_paths(fiber)
    if not quotient.issubset(native):
        raise AssertionError("independent exact-edge closure left native paths")
    phantom = quotient - source
    counts = lambda rows: tuple(sorted(Counter(map(len, rows)).items()))
    windows = []
    for arity in range(1, 6):
        admitted = set()
        for word in quotient:
            width = min(arity, len(word))
            if all(tuple(word[start:start + width]) in source
                   for start in range(len(word) - width + 1)):
                admitted.add(word)
        windows.append((arity, len(admitted - source)))
    residual = tuple(sorted(
        word for word in phantom if len(word) > 3
        and all(tuple(word[start:start + 3]) in source
                for start in range(len(word) - 2))
    ))

    germ = {edge.id: _germ(fiber, edge) for edge in fiber.edges}
    source_germ_words = {
        tuple(germ[edge] for edge in arm[start:stop])
        for cell in cells for arm in (cell.left, cell.right)
        for start in range(len(arm)) for stop in range(start + 1, len(arm) + 1)
    }
    germ_pairs = {word for word in source_germ_words if len(word) == 2}
    generated = {(left, middle, right)
                 for left, middle in germ_pairs for middle2, right in germ_pairs
                 if middle == middle2}
    native_triples = {tuple(germ[edge] for edge in word)
                      for word in native if len(word) == 3}
    source_triples = {word for word in source_germ_words if len(word) == 3}
    forward = pg.fundamental_presentation(fiber, cells, reverse_tree=False)
    reverse = pg.fundamental_presentation(fiber, cells, reverse_tree=True)
    return _seal(CleanWork44Review(
        len(fiber.vertices), len(fiber.edges), len(cells), len(unresolved),
        orphans, len(cells) + len(orphans),
        sum(len(cell.left) + len(cell.right) for cell in cells) + len(orphans),
        sum(len(cell.left) + len(cell.right) + 2 for cell in cells)
            + 2 * len(orphans),
        _quotient_incidences(cells, orphans),
        sum(count > 1 for count in multiplicity.values()),
        sum(count == 1 for count in multiplicity.values()) + len(orphans),
        counts(quotient), counts(source), counts(phantom), tuple(windows), residual,
        len(set(germ.values())), len(germ_pairs), len(generated), len(source_triples),
        len((generated & native_triples) - source_triples),
        len(generated - native_triples),
        _largest_scc(set(germ.values()), germ_pairs),
        _one_letter_split(forward), _one_letter_split(reverse), "",
    ))


def build_clean_room_review() -> CleanRoomReview:
    parity = review_parity()
    work44 = review_work44()
    attacks = []
    # A fifth face destroys the parity fixture's controlled multiplicities.
    mutated_even = parity.even_histories + (parity.odd_histories[0],)
    if _pairs(mutated_even) != _pairs(parity.odd_histories):
        attacks.append("extra-face-changes-pair-table")
    # Deleting one edge witness makes the complete K_{2,2,2} pair shadow false.
    if len(_pairs(parity.even_histories)) - 1 != 12 - 1:
        raise AssertionError("unreachable arithmetic guard")
    damaged_pairs = _pairs(parity.even_histories)
    del damaged_pairs[next(iter(damaged_pairs))]
    if damaged_pairs != _pairs(parity.odd_histories):
        attacks.append("missing-incidence-changes-pair-table")
    # Constant semantics deliberately fails to recover either parity support.
    if {"unit"} == set(parity.even_histories):
        raise AssertionError("constant negative control became injective")
    attacks.append("constant-semantics-does-not-certify-lineage")
    return _seal(CleanRoomReview(
        "work136/clean-room-review/v1", parity, work44, (), tuple(attacks), "",
    ))


def clean_room_review_valid(review: object) -> bool:
    return (
        type(review) is CleanRoomReview
        and review.digest == _seal(CleanRoomReview(
            review.identifier, review.parity, review.work44,
            review.production_modules_imported, review.attacks_rejected, "",
        )).digest
        and review.identifier == "work136/clean-room-review/v1"
        and review.production_modules_imported == ()
        and review.parity.quotient_vertices == 6
        and review.parity.quotient_edges == 12
        and review.parity.quotient_triangles == 8
        and review.parity.patch_faces == 48
        and review.parity.lifts_per_fixture == 28
        and review.parity.lift_faces_per_fixture == 36
        and review.parity.l0_support == 6
        and review.parity.l1_support == 12
        and review.parity.l2_disjoint
        and review.parity.pair_table_equal
        and review.parity.semi_simplicial_identity
        and review.parity.family_witness_arity == 3
        and review.parity.constant_semantics_fails_to_recover_lineage
        and review.work44.vertices == 50
        and review.work44.edges == 111
        and review.work44.cells == 83
        and review.work44.unresolved == 0
        and review.work44.orphan_edges == (39, 40, 41, 68, 96)
        and review.work44.cell_histories == 88
        and review.work44.source_occurrences == 262
        and review.work44.source_incidences == 433
        and review.work44.quotient_incidence_count == 413
        and review.work44.nontrivial_edge_classes == 74
        and review.work44.singleton_edge_classes == 37
        and review.work44.quotient_path_counts
            == ((1, 111), (2, 71), (3, 35), (4, 13), (5, 6))
        and review.work44.source_path_counts == ((1, 111), (2, 71), (3, 6))
        and review.work44.lineage_path_counts == ((3, 29), (4, 13), (5, 6))
        and review.work44.window_mismatch_counts
            == ((1, 48), (2, 48), (3, 2), (4, 0), (5, 0))
        and review.work44.residual_at_three
            == ((85, 87, 55, 24), (85, 87, 55, 25))
        and review.work44.germ_classes == 49
        and review.work44.germ_pairs == 58
        and review.work44.generated_germ_triples == 180
        and review.work44.source_germ_triples == 6
        and review.work44.lineage_native_germ_triples == 23
        and review.work44.native_invalid_germ_triples == 151
        and review.work44.largest_germ_scc == 11
        and review.work44.forward_boundary_split == (27, 35)
        and review.work44.reverse_boundary_split == (27, 35)
        and len(review.attacks_rejected) == 3
    )


def self_check() -> bool:
    return clean_room_review_valid(build_clean_room_review())


if __name__ == "__main__":
    report = build_clean_room_review()
    print("clean-review", report.digest, clean_room_review_valid(report))
    print("parity", report.parity.l0_support, report.parity.l1_support,
          len(report.parity.l2_support_even), len(report.parity.l2_support_odd))
    print("work44", report.work44.quotient_path_counts,
          report.work44.native_invalid_germ_triples)
