"""Experiment 78 -- bounded ball-preserving geometric-kernel classification.

This Work-63 driver consumes exactly the independently frozen Work-62 census,
enumerates every declared move occurrence and every original-bound exit,
classifies all equal-Phi pairs in the reversible occurrence relation, and then
exhausts the separately preregistered six-vertex/six-tetrahedron closure.

The occurrence relation retains decoration erased by a collapse.  Literal
forward reachability is reported separately; neither finite graph is promoted
to an unrestricted geometric-completeness theorem.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import replace
import itertools
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import apoly.ball_kernel as BK  # noqa: E402
from apoly.ball_census import (  # noqa: E402
    FROZEN_WORK62_DIGEST,
    enumerate_ball_census,
)
from apoly.completeness import canonical_key  # noqa: E402
from apoly.geometric_lifts import (  # noqa: E402
    BOUNDARY_VERTICES,
    enumerate_gadget_universe,
    selected_graver_chain,
)


PASSED = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(condition: bool, label: str, detail=None) -> None:
    global PASSED
    if not condition:
        raise AssertionError(label if detail is None else f"{label}: {detail!r}")
    PASSED += 1
    suffix = "" if detail is None else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}")


def check_raises(exception, function, *args, **kwargs) -> None:
    try:
        function(*args, **kwargs)
    except exception:
        return
    except Exception as exc:  # pragma: no cover - fail-fast diagnostic
        raise AssertionError(
            f"expected {exception.__name__}, received {type(exc).__name__}"
        ) from exc
    raise AssertionError(f"expected {exception.__name__}")


def independent_component_data(census, graph, allowed=None):
    """Independent union-find recount of exact occurrence components."""

    parent = list(range(len(census.records)))

    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    def union(left, right):
        left = find(left)
        right = find(right)
        if left != right:
            parent[max(left, right)] = min(left, right)

    for move in graph.moves:
        if move.edgewise_exact and (allowed is None or move.kind in allowed):
            union(move.source, move.target)

    record_index = {record.canonical_key: i for i, record in enumerate(census.records)}
    reports = []
    reachable_pairs = 0
    for phi_key, records in census.phi_fibers().items():
        members = tuple(sorted(record_index[record.canonical_key] for record in records))
        groups = defaultdict(list)
        for member in members:
            groups[find(member)].append(member)
        components = tuple(sorted(tuple(sorted(group)) for group in groups.values()))
        reports.append((phi_key, members, components))
        reachable_pairs += sum(len(group) * (len(group) - 1) // 2
                               for group in components)
    return tuple(sorted(reports)), reachable_pairs


def relabelled_key(ball, permutation):
    mapping = dict(zip(sorted(ball.labels), permutation))
    labels = {mapping[vertex]: label for vertex, label in ball.labels.items()}
    tetrahedra = [
        frozenset(mapping[vertex] for vertex in tetrahedron)
        for tetrahedron in ball.tets
    ]
    return canonical_key(type(ball)(labels=labels, tets=tetrahedra, name="renamed"))


print("Experiment 78 -- bounded ball-preserving geometric kernel")

section("A. Frozen inputs and preregistered expanded cut")

check(
    BK.BOUNDS.census_digest == FROZEN_WORK62_DIGEST
    and (BK.BOUNDS.original_max_vertices,
         BK.BOUNDS.original_max_tetrahedra,
         BK.BOUNDS.original_max_coefficient_l1) == (5, 4, 6),
    "A1 the exact frozen Work-62 payload and all original bounds are inputs",
)
check(
    (BK.BOUNDS.expanded_max_vertices,
     BK.BOUNDS.expanded_max_tetrahedra,
     BK.BOUNDS.expanded_state_ceiling) == (6, 6, 20_000),
    "A2 the expanded closure box and fail-closed state ceiling are literal data",
)
check(
    BK.DECLARED_MOVE_KINDS
    == ("1-4", "4-1", "2-3", "3-2", "b1-3", "b3-1")
    and dict(BK.MOVE_FAMILIES) == {
        "interior-stellar": frozenset(("1-4", "4-1")),
        "interior-bistellar": frozenset(("2-3", "3-2")),
        "boundary-stellar": frozenset(("b1-3", "b3-1")),
    },
    "A3 all six directions and three inverse-closed removal families are frozen",
)
check(
    BK.FROZEN_WORK63_EXPANDED_DIGEST
    == "0183bd5c2cede29a8dd85faf83cbb3023355156bb9103fc3f96b84f8dcf93473",
    "A4 the first expanded enumeration has one frozen digest",
)
check(
    check_raises(ValueError, BK.KernelBounds, "g" * 64) is None
    and check_raises(ValueError, BK.KernelBounds,
                     FROZEN_WORK62_DIGEST, True) is None
    and check_raises(ValueError, BK.KernelBounds,
                     FROZEN_WORK62_DIGEST, 5, 4, 6, 6, 6, 20_000,
                     BK.DECLARED_MOVE_KINDS[:-1]) is None,
    "A5 malformed digests, Boolean bounds, and missing generators fail closed",
)

section("B. Complete induced graph and explicit exits")

census = enumerate_ball_census(freeze_for_work63=True)
check(
    census.is_frozen_work62_universe() and len(census.records) == 1_470,
    "B1 Work 63 consumes the independently verified frozen census",
)
induced = BK.build_induced_kernel_graph(census)
check(
    induced.census_digest == census.canonical_digest
    and len(induced.moves) == 3_920
    and len(induced.exits) == 42_525,
    "B2 every in-bound occurrence and every original-bound exit replays",
)
check(
    BK.induced_digest(induced) == BK.FROZEN_WORK63_INDUCED_DIGEST
    == "dc9746882faa1d3aeed7b07cf1a29d83fe3e13a040a0a7a27c069513ed82d019",
    "B3 the complete induced occurrence/exit payload has one external digest",
)
move_counts = Counter(move.kind for move in induced.moves)
check(
    move_counts == {
        "1-4": 70,
        "4-1": 350,
        "2-3": 525,
        "3-2": 525,
        "b1-3": 1_400,
        "b3-1": 1_050,
    },
    "B4 all six directed occurrence counts are exact",
    dict(move_counts),
)
exact_counts = Counter(move.kind for move in induced.moves if move.edgewise_exact)
check(
    exact_counts == {
        "1-4": 70,
        "4-1": 350,
        "2-3": 525,
        "3-2": 525,
        "b1-3": 312,
        "b3-1": 234,
    }
    and sum(exact_counts.values()) == 2_016,
    "B5 exactly 2,016 occurrences preserve Phi edgewise",
    dict(exact_counts),
)
exit_kind_counts = Counter(exit_.kind for exit_ in induced.exits)
exit_reason_counts = Counter(
    reason for exit_ in induced.exits for reason in exit_.reasons
)
check(
    exit_kind_counts == {"1-4": 4_025, "b1-3": 38_500}
    and exit_reason_counts == {
        "vertex_bound": 42_525,
        "tetrahedron_bound": 26_775,
        "coefficient_bound": 4_344,
    },
    "B6 all exits retain their move sites and every simultaneously crossed bound",
)
check(
    all(exit_.target_local_valid for exit_ in induced.exits)
    and all(exit_.verifies(census) for exit_ in induced.exits[::997]),
    "B7 spread-sampled exits independently replay to locally valid carriers",
)
check(
    all(move.edgewise_exact for move in induced.moves
        if move.kind in {"1-4", "4-1", "2-3", "3-2"})
    and sum(not move.edgewise_exact for move in induced.moves) == 1_904,
    "B8 only the 1,904 boundary-stellar occurrences carry semantic debt",
)

section("C. Every induced equal-Phi pair")

reports = BK.classify_induced_fibers(census, induced)
reverse_reports = BK.classify_induced_fibers(
    census, induced, reverse_seeds=True
)
check(
    reports == reverse_reports
    and len(reports) == 298
    and sum(len(report.components) for report in reports) == 436,
    "C1 all 298 fibers and 436 components are seed-order independent",
)
check(
    sum(len(report.components) > 1 for report in reports) == 44
    and max(len(report.components) for report in reports) == 50,
    "C2 exactly 44 fibers fragment, with at most 50 induced components",
)
oracle_reports, oracle_reachable = independent_component_data(census, induced)
check(
    tuple((report.phi_key, report.members, report.components) for report in reports)
    == oracle_reports,
    "C3 an independent union-find obtains the identical component partition",
)
pair_result = BK.classify_induced_pairs(census, induced)
check(
    pair_result.exhaustive
    and (pair_result.equal_phi_pairs,
         pair_result.reachable_pairs,
         pair_result.obstruction_pairs) == (70_847, 35_815, 35_032)
    and pair_result.reachable_pairs == oracle_reachable,
    "C4 all 70,847 unordered equal-Phi pairs receive a path or obstruction",
)
check(
    pair_result.distance_histogram == (
        (1, 1_070), (2, 2_540), (3, 3_399), (4, 8_180),
        (5, 8_728), (6, 7_101), (7, 3_958), (8, 839),
    )
    and pair_result.max_shortest_distance == 8,
    "C5 every positive pair has an exact shortest-path distance at most eight",
)
check(
    pair_result.max_path_vertices == 5
    and pair_result.max_path_tetrahedra == 4
    and pair_result.longest_witness is not None
    and pair_result.longest_witness.verifies(census, induced),
    "C6 the extremal induced shortest path replays within the original box",
)
check(
    pair_result.obstruction_witness is not None
    and pair_result.obstruction_witness.verifies(census, induced),
    "C7 a concrete equal-Phi pair lies in distinct exhaustive induced components",
)
check(
    check_raises(ValueError, BK.shortest_induced_path,
                 induced, True, 0) is None
    and check_raises(ValueError, BK.shortest_induced_path,
                     induced, 0, len(census.records)) is None
    and check_raises(ValueError, BK.shortest_induced_path,
                     induced, 0, 1,
                     allowed_kinds=frozenset(("invented",))) is None,
    "C8 Boolean/out-of-range endpoints and unknown move kinds are rejected",
)

section("D. Directed generators versus retained-data occurrence inverses")

direction = BK.directionality_audit(census, induced)
check(
    (direction.exact_occurrences,
     direction.distinct_ordered_edges,
     direction.missing_declared_reverse_edges) == (2_016, 1_860, 280),
    "D1 forward exact occurrences expose 280 absent declared reverse edges",
)
check(
    direction.missing_reverse_by_kind == (("4-1", 280),)
    and direction.inverse_certificates_verified == 2_016,
    "D2 only 4-to-1 erases inert decoration and every retained inverse replays",
)
check(
    (direction.directed_reachable_ordered_pairs,
     direction.directed_mutual_unordered_pairs,
     direction.directed_one_way_unordered_pairs,
     direction.directed_incomparable_reversible_pairs,
     direction.reversible_reachable_unordered_pairs,
     direction.retained_inverse_ordered_pair_gain)
    == (54_510, 20_795, 12_920, 2_100, 35_815, 17_120),
    "D3 directed reachability is index-invariant ordered/mutual/one-way data",
)
missing_reverse = [
    move for move in induced.moves
    if move.edgewise_exact
    and not any(
        reverse.source == move.target and reverse.target == move.source
        for reverse in induced.moves
        if reverse.edgewise_exact
    )
]
check(
    len(missing_reverse) == 280
    and all(move.kind == "4-1" and move.inverse_verifies(census)
            for move in missing_reverse),
    "D4 a direct recount confirms the 280 retained-label inverse certificates",
)

section("E. Generator-removal controls")

removals = BK.generator_removal_classifications(census, induced)
check(
    tuple((item.removed_family, item.total_components,
           item.fragmented_fibers) for item in removals)
    == (
        ("interior-stellar", 786, 79),
        ("interior-bistellar", 961, 273),
        ("boundary-stellar", 595, 54),
    ),
    "E1 removing each inverse-closed family gives three exact component counts",
)
check(
    tuple(item.obstruction_pairs for item in removals)
    == (53_107, 54_397, 69_272),
    "E2 each generator removal increases the explicit pair obstruction panel",
    tuple(
        (item.removed_family, item.reachable_pairs,
         item.obstruction_pairs, item.max_shortest_distance)
        for item in removals
    ),
)
check(
    all(item.longest_witness is not None
        and item.longest_witness.verifies(census, induced)
        and item.obstruction_witness is not None
        and item.obstruction_witness.verifies(census, induced)
        for item in removals),
    "E3 every removal family has replaying shortest-path and obstruction witnesses",
)

section("F. Exhausted preregistered expanded closure")

expanded = BK.build_expanded_kernel_graph(census)
check(
    expanded.exhausted
    and len(expanded.state_keys) == 15_849
    and len(expanded.moves) == 48_907
    and expanded.canonical_digest == BK.FROZEN_WORK63_EXPANDED_DIGEST,
    "F1 exact-Phi closure exhausts below its ceiling with the frozen digest",
)
check(
    expanded.exit_counts == BK.ExpandedExitCounts(604_623, 6_965, 35_128),
    "F2 vertex, tetrahedron, and semantic exits are counted separately",
    expanded.exit_counts,
)
check(
    all(BK._ball_from_key(key).num_verts() <= 6
        and BK._ball_from_key(key).num_tets() <= 6
        for key in expanded.state_keys),
    "F3 all 15,849 expanded states satisfy both preregistered size bounds",
)
expanded_reports = BK.classify_expanded_fibers(census, expanded)
check(
    expanded_reports == reports,
    "F4 expansion preserves the exact 436-component partition on original records",
)
expanded_pairs = BK.classify_expanded_pairs(census, induced, expanded)
check(
    expanded_pairs.exhaustive
    and (expanded_pairs.equal_phi_pairs,
         expanded_pairs.reachable_pairs,
         expanded_pairs.obstruction_pairs) == (70_847, 35_815, 35_032)
    and expanded_pairs.newly_connected_pairs == 0
    and expanded_pairs.induced_component_pairs_merged == 0,
    "F5 every expanded pair is classified and no induced components merge",
)
check(
    expanded_pairs.strict_distance_improvements == 525
    and expanded_pairs.chosen_paths_leaving_original == 20_052,
    "F6 expansion shortens 525 pairs and chosen shortest paths leave 20,052 times",
)
check(
    expanded_pairs.distance_histogram == (
        (1, 1_070), (2, 2_790), (3, 3_399), (4, 8_205),
        (5, 8_728), (6, 6_826), (7, 3_958), (8, 839),
    )
    and expanded_pairs.max_shortest_distance == 8,
    "F7 every positive expanded shortest distance is exact and at most eight",
)
check(
    expanded_pairs.max_path_vertices == 6
    and expanded_pairs.max_path_tetrahedra == 6
    and expanded_pairs.longest_witness is not None
    and expanded_pairs.longest_witness.verifies(census, expanded),
    "F8 expanded shortest witnesses attain both declared intermediate bounds",
)
check(
    expanded_pairs.improvement_witness is not None
    and expanded_pairs.improvement_witness.verifies(census, expanded)
    and expanded_pairs.improvement_witness.leaves_original_universe,
    "F9 a two-step strict expanded improvement replays outside the original cut",
)
check(
    expanded_pairs.obstruction_witness is not None
    and expanded_pairs.obstruction_witness.verifies(census, expanded),
    "F10 a concrete equal-Phi pair remains separated after exhaustive expansion",
)
merge_witnesses = BK.expanded_merge_witnesses(census, induced, expanded)
check(
    merge_witnesses == ()
    and BK.synthesize_missing_move_candidate(merge_witnesses) is None,
    "F11 no post-classification corridor macro is fabricated without a merger",
)

section("G. Work-54 interface, relabeling, and forged-payload controls")

gadget_universe = enumerate_gadget_universe()
lift = BK.work54_lift_integration(gadget_universe)
chain = selected_graver_chain()
check(
    lift.verifies()
    and lift.certified_gadget_states == len(gadget_universe.states) == 9_590
    and len(BOUNDARY_VERTICES) == 6
    and len(chain.swaps) == 4
    and lift.applicable_occurrences == lift.merged_component_pairs == 0,
    "G1 the reviewed 2D Work-54 obstruction imports without a fictitious 3D move",
)
sample_indices = (0, 31, 700, 1_469)
check(
    all(
        relabelled_key(BK._ball_from_record(census.records[index]), permutation)
        == canonical_key(BK._ball_from_record(census.records[index]))
        for index in sample_indices
        for permutation in itertools.permutations(
            range(census.records[index].vertices)
        )
    ),
    "G2 arbitrary vertex relabelings preserve sampled graph-state keys",
)
forged_move = replace(induced.moves[0], source_phi=(((99, 99), 1),))
forged_exit = replace(induced.exits[0], reasons=("outside_frozen_digest",))
noninserting_move = next(move for move in induced.moves if move.kind == "2-3")
first_move = induced.moves[0]
first_exit = induced.exits[0]
check(
    not forged_move.verifies(census)
    and not replace(induced.moves[0], source=True).verifies(census)
    and not replace(
        first_move, source=first_move.source - len(census.records)
    ).verifies(census)
    and not replace(
        first_move, target=first_move.target - len(census.records)
    ).verifies(census)
    and not replace(noninserting_move, label_token="0").verifies(census)
    and not forged_exit.verifies(census)
    and not replace(
        first_exit, source=first_exit.source - len(census.records)
    ).verifies(census)
    and not replace(induced, adjacency=()).verifies(census),
    "G3 forged semantics, negative indices, exit reasons, and incidence fail closed",
)
nonloop_expanded_move = next(
    move for move in expanded.moves if move.source_key != move.target_key
)
forged_expanded_move = replace(
    nonloop_expanded_move, target_key=nonloop_expanded_move.source_key
)
forged_counts = replace(
    expanded,
    exit_counts=replace(expanded.exit_counts, semantic_fiber=35_129),
)
forged_counts = replace(
    forged_counts,
    canonical_digest=BK.expanded_digest(replace(forged_counts, canonical_digest="")),
)
check(
    not forged_expanded_move.verifies()
    and not forged_counts.verifies(census)
    and not replace(expanded, state_keys=expanded.state_keys[:-1]).verifies(census)
    and not replace(expanded, state_keys=(([], ()),) + expanded.state_keys[1:]).verifies(census),
    "G4 forged expanded edges, self-hashes, deletions, and malformed keys fail closed",
)
negative_induced_path = replace(
    pair_result.longest_witness,
    move_indices=(
        pair_result.longest_witness.move_indices[0] - len(induced.moves),
    ) + pair_result.longest_witness.move_indices[1:],
)
deleted_induced = replace(
    induced,
    moves=(),
    adjacency=tuple(() for _ in induced.adjacency),
)
false_induced_obstruction = BK.InducedObstructionWitness(
    pair_result.longest_witness.source_record,
    pair_result.longest_witness.target_record,
    pair_result.longest_witness.phi_key,
    tuple(BK.DECLARED_MOVE_KINDS),
    True,
)
deleted_expanded = replace(
    expanded,
    moves=(),
    adjacency=tuple(() for _ in expanded.adjacency),
)
false_expanded_obstruction = BK.ExpandedObstructionWitness(
    expanded_pairs.longest_witness.source_record,
    expanded_pairs.longest_witness.target_record,
    expanded_pairs.longest_witness.phi_key,
)
check(
    not replace(lift, applicable_occurrences=1).verifies()
    and not replace(
        pair_result.longest_witness,
        max_vertices=6,
    ).verifies(census, induced)
    and not replace(
        expanded_pairs.improvement_witness,
        leaves_original_universe=False,
    ).verifies(census, expanded)
    and not negative_induced_path.verifies(census, induced)
    and not false_induced_obstruction.verifies(census, deleted_induced)
    and not false_expanded_obstruction.verifies(census, deleted_expanded),
    "G5 forged paths, indices, graph provenance, and lift claims fail closed",
)
forged_merge = BK.ExpandedMergeWitness(
    expanded_pairs.longest_witness.phi_key,
    expanded_pairs.longest_witness.source_record,
    expanded_pairs.longest_witness.target_record,
    0,
    0,
    expanded_pairs.longest_witness.move_indices,
    expanded_pairs.longest_witness.max_vertices,
    expanded_pairs.longest_witness.max_tetrahedra,
)
check(
    not forged_merge.verifies(census, induced, expanded)
    and check_raises(
        ValueError,
        BK.synthesize_missing_move_candidate,
        (forged_merge,),
        census=census,
        induced=induced,
        expanded=expanded,
    ) is None,
    "G6 a path cannot forge distinct induced components or a missing move",
)

print(f"\nexp78 summary: {PASSED}/{PASSED} checks passed")
