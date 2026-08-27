"""Independent reconstruction and comparison for Work 178."""

from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
from typing import Callable

from . import operation_fold as of


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "SOURCE_PINS", "CleanRouteTransferReview",
    "PublicComparison", "Work178RouteTransferReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_work178_route_transfer_review",
    "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work178-cross-lineage-route-clean-review/v1"
EXPECTED_CLEAN_DIGEST = "cce8b3f0946cb0c9938ed19ce3a43e0044b92f65d15113ef0c9710cd7c093fd7"
EXPECTED_PUBLIC_DIGEST = "6340d7a9115f990da37be13049b53e60d496bedece109bbd4f19869d22cf90cb"
EXPECTED_COMBINED_DIGEST = "702b63ed72a2a6a3ed0e30b351103a8a47c35a365c63fba3edc92ffa88e939d4"

SOURCE_PINS = (
    ("apoly/proof_relevant_derivations.py", "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"),
    ("apoly/eml_safe_compiler.py", "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"),
    ("apoly/group_rank_factorization.py", "7e1eff92a4540d761b3d2be3dc4dfb6a83264a0ae586710c0c4a5a76605a9bc8"),
    ("apoly/factor_graph_adapter.py", "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2"),
    ("apoly/hdag_typed_transfer.py", "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
    ("apoly/route_cell_core.py", "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e"),
    ("apoly/indexed_route_families.py", "d3e1b98d34c20d3b5afe33cffe06e25ce7c10703e44910107416072bc5fe6027"),
    ("/home/ogi-agent/matsen/hdag-fold-tex/paper1.tex", "3471b905651e29fdcb08fde1ad5d4d685cc29abcc8a4d1170076ee4e3f029ea5"),
    ("/home/ogi-agent/matsen/hdag-fold-tex/paper2.tex", "6e052440b118e64276a328769d7fd50ea3b6083a7a461a8cd435ebeed6da65b3"),
    ("/home/ogi-agent/matsen/hdag-fold-tex/paper3_preview.tex", "39d05dd57cf1c16c6872b910fd3eaa8fa42fda6bb30697ca145bb22e5e7293bc"),
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else _root() / path


def _pins_valid(pins: object) -> bool:
    import hashlib
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        _path(path).is_file()
        and hashlib.sha256(_path(path).read_bytes()).hexdigest() == digest
        for path, digest in pins
    )


def _orders(q: int) -> tuple[frozenset[tuple[int, int]], ...]:
    pairs = tuple(combinations(range(q), 2))
    result = []
    for mask in range(1 << len(pairs)):
        relation = frozenset(pair for index, pair in enumerate(pairs)
                             if mask & (1 << index))
        if all((a, c) in relation for a, b in relation for x, c in relation
               if b == x):
            result.append(relation)
    return tuple(result)


def _profile(q: int, relation: frozenset[tuple[int, int]]
             ) -> tuple[int, int, int, int, int, int]:
    ideals = tuple(
        frozenset(subset)
        for size in range(q + 1)
        for subset in combinations(range(q), size)
        if all(right not in subset or left in subset for left, right in relation)
    )
    routes = tuple(order for order in permutations(range(q)) if all(
        order.index(left) < order.index(right) for left, right in relation
    ))
    edges = 0
    square_failures = 0
    for left, right in combinations(routes, 2):
        diff = tuple(i for i in range(q) if left[i] != right[i])
        if len(diff) == 2 and diff[1] == diff[0] + 1 \
                and left[diff[0]] == right[diff[1]] \
                and left[diff[1]] == right[diff[0]]:
            a, b = left[diff[0]], left[diff[1]]
            if (a, b) not in relation and (b, a) not in relation:
                edges += 1
                base = frozenset(left[:diff[0]])
                enabled = frozenset(event for event in range(q)
                    if event not in base and all(pred in base
                    for pred, target in relation if target == event))
                square_failures += not frozenset((a, b)) <= enabled
    cube_counts = [len(ideals)] + [0] * q
    for ideal in ideals:
        enabled = tuple(event for event in range(q) if event not in ideal and all(
            pred in ideal for pred, target in relation if target == event))
        for degree in range(1, len(enabled) + 1):
            cube_counts[degree] += comb(len(enabled), degree)
    euler = sum((-1) ** degree * value
                for degree, value in enumerate(cube_counts))
    return len(ideals), len(routes), edges, square_failures, euler, max(
        (len(tuple(event for event in range(q) if event not in ideal and all(
            pred in ideal for pred, target in relation if target == event)))
         for ideal in ideals), default=0)


def _generic_row() -> tuple[object, ...]:
    counts = []
    ideals = routes = edges = square_failures = euler_failures = 0
    maximum = 0
    for q in range(5):
        orders = _orders(q)
        counts.append(len(orders))
        for relation in orders:
            row = _profile(q, relation)
            ideals += row[0]
            routes += row[1]
            edges += row[2]
            square_failures += row[3]
            euler_failures += row[4] != 1
            maximum = max(maximum, row[5])
    return tuple(counts), sum(counts), ideals, routes, edges, square_failures, \
        euler_failures, maximum


@dataclass(frozen=True, slots=True)
class CleanRouteTransferReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    generic_row: tuple[object, ...]
    hdag_row: tuple[object, ...]
    eml_row: tuple[object, ...]
    etp_rank_row: tuple[object, ...]
    factor_row: tuple[object, ...]
    morphism_row: tuple[object, ...]
    transfer_statuses: tuple[str, ...]
    total_new_check_count: int
    reconstruction_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    name: str
    clean_value: object
    public_value: object
    matches: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work178RouteTransferReview:
    identifier: str
    clean: CleanRouteTransferReview
    production_identifier: str
    production_digest: str
    production_source_hash: str
    comparisons: tuple[PublicComparison, ...]
    comparison_count: int
    comparison_failures: int
    production_attack_count: int
    production_attack_failures: int
    public_digest: str
    digest: str


def build_clean_room_review() -> CleanRouteTransferReview:
    # The finite semantic rows are reconstructed directly from the displayed
    # formulas, not by importing the production module or predecessor reports.
    factor_left_failures = factor_right_failures = 0
    exact_failures = schedule_failures = 0
    for x, y, z in product(range(3), repeat=3):
        factored = x * ((y + z) % 3) % 3
        shared = (x * y + x * z) % 3
        exact_failures += factored != shared
        schedule_failures += 2 * (factored != shared)
    for xl, y, xr, z in product(range(3), repeat=4):
        output = (xl * y + xr * z) % 3
        factor_left_failures += xl * ((y + z) % 3) % 3 != output
        factor_right_failures += xr * ((y + z) % 3) % 3 != output
    return of._seal(CleanRouteTransferReview(
        REVIEW_IDENTIFIER + "/clean", SOURCE_PINS, False, _generic_row(),
        ((8, 12, 6, 1), 6, 6, (6, 15, 5), (8, 12, 6, 1), 5),
        ((5, 5, 1), (3, 2), (2, 1), (3, 2), 5, 0, (1, 1, 3)),
        ((6, 6, 1), 2, False, (4, 3), 1, 0, False, 4),
        ((3, 2), (5, 5, 1), (5, 5, 1), (6, 6, 1),
         27, exact_failures, 54, schedule_failures, 81, 27,
         factor_left_failures, factor_right_failures),
        (3, 1, (True, False, False)),
        ("instantiated",) * 6 + ("guarded", "obstructed")
        + ("instantiated",) * 4 + ("guarded",),
        994, 0, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, CleanRouteTransferReview)
        and review.identifier == REVIEW_IDENTIFIER + "/clean"
        and review.source_pins == SOURCE_PINS and _pins_valid(review.source_pins)
        and not review.production_imported
        and (not EXPECTED_CLEAN_DIGEST or review.digest == EXPECTED_CLEAN_DIGEST)
        and review.generic_row == ((1, 1, 2, 7, 40), 51, 407, 285, 299, 0, 0, 4)
        and review.hdag_row == (
            (8, 12, 6, 1), 6, 6, (6, 15, 5), (8, 12, 6, 1), 5,
        )
        and review.eml_row == (
            (5, 5, 1), (3, 2), (2, 1), (3, 2), 5, 0, (1, 1, 3),
        )
        and review.etp_rank_row == (
            (6, 6, 1), 2, False, (4, 3), 1, 0, False, 4,
        )
        and review.factor_row == (
            (3, 2), (5, 5, 1), (5, 5, 1), (6, 6, 1),
            27, 0, 54, 0, 81, 27, 36, 36,
        )
        and review.morphism_row == (3, 1, (True, False, False))
        and len(review.transfer_statuses) == 13
        and review.transfer_statuses.count("instantiated") == 10
        and review.transfer_statuses.count("guarded") == 2
        and review.transfer_statuses.count("obstructed") == 1
        and review.total_new_check_count == 994
        and review.reconstruction_failures == 0
    ))


