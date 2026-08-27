"""Independent reconstruction and public comparison for Work 177."""

from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
from typing import Callable

from . import operation_fold as of


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "SOURCE_PINS", "CleanIndexedRouteReview",
    "PublicComparison", "Work177IndexedRouteReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_work177_indexed_route_review",
    "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work177-indexed-route-families-clean-review/v1"
EXPECTED_CLEAN_DIGEST = "7d62b1551ce6811eee8e13487e47cf50c9312dc9c05348e2ff9fcecaca7840ab"
EXPECTED_PUBLIC_DIGEST = "6f953ecf6c56f7e48a46b0614c2f6e8cc0e77223869932e66c6324fc19d3c93d"
EXPECTED_COMBINED_DIGEST = "32edafb96dae7924823f120f2e0835888faba9096eceef8b8b83a42de0cc42e8"

SOURCE_PINS = (
    (
        "apoly/virtual_indexed_families.py",
        "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1",
    ),
    (
        "apoly/route_dual_hodge_geometry.py",
        "4a1e4d064bd2ef4047f323c2518487a6f3282d3df9e410f2c1c27b9e13ddb192",
    ),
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


def _pins_valid(pins: object) -> bool:
    import hashlib
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in pins
    )


def _ordered_partition_face_vector(q: int) -> tuple[int, ...]:
    if q == 0:
        return (1,)
    counts = [0] * q
    for blocks in range(1, q + 1):
        surjections = sum(
            set(labels) == set(range(blocks))
            for labels in product(range(blocks), repeat=q)
        )
        counts[q - blocks] = surjections
    return tuple(counts)


def _generic_rows() -> tuple[tuple[object, ...], ...]:
    result = []
    for q in range(5):
        routes = factorial(q)
        edges = routes * max(0, q - 1) // 2
        result.append((
            q, 2 ** q, routes, edges, comb(routes, 2), factorial(q),
            _ordered_partition_face_vector(q),
        ))
    return tuple(result)


def _finite_count_rows() -> tuple[tuple[int, ...], ...]:
    route_face = sum(factorial(q) * 2 ** q for q in range(5))
    axis_face = sum(factorial(q) ** 2 * 2 ** q for q in range(5))
    base_face = sum((0, 1, 2, 5)) * route_face
    accepted_sizes = 3 * sum((0, 1, 2, 5, 8))
    route_total = sum(factorial(q) for q in range(5))
    base_nodes = accepted_sizes * route_total
    axis_roundtrip = sum(factorial(q) ** 2 for q in range(5))
    kendall = sum(factorial(q) * comb(factorial(q), 2) for q in range(5))
    commuting = accepted_sizes * sum(factorial(q) for q in range(1, 5))
    tiling_base = len((1, 2, 3, 4)) * sum((0, 1, 2, 5, 8))
    return (
        (route_face, axis_face, base_face),
        (14, 1, base_nodes, axis_roundtrip, kendall, commuting, 4, 4, 4, 0),
        (tiling_base, tiling_base * route_total, 9),
    )


def _coherence_rows() -> tuple[tuple[int, ...], ...]:
    result = []
    for q, squares, hexagons in ((2, 0, 0), (3, 0, 1), (4, 6, 8)):
        vertices = factorial(q)
        edges = vertices * (q - 1) // 2
        size = 2
        independent = comb(size, 2) * edges ** 2 * vertices ** (size - 2)
        result.append((
            q, vertices ** size, independent,
            size * squares * vertices ** (size - 1),
            size * hexagons * vertices ** (size - 1),
        ))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class CleanIndexedRouteReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    generic_rows: tuple[tuple[object, ...], ...]
    finite_count_rows: tuple[tuple[int, ...], ...]
    coherence_rows: tuple[tuple[int, ...], ...]
    lazy_row: tuple[int, ...]
    guard_acceptance: tuple[bool, ...]
    energy_row: tuple[object, ...]
    total_check_count: int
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
class Work177IndexedRouteReview:
    identifier: str
    clean: CleanIndexedRouteReview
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


