"""Independent Work-170 reconstruction and public-artifact review.

The clean phase imports the Work-159 and Work-138 carriers but never imports
``route_cell_core``.  It independently enumerates subsets, permutations,
factor corrections, occurrence routes, and native occurrence faces.  Only the
second phase loads the public Work-170 report and compares typed projections.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
from typing import Callable

from . import occurrence_fiber as occ
from . import operation_fold as of
from . import structured_defect_splits as w159


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanRouteCoreReview", "PublicComparison",
    "Work170RouteCoreReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_work170_route_core_review", "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work170-route-cell-core-clean-review/v1"
EXPECTED_CLEAN_DIGEST = "c99000fb90f7e5b970f49e9b4a8c5e08a674922c5fad9c46c5aa1d7c85c11026"
EXPECTED_PUBLIC_DIGEST = "a35fc419e458a897dddc8000ceb68f29de46a6c0e183da08beaae19a0ebd24db"
EXPECTED_COMBINED_DIGEST = "d20baa3ccaef95ba4e52187e04a16823e0d09f99af66c6d1b7257bd1003ebccc"

SOURCE_PINS = (
    (
        "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
    ),
    (
        "apoly/occurrence_fiber.py",
        "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8",
    ),
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    import hashlib
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
                for path, digest in pins)
    )


def _subsets(size: int) -> tuple[tuple[int, ...], ...]:
    return tuple(
        subset for degree in range(size + 1)
        for subset in combinations(range(size), degree)
    )


@dataclass(frozen=True, slots=True)
class CleanRouteCoreReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    generic_counts: tuple[tuple[int, int, int], ...]
    generic_route_section_failures: int
    generic_endpoint_failures: int
    generic_face_failures: int
    factor_seed_defects: tuple[int, ...]
    factor_corner_count: int
    factor_distinct_state_count: int
    factor_route_count: int
    factor_endpoint_count: int
    factor_release_count: int
    factor_edge_checks: int
    factor_edge_failures: int
    factor_release_failures: int
    factor_zero_section_failures: int
    occurrence_ranks: tuple[tuple[int, ...], ...]
    occurrence_cell_counts: tuple[int, ...]
    occurrence_corner_counts: tuple[int, ...]
    occurrence_route_counts: tuple[int, ...]
    occurrence_endpoint_failures: int
    occurrence_face_checks: int
    occurrence_face_failures: int
    shadow_corner_count: int
    shadow_state_count: int
    shadow_route_count: int
    shadow_path_count: int
    retained_route_token_count: int
    total_failures: int
    global_route_ontology_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    name: str
    clean_value: object
    public_value: object
    matches: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work170RouteCoreReview:
    identifier: str
    clean: CleanRouteCoreReview
    production_identifier: str
    production_digest: str
    comparisons: tuple[PublicComparison, ...]
    comparison_count: int
    comparison_failures: int
    production_attack_count: int
    production_attack_failures: int
    clean_digest: str
    public_digest: str
    digest: str


def _merge_map(
    cell: occ.OccurrenceFoldCell, fixed: int,
) -> tuple[occ.OccurrenceFoldCell, tuple[int, ...]]:
    state, mapping = occ._merge_with_map(cell.state, cell.proposals[fixed])
    inherited = tuple(
        tuple(sorted((mapping[left], mapping[right])))
        for index, (left, right) in enumerate(cell.proposals) if index != fixed
    )
    canonical = tuple(sorted(inherited))
    return (
        occ._cell(cell.m, state, canonical),
        tuple(canonical.index(proposal) for proposal in inherited),
    )


def build_clean_room_review() -> CleanRouteCoreReview:
    generic = []
    generic_sections = generic_endpoints = generic_faces = 0
    for q in range(5):
        subsets = _subsets(q)
        routes = tuple(permutations(range(q)))
        generic.append((q, len(subsets), len(routes)))
        corner = {subset: subset for subset in subsets}
        for route in routes:
            active: tuple[int, ...] = ()
            recovered = []
            for axis in route:
                recovered.append(axis)
                active = tuple(sorted(active + (axis,)))
                if active not in corner:
                    generic_sections += 1
            generic_sections += int(tuple(recovered) != route)
            generic_endpoints += int(active != tuple(range(q)))
        for axis in range(q):
            for bit in (False, True):
                expected = {
                    subset for subset in subsets if (axis in subset) == bit
                }
                generic_faces += int(len(expected) != 2 ** (q - 1))

    bases = (
        w159.NAMED_SUPPORT[1], w159.NAMED_SUPPORT[5],
        w159.NAMED_SUPPORT[11], w159.NAMED_SUPPORT[20],
    )
    defects = (1, 2, 1, 2)
    seed = tuple(w159.factor_inverse((base, defect))
                 for base, defect in zip(bases, defects, strict=True))
    factor_states = {}
    for subset in _subsets(4):
        active = set(subset)
        factor_states[subset] = tuple(
            w159.factor_inverse((w159.factor_forward(row)[0], 0))
            if index in active else row
            for index, row in enumerate(seed)
        )
    factor_routes = tuple(permutations(range(4)))
    endpoints = set()
    releases = set()
    for route in factor_routes:
        active: tuple[int, ...] = ()
        for axis in route:
            active = tuple(sorted(active + (axis,)))
        endpoint = factor_states[active]
        endpoints.add(endpoint)
        releases.add(tuple(w159.factor_forward(row)[0] for row in endpoint))
    edge_checks = edge_failures = release_failures = 0
    for subset in _subsets(4):
        for axis in range(4):
            if axis in subset:
                continue
            target = tuple(sorted(subset + (axis,)))
            left, right = factor_states[subset], factor_states[target]
            changed = tuple(index for index, pair in enumerate(zip(left, right, strict=True))
                            if pair[0] != pair[1])
            edge_checks += 1
            edge_failures += int(not (
                changed == (axis,)
                and w159.factor_forward(left[axis])[1] != 0
                and w159.factor_forward(right[axis])[1] == 0
            ))
            release_failures += int(
                tuple(w159.factor_forward(row)[0] for row in left)
                != tuple(w159.factor_forward(row)[0] for row in right)
            )
    full = factor_states[(0, 1, 2, 3)]
    zero_failures = sum(w159.factor_forward(row) != (base, 0)
                        for row, base in zip(full, bases, strict=True))

    ranks = []
    cell_counts = []
    corner_counts = []
    route_counts = []
    occurrence_endpoint_failures = occurrence_face_checks = occurrence_face_failures = 0
    for m in range(1, 5):
        complex_ = occ.occurrence_fold_complex(m)
        ranks.append(complex_.chain_ranks)
        cell_counts.append(sum(complex_.chain_ranks))
        corner_counts.append(sum(rank * 2 ** degree
                                 for degree, rank in enumerate(complex_.chain_ranks)))
        route_counts.append(sum(rank * factorial(degree)
                                for degree, rank in enumerate(complex_.chain_ranks)))
        for degree_cells in complex_.cells:
            for cell in degree_cells:
                table = {row.subset: row.state for row in occ.quotient_outcome_table(
                    cell.state, cell.proposals,
                )}
                full_subset = tuple(range(cell.degree))
                for route in permutations(range(cell.degree)):
                    active: tuple[int, ...] = ()
                    for axis in route:
                        active = tuple(sorted(active + (axis,)))
                    occurrence_endpoint_failures += int(
                        active != full_subset or table[active] != table[full_subset]
                    )
                for fixed in range(cell.degree):
                    skipped = occ._delete(cell, fixed)
                    executed, order = _merge_map(cell, fixed)
                    for bit, native, inherited in (
                        (False, skipped, tuple(range(cell.degree - 1))),
                        (True, executed, order),
                    ):
                        native_table = {row.subset: row.state
                                        for row in occ.quotient_outcome_table(
                                            native.state, native.proposals,
                                        )}
                        remaining = tuple(index for index in range(cell.degree)
                                          if index != fixed)
                        for local_subset in _subsets(cell.degree - 1):
                            source_subset = tuple(sorted(
                                ((fixed,) if bit else ())
                                + tuple(remaining[index] for index in local_subset)
                            ))
                            target_subset = tuple(sorted(
                                inherited[index] for index in local_subset
                            ))
                            occurrence_face_checks += 1
                            occurrence_face_failures += int(
                                table[source_subset] != native_table[target_subset]
                            )

    shadow_states = {subset: len(subset) for subset in _subsets(2)}
    shadow_routes = tuple(permutations(range(2)))
    shadow_paths = set()
    for route in shadow_routes:
        active: tuple[int, ...] = ()
        path = [shadow_states[active]]
        for axis in route:
            active = tuple(sorted(active + (axis,)))
            path.append(shadow_states[active])
        shadow_paths.add(tuple(path))

    total_failures = (
        generic_sections + generic_endpoints + generic_faces
        + edge_failures + release_failures + zero_failures
        + occurrence_endpoint_failures + occurrence_face_failures
    )
    return of._seal(CleanRouteCoreReview(
        REVIEW_IDENTIFIER, SOURCE_PINS, False, tuple(generic), generic_sections,
        generic_endpoints, generic_faces, defects, len(factor_states),
        len(set(factor_states.values())), len(factor_routes), len(endpoints),
        len(releases), edge_checks, edge_failures, release_failures,
        zero_failures, tuple(ranks), tuple(cell_counts), tuple(corner_counts),
        tuple(route_counts), occurrence_endpoint_failures,
        occurrence_face_checks, occurrence_face_failures, len(shadow_states),
        len(set(shadow_states.values())), len(shadow_routes), len(shadow_paths),
        len(shadow_routes), total_failures, False, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(review, CleanRouteCoreReview)
        assert review.identifier == REVIEW_IDENTIFIER
        assert review.digest == EXPECTED_CLEAN_DIGEST
        assert _pins_valid(review.source_pins)
        assert not review.production_imported
        assert review.generic_counts == (
            (0, 1, 1), (1, 2, 1), (2, 4, 2), (3, 8, 6), (4, 16, 24),
        )
        assert review.generic_route_section_failures == 0
        assert review.generic_endpoint_failures == 0
        assert review.generic_face_failures == 0
        assert review.factor_seed_defects == (1, 2, 1, 2)
        assert (review.factor_corner_count, review.factor_distinct_state_count,
                review.factor_route_count) == (16, 16, 24)
        assert review.factor_endpoint_count == review.factor_release_count == 1
        assert review.factor_edge_checks == 32
        assert review.factor_edge_failures == review.factor_release_failures == 0
        assert review.factor_zero_section_failures == 0
        assert review.occurrence_ranks == (
            (1,), (2, 1), (5, 6, 3), (15, 31, 33, 16),
        )
        assert review.occurrence_cell_counts == (1, 3, 14, 95)
        assert review.occurrence_corner_counts == (1, 4, 29, 337)
        assert review.occurrence_route_counts == (1, 3, 17, 208)
        assert review.occurrence_endpoint_failures == 0
        assert review.occurrence_face_checks == 748
        assert review.occurrence_face_failures == 0
        assert (review.shadow_corner_count, review.shadow_state_count,
                review.shadow_route_count, review.shadow_path_count,
                review.retained_route_token_count) == (4, 3, 2, 1, 2)
        assert review.total_failures == 0
        assert not review.global_route_ontology_claimed
        return True
    return _fails_closed(check)


def review_public_artifacts(
    clean: CleanRouteCoreReview | None = None,
) -> Work170RouteCoreReview:
    if clean is None:
        clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid clean Work-170 reconstruction")
    from . import route_cell_core as work
    report = work.self_check()
    projections = (
        ("generic counts", clean.generic_counts, tuple(
            (row.dimension, row.corner_count, row.route_count)
            for row in report.generic_censuses)),
        ("factor seed defects", clean.factor_seed_defects, report.factor.seed_defects),
        ("factor corners", clean.factor_corner_count, report.factor.corner_count),
        ("factor distinct states", clean.factor_distinct_state_count,
         report.factor.distinct_state_count),
        ("factor routes", clean.factor_route_count, report.factor.route_count),
        ("factor endpoint states", clean.factor_endpoint_count,
         report.factor.endpoint_state_count),
        ("factor endpoint releases", clean.factor_release_count,
         report.factor.endpoint_release_count),
        ("factor edge checks", clean.factor_edge_checks,
         report.factor.correction_edge_checks),
        ("factor edge failures", clean.factor_edge_failures,
         report.factor.correction_edge_failures),
        ("factor release failures", clean.factor_release_failures,
         report.factor.release_preservation_failures),
        ("occurrence ranks", clean.occurrence_ranks,
         tuple(row.chain_ranks for row in report.occurrence)),
        ("occurrence cells", clean.occurrence_cell_counts,
         tuple(row.route_cell_count for row in report.occurrence)),
        ("occurrence corners", clean.occurrence_corner_counts,
         tuple(row.corner_occurrence_count for row in report.occurrence)),
        ("occurrence routes", clean.occurrence_route_counts,
         tuple(row.route_occurrence_count for row in report.occurrence)),
        ("occurrence endpoint failures", clean.occurrence_endpoint_failures,
         sum(row.endpoint_failures for row in report.occurrence)),
        ("occurrence face checks", clean.occurrence_face_checks,
         sum(row.native_face_corner_checks for row in report.occurrence)),
        ("occurrence face failures", clean.occurrence_face_failures,
         sum(row.native_face_corner_failures for row in report.occurrence)),
        ("shadow corner/state counts",
         (clean.shadow_corner_count, clean.shadow_state_count),
         (report.token_control.corner_occurrence_count,
          report.token_control.displayed_state_count)),
        ("shadow route/path counts",
         (clean.shadow_route_count, clean.shadow_path_count),
         (report.token_control.route_occurrence_count,
          report.token_control.displayed_path_count)),
        ("predecessor replay count", 0, report.predecessor_experiment_replay_count),
    )
    comparisons = tuple(of._seal(PublicComparison(
        name, left, right, left == right, "",
    )) for name, left, right in projections)
    public_digest = of._sha256(tuple(
        (row.name, row.clean_value, row.public_value, row.matches)
        for row in comparisons
    ))
    return of._seal(Work170RouteCoreReview(
        REVIEW_IDENTIFIER, clean, report.identifier, report.digest, comparisons,
        len(comparisons), sum(not row.matches for row in comparisons),
        len(work.focused_attacks(report)), sum(not row for row in work.focused_attacks(report)),
        clean.digest, public_digest, "",
    ))


def verify_work170_route_core_review(review: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(review, Work170RouteCoreReview)
        assert review.identifier == REVIEW_IDENTIFIER
        assert verify_clean_room_review(review.clean)
        assert review.clean_digest == review.clean.digest == EXPECTED_CLEAN_DIGEST
        assert review.production_identifier == "Coh_poly/work170-route-cell-core/v1"
        assert review.production_digest == (
            "1f5ece8a4a8a52166e08890b00bcbd7891bd330a64a9fc128ff39e6ef9ed5d83"
        )
        assert review.comparison_count == len(review.comparisons) == 20
        assert all(of._seal_valid(row, PublicComparison) and row.matches
                   and row.clean_value == row.public_value
                   for row in review.comparisons)
        assert review.comparison_failures == 0
        assert review.production_attack_count == 12
        assert review.production_attack_failures == 0
        assert review.public_digest == EXPECTED_PUBLIC_DIGEST
        assert review.digest == EXPECTED_COMBINED_DIGEST
        return True
    return _fails_closed(check)


def focused_attacks(review: Work170RouteCoreReview) -> tuple[tuple[str, bool], ...]:
    mismatched = replace(
        review.comparisons[0], public_value=((0, 1, 1),), matches=False,
    )
    mutations = (
        ("claim production imported cleanly", replace(
            review, clean=replace(review.clean, production_imported=True))),
        ("erase one public comparison", replace(
            review, comparisons=review.comparisons[:-1], comparison_count=19)),
        ("accept a projection mismatch", replace(
            review, comparisons=(of._seal(mismatched),) + review.comparisons[1:])),
        ("erase occurrence face checks", replace(
            review, clean=replace(review.clean, occurrence_face_checks=0))),
        ("merge the two shadow routes", replace(
            review, clean=replace(review.clean, retained_route_token_count=1))),
        ("claim a global route ontology", replace(
            review, clean=replace(review.clean, global_route_ontology_claimed=True))),
        ("invent a production attack failure", replace(
            review, production_attack_failures=1)),
    )
    return tuple((name, not verify_work170_route_core_review(of._seal(row)))
                 for name, row in mutations)


def self_check() -> Work170RouteCoreReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid clean Work-170 review")
    review = review_public_artifacts(clean)
    if not verify_work170_route_core_review(review):
        raise AssertionError("invalid combined Work-170 review")
    if not all(rejected for _name, rejected in focused_attacks(review)):
        raise AssertionError("Work-170 review attack survived")
    return review


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print("clean", result.clean_digest)
    print("public", result.public_digest)
    print("combined", result.digest)
    print("focused-attacks", len(focused_attacks(result)))
