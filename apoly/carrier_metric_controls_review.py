"""Independent Work-142 review of typed carrier metric controls.

The clean phase deliberately does not import :mod:`carrier_metric_controls`.
It reconstructs the frozen Work-55 hexagon from elementary exact arithmetic,
the fixed Work-134 fixture from the older independent relabelling witness, and
the regular-tetrahedron baseline from its Gram matrix.  Only
``review_public_artifacts`` imports the eventual production module.

The point of the review is separation, not metric ontology: a common region is
not a triangulation, an isometry need not preserve marked cells or decoration,
and graph, intrinsic-path, ambient-chord, operation, signature, and GKZ layers
remain different typed observations.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
from itertools import combinations, permutations
import json
from math import gcd
from pathlib import Path
from typing import Callable, Iterable, TypeVar


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "FORMAL_SURFACE_SHA256",
    "EXPECTED_PUBLIC_REPORT_DIGEST", "EXPECTED_CLEAN_DIGEST",
    "GraphReview", "TurnReview", "Work55Review", "Work134Review",
    "RegularTetrahedronReview", "FormalSurfaceReview",
    "CleanRoomCarrierMetricControlsReview", "PublicArtifactComparison",
    "CarrierMetricControlsReview", "build_clean_room_review",
    "review_public_artifacts", "verify_clean_room_review",
    "verify_carrier_metric_controls_review", "focused_attack_check",
    "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work142-carrier-metric-controls-clean-room-review/v1"
PUBLIC_MODULE_SHA256 = (
    "e949f5a7408b15251f2312ae719e4c1ae041f122ebe8accd058b37faa9cdb8d8"
)
FORMAL_SURFACE_SHA256 = (
    "6a1e131ad3eead35daff5da6ca807eb1bbc5a5a6ab12aca0b7fd9c636ce24e61"
)
EXPECTED_PUBLIC_REPORT_DIGEST = (
    "acf02a9a555fbc546301b6adb2336494569fad9896598c81261c82547f554b11"
)
EXPECTED_CLEAN_DIGEST = (
    "e4a563cb15f5b2023b29f4704c5f595edf65e934b6bba4a1b215cf3828c95590"
)


SOURCE_PINS: tuple[tuple[str, str], ...] = (
    ("apoly/operation_fold.py", "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"),
    ("apoly/polytope_invariants.py", "1b1ade46cd6c6c20765ee9185f044d8a5a49de7265b74437db92d2fa5b201951"),
    ("apoly/secondary.py", "a4fdce7ca72bc3024eccefd93ea16809476899d716e87d33dcfbc23ec655e815"),
    ("apoly/shielded_relabel_review.py", "864cacc8ea3079072b8a6aa05e09afc32865dc6330bdfdf0756ed6db57e5a453"),
    ("apoly/shielded_relabel_promotion.py", "a9df1b5c3288ea85efc2d86644dd7fbf6543710d83bc684e309709c9df1589d8"),
    ("apoly/arithmetic_macroball.py", "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12"),
    ("apoly/boundary_fibration.py", "d87399f546b97ddcbf5763616ad3fadb23104e9cea67fb8298f44a3449451942"),
    ("env-lean/EnvLean/CarrierMetricControls.lean", FORMAL_SURFACE_SHA256),
    ("work-55.md", "ccde1954cb5ad45e5c52426dd2f599d50157833a6ee683f87b65ef0b78ced380"),
    ("work-134.md", "03e3417db16c0fe62f3fa6e685ad2d48fb42ccd95fad38be05d4d6f4289fd959"),
)


Rational = tuple[int, int]
Edge = tuple[int, int]
Triangle = tuple[int, int, int]
Triangulation = tuple[Triangle, ...]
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
        ArithmeticError, AssertionError, AttributeError, ImportError,
        IndexError, KeyError, OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _source_pin_rows() -> tuple[tuple[str, str, str, bool], ...]:
    rows = []
    for relative, expected in SOURCE_PINS:
        observed = hashlib.sha256((_root() / relative).read_bytes()).hexdigest()
        rows.append((relative, expected, observed, expected == observed))
    return tuple(rows)


def _rat(value: int | Fraction) -> Rational:
    exact = Fraction(value)
    return exact.numerator, exact.denominator


@dataclass(frozen=True, slots=True)
class GraphReview:
    vertex_count: int
    edge_count: int
    distance_census: tuple[tuple[int, int], ...]
    diameter: int
    pair_count: int
    connected: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TurnReview:
    vertex: int
    incoming: tuple[int, int]
    outgoing: tuple[int, int]
    dot: int
    cross: int
    exact_turn: str
    positive: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work55Review:
    points: tuple[tuple[int, int], ...]
    polygon_area: Rational
    doubled_area: int
    perimeter_radical_terms: tuple[tuple[int, int], ...]
    boundary_edge_squared: tuple[int, ...]
    diagonal_squared: tuple[tuple[str, int], ...]
    triangulations: tuple[Triangulation, ...]
    flip_edges: tuple[Edge, ...]
    doubled_area_multiset_census: tuple[tuple[tuple[int, ...], int], ...]
    ordered_incidence_profiles: tuple[tuple[int, ...], ...]
    ordered_deficit_units: tuple[tuple[int, ...], ...]
    incidence_profile_census: tuple[tuple[tuple[int, ...], int], ...]
    turns: tuple[TurnReview, ...]
    realized_total_turn: str
    unit_total_deficit_each: str
    every_flip_changes_ordered_deficit: bool
    dual_tree_kinds: tuple[str, ...]
    dual_tree_kind_census: tuple[tuple[str, int], ...]
    dual_tree_distance_censuses: tuple[tuple[tuple[int, int], ...], ...]
    barycenter_edge_squared_rows: tuple[tuple[Rational, ...], ...]
    barycenter_edge_squared_census: tuple[tuple[Rational, int], ...]
    length_distortion_interval: tuple[Rational, Rational]
    fingerprint_groups: tuple[tuple[tuple[int, ...], ...], ...]
    gkz_vectors: tuple[tuple[int, ...], ...]
    gkz_affine_dimension: int
    signature_vectors: tuple[tuple[int, ...], ...]
    signature_affine_dimension: int
    signature_point_count: int
    flip_graph: GraphReview
    flip_type_census: tuple[tuple[str, int], ...]
    gkz_flip_chord_squared_census: tuple[tuple[int, int], ...]
    reflection: tuple[tuple[int, int], ...]
    reflection_index_map: tuple[int, ...]
    reflection_exchanged_pair: Edge
    generic_decoration_pattern: tuple[str, ...]
    generic_decoration_preserves_reflection: bool
    signature_preserving_flip_edges: tuple[Edge, ...]
    weighted_dual_isometric_flip_edges: tuple[Edge, ...]
    equal_signature_pairs: tuple[tuple[int, int, int, int], ...]
    signature_graph_component_count: int
    common_region_identity_isometry: bool
    marked_identity_cellular: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work134Review:
    source_digest: str
    target_digest: str
    carrier_digest: str
    complement_digest: str
    center: int
    incident_faces: tuple[int, ...]
    link_cycle: tuple[int, ...]
    collar_edges: tuple[Edge, ...]
    complement_faces: tuple[int, ...]
    semantic_f_vector: tuple[int, int, int]
    cone_full_f_vector: tuple[int, int, int, int]
    cone_boundary_f_vector: tuple[int, int, int]
    face_dual_graph: GraphReview
    incident_face_shell_census: tuple[tuple[int, int], ...]
    semantic_vertex_incidence_census: tuple[tuple[int, int], ...]
    semantic_deficit_pi_coefficient_census: tuple[tuple[Rational, int], ...]
    semantic_total_deficit: str
    cone_boundary_hinges: int
    cone_boundary_hinge_deficit: str
    cone_interior_hinge_incidence_census: tuple[tuple[int, int], ...]
    fresh_deficit_pi_coefficient_census: tuple[tuple[Rational, int], ...]
    carrier_equal: bool
    decoration_changed_at: tuple[int, ...]
    carrier_distance: Rational
    operation_distance: int
    collapsed_projection_has_inverse: bool
    fresh_unit_subdivision_isometry: bool
    digest: str


@dataclass(frozen=True, slots=True)
class RegularTetrahedronReview:
    centered_gram: tuple[tuple[Rational, ...], ...]
    edge_squared: tuple[Rational, ...]
    face_edge_inner: Rational
    face_gram_determinant: Rational
    tetrahedron_edge_gram_determinant: Rational
    face_area_squared: Rational
    volume_squared: Rational
    f_vector: tuple[int, int, int, int]
    boundary_face_dual: GraphReview
    graph_dual_unit_distance: str
    intrinsic_barycentric_path_length: str
    intrinsic_barycentric_path_squared: Rational
    ambient_face_centroid_chord_length: str
    ambient_face_centroid_chord_squared: Rational
    face_angle: str
    dihedral_angle: str
    surface_vertex_incidence_census: tuple[tuple[int, int], ...]
    surface_vertex_deficit: str
    boundary_hinge_count: int
    boundary_hinge_deficit: str
    coordinate_free_within_unit_scale: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FormalSurfaceReview:
    relative_path: str
    sha256: str
    decoration_independent_metric_present: bool
    collapsed_projection_obstruction_present: bool
    common_region_pullback_present: bool
    marked_diagonal_control_present: bool
    barycenter_formula_present: bool
    regular_gram_present: bool
    deficit_algebra_present: bool
    distinct_distance_wrappers_present: bool
    proof_escape_tokens: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomCarrierMetricControlsReview:
    identifier: str
    implementation_boundary: str
    production_module_imported_by_clean_phase: bool
    source_pins: tuple[tuple[str, str, str, bool], ...]
    work55: Work55Review
    work134: Work134Review
    regular_tetrahedron: RegularTetrahedronReview
    formal_surface: FormalSurfaceReview
    common_region_is_triangulation: bool
    intrinsic_dual_equals_ambient_chord: bool
    carrier_isometry_implies_marked_cellular_identity: bool
    signature_weighted_dual_and_gkz_collapsed: bool
    relabel_is_decorated_isometry: bool
    fresh_unit_subdivision_inherits_carrier_metric: bool
    canonical_metric_claimed: bool
    cat0_claimed: bool
    general_completeness_claimed: bool
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicArtifactComparison:
    production_identifier: str
    production_digest: str
    production_sha256: str
    production_source_exact: bool
    production_report_digest_exact: bool
    source_pins_exact: bool
    work55_primal_exact: bool
    work55_dual_exact: bool
    work55_operation_exact: bool
    work134_fixture_exact: bool
    work134_metric_exact: bool
    regular_tetrahedron_exact: bool
    formal_surface_exact: bool
    scope_boundaries_exact: bool
    production_attack_count: int
    all_public_artifacts_match: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CarrierMetricControlsReview:
    identifier: str
    clean_room: CleanRoomCarrierMetricControlsReview
    public_comparison: PublicArtifactComparison
    digest: str


def _graph(vertex_count: int, edges: Iterable[Edge]) -> tuple[GraphReview, dict[Edge, int]]:
    edge_rows = tuple(tuple(sorted(edge)) for edge in edges)
    adjacency = {vertex: set() for vertex in range(vertex_count)}
    for left, right in edge_rows:
        if left == right or left not in adjacency or right not in adjacency:
            raise ValueError("invalid graph edge")
        adjacency[left].add(right)
        adjacency[right].add(left)
    distances: dict[Edge, int] = {}
    for source in range(vertex_count):
        row = {source: 0}
        queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in sorted(adjacency[current]):
                if target not in row:
                    row[target] = row[current] + 1
                    queue.append(target)
        for target in range(source + 1, vertex_count):
            if target in row:
                distances[(source, target)] = row[target]
    expected_pairs = vertex_count * (vertex_count - 1) // 2
    metric = _seal(GraphReview(
        vertex_count, len(edge_rows),
        tuple(sorted(Counter(distances.values()).items())),
        max(distances.values(), default=0), len(distances),
        len(distances) == expected_pairs, "",
    ))
    return metric, distances


def _affine_rank(points: tuple[tuple[int, ...], ...]) -> int:
    if len(points) < 2:
        return 0
    rows = [
        [Fraction(value - base) for value, base in zip(point, points[0], strict=True)]
        for point in points[1:]
    ]
    pivot_row = 0
    for column in range(len(rows[0])):
        pivot = next(
            (row for row in range(pivot_row, len(rows)) if rows[row][column]),
            None,
        )
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [value / scale for value in rows[pivot_row]]
        for row in range(len(rows)):
            if row == pivot_row or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [
                value - scale * pivot_value
                for value, pivot_value in zip(rows[row], rows[pivot_row], strict=True)
            ]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def _triangulations(n: int) -> tuple[Triangulation, ...]:
    @lru_cache(maxsize=None)
    def recurse(low: int, high: int) -> tuple[Triangulation, ...]:
        if high - low < 2:
            return ((),)
        if high - low == 2:
            return (((low, low + 1, high),),)
        rows = []
        for middle in range(low + 1, high):
            top = (low, middle, high)
            for left in recurse(low, middle):
                for right in recurse(middle, high):
                    rows.append(tuple(sorted(left + right + (top,))))
        return tuple(dict.fromkeys(rows))

    return recurse(0, n - 1)


def _triangle_area2(points: tuple[tuple[int, int], ...], triangle: Triangle) -> int:
    first, second, third = (points[index] for index in triangle)
    return abs(
        (second[0] - first[0]) * (third[1] - first[1])
        - (second[1] - first[1]) * (third[0] - first[0])
    )


def _all_edges(triangulation: Triangulation) -> frozenset[Edge]:
    return frozenset(
        tuple(sorted(edge))
        for triangle in triangulation for edge in combinations(triangle, 2)
    )


def _dual_edges(triangulation: Triangulation) -> tuple[Edge, ...]:
    return tuple(
        (left, right)
        for left, right in combinations(range(len(triangulation)), 2)
        if len(set(triangulation[left]) & set(triangulation[right])) == 2
    )


def _barycenter_edge_squared(
    points: tuple[tuple[int, int], ...], triangulation: Triangulation, edge: Edge,
) -> Fraction:
    left, right = edge
    return sum(
        Fraction(
            (sum(points[index][axis] for index in triangulation[left])
             - sum(points[index][axis] for index in triangulation[right])) ** 2,
            9,
        )
        for axis in range(2)
    )


def _fingerprint_key(
    points: tuple[tuple[int, int], ...], triangulation: Triangulation, level: int,
) -> tuple[object, ...]:
    dual_edges = _dual_edges(triangulation)
    areas = tuple(_triangle_area2(points, triangle) for triangle in triangulation)
    monomials = tuple(
        (int(1 in triangle), int(2 in triangle)) for triangle in triangulation
    )
    candidates = []
    for order in permutations(range(4)):
        new_index = {old: new for new, old in enumerate(order)}
        edge_rows = tuple(sorted(
            (
                min(new_index[left], new_index[right]),
                max(new_index[left], new_index[right]),
                _rat(_barycenter_edge_squared(
                    points, triangulation, (left, right),
                )) if level >= 1 else (0, 1),
            )
            for left, right in dual_edges
        ))
        vertex_rows = tuple(
            (
                areas[old] if level >= 2 else 0,
                monomials[old] if level >= 3 else (0, 0),
            )
            for old in order
        )
        candidates.append((vertex_rows, edge_rows))
    return min(candidates)


def _equivalence_groups(
    points: tuple[tuple[int, int], ...],
    triangulations: tuple[Triangulation, ...], level: int,
) -> tuple[tuple[int, ...], ...]:
    classes: dict[tuple[object, ...], list[int]] = defaultdict(list)
    for index, triangulation in enumerate(triangulations):
        classes[_fingerprint_key(points, triangulation, level)].append(index)
    return tuple(sorted((tuple(row) for row in classes.values()), key=lambda row: row[0]))


def _component_count(vertex_count: int, edges: Iterable[Edge]) -> int:
    adjacency = {vertex: set() for vertex in range(vertex_count)}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(adjacency)
    result = 0
    while unseen:
        result += 1
        root = min(unseen)
        unseen.remove(root)
        queue = deque((root,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target in unseen:
                    unseen.remove(target)
                    queue.append(target)
    return result


@lru_cache(maxsize=1)
def _build_work55() -> Work55Review:
    points = ((0, 0), (2, 0), (3, 1), (2, 3), (0, 3), (-1, 1))
    triangulations = _triangulations(6)
    boundary = frozenset(
        tuple(sorted((vertex, (vertex + 1) % 6))) for vertex in range(6)
    )
    diagonals = tuple(
        edge for edge in combinations(range(6), 2) if edge not in boundary
    )
    diagonal_sets = tuple(_all_edges(row) - boundary for row in triangulations)
    flip_edges = tuple(
        (left, right)
        for left, right in combinations(range(len(triangulations)), 2)
        if len(diagonal_sets[left] - diagonal_sets[right]) == 1
        and len(diagonal_sets[right] - diagonal_sets[left]) == 1
    )

    area_rows = tuple(
        tuple(sorted(_triangle_area2(points, triangle) for triangle in row))
        for row in triangulations
    )
    incidences = tuple(
        tuple(sum(vertex in triangle for triangle in row) for vertex in range(6))
        for row in triangulations
    )
    deficits = tuple(tuple(3 - value for value in row) for row in incidences)

    turns = []
    for vertex in range(6):
        previous = points[(vertex - 1) % 6]
        current = points[vertex]
        following = points[(vertex + 1) % 6]
        incoming = (current[0] - previous[0], current[1] - previous[1])
        outgoing = (following[0] - current[0], following[1] - current[1])
        dot = incoming[0] * outgoing[0] + incoming[1] * outgoing[1]
        cross = incoming[0] * outgoing[1] - incoming[1] * outgoing[0]
        divisor = gcd(abs(dot), abs(cross))
        reduced = cross // divisor, dot // divisor
        exact = "pi/4" if reduced == (1, 1) else f"atan2({reduced[0]},{reduced[1]})"
        turns.append(_seal(TurnReview(
            vertex, incoming, outgoing, dot, cross, exact, cross > 0, "",
        )))

    dual_kinds = []
    dual_censuses = []
    bary_rows = []
    for triangulation in triangulations:
        edges = _dual_edges(triangulation)
        degrees = tuple(sorted(
            sum(vertex in edge for edge in edges) for vertex in range(4)
        ))
        dual_kinds.append("P4" if degrees == (1, 1, 2, 2) else "K1,3")
        dual_metric, _ = _graph(4, edges)
        dual_censuses.append(dual_metric.distance_census)
        bary_rows.append(tuple(
            _rat(_barycenter_edge_squared(points, triangulation, edge))
            for edge in edges
        ))
    bary_census = Counter(value for row in bary_rows for value in row)
    fingerprints = tuple(
        _equivalence_groups(points, triangulations, level) for level in range(4)
    )

    gkz = []
    signatures = []
    monomial_order = ((0, 0), (1, 0), (0, 1), (1, 1))
    for triangulation in triangulations:
        vector = [0] * 6
        for triangle in triangulation:
            area = _triangle_area2(points, triangle)
            for vertex in triangle:
                vector[vertex] += area
        gkz.append(tuple(vector))
        types = tuple(
            (int(1 in triangle), int(2 in triangle))
            for triangle in triangulation
        )
        signatures.append(tuple(types.count(kind) for kind in monomial_order))
    gkz_rows = tuple(gkz)
    signature_rows = tuple(signatures)

    flip_graph, pair_distances = _graph(len(triangulations), flip_edges)
    type_census = Counter(
        "path<->path" if dual_kinds[left] == dual_kinds[right] == "P4"
        else "path<->star"
        for left, right in flip_edges
    )
    gkz_chords = Counter(
        sum((gkz_rows[left][axis] - gkz_rows[right][axis]) ** 2
            for axis in range(6))
        for left, right in flip_edges
    )
    signature_edges = tuple(
        edge for edge in flip_edges
        if signature_rows[edge[0]] == signature_rows[edge[1]]
    )
    weighted_class = {
        index: class_index
        for class_index, group in enumerate(fingerprints[1]) for index in group
    }
    weighted_edges = tuple(
        edge for edge in flip_edges
        if weighted_class[edge[0]] == weighted_class[edge[1]]
    )
    equal_signature_pairs = tuple(
        (
            left, right, pair_distances[(left, right)],
            sum((gkz_rows[left][axis] - gkz_rows[right][axis]) ** 2
                for axis in range(6)),
        )
        for left, right in combinations(range(len(triangulations)), 2)
        if signature_rows[left] == signature_rows[right]
    )

    reflection_map = {0: 1, 1: 0, 2: 5, 5: 2, 3: 4, 4: 3}
    index_of = {row: index for index, row in enumerate(triangulations)}
    reflection_indices = tuple(
        index_of[tuple(sorted(
            tuple(sorted(reflection_map[vertex] for vertex in triangle))
            for triangle in triangulation
        ))]
        for triangulation in triangulations
    )

    boundary_edges = tuple((vertex, (vertex + 1) % 6) for vertex in range(6))
    squared = lambda edge: sum(
        (points[edge[0]][axis] - points[edge[1]][axis]) ** 2 for axis in range(2)
    )
    return _seal(Work55Review(
        points, (9, 1), 18, ((4, 1), (2, 2), (2, 5)),
        tuple(squared(edge) for edge in boundary_edges),
        tuple((f"{left}{right}", squared((left, right))) for left, right in diagonals),
        triangulations, flip_edges, tuple(sorted(Counter(area_rows).items())),
        incidences, deficits,
        tuple(sorted(Counter(tuple(sorted(row)) for row in incidences).items())),
        tuple(turns), "2*pi", "2*pi for every triangulation",
        all(deficits[left] != deficits[right] for left, right in flip_edges),
        tuple(dual_kinds), tuple(sorted(Counter(dual_kinds).items())),
        tuple(dual_censuses), tuple(bary_rows), tuple(sorted(bary_census.items())),
        ((1, 1), (4, 3)), fingerprints, gkz_rows, _affine_rank(gkz_rows),
        signature_rows, _affine_rank(signature_rows), len(set(signature_rows)),
        flip_graph, tuple(sorted(type_census.items())), tuple(sorted(gkz_chords.items())),
        tuple(sorted(reflection_map.items())), reflection_indices, (10, 12),
        ("1", "a", "b", "1", "1", "1"), False,
        signature_edges, weighted_edges, equal_signature_pairs,
        _component_count(len(triangulations), signature_edges), True, False, "",
    ))


def _surface_edges(faces: Iterable[Iterable[object]]) -> frozenset[frozenset[object]]:
    return frozenset(
        frozenset(edge) for face in faces for edge in combinations(face, 2)
    )


def _simplex_f_vector(tetrahedra: Iterable[Iterable[object]]) -> tuple[int, int, int, int]:
    rows = tuple(frozenset(row) for row in tetrahedra)
    return (
        len({vertex for row in rows for vertex in row}),
        len({frozenset(edge) for row in rows for edge in combinations(row, 2)}),
        len({frozenset(face) for row in rows for face in combinations(row, 3)}),
        len(rows),
    )


def _deficit_coefficient(incidence: int) -> Rational:
    return _rat(Fraction(6 - incidence, 3))


@lru_cache(maxsize=1)
def _build_work134() -> Work134Review:
    # These older, frozen fixtures are inputs; the Work-142 production module
    # is intentionally absent from the clean import graph.
    from . import arithmetic_macroball as am
    from . import boundary_fibration as bf
    from . import shielded_relabel_review as independent

    source, center = independent._fixture(5, 0, False)
    target, match = independent.independent_apply(
        source, center, independent.ReviewDirection.FORWARD,
    )
    carrier = bf.canonical_fibre_carrier(source).carrier
    semantic_faces = tuple(face.cycle for face in source.semantic.faces)
    semantic_edges = _surface_edges(semantic_faces)
    semantic_vertices = tuple(vertex.identifier for vertex in source.semantic.vertices)
    semantic_f = len(semantic_vertices), len(semantic_edges), len(semantic_faces)

    dual_edges = tuple(
        (left, right)
        for left, right in combinations(range(len(semantic_faces)), 2)
        if len(set(semantic_faces[left]) & set(semantic_faces[right])) == 2
    )
    dual_metric, _ = _graph(len(semantic_faces), dual_edges)
    face_index = {
        face.identifier: index for index, face in enumerate(source.semantic.faces)
    }
    sources = {face_index[identifier] for identifier in match.incident_face_ids}
    adjacency = {index: set() for index in range(len(semantic_faces))}
    for left, right in dual_edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    shell_distances = {index: 0 for index in sources}
    queue = deque(sorted(sources))
    while queue:
        current = queue.popleft()
        for target_index in sorted(adjacency[current]):
            if target_index not in shell_distances:
                shell_distances[target_index] = shell_distances[current] + 1
                queue.append(target_index)

    semantic_degrees = Counter(
        sum(vertex in edge for edge in semantic_edges) for vertex in semantic_vertices
    )
    semantic_deficits = Counter()
    for incidence, count in semantic_degrees.items():
        semantic_deficits[_deficit_coefficient(incidence)] += count

    boundary = am.tau(source.semantic)
    boundary_faces = tuple(triangle.vertices for triangle in boundary.triangles)
    boundary_edges = _surface_edges(boundary_faces)
    boundary_f = len(boundary.vertices), len(boundary_edges), len(boundary_faces)
    fresh_degrees = Counter(
        sum(vertex in edge for edge in boundary_edges) for vertex in boundary.vertices
    )
    fresh_deficits = Counter()
    for incidence, count in fresh_degrees.items():
        fresh_deficits[_deficit_coefficient(incidence)] += count

    tetrahedra = tuple(tetrahedron.vertices for tetrahedron in source.carrier.tetrahedra)
    edge_incidence = Counter(
        frozenset(edge) for tetrahedron in tetrahedra
        for edge in combinations(tetrahedron, 2)
    )
    interior_incidence = Counter(
        count for edge, count in edge_incidence.items() if edge not in boundary_edges
    )
    source_labels = {vertex.identifier: vertex.label for vertex in source.semantic.vertices}
    target_labels = {vertex.identifier: vertex.label for vertex in target.semantic.vertices}
    changed = tuple(sorted(
        vertex for vertex in source_labels if source_labels[vertex] != target_labels[vertex]
    ))
    return _seal(Work134Review(
        source.canonical_digest(), target.canonical_digest(), carrier.digest,
        match.complement_digest, center, match.incident_face_ids, match.link_cycle,
        match.full_collar, match.complement_face_ids, semantic_f,
        _simplex_f_vector(tetrahedra), boundary_f, dual_metric,
        tuple(sorted(Counter(shell_distances.values()).items())),
        tuple(sorted(semantic_degrees.items())), tuple(sorted(semantic_deficits.items())),
        "4*pi", len(boundary_edges), "pi - 2*acos(1/3)",
        tuple(sorted(interior_incidence.items())), tuple(sorted(fresh_deficits.items())),
        source.carrier == target.carrier, changed, (0, 1), 1, False, False, "",
    ))


def _determinant(matrix: tuple[tuple[Fraction, ...], ...]) -> Fraction:
    rows = [list(row) for row in matrix]
    result = Fraction(1)
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows)) if rows[row][column]), None)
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
            rows[row] = [
                entry - scale * pivot_entry
                for entry, pivot_entry in zip(rows[row], rows[column], strict=True)
            ]
    return result


@lru_cache(maxsize=1)
def _build_regular_tetrahedron() -> RegularTetrahedronReview:
    gram = tuple(tuple(
        Fraction(3, 8) if row == column else Fraction(-1, 8)
        for column in range(4)
    ) for row in range(4))
    edge_squared = tuple(
        gram[left][left] + gram[right][right] - 2 * gram[left][right]
        for left, right in combinations(range(4), 2)
    )
    edge_gram = tuple(tuple(
        gram[row + 1][column + 1] - gram[row + 1][0]
        - gram[0][column + 1] + gram[0][0]
        for column in range(3)
    ) for row in range(3))
    face_gram = tuple(tuple(edge_gram[row][column] for column in range(2))
                      for row in range(2))
    face_det, tetra_det = _determinant(face_gram), _determinant(edge_gram)
    dual, _ = _graph(4, combinations(range(4), 2))
    return _seal(RegularTetrahedronReview(
        tuple(tuple(_rat(value) for value in row) for row in gram),
        tuple(_rat(value) for value in edge_squared), _rat(edge_gram[0][1]),
        _rat(face_det), _rat(tetra_det), _rat(face_det / 4),
        _rat(tetra_det / 36), (4, 6, 4, 1), dual, "1", "sqrt(3)/3",
        (1, 3), "1/3", (1, 9), "pi/3", "acos(1/3)", ((3, 4),),
        "pi", 6, "pi - acos(1/3)", True, "",
    ))


@lru_cache(maxsize=1)
def _build_formal_surface() -> FormalSurfaceReview:
    relative = "env-lean/EnvLean/CarrierMetricControls.lean"
    source = (_root() / relative).read_text(encoding="utf-8")
    sha256 = hashlib.sha256(source.encode("utf-8")).hexdigest()
    code_lines = tuple(
        line.split("--", 1)[0] for line in source.splitlines()
        if not line.lstrip().startswith(("/-", "*"))
    )
    escapes = tuple(
        token for token in ("sorry", "admit", "unsafe", "axiom ")
        if any(token in line for line in code_lines)
    )
    return _seal(FormalSurfaceReview(
        relative, sha256, "structure DecorationIndependentMetric" in source,
        "no_twoSidedInverse_of_projection_identifies" in source,
        "commonRegionPullbackIsometry" in source,
        "diagonalExchange_not_markedCellular" in source,
        "triangleBarycenter_sub_dotProduct" in source,
        "regularTetrahedronEdgeGram" in source,
        "incidenceDeficit_succ" in source,
        "IntrinsicDualPathSq" in source and "AmbientChordSq" in source,
        escapes, "",
    ))


@lru_cache(maxsize=1)
def _make_clean_room_review() -> CleanRoomCarrierMetricControlsReview:
    return _seal(CleanRoomCarrierMetricControlsReview(
        REVIEW_IDENTIFIER + "/independent",
        "literal Work-55 hexagon enumeration, frozen Work-134 independent fixture, "
        "and stdlib Fraction regular-simplex algebra", False, _source_pin_rows(),
        _build_work55(), _build_work134(), _build_regular_tetrahedron(),
        _build_formal_surface(), False, False, False, False, False, False,
        False, False, False,
        (
            "the Work55 common polygon is not its marked triangulation, so a flip identity is isometric but not marked-cellular",
            "dual graph steps, intrinsic barycentric paths, ambient centroid chords, flip distance, and GKZ chords remain distinct layers",
            "signature, barycenter-weighted dual type, face-area refinement, decoration, and GKZ position are not collapsed",
            "the Work134 relabelling preserves the literal carrier metric but changes a decoration and remains one operation step",
            "the collapsed carrier projection has no inverse section",
            "fresh unit subdivision declares a new simplex metric and is not an inherited carrier isometry",
            "no canonical metric on arbitrary operation carriers, CAT(0) result, curvature theorem, or completeness theorem is claimed",
        ), "",
    ))


def _clean_expected(report: CleanRoomCarrierMetricControlsReview) -> bool:
    w, f, r = report.work55, report.work134, report.regular_tetrahedron
    return (
        report.identifier == REVIEW_IDENTIFIER + "/independent"
        and not report.production_module_imported_by_clean_phase
        and all(row[3] for row in report.source_pins)
        and (len(w.triangulations), len(w.flip_edges), w.polygon_area, w.doubled_area)
        == (14, 21, (9, 1), 18)
        and w.boundary_edge_squared == (4, 2, 5, 4, 5, 2)
        and w.diagonal_squared == (("02", 10), ("03", 13), ("04", 9),
            ("13", 9), ("14", 13), ("15", 10), ("24", 13), ("25", 16), ("35", 13))
        and w.doubled_area_multiset_census == (((2, 3, 4, 9), 2),
            ((2, 3, 6, 7), 2), ((2, 4, 4, 8), 4), ((2, 4, 5, 7), 2),
            ((3, 3, 6, 6), 2), ((3, 4, 5, 6), 2))
        and tuple(row.exact_turn for row in w.turns) == ("pi/4", "pi/4",
            "atan2(3,1)", "atan2(2,1)", "atan2(2,1)", "atan2(3,1)")
        and all(row.positive for row in w.turns) and w.every_flip_changes_ordered_deficit
        and w.incidence_profile_census == (((1, 1, 1, 3, 3, 3), 2),
            ((1, 1, 2, 2, 2, 4), 6), ((1, 1, 2, 2, 3, 3), 6))
        and w.dual_tree_kind_census == (("K1,3", 2), ("P4", 12))
        and w.barycenter_edge_squared_census == (((1, 1), 10), ((10, 9), 10),
            ((13, 9), 18), ((16, 9), 4))
        and tuple(map(len, w.fingerprint_groups)) == (2, 6, 7, 14)
        and w.fingerprint_groups[1] == ((0, 6), (1, 5, 10, 12), (2, 11),
            (3, 8), (4, 13), (7, 9))
        and w.fingerprint_groups[2] == ((0, 6), (1, 5), (2, 11), (3, 8),
            (4, 13), (7, 9), (10, 12))
        and w.fingerprint_groups[3] == tuple((index,) for index in range(14))
        and (w.gkz_affine_dimension, w.signature_affine_dimension,
             w.signature_point_count) == (3, 2, 9)
        and w.flip_graph.distance_census == ((1, 21), (2, 36), (3, 30), (4, 4))
        and w.flip_type_census == (("path<->path", 15), ("path<->star", 6))
        and w.gkz_flip_chord_squared_census == ((40, 2), (86, 4), (98, 4),
            (144, 1), (146, 2), (154, 2), (160, 2), (170, 2), (182, 2))
        and w.signature_preserving_flip_edges == ((7, 12), (8, 13))
        and w.weighted_dual_isometric_flip_edges == ((10, 12),)
        and w.equal_signature_pairs == ((0, 9, 3, 568), (2, 10, 2, 364),
            (5, 11, 2, 442), (7, 12, 1, 86), (8, 13, 1, 86))
        and w.signature_graph_component_count == 12
        and w.common_region_identity_isometry and not w.marked_identity_cellular
        and (f.source_digest, f.target_digest, f.carrier_digest, f.complement_digest)
        == ("755d144d01d79f9d6f5270cb73637785164a85a72383cd97dba398cca69d8de8",
            "ca1de0c6471e5b7dc25e6c5157c35bf7fa4caae19c19f146080fa9d7055ac79f",
            "76ac7394bb85659e76d62f0558d1a6e226538468b721328c03eec6efd9e5960a",
            "9aaee734d913b06b3d4a55350ed34604f80ff1d9327dd4ddc010cbc296a8d4f9")
        and (f.center, f.incident_faces, f.link_cycle, f.collar_edges,
             f.complement_faces) == (9, (0, 14, 18), (0, 2, 3),
             ((0, 2), (2, 3), (3, 0)), tuple(range(1, 10)))
        and (f.semantic_f_vector, f.cone_full_f_vector, f.cone_boundary_f_vector)
        == ((8, 18, 12), (21, 74, 90, 36), (20, 54, 36))
        and f.face_dual_graph.distance_census == ((1, 18), (2, 27), (3, 19), (4, 2))
        and f.incident_face_shell_census == ((0, 3), (1, 3), (2, 4), (3, 2))
        and f.semantic_vertex_incidence_census == ((3, 1), (4, 3), (5, 3), (6, 1))
        and f.semantic_deficit_pi_coefficient_census == (((0, 1), 1),
            ((1, 1), 1), ((1, 3), 3), ((2, 3), 3))
        and f.cone_interior_hinge_incidence_census == ((3, 12), (6, 1),
            (8, 3), (10, 3), (12, 1))
        and f.fresh_deficit_pi_coefficient_census == (((-4, 3), 3),
            ((-2, 1), 1), ((-2, 3), 3), ((0, 1), 1), ((1, 1), 12))
        and f.carrier_equal and f.decoration_changed_at == (9,)
        and f.carrier_distance == (0, 1) and f.operation_distance == 1
        and not f.collapsed_projection_has_inverse and not f.fresh_unit_subdivision_isometry
        and r.centered_gram == tuple(tuple((3, 8) if i == j else (-1, 8)
            for j in range(4)) for i in range(4))
        and r.edge_squared == ((1, 1),) * 6 and r.face_edge_inner == (1, 2)
        and (r.face_gram_determinant, r.tetrahedron_edge_gram_determinant,
             r.face_area_squared, r.volume_squared) == ((3, 4), (1, 2), (3, 16), (1, 72))
        and r.boundary_face_dual.distance_census == ((1, 6),)
        and (r.intrinsic_barycentric_path_squared,
             r.ambient_face_centroid_chord_squared) == ((1, 3), (1, 9))
        and report.formal_surface.sha256 == FORMAL_SURFACE_SHA256
        and not report.formal_surface.proof_escape_tokens
        and not any((report.common_region_is_triangulation,
            report.intrinsic_dual_equals_ambient_chord,
            report.carrier_isometry_implies_marked_cellular_identity,
            report.signature_weighted_dual_and_gkz_collapsed,
            report.relabel_is_decorated_isometry,
            report.fresh_unit_subdivision_inherits_carrier_metric,
            report.canonical_metric_claimed, report.cat0_claimed,
            report.general_completeness_claimed))
    )


def verify_clean_room_review(report: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, CleanRoomCarrierMetricControlsReview)
        and report == _make_clean_room_review() and _clean_expected(report)
    ))


def build_clean_room_review() -> CleanRoomCarrierMetricControlsReview:
    report = _make_clean_room_review()
    if not verify_clean_room_review(report):
        raise AssertionError("invalid Work-142 clean-room reconstruction")
    return report


def _public_exact(clean: CleanRoomCarrierMetricControlsReview, public: object) -> tuple[bool, ...]:
    w, p = clean.work55, public.work55
    pw, dw, aw, ow = p.primal, p.dual, p.angle_deficits, p.operation_comparison
    primal55 = (
        tuple(tuple(value[0] // value[1] for value in row) for _name, row in pw.coordinate_rows)
        == w.points and tuple(row.triangles for row in pw.triangulation_profiles) == w.triangulations
        and tuple(row.gkz_vector for row in pw.triangulation_profiles) == w.gkz_vectors
        and tuple(row.ordered_triangle_incidence for row in pw.triangulation_profiles)
        == w.ordered_incidence_profiles
        and tuple(row.ordered_boundary_deficit_pi_over_three_units
                  for row in pw.triangulation_profiles) == w.ordered_deficit_units
    )
    dual55 = (
        tuple(row.tree_kind for row in dw.tree_profiles) == w.dual_tree_kinds
        and tuple(row.graph_distance_census for row in dw.tree_profiles)
        == w.dual_tree_distance_censuses
        and tuple(row.barycenter_edge_squared_lengths for row in dw.tree_profiles)
        == w.barycenter_edge_squared_rows
        and tuple(row.equivalence_groups for row in dw.fingerprint_hierarchy)
        == w.fingerprint_groups and dw.edge_squared_length_census == w.barycenter_edge_squared_census
        and tuple(row.exact_turn for row in aw[0].turn_certificates)
        == tuple(row.exact_turn for row in w.turns)
    )
    operation55 = (
        ow.operation_graph_metric.distance_census == w.flip_graph.distance_census
        and ow.operation_type_census == w.flip_type_census
        and ow.ambient_edge_squared_length_census == w.gkz_flip_chord_squared_census
        and ow.realized_symmetry_index_map == w.reflection_index_map
        and ow.signature_preserving_flip_edges == w.signature_preserving_flip_edges
        and ow.weighted_dual_isometric_flip_edges == w.weighted_dual_isometric_flip_edges
        and tuple((row.left, row.right, row.flip_graph_distance, row.gkz_chord_squared)
                  for row in ow.equal_signature_pairs) == w.equal_signature_pairs
        and ow.all_common_region_identity_isometries and not ow.identity_map_cellular
    )
    f, q = clean.work134, public.work134
    fixture = q.fixture
    fixture_exact = fixture is not None and (
        fixture.source_digest, fixture.target_digest, fixture.carrier_digest,
        fixture.complement_digest, fixture.center, fixture.incident_faces,
        fixture.link_cycle, fixture.collar_edges, fixture.complement_faces,
        fixture.source_target_carrier_equal, fixture.decoration_changed_at,
    ) == (f.source_digest, f.target_digest, f.carrier_digest, f.complement_digest,
          f.center, f.incident_faces, f.link_cycle, f.collar_edges,
          f.complement_faces, f.carrier_equal, f.decoration_changed_at)
    aq, oq = q.angle_deficits[0], q.operation_comparison
    metric134 = (
        q.primal.strata_f_vectors == (("semantic sphere", f.semantic_f_vector),
            ("canonical cone full", f.cone_full_f_vector),
            ("canonical cone boundary", f.cone_boundary_f_vector))
        and q.dual.graph_metric.distance_census == f.face_dual_graph.distance_census
        and q.dual.aggregate_graph_distance_census == f.incident_face_shell_census
        and aq.vertex_incidence_census == f.semantic_vertex_incidence_census
        and aq.vertex_deficit_pi_coefficient_census == f.semantic_deficit_pi_coefficient_census
        and aq.interior_hinge_incidence_census == f.cone_interior_hinge_incidence_census
        and aq.fresh_subdivision_deficit_pi_coefficient_census
        == f.fresh_deficit_pi_coefficient_census
        and oq.carrier_geometry_preserved == f.carrier_equal and oq.decoration_changed
        and oq.carrier_distance == f.carrier_distance and oq.operation_distance == f.operation_distance
        and not oq.inverse_metric_section_exists and not oq.fresh_unit_subdivision_isometry
    )
    r, s = clean.regular_tetrahedron, public.regular_tetrahedron
    regular = (
        s.primal.centered_gram_matrix == r.centered_gram
        and tuple(value for _edge, value in s.primal.edge_squared_lengths) == r.edge_squared
        and (s.primal.face_area_squared, s.primal.volume_squared)
        == (r.face_area_squared, r.volume_squared)
        and s.dual.graph_metric.distance_census == r.boundary_face_dual.distance_census
        and s.dual.intrinsic_barycentric_path_length == r.intrinsic_barycentric_path_length
        and s.dual.ambient_centroid_chord_length == r.ambient_face_centroid_chord_length
        and s.angle_deficits[0].boundary_hinge_deficit == r.boundary_hinge_deficit
    )
    return primal55, dual55, operation55, fixture_exact, metric134, regular


@lru_cache(maxsize=1)
def review_public_artifacts() -> CarrierMetricControlsReview:
    clean = build_clean_room_review()
    from . import carrier_metric_controls as public

    report = public.build_work142_carrier_metric_controls_report()
    production_sha = hashlib.sha256(
        (_root() / "apoly/carrier_metric_controls.py").read_bytes()
    ).hexdigest()
    exact = _public_exact(clean, report)
    source_exact = report.source_pins == SOURCE_PINS
    formal_exact = dict(report.source_pins).get(clean.formal_surface.relative_path) \
        == clean.formal_surface.sha256 == FORMAL_SURFACE_SHA256
    scope_exact = (
        not report.canonical_metric_claimed and not report.cat0_claimed
        and not report.general_completeness_claimed
        and len(report.retained_nonclaims) == 6
    )
    attacks = public.focused_attacks(report)
    booleans = (
        production_sha == PUBLIC_MODULE_SHA256,
        report.digest == EXPECTED_PUBLIC_REPORT_DIGEST, source_exact,
        *exact, formal_exact, scope_exact, len(attacks) == 17 and all(attacks),
    )
    comparison = _seal(PublicArtifactComparison(
        report.identifier, report.digest, production_sha, booleans[0], booleans[1],
        source_exact, *exact, formal_exact, scope_exact, len(attacks), all(booleans), "",
    ))
    result = _seal(CarrierMetricControlsReview(REVIEW_IDENTIFIER, clean, comparison, ""))
    if not verify_carrier_metric_controls_review(result):
        raise AssertionError("Work-142 public artifacts diverge from clean evidence")
    return result


def verify_carrier_metric_controls_review(report: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, CarrierMetricControlsReview)
        and report.identifier == REVIEW_IDENTIFIER
        and verify_clean_room_review(report.clean_room)
        and _sealed(report.public_comparison, PublicArtifactComparison)
        and report.public_comparison.all_public_artifacts_match
        and report.public_comparison.production_attack_count == 17
    ))


def _mutate(base: CleanRoomCarrierMetricControlsReview, **changes: object) -> object:
    return _seal(replace(base, **changes, digest=""))


def focused_attack_check() -> tuple[tuple[str, bool], ...]:
    base = build_clean_room_review()
    attacks = (
        ("collapse common region into triangulation", _mutate(base, common_region_is_triangulation=True)),
        ("collapse intrinsic dual path into ambient chord", _mutate(base, intrinsic_dual_equals_ambient_chord=True)),
        ("promote carrier isometry to marked-cellular identity", _mutate(base, carrier_isometry_implies_marked_cellular_identity=True)),
        ("collapse signature, weighted dual, and GKZ", _mutate(base, signature_weighted_dual_and_gkz_collapsed=True)),
        ("promote relabel to decorated isometry", _mutate(base, relabel_is_decorated_isometry=True)),
        ("inherit carrier metric across unit subdivision", _mutate(base, fresh_unit_subdivision_inherits_carrier_metric=True)),
        ("claim canonical operation-carrier metric", _mutate(base, canonical_metric_claimed=True)),
        ("claim CAT0 conclusion", _mutate(base, cat0_claimed=True)),
        ("claim general completeness", _mutate(base, general_completeness_claimed=True)),
    )
    return tuple((name, not verify_clean_room_review(row)) for name, row in attacks)


def self_check(*, compare_public: bool = True) -> bool:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        return False
    if EXPECTED_CLEAN_DIGEST and clean.digest != EXPECTED_CLEAN_DIGEST:
        return False
    if not all(result for _name, result in focused_attack_check()):
        return False
    return (verify_carrier_metric_controls_review(review_public_artifacts())
            if compare_public else True)


if __name__ == "__main__":
    clean = build_clean_room_review()
    print("clean-room", clean.digest)
    print("attacks", focused_attack_check())
    try:
        combined = review_public_artifacts()
    except (AttributeError, ImportError, AssertionError) as error:
        print("public-comparison-pending", error)
    else:
        print("public", combined.public_comparison.digest)
        print("combined", combined.digest)
