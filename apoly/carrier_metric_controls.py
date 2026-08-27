"""Work 142 exact carrier metric controls in three frozen finite scopes.

Primal carrier metrics, dual-face metrics, angle deficits, and operation
metrics are separate typed records.  A common-region isometry need not be a
cellular identity, an unchanged carrier need not preserve its decoration, and
graph-dual, intrinsic barycentric, and ambient centroid distances are never
identified.  All Euclidean claims below are confined to the pinned Work-55
realization, the selected Work-134 independent-review fixture under declared
unit-simplex conventions, or the abstract unit regular tetrahedron baseline.
No canonical metric, CAT(0) conclusion, or general completeness theorem is
claimed.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass, fields, is_dataclass, replace
from functools import lru_cache
import hashlib
from itertools import combinations, permutations
from math import gcd
from pathlib import Path
from typing import Callable, Iterable

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import operation_fold as of
from . import polytope_invariants as pi
from . import secondary as sec
from . import shielded_relabel_promotion as promotion
from . import shielded_relabel_review as independent


__all__ = [
    "WORK142_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "GraphDistanceCensus",
    "TurnCertificate", "TriangulationPrimalProfile", "DualTreeProfile",
    "FingerprintLevel", "EqualSignaturePair", "FixtureControl",
    "PrimalMetricRecord", "DualFaceMetricRecord", "AngleDeficitRecord",
    "OperationMetricComparison", "MetricScopePanel",
    "Work142CarrierMetricControlsReport",
    "build_work142_carrier_metric_controls_report",
    "verify_work142_carrier_metric_controls_report", "focused_attacks",
    "self_check",
]


WORK142_IDENTIFIER = "Coh_poly/work142-carrier-metric-controls/v1"
EXPECTED_REPORT_DIGEST = "acf02a9a555fbc546301b6adb2336494569fad9896598c81261c82547f554b11"

SOURCE_PINS = (
    ("apoly/operation_fold.py", "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"),
    ("apoly/polytope_invariants.py", "1b1ade46cd6c6c20765ee9185f044d8a5a49de7265b74437db92d2fa5b201951"),
    ("apoly/secondary.py", "a4fdce7ca72bc3024eccefd93ea16809476899d716e87d33dcfbc23ec655e815"),
    ("apoly/shielded_relabel_review.py", "864cacc8ea3079072b8a6aa05e09afc32865dc6330bdfdf0756ed6db57e5a453"),
    ("apoly/shielded_relabel_promotion.py", "a9df1b5c3288ea85efc2d86644dd7fbf6543710d83bc684e309709c9df1589d8"),
    ("apoly/arithmetic_macroball.py", "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12"),
    ("apoly/boundary_fibration.py", "d87399f546b97ddcbf5763616ad3fadb23104e9cea67fb8298f44a3449451942"),
    ("env-lean/EnvLean/CarrierMetricControls.lean", "6a1e131ad3eead35daff5da6ca807eb1bbc5a5a6ab12aca0b7fd9c636ce24e61"),
    ("work-55.md", "ccde1954cb5ad45e5c52426dd2f599d50157833a6ee683f87b65ef0b78ced380"),
    ("work-134.md", "03e3417db16c0fe62f3fa6e685ad2d48fb42ccd95fad38be05d4d6f4289fd959"),
)


Rational = tuple[int, int]
Edge = tuple[int, int]
Triangle = tuple[int, int, int]
Triangulation = tuple[Triangle, ...]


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


def _hash_path(relative: str) -> str:
    return hashlib.sha256((_root() / relative).read_bytes()).hexdigest()


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(_hash_path(path) == digest for path, digest in pins)
    )


def _rat(value: object) -> Rational:
    from sage.all import QQ

    exact = QQ(value)
    numerator = int(exact.numerator())
    denominator = int(exact.denominator())
    if denominator <= 0 or gcd(abs(numerator), denominator) != 1:
        raise AssertionError("noncanonical rational encoding")
    return numerator, denominator


def _sealed_tree(value: object) -> bool:
    if is_dataclass(value):
        if not hasattr(value, "digest") or not of._seal_valid(value, type(value)):
            return False
        return all(
            field.name == "digest" or _sealed_tree(getattr(value, field.name))
            for field in fields(value)
        )
    if type(value) is tuple:
        return all(_sealed_tree(item) for item in value)
    return True


@dataclass(frozen=True, slots=True)
class GraphDistanceCensus:
    identifier: str
    directed: bool
    vertex_count: int
    edge_count: int
    distance_census: tuple[tuple[int, int], ...]
    diameter: int
    pair_count: int
    connected: bool
    unit_graph_edges: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TurnCertificate:
    vertex: int
    incoming_vector: tuple[int, int]
    outgoing_vector: tuple[int, int]
    dot_product: int
    cross_product: int
    exact_turn: str
    positive_turn: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TriangulationPrimalProfile:
    index: int
    triangles: Triangulation
    doubled_area_multiset: tuple[int, ...]
    ordered_triangle_incidence: tuple[int, ...]
    ordered_boundary_deficit_pi_over_three_units: tuple[int, ...]
    gkz_vector: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class DualTreeProfile:
    primal_index: int
    dual_edges: tuple[Edge, ...]
    degree_sequence: tuple[int, ...]
    tree_kind: str
    graph_distance_census: tuple[tuple[int, int], ...]
    barycenter_edge_squared_lengths: tuple[Rational, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class FingerprintLevel:
    name: str
    equivalence_groups: tuple[tuple[int, ...], ...]
    class_count: int
    complete_partition: bool
    digest: str


@dataclass(frozen=True, slots=True)
class EqualSignaturePair:
    left: int
    right: int
    flip_graph_distance: int
    gkz_chord_squared: int
    adjacent_flip: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FixtureControl:
    identifier: str
    source_digest: str
    target_digest: str
    carrier_digest: str
    complement_digest: str
    promoted_occurrence_digest: str
    promoted_variant: str
    center: int
    incident_faces: tuple[int, ...]
    link_cycle: tuple[int, ...]
    collar_edges: tuple[Edge, ...]
    complement_faces: tuple[int, ...]
    source_target_carrier_equal: bool
    decoration_changed_at: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PrimalMetricRecord:
    identifier: str
    scope: str
    carrier_kind: str
    dimension: int
    coordinate_free: bool
    coordinate_rows: tuple[tuple[str, tuple[Rational, ...]], ...]
    strata_f_vectors: tuple[tuple[str, tuple[int, ...]], ...]
    uniform_unit_edge_squared: Rational | None
    edge_squared_lengths: tuple[tuple[str, Rational], ...]
    diagonal_squared_lengths: tuple[tuple[str, Rational], ...]
    polygon_area: Rational | None
    polygon_doubled_area: int
    perimeter_radical_terms: tuple[tuple[int, int], ...]
    triangulation_profiles: tuple[TriangulationPrimalProfile, ...]
    gkz_dimension: int
    gkz_vectors: tuple[tuple[int, ...], ...]
    centered_gram_matrix: tuple[tuple[Rational, ...], ...]
    face_area_squared: Rational | None
    volume_squared: Rational | None
    piecewise_regular_simplex_convention: bool
    exact_metric_data: bool
    canonical_metric_for_unmarked_carrier: bool
    presentation_dependent: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DualFaceMetricRecord:
    identifier: str
    scope: str
    primal_metric_digest: str
    dual_kind: str
    object_count: int
    tree_kind_census: tuple[tuple[str, int], ...]
    tree_profiles: tuple[DualTreeProfile, ...]
    graph_metric: GraphDistanceCensus | None
    aggregate_graph_distance_census: tuple[tuple[int, int], ...]
    edge_squared_length_census: tuple[tuple[Rational, int], ...]
    length_distortion_interval: tuple[Rational, Rational] | None
    fingerprint_hierarchy: tuple[FingerprintLevel, ...]
    graph_dual_unit_distance: str
    intrinsic_barycentric_path_length: str
    ambient_centroid_chord_length: str
    graph_dual_edge_squared: Rational | None
    intrinsic_barycentric_path_squared: Rational | None
    ambient_centroid_chord_squared: Rational | None
    distance_layers_distinct: bool
    finite_scope_only: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AngleDeficitRecord:
    identifier: str
    scope: str
    convention: str
    face_angle: str
    dihedral_angle: str
    turn_certificates: tuple[TurnCertificate, ...]
    realized_vertex_deficits: tuple[tuple[int, str], ...]
    incidence_profile_census: tuple[tuple[tuple[int, ...], int], ...]
    ordered_incidence_profiles: tuple[tuple[int, tuple[int, ...]], ...]
    ordered_deficit_pi_over_three_units: tuple[tuple[int, tuple[int, ...]], ...]
    vertex_incidence_census: tuple[tuple[int, int], ...]
    vertex_deficit_pi_coefficient_census: tuple[tuple[Rational, int], ...]
    total_deficit: str
    total_deficit_pi_coefficient: Rational | None
    boundary_hinge_count: int
    boundary_hinge_deficit: str
    interior_hinge_incidence_census: tuple[tuple[int, int], ...]
    interior_hinge_deficits: tuple[tuple[int, str, int], ...]
    fresh_subdivision_deficit_pi_coefficient_census: tuple[tuple[Rational, int], ...]
    distribution_changes_every_operation: bool
    total_deficit_conserved: bool
    subdivision_isometry: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OperationMetricComparison:
    identifier: str
    scope: str
    primal_metric_digest: str
    dual_metric_digest: str
    operation_kind: str
    operation_count: int
    operation_type_census: tuple[tuple[str, int], ...]
    operation_graph_metric: GraphDistanceCensus | None
    ambient_edge_squared_length_census: tuple[tuple[int, int], ...]
    ambient_metric_name: str
    ambient_metric_scale_dependent: bool
    ambient_metric_presentation_dependent: bool
    all_common_region_identity_isometries: bool
    identity_map_cellular: bool
    realized_symmetry_permutation: tuple[tuple[int, int], ...]
    realized_symmetry_index_map: tuple[int, ...]
    symmetry_exchanged_adjacent_pair: tuple[int, int] | None
    generic_decoration_pattern: tuple[str, ...]
    generic_decoration_preserves_symmetry: bool
    signature_preserving_flip_edges: tuple[Edge, ...]
    weighted_dual_isometric_flip_edges: tuple[Edge, ...]
    signature_preserving_flips_change_weighted_dual_type: bool
    weighted_dual_isometric_flips_change_signature: bool
    equal_signature_pairs: tuple[EqualSignaturePair, ...]
    zero_defect_component_count: int
    carrier_geometry_preserved: bool
    decoration_changed: bool
    carrier_distance: Rational | None
    operation_distance: int
    inverse_metric_section_exists: bool
    fresh_unit_subdivision_isometry: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MetricScopePanel:
    identifier: str
    scope: str
    provenance: tuple[tuple[str, str], ...]
    fixture: FixtureControl | None
    primal: PrimalMetricRecord
    dual: DualFaceMetricRecord
    angle_deficits: tuple[AngleDeficitRecord, ...]
    operation_comparison: OperationMetricComparison
    distinctions_preserved: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Work142CarrierMetricControlsReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work55: MetricScopePanel
    work134: MetricScopePanel
    regular_tetrahedron: MetricScopePanel
    canonical_metric_claimed: bool
    cat0_claimed: bool
    general_completeness_claimed: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _distance_census(
    vertex_count: int, edges: Iterable[Edge], *, directed: bool = False,
) -> tuple[tuple[tuple[int, int], ...], int, int, bool]:
    adjacency = {vertex: set() for vertex in range(vertex_count)}
    edge_rows = tuple(edges)
    for source, target in edge_rows:
        if source not in adjacency or target not in adjacency or source == target:
            raise ValueError("invalid graph edge")
        adjacency[source].add(target)
        if not directed:
            adjacency[target].add(source)
    rows = []
    for source in range(vertex_count):
        distances = {source: 0}
        queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in sorted(adjacency[current]):
                if target not in distances:
                    distances[target] = distances[current] + 1
                    queue.append(target)
        rows.extend(
            distance for target, distance in distances.items()
            if target != source and (directed or target > source)
        )
    census = tuple(sorted(Counter(rows).items()))
    connected = len(rows) == (vertex_count * (vertex_count - 1)
                              if directed else vertex_count * (vertex_count - 1) // 2)
    return census, max(rows, default=0), len(rows), connected


def _graph_metric(
    identifier: str, vertex_count: int, edges: Iterable[Edge],
    *, directed: bool = False,
) -> GraphDistanceCensus:
    edge_rows = tuple(sorted(tuple(sorted(edge)) if not directed else edge
                            for edge in edges))
    census, diameter, pairs, connected = _distance_census(
        vertex_count, edge_rows, directed=directed,
    )
    return of._seal(GraphDistanceCensus(
        identifier, directed, vertex_count, len(edge_rows), census, diameter,
        pairs, connected, True, "",
    ))


def _squared_distance(
    points: tuple[tuple[int, ...], ...], left: int, right: int,
) -> int:
    return sum((points[left][axis] - points[right][axis]) ** 2
               for axis in range(len(points[left])))


def _triangle_doubled_area(
    points: tuple[tuple[int, int], ...], triangle: Triangle,
) -> int:
    first, second, third = (points[index] for index in triangle)
    return abs(
        (second[0] - first[0]) * (third[1] - first[1])
        - (second[1] - first[1]) * (third[0] - first[0])
    )


def _dual_edges(triangulation: Triangulation) -> tuple[Edge, ...]:
    return tuple(
        (left, right)
        for left, right in combinations(range(len(triangulation)), 2)
        if len(set(triangulation[left]) & set(triangulation[right])) == 2
    )


def _barycenter_edge_squared(
    points: tuple[tuple[int, int], ...],
    left: Triangle, right: Triangle,
) -> object:
    from sage.all import QQ

    return sum(
        QQ(sum(points[index][axis] for index in left)
           - sum(points[index][axis] for index in right)) ** 2 / 9
        for axis in range(2)
    )


def _dual_fingerprint_key(
    points: tuple[tuple[int, int], ...], triangulation: Triangulation,
    level: int,
) -> tuple[object, ...]:
    edges = _dual_edges(triangulation)
    areas = tuple(_triangle_doubled_area(points, triangle)
                  for triangle in triangulation)
    monomial_types = tuple(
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
                    points, triangulation[left], triangulation[right],
                )) if level >= 1 else (0, 1),
            )
            for left, right in edges
        ))
        vertex_rows = tuple(
            (
                areas[old] if level >= 2 else 0,
                monomial_types[old] if level >= 3 else (0, 0),
            )
            for old in order
        )
        candidates.append((vertex_rows, edge_rows))
    return min(candidates)


def _fingerprint_level(
    name: str,
    points: tuple[tuple[int, int], ...],
    triangulations: tuple[Triangulation, ...],
    level: int,
) -> FingerprintLevel:
    classes: dict[tuple[object, ...], list[int]] = defaultdict(list)
    for index, triangulation in enumerate(triangulations):
        classes[_dual_fingerprint_key(points, triangulation, level)].append(index)
    groups = tuple(sorted((tuple(indices) for indices in classes.values()),
                          key=lambda row: row[0]))
    return of._seal(FingerprintLevel(
        name, groups, len(groups),
        tuple(sorted(index for group in groups for index in group))
            == tuple(range(len(triangulations))),
        "",
    ))


def _work55_turns(points: tuple[tuple[int, int], ...]) -> tuple[TurnCertificate, ...]:
    rows = []
    for vertex in range(6):
        previous = points[(vertex - 1) % 6]
        current = points[vertex]
        following = points[(vertex + 1) % 6]
        incoming = (current[0] - previous[0], current[1] - previous[1])
        outgoing = (following[0] - current[0], following[1] - current[1])
        dot = incoming[0] * outgoing[0] + incoming[1] * outgoing[1]
        cross = incoming[0] * outgoing[1] - incoming[1] * outgoing[0]
        divisor = gcd(abs(dot), abs(cross))
        reduced = (cross // divisor, dot // divisor)
        exact = (
            "pi/4" if reduced == (1, 1)
            else f"atan2({reduced[0]},{reduced[1]})"
        )
        rows.append(of._seal(TurnCertificate(
            vertex, incoming, outgoing, dot, cross, exact, cross > 0, "",
        )))
    return tuple(rows)


def _work55_primal() -> tuple[
    PrimalMetricRecord, tuple[Triangulation, ...], tuple[Edge, ...],
    tuple[tuple[int, ...], ...],
]:
    data = pi.build_secondary_polytope()
    points = tuple(tuple(int(value) for value in point)
                   for point in data.realization)
    triangulations = tuple(tuple(tuple(int(v) for v in triangle)
                                 for triangle in triangulation)
                           for triangulation in data.triangulations)
    flip_rows = tuple((int(left), int(right)) for left, right in data.edges)
    enumerated_flips = tuple(sorted(
        (int(left), int(right)) for left, right, _quad in sec.flip_graph(6)["edges"]
    ))
    if flip_rows != enumerated_flips:
        raise AssertionError("GKZ edges and bistellar flips do not coincide")
    profiles = []
    for index, triangulation in enumerate(triangulations):
        areas = tuple(sorted(_triangle_doubled_area(points, triangle)
                             for triangle in triangulation))
        incidence = tuple(sum(vertex in triangle for triangle in triangulation)
                          for vertex in range(6))
        profiles.append(of._seal(TriangulationPrimalProfile(
            index, triangulation, areas, incidence,
            tuple(3 - value for value in incidence),
            tuple(int(value) for value in data.gkz_vectors[index]), "",
        )))
    boundary_edges = tuple((index, (index + 1) % 6) for index in range(6))
    diagonals = tuple(
        edge for edge in combinations(range(6), 2)
        if edge not in tuple(tuple(sorted(row)) for row in boundary_edges)
    )
    coordinate_rows = tuple(
        (f"p{index}", tuple(_rat(value) for value in point))
        for index, point in enumerate(points)
    )
    primal = of._seal(PrimalMetricRecord(
        "work142/work55/primal-rational-hexagon",
        "Work55 exact rational hexagon", "fixed labelled convex hexagon", 2,
        False, coordinate_rows,
        (("polygon", (6, 6, 1)), ("each triangulation", (6, 9, 4)),
         ("GKZ secondary polytope boundary", (14, 21, 9))),
        None,
        tuple((f"{left}{right}", _rat(_squared_distance(points, left, right)))
              for left, right in boundary_edges),
        tuple((f"{left}{right}", _rat(_squared_distance(points, left, right)))
              for left, right in diagonals),
        _rat(9), 18, ((4, 1), (2, 2), (2, 5)), tuple(profiles), 3,
        tuple(profile.gkz_vector for profile in profiles), (), None, None,
        False, True, False, True, "",
    ))
    return primal, triangulations, flip_rows, tuple(
        profile.gkz_vector for profile in profiles
    )


def _work55_dual(
    primal: PrimalMetricRecord,
    triangulations: tuple[Triangulation, ...],
) -> DualFaceMetricRecord:
    points = tuple(tuple(int(value[0] // value[1]) for value in coordinates)
                   for _name, coordinates in primal.coordinate_rows)
    profiles = []
    aggregate_distances: Counter[int] = Counter()
    aggregate_lengths: Counter[object] = Counter()
    for index, triangulation in enumerate(triangulations):
        edges = _dual_edges(triangulation)
        degrees = tuple(sorted(sum(vertex in edge for edge in edges)
                               for vertex in range(4)))
        kind = "P4" if degrees == (1, 1, 2, 2) else "K1,3"
        census, _diameter, _pairs, connected = _distance_census(4, edges)
        if not connected:
            raise AssertionError("a triangulation face dual must be connected")
        bary_values = tuple(
            _barycenter_edge_squared(points, triangulation[left], triangulation[right])
            for left, right in edges
        )
        aggregate_distances.update(dict(census))
        aggregate_lengths.update(bary_values)
        profiles.append(of._seal(DualTreeProfile(
            index, edges, degrees, kind, census,
            tuple(_rat(value) for value in bary_values), "",
        )))
    hierarchy = tuple(
        _fingerprint_level(name, points, triangulations, level)
        for level, name in enumerate((
            "unweighted tree", "barycenter-edge weighted tree",
            "barycenter weights plus doubled face areas",
            "barycenter weights plus areas plus selected face-monomial type",
        ))
    )
    length_census = tuple(
        (_rat(value), count)
        for value, count in sorted(aggregate_lengths.items())
    )
    if length_census != (
        ((1, 1), 10), ((10, 9), 10), ((13, 9), 18), ((16, 9), 4),
    ):
        raise AssertionError("unexpected Work55 barycenter length inventory")
    return of._seal(DualFaceMetricRecord(
        "work142/work55/dual-face-trees", primal.scope, primal.digest,
        "triangle-face adjacency tree", len(triangulations),
        tuple(sorted(Counter(row.tree_kind for row in profiles).items())),
        tuple(profiles), None, tuple(sorted(aggregate_distances.items())),
        length_census, (_rat(1), (4, 3)),
        hierarchy, "unit edge in each abstract dual tree", "not assigned",
        "rational barycenter chord from the pinned realization",
        _rat(1), None, None, True, True, "",
    ))


def _work55_angles(
    primal: PrimalMetricRecord, flip_edges: tuple[Edge, ...],
) -> tuple[AngleDeficitRecord, AngleDeficitRecord]:
    points = tuple(
        tuple(int(value[0] // value[1]) for value in coordinates)
        for _name, coordinates in primal.coordinate_rows
    )
    turns = _work55_turns(points)
    realized = of._seal(AngleDeficitRecord(
        "work142/work55/realized-boundary-turns", primal.scope,
        "exact positive exterior turns of the pinned rational polygon",
        "", "", turns, tuple((row.vertex, row.exact_turn) for row in turns), (), (), (),
        (), (), "2*pi", _rat(2), 0, "", (), (), (), False, True, False, "",
    ))
    incidence_census = tuple(sorted(Counter(
        tuple(sorted(profile.ordered_triangle_incidence))
        for profile in primal.triangulation_profiles
    ).items()))
    changes_every_flip = all(
        primal.triangulation_profiles[left].ordered_boundary_deficit_pi_over_three_units
        != primal.triangulation_profiles[right].ordered_boundary_deficit_pi_over_three_units
        for left, right in flip_edges
    )
    equilateral = of._seal(AngleDeficitRecord(
        "work142/work55/unit-equilateral-boundary-deficits", primal.scope,
        "each triangulation face is independently declared unit equilateral",
        "pi/3", "", (), (), incidence_census,
        tuple((row.index, row.ordered_triangle_incidence)
              for row in primal.triangulation_profiles),
        tuple((row.index, row.ordered_boundary_deficit_pi_over_three_units)
              for row in primal.triangulation_profiles),
        (), (), "2*pi for every triangulation", _rat(2), 0, "", (), (), (),
        changes_every_flip, True, False, "",
    ))
    return realized, equilateral


def _component_count(vertex_count: int, edges: Iterable[Edge]) -> int:
    adjacency = {vertex: set() for vertex in range(vertex_count)}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(adjacency)
    components = 0
    while unseen:
        components += 1
        root = min(unseen)
        unseen.remove(root)
        queue = deque((root,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target in unseen:
                    unseen.remove(target)
                    queue.append(target)
    return components


def _work55_operation(
    primal: PrimalMetricRecord, dual: DualFaceMetricRecord,
    triangulations: tuple[Triangulation, ...], flip_edges: tuple[Edge, ...],
    gkz_vectors: tuple[tuple[int, ...], ...],
) -> OperationMetricComparison:
    metric = _graph_metric(
        "work142/work55/flip-graph", len(triangulations), flip_edges,
    )
    kind = {row.primal_index: row.tree_kind for row in dual.tree_profiles}
    type_census = Counter(
        "path<->path" if kind[left] == kind[right] == "P4" else "path<->star"
        for left, right in flip_edges
    )
    ambient_edge_squares = Counter(
        sum((gkz_vectors[left][axis] - gkz_vectors[right][axis]) ** 2
            for axis in range(6))
        for left, right in flip_edges
    )
    signatures = tuple(
        tuple(int(value) for value in pi.signature_coefficients(triangulation))
        for triangulation in triangulations
    )
    signature_edges = tuple(
        edge for edge in flip_edges if signatures[edge[0]] == signatures[edge[1]]
    )
    bary_classes = {}
    bary_level = dual.fingerprint_hierarchy[1]
    for class_index, group in enumerate(bary_level.equivalence_groups):
        for index in group:
            bary_classes[index] = class_index
    weighted_edges = tuple(
        edge for edge in flip_edges if bary_classes[edge[0]] == bary_classes[edge[1]]
    )
    pair_rows = []
    flip_set = set(flip_edges)
    pair_distances = {}
    adjacency = {vertex: set() for vertex in range(len(triangulations))}
    for left, right in flip_edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    for source in range(len(triangulations)):
        distances = {source: 0}
        queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in sorted(adjacency[current]):
                if target not in distances:
                    distances[target] = distances[current] + 1
                    queue.append(target)
        for target in range(source + 1, len(triangulations)):
            pair_distances[(source, target)] = distances[target]
            if signatures[source] == signatures[target]:
                pair_rows.append(of._seal(EqualSignaturePair(
                    source, target, distances[target],
                    sum((gkz_vectors[source][axis] - gkz_vectors[target][axis]) ** 2
                        for axis in range(6)),
                    (source, target) in flip_set, "",
                )))
    reflection = {0: 1, 1: 0, 2: 5, 5: 2, 3: 4, 4: 3}
    triangulation_index = {row: index for index, row in enumerate(triangulations)}
    index_map = tuple(
        triangulation_index[tuple(sorted(
            tuple(sorted(reflection[vertex] for vertex in triangle))
            for triangle in triangulation
        ))]
        for triangulation in triangulations
    )
    symmetry_flips = tuple(
        edge for edge in flip_edges
        if index_map[edge[0]] == edge[1] and index_map[edge[1]] == edge[0]
    )
    generic_pattern = ("1", "a", "b", "1", "1", "1")
    decoration_preserved = all(
        generic_pattern[vertex] == generic_pattern[reflection[vertex]]
        for vertex in range(6)
    )
    common_region_isometries = all(
        sec.flip_quadrilateral(
            triangulations[left], triangulations[right], 6,
        ) is not None
        for left, right in flip_edges
    )
    identity_cellular = all(
        sec.triangulation_diagonals(triangulations[left], 6)
            == sec.triangulation_diagonals(triangulations[right], 6)
        for left, right in flip_edges
    )
    return of._seal(OperationMetricComparison(
        "work142/work55/flip-metric-comparison", primal.scope,
        primal.digest, dual.digest, "single diagonal exchange", len(flip_edges),
        tuple(sorted(type_census.items())), metric,
        tuple(sorted(ambient_edge_squares.items())),
        "squared Euclidean chord in the six-coordinate normalized-area GKZ realization",
        True, True, common_region_isometries, identity_cellular,
        tuple(sorted(reflection.items())), index_map,
        symmetry_flips[0] if len(symmetry_flips) == 1 else None,
        generic_pattern, decoration_preserved,
        signature_edges, weighted_edges,
        all(bary_classes[left] != bary_classes[right]
            for left, right in signature_edges),
        all(signatures[left] != signatures[right]
            for left, right in weighted_edges),
        tuple(pair_rows), _component_count(len(triangulations), signature_edges),
        True, False, None, 1, False, False, "",
    ))


def _build_work55_panel() -> MetricScopePanel:
    primal, triangulations, flip_edges, gkz_vectors = _work55_primal()
    dual = _work55_dual(primal, triangulations)
    angles = _work55_angles(primal, flip_edges)
    operation = _work55_operation(
        primal, dual, triangulations, flip_edges, gkz_vectors,
    )
    return of._seal(MetricScopePanel(
        "work142/scope/work55", primal.scope,
        (("work55-document", dict(SOURCE_PINS)["work-55.md"]),
         ("polytope-invariants", dict(SOURCE_PINS)["apoly/polytope_invariants.py"]),
         ("secondary", dict(SOURCE_PINS)["apoly/secondary.py"])),
        None, primal, dual, angles, operation,
        (
            "the pinned polygon metric is distinct from unit-equilateral face conventions",
            "unweighted, barycenter-weighted, area-weighted, and decorated dual fingerprints are successive finite refinements",
            "GKZ ambient chord length is distinct from flip-graph and dual-tree distance",
            "common-region identity isometry does not make a diagonal exchange cellular",
        ), "",
    ))


def _simplex_f_vector(
    tetrahedra: Iterable[Iterable[object]],
) -> tuple[int, int, int, int]:
    supports = tuple(frozenset(row) for row in tetrahedra)
    vertices = {vertex for row in supports for vertex in row}
    edges = {frozenset(edge) for row in supports for edge in combinations(row, 2)}
    faces = {frozenset(face) for row in supports for face in combinations(row, 3)}
    return len(vertices), len(edges), len(faces), len(supports)


def _surface_edges(faces: Iterable[Iterable[object]]) -> tuple[frozenset[object], ...]:
    return tuple(sorted(
        {frozenset(edge) for face in faces for edge in combinations(face, 2)},
        key=lambda row: tuple(sorted(map(str, row))),
    ))


def _work134_fixture() -> tuple[
    FixtureControl, am.Macroball, am.Macroball,
]:
    source, center = independent._fixture(5, 0, False)
    target, match = independent.independent_apply(
        source, center, independent.ReviewDirection.FORWARD,
    )
    occurrence = promotion.instantiate_shielded_relabel(
        source, center, promotion.ShieldDirection.FORWARD,
    )
    promoted_target = occurrence.target.rebuild()
    if not (
        promoted_target.semantic.vertices == target.semantic.vertices
        and promoted_target.semantic.faces == target.semantic.faces
        and promoted_target.carrier == target.carrier
    ):
        raise AssertionError("production and independent Work134 targets differ")
    fixture = of._seal(FixtureControl(
        "work142/work134/review-n5-w0-sparse-false",
        source.canonical_digest(), target.canonical_digest(),
        occurrence.common_carrier_digest, match.complement_digest,
        occurrence.digest, occurrence.variant.value, center,
        match.incident_face_ids, match.link_cycle, match.full_collar,
        match.complement_face_ids, occurrence.carrier_equal, (center,), "",
    ))
    return fixture, source, target


def _regular_tetrahedron_gram() -> tuple[tuple[Rational, ...], ...]:
    return tuple(tuple((3, 8) if row == column else (-1, 8)
                       for column in range(4)) for row in range(4))


def _work134_primal(source: am.Macroball) -> PrimalMetricRecord:
    semantic_faces = tuple(face.cycle for face in source.semantic.faces)
    semantic_edges = _surface_edges(semantic_faces)
    boundary = am.tau(source.semantic)
    boundary_edges = _surface_edges(
        triangle.vertices for triangle in boundary.triangles
    )
    full_f = _simplex_f_vector(
        tetrahedron.vertices for tetrahedron in source.carrier.tetrahedra
    )
    return of._seal(PrimalMetricRecord(
        "work142/work134/primal-unit-surface-and-cone",
        "Work134 deterministic n=5,w=0,sparse=false A/link-000 fixture",
        "semantic triangular sphere and its canonical face-center cone", 3,
        True, (),
        (("semantic sphere", (len(source.semantic.vertices), len(semantic_edges),
                              len(semantic_faces))),
         ("canonical cone full", full_f),
         ("canonical cone boundary", (len(boundary.vertices),
                                      len(boundary_edges),
                                      len(boundary.triangles)))),
        _rat(1), (), (), None, 0, (), (), 0, (),
        _regular_tetrahedron_gram(), (3, 16), (1, 72), True, True, False,
        True, "",
    ))


def _work134_face_dual(
    primal: PrimalMetricRecord, source: am.Macroball,
    incident_faces: tuple[int, ...],
) -> DualFaceMetricRecord:
    faces = source.semantic.faces
    face_index = {face.identifier: index for index, face in enumerate(faces)}
    edges = tuple(
        (left, right)
        for left, right in combinations(range(len(faces)), 2)
        if len(faces[left].undirected_edges & faces[right].undirected_edges) == 1
    )
    metric = _graph_metric(
        "work142/work134/semantic-face-dual", len(faces), edges,
    )
    sources = {face_index[identifier] for identifier in incident_faces}
    adjacency = {vertex: set() for vertex in range(len(faces))}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    distances = {source_index: 0 for source_index in sources}
    queue = deque(sorted(sources))
    while queue:
        current = queue.popleft()
        for target in sorted(adjacency[current]):
            if target not in distances:
                distances[target] = distances[current] + 1
                queue.append(target)
    shell_census = tuple(sorted(Counter(distances.values()).items()))
    return of._seal(DualFaceMetricRecord(
        "work142/work134/dual-semantic-faces", primal.scope, primal.digest,
        "unit face-adjacency graph", 1, (), (), metric, shell_census, (), None,
        (), "one per shared semantic edge", "not assigned", "not assigned",
        _rat(1), None, None, True, True, "",
    ))


def _vertex_degree_census(
    vertices: Iterable[object], edges: Iterable[frozenset[object]],
) -> Counter[int]:
    edge_rows = tuple(edges)
    return Counter(sum(vertex in edge for edge in edge_rows) for vertex in vertices)


def _deficit_coefficient(incidence: int) -> Rational:
    numerator = 6 - incidence
    divisor = gcd(abs(numerator), 3)
    return numerator // divisor, 3 // divisor


def _work134_angles(
    primal: PrimalMetricRecord, source: am.Macroball,
) -> AngleDeficitRecord:
    semantic_edges = _surface_edges(face.cycle for face in source.semantic.faces)
    vertex_census = _vertex_degree_census(
        (vertex.identifier for vertex in source.semantic.vertices), semantic_edges,
    )
    deficit_census: Counter[Rational] = Counter()
    for degree, count in vertex_census.items():
        deficit_census[_deficit_coefficient(degree)] += count
    boundary = am.tau(source.semantic)
    boundary_edges = _surface_edges(
        triangle.vertices for triangle in boundary.triangles
    )
    fresh_degrees = _vertex_degree_census(boundary.vertices, boundary_edges)
    fresh_deficits: Counter[Rational] = Counter()
    for degree, count in fresh_degrees.items():
        fresh_deficits[_deficit_coefficient(degree)] += count

    tetrahedra = tuple(tetrahedron.vertices for tetrahedron in source.carrier.tetrahedra)
    edge_incidence: Counter[frozenset[object]] = Counter(
        frozenset(edge) for tetrahedron in tetrahedra
        for edge in combinations(tetrahedron, 2)
    )
    boundary_edge_set = set(boundary_edges)
    interior_incidence = Counter(
        count for edge, count in edge_incidence.items() if edge not in boundary_edge_set
    )
    interior_rows = tuple(
        (incidence, f"2*pi - {incidence}*acos(1/3)", count)
        for incidence, count in sorted(interior_incidence.items())
    )
    return of._seal(AngleDeficitRecord(
        "work142/work134/unit-surface-and-regular-cone-deficits", primal.scope,
        "unit equilateral semantic faces; independently unit equilateral fresh subdivision; unit regular tetrahedra in the canonical cone",
        "pi/3", "acos(1/3)", (), (), (), (), (), tuple(sorted(vertex_census.items())),
        tuple(sorted(deficit_census.items())), "4*pi", _rat(4),
        len(boundary_edges), "pi - 2*acos(1/3)",
        tuple(sorted(interior_incidence.items())), interior_rows,
        tuple(sorted(fresh_deficits.items())), False, True, False, "",
    ))


def _work134_operation(
    primal: PrimalMetricRecord, dual: DualFaceMetricRecord,
    fixture: FixtureControl,
) -> OperationMetricComparison:
    operation_metric = _graph_metric(
        "work142/work134/two-state-v4-operation", 2, ((0, 1),),
    )
    return of._seal(OperationMetricComparison(
        "work142/work134/relabel-metric-comparison", primal.scope,
        primal.digest, dual.digest, "promoted shielded relabelling", 1,
        (("A/link-000 zero-to-one relabel", 1),), operation_metric, (),
        "literal common canonical carrier", False, False, True, True, (), (),
        None, (), False, (), (), False, False, (), 0, fixture.source_target_carrier_equal,
        True, _rat(0), 1, False, False, "",
    ))


def _build_work134_panel() -> MetricScopePanel:
    fixture, source, _target = _work134_fixture()
    primal = _work134_primal(source)
    dual = _work134_face_dual(primal, source, fixture.incident_faces)
    angle = _work134_angles(primal, source)
    operation = _work134_operation(primal, dual, fixture)
    return of._seal(MetricScopePanel(
        "work142/scope/work134", primal.scope,
        (("work134-document", dict(SOURCE_PINS)["work-134.md"]),
         ("independent-review", dict(SOURCE_PINS)["apoly/shielded_relabel_review.py"]),
         ("promoted-production", dict(SOURCE_PINS)["apoly/shielded_relabel_promotion.py"])),
        fixture, primal, dual, (angle,), operation,
        (
            "the relabelling preserves carrier geometry but changes one decoration",
            "zero carrier distance is distinct from one v4 operation step",
            "the collapsed carrier projection has no inverse metric section",
            "fresh unit subdivision is a new metric convention and not an isometry",
        ), "",
    ))


def _regular_tetrahedron_primal() -> PrimalMetricRecord:
    from sage.all import QQ, matrix

    gram = matrix(QQ, [
        [QQ(3) / 8 if row == column else -QQ(1) / 8 for column in range(4)]
        for row in range(4)
    ])
    edge_gram = matrix(QQ, 3, 3, lambda row, column:
                       gram[row + 1, column + 1] - gram[row + 1, 0]
                       - gram[0, column + 1] + gram[0, 0])
    triangle_gram = edge_gram.matrix_from_rows_and_columns((0, 1), (0, 1))
    face_area_squared = triangle_gram.det() / 4
    volume_squared = edge_gram.det() / 36
    edges = tuple(combinations(range(4), 2))
    edge_squared = tuple(
        gram[left, left] + gram[right, right] - 2 * gram[left, right]
        for left, right in edges
    )
    return of._seal(PrimalMetricRecord(
        "work142/baseline/primal-abstract-unit-regular-tetrahedron",
        "coordinate-free abstract unit regular tetrahedron",
        "abstract simplex with centered Gram kernel", 3, True, (),
        (("regular tetrahedron", (4, 6, 4, 1)),), _rat(1),
        tuple((f"{left}{right}", _rat(value))
              for (left, right), value in zip(edges, edge_squared, strict=True)),
        (), None, 0, (), (), 0, (),
        tuple(tuple(_rat(gram[row, column]) for column in range(4))
              for row in range(4)),
        _rat(face_area_squared), _rat(volume_squared), True, True, True,
        False, "",
    ))


def _regular_tetrahedron_dual(primal: PrimalMetricRecord) -> DualFaceMetricRecord:
    from sage.all import QQ, matrix, vector

    edges = tuple(combinations(range(4), 2))
    metric = _graph_metric("work142/baseline/boundary-face-dual-K4", 4, edges)
    gram = matrix(QQ, [[QQ(numerator) / denominator for numerator, denominator in row]
                       for row in primal.centered_gram_matrix])
    face0 = vector(QQ, (0, QQ(1) / 3, QQ(1) / 3, QQ(1) / 3))
    face1 = vector(QQ, (QQ(1) / 3, 0, QQ(1) / 3, QQ(1) / 3))
    shared_midpoint = vector(QQ, (0, 0, QQ(1) / 2, QQ(1) / 2))
    ambient_difference = face0 - face1
    centroid_to_midpoint = face0 - shared_midpoint
    ambient_squared = ambient_difference * gram * ambient_difference
    intrinsic_squared = 4 * (centroid_to_midpoint * gram * centroid_to_midpoint)
    return of._seal(DualFaceMetricRecord(
        "work142/baseline/dual-boundary-faces", primal.scope, primal.digest,
        "complete graph on the four boundary faces", 1, (("K4", 1),), (),
        metric, metric.distance_census, ((_rat(1), 6),), None, (),
        "1", "sqrt(3)/3", "1/3", _rat(1), _rat(intrinsic_squared),
        _rat(ambient_squared), True, True, "",
    ))


def _regular_tetrahedron_angles(primal: PrimalMetricRecord) -> AngleDeficitRecord:
    return of._seal(AngleDeficitRecord(
        "work142/baseline/regular-tetrahedron-deficits", primal.scope,
        "face angle pi/3; internal dihedral acos(1/3); boundary hinge uses pi minus incidence times dihedral",
        "pi/3", "acos(1/3)", (), tuple((vertex, "pi") for vertex in range(4)), (), (), (),
        ((3, 4),), (((1, 1), 4),), "4*pi", _rat(4), 6,
        "pi - acos(1/3)", (), (), (), False, True, False, "",
    ))


def _regular_tetrahedron_operation(
    primal: PrimalMetricRecord, dual: DualFaceMetricRecord,
) -> OperationMetricComparison:
    return of._seal(OperationMetricComparison(
        "work142/baseline/distance-layer-comparison", primal.scope,
        primal.digest, dual.digest, "no operation; compare three dual length layers",
        0, (), None, (), "abstract centered Gram centroid chord", False, False,
        True, True, (), (), None, (), True, (), (), True, True, (), 0, True, False,
        None, 0, False, False, "",
    ))


def _build_regular_tetrahedron_panel() -> MetricScopePanel:
    primal = _regular_tetrahedron_primal()
    dual = _regular_tetrahedron_dual(primal)
    angle = _regular_tetrahedron_angles(primal)
    operation = _regular_tetrahedron_operation(primal, dual)
    return of._seal(MetricScopePanel(
        "work142/scope/regular-tetrahedron", primal.scope,
        (("formal-companion", dict(SOURCE_PINS)[
            "env-lean/EnvLean/CarrierMetricControls.lean"]),),
        None, primal, dual, (angle,), operation,
        (
            "the centered Gram kernel is coordinate-free within the declared unit scale",
            "unit dual graph distance, intrinsic barycentric path length, and ambient centroid chord length are distinct",
            "surface angle deficit and boundary-hinge Regge deficit use different incidences",
        ), "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work142CarrierMetricControlsReport:
    return of._seal(Work142CarrierMetricControlsReport(
        WORK142_IDENTIFIER, SOURCE_PINS, _build_work55_panel(),
        _build_work134_panel(), _build_regular_tetrahedron_panel(),
        False, False, False,
        (
            "the pinned Work55 rational hexagon has the exact primal, dual-tree, turn-deficit, flip-graph, and GKZ metric censuses",
            "the selected Work134 A/link-000 relabelling preserves its literal carrier metric while changing one decoration",
            "the declared Work134 unit surface, regular-cone, and fresh-subdivision conventions have the exact finite deficit inventories",
            "the abstract unit regular tetrahedron has the coordinate-free centered Gram, area, volume, angle, and three distinct dual-length layers recorded here",
        ),
        (
            "no metric in a selected presentation is promoted to a canonical metric on arbitrary operation carriers",
            "common-region identity isometry does not make a diagonal exchange cellular",
            "carrier distance zero does not erase a nonidentity operation or provide an inverse metric section",
            "fresh unit subdivision is not an isometry of the preceding unit-face convention",
            "graph-dual, intrinsic barycentric, ambient centroid, flip-graph, and GKZ chord distances remain different typed layers",
            "no CAT(0), unrestricted curvature, or general completeness theorem is claimed",
        ), "",
    ))


def build_work142_carrier_metric_controls_report() -> Work142CarrierMetricControlsReport:
    report = _assemble()
    if not verify_work142_carrier_metric_controls_report(report, replay_sources=False):
        raise AssertionError("invalid Work142 carrier-metric-controls report")
    return report


def verify_work142_carrier_metric_controls_report(
    report: object, *, replay_sources: bool = False,
) -> bool:
    def check() -> bool:
        if not (
            type(report) is Work142CarrierMetricControlsReport
            and _sealed_tree(report) and report == _assemble()
            and report.identifier == WORK142_IDENTIFIER
            and report.source_pins == SOURCE_PINS
            and (not replay_sources or _pins_valid(report.source_pins))
            and not report.canonical_metric_claimed
            and not report.cat0_claimed
            and not report.general_completeness_claimed
            and len(report.promoted_claims) == 4
            and len(report.retained_nonclaims) == 6
            and (not EXPECTED_REPORT_DIGEST
                 or report.digest == EXPECTED_REPORT_DIGEST)
        ):
            return False

        work55 = report.work55
        primal55 = work55.primal
        dual55 = work55.dual
        realized55, unit55 = work55.angle_deficits
        operation55 = work55.operation_comparison
        if not (
            work55.fixture is None
            and primal55.coordinate_rows == (
                ("p0", ((0, 1), (0, 1))),
                ("p1", ((2, 1), (0, 1))),
                ("p2", ((3, 1), (1, 1))),
                ("p3", ((2, 1), (3, 1))),
                ("p4", ((0, 1), (3, 1))),
                ("p5", ((-1, 1), (1, 1))),
            )
            and tuple(value for _edge, value in primal55.edge_squared_lengths)
                == tuple(_rat(value) for value in (4, 2, 5, 4, 5, 2))
            and primal55.diagonal_squared_lengths == (
                ("02", (10, 1)), ("03", (13, 1)), ("04", (9, 1)),
                ("13", (9, 1)), ("14", (13, 1)), ("15", (10, 1)),
                ("24", (13, 1)), ("25", (16, 1)), ("35", (13, 1)),
            )
            and primal55.polygon_area == (9, 1)
            and primal55.polygon_doubled_area == 18
            and primal55.perimeter_radical_terms == ((4, 1), (2, 2), (2, 5))
            and len(primal55.triangulation_profiles) == 14
            and Counter(row.doubled_area_multiset
                        for row in primal55.triangulation_profiles) == Counter({
                            (2, 4, 4, 8): 4,
                            (2, 3, 4, 9): 2,
                            (2, 4, 5, 7): 2,
                            (2, 3, 6, 7): 2,
                            (3, 4, 5, 6): 2,
                            (3, 3, 6, 6): 2,
                        })
            and primal55.gkz_dimension == 3
            and len(primal55.gkz_vectors) == len(set(primal55.gkz_vectors)) == 14
            and primal55.exact_metric_data
            and not primal55.canonical_metric_for_unmarked_carrier
            and primal55.presentation_dependent
            and tuple(row.exact_turn for row in realized55.turn_certificates) == (
                "pi/4", "pi/4", "atan2(3,1)", "atan2(2,1)",
                "atan2(2,1)", "atan2(3,1)",
            )
            and all(row.positive_turn for row in realized55.turn_certificates)
            and realized55.total_deficit == "2*pi"
            and realized55.total_deficit_pi_coefficient == (2, 1)
            and unit55.incidence_profile_census == (
                ((1, 1, 1, 3, 3, 3), 2),
                ((1, 1, 2, 2, 2, 4), 6),
                ((1, 1, 2, 2, 3, 3), 6),
            )
            and unit55.face_angle == "pi/3"
            and unit55.distribution_changes_every_operation
            and unit55.total_deficit_conserved
        ):
            return False

        if not (
            dual55.tree_kind_census == (("K1,3", 2), ("P4", 12))
            and sum(row.tree_kind == "P4"
                    and row.graph_distance_census
                        == ((1, 3), (2, 2), (3, 1))
                    for row in dual55.tree_profiles) == 12
            and sum(row.tree_kind == "K1,3"
                    and row.graph_distance_census == ((1, 3), (2, 3))
                    for row in dual55.tree_profiles) == 2
            and dual55.edge_squared_length_census == (
                ((1, 1), 10), ((10, 9), 10), ((13, 9), 18), ((16, 9), 4),
            )
            and dual55.length_distortion_interval == ((1, 1), (4, 3))
            and tuple(row.class_count for row in dual55.fingerprint_hierarchy)
                == (2, 6, 7, 14)
            and dual55.fingerprint_hierarchy[1].equivalence_groups == (
                (0, 6), (1, 5, 10, 12), (2, 11), (3, 8), (4, 13), (7, 9),
            )
            and dual55.fingerprint_hierarchy[2].equivalence_groups == (
                (0, 6), (1, 5), (2, 11), (3, 8), (4, 13), (7, 9),
                (10, 12),
            )
            and dual55.fingerprint_hierarchy[3].equivalence_groups
                == tuple((index,) for index in range(14))
            and all(row.complete_partition for row in dual55.fingerprint_hierarchy)
            and dual55.finite_scope_only
            and dual55.distance_layers_distinct
        ):
            return False

        if not (
            operation55.operation_count == 21
            and operation55.operation_type_census
                == (("path<->path", 15), ("path<->star", 6))
            and operation55.operation_graph_metric is not None
            and operation55.operation_graph_metric.distance_census
                == ((1, 21), (2, 36), (3, 30), (4, 4))
            and operation55.ambient_edge_squared_length_census == (
                (40, 2), (86, 4), (98, 4), (144, 1), (146, 2),
                (154, 2), (160, 2), (170, 2), (182, 2),
            )
            and operation55.ambient_metric_scale_dependent
            and operation55.ambient_metric_presentation_dependent
            and operation55.all_common_region_identity_isometries
            and not operation55.identity_map_cellular
            and operation55.realized_symmetry_permutation
                == ((0, 1), (1, 0), (2, 5), (3, 4), (4, 3), (5, 2))
            and operation55.symmetry_exchanged_adjacent_pair == (10, 12)
            and operation55.generic_decoration_pattern
                == ("1", "a", "b", "1", "1", "1")
            and not operation55.generic_decoration_preserves_symmetry
            and operation55.signature_preserving_flip_edges == ((7, 12), (8, 13))
            and operation55.weighted_dual_isometric_flip_edges == ((10, 12),)
            and operation55.signature_preserving_flips_change_weighted_dual_type
            and operation55.weighted_dual_isometric_flips_change_signature
            and tuple((row.left, row.right, row.flip_graph_distance,
                       row.gkz_chord_squared)
                      for row in operation55.equal_signature_pairs) == (
                (0, 9, 3, 568), (2, 10, 2, 364), (5, 11, 2, 442),
                (7, 12, 1, 86), (8, 13, 1, 86),
            )
            and operation55.zero_defect_component_count == 12
        ):
            return False

        work134 = report.work134
        fixture = work134.fixture
        primal134 = work134.primal
        dual134 = work134.dual
        angle134 = work134.angle_deficits[0]
        operation134 = work134.operation_comparison
        if fixture is None or not (
            fixture.source_digest
                == "755d144d01d79f9d6f5270cb73637785164a85a72383cd97dba398cca69d8de8"
            and fixture.target_digest
                == "ca1de0c6471e5b7dc25e6c5157c35bf7fa4caae19c19f146080fa9d7055ac79f"
            and fixture.carrier_digest
                == "76ac7394bb85659e76d62f0558d1a6e226538468b721328c03eec6efd9e5960a"
            and fixture.complement_digest
                == "9aaee734d913b06b3d4a55350ed34604f80ff1d9327dd4ddc010cbc296a8d4f9"
            and fixture.promoted_variant == "A/link-000"
            and fixture.center == 9
            and fixture.incident_faces == (0, 14, 18)
            and fixture.link_cycle == (0, 2, 3)
            and fixture.collar_edges == ((0, 2), (2, 3), (3, 0))
            and fixture.complement_faces == tuple(range(1, 10))
            and fixture.source_target_carrier_equal
            and fixture.decoration_changed_at == (9,)
            and primal134.strata_f_vectors == (
                ("semantic sphere", (8, 18, 12)),
                ("canonical cone full", (21, 74, 90, 36)),
                ("canonical cone boundary", (20, 54, 36)),
            )
            and primal134.uniform_unit_edge_squared == (1, 1)
            and primal134.face_area_squared == (3, 16)
            and primal134.volume_squared == (1, 72)
            and primal134.piecewise_regular_simplex_convention
            and not primal134.canonical_metric_for_unmarked_carrier
        ):
            return False

        if not (
            dual134.graph_metric is not None
            and (dual134.graph_metric.vertex_count, dual134.graph_metric.edge_count)
                == (12, 18)
            and dual134.graph_metric.distance_census
                == ((1, 18), (2, 27), (3, 19), (4, 2))
            and dual134.aggregate_graph_distance_census
                == ((0, 3), (1, 3), (2, 4), (3, 2))
            and angle134.vertex_incidence_census
                == ((3, 1), (4, 3), (5, 3), (6, 1))
            and Counter(dict(angle134.vertex_deficit_pi_coefficient_census))
                == Counter({(0, 1): 1, (1, 3): 3, (2, 3): 3, (1, 1): 1})
            and angle134.total_deficit == "4*pi"
            and angle134.face_angle == "pi/3"
            and angle134.dihedral_angle == "acos(1/3)"
            and angle134.boundary_hinge_count == 54
            and angle134.boundary_hinge_deficit == "pi - 2*acos(1/3)"
            and angle134.interior_hinge_incidence_census
                == ((3, 12), (6, 1), (8, 3), (10, 3), (12, 1))
            and Counter(dict(angle134.fresh_subdivision_deficit_pi_coefficient_census))
                == Counter({(1, 1): 12, (-2, 1): 1, (-4, 3): 3,
                            (-2, 3): 3, (0, 1): 1})
            and not angle134.subdivision_isometry
            and operation134.carrier_geometry_preserved
            and operation134.decoration_changed
            and operation134.carrier_distance == (0, 1)
            and operation134.operation_distance == 1
            and not operation134.inverse_metric_section_exists
            and not operation134.fresh_unit_subdivision_isometry
        ):
            return False

        baseline = report.regular_tetrahedron
        primal0 = baseline.primal
        dual0 = baseline.dual
        angle0 = baseline.angle_deficits[0]
        expected_gram = tuple(tuple((3, 8) if row == column else (-1, 8)
                                    for column in range(4)) for row in range(4))
        return (
            baseline.fixture is None
            and primal0.coordinate_free
            and primal0.strata_f_vectors == (("regular tetrahedron", (4, 6, 4, 1)),)
            and primal0.centered_gram_matrix == expected_gram
            and all(value == (1, 1) for _edge, value in primal0.edge_squared_lengths)
            and primal0.face_area_squared == (3, 16)
            and primal0.volume_squared == (1, 72)
            and primal0.canonical_metric_for_unmarked_carrier
            and not primal0.presentation_dependent
            and dual0.graph_metric is not None
            and (dual0.graph_metric.vertex_count, dual0.graph_metric.edge_count,
                 dual0.graph_metric.distance_census) == (4, 6, ((1, 6),))
            and dual0.graph_dual_unit_distance == "1"
            and dual0.intrinsic_barycentric_path_length == "sqrt(3)/3"
            and dual0.ambient_centroid_chord_length == "1/3"
            and dual0.graph_dual_edge_squared == (1, 1)
            and dual0.intrinsic_barycentric_path_squared == (1, 3)
            and dual0.ambient_centroid_chord_squared == (1, 9)
            and dual0.distance_layers_distinct
            and angle0.vertex_incidence_census == ((3, 4),)
            and angle0.face_angle == "pi/3"
            and angle0.dihedral_angle == "acos(1/3)"
            and angle0.vertex_deficit_pi_coefficient_census == (((1, 1), 4),)
            and angle0.boundary_hinge_count == 6
            and angle0.boundary_hinge_deficit == "pi - acos(1/3)"
        )
    return _fails_closed(check)


def _attack_replace(
    report: Work142CarrierMetricControlsReport, field: str, value: object,
) -> bool:
    try:
        mutated = of._seal(replace(report, **{field: value, "digest": ""}))
    except (TypeError, ValueError):
        return True
    return not verify_work142_carrier_metric_controls_report(mutated)


def focused_attacks(
    report: Work142CarrierMetricControlsReport,
) -> tuple[bool, ...]:
    bad55_primal = of._seal(replace(
        report.work55.primal, uniform_unit_edge_squared=(1, 1),
        canonical_metric_for_unmarked_carrier=True, digest="",
    ))
    bad55_dual = of._seal(replace(
        report.work55.dual, graph_dual_unit_distance="1/3",
        intrinsic_barycentric_path_length="1/3",
        distance_layers_distinct=False, digest="",
    ))
    bad55_cellular = of._seal(replace(
        report.work55.operation_comparison, identity_map_cellular=True,
        digest="",
    ))
    bad55_scale = of._seal(replace(
        report.work55.operation_comparison,
        ambient_metric_scale_dependent=False,
        ambient_metric_presentation_dependent=False, digest="",
    ))
    bad55_flip_types = of._seal(replace(
        report.work55.operation_comparison,
        weighted_dual_isometric_flip_edges=(
            report.work55.operation_comparison.signature_preserving_flip_edges
        ), digest="",
    ))
    bad55_primal_panel = of._seal(replace(
        report.work55, primal=bad55_primal, digest="",
    ))
    bad55_dual_panel = of._seal(replace(
        report.work55, dual=bad55_dual, digest="",
    ))
    bad55_cellular_panel = of._seal(replace(
        report.work55, operation_comparison=bad55_cellular, digest="",
    ))
    bad55_scale_panel = of._seal(replace(
        report.work55, operation_comparison=bad55_scale, digest="",
    ))
    bad55_flip_panel = of._seal(replace(
        report.work55, operation_comparison=bad55_flip_types, digest="",
    ))
    bad134_decoration = of._seal(replace(
        report.work134.operation_comparison, decoration_changed=False, digest="",
    ))
    bad134_distance = of._seal(replace(
        report.work134.operation_comparison, operation_distance=0, digest="",
    ))
    bad134_inverse = of._seal(replace(
        report.work134.operation_comparison,
        inverse_metric_section_exists=True, digest="",
    ))
    bad134_angle = of._seal(replace(
        report.work134.angle_deficits[0], subdivision_isometry=True, digest="",
    ))
    bad134_decoration_panel = of._seal(replace(
        report.work134, operation_comparison=bad134_decoration, digest="",
    ))
    bad134_distance_panel = of._seal(replace(
        report.work134, operation_comparison=bad134_distance, digest="",
    ))
    bad134_inverse_panel = of._seal(replace(
        report.work134, operation_comparison=bad134_inverse, digest="",
    ))
    bad134_angle_panel = of._seal(replace(
        report.work134, angle_deficits=(bad134_angle,),
        digest="",
    ))
    forged_gram = tuple(
        tuple((3, 8) if row == column else (1, 8) for column in range(4))
        for row in range(4)
    )
    bad0_primal = of._seal(replace(
        report.regular_tetrahedron.primal,
        centered_gram_matrix=forged_gram, digest="",
    ))
    bad0_dual = of._seal(replace(
        report.regular_tetrahedron.dual,
        intrinsic_barycentric_path_length="1",
        ambient_centroid_chord_length="1", distance_layers_distinct=False,
        intrinsic_barycentric_path_squared=(1, 1),
        ambient_centroid_chord_squared=(1, 1),
        digest="",
    ))
    bad0_primal_panel = of._seal(replace(
        report.regular_tetrahedron, primal=bad0_primal, digest="",
    ))
    bad0_dual_panel = of._seal(replace(
        report.regular_tetrahedron, dual=bad0_dual, digest="",
    ))
    return (
        _attack_replace(report, "identifier", "forged"),
        _attack_replace(report, "source_pins", report.source_pins[:-1]),
        _attack_replace(report, "work55", bad55_primal_panel),
        _attack_replace(report, "work55", bad55_dual_panel),
        _attack_replace(report, "work55", bad55_cellular_panel),
        _attack_replace(report, "work55", bad55_scale_panel),
        _attack_replace(report, "work55", bad55_flip_panel),
        _attack_replace(report, "work134", bad134_decoration_panel),
        _attack_replace(report, "work134", bad134_distance_panel),
        _attack_replace(report, "work134", bad134_inverse_panel),
        _attack_replace(report, "work134", bad134_angle_panel),
        _attack_replace(report, "regular_tetrahedron", bad0_primal_panel),
        _attack_replace(report, "regular_tetrahedron", bad0_dual_panel),
        _attack_replace(report, "canonical_metric_claimed", True),
        _attack_replace(report, "cat0_claimed", True),
        _attack_replace(report, "general_completeness_claimed", True),
        _attack_replace(report, "retained_nonclaims", ()),
    )


def self_check(*, replay_sources: bool = True) -> Work142CarrierMetricControlsReport:
    report = build_work142_carrier_metric_controls_report()
    if not verify_work142_carrier_metric_controls_report(
        report, replay_sources=replay_sources,
    ):
        raise AssertionError("Work142 carrier metric self-check failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work142 focused mutation attack was accepted")
    return report
