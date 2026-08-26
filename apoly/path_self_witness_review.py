"""Independent finite review of the Work-137 path self-witnessing cut.

The review deliberately does not import :mod:`apoly.path_self_witness` or
:mod:`apoly.path_self_witness_work137`.  It consumes only the frozen Work-135
and Work-136 adapter data, then reconstructs every claimed relation with small
finite-set algorithms implemented in this file.

The checks separate four notions which are easy to conflate: contiguous
source-path support, terminal directed-path support, endpoint comparability,
and existence of a common descendant.  Multiplicity is retained separately
from support throughout.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
from itertools import combinations
import json
from typing import Callable, Iterable, TypeVar

from . import joint_display_work136 as work136
from . import operation_fold_work135 as work135


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_REVIEW_DIGEST", "PairAssessment",
    "E4PathReview", "MultiplicityControl", "AddedEdgeControl",
    "CorollaControl", "ParitySpineReview", "Work44PathCensus",
    "PathSelfWitnessReview", "review_e4", "review_work132_corolla",
    "review_parity_spine", "review_work44", "build_path_self_witness_review",
    "build_clean_room_review", "verify_path_self_witness_review",
    "path_self_witness_review_valid", "clean_room_review_valid", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work137-path-self-witness-clean-room-review/v1"
EXPECTED_REVIEW_DIGEST = "b96265dd19e4e12577e22b11a2a8259f8af41614f765faa12245cfa2d06fd0aa"

SOURCE_COLLAR = "collar/source"
TARGET_COLLAR = "collar/target"


T = TypeVar("T")


def _digest(value: object) -> str:
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _seal(row: T) -> T:
    provisional = replace(row, digest="")
    return replace(
        provisional,
        digest=_digest((type(row).__name__, asdict(provisional))),
    )


def _sealed(row: object, expected: type) -> bool:
    return (
        type(row) is expected
        and type(row.digest) is str
        and len(row.digest) == 64
        and all(character in "0123456789abcdef" for character in row.digest)
        and row.digest
        == _digest((expected.__name__, asdict(replace(row, digest=""))))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


@dataclass(frozen=True, slots=True)
class PairAssessment:
    pair: tuple[str, str]
    source_co_display: bool
    left_reaches_right: bool
    right_reaches_left: bool
    terminal_comparable: bool
    common_descendant: bool
    least_common_descendant: str | None
    digest: str


@dataclass(frozen=True, slots=True)
class E4PathReview:
    identifier: str
    source_words: tuple[tuple[str, ...], ...]
    terminal_edges: tuple[tuple[str, str], ...]
    source_path_support: tuple[tuple[str, ...], ...]
    terminal_path_support: tuple[tuple[str, ...], ...]
    ordered_source_pairs: tuple[tuple[str, str], ...]
    positive_reachability_pairs: tuple[tuple[str, str], ...]
    pair_table: tuple[PairAssessment, ...]
    support_exact: bool
    ordered_equivalence: bool
    common_sink_false_positives: tuple[tuple[str, str], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class MultiplicityControl:
    source_record_count: int
    source_support_count: int
    terminal_record_count: int
    terminal_support_count: int
    source_multiplicities: tuple[tuple[tuple[str, ...], int], ...]
    terminal_multiplicities: tuple[tuple[tuple[str, ...], int], ...]
    duplicated_source_words: tuple[tuple[str, ...], ...]
    support_equal: bool
    multiset_equal: bool
    source_support_digest: str
    terminal_support_digest: str
    source_multiset_digest: str
    terminal_multiset_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class AddedEdgeControl:
    added_edge: tuple[str, str]
    original_terminal_support_count: int
    mutated_terminal_support_count: int
    source_support_count: int
    terminal_only_words: tuple[tuple[str, ...], ...]
    new_reachability_pairs: tuple[tuple[str, str], ...]
    support_exact_after_attack: bool
    ordered_equivalence_after_attack: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CorollaControl:
    identifier: str
    occurrence_nodes: tuple[str, str, str]
    class_nodes: tuple[str, str, str]
    root_to_leaf_paths: tuple[tuple[str, str], tuple[str, str]]
    source_path_record_count: int
    source_path_support: tuple[tuple[str, ...], ...]
    terminal_path_support: tuple[tuple[str, ...], ...]
    support_exact: bool
    whole_tree_co_display_pairs: tuple[tuple[str, str], ...]
    terminal_comparable_pairs: tuple[tuple[str, str], ...]
    sibling_pair: tuple[str, str]
    siblings_co_displayed: bool
    siblings_comparable: bool
    path_carrier_equivalence: bool
    whole_tree_equivalence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ParitySpineReview:
    parity: str
    source_complete_paths: tuple[tuple[str, ...], ...]
    source_interval_record_count: int
    source_interval_support: tuple[tuple[str, ...], ...]
    terminal_path_support: tuple[tuple[str, ...], ...]
    terminal_only_paths: tuple[tuple[str, ...], ...]
    terminal_only_by_length: tuple[tuple[int, int], ...]
    missing_complete_paths: tuple[tuple[str, ...], ...]
    internal_pair_support: tuple[tuple[str, str], ...]
    collar_pair_support: tuple[tuple[str, str], ...]
    terminal_pair_support: tuple[tuple[str, str], ...]
    full_path_support_exact: bool
    endpoint_pair_support_equal: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work44PathCensus:
    identifier: str
    source_arms: int
    exact_edge_classes: int
    adjacent_pairs: tuple[tuple[int, int], ...]
    source_co_display_pairs: tuple[tuple[int, int], ...]
    terminal_reachability_pairs: tuple[tuple[int, int], ...]
    terminal_comparability_pairs: tuple[tuple[int, int], ...]
    reach_only_pairs: tuple[tuple[int, int], ...]
    source_only_pairs: tuple[tuple[int, int], ...]
    source_path_support_count: int
    terminal_path_support_count: int
    terminal_only_path_count: int
    native_overlap_cells: int
    adjacent_pair_count: int
    source_co_display_pair_count: int
    terminal_reachability_pair_count: int
    terminal_comparability_pair_count: int
    reach_only_pair_count: int
    acyclic: bool
    source_implies_reach: bool
    exact_path_support: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PathSelfWitnessReview:
    identifier: str
    implementation_boundary: str
    source_reports: tuple[tuple[str, str, str], ...]
    forbidden_modules_imported: tuple[str, ...]
    e4: E4PathReview
    multiplicity: MultiplicityControl
    added_edge: AddedEdgeControl
    corolla: CorollaControl
    parity_even: ParitySpineReview
    parity_odd: ParitySpineReview
    parity_complementary: bool
    parity_terminal_paths_equal: bool
    parity_pair_shadow_equal: bool
    work44: Work44PathCensus
    attacks_rejected: tuple[str, ...]
    all_attacks_rejected: bool
    retained_nonclaims: tuple[str, ...]
    digest: str


def _word_sort_key(word: tuple[object, ...]) -> tuple[int, tuple[str, ...]]:
    return len(word), tuple(map(str, word))


def _sorted_words(words: Iterable[tuple[T, ...]]) -> tuple[tuple[T, ...], ...]:
    return tuple(sorted(set(words), key=_word_sort_key))


def _interval_counter(words: Iterable[tuple[T, ...]]) -> Counter[tuple[T, ...]]:
    result: Counter[tuple[T, ...]] = Counter()
    for word in words:
        for start in range(len(word)):
            for stop in range(start + 1, len(word) + 1):
                result[word[start:stop]] += 1
    return result


def _all_simple_paths(
    vertices: Iterable[T], edges: Iterable[tuple[T, T]],
) -> tuple[tuple[T, ...], ...]:
    ordered_vertices = tuple(sorted(set(vertices), key=str))
    adjacency: dict[T, tuple[T, ...]] = {
        vertex: tuple(sorted(
            {target for source, target in edges if source == vertex}, key=str,
        ))
        for vertex in ordered_vertices
    }
    result: set[tuple[T, ...]] = set()
    for vertex in ordered_vertices:
        stack = [(vertex,)]
        while stack:
            path = stack.pop()
            if path in result:
                continue
            result.add(path)
            stack.extend(
                path + (target,)
                for target in reversed(adjacency[path[-1]])
                if target not in path
            )
    return _sorted_words(result)


def _ordered_pairs(words: Iterable[tuple[T, ...]]) -> set[tuple[T, T]]:
    return {
        (word[left], word[right])
        for word in words
        for left in range(len(word))
        for right in range(left + 1, len(word))
        if word[left] != word[right]
    }


def _reachability(
    vertices: Iterable[T], edges: Iterable[tuple[T, T]],
) -> set[tuple[T, T]]:
    return {
        (path[0], path[-1])
        for path in _all_simple_paths(vertices, edges)
        if len(path) > 1
    }


def _class_map(fold: object) -> dict[tuple[str, str], str]:
    return {
        (occurrence.history_id, occurrence.local_id): class_id
        for occurrence, class_id in fold.quotient.occurrence_classes
    }


def _local_internal_edges(history: object) -> tuple[tuple[str, str], ...]:
    result = set()
    for incidence in history.incidences:
        ends = tuple(sorted(incidence.ends, key=lambda end: end.ordinal))
        if len(ends) != 2:
            raise ValueError("review handles binary incidences only")
        source, target = ends
        if source.port.is_interface or target.port.is_interface:
            continue
        result.add((source.port.owner_id, target.port.owner_id))
    return tuple(sorted(result))


def _linear_source_words(fold: object) -> tuple[tuple[str, ...], ...]:
    classes = _class_map(fold)
    words = []
    for history in fold.histories:
        local_ids = {row.ref.local_id for row in history.occurrences}
        edges = set(_local_internal_edges(history))
        incoming = Counter(target for _source, target in edges)
        outgoing: dict[str, list[str]] = defaultdict(list)
        for source, target in edges:
            outgoing[source].append(target)
        starts = sorted(local_ids - set(incoming))
        if (
            len(starts) != 1 or len(edges) != len(local_ids) - 1
            or any(count > 1 for count in incoming.values())
            or any(len(targets) > 1 for targets in outgoing.values())
        ):
            raise ValueError("named E4 source carrier is no longer a linear path")
        local_word = [starts[0]]
        while local_word[-1] in outgoing:
            local_word.append(outgoing[local_word[-1]][0])
        if set(local_word) != local_ids:
            raise ValueError("named E4 path did not traverse every occurrence")
        words.append(tuple(classes[(history.identifier, local_id)] for local_id in local_word))
    return tuple(sorted(words, key=lambda word: (len(word), word)))


def _e4_parts(fold: object) -> tuple[
    E4PathReview, MultiplicityControl, AddedEdgeControl,
]:
    source_words = _linear_source_words(fold)
    vertices = {item for word in source_words for item in word}
    edges = {(left, right) for word in source_words for left, right in zip(word, word[1:])}
    source_counter = _interval_counter(source_words)
    source_support = _sorted_words(source_counter)
    terminal_support = _all_simple_paths(vertices, edges)
    reach = _reachability(vertices, edges)
    co_before = _ordered_pairs(source_words)

    pair_table = []
    common_sink_false_positives = []
    descendants = {
        vertex: {vertex} | {target for source, target in reach if source == vertex}
        for vertex in vertices
    }
    for left, right in combinations(sorted(vertices), 2):
        common = tuple(sorted(descendants[left] & descendants[right]))
        source_co_display = (left, right) in co_before or (right, left) in co_before
        terminal_comparable = (left, right) in reach or (right, left) in reach
        row = _seal(PairAssessment(
            (left, right), source_co_display, (left, right) in reach,
            (right, left) in reach, terminal_comparable, bool(common),
            common[0] if common else None, "",
        ))
        pair_table.append(row)
        if row.common_descendant and not row.source_co_display:
            common_sink_false_positives.append(row.pair)
    e4 = _seal(E4PathReview(
        "review/work137-E4-positive", source_words, tuple(sorted(edges)),
        source_support, terminal_support, tuple(sorted(co_before)),
        tuple(sorted(reach)), tuple(pair_table),
        set(source_support) == set(terminal_support), co_before == reach,
        tuple(common_sink_false_positives), "",
    ))

    terminal_counter = Counter({word: 1 for word in terminal_support})
    source_multiplicities = tuple(sorted(
        source_counter.items(), key=lambda row: _word_sort_key(row[0]),
    ))
    terminal_multiplicities = tuple(sorted(
        terminal_counter.items(), key=lambda row: _word_sort_key(row[0]),
    ))
    duplicated = _sorted_words(word for word, count in source_counter.items() if count > 1)
    multiplicity = _seal(MultiplicityControl(
        sum(source_counter.values()), len(source_counter),
        sum(terminal_counter.values()), len(terminal_counter),
        source_multiplicities, terminal_multiplicities, duplicated,
        set(source_counter) == set(terminal_counter),
        source_counter == terminal_counter,
        _digest(("path-support/v1", source_support)),
        _digest(("path-support/v1", terminal_support)),
        _digest(("path-multiset/v1", source_multiplicities)),
        _digest(("path-multiset/v1", terminal_multiplicities)), "",
    ))

    short_word, long_word = source_words
    if (len(short_word), len(long_word)) != (2, 3):
        raise ValueError("E4 control lost its 2/3 path lengths")
    # Joining the short branch directly to the middle of the long branch adds
    # exactly two quotient words: the new edge and its extension to the shared
    # terminal class.  Neither has a source-interval lift.
    added_edge = (short_word[0], long_word[1])
    mutated_edges = edges | {added_edge}
    mutated_support = _all_simple_paths(vertices, mutated_edges)
    terminal_only = _sorted_words(set(mutated_support) - set(source_support))
    mutated_reach = _reachability(vertices, mutated_edges)
    added = _seal(AddedEdgeControl(
        added_edge, len(terminal_support), len(mutated_support), len(source_support),
        terminal_only, tuple(sorted(mutated_reach - reach)),
        set(mutated_support) == set(source_support),
        mutated_reach == co_before, "",
    ))
    return e4, multiplicity, added


def review_e4() -> tuple[E4PathReview, MultiplicityControl, AddedEdgeControl]:
    report = work135.build_work135_operation_fold_report()
    return _e4_parts(report.etp_fixture.certificate.fold)


def review_work132_corolla() -> CorollaControl:
    report = work135.build_work135_operation_fold_report()
    fold = report.scalar_fixture.certificate.fold
    history = fold.histories[0]
    classes = _class_map(fold)
    incoming: dict[str, set[str]] = defaultdict(set)
    for source, target in _local_internal_edges(history):
        incoming[target].add(source)
    candidates = []
    for root, leaves in incoming.items():
        if len(leaves) != 2:
            continue
        ordered_leaves = tuple(sorted(leaves))
        class_nodes = tuple(
            classes[(history.identifier, local_id)]
            for local_id in (*ordered_leaves, root)
        )
        if len(set(class_nodes)) == 3:
            candidates.append((root, ordered_leaves, class_nodes))
    if not candidates:
        raise ValueError("Work132 source lost its three-class corolla")
    root, leaves, class_nodes = sorted(candidates)[0]
    leaf_classes = class_nodes[:2]
    root_class = class_nodes[2]
    root_to_leaf_paths = tuple((leaf, root_class) for leaf in leaf_classes)
    source_counter = _interval_counter(root_to_leaf_paths)
    source_support = _sorted_words(source_counter)
    terminal_support = _all_simple_paths(
        class_nodes, {(leaf, root_class) for leaf in leaf_classes},
    )
    whole_tree_pairs = tuple(sorted(
        tuple(sorted(pair)) for pair in combinations(class_nodes, 2)
    ))
    terminal_comparable = tuple(sorted(
        tuple(sorted(pair))
        for pair in _reachability(
            class_nodes, {(leaf, root_class) for leaf in leaf_classes},
        )
    ))
    sibling_pair = tuple(sorted(leaf_classes))
    occurrence_nodes = tuple(
        f"{history.identifier}::{local_id}" for local_id in (*leaves, root)
    )
    return _seal(CorollaControl(
        "review/work137-work132-three-node-corolla", occurrence_nodes,
        class_nodes, root_to_leaf_paths, sum(source_counter.values()),
        source_support, terminal_support,
        set(source_support) == set(terminal_support), whole_tree_pairs,
        terminal_comparable, sibling_pair, sibling_pair in whole_tree_pairs,
        sibling_pair in terminal_comparable,
        _ordered_pairs(root_to_leaf_paths)
        == _reachability(class_nodes, {(leaf, root_class) for leaf in leaf_classes}),
        set(whole_tree_pairs) == set(terminal_comparable), "",
    ))


def review_parity_spine(parity: str) -> ParitySpineReview:
    fixture = work136.build_parity_fixture(parity)
    classes = _class_map(fixture.fold)
    complete = tuple(sorted(
        (
            SOURCE_COLLAR,
            classes[(history.identifier, "A")],
            classes[(history.identifier, "B")],
            classes[(history.identifier, "C")],
            TARGET_COLLAR,
        )
        for history in fixture.fold.histories
    ))
    source_counter = _interval_counter(complete)
    source_support = _sorted_words(source_counter)
    vertices = {item for word in complete for item in word}
    edges = {(left, right) for word in complete for left, right in zip(word, word[1:])}
    terminal_support = _all_simple_paths(vertices, edges)
    terminal_only = _sorted_words(set(terminal_support) - set(source_support))
    missing_complete = tuple(word for word in terminal_only if len(word) == 5)
    terminal_only_by_length = tuple(sorted(Counter(map(len, terminal_only)).items()))
    source_pairs = _ordered_pairs(complete)
    terminal_pairs = _reachability(vertices, edges)
    internal = tuple(sorted(
        pair for pair in source_pairs
        if pair[0] not in (SOURCE_COLLAR, TARGET_COLLAR)
        and pair[1] not in (SOURCE_COLLAR, TARGET_COLLAR)
    ))
    return _seal(ParitySpineReview(
        parity, complete, sum(source_counter.values()), source_support,
        terminal_support, terminal_only, terminal_only_by_length,
        missing_complete, internal, tuple(sorted(source_pairs)),
        tuple(sorted(terminal_pairs)),
        set(source_support) == set(terminal_support),
        source_pairs == terminal_pairs, "",
    ))


def review_work44() -> Work44PathCensus:
    adapter = work136.build_work44_adapter()
    arms = tuple(
        arm
        for cell in adapter.native_cells
        for arm in (cell.left_edge_ids, cell.right_edge_ids)
    )
    adjacent = {
        (left, right)
        for arm in arms
        for left, right in zip(arm, arm[1:])
    }
    source_co_display = _ordered_pairs(arms)
    vertices = set(range(adapter.exact_edge_classes))
    reach = _reachability(vertices, adjacent)
    comparable = {
        tuple(sorted((left, right))) for left, right in reach if left != right
    }
    source_paths = set(_interval_counter(arms)) | {
        (edge_id,) for edge_id in adapter.orphan_edge_ids
    }
    terminal_paths = set(_all_simple_paths(vertices, adjacent))
    reach_only = reach - source_co_display
    source_only = source_co_display - reach
    reverse_pairs = {(right, left) for left, right in reach}
    return _seal(Work44PathCensus(
        "review/work137-work44-exact-edge-arms", len(arms),
        adapter.exact_edge_classes, tuple(sorted(adjacent)),
        tuple(sorted(source_co_display)), tuple(sorted(reach)),
        tuple(sorted(comparable)), tuple(sorted(reach_only)),
        tuple(sorted(source_only)), len(source_paths), len(terminal_paths),
        len(terminal_paths - source_paths),
        sum(cell.kind == "overlap" for cell in adapter.native_cells),
        len(adjacent), len(source_co_display), len(reach), len(comparable),
        len(reach_only), not bool(reach & reverse_pairs),
        source_co_display <= reach, source_paths == terminal_paths, "",
    ))


def _attack_results(
    e4: E4PathReview, multiplicity: MultiplicityControl,
    added: AddedEdgeControl, corolla: CorollaControl,
    even: ParitySpineReview, odd: ParitySpineReview,
    work44: Work44PathCensus,
) -> tuple[tuple[str, bool], ...]:
    return (
        (
            "common-descendant-substituted-for-directed-comparability",
            len(e4.common_sink_false_positives) == 2,
        ),
        (
            "duplicate-source-record-substituted-for-new-path-support",
            multiplicity.support_equal and not multiplicity.multiset_equal,
        ),
        (
            "added-terminal-edge-hidden-from-path-set-exactness",
            len(added.terminal_only_words) == 2
            and not added.support_exact_after_attack
            and not added.ordered_equivalence_after_attack,
        ),
        (
            "branching-siblings-substituted-for-path-comparability",
            corolla.siblings_co_displayed and not corolla.siblings_comparable
            and corolla.path_carrier_equivalence and not corolla.whole_tree_equivalence,
        ),
        (
            "pair-shadow-substituted-for-parity-spine-lifts",
            all(
                row.endpoint_pair_support_equal
                and not row.full_path_support_exact
                and len(row.terminal_only_paths) == 16
                and len(row.missing_complete_paths) == 4
                for row in (even, odd)
            ),
        ),
        (
            "terminal-transitive-closure-substituted-for-work44-source-display",
            work44.source_implies_reach
            and work44.reach_only_pair_count == 47
            and not work44.exact_path_support,
        ),
    )


@lru_cache(maxsize=1)
def _assemble() -> PathSelfWitnessReview:
    report135 = work135.build_work135_operation_fold_report()
    e4, multiplicity, added = _e4_parts(report135.etp_fixture.certificate.fold)
    corolla = review_work132_corolla()
    even = review_parity_spine("even")
    odd = review_parity_spine("odd")
    work44_census = review_work44()
    attacks = _attack_results(
        e4, multiplicity, added, corolla, even, odd, work44_census,
    )
    parity_complementary = (
        set(even.source_complete_paths) == set(odd.missing_complete_paths)
        and set(odd.source_complete_paths) == set(even.missing_complete_paths)
    )
    parity_terminal_paths_equal = (
        even.terminal_path_support == odd.terminal_path_support
    )
    parity_pair_shadow_equal = (
        even.internal_pair_support == odd.internal_pair_support
        and even.collar_pair_support == odd.collar_pair_support
        and even.terminal_pair_support == odd.terminal_pair_support
    )
    return _seal(PathSelfWitnessReview(
        REVIEW_IDENTIFIER,
        "elementary finite intervals, simple-path enumeration, endpoint closure, "
        "and set comparison",
        (
            ("operation_fold_work135", report135.identifier, report135.digest),
            (
                "joint_display_work136", work136.WORK136_IDENTIFIER,
                work136.EXPECTED_REPORT_DIGEST,
            ),
        ),
        (), e4, multiplicity, added, corolla, even, odd,
        parity_complementary, parity_terminal_paths_equal,
        parity_pair_shadow_equal, work44_census,
        tuple(label for label, _passed in attacks),
        all(passed for _label, passed in attacks),
        (
            "reachability reconstructs boolean endpoint support, not witness multiplicity",
            "common descendants do not replace directed comparability",
            "whole-tree sibling display is outside the named linear-path theorem",
            "pair-shadow equality does not imply full path-set exactness",
            "no Work44 native-cell, semantic, topological, or global-arity theorem",
        ), "",
    ))


def build_path_self_witness_review() -> PathSelfWitnessReview:
    result = _assemble()
    if not verify_path_self_witness_review(result, enforce_release_digest=False):
        raise AssertionError("invalid clean-room Work137 review")
    return result


def build_clean_room_review() -> PathSelfWitnessReview:
    return build_path_self_witness_review()


def verify_path_self_witness_review(
    review: object, *, enforce_release_digest: bool = True,
) -> bool:
    def check() -> bool:
        if not (
            _sealed(review, PathSelfWitnessReview)
            and review == _assemble()
            and review.identifier == REVIEW_IDENTIFIER
            and review.forbidden_modules_imported == ()
            and tuple(row[0] for row in review.source_reports)
                == ("operation_fold_work135", "joint_display_work136")
            and _sealed(review.e4, E4PathReview)
            and all(_sealed(row, PairAssessment) for row in review.e4.pair_table)
            and _sealed(review.multiplicity, MultiplicityControl)
            and _sealed(review.added_edge, AddedEdgeControl)
            and _sealed(review.corolla, CorollaControl)
            and _sealed(review.parity_even, ParitySpineReview)
            and _sealed(review.parity_odd, ParitySpineReview)
            and _sealed(review.work44, Work44PathCensus)
        ):
            return False
        if not (
            review.e4.support_exact and review.e4.ordered_equivalence
            and len(review.e4.source_words) == 2
            and tuple(map(len, review.e4.source_words)) == (2, 3)
            and len(review.e4.source_path_support) == 8
            and len(review.e4.terminal_path_support) == 8
            and len(review.e4.ordered_source_pairs) == 4
            and len(review.e4.positive_reachability_pairs) == 4
            and len(review.e4.pair_table) == 6
            and len(review.e4.common_sink_false_positives) == 2
            and review.multiplicity.source_record_count == 9
            and review.multiplicity.source_support_count == 8
            and review.multiplicity.terminal_record_count == 8
            and review.multiplicity.terminal_support_count == 8
            and review.multiplicity.support_equal
            and not review.multiplicity.multiset_equal
            and review.multiplicity.duplicated_source_words
                == (("etp/common-final",),)
            and review.added_edge.original_terminal_support_count == 8
            and review.added_edge.mutated_terminal_support_count == 10
            and len(review.added_edge.terminal_only_words) == 2
            and len(review.added_edge.new_reachability_pairs) == 1
            and not review.added_edge.support_exact_after_attack
            and not review.added_edge.ordered_equivalence_after_attack
        ):
            return False
        if not (
            review.corolla.support_exact
            and review.corolla.source_path_record_count == 6
            and len(review.corolla.source_path_support) == 5
            and len(review.corolla.terminal_path_support) == 5
            and len(review.corolla.whole_tree_co_display_pairs) == 3
            and len(review.corolla.terminal_comparable_pairs) == 2
            and review.corolla.siblings_co_displayed
            and not review.corolla.siblings_comparable
            and review.corolla.path_carrier_equivalence
            and not review.corolla.whole_tree_equivalence
        ):
            return False
        for row in (review.parity_even, review.parity_odd):
            if not (
                row.source_interval_record_count == 60
                and len(row.source_interval_support) == 44
                and len(row.terminal_path_support) == 60
                and len(row.terminal_only_paths) == 16
                and row.terminal_only_by_length == ((3, 4), (4, 8), (5, 4))
                and len(row.missing_complete_paths) == 4
                and len(row.internal_pair_support) == 12
                and len(row.collar_pair_support) == 25
                and len(row.terminal_pair_support) == 25
                and not row.full_path_support_exact
                and row.endpoint_pair_support_equal
            ):
                return False
        if not (
            review.parity_complementary
            and review.parity_terminal_paths_equal
            and review.parity_pair_shadow_equal
            and review.work44.source_arms == 166
            and review.work44.exact_edge_classes == 111
            and review.work44.adjacent_pair_count == 71
            and review.work44.source_co_display_pair_count == 77
            and review.work44.terminal_reachability_pair_count == 124
            and review.work44.terminal_comparability_pair_count == 124
            and review.work44.reach_only_pair_count == 47
            and review.work44.source_path_support_count == 188
            and review.work44.terminal_path_support_count == 236
            and review.work44.terminal_only_path_count == 48
            and review.work44.native_overlap_cells == 77
            and review.work44.acyclic and review.work44.source_implies_reach
            and not review.work44.source_only_pairs
            and not review.work44.exact_path_support
            and len(review.attacks_rejected) == 6
            and review.all_attacks_rejected
            and len(set(review.attacks_rejected)) == len(review.attacks_rejected)
            and len(review.retained_nonclaims) == 5
        ):
            return False
        return not enforce_release_digest or (
            bool(EXPECTED_REVIEW_DIGEST)
            and review.digest == EXPECTED_REVIEW_DIGEST
            and review.source_reports[0][2] == work135.EXPECTED_REPORT_DIGEST
            and review.source_reports[1][2] == work136.EXPECTED_REPORT_DIGEST
        )
    return _fails_closed(check)


def path_self_witness_review_valid(review: object) -> bool:
    return verify_path_self_witness_review(review)


def clean_room_review_valid(review: object) -> bool:
    return verify_path_self_witness_review(review)


def self_check() -> bool:
    return verify_path_self_witness_review(
        build_path_self_witness_review(),
        enforce_release_digest=bool(EXPECTED_REVIEW_DIGEST),
    )


if __name__ == "__main__":
    report = build_path_self_witness_review()
    print("work137-clean-review", report.digest, self_check())
    print(
        "E4", len(report.e4.source_path_support),
        len(report.e4.terminal_path_support),
        "parity", len(report.parity_even.source_interval_support),
        len(report.parity_even.terminal_path_support),
    )
    print(
        "work44", report.work44.adjacent_pair_count,
        report.work44.source_co_display_pair_count,
        report.work44.terminal_comparability_pair_count,
        report.work44.reach_only_pair_count,
    )