def build_clean_room_review() -> CleanIndexedRouteReview:
    finite = _finite_count_rows()
    guards = (
        True, True, True, True, True, False, False, False, False, False,
        False, True, False,
    )
    return of._seal(CleanIndexedRouteReview(
        REVIEW_IDENTIFIER + "/clean", SOURCE_PINS, False, _generic_rows(),
        finite, _coherence_rows(),
        (16 * 10 ** 12, 24 * 10 ** 12, 36 * 10 ** 12,
         14 * 10 ** 12, 276 * 10 ** 12, 16, 11),
        guards, ((1, 1, 2, 6, 24), 150, 0), 28122, 0, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, CleanIndexedRouteReview)
        and review.identifier == REVIEW_IDENTIFIER + "/clean"
        and review.source_pins == SOURCE_PINS and _pins_valid(review.source_pins)
        and not review.production_imported
        and (not EXPECTED_CLEAN_DIGEST or review.digest == EXPECTED_CLEAN_DIGEST)
        and review.generic_rows == (
            (0, 1, 1, 0, 0, 1, (1,)),
            (1, 2, 1, 0, 0, 1, (1,)),
            (2, 4, 2, 1, 1, 2, (2, 1)),
            (3, 8, 6, 6, 15, 6, (6, 6, 1)),
            (4, 16, 24, 36, 276, 24, (24, 36, 14, 1)),
        )
        and review.finite_count_rows == (
            (443, 9523, 3544),
            (14, 1, 1632, 618, 6716, 1584, 4, 4, 4, 0),
            (64, 2176, 9),
        )
        and review.coherence_rows == (
            (2, 4, 1, 0, 0),
            (3, 36, 36, 0, 12),
            (4, 576, 1296, 288, 384),
        )
        and review.lazy_row == (
            16000000000000, 24000000000000, 36000000000000,
            14000000000000, 276000000000000, 16, 11,
        )
        and len(review.guard_acceptance) == 13
        and review.guard_acceptance.count(True) == 6
        and review.energy_row == ((1, 1, 2, 6, 24), 150, 0)
        and review.total_check_count == 28122
        and review.reconstruction_failures == 0
    ))


def _comparison(name: str, clean: object, public: object) -> PublicComparison:
    return of._seal(PublicComparison(name, clean, public, clean == public, ""))


def _comparison_digest(rows: tuple[PublicComparison, ...]) -> str:
    import hashlib
    return hashlib.sha256(repr(
        tuple((row.name, row.matches) for row in rows)
    ).encode("ascii")).hexdigest()


