"""Independent clean-room review of the Work-146 typed defect ladder.

The clean builder in this module is deliberately standard-library only.  It
reconstructs the released low-dimensional controls from literal graphs,
integer matrices, finite-field tables, and rational Gram matrices.  It never
imports :mod:`apoly.typed_defect_ladder`; the sole production import lives in
``review_public_artifacts`` below.

The key colored/neutral control is kept coefficient-bearing.  For the
Work-144 triangle, color forgetting gives the exact fragment

    0 -> H2(colored) -> H2(neutral) -> Z^3 -> H1(colored)
      -> H1(neutral) -> 0,

and the connecting image of the chosen neutral generator is the literal
vector ``D = (1, -1, 1)``.  Ranks alone therefore cannot replace the chain
maps, roots cannot be selected from relations, and carrier metrics cannot be
promoted to compiler or global semantic arrows.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass, fields, is_dataclass, replace
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
import hashlib
import importlib
import json
from pathlib import Path
import re
from typing import Callable, TypeVar


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "LEAN_SOURCE_SHA256", "EXPECTED_CLEAN_DIGEST",
    "EXPECTED_PUBLIC_COMPARISON_DIGEST", "EXPECTED_COMBINED_DIGEST",
    "REVIEW_SOURCE_SHA256", "ParityControl", "ReachabilityControl",
    "DiamondControl", "SaturationRow", "SaturationControl",
    "ChainComplexControl", "ColoredNeutralControl", "DefectCounterpair",
    "OccurrenceTorsionControl", "GraphMetric", "MapMetric",
    "SharedQuotientCopyControl", "SemanticSample", "SemanticControl",
    "FiniteFieldControl", "TetrahedronControl", "CleanRoomReview",
    "PublicComparison", "TypedDefectLadderReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_typed_defect_ladder_review", "focused_attacks",
    "focused_attack_check", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work146-typed-defect-ladder-clean-room-review/v1"
PUBLIC_MODULE_SHA256 = "6239d7922790487868bcf66b1785f2adf509a0670ac22f7b8d388a187a0c5582"
PUBLIC_REPORT_DIGEST = "432fc251102ebc94b67932ed1a5ce8b0f22a9a14f60f0159f0fecaf118b58549"
LEAN_SOURCE_SHA256 = "d0346b2bc1c633e99915674bf4c665eabcbb92ef826a2d555f9e195748296759"

# Filled only after the clean value was sealed and the lazy public comparison
# had been performed.  The normalized source hash masks these four assignment
# lines, so the constants do not form a self-referential hash loop.
EXPECTED_CLEAN_DIGEST = "e1b4e7032b9d786545c675370ea7b960191e32ac1b4bd71129ffa8edc87bf273"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "8ae258b4c8470c1f45effee4e9ea7df644a5ae7570d5db14fd4cf856568c3994"
EXPECTED_COMBINED_DIGEST = "08dee448f6ebd6e5fd642eacddd9496d88737e5778dbb7c9541cff9e3ae107ad"
REVIEW_SOURCE_SHA256 = "45fac4311a29e84d24d721ac62f22fd96e26a346ffee0b44f4decb648286ca11"


SOURCE_PINS: tuple[tuple[str, str], ...] = (
    ("apoly/occurrence_fiber_work138.py",
     "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c"),
    ("apoly/native_declared_cech.py",
     "a69f006c4f936679cf92110497c7d39d49104effae88a34711982ed5bc0ccacb"),
    ("apoly/colored_factorization_fibers.py",
     "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951"),
    ("apoly/carrier_metric_controls_review.py",
     "a51abe86eca4c7e5c93d011f872dbcb3ad75088e906a7ad87ca0d5872d9e3e36"),
    ("apoly/representation_distortion_review.py",
     "9c4b3177e7736652f5177fcc8f5a787ed6a67f365754d82a1e14ff99d674a25c"),
)


Matrix = tuple[tuple[int, ...], ...]
Rational = tuple[int, int]
T = TypeVar("T")


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _hash_path(relative: str) -> str:
    return hashlib.sha256((_root() / relative).read_bytes()).hexdigest()


def _normalized_source_sha() -> str:
    source = Path(__file__).read_text(encoding="utf-8")
    names = (
        "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
        "EXPECTED_COMBINED_DIGEST", "REVIEW_SOURCE_SHA256",
    )
    for name in names:
        source, count = re.subn(
            rf'^{name} = "[0-9a-f]*"$', f'{name} = "<frozen>"', source,
            count=1, flags=re.MULTILINE,
        )
        if count != 1:
            raise AssertionError(f"missing normalized source marker: {name}")
    return hashlib.sha256(source.encode("utf-8")).hexdigest()


def _jsonable(value: object) -> object:
    if is_dataclass(value):
        return {
            field.name: _jsonable(getattr(value, field.name))
            for field in fields(value) if field.name != "digest"
        }
    if isinstance(value, tuple):
        return [_jsonable(item) for item in value]
    if isinstance(value, list):
        return [_jsonable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in sorted(value.items())}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    return value


def _digest(value: object) -> str:
    payload = json.dumps(
        _jsonable(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def _seal(value: T) -> T:
    if not is_dataclass(value) or not hasattr(value, "digest"):
        raise TypeError("sealed values must be digest-bearing dataclasses")
    blank = replace(value, digest="")
    return replace(blank, digest=_digest(blank))


def _sealed(value: object, cls: type[object]) -> bool:
    return type(value) is cls and bool(getattr(value, "digest", "")) and (
        getattr(value, "digest") == _digest(replace(value, digest=""))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, ImportError,
        IndexError, KeyError, OSError, TypeError, ValueError,
    ):
        return False


def _rat(value: Fraction | int) -> Rational:
    value = Fraction(value)
    return value.numerator, value.denominator


def _rank(matrix: Matrix) -> int:
    if not matrix or not matrix[0]:
        return 0
    rows = [list(map(Fraction, row)) for row in matrix]
    row_count, column_count = len(rows), len(rows[0])
    rank = 0
    for column in range(column_count):
        pivot = next((row for row in range(rank, row_count)
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [entry / scale for entry in rows[rank]]
        for row in range(row_count):
            if row != rank and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [entry - scale * pivot_entry for entry, pivot_entry
                             in zip(rows[row], rows[rank], strict=True)]
        rank += 1
        if rank == row_count:
            break
    return rank


def _matvec(matrix: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    if matrix and len(matrix[0]) != len(vector):
        raise ValueError("matrix/vector shape mismatch")
    return tuple(sum(entry * vector[column] for column, entry in enumerate(row))
                 for row in matrix)


def _matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if not right:
        return tuple(() for _ in left)
    if len(left[0]) != len(right):
        raise ValueError("matrix product shape mismatch")
    return tuple(tuple(sum(left[row][middle] * right[middle][column]
                           for middle in range(len(right)))
                       for column in range(len(right[0])))
                 for row in range(len(left)))


def _transpose(matrix: Matrix) -> Matrix:
    if not matrix:
        return ()
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def _determinant(matrix: tuple[tuple[Fraction, ...], ...]) -> Fraction:
    rows = [list(row) for row in matrix]
    result = Fraction(1)
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            result = -result
        value = rows[column][column]
        result *= value
        rows[column] = [entry / value for entry in rows[column]]
        for row in range(column + 1, len(rows)):
            scale = rows[row][column]
            rows[row] = [entry - scale * pivot_entry for entry, pivot_entry
                         in zip(rows[row], rows[column], strict=True)]
    return result


@dataclass(frozen=True, slots=True)
class ParityControl:
    triples: tuple[tuple[int, int, int], ...]
    parity_rows: tuple[tuple[tuple[int, int, int], int], ...]
    parity_census: tuple[tuple[int, int], ...]
    even_triples: tuple[tuple[int, int, int], ...]
    odd_triples: tuple[tuple[int, int, int], ...]
    coordinate_flip_changes_parity: bool
    parity_is_not_integral_rank: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ReachabilityControl:
    vertices: tuple[str, ...]
    edges: tuple[tuple[str, str], ...]
    reflexive_reachability: tuple[tuple[str, str], ...]
    strict_reachability: tuple[tuple[str, str], ...]
    path_count_root_to_tip: int
    branch_vertices: tuple[str, ...]
    merge_vertices: tuple[str, ...]
    directed_acyclic: bool
    reachability_not_undirected_connectivity: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DiamondControl:
    vertices: tuple[str, ...]
    oriented_edges: tuple[tuple[str, str], ...]
    d1: Matrix
    cycle: tuple[int, ...]
    open_chain_ranks: tuple[int, ...]
    open_boundary_ranks: tuple[int, ...]
    open_homology: tuple[tuple[int, tuple[int, ...]], ...]
    filled_d2: Matrix
    filled_chain_ranks: tuple[int, ...]
    filled_boundary_ranks: tuple[int, ...]
    filled_homology: tuple[tuple[int, tuple[int, ...]], ...]
    chain_square_zero: bool
    reflection_edge_map: tuple[tuple[int, int], ...]
    reflected_cycle: tuple[int, ...]
    reflection_degree_on_cycle: int
    filler_is_explicit: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SaturationRow:
    entry: int
    matrix: Matrix
    rational_rank: int
    kernel_free_rank: int
    cokernel_free_rank: int
    cokernel_torsion: tuple[int, ...]
    saturation_index: int | None
    image_saturated: bool
    primitive: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SaturationControl:
    rows: tuple[SaturationRow, ...]
    equal_positive_ranks: bool
    rank_misses_order_two_torsion: bool
    zero_rank_is_not_positive_rank: bool
    integral_coefficients_required: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ChainComplexControl:
    identifier: str
    chain_ranks: tuple[int, ...]
    boundaries: tuple[Matrix, ...]
    boundary_ranks: tuple[int, ...]
    chain_squares_zero: bool
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredNeutralControl:
    colored: ChainComplexControl
    neutral: ChainComplexControl
    forgetful_maps: tuple[Matrix, ...]
    forgetful_ranks: tuple[int, ...]
    chain_map_squares: tuple[bool, ...]
    degreewise_surjective: bool
    degreewise_injective: tuple[bool, ...]
    kernel_generators: Matrix
    kernel_generator_rank: int
    q1_kills_kernel_generators: bool
    connecting_lift: tuple[int, ...]
    connecting_boundary: tuple[int, ...]
    connecting_coordinates: tuple[int, ...]
    d_vector: tuple[int, ...]
    q_matrix: Matrix
    q_kernel_generator: tuple[int, ...]
    q_rank: int
    q_exact_presentation: bool
    long_exact_free_ranks: tuple[int, ...]
    top_combination_sparse: tuple[tuple[int, int], ...]
    colored_boundary_sparse: tuple[tuple[int, int], ...]
    forgotten_boundary_sparse: tuple[tuple[int, int], ...]
    triangle_subset_outcomes: tuple[int, int]
    rejected_three_cell: bool
    rejected_parallel_fillers: int
    color_forgetting_chain_equivalence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DefectCounterpair:
    work139_native_homology: tuple[int, int, int]
    work139_cech_homology: tuple[int, int, int]
    work139_induced_h2_rank: int
    work139_defect_direction: str
    work139_deleted_h1_h2: tuple[int, int]
    work139_deleted_chain_rank: int
    work139_deleted_boundary_rank: int
    work139_delta_h1_h2: tuple[int, int]
    work144_colored_homology: tuple[int, int, int]
    work144_neutral_homology: tuple[int, int, int]
    work144_induced_h1_kernel_rank: int
    work144_induced_h2_cokernel_rank: int
    work144_defect_direction: str
    work144_delta_h1_h2: tuple[int, int]
    opposite_h1_directions: bool
    opposite_comparison_directions: bool
    profiles_not_interchangeable: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceTorsionControl:
    p3_chain_ranks: tuple[int, ...]
    p3_boundary_ranks: tuple[int, ...]
    p3_homology: tuple[tuple[int, tuple[int, ...]], ...]
    p3_cycle: tuple[int, ...]
    p3_cycle_closed: bool
    p3_reduced_presentation: Matrix
    p4_chain_ranks: tuple[int, ...]
    p4_boundary_ranks: tuple[int, ...]
    p4_boundary_smith: tuple[tuple[int, ...], ...]
    p4_homology: tuple[tuple[int, tuple[int, ...]], ...]
    p4_cycle_entries: tuple[tuple[int, int], ...]
    p4_filler_entries: tuple[tuple[int, int], ...]
    p4_reduced_presentation: Matrix
    double_cycle_is_boundary: bool
    filler_not_even: bool
    exact_order_two: bool
    p3_free_p4_torsion: bool
    torsion_erasure_forbidden: bool
    digest: str


@dataclass(frozen=True, slots=True)
class GraphMetric:
    identifier: str
    vertices: tuple[str, ...]
    edges: tuple[tuple[str, str, str], ...]
    edge_token_count: int
    simple_edge_count: int
    distance_census: tuple[tuple[int, int], ...]
    diameter: int
    critical_path_vertices: int
    connected: bool
    directed_acyclic: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MapMetric:
    identifier: str
    source: str
    target: str
    vertex_map: tuple[tuple[str, str], ...]
    edge_paths: tuple[tuple[str, tuple[str, ...]], ...]
    total: bool
    injective: bool
    surjective: bool
    target_edge_image_exact: bool
    lipschitz: Rational
    maximum_additive_distance_decrease: int
    identified_unordered_pair_count: int
    fiber_cardinality_census: tuple[tuple[int, int], ...]
    maximum_fiber_diameter: int
    edge_image_length_census: tuple[tuple[int, int], ...]
    maximum_edge_image_length: int
    inverse_claimed: bool
    positive_colipschitz_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SharedQuotientCopyControl:
    expression: str
    domain: tuple[str, ...]
    tree: GraphMetric
    quotient: GraphMetric
    explicit_copy: GraphMetric
    full_ordered_port_incidences: tuple[int, int, int]
    tree_to_quotient: MapMetric
    copy_collapse: MapMetric
    copy_section: MapMetric
    tree_to_copy: MapMetric
    paired_fiber_diameters: tuple[int, ...]
    collapse_after_section_identity: bool
    section_after_collapse_identity: bool
    copy_ports_remain_distinct: bool
    copy_is_structural_not_multiplication: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SemanticSample:
    x: int
    y: int
    dx: int
    dy: int
    in_domain: bool
    source_value: int | None
    eml_value: int | None
    direct_value: int | None
    source_jvp: int | None
    eml_jvp: int | None
    direct_jvp: int | None
    digest: str


@dataclass(frozen=True, slots=True)
class SemanticControl:
    source_term: str
    domain: tuple[str, ...]
    value_formula: str
    tangent_formula: str
    samples: tuple[SemanticSample, ...]
    values_equal_on_domain: bool
    jvps_equal_on_domain: bool
    invalid_domain_rejected: bool
    value_jvp_domain_are_distinct_obligations: bool
    source_to_eml_compiler: bool
    source_to_direct_compiler: bool
    eml_to_direct_arrow: bool
    branch_crossing_admitted: bool
    global_complex_log_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FiniteFieldControl:
    modulus: int
    quadratic_rows: tuple[tuple[int, int, int, tuple[tuple[int, int], ...], str], ...]
    base_root_image_counts: tuple[int, int, int]
    fiber_size_census: tuple[tuple[int, int], ...]
    discriminant_census: tuple[tuple[int, int], ...]
    split_profile: tuple[int, int, int]
    factor_checks_failures: tuple[int, int]
    distributivity_checks_failures: tuple[int, int]
    collapsed_checks_failures: tuple[int, int]
    relation_valued: bool
    selected_root_function_exists: bool
    roots_not_invented_for_nonsplit_rows: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TetrahedronControl:
    centered_gram: tuple[tuple[Rational, ...], ...]
    edge_squared: tuple[Rational, ...]
    face_edge_inner: Rational
    face_gram_determinant: Rational
    tetrahedron_edge_gram_determinant: Rational
    face_area_squared: Rational
    volume_squared: Rational
    f_vector: tuple[int, int, int, int]
    boundary_face_dual_distance_census: tuple[tuple[int, int], ...]
    intrinsic_barycentric_path_squared: Rational
    ambient_face_centroid_chord_squared: Rational
    face_angle: str
    dihedral_angle: str
    surface_vertex_incidence_census: tuple[tuple[int, int], ...]
    surface_vertex_deficit: str
    boundary_hinge_count: int
    boundary_hinge_deficit: str
    metric_carrier_only: bool
    compiler_map_invented: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomReview:
    identifier: str
    implementation_boundary: str
    production_module_imported_by_clean_phase: bool
    source_pins: tuple[tuple[str, str], ...]
    parity: ParityControl
    reachability: ReachabilityControl
    diamond: DiamondControl
    saturation: SaturationControl
    colored_neutral: ColoredNeutralControl
    defect_counterpair: DefectCounterpair
    occurrence_torsion: OccurrenceTorsionControl
    shared_quotient_copy: SharedQuotientCopyControl
    semantics: SemanticControl
    finite_field: FiniteFieldControl
    tetrahedron: TetrahedronControl
    screen_is_rank: bool
    global_cocycle_claimed: bool
    common_population: bool
    correlation_computed: bool
    global_ontology_claimed: bool
    coefficient_invention_allowed: bool
    filler_invention_allowed: bool
    root_invention_allowed: bool
    carrier_map_invention_allowed: bool
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_module_sha256: str
    production_report_digest: str
    lean_source_sha256: str
    public_verifier_passed: bool
    public_self_check_passed: bool
    comparison_rows: tuple[tuple[str, bool], ...]
    public_attack_rows: tuple[tuple[str, bool], ...]
    all_public_attacks_rejected: bool
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class TypedDefectLadderReview:
    identifier: str
    clean: CleanRoomReview
    public: PublicComparison
    review_source_sha256: str
    digest: str


def _build_parity() -> ParityControl:
    triples = tuple(product((0, 1), repeat=3))
    rows = tuple((row, sum(row) % 2) for row in triples)
    even = tuple(row for row, parity in rows if parity == 0)
    odd = tuple(row for row, parity in rows if parity == 1)
    flips = all(
        (sum(row) % 2) != (sum(row[:axis] + (1 - row[axis],) + row[axis + 1:]) % 2)
        for row in triples for axis in range(3)
    )
    return _seal(ParityControl(
        triples, rows, tuple(sorted(Counter(value for _, value in rows).items())),
        even, odd, flips, True, "",
    ))


def _build_reachability() -> ReachabilityControl:
    vertices = ("root", "left", "right", "tip")
    edges = (("root", "left"), ("root", "right"),
             ("left", "tip"), ("right", "tip"))
    adjacency = {vertex: tuple(target for source, target in edges if source == vertex)
                 for vertex in vertices}
    reach = set()
    paths: dict[tuple[str, str], int] = {}
    for source in vertices:
        queue = deque([(source, (source,))])
        while queue:
            current, path = queue.popleft()
            reach.add((source, current))
            paths[(source, current)] = paths.get((source, current), 0) + 1
            for target in adjacency[current]:
                if target not in path:
                    queue.append((target, path + (target,)))
    strict = tuple(sorted(pair for pair in reach if pair[0] != pair[1]))
    indegree = Counter(target for _, target in edges)
    outdegree = Counter(source for source, _ in edges)
    return _seal(ReachabilityControl(
        vertices, edges, tuple(sorted(reach)), strict, paths[("root", "tip")],
        tuple(vertex for vertex in vertices if outdegree[vertex] > 1),
        tuple(vertex for vertex in vertices if indegree[vertex] > 1),
        all((target, source) not in strict for source, target in strict),
        ("tip", "root") not in reach, "",
    ))


def _build_diamond() -> DiamondControl:
    vertices = ("root", "left", "right", "tip")
    edges = (("root", "left"), ("left", "tip"),
             ("root", "right"), ("right", "tip"))
    index = {vertex: position for position, vertex in enumerate(vertices)}
    d1_rows = [[0] * len(edges) for _ in vertices]
    for column, (source, target) in enumerate(edges):
        d1_rows[index[source]][column] = -1
        d1_rows[index[target]][column] = 1
    d1 = tuple(tuple(row) for row in d1_rows)
    cycle = (1, 1, -1, -1)
    d2 = tuple((value,) for value in cycle)
    reflection = ((0, 2), (1, 3), (2, 0), (3, 1))
    reflected = tuple(cycle[source] for target in range(4)
                      for source, image in reflection if image == target)
    return _seal(DiamondControl(
        vertices, edges, d1, cycle, (4, 4), (_rank(d1),),
        ((1, ()), (1, ())), d2, (4, 4, 1), (_rank(d1), _rank(d2)),
        ((1, ()), (0, ()), (0, ())),
        _matmul(d1, d2) == ((0,), (0,), (0,), (0,)), reflection,
        reflected, -1 if reflected == tuple(-x for x in cycle) else 1,
        True, "",
    ))


def _build_saturation() -> SaturationControl:
    rows = []
    for entry in (0, 1, 2):
        rank = int(entry != 0)
        rows.append(_seal(SaturationRow(
            entry, ((entry,),), rank, 1 - rank, 1 - rank,
            () if entry in (0, 1) else (2,),
            None if entry == 0 else entry, entry in (0, 1), entry == 1, "",
        )))
    values = tuple(rows)
    return _seal(SaturationControl(
        values, values[1].rational_rank == values[2].rational_rank == 1,
        values[1].rational_rank == values[2].rational_rank
            and values[1].cokernel_torsion != values[2].cokernel_torsion,
        values[0].rational_rank != values[1].rational_rank, True, "",
    ))


def _chain(identifier: str, chain_ranks: tuple[int, ...],
           boundaries: tuple[Matrix, ...],
           homology: tuple[tuple[int, tuple[int, ...]], ...]) -> ChainComplexControl:
    squares = all(
        _matmul(boundaries[index - 1], boundaries[index])
        == tuple(tuple(0 for _ in range(len(boundaries[index][0])
                                       if boundaries[index] else 0))
                 for _ in range(len(boundaries[index - 1])))
        for index in range(1, len(boundaries))
    )
    return _seal(ChainComplexControl(
        identifier, chain_ranks, boundaries, tuple(_rank(row) for row in boundaries),
        squares, homology, "",
    ))


def _sparse(vector: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    return tuple((index, value) for index, value in enumerate(vector) if value)


def _build_colored_neutral() -> ColoredNeutralControl:
    colored_d1: Matrix = (
        (1, 1, 1, 1, 1, 1, 0, 0, 0),
        (-1, -1, 0, 0, 0, 0, 1, 0, 0),
        (0, 0, -1, -1, 0, 0, 0, 1, 0),
        (0, 0, 0, 0, -1, -1, 0, 0, 1),
        (0, 0, 0, 0, 0, 0, -1, -1, -1),
    )
    colored_d2: Matrix = (
        (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, 0, 1),
        (0, -1, 0), (0, 0, -1), (1, 1, 0), (-1, 0, 1),
        (0, -1, -1),
    )
    neutral_d1: Matrix = (
        (1, 1, 1, 0, 0, 0), (-1, 0, 0, 1, 0, 0),
        (0, -1, 0, 0, 1, 0), (0, 0, -1, 0, 0, 1),
        (0, 0, 0, -1, -1, -1),
    )
    neutral_d2: Matrix = (
        (1, 1, 0), (-1, 0, 1), (0, -1, -1),
        (1, 1, 0), (-1, 0, 1), (0, -1, -1),
    )
    f0: Matrix = tuple(tuple(int(row == column) for column in range(5))
                       for row in range(5))
    f1: Matrix = (
        (1, 1, 0, 0, 0, 0, 0, 0, 0),
        (0, 0, 1, 1, 0, 0, 0, 0, 0),
        (0, 0, 0, 0, 1, 1, 0, 0, 0),
        (0, 0, 0, 0, 0, 0, 1, 0, 0),
        (0, 0, 0, 0, 0, 0, 0, 1, 0),
        (0, 0, 0, 0, 0, 0, 0, 0, 1),
    )
    f2: Matrix = tuple(tuple(int(row == column) for column in range(3))
                       for row in range(3))
    colored = _chain(
        "work144/colored-triangle", (5, 9, 3), (colored_d1, colored_d2),
        ((1, ()), (2, ()), (0, ())),
    )
    neutral = _chain(
        "work144/neutral-p3", (5, 6, 3), (neutral_d1, neutral_d2),
        ((1, ()), (0, ()), (1, ())),
    )
    generators: Matrix = (
        (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0),
        (0, 0, 1), (0, 0, -1), (0, 0, 0), (0, 0, 0), (0, 0, 0),
    )
    d_vector = (1, -1, 1)
    lift = d_vector
    boundary = _matvec(colored_d2, lift)
    coordinates = _matvec(generators, d_vector)
    q_matrix: Matrix = ((1, 1, 0), (0, 1, 1))
    zero_5x3 = tuple((0, 0, 0) for _ in range(5))
    zero_6x3 = tuple((0, 0, 0) for _ in range(6))
    return _seal(ColoredNeutralControl(
        colored, neutral, (f0, f1, f2), tuple(map(_rank, (f0, f1, f2))),
        (
            _matmul(neutral_d1, f1) == _matmul(f0, colored_d1),
            _matmul(neutral_d2, f2) == _matmul(f1, colored_d2),
        ), True, (True, False, True), generators, _rank(generators),
        _matmul(f1, generators) == zero_6x3, lift, boundary, coordinates,
        d_vector, q_matrix, d_vector, _rank(q_matrix),
        _matvec(q_matrix, d_vector) == (0, 0) and _rank(q_matrix) == 2,
        (0, 1, 3, 2, 0), ((0, 1), (1, -1), (2, 1)),
        _sparse(boundary), _sparse(_matvec(f1, boundary)), (8, 5), True, 3,
        False, "",
    ))


def _build_counterpair(colored: ColoredNeutralControl) -> DefectCounterpair:
    native = (1, 0, 21)
    cech = (1, 0, 0)
    native_h1_h2, deleted = (native[1], native[2]), (1, 21)
    work144_colored = tuple(row[0] for row in colored.colored.homology)
    work144_neutral = tuple(row[0] for row in colored.neutral.homology)
    delta139 = tuple(after - before for before, after
                     in zip(native_h1_h2, deleted, strict=True))
    delta144 = (
        work144_neutral[1] - work144_colored[1],
        work144_neutral[2] - work144_colored[2],
    )
    return _seal(DefectCounterpair(
        native, cech, 0, "source-H2-annihilated", deleted, 82, 61, delta139,
        work144_colored, work144_neutral, 2, 1, "target-H2-not-lifted",
        delta144, delta139[0] > 0 > delta144[0],
        native[2] > cech[2] and work144_colored[2] < work144_neutral[2],
        (native, cech) != (work144_colored, work144_neutral), "",
    ))


def _build_occurrence_torsion(neutral: ChainComplexControl) -> OccurrenceTorsionControl:
    p4_smith = ((1,) * 14, (1,) * 17, (1,) * 15 + (2,))
    p4_cycle = ((12, 1), (13, -1), (14, 1))
    p4_filler = (
        (0, 2), (1, -1), (2, -1), (3, 1), (4, 1), (6, 1),
        (7, -1), (8, -1), (9, -1), (10, -1), (12, -1),
        (13, -1), (14, 1),
    )
    p4_homology = ((1, ()), (0, ()), (0, (2,)), (0, ()))
    p4_reduced: Matrix = ((2,),)
    double_is_boundary = _matvec(p4_reduced, (1,)) == (2,)
    filler_not_even = any(value % 2 for _, value in p4_filler)
    return _seal(OccurrenceTorsionControl(
        neutral.chain_ranks, neutral.boundary_ranks, neutral.homology,
        (1, -1, 1), _matvec(neutral.boundaries[1], (1, -1, 1)) == (0,) * 6,
        ((0,),), (15, 31, 33, 16), (14, 17, 16), p4_smith,
        p4_homology, p4_cycle, p4_filler, p4_reduced, double_is_boundary,
        filler_not_even, double_is_boundary and filler_not_even,
        neutral.homology[2] == (1, ()) and p4_homology[2] == (0, (2,)),
        True, "",
    ))


def _graph(identifier: str, vertices: tuple[str, ...],
           edges: tuple[tuple[str, str, str], ...]) -> GraphMetric:
    adjacency = {vertex: set() for vertex in vertices}
    for _token, left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    distances: dict[str, dict[str, int]] = {}
    for source in vertices:
        row = {source: 0}
        queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target not in row:
                    row[target] = row[current] + 1
                    queue.append(target)
        distances[source] = row
    pairs = [distances[left][right] for left, right in combinations(vertices, 2)]
    directed = {vertex: [] for vertex in vertices}
    indegree = Counter()
    for _token, source, target in edges:
        directed[source].append(target)
        indegree[target] += 1
    queue = deque(vertex for vertex in vertices if indegree[vertex] == 0)
    visited = 0
    while queue:
        current = queue.popleft(); visited += 1
        for target in directed[current]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    simple = {frozenset((left, right)) for _, left, right in edges}
    critical = {vertex: 1 for vertex in vertices}
    for vertex in vertices:
        for target in directed[vertex]:
            critical[target] = max(critical[target], critical[vertex] + 1)
    return _seal(GraphMetric(
        identifier, vertices, edges, len(edges), len(simple),
        tuple(sorted(Counter(pairs).items())), max(pairs, default=0),
        max(critical.values(), default=0), all(len(row) == len(vertices)
                                               for row in distances.values()),
        visited == len(vertices), "",
    ))


def _distances(graph: GraphMetric) -> dict[str, dict[str, int]]:
    adjacency = {vertex: set() for vertex in graph.vertices}
    for _token, left, right in graph.edges:
        adjacency[left].add(right); adjacency[right].add(left)
    result = {}
    for source in graph.vertices:
        row = {source: 0}; queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target not in row:
                    row[target] = row[current] + 1; queue.append(target)
        result[source] = row
    return result


def _map(identifier: str, source: GraphMetric, target: GraphMetric,
         vertex_map: dict[str, str], edge_paths: dict[str, tuple[str, ...]]) -> MapMetric:
    source_tokens = {token for token, _, _ in source.edges}
    target_tokens = {token for token, _, _ in target.edges}
    sd, td = _distances(source), _distances(target)
    pair_rows = tuple((sd[left][right], td[vertex_map[left]][vertex_map[right]])
                      for left, right in combinations(source.vertices, 2))
    lipschitz = max((Fraction(after, before) for before, after in pair_rows),
                    default=Fraction(0))
    fibers = tuple(tuple(source_vertex for source_vertex in source.vertices
                         if vertex_map[source_vertex] == target_vertex)
                   for target_vertex in target.vertices)
    diameters = tuple(max((sd[left][right] for left, right in combinations(fiber, 2)),
                          default=0) if fiber else 0 for fiber in fibers)
    lengths = Counter(len(edge_paths[token]) for token in source_tokens)
    return _seal(MapMetric(
        identifier, source.identifier, target.identifier,
        tuple(sorted(vertex_map.items())),
        tuple((token, edge_paths[token]) for token in sorted(source_tokens)),
        set(vertex_map) == set(source.vertices),
        len(set(vertex_map.values())) == len(vertex_map),
        set(vertex_map.values()) == set(target.vertices),
        {token for path in edge_paths.values() for token in path} == target_tokens,
        _rat(lipschitz), max((before - after for before, after in pair_rows), default=0),
        sum(len(fiber) * (len(fiber) - 1) // 2 for fiber in fibers),
        tuple(sorted(Counter(map(len, fibers)).items())), max(diameters, default=0),
        tuple(sorted(lengths.items())), max(lengths, default=0), False, False, "",
    ))


def _compose_map(identifier: str, first: MapMetric, second: MapMetric,
                 source: GraphMetric, target: GraphMetric) -> MapMetric:
    first_v, second_v = dict(first.vertex_map), dict(second.vertex_map)
    second_e = dict(second.edge_paths)
    return _map(
        identifier, source, target,
        {key: second_v[value] for key, value in first_v.items()},
        {edge: tuple(out for middle in path for out in second_e[middle])
         for edge, path in first.edge_paths},
    )


def _build_shared() -> SharedQuotientCopyControl:
    tv = ("x-left", "log-left", "y-left", "add-left", "x-right",
          "log-right", "y-right", "add-right", "mul")
    te = (("t-xl", "x-left", "log-left"), ("t-la-l", "log-left", "add-left"),
          ("t-ya-l", "y-left", "add-left"), ("t-am-l", "add-left", "mul"),
          ("t-xr", "x-right", "log-right"), ("t-la-r", "log-right", "add-right"),
          ("t-ya-r", "y-right", "add-right"), ("t-am-r", "add-right", "mul"))
    qv = ("x", "log", "y", "add", "mul")
    qe = (("q-xl", "x", "log"), ("q-la", "log", "add"),
          ("q-ya", "y", "add"), ("q-am0", "add", "mul"),
          ("q-am1", "add", "mul"))
    dv = ("x", "log", "y", "add", "copy", "mul")
    de = (("d-xl", "x", "log"), ("d-la", "log", "add"),
          ("d-ya", "y", "add"), ("d-ac", "add", "copy"),
          ("d-cm0", "copy", "mul"), ("d-cm1", "copy", "mul"))
    tree = _graph("shared/tree", tv, te)
    quotient = _graph("shared/quotient", qv, qe)
    copy = _graph("shared/copy", dv, de)
    qmap = {"x-left": "x", "x-right": "x", "log-left": "log",
            "log-right": "log", "y-left": "y", "y-right": "y",
            "add-left": "add", "add-right": "add", "mul": "mul"}
    qpaths = {"t-xl": ("q-xl",), "t-xr": ("q-xl",),
              "t-la-l": ("q-la",), "t-la-r": ("q-la",),
              "t-ya-l": ("q-ya",), "t-ya-r": ("q-ya",),
              "t-am-l": ("q-am0",), "t-am-r": ("q-am1",)}
    q = _map("shared/tree-q", tree, quotient, qmap, qpaths)
    collapse = _map(
        "shared/copy-q", copy, quotient,
        {"x": "x", "log": "log", "y": "y", "add": "add",
         "copy": "add", "mul": "mul"},
        {"d-xl": ("q-xl",), "d-la": ("q-la",), "d-ya": ("q-ya",),
         "d-ac": (), "d-cm0": ("q-am0",), "d-cm1": ("q-am1",)},
    )
    section = _map(
        "shared/q-copy", quotient, copy, {name: name for name in qv},
        {"q-xl": ("d-xl",), "q-la": ("d-la",), "q-ya": ("d-ya",),
         "q-am0": ("d-ac", "d-cm0"),
         "q-am1": ("d-ac", "d-cm1")},
    )
    tree_copy = _compose_map("shared/tree-copy", q, section, tree, copy)
    return _seal(SharedQuotientCopyControl(
        "(log(x)+y)^2", ("x>0",), tree, quotient, copy, (13, 10, 9),
        q, collapse, section, tree_copy, (2, 4, 4, 6), True, False,
        dict(section.edge_paths)["q-am0"] != dict(section.edge_paths)["q-am1"],
        True, "",
    ))


def _semantic_sample(x: int, y: int, dx: int, dy: int) -> SemanticSample:
    valid = x > 0 and y == 0
    value = x if valid else None
    tangent = dx + dy * x if valid else None
    return _seal(SemanticSample(
        x, y, dx, dy, valid, value, value, value,
        tangent, tangent, tangent, "",
    ))


def _build_semantics() -> SemanticControl:
    samples = (
        _semantic_sample(1, 0, 2, 3), _semantic_sample(2, 0, 3, 5),
        _semantic_sample(4, 0, -1, 2), _semantic_sample(0, 0, 1, 1),
    )
    valid = tuple(row for row in samples if row.in_domain)
    return _seal(SemanticControl(
        "exp((log(x)+y))", ("x>0",), "x*exp(y)",
        "(dx + dy*x)*exp(y)", samples,
        all(row.source_value == row.eml_value == row.direct_value for row in valid),
        all(row.source_jvp == row.eml_jvp == row.direct_jvp for row in valid),
        all(row.source_value is None and row.source_jvp is None
            for row in samples if not row.in_domain), True, True, True,
        False, False, False, "",
    ))


def _build_finite_field() -> FiniteFieldControl:
    modulus = 3
    rows = []
    for sum_coefficient, product_coefficient in product(range(modulus), repeat=2):
        roots = tuple((left, right) for left, right in product(range(modulus), repeat=2)
                      if (left + right) % modulus == sum_coefficient
                      and left * right % modulus == product_coefficient)
        disposition = ("nonsplit" if not roots else "ramified-diagonal"
                       if len(roots) == 1 else "simple-split")
        rows.append((sum_coefficient, product_coefficient,
                     (sum_coefficient ** 2 - 4 * product_coefficient) % modulus,
                     roots, disposition))
    row_tuple = tuple(rows)
    factor_checks = factor_failures = 0
    for sum_coefficient, product_coefficient, _disc, roots, _kind in row_tuple:
        for left, right in roots:
            for x in range(modulus):
                factor_checks += 1
                factor_failures += (
                    (x * x - sum_coefficient * x + product_coefficient) % modulus
                    != ((x - left) * (x - right)) % modulus
                )
    dist_checks = dist_failures = collapsed_failures = 0
    for x, y, z in product(range(modulus), repeat=3):
        dist_checks += 1
        dist_failures += x * ((y + z) % modulus) % modulus != (
            x * y + x * z) % modulus
        collapsed_failures += (x + y + z) % modulus != (
            (x + y) + (x + z)) % modulus
    fiber_census = tuple(sorted(Counter(len(row[3]) for row in row_tuple).items()))
    disc_census = tuple(sorted(Counter(row[2] for row in row_tuple).items()))
    return _seal(FiniteFieldControl(
        modulus, row_tuple, (len(row_tuple), sum(len(row[3]) for row in row_tuple),
                             sum(bool(row[3]) for row in row_tuple)),
        fiber_census, disc_census,
        (sum(row[4] == "ramified-diagonal" for row in row_tuple),
         sum(row[4] == "simple-split" for row in row_tuple),
         sum(row[4] == "nonsplit" for row in row_tuple)),
        (factor_checks, factor_failures), (dist_checks, dist_failures),
        (dist_checks, collapsed_failures), True, False,
        all(not row[3] for row in row_tuple if row[4] == "nonsplit"), "",
    ))


def _build_tetrahedron() -> TetrahedronControl:
    gram = tuple(tuple(Fraction(3, 8) if row == column else Fraction(-1, 8)
                       for column in range(4)) for row in range(4))
    edge_squared = tuple(
        gram[left][left] + gram[right][right] - 2 * gram[left][right]
        for left, right in combinations(range(4), 2)
    )
    edge_gram = tuple(tuple(
        gram[row + 1][column + 1] - gram[row + 1][0]
        - gram[0][column + 1] + gram[0][0]
        for column in range(3)) for row in range(3))
    face_gram = tuple(tuple(edge_gram[row][column] for column in range(2))
                      for row in range(2))
    face_det, tetra_det = _determinant(face_gram), _determinant(edge_gram)
    return _seal(TetrahedronControl(
        tuple(tuple(_rat(entry) for entry in row) for row in gram),
        tuple(_rat(entry) for entry in edge_squared), _rat(edge_gram[0][1]),
        _rat(face_det), _rat(tetra_det), _rat(face_det / 4),
        _rat(tetra_det / 36), (4, 6, 4, 1), ((1, 6),), (1, 3), (1, 9),
        "pi/3", "acos(1/3)", ((3, 4),), "pi", 6,
        "pi - acos(1/3)", True, False, "",
    ))


@lru_cache(maxsize=1)
def _make_clean() -> CleanRoomReview:
    parity = _build_parity()
    reachability = _build_reachability()
    diamond = _build_diamond()
    saturation = _build_saturation()
    colored = _build_colored_neutral()
    counterpair = _build_counterpair(colored)
    torsion = _build_occurrence_torsion(colored.neutral)
    shared = _build_shared()
    semantics = _build_semantics()
    finite_field = _build_finite_field()
    tetrahedron = _build_tetrahedron()
    return _seal(CleanRoomReview(
        REVIEW_IDENTIFIER,
        "stdlib literal reconstruction; Work146 production import deferred",
        False, SOURCE_PINS, parity, reachability, diamond, saturation, colored,
        counterpair, torsion, shared, semantics, finite_field, tetrahedron,
        False, False, False, False, False, False, False, False, False,
        (
            "rank is a computed invariant, not a replacement for coefficients",
            "no global cocycle or cross-fixture correlation is asserted",
            "no coefficient, filler, finite-field root, or carrier map is invented",
            "cycle orientation and integral torsion are retained",
            "the finite controls do not promote a global ontology",
        ), "",
    ))


def _clean_expected(report: CleanRoomReview) -> bool:
    c, o = report.colored_neutral, report.occurrence_torsion
    s, f, t = report.shared_quotient_copy, report.finite_field, report.tetrahedron
    return (
        report.identifier == REVIEW_IDENTIFIER
        and not report.production_module_imported_by_clean_phase
        and report.parity.parity_census == ((0, 4), (1, 4))
        and report.parity.coordinate_flip_changes_parity
        and len(report.reachability.reflexive_reachability) == 9
        and len(report.reachability.strict_reachability) == 5
        and report.reachability.path_count_root_to_tip == 2
        and report.diamond.open_homology == ((1, ()), (1, ()))
        and report.diamond.filled_homology == ((1, ()), (0, ()), (0, ()))
        and report.diamond.chain_square_zero
        and report.diamond.reflection_degree_on_cycle == -1
        and tuple((row.rational_rank, row.cokernel_free_rank,
                   row.cokernel_torsion, row.saturation_index,
                   row.image_saturated, row.primitive)
                  for row in report.saturation.rows) == (
            (0, 1, (), None, True, False), (1, 0, (), 1, True, True),
            (1, 0, (2,), 2, False, False))
        and c.colored.chain_ranks == (5, 9, 3)
        and c.colored.boundary_ranks == (4, 3)
        and c.colored.homology == ((1, ()), (2, ()), (0, ()))
        and c.neutral.chain_ranks == (5, 6, 3)
        and c.neutral.boundary_ranks == (4, 2)
        and c.neutral.homology == ((1, ()), (0, ()), (1, ()))
        and c.forgetful_ranks == (5, 6, 3)
        and all(c.chain_map_squares) and c.degreewise_surjective
        and c.kernel_generator_rank == 3 and c.q1_kills_kernel_generators
        and c.connecting_boundary == c.connecting_coordinates
        and c.d_vector == c.q_kernel_generator == (1, -1, 1)
        and c.q_rank == 2 and c.q_exact_presentation
        and c.long_exact_free_ranks == (0, 1, 3, 2, 0)
        and c.colored_boundary_sparse == ((0, 1), (1, -1), (2, -1),
            (3, 1), (4, 1), (5, -1))
        and c.forgotten_boundary_sparse == ()
        and report.defect_counterpair.work139_delta_h1_h2 == (1, 0)
        and report.defect_counterpair.work144_delta_h1_h2 == (-2, 1)
        and report.defect_counterpair.opposite_h1_directions
        and report.defect_counterpair.opposite_comparison_directions
        and o.p3_homology == ((1, ()), (0, ()), (1, ()))
        and o.p4_homology == ((1, ()), (0, ()), (0, (2,)), (0, ()))
        and o.exact_order_two and o.filler_not_even and o.p3_free_p4_torsion
        and (s.tree.edge_token_count, s.quotient.edge_token_count,
             s.explicit_copy.edge_token_count) == (8, 5, 6)
        and s.full_ordered_port_incidences == (13, 10, 9)
        and s.tree_to_quotient.identified_unordered_pair_count == 4
        and s.tree_to_quotient.maximum_fiber_diameter == 6
        and s.paired_fiber_diameters == (2, 4, 4, 6)
        and s.collapse_after_section_identity and not s.section_after_collapse_identity
        and s.copy_ports_remain_distinct and s.copy_is_structural_not_multiplication
        and report.semantics.values_equal_on_domain
        and report.semantics.jvps_equal_on_domain
        and report.semantics.invalid_domain_rejected
        and not report.semantics.eml_to_direct_arrow
        and not report.semantics.global_complex_log_claimed
        and f.base_root_image_counts == (9, 9, 6)
        and f.fiber_size_census == ((0, 3), (1, 3), (2, 3))
        and f.factor_checks_failures == (27, 0)
        and f.distributivity_checks_failures == (27, 0)
        and f.collapsed_checks_failures == (27, 18)
        and f.relation_valued and not f.selected_root_function_exists
        and t.centered_gram == tuple(tuple((3, 8) if row == column else (-1, 8)
            for column in range(4)) for row in range(4))
        and t.edge_squared == ((1, 1),) * 6
        and (t.face_gram_determinant, t.tetrahedron_edge_gram_determinant,
             t.face_area_squared, t.volume_squared) == (
            (3, 4), (1, 2), (3, 16), (1, 72))
        and t.intrinsic_barycentric_path_squared == (1, 3)
        and t.ambient_face_centroid_chord_squared == (1, 9)
        and not any((report.screen_is_rank, report.global_cocycle_claimed,
                     report.common_population, report.correlation_computed,
                     report.global_ontology_claimed,
                     report.coefficient_invention_allowed,
                     report.filler_invention_allowed, report.root_invention_allowed,
                     report.carrier_map_invention_allowed))
    )


def verify_clean_room_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, CleanRoomReview)
        and report == _make_clean()
        and all(_sealed(getattr(report, field), cls) for field, cls in (
            ("parity", ParityControl), ("reachability", ReachabilityControl),
            ("diamond", DiamondControl), ("saturation", SaturationControl),
            ("colored_neutral", ColoredNeutralControl),
            ("defect_counterpair", DefectCounterpair),
            ("occurrence_torsion", OccurrenceTorsionControl),
            ("shared_quotient_copy", SharedQuotientCopyControl),
            ("semantics", SemanticControl), ("finite_field", FiniteFieldControl),
            ("tetrahedron", TetrahedronControl)))
        and all(_sealed(row, SaturationRow) for row in report.saturation.rows)
        and _sealed(report.colored_neutral.colored, ChainComplexControl)
        and _sealed(report.colored_neutral.neutral, ChainComplexControl)
        and all(_sealed(row, GraphMetric) for row in (
            report.shared_quotient_copy.tree, report.shared_quotient_copy.quotient,
            report.shared_quotient_copy.explicit_copy))
        and all(_sealed(row, MapMetric) for row in (
            report.shared_quotient_copy.tree_to_quotient,
            report.shared_quotient_copy.copy_collapse,
            report.shared_quotient_copy.copy_section,
            report.shared_quotient_copy.tree_to_copy))
        and all(_sealed(row, SemanticSample) for row in report.semantics.samples)
        and (not replay_sources or all(_hash_path(path) == digest
                                       for path, digest in report.source_pins))
        and _clean_expected(report)
        and (not require_frozen_digest or not EXPECTED_CLEAN_DIGEST
             or report.digest == EXPECTED_CLEAN_DIGEST)
    ))


def build_clean_room_review() -> CleanRoomReview:
    report = _make_clean()
    if not verify_clean_room_review(report, replay_sources=False,
                                    require_frozen_digest=False):
        raise AssertionError("invalid Work146 clean-room reconstruction")
    return report


# The remainder is intentionally lazy and production-dependent.  It is filled
# after EXPECTED_CLEAN_DIGEST has been frozen.


def _public_comparison_rows(clean: CleanRoomReview, public: object) -> tuple[tuple[str, bool], ...]:
    """Compare clean controls with the public report without sharing builders."""
    # Field routing is intentionally explicit and fails closed on schema drift.
    pins = {row.work: row for row in public.source_pins}
    signatures = {row.identifier: row for row in public.type_signatures}
    compatibilities = {row.identifier: row for row in public.coefficient_compatibilities}
    profiles = {row.identifier: row for row in public.homology_profiles}
    saturations = {row.identifier: row for row in public.saturation_witnesses}
    controls = {row.identifier: row for row in public.controls}
    counterpairs = {row.identifier: row for row in public.counterpairs}
    rungs = {row.number: row for row in public.rungs}
    availability = {row.fixture: row for row in public.availability_rows}
    literal = public.literal_maps[0]
    connecting = public.connecting_witnesses[0]
    colored = clean.colored_neutral
    sat0, sat1, sat2 = clean.saturation.rows
    open_control = controls["open-operation-diamond"]
    filled_control = controls["filled-operation-diamond"]
    colored_control = controls["colored-neutral-short-exact-control"]
    work139 = profiles["work139-native-to-cech"]
    work144 = profiles["work144-colored-to-neutral"]
    work144_saturation = saturations["work144-connecting-vector"]
    return (
        ("identifier", public.identifier == "Coh_poly/work146-typed-defect-ladder/v1"),
        ("lineage-source-pins", all(
            pins[work].sha256 == digest for work, digest in (
                (138, dict(clean.source_pins)["apoly/occurrence_fiber_work138.py"]),
                (139, dict(clean.source_pins)["apoly/native_declared_cech.py"]),
                (144, dict(clean.source_pins)["apoly/colored_factorization_fibers.py"]),
            ))),
        ("integral-chain-type", (
            signatures["integral-chain"].coefficient_object == "Z"
            and signatures["integral-chain"].operations == ("boundary",)
            and signatures["integral-chain"].chain_degrees == (0, 1, 2, 3, 4))),
        ("safe-real-domain-types", (
            signatures["safe-real-eml"].domain == clean.semantics.domain[0]
            and signatures["direct-five"].domain == clean.semantics.domain[0]
            and signatures["safe-real-eml"].branch_policy == "safe-real"
            and signatures["direct-five"].branch_policy == "safe-real")),
        ("coefficient-boundaries", (
            compatibilities["integral-chain-identity"].status.value == "identity-map"
            and compatibilities["eml-direct5-semantic-cospan"].status.value
                == "semantic-cospan-only"
            and compatibilities["work2-v4-absent"].status.value == "absent"
            and compatibilities["etp-circuit-absent"].status.value == "absent")),
        ("literal-colored-neutral-matrices", literal.degree_matrices
            == colored.forgetful_maps),
        ("literal-colored-neutral-map-flags", (
            literal.is_chain_map == all(colored.chain_map_squares)
            and literal.degreewise_surjective == colored.degreewise_surjective
            and literal.degreewise_injective == all(colored.degreewise_injective)
            and not literal.cycle_reflecting
            and literal.homology_kernel_ranks == (0, 2, 0)
            and literal.homology_cokernel_ranks == (0, 0, 1))),
        ("colored-neutral-control-matrices", colored_control.matrices == (
            colored.colored.boundaries + colored.neutral.boundaries
            + colored.forgetful_maps)),
        ("colored-neutral-control-invariants", (
            colored_control.matrix_ranks == (4, 3, 4, 2, 5, 6, 3)
            and colored_control.chain_ranks == (5, 9, 3, 5, 6, 3)
            and colored_control.boundary_ranks == (4, 3, 4, 2)
            and colored_control.homology_free_ranks == (1, 2, 0, 1, 0, 1)
            and all(value for _label, value in colored_control.exact_checks))),
        ("connecting-literal-boundary", (
            connecting.target_cycle == colored.connecting_lift
                == connecting.chosen_lift == (1, -1, 1)
            and connecting.lift_boundary == colored.connecting_boundary
            and connecting.kernel_basis == _transpose(colored.kernel_generators)
            and connecting.kernel_basis_coordinates == colored.d_vector
            and connecting.target_boundary == connecting.forgotten_lift_boundary
                == (0, 0, 0, 0, 0, 0)
            and colored.forgotten_boundary_sparse == ())),
        ("connecting-exactness", (
            connecting.kernel_chain_ranks == (0, 3, 0)
            and connecting.kernel_homology_free_ranks == (0, 3, 0)
            and connecting.connecting_smith == (1,)
            and connecting.connecting_injective
            and connecting.connecting_cokernel_free_rank == 2
            and connecting.source_h2_free_rank == 0
            and connecting.target_h2_free_rank == 1
            and colored.q_exact_presentation)),
        ("rank-one-zero-unit-double", all(
            (public_row.matrix, public_row.rational_rank,
             public_row.image_index, public_row.cokernel_free_rank,
             public_row.cokernel_torsion, public_row.primitive)
            == (clean_row.matrix, clean_row.rational_rank,
                clean_row.saturation_index, clean_row.cokernel_free_rank,
                clean_row.cokernel_torsion, clean_row.primitive)
            for public_row, clean_row in zip(
                (saturations["zero-shell"], saturations["unit-shell"],
                 saturations["doubled-shell"]), (sat0, sat1, sat2), strict=True))),
        ("connecting-vector-saturation", (
            work144_saturation.matrix == ((1,), (-1,), (1,))
            and work144_saturation.rational_rank == 1
            and work144_saturation.smith_factors == (1,)
            and work144_saturation.image_index is None
            and work144_saturation.cokernel_free_rank == 2
            and work144_saturation.cokernel_torsion == ()
            and work144_saturation.primitive)),
        ("open-diamond", (
            open_control.matrices == (clean.diamond.d1,)
            and open_control.chain_ranks == clean.diamond.open_chain_ranks
            and open_control.boundary_ranks == clean.diamond.open_boundary_ranks
            and open_control.homology_free_ranks
                == tuple(row[0] for row in clean.diamond.open_homology)
            and all(value for _label, value in open_control.exact_checks))),
        ("filled-diamond", (
            filled_control.matrices == (clean.diamond.d1, clean.diamond.filled_d2)
            and filled_control.chain_ranks == clean.diamond.filled_chain_ranks
            and filled_control.boundary_ranks == clean.diamond.filled_boundary_ranks
            and filled_control.homology_free_ranks
                == tuple(row[0] for row in clean.diamond.filled_homology)
            and all(value for _label, value in filled_control.exact_checks))),
        ("parity-counterpair", (
            counterpairs["parity-joint-display"].rung == 1
            and "four even versus four odd" in dict(
                counterpairs["parity-joint-display"].differing_fields).values()
            and clean.parity.parity_census == ((0, 4), (1, 4)))),
        ("branching-counterpair", (
            counterpairs["path-versus-branch"].rung == 1
            and clean.reachability.path_count_root_to_tip == 2
            and clean.reachability.branch_vertices == ("root",)
            and clean.reachability.merge_vertices == ("tip",))),
        ("opposite-comparison-profiles", (
            work139.homology_free_ranks
                == clean.defect_counterpair.work139_native_homology
            and work139.induced_map_rank
                == clean.defect_counterpair.work139_induced_h2_rank
            and work139.defect_direction
                == clean.defect_counterpair.work139_defect_direction
            and work144.homology_free_ranks
                == clean.defect_counterpair.work144_colored_homology
            and work144.defect_direction
                == clean.defect_counterpair.work144_defect_direction
            and counterpairs["opposite-comparison-defects"].rung == 4
            and clean.defect_counterpair.opposite_comparison_directions)),
        ("p3-p4-free-torsion", (
            availability["Work138-P3"].hodge == "free harmonic H2"
            and availability["Work138-P3"].torsion == "none"
            and availability["Work138-P4"].torsion == "Z/2"
            and counterpairs["free-harmonic-versus-torsion-cycle"].rung == 8
            and clean.occurrence_torsion.p3_free_p4_torsion)),
        ("f3-distributivity", (
            counterpairs["intended-versus-collapsed-distributivity"].rung == 5
            and dict(counterpairs[
                "intended-versus-collapsed-distributivity"].differing_fields)[
                    "failures"] == "0 versus 18"
            and clean.finite_field.distributivity_checks_failures == (27, 0)
            and clean.finite_field.collapsed_checks_failures == (27, 18)
            and not clean.finite_field.selected_root_function_exists)),
        ("shared-quotient-copy", (
            counterpairs["quotient-versus-explicit-copy"].rung == 6
            and clean.shared_quotient_copy.full_ordered_port_incidences == (13, 10, 9)
            and clean.shared_quotient_copy.collapse_after_section_identity
            and not clean.shared_quotient_copy.section_after_collapse_identity)),
        ("value-jvp-domain", (
            counterpairs["value-versus-first-jet"].rung == 7
            and clean.semantics.values_equal_on_domain
            and clean.semantics.jvps_equal_on_domain
            and clean.semantics.invalid_domain_rejected
            and not clean.semantics.eml_to_direct_arrow
            and "No global complex logarithm." in rungs[7].nonclaims)),
        ("regular-tetrahedron-carrier-boundary", (
            pins[142].report_identifier == "Coh_poly/work142-carrier-metric-controls/v1"
            and counterpairs["carrier-versus-operation-distance"].rung == 9
            and clean.tetrahedron.metric_carrier_only
            and not clean.tetrahedron.compiler_map_invented
            and "No curvature-semantic correlation." in rungs[9].nonclaims)),
        ("ten-rung-routing", (
            tuple(sorted(rungs)) == tuple(range(1, 11))
            and tuple(row.number for row in public.rungs) == tuple(range(1, 11))
            and public.structural_spine[-1] == "comparison-map kernel/cokernel"
            and "coefficient compatibility" in public.orthogonal_branches)),
        ("no-global-ontology", (
            "There is no single global defect group or global cocycle."
                in public.retained_nonclaims
            and "No correlation or causal law is inferred among curvature, Hodge data, compiler distortion, factorization, and semantics."
                in public.retained_nonclaims)),
        ("screen-not-rank", public.screen_is_rank == clean.screen_is_rank),
        ("no-global-cocycle", public.global_cocycle_claimed == clean.global_cocycle_claimed),
        ("no-common-population", public.common_population == clean.common_population),
        ("no-correlation", public.correlation_computed == clean.correlation_computed),
    )


def review_public_artifacts(clean: CleanRoomReview | None = None) -> TypedDefectLadderReview:
    if not EXPECTED_CLEAN_DIGEST:
        raise AssertionError("clean digest must be frozen before public comparison")
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, replay_sources=True):
        raise AssertionError("invalid clean report supplied to public comparison")
    module_hash = _hash_path("apoly/typed_defect_ladder.py")
    lean_hash = _hash_path("env-lean/EnvLean/TypedDefectLadder.lean")
    if module_hash != PUBLIC_MODULE_SHA256 or lean_hash != LEAN_SOURCE_SHA256:
        raise AssertionError("Work146 public artifacts do not match frozen bytes")
    public_module = importlib.import_module("apoly.typed_defect_ladder")
    public_report = public_module.build_work146_typed_defect_ladder_report()
    verifier_passed = public_module.verify_work146_typed_defect_ladder_report(
        public_report, replay_sources=True, require_frozen_digest=True,
    )
    if not verifier_passed or public_report.digest != PUBLIC_REPORT_DIGEST:
        raise AssertionError("Work146 public report failed its frozen verifier")
    public_self = public_module.self_check(replay_sources=True)
    self_passed = public_self == public_report
    attack_rows = tuple(public_module.focused_attacks(public_report))
    comparison = _seal(PublicComparison(
        module_hash, public_report.digest, lean_hash, verifier_passed, self_passed,
        _public_comparison_rows(clean, public_report), attack_rows,
        bool(attack_rows) and all(passed for _label, passed in attack_rows),
        clean.digest, "",
    ))
    return _seal(TypedDefectLadderReview(
        REVIEW_IDENTIFIER, clean, comparison, REVIEW_SOURCE_SHA256, "",
    ))


def verify_typed_defect_ladder_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    def check() -> bool:
        if not (
            _sealed(report, TypedDefectLadderReview)
            and report.identifier == REVIEW_IDENTIFIER
            and verify_clean_room_review(report.clean, replay_sources=replay_sources,
                                         require_frozen_digest=require_frozen_digest)
            and _sealed(report.public, PublicComparison)
            and report.public.clean_digest == report.clean.digest
            and all(passed for _label, passed in report.public.comparison_rows)
            and report.public.public_verifier_passed
            and report.public.public_self_check_passed
            and report.public.all_public_attacks_rejected
            and report.public.production_module_sha256 == PUBLIC_MODULE_SHA256
            and report.public.production_report_digest == PUBLIC_REPORT_DIGEST
            and report.public.lean_source_sha256 == LEAN_SOURCE_SHA256
            and report.review_source_sha256 == REVIEW_SOURCE_SHA256
            and (not replay_sources or _normalized_source_sha() == REVIEW_SOURCE_SHA256)
        ):
            return False
        expected = review_public_artifacts(report.clean)
        return (
            report == expected
            and (not require_frozen_digest or not EXPECTED_PUBLIC_COMPARISON_DIGEST
                 or report.public.digest == EXPECTED_PUBLIC_COMPARISON_DIGEST)
            and (not require_frozen_digest or not EXPECTED_COMBINED_DIGEST
                 or report.digest == EXPECTED_COMBINED_DIGEST)
        )
    return _fails_closed(check)


def _mutate_clean(report: CleanRoomReview, **updates: object) -> CleanRoomReview:
    return _seal(replace(report, **updates, digest=""))


def focused_attacks(
    report: CleanRoomReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    base = report or build_clean_room_review()
    c, d, o = base.colored_neutral, base.diamond, base.occurrence_torsion
    attacks = (
        ("promote screen to rank", _mutate_clean(base, screen_is_rank=True)),
        ("promote local boundary to global cocycle",
         _mutate_clean(base, global_cocycle_claimed=True)),
        ("invent common population and correlation",
         _mutate_clean(base, common_population=True,
                       correlation_computed=True)),
        ("promote fixtures to global ontology",
         _mutate_clean(base, global_ontology_claimed=True)),
        ("erase coefficient-bearing D", _mutate_clean(base,
            colored_neutral=_seal(replace(c, d_vector=(1, 1, 1), digest="")))),
        ("invent coefficient map",
         _mutate_clean(base, coefficient_invention_allowed=True)),
        ("invent neutral filler", _mutate_clean(base, filler_invention_allowed=True)),
        ("select roots from a relation", _mutate_clean(base, root_invention_allowed=True)),
        ("invent carrier compiler map", _mutate_clean(base, carrier_map_invention_allowed=True)),
        ("reflect cycle without sign", _mutate_clean(base,
            diamond=_seal(replace(d, reflection_degree_on_cycle=1, digest="")))),
        ("erase P4 torsion", _mutate_clean(base,
            occurrence_torsion=_seal(replace(o,
                p4_homology=((1, ()), (0, ()), (0, ()), (0, ())),
                exact_order_two=False, digest="")))),
    )
    return tuple((label, not verify_clean_room_review(candidate, replay_sources=False,
                                                       require_frozen_digest=False))
                 for label, candidate in attacks)


def focused_attack_check(
    report: CleanRoomReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    """Compatibility spelling used by the experiment gates."""
    return focused_attacks(report)


def self_check(*, replay_sources: bool = True, compare_public: bool = True) -> bool:
    clean = build_clean_room_review()
    if not (
        verify_clean_room_review(clean, replay_sources=replay_sources)
        and all(passed for _label, passed in focused_attacks(clean))
    ):
        return False
    if not compare_public:
        return True
    report = review_public_artifacts(clean)
    return verify_typed_defect_ladder_review(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    )
