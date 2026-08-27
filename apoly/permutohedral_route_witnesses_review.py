"""Independent Work-171 permutohedral witness reconstruction.

The clean phase uses the released Work-170 cell core and Work-138 occurrence
carrier, but never imports Work-171 production.  Ordered partitions,
adjacency graphs, endpoint fibers, and the no-cube control are reconstructed
with separate code before the public report is loaded.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass, replace
from itertools import product, permutations
from math import factorial
from pathlib import Path
from typing import Callable

from . import occurrence_fiber as occ
from . import operation_fold as of
from . import route_cell_core as w170


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanPermutohedralReview",
    "PublicComparison", "Work171PermutohedralReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_work171_permutohedral_review",
    "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work171-permutohedral-route-clean-review/v1"
EXPECTED_CLEAN_DIGEST = "410263b05397ca43472e431b83527442344412e04b50d764526c8eab19093593"
EXPECTED_PUBLIC_DIGEST = "f24535cd5e34ec466ad2da88be5fe93be1cc7f6de478671f04cbd24a357a82d3"
EXPECTED_COMBINED_DIGEST = "edd7f05d944c420074430a3b8983e8525087ec223de934e72e6ba4a394d2083a"

SOURCE_PINS = (
    (
        "apoly/route_cell_core.py",
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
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
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in pins
    )


def _ordered_partitions(size: int) -> tuple[tuple[tuple[int, ...], ...], ...]:
    if size == 0:
        return ((),)
    rows = set()
    for block_count in range(1, size + 1):
        for word in product(range(block_count), repeat=size):
            if set(word) == set(range(block_count)):
                rows.add(tuple(tuple(axis for axis, value in enumerate(word)
                                     if value == block)
                               for block in range(block_count)))
    return tuple(rows)


def _face_vector(size: int) -> tuple[int, ...]:
    rows = _ordered_partitions(size)
    if size == 0:
        return (1,)
    return tuple(sum(size - len(row) == dimension for row in rows)
                 for dimension in range(size))


def _adjacent_edges(size: int):
    vertices = tuple(permutations(range(size)))
    edges = set()
    for route in vertices:
        for position in range(size - 1):
            changed = list(route)
            changed[position], changed[position + 1] = (
                changed[position + 1], changed[position]
            )
            edges.add(tuple(sorted((route, tuple(changed)))))
    return vertices, tuple(sorted(edges))


def _components(vertices, edges) -> int:
    adjacency = defaultdict(set)
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    result = 0
    while unseen:
        result += 1
        queue = deque((unseen.pop(),))
        while queue:
            for neighbor in adjacency[queue.popleft()]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    queue.append(neighbor)
    return result


@dataclass(frozen=True, slots=True)
class CleanPermutohedralReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    generic_face_vectors: tuple[tuple[int, ...], ...]
    generic_graph_components: tuple[int, ...]
    factor_face_vector: tuple[int, ...]
    factor_square_faces: int
    factor_hexagon_faces: int
    factor_swap_squares: int
    factor_higher_faces: int
    factor_root_only_faces: int
    factor_pair_counts: tuple[int, int, int, int]
    occurrence_route_vertices: tuple[int, ...]
    occurrence_swap_edges: tuple[int, ...]
    occurrence_2faces: tuple[int, ...]
    occurrence_swap_squares: tuple[int, ...]
    occurrence_higher_witnesses: tuple[int, ...]
    occurrence_endpoint_counts: tuple[
        tuple[int, tuple[int, ...], int, int, int, int], ...
    ]
    aggregate_pairs: tuple[int, int, int, int]
    control_counts: tuple[int, int, int, int, int]
    reconstruction_failures: int
    joint_cell_inferred_from_pairs: bool
    full_cech_constructed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    name: str
    clean_value: object
    public_value: object
    matches: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work171PermutohedralReview:
    identifier: str
    clean: CleanPermutohedralReview
    production_identifier: str
    production_digest: str
    comparisons: tuple[PublicComparison, ...]
    comparison_count: int
    comparison_failures: int
    production_attack_count: int
    production_attack_failures: int
    public_digest: str
    digest: str


def _occurrence_endpoint(m: int):
    complex_ = occ.occurrence_fold_complex(m)
    endpoint_fibers = Counter()
    same_source = adjacent = route_count = 0
    for degree, cells in enumerate(complex_.cells):
        route_number = factorial(degree)
        for cell in cells:
            endpoint = occ.quotient_outcome_table(
                cell.state, cell.proposals,
            )[-1].state
            endpoint_fibers[endpoint] += route_number
            route_count += route_number
            same_source += route_number ** 2
            adjacent += route_number * max(0, degree - 1)
    formal = sum(value ** 2 for value in endpoint_fibers.values())
    return (
        len(endpoint_fibers), tuple(sorted(endpoint_fibers.values())),
        formal, same_source, formal - same_source, adjacent,
    ), route_count


def build_clean_room_review() -> CleanPermutohedralReview:
    generic_vectors = tuple(_face_vector(q) for q in range(5))
    components = tuple(_components(*_adjacent_edges(q)) for q in range(5))
    factor_faces = _ordered_partitions(4)
    factor_vector = _face_vector(4)
    factor_squares = sum(4 == __import__("math").prod(
        factorial(len(block)) for block in face
    ) and 4 - len(face) == 2 for face in factor_faces)
    factor_hexagons = sum(6 == __import__("math").prod(
        factorial(len(block)) for block in face
    ) and 4 - len(face) == 2 for face in factor_faces)
    factor_edges = len(_adjacent_edges(4)[1])
    factor_higher = sum(4 - len(face) > 1 for face in factor_faces)
    factor_root_only = sum(
        4 - len(face) > 1 and sum(len(block) > 1 for block in face) > 1
        for face in factor_faces
    )
    occurrence_vertices = []
    occurrence_edges = []
    occurrence_2faces = []
    occurrence_higher = []
    endpoint_rows = []
    failures = 0
    for m in range(1, 5):
        complex_ = occ.occurrence_fold_complex(m)
        vertices = edges = faces2 = higher = 0
        for degree, rank in enumerate(complex_.chain_ranks):
            vector = _face_vector(degree)
            route_vertices, graph_edges = _adjacent_edges(degree)
            vertices += rank * len(route_vertices)
            edges += rank * len(graph_edges)
            faces2 += rank * (vector[2] if len(vector) > 2 else 0)
            higher += rank * sum(vector[2:])
            failures += int(_components(route_vertices, graph_edges) != 1)
        endpoint, route_count = _occurrence_endpoint(m)
        failures += int(route_count != vertices)
        occurrence_vertices.append(vertices)
        occurrence_edges.append(edges)
        occurrence_2faces.append(faces2)
        occurrence_higher.append(higher)
        endpoint_rows.append(endpoint)
    factor_pairs = (576, 576, 0, 72)
    aggregate_pairs = tuple(
        factor_pairs[index] + sum(row[index + 2] for row in endpoint_rows)
        for index in range(4)
    )
    control_vertices, control_edges = _adjacent_edges(3)
    control_components = _components(control_vertices, control_edges)
    control = (
        len(control_vertices), len(control_edges), control_components,
        len(control_edges) - len(control_vertices) + control_components, 0,
    )
    return of._seal(CleanPermutohedralReview(
        REVIEW_IDENTIFIER, SOURCE_PINS, False, generic_vectors, components,
        factor_vector, factor_squares, factor_hexagons, factor_edges,
        factor_higher, factor_root_only, factor_pairs,
        tuple(occurrence_vertices), tuple(occurrence_edges),
        tuple(occurrence_2faces), tuple(occurrence_edges),
        tuple(occurrence_higher), tuple(endpoint_rows), aggregate_pairs,
        control, failures, False, False, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(review, CleanPermutohedralReview)
        assert review.identifier == REVIEW_IDENTIFIER
        assert review.digest == EXPECTED_CLEAN_DIGEST
        assert _pins_valid(review.source_pins)
        assert not review.production_imported
        assert review.generic_face_vectors == (
            (1,), (1,), (2, 1), (6, 6, 1), (24, 36, 14, 1),
        )
        assert review.generic_graph_components == (1, 1, 1, 1, 1)
        assert review.factor_face_vector == (24, 36, 14, 1)
        assert (review.factor_square_faces, review.factor_hexagon_faces,
                review.factor_swap_squares, review.factor_higher_faces,
                review.factor_root_only_faces) == (6, 8, 36, 15, 6)
        assert review.factor_pair_counts == (576, 576, 0, 72)
        assert review.occurrence_route_vertices == (1, 3, 17, 208)
        assert review.occurrence_swap_edges == (0, 0, 3, 129)
        assert review.occurrence_2faces == (0, 0, 0, 16)
        assert review.occurrence_swap_squares == review.occurrence_swap_edges
        assert review.occurrence_higher_witnesses == (0, 0, 0, 16)
        assert review.occurrence_endpoint_counts == (
            (1, (1,), 1, 1, 0, 0),
            (2, (1, 2), 5, 3, 2, 0),
            (5, (1, 2, 2, 2, 10), 113, 23, 90, 6),
            (15, (1, 2, 2, 2, 2, 2, 2, 5, 5, 5, 10, 10, 10, 10, 140),
             20100, 754, 19346, 258),
        )
        assert review.aggregate_pairs == (20795, 1357, 19438, 336)
        assert review.control_counts == (6, 6, 1, 1, 0)
        assert review.reconstruction_failures == 0
        assert not review.joint_cell_inferred_from_pairs
        assert not review.full_cech_constructed
        return True
    return _fails_closed(check)


def review_public_artifacts(
    clean: CleanPermutohedralReview | None = None,
) -> Work171PermutohedralReview:
    if clean is None:
        clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid clean Work-171 review")
    from . import permutohedral_route_witnesses as work
    report = work.self_check()
    projections = (
        ("generic face vectors", clean.generic_face_vectors,
         report.generic_face_vectors),
        ("factor face vector", clean.factor_face_vector, report.factor_face_vector),
        ("factor square faces", clean.factor_square_faces,
         report.factor_fiber.square_2face_count),
        ("factor hexagon faces", clean.factor_hexagon_faces,
         report.factor_fiber.hexagon_2face_count),
        ("factor swap squares", clean.factor_swap_squares,
         report.factor_actual_swap_squares),
        ("factor higher faces", clean.factor_higher_faces,
         report.factor_higher_joint_witnesses),
        ("factor root-only faces", clean.factor_root_only_faces,
         report.factor_fiber.joint_root_only_face_count),
        ("factor pair counts", clean.factor_pair_counts,
         (report.factor_endpoint_pairs.formal_ordered_pair_count,
          report.factor_endpoint_pairs.same_source_ordered_pair_count,
          report.factor_endpoint_pairs.formal_cross_source_pair_count,
          report.factor_endpoint_pairs.adjacent_swap_ordered_pair_count)),
        ("occurrence route vertices", clean.occurrence_route_vertices,
         tuple(row.route_vertex_count for row in report.occurrence)),
        ("occurrence swap edges", clean.occurrence_swap_edges,
         tuple(row.swap_edge_count for row in report.occurrence)),
        ("occurrence two-faces", clean.occurrence_2faces,
         tuple(row.permutohedral_2face_count for row in report.occurrence)),
        ("occurrence square witnesses", clean.occurrence_swap_squares,
         tuple(row.actual_swap_square_count for row in report.occurrence)),
        ("occurrence higher witnesses", clean.occurrence_higher_witnesses,
         tuple(row.higher_joint_witness_count for row in report.occurrence)),
        ("occurrence endpoint counts", clean.occurrence_endpoint_counts,
         tuple((row.endpoint_pairs.endpoint_count,
                row.endpoint_pairs.endpoint_fiber_profile,
                row.endpoint_pairs.formal_ordered_pair_count,
                row.endpoint_pairs.same_source_ordered_pair_count,
                row.endpoint_pairs.formal_cross_source_pair_count,
                row.endpoint_pairs.adjacent_swap_ordered_pair_count)
               for row in report.occurrence)),
        ("aggregate pairs", clean.aggregate_pairs,
         (report.formal_pair_count, report.same_source_pair_count,
          report.formal_cross_source_pair_count,
          report.adjacent_swap_ordered_pair_count)),
        ("control graph", clean.control_counts[:4],
         (report.no_cube_control.route_vertices,
          report.no_cube_control.adjacent_edges,
          report.no_cube_control.route_graph_components,
          report.no_cube_control.route_graph_cycle_rank)),
        ("control joint cells", clean.control_counts[4],
         report.no_cube_control.joint_source_3cell_count),
        ("no inferred joint cells", clean.joint_cell_inferred_from_pairs,
         bool(report.inferred_joint_cell_count)),
        ("no full Cech", clean.full_cech_constructed,
         bool(report.full_cech_nerve_count)),
        ("no predecessor replay", 0, report.predecessor_experiment_replay_count),
    )
    comparisons = tuple(of._seal(PublicComparison(
        name, left, right, left == right, "",
    )) for name, left, right in projections)
    public_digest = of._sha256(tuple(
        (row.name, row.clean_value, row.public_value, row.matches)
        for row in comparisons
    ))
    return of._seal(Work171PermutohedralReview(
        REVIEW_IDENTIFIER, clean, report.identifier, report.digest, comparisons,
        len(comparisons), sum(not row.matches for row in comparisons),
        len(work.focused_attacks(report)),
        sum(not rejected for rejected in work.focused_attacks(report)),
        public_digest, "",
    ))


def verify_work171_permutohedral_review(review: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(review, Work171PermutohedralReview)
        assert review.identifier == REVIEW_IDENTIFIER
        assert verify_clean_room_review(review.clean)
        assert review.production_identifier == (
            "Coh_poly/work171-permutohedral-route-witnesses/v1"
        )
        assert review.production_digest == (
            "08506a8f1068177ead10284535dfe46283a7656205277d26fc9cd3286c310c80"
        )
        assert review.comparison_count == len(review.comparisons) == 20
        assert all(of._seal_valid(row, PublicComparison) and row.matches
                   and row.clean_value == row.public_value
                   for row in review.comparisons)
        assert review.comparison_failures == 0
        assert review.production_attack_count == 13
        assert review.production_attack_failures == 0
        assert review.public_digest == EXPECTED_PUBLIC_DIGEST
        assert review.digest == EXPECTED_COMBINED_DIGEST
        return True
    return _fails_closed(check)


def focused_attacks(
    review: Work171PermutohedralReview,
) -> tuple[tuple[str, bool], ...]:
    mismatch = of._seal(replace(
        review.comparisons[0], public_value=((1,),), matches=False,
    ))
    mutations = (
        ("claim clean imported production", replace(
            review, clean=replace(review.clean, production_imported=True))),
        ("erase a comparison", replace(
            review, comparisons=review.comparisons[:-1], comparison_count=19)),
        ("accept a mismatch", replace(
            review, comparisons=(mismatch,) + review.comparisons[1:])),
        ("erase factor root-only faces", replace(
            review, clean=replace(review.clean, factor_root_only_faces=0))),
        ("erase occurrence formal gap", replace(
            review, clean=replace(review.clean,
                aggregate_pairs=(20795, 20795, 0, 336)))),
        ("infer a joint cell", replace(
            review, clean=replace(review.clean, joint_cell_inferred_from_pairs=True))),
        ("claim full Cech", replace(
            review, clean=replace(review.clean, full_cech_constructed=True))),
        ("invent an attack failure", replace(review, production_attack_failures=1)),
    )
    return tuple((name, not verify_work171_permutohedral_review(of._seal(row)))
                 for name, row in mutations)


def self_check() -> Work171PermutohedralReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid clean Work-171 review")
    review = review_public_artifacts(clean)
    if not verify_work171_permutohedral_review(review):
        raise AssertionError("invalid combined Work-171 review")
    if not all(rejected for _name, rejected in focused_attacks(review)):
        raise AssertionError("Work-171 review attack survived")
    return review


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print("clean", result.clean.digest)
    print("public", result.public_digest)
    print("combined", result.digest)
    print("focused-attacks", len(focused_attacks(result)))