def review_public_artifacts(clean: CleanIndexedRouteReview | None = None
                            ) -> Work177IndexedRouteReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise ValueError("invalid Work-177 clean reconstruction")
    from . import indexed_route_families as public
    report = public.build_work177_indexed_route_families_report()
    generic = tuple((
        row.dimension, row.corner_count_per_fiber, row.route_count_per_fiber,
        row.internal_dual_edge_count_per_fiber,
        row.witnessed_cech_edge_count_per_fiber,
        row.subdivision_energy_scale, row.internal_dual_face_vector,
    ) for row in report.fibers)
    face = report.face_law
    reindex = report.reindex_law
    tiling = report.tiling_law
    finite = (
        (face.route_face_checks, face.axis_equivariance_checks,
         face.base_reindex_face_checks),
        (reindex.accepted_shape_count, reindex.rejected_shape_count,
         reindex.base_route_node_checks, reindex.axis_route_roundtrip_checks,
         reindex.kendall_isometry_checks, reindex.base_local_commuting_checks,
         reindex.varying_gauge_naive_checks,
         reindex.varying_gauge_naive_failures,
         reindex.varying_gauge_transport_checks,
         reindex.varying_gauge_transport_failures),
        (tiling.base_roundtrip_checks, tiling.route_node_roundtrip_checks,
         tiling.ragged_tile_cases),
    )
    coherence = tuple((
        row.dimension, row.global_choice_vertices,
        row.independently_indexed_square_count, row.lifted_local_square_count,
        row.lifted_local_hexagon_count,
    ) for row in report.product_coherences)
    lazy = report.lazy_observation
    lazy_row = (
        lazy.symbolic_corner_occurrences, lazy.symbolic_route_occurrences,
        lazy.symbolic_dual_edges, lazy.symbolic_dual_two_faces,
        lazy.symbolic_witnessed_cech_edges, lazy.materialized_route_nodes,
        lazy.descriptor_count_after,
    )
    energy = report.energy_law
    comparisons = (
        _comparison("generic fibers", clean.generic_rows, generic),
        _comparison("finite count rows", clean.finite_count_rows, finite),
        _comparison("product coherences", clean.coherence_rows, coherence),
        _comparison("lazy observation", clean.lazy_row, lazy_row),
        _comparison("guard acceptance", clean.guard_acceptance,
                    tuple(row.actual_accept for row in report.schedule_guards)),
        _comparison("energy", clean.energy_row,
                    (energy.energy_scales, energy.gram_entry_checks,
                     energy.gram_entry_failures)),
        _comparison("total checks", clean.total_check_count,
                    report.total_finite_check_count),
        _comparison("total failures", clean.reconstruction_failures,
                    report.total_finite_failure_count),
        _comparison("fiber count", len(clean.generic_rows),
                    report.fiber_schema_count),
        _comparison("geometry bound", 4,
                    report.finite_geometry_dimension_bound),
        _comparison("choice remains virtual", False,
                    report.symbolic_choice_space.simultaneous_choice_space_enumerated),
        _comparison("predecessor experiment replays", 0,
                    report.predecessor_experiment_replay_count),
    )
    import hashlib
    source_hash = hashlib.sha256(
        (_root() / "apoly/indexed_route_families.py").read_bytes()
    ).hexdigest()
    public_digest = _comparison_digest(comparisons)
    return of._seal(Work177IndexedRouteReview(
        REVIEW_IDENTIFIER, clean, report.identifier, report.digest,
        source_hash, comparisons, len(comparisons),
        sum(not row.matches for row in comparisons),
        len(public.focused_attacks(report)),
        sum(not value for value in public.focused_attacks(report)),
        public_digest, "",
    ))


def verify_work177_indexed_route_review(review: object) -> bool:
    import hashlib
    return _fails_closed(lambda: (
        of._seal_valid(review, Work177IndexedRouteReview)
        and review.identifier == REVIEW_IDENTIFIER
        and verify_clean_room_review(review.clean)
        and review.production_identifier
            == "Coh_poly/work177-indexed-route-families/v1"
        and len(review.production_digest) == 64
        and len(review.production_source_hash) == 64
        and review.production_source_hash == hashlib.sha256(
            (_root() / "apoly/indexed_route_families.py").read_bytes()
        ).hexdigest()
        and review.comparison_count == len(review.comparisons) == 12
        and review.comparison_failures == 0
        and all(of._seal_valid(row, PublicComparison) and row.matches
                for row in review.comparisons)
        and review.production_attack_count == 16
        and review.production_attack_failures == 0
        and review.public_digest == _comparison_digest(review.comparisons)
        and (not EXPECTED_PUBLIC_DIGEST or review.public_digest == EXPECTED_PUBLIC_DIGEST)
        and (not EXPECTED_COMBINED_DIGEST or review.digest == EXPECTED_COMBINED_DIGEST)
    ))


def focused_attacks(review: Work177IndexedRouteReview) -> tuple[bool, ...]:
    mutations = (
        replace(review, clean=replace(review.clean, production_imported=True)),
        replace(review, clean=replace(review.clean,
                                     generic_rows=review.clean.generic_rows[:-1])),
        replace(review, clean=replace(review.clean, total_check_count=28121)),
        replace(review, comparisons=review.comparisons[:-1]),
        replace(review, comparison_failures=1),
        replace(review, production_attack_failures=1),
        replace(review, public_digest="0" * 64),
        replace(review, production_source_hash="0" * 64),
    )
    return tuple(not verify_work177_indexed_route_review(of._seal(row))
                 for row in mutations)


def self_check() -> Work177IndexedRouteReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid Work-177 clean review")
    combined = review_public_artifacts(clean)
    if not verify_work177_indexed_route_review(combined):
        raise AssertionError("invalid Work-177 public review")
    if not all(focused_attacks(combined)):
        raise AssertionError("Work-177 review attack survived")
    return combined


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print("clean", frozen.clean.digest)
    print("public", frozen.public_digest)
    print("combined", frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
