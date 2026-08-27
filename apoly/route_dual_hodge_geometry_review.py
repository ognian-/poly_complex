"""Independent reconstruction of Work 176 route-dual/Hodge geometry."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, replace
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path
from typing import Callable

from . import colored_factorization_fibers as w144
from . import colored_p4_refinements as w148
from . import operation_fold as of
from . import permutohedral_route_witnesses as w171
from . import staircase_chain_equivalence as w173
from . import unit_operation_geometry as w141
from . import witnessed_route_cech as w174


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "SOURCE_PINS", "CleanGeometryReview",
    "PublicComparison", "Work176GeometryReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_work176_geometry_review", "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work176-route-dual-hodge-clean-review/v1"
EXPECTED_CLEAN_DIGEST = "112fdadf3fbb429586cb9e69f073f3bf5fe9bc27b7061d5a2911bcffadde3626"
EXPECTED_PUBLIC_DIGEST = "6a0e7ff295faae046af421788237455a447901c316e993ed209e5c774d7ed011"
EXPECTED_COMBINED_DIGEST = "77b8f665caea1e159235e39e472d4f9722532aa95eac25d9c031762d771424c2"

SOURCE_PINS = (
    ("apoly/unit_operation_geometry.py", "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5"),
    ("apoly/permutohedral_route_witnesses.py", "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336"),
    ("apoly/staircase_chain_equivalence.py", "b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c"),
    ("apoly/witnessed_route_cech.py", "f502f3597420027b78bae128a1770c69937627627b18db8bb3ed2e1e681146bf"),
    ("apoly/colored_factorization_fibers.py", "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951"),
    ("apoly/colored_p4_refinements.py", "5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205"),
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


def _prefix(order: tuple[int, ...]) -> tuple[frozenset[int], ...]:
    active: set[int] = set()
    result = [frozenset()]
    for axis in order:
        active.add(axis)
        result.append(frozenset(active))
    return tuple(result)


def _kendall(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    position = {value: index for index, value in enumerate(right)}
    word = tuple(position[value] for value in left)
    return sum(word[i] > word[j] for i in range(len(word))
               for j in range(i + 1, len(word)))


def _ordered_partition_face_vector(q: int) -> tuple[int, ...]:
    if q == 0:
        return (1,)
    counts = [0] * q
    for block_count in range(1, q + 1):
        counts[q - block_count] = sum(
            set(labels) == set(range(block_count))
            for labels in __import__("itertools").product(
                range(block_count), repeat=q,
            )
        )
    return tuple(counts)


def _generic_rows() -> tuple[tuple[object, ...], ...]:
    rows = []
    for q in range(5):
        orders = tuple(permutations(range(q)))
        simplices = tuple(_prefix(order) for order in orders)
        distance: Counter[int] = Counter()
        adjacency_failures = 0
        internal = 0
        for left, right in combinations(range(len(orders)), 2):
            d = _kendall(orders[left], orders[right])
            distance[d] += 1
            shared = len(set(simplices[left]) & set(simplices[right]))
            adjacency_failures += (shared == q) != (d == 1)
            internal += shared == q
        route_count = factorial(q)
        rows.append((
            q, 2 ** q, route_count, internal,
            0 if q == 0 else 2 * route_count,
            _ordered_partition_face_vector(q), tuple(sorted(distance.items())),
            comb(route_count, 2) - internal, adjacency_failures,
        ))
    return tuple(rows)


def _laplacians(boundaries: tuple[Matrix, ...], ranks: tuple[int, ...]):
    from sage.all import QQ, matrix
    maps = tuple(matrix(QQ, row) for row in boundaries)
    result = []
    for degree, rank in enumerate(ranks):
        laplacian = matrix(QQ, rank, rank, 0)
        if degree:
            laplacian += maps[degree - 1].transpose() * maps[degree - 1]
        if degree < len(maps):
            laplacian += maps[degree] * maps[degree].transpose()
        result.append(laplacian)
    return tuple(result)


def _carrier_row(native) -> tuple[object, ...]:
    from sage.all import QQ, matrix
    subdivision = w173.staircase_subdivision(native)
    native_lap = _laplacians(native.boundaries, native.chain_ranks)
    subdivision_lap = _laplacians(subdivision.boundaries, subdivision.chain_ranks)
    gram_failures = hodge_failures = 0
    for degree, raw in enumerate(subdivision.subdivision_maps):
        transfer = matrix(QQ, raw)
        gram_failures += transfer.transpose() * transfer != (
            factorial(degree) * matrix.identity(QQ, native.chain_ranks[degree])
        )
        hodge_failures += subdivision_lap[degree] * transfer \
            != transfer * native_lap[degree]
    return (
        native.chain_ranks, subdivision.chain_ranks,
        sum(rank * factorial(degree)
            for degree, rank in enumerate(native.chain_ranks)),
        sum(rank * factorial(degree) * max(0, degree - 1) // 2
            for degree, rank in enumerate(native.chain_ranks)),
        gram_failures, hodge_failures,
        tuple(row.nullity() for row in native_lap),
        tuple(row.nullity() for row in subdivision_lap),
        tuple(int(row.trace()) for row in native_lap),
        tuple(int(row.trace()) for row in subdivision_lap),
    )


def _mod2_betti(carrier) -> tuple[int, ...]:
    from sage.all import GF, matrix
    boundaries = tuple(matrix(GF(2), row) for row in carrier.boundaries)
    return tuple(
        rank - (boundaries[degree - 1].rank() if degree else 0)
        - (boundaries[degree].rank() if degree < len(boundaries) else 0)
        for degree, rank in enumerate(carrier.chain_ranks)
    )


@dataclass(frozen=True, slots=True)
class CleanGeometryReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    generic_rows: tuple[tuple[object, ...], ...]
    carrier_rows: tuple[tuple[object, ...], ...]
    p3_mod2_betti: tuple[tuple[int, ...], tuple[int, ...]]
    p4_mod2_betti: tuple[tuple[int, ...], tuple[int, ...]]
    witness_row: tuple[object, ...]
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
class Work176GeometryReview:
    identifier: str
    clean: CleanGeometryReview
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


def build_clean_room_review() -> CleanGeometryReview:
    work144 = w144.build_work144_colored_factorization_report()
    work148 = w148.build_work148_colored_p4_report()
    natives = (
        w173.factor_q4_carrier(),
        *(w173.occurrence_carrier(m) for m in range(1, 5)),
        w173.colored_carrier(work144.disjoint_product.colored_complex),
        w173.colored_carrier(work144.coupled_triangle.colored_complex),
        w173.colored_carrier(work148.coarse.colored_complex),
        w173.colored_carrier(work148.fine.colored_complex),
    )
    subdivisions = tuple(w173.staircase_subdivision(row) for row in natives)
    work141 = w141.build_work141_unit_operation_geometry_report()
    work171 = w171.build_work171_permutohedral_witness_report()
    work174 = w174.build_work174_witnessed_route_cech_report()
    witness = (
        work171.generic_face_vectors,
        work174.primary[0].witnessed.unordered_edge_count,
        work171.factor_fiber.edge_count,
        work174.primary[4].witnessed.unordered_edge_count,
        work171.occurrence[3].swap_edge_count,
        tuple(row.forward_missing_triangle_count
              for row in work141.occurrence.arities),
        len(work141.occurrence.arities[3].open_four_shells),
        work171.no_cube_control.route_graph_cycle_rank,
        work171.no_cube_control.admitted_permutohedral_2cell_count,
    )
    return of._seal(CleanGeometryReview(
        REVIEW_IDENTIFIER + "/clean", SOURCE_PINS, False, _generic_rows(),
        tuple(_carrier_row(row) for row in natives),
        (_mod2_betti(natives[3]), _mod2_betti(subdivisions[3])),
        (_mod2_betti(natives[4]), _mod2_betti(subdivisions[4])),
        witness, 0, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, CleanGeometryReview)
        and review.identifier == REVIEW_IDENTIFIER + "/clean"
        and review.source_pins == SOURCE_PINS and _pins_valid(review.source_pins)
        and not review.production_imported
        and (not EXPECTED_CLEAN_DIGEST or review.digest == EXPECTED_CLEAN_DIGEST)
        and review.generic_rows == (
            (0, 1, 1, 0, 0, (1,), (), 0, 0),
            (1, 2, 1, 0, 2, (1,), (), 0, 0),
            (2, 4, 2, 1, 4, (2, 1), ((1, 1),), 0, 0),
            (3, 8, 6, 6, 12, (6, 6, 1), ((1, 6), (2, 6), (3, 3)), 9, 0),
            (4, 16, 24, 36, 48, (24, 36, 14, 1),
             ((1, 36), (2, 60), (3, 72), (4, 60), (5, 36), (6, 12)), 240, 0),
        )
        and len(review.carrier_rows) == 9
        and sum(row[4] for row in review.carrier_rows) == 0
        and sum(row[5] for row in review.carrier_rows) == 28
        and all(row[6] == row[7] for row in review.carrier_rows)
        and review.carrier_rows[0][8:] == (
            (64, 160, 144, 56, 8), (130, 460, 666, 456, 120),
        )
        and review.p3_mod2_betti == ((1, 0, 1), (1, 0, 1))
        and review.p4_mod2_betti == ((1, 0, 1, 1), (1, 0, 1, 1))
        and review.witness_row == (
            ((1,), (1,), (2, 1), (6, 6, 1), (24, 36, 14, 1)),
            276, 36, 273, 129, (0, 0, 1, 10), 3, 1, 0,
        )
        and review.reconstruction_failures == 0
    ))


def _comparison(name: str, clean: object, public: object) -> PublicComparison:
    return of._seal(PublicComparison(name, clean, public, clean == public, ""))


def _comparison_digest(rows: tuple[PublicComparison, ...]) -> str:
    import hashlib
    return hashlib.sha256(repr(
        tuple((row.name, row.matches) for row in rows)
    ).encode("ascii")).hexdigest()


def review_public_artifacts(clean: CleanGeometryReview | None = None
                            ) -> Work176GeometryReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise ValueError("invalid Work-176 clean review")
    from . import route_dual_hodge_geometry as public
    report = public.build_work176_route_dual_hodge_geometry_report()
    public_generic = tuple((
        row.dimension, row.corner_count, row.route_count,
        row.internal_facet_count, row.boundary_facet_count,
        row.dual_face_vector, row.kendall_unordered_distance_census,
        row.cech_extra_edge_count_over_dual_graph,
        row.shared_facet_iff_adjacent_swap_failures,
    ) for row in report.orthoschemes)
    public_carriers = tuple((
        row.native_ranks, row.subdivision_ranks, row.route_top_simplex_count,
        row.dual_graph_edge_count, row.subdivision_gram_failures,
        row.subdivision_hodge_intertwining_failures,
        row.native_hodge_nullities, row.subdivision_hodge_nullities,
        row.native_laplacian_traces, row.subdivision_laplacian_traces,
    ) for row in report.carriers)
    boundary = report.witness_boundary
    public_witness = (
        boundary.generic_dual_face_vectors,
        boundary.factor_witnessed_cech_edges, boundary.factor_dual_graph_edges,
        boundary.occurrence_p4_witnessed_cech_edges,
        boundary.occurrence_p4_dual_graph_edges,
        boundary.occurrence_forward_missing_triangles,
        boundary.occurrence_p4_open_four_shells,
        boundary.no_cube_control_open_hexagon_cycle_rank,
        boundary.no_cube_control_filled_dual_cell_count,
    )
    comparisons = (
        _comparison("generic orthoschemes", clean.generic_rows, public_generic),
        _comparison("carrier geometry", clean.carrier_rows, public_carriers),
        _comparison("P3 mod2", clean.p3_mod2_betti, (
            report.torsion.p3_native_mod2_betti,
            report.torsion.p3_subdivision_mod2_betti,
        )),
        _comparison("P4 mod2", clean.p4_mod2_betti, (
            report.torsion.p4_native_mod2_betti,
            report.torsion.p4_subdivision_mod2_betti,
        )),
        _comparison("witness boundary", clean.witness_row, public_witness),
        _comparison("gram totals", sum(row[4] for row in clean.carrier_rows),
                    report.subdivision_gram_failure_count),
        _comparison("Hodge totals", sum(row[5] for row in clean.carrier_rows),
                    report.hodge_intertwining_failure_count),
        _comparison("route simplex total", sum(row[2] for row in clean.carrier_rows),
                    report.route_simplex_bijection_count),
    )
    import hashlib
    source_hash = hashlib.sha256(
        (_root() / "apoly/route_dual_hodge_geometry.py").read_bytes()
    ).hexdigest()
    public_digest = _comparison_digest(comparisons)
    return of._seal(Work176GeometryReview(
        REVIEW_IDENTIFIER, clean, report.identifier, report.digest, source_hash,
        comparisons, len(comparisons), sum(not row.matches for row in comparisons),
        len(public.focused_attacks(report)),
        sum(not value for value in public.focused_attacks(report)),
        public_digest, "",
    ))


def verify_work176_geometry_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, Work176GeometryReview)
        and review.identifier == REVIEW_IDENTIFIER
        and verify_clean_room_review(review.clean)
        and review.production_identifier
            == "Coh_poly/work176-route-dual-hodge-geometry/v1"
        and len(review.production_source_hash) == 64
        and review.comparison_count == 8 and len(review.comparisons) == 8
        and review.comparison_failures == 0
        and all(of._seal_valid(row, PublicComparison) and row.matches
                for row in review.comparisons)
        and review.production_attack_count == 10
        and review.production_attack_failures == 0
        and review.public_digest == _comparison_digest(review.comparisons)
        and (not EXPECTED_PUBLIC_DIGEST or review.public_digest == EXPECTED_PUBLIC_DIGEST)
        and (not EXPECTED_COMBINED_DIGEST or review.digest == EXPECTED_COMBINED_DIGEST)
    ))


def focused_attacks(review: Work176GeometryReview) -> tuple[bool, ...]:
    mutations = (
        replace(review, clean=replace(review.clean, production_imported=True)),
        replace(review, clean=replace(review.clean, generic_rows=review.clean.generic_rows[:-1])),
        replace(review, clean=replace(review.clean, p4_mod2_betti=((1, 0, 0, 0),) * 2)),
        replace(review, comparisons=review.comparisons[:-1]),
        replace(review, comparison_failures=1),
        replace(review, production_attack_failures=1),
        replace(review, public_digest="0" * 64),
    )
    return tuple(not verify_work176_geometry_review(of._seal(row))
                 for row in mutations)


def self_check() -> Work176GeometryReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid Work-176 clean review")
    report = review_public_artifacts(clean)
    if not verify_work176_geometry_review(report):
        raise AssertionError("invalid Work-176 public review")
    if not all(focused_attacks(report)):
        raise AssertionError("Work-176 review attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print("clean", frozen.clean.digest)
    print("public", frozen.public_digest)
    print("combined", frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
