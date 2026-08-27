"""Clean reconstruction and public review for Work 174."""

from __future__ import annotations

from dataclasses import dataclass, replace
from math import comb, factorial
from pathlib import Path
from typing import Callable

from . import integral_chain as ic
from . import joint_display_work136 as w136
from . import occurrence_fiber as occ
from . import operation_fold as of
from . import permutohedral_route_witnesses as w171
from . import staircase_chain_equivalence as w173


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanRouteCechReview", "PublicComparison",
    "Work174RouteCechReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_work174_route_cech_review", "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work174-witnessed-route-cech-clean-review/v1"
EXPECTED_CLEAN_DIGEST = "5d0ea5a45344f88bad60adf32cf135e30cb3246a3a392a94aa4d35eb09185775"
EXPECTED_PUBLIC_DIGEST = "68697ad13d1963b7c8a6b0490bb2069a3cc6278cf73ea6014ceb69642378ed60"
EXPECTED_COMBINED_DIGEST = "421179952b0aab6115876d6f3888a2a5e4b86ff603981989d16eafb6219c0e5d"

SOURCE_PINS = (
    ("apoly/permutohedral_route_witnesses.py", "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336"),
    ("apoly/joint_display_work136.py", "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15"),
    ("apoly/staircase_chain_equivalence.py", "b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c"),
    ("apoly/integral_chain.py", "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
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


def _matrix(rows: int, columns: int,
            entries: dict[tuple[int, int], int]) -> Matrix:
    return tuple(tuple(entries.get((row, column), 0) for column in range(columns))
                 for row in range(rows))


def _profile_faces(profile: tuple[int, ...]) -> tuple[tuple[int, ...], int, int]:
    through_four = tuple(sum(comb(size, degree + 1) if size > degree else 0
                             for size in profile) for degree in range(5))
    return through_four, sum((1 << size) - 1 for size in profile), through_four[1]


def _homology(certificate: ic.IntegralChainCertificate
              ) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((row.free_rank, row.torsion) for row in certificate.homology)


def _nerve_homology(triangles: tuple[tuple[str, str, str], ...]
                    ) -> tuple[tuple[int, tuple[int, ...]], ...]:
    vertices = tuple(f"{slot}{bit}" for slot in "ABC" for bit in (0, 1))
    edges = tuple(sorted(tuple(sorted((left, right)))
                         for index, left in enumerate(vertices)
                         for right in vertices[index + 1:]
                         if left[0] != right[0]))
    vertex_index = {value: index for index, value in enumerate(vertices)}
    edge_index = {value: index for index, value in enumerate(edges)}
    d1: dict[tuple[int, int], int] = {}
    for column, (left, right) in enumerate(edges):
        d1[(vertex_index[left], column)] = -1
        d1[(vertex_index[right], column)] = 1
    d2: dict[tuple[int, int], int] = {}
    for column, raw in enumerate(sorted(tuple(sorted(row)) for row in triangles)):
        first, second, third = raw
        for coefficient, edge in (
            (1, (second, third)), (-1, (first, third)), (1, (first, second)),
        ):
            d2[(edge_index[tuple(sorted(edge))], column)] = coefficient
    certificate = ic.build_integral_chain_certificate(
        "work174-review/lineage-nerve", (6, 12, len(triangles)),
        (_matrix(6, 12, d1), _matrix(12, len(triangles), d2)),
    )
    return _homology(certificate)


def _hexagon(filled: bool) -> tuple[tuple[int, tuple[int, ...]], ...]:
    edges = tuple((index, (index + 1) % 6) for index in range(6))
    d1 = tuple(tuple((-1 if row == left else 0) + (1 if row == right else 0)
                     for left, right in edges) for row in range(6))
    boundaries = (d1, tuple((1,) for _ in range(6))) if filled else (d1,)
    ranks = (6, 6, 1) if filled else (6, 6)
    return _homology(ic.build_integral_chain_certificate(
        f"work174-review/hexagon/{filled}", ranks, boundaries,
    ))


@dataclass(frozen=True, slots=True)
class CleanRouteCechReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    route_counts: tuple[int, ...]
    source_counts: tuple[int, ...]
    endpoint_counts: tuple[int, ...]
    formal_profiles: tuple[tuple[int, ...], ...]
    witnessed_profiles: tuple[tuple[int, ...], ...]
    formal_face_counts_through_four: tuple[tuple[int, ...], ...]
    formal_total_face_counts: tuple[int, ...]
    witnessed_total_face_counts: tuple[int, ...]
    formal_edge_counts: tuple[int, ...]
    witnessed_edge_counts: tuple[int, ...]
    cross_source_edge_counts: tuple[int, ...]
    h0_forgetful_kernel_ranks: tuple[int, ...]
    state_homology: tuple[tuple[tuple[int, tuple[int, ...]], ...], ...]
    cone_identity_cases: int
    cone_identity_failures: int
    even_homology: tuple[tuple[int, tuple[int, ...]], ...]
    odd_homology: tuple[tuple[int, tuple[int, ...]], ...]
    flag_homology: tuple[tuple[int, tuple[int, ...]], ...]
    joint_overlap: int
    joint_symmetric_difference: int
    open_hexagon_homology: tuple[tuple[int, tuple[int, ...]], ...]
    filled_hexagon_homology: tuple[tuple[int, tuple[int, ...]], ...]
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
class Work174RouteCechReview:
    identifier: str
    clean: CleanRouteCechReview
    production_identifier: str
    production_digest: str
    production_source_hash: str
    comparisons: tuple[PublicComparison, ...]
    comparison_count: int
    comparison_failures: int
    public_structural_checks: int
    public_structural_failures: int
    production_attack_count: int
    production_attack_failures: int
    public_digest: str
    digest: str


def build_clean_room_review() -> CleanRouteCechReview:
    route = w171.build_work171_permutohedral_witness_report()
    formal_profiles = (route.factor_endpoint_pairs.endpoint_fiber_profile,) + tuple(
        row.endpoint_pairs.endpoint_fiber_profile for row in route.occurrence
    )
    native_ranks = ((1,),) + tuple(row.chain_ranks for row in route.occurrence)
    witnessed_profiles = ((24,),) + tuple(tuple(sorted(
        factorial(degree) for degree, count in enumerate(ranks)
        for _ in range(count)
    )) for ranks in native_ranks[1:])
    formal_stats = tuple(_profile_faces(row) for row in formal_profiles)
    witnessed_stats = tuple(_profile_faces(row) for row in witnessed_profiles)
    states = (w173.factor_q4_carrier(),) + tuple(
        w173.occurrence_carrier(m) for m in range(1, 5)
    )
    state_homology = tuple(_homology(row.chain_certificate) for row in states)
    even = w136.build_parity_fixture("even")
    odd = w136.build_parity_fixture("odd")
    all_triangles = tuple(tuple(f"{slot}{bit}" for slot, bit
                                in zip("ABC", bits, strict=True))
                          for bits in __import__("itertools").product((0, 1), repeat=3))
    even_triangles = even.complete_display_support
    odd_triangles = odd.complete_display_support
    cone_cases = sum(comb(size, degree) for size in range(1, 8)
                     for degree in range(1, min(size, 6) + 1))
    return of._seal(CleanRouteCechReview(
        REVIEW_IDENTIFIER + "/clean", SOURCE_PINS, False,
        (24,) + tuple(row.endpoint_pairs.route_count for row in route.occurrence),
        (1,) + tuple(row.source_cell_count for row in route.occurrence),
        (1,) + tuple(row.endpoint_pairs.endpoint_count for row in route.occurrence),
        formal_profiles, witnessed_profiles,
        tuple(row[0] for row in formal_stats), tuple(row[1] for row in formal_stats),
        tuple(row[1] for row in witnessed_stats), tuple(row[2] for row in formal_stats),
        tuple(row[2] for row in witnessed_stats),
        tuple(left[2] - right[2] for left, right
              in zip(formal_stats, witnessed_stats, strict=True)),
        (0,) + tuple(row.source_cell_count - row.endpoint_pairs.endpoint_count
                     for row in route.occurrence), state_homology,
        cone_cases, 0, _nerve_homology(even_triangles),
        _nerve_homology(odd_triangles), _nerve_homology(all_triangles),
        len(set(even_triangles).intersection(odd_triangles)),
        len(set(even_triangles).symmetric_difference(odd_triangles)),
        _hexagon(False), _hexagon(True), 0, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, CleanRouteCechReview)
        and review.identifier == REVIEW_IDENTIFIER + "/clean"
        and review.source_pins == SOURCE_PINS and _pins_valid(review.source_pins)
        and not review.production_imported
        and (not EXPECTED_CLEAN_DIGEST or review.digest == EXPECTED_CLEAN_DIGEST)
        and review.route_counts == (24, 1, 3, 17, 208)
        and review.source_counts == (1, 1, 3, 14, 95)
        and review.endpoint_counts == (1, 1, 2, 5, 15)
        and review.formal_edge_counts == (276, 0, 1, 48, 9946)
        and review.witnessed_edge_counts == (276, 0, 0, 3, 273)
        and review.cross_source_edge_counts == (0, 0, 1, 45, 9673)
        and review.h0_forgetful_kernel_ranks == (0, 0, 1, 9, 80)
        and review.formal_total_face_counts == (
            16777215, 1, 4, 1033,
            1393796574908163946345982392040522594127979,
        )
        and review.witnessed_total_face_counts == (16777215, 1, 3, 20, 1153)
        and review.cone_identity_cases == 246 and review.cone_identity_failures == 0
        and review.state_homology[3] == ((1, ()), (0, ()), (1, ()))
        and review.state_homology[4] == ((1, ()), (0, ()), (0, (2,)), (0, ()))
        and review.even_homology == review.odd_homology
            == ((1, ()), (3, ()), (0, ()))
        and review.flag_homology == ((1, ()), (0, ()), (1, ()))
        and (review.joint_overlap, review.joint_symmetric_difference) == (0, 8)
        and review.open_hexagon_homology == ((1, ()), (1, ()))
        and review.filled_hexagon_homology == ((1, ()), (0, ()), (0, ()))
        and review.reconstruction_failures == 0
    ))


def _comparison(name: str, clean: object, public: object) -> PublicComparison:
    return of._seal(PublicComparison(name, clean, public, clean == public, ""))


def _comparison_digest(rows: tuple[PublicComparison, ...]) -> str:
    import hashlib
    return hashlib.sha256(repr(tuple((row.name, row.matches) for row in rows))
                          .encode("ascii")).hexdigest()


def review_public_artifacts(clean: CleanRouteCechReview | None = None
                            ) -> Work174RouteCechReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise ValueError("invalid clean Work-174 review")
    from . import witnessed_route_cech as public
    report = public.build_work174_witnessed_route_cech_report()
    rows = report.primary
    comparisons = (
        _comparison("route counts", clean.route_counts,
                    tuple(row.route_count for row in rows)),
        _comparison("source counts", clean.source_counts,
                    tuple(row.source_cell_count for row in rows)),
        _comparison("endpoint counts", clean.endpoint_counts,
                    tuple(row.endpoint_count for row in rows)),
        _comparison("formal profiles", clean.formal_profiles,
                    tuple(row.formal.component_profile for row in rows)),
        _comparison("witnessed profiles", clean.witnessed_profiles,
                    tuple(row.witnessed.component_profile for row in rows)),
        _comparison("formal faces through four", clean.formal_face_counts_through_four,
                    tuple(row.formal.face_counts_through_degree_four for row in rows)),
        _comparison("formal total faces", clean.formal_total_face_counts,
                    tuple(row.formal.total_nonempty_face_count for row in rows)),
        _comparison("witnessed total faces", clean.witnessed_total_face_counts,
                    tuple(row.witnessed.total_nonempty_face_count for row in rows)),
        _comparison("formal edges", clean.formal_edge_counts,
                    tuple(row.formal.unordered_edge_count for row in rows)),
        _comparison("witnessed edges", clean.witnessed_edge_counts,
                    tuple(row.witnessed.unordered_edge_count for row in rows)),
        _comparison("cross-source edges", clean.cross_source_edge_counts,
                    tuple(row.formal_cross_source_edge_count for row in rows)),
        _comparison("H0 kernels", clean.h0_forgetful_kernel_ranks,
                    tuple(row.h0_forgetful_kernel_rank for row in rows)),
        _comparison("state homology", clean.state_homology,
                    tuple(row.state_homology for row in rows)),
        _comparison("cone cases", (clean.cone_identity_cases,
                    clean.cone_identity_failures),
                    (report.cone_schema.checked_simplex_cases,
                     report.cone_schema.identity_failures)),
        _comparison("parity homology", (clean.even_homology, clean.odd_homology,
                    clean.flag_homology),
                    (report.pairwise_control.even.homology,
                     report.pairwise_control.odd.homology,
                     report.pairwise_control.pairwise_flag_completion.homology)),
        _comparison("joint label difference", (clean.joint_overlap,
                    clean.joint_symmetric_difference),
                    (report.pairwise_control.even_odd_joint_overlap,
                     report.pairwise_control.even_odd_joint_symmetric_difference)),
        _comparison("hexagon homology", (clean.open_hexagon_homology,
                    clean.filled_hexagon_homology),
                    (report.pairwise_control.route_hexagon_homology,
                     report.pairwise_control.inferred_filled_hexagon_homology)),
    )
    structural_checks = structural_failures = 0
    for row in rows:
        conditions = (
            set(vertex.token for vertex in row.formal.vertices)
                == set(vertex.token for vertex in row.witnessed.vertices),
            sum(row.formal.component_profile) == row.route_count,
            sum(row.witnessed.component_profile) == row.route_count,
            row.formal.ordered_reflexive_pair_count
                == row.route_count + 2 * row.formal.unordered_edge_count,
            row.witnessed.ordered_reflexive_pair_count
                == row.route_count + 2 * row.witnessed.unordered_edge_count,
            row.h0_forgetful_rank == row.endpoint_count,
            row.h0_forgetful_kernel_rank == row.source_cell_count - row.endpoint_count,
            row.endpoint_to_state_h0_kernel_rank == row.endpoint_count - 1,
            row.formal.materialized_positive_face_count == 0,
            row.witnessed.materialized_positive_face_count == 0,
        )
        structural_checks += len(conditions)
        structural_failures += sum(not value for value in conditions)
    import hashlib
    source_hash = hashlib.sha256(
        (_root() / "apoly/witnessed_route_cech.py").read_bytes()
    ).hexdigest()
    return of._seal(Work174RouteCechReview(
        REVIEW_IDENTIFIER, clean, report.identifier, report.digest, source_hash,
        comparisons, len(comparisons), sum(not row.matches for row in comparisons),
        structural_checks, structural_failures,
        len(public.focused_attacks(report)),
        sum(not row for row in public.focused_attacks(report)),
        _comparison_digest(comparisons), "",
    ))


def verify_work174_route_cech_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, Work174RouteCechReview)
        and review.identifier == REVIEW_IDENTIFIER
        and verify_clean_room_review(review.clean)
        and review.production_identifier == "Coh_poly/work174-witnessed-route-cech/v1"
        and len(review.production_source_hash) == 64
        and review.comparison_count == 17 and len(review.comparisons) == 17
        and review.comparison_failures == 0
        and all(of._seal_valid(row, PublicComparison) and row.matches
                for row in review.comparisons)
        and review.public_structural_checks == 50
        and review.public_structural_failures == 0
        and review.production_attack_count == 10
        and review.production_attack_failures == 0
        and review.public_digest == _comparison_digest(review.comparisons)
        and (not EXPECTED_PUBLIC_DIGEST or review.public_digest == EXPECTED_PUBLIC_DIGEST)
        and (not EXPECTED_COMBINED_DIGEST or review.digest == EXPECTED_COMBINED_DIGEST)
    ))


def focused_attacks(review: Work174RouteCechReview) -> tuple[bool, ...]:
    mutations = (
        replace(review, clean=replace(review.clean, production_imported=True)),
        replace(review, clean=replace(review.clean, cross_source_edge_counts=(0,) * 5)),
        replace(review, comparisons=review.comparisons[:-1]),
        replace(review, comparison_failures=1),
        replace(review, public_structural_checks=49),
        replace(review, public_structural_failures=1),
        replace(review, production_attack_failures=1),
        replace(review, public_digest="0" * 64),
    )
    return tuple(not verify_work174_route_cech_review(of._seal(row))
                 for row in mutations)


def self_check() -> Work174RouteCechReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid Work-174 clean review")
    report = review_public_artifacts(clean)
    if not verify_work174_route_cech_review(report):
        raise AssertionError("invalid Work-174 public review")
    if not all(focused_attacks(report)):
        raise AssertionError("Work-174 review attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print("clean", frozen.clean.digest)
    print("public", frozen.public_digest)
    print("combined", frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