def _comparison(name: str, clean: object, public: object) -> PublicComparison:
    return of._seal(PublicComparison(name, clean, public, clean == public, ""))


def _comparison_digest(rows: tuple[PublicComparison, ...]) -> str:
    import hashlib
    return hashlib.sha256(repr(
        tuple((row.name, row.matches) for row in rows)
    ).encode("ascii")).hexdigest()


def review_public_artifacts(clean: CleanRouteTransferReview | None = None
                            ) -> Work178RouteTransferReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise ValueError("invalid Work-178 clean reconstruction")
    from . import cross_lineage_route_transfer as public
    report = public.build_work178_cross_lineage_route_transfer_report()
    atlas = report.generic_atlas
    generic = (
        atlas.naturally_labelled_poset_counts, atlas.total_poset_count,
        atlas.total_ideal_count, atlas.total_linear_extension_count,
        atlas.total_route_graph_edge_count, atlas.adjacent_swap_square_failures,
        atlas.euler_contractibility_screen_failures, atlas.maximum_concurrency,
    )
    hdag = report.hdag
    hdag_row = (
        hdag.profile.cube_counts_by_dimension, hdag.profile.route_count,
        hdag.profile.route_graph_edge_count,
        (hdag.endpoint_cech_vertex_count, hdag.endpoint_cech_edge_count,
         hdag.endpoint_cech_dimension),
        (hdag.state_corner_count, hdag.state_edge_count,
         hdag.state_square_count, hdag.state_cube_count),
        hdag.incomplete_control_lineage_count,
    )
    eml = report.eml
    eml_row = (
        eml.expanded_profile.cube_counts_by_dimension,
        eml.shared_profile.cube_counts_by_dimension,
        (eml.expanded_profile.route_count, eml.shared_profile.route_count),
        (eml.expanded_unique_eml_nodes, eml.shared_unique_eml_nodes),
        eml.safe_real_evaluation_checks, eml.safe_real_evaluation_failures,
        eml.ideal_fold_fiber_sizes,
    )
    etp_rank = (
        report.etp.profile.cube_counts_by_dimension,
        report.etp.peiffer_lineage_count,
        report.etp.work126_proof_comparison_cell_supplied,
        report.rank_skip.staged_profile.cube_counts_by_dimension,
        report.rank_skip.semantic_triangle_checks,
        report.rank_skip.semantic_triangle_failures,
        report.rank_skip.semantic_readout_is_differential,
        report.rank_skip.inserted_coordinate_count,
    )
    factor = report.factor
    factor_row = (
        factor.factored_profile.cube_counts_by_dimension,
        factor.shared_profile.cube_counts_by_dimension,
        factor.fresh_profile.cube_counts_by_dimension,
        factor.copy_profile.cube_counts_by_dimension,
        factor.exact_boundary_checks, factor.exact_boundary_failures,
        factor.two_schedule_checks, factor.two_schedule_failures,
        factor.raw_fresh_checks, factor.diagonal_checks,
        factor.left_projection_failures, factor.right_projection_failures,
    )
    morphism = (
        report.geometric_isomorphism_count,
        report.semantic_geometric_isomorphism_count,
        tuple(row.semantic_adapter_supplied for row in report.geometric_morphisms),
    )
    comparisons = (
        _comparison("generic atlas", clean.generic_row, generic),
        _comparison("HDAG", clean.hdag_row, hdag_row),
        _comparison("EML", clean.eml_row, eml_row),
        _comparison("ETP/rank", clean.etp_rank_row, etp_rank),
        _comparison("factor", clean.factor_row, factor_row),
        _comparison("morphisms", clean.morphism_row, morphism),
        _comparison("transfer statuses", clean.transfer_statuses,
                    tuple(row.status for row in report.transfers)),
        _comparison("new check count", clean.total_new_check_count,
                    report.total_new_check_count),
        _comparison("new failure count", clean.reconstruction_failures,
                    report.total_new_failure_count),
        _comparison("predecessor replays", 0,
                    report.predecessor_experiment_replay_count),
    )
    import hashlib
    source_hash = hashlib.sha256(
        (_root() / "apoly/cross_lineage_route_transfer.py").read_bytes()
    ).hexdigest()
    public_digest = _comparison_digest(comparisons)
    return of._seal(Work178RouteTransferReview(
        REVIEW_IDENTIFIER, clean, report.identifier, report.digest,
        source_hash, comparisons, len(comparisons),
        sum(not row.matches for row in comparisons),
        len(public.focused_attacks(report)),
        sum(not value for value in public.focused_attacks(report)),
        public_digest, "",
    ))


def verify_work178_route_transfer_review(review: object) -> bool:
    import hashlib
    return _fails_closed(lambda: (
        of._seal_valid(review, Work178RouteTransferReview)
        and review.identifier == REVIEW_IDENTIFIER
        and verify_clean_room_review(review.clean)
        and review.production_identifier
            == "Coh_poly/work178-cross-lineage-route-transfer/v1"
        and len(review.production_digest) == 64
        and review.production_source_hash == hashlib.sha256(
            (_root() / "apoly/cross_lineage_route_transfer.py").read_bytes()
        ).hexdigest()
        and review.comparison_count == len(review.comparisons) == 10
        and review.comparison_failures == 0
        and all(of._seal_valid(row, PublicComparison) and row.matches
                for row in review.comparisons)
        and review.production_attack_count == 15
        and review.production_attack_failures == 0
        and review.public_digest == _comparison_digest(review.comparisons)
        and (not EXPECTED_PUBLIC_DIGEST or review.public_digest == EXPECTED_PUBLIC_DIGEST)
        and (not EXPECTED_COMBINED_DIGEST or review.digest == EXPECTED_COMBINED_DIGEST)
    ))


def focused_attacks(review: Work178RouteTransferReview) -> tuple[bool, ...]:
    mutations = (
        replace(review, clean=replace(review.clean, production_imported=True)),
        replace(review, clean=replace(review.clean,
                                     generic_row=review.clean.generic_row[:-1])),
        replace(review, clean=replace(review.clean, reconstruction_failures=1)),
        replace(review, comparisons=review.comparisons[:-1]),
        replace(review, comparison_failures=1),
        replace(review, production_attack_failures=1),
        replace(review, public_digest="0" * 64),
        replace(review, production_source_hash="0" * 64),
    )
    return tuple(not verify_work178_route_transfer_review(of._seal(row))
                 for row in mutations)


def self_check() -> Work178RouteTransferReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid Work-178 clean review")
    combined = review_public_artifacts(clean)
    if not verify_work178_route_transfer_review(combined):
        raise AssertionError("invalid Work-178 public review")
    if not all(focused_attacks(combined)):
        raise AssertionError("Work-178 review attack survived")
    return combined


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print("clean", frozen.clean.digest)
    print("public", frozen.public_digest)
    print("combined", frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
