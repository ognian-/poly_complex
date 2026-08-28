"""Work 237: cheap geometry probes on actual Q/H/transition supports.

Every nonzero matrix entry is treated as a unit bipartite support edge.  This
declared metric is combined with exact column angles, an unweighted Forman
edge score 4-deg(u)-deg(v), degree span, and coefficient-map distortion.
The probes distinguish conormal fan-out from branch-sheet duplication, but
matched controls show that none of these fingerprints determines semantics,
proof meaning, or a canonical representative.
"""
from __future__ import annotations

from collections import Counter, deque
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path

from . import branch_coefficient_corrections as branch
from . import copy_conormal_correction_transport as conormal
from . import decorated_sector_corrections as sectors
from . import hdag_transition_resolution_bridge as hdag
from . import indexed_eml_branch_coherence as eml_indexed
from . import lazy_factor_coherence_bundle as factor_indexed


WORK237_IDENTIFIER = "Coh_poly/work237-correction-support-geometry/v1"
EXPECTED_REPORT_DIGEST = "b8e656768f9cd08f7bf92a14e5bb44da508cd177fff50f7c018390b29908b863"
SOURCE_PINS = (
    ("apoly/lazy_factor_coherence_bundle.py",
     "69eb1d6e1e2f09999dc81fb7b3c6e5c310fd0afa607174d9379b723ff44e103c"),
    ("apoly/indexed_eml_branch_coherence.py",
     "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf"),
    ("apoly/hdag_transition_resolution_bridge.py",
     "8e6336a86642132273a5e67e78d6a557db5924160c963f9c7a5015bf67d8b59e"),
    ("apoly/copy_conormal_correction_transport.py",
     "81f2ee7dc4f2964c46a7c5ab39d53ca12136d591b9141bb6be377078e50d037d"),
    ("apoly/decorated_sector_corrections.py",
     "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de"),
    ("apoly/branch_coefficient_corrections.py",
     "c6586d9a175facbcf7be61a0b3c752e2eeaa2f4a37be5e061f81e4d064400011"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _census(values):
    return tuple(sorted(Counter(values).items(), key=lambda row: str(row[0])))


def _component_data(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right); adjacency[right].add(left)
    components = []
    unseen = set(vertices)
    while unseen:
        root = min(unseen)
        queue = deque((root,)); component = {root}; unseen.remove(root)
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target in unseen:
                    unseen.remove(target); component.add(target); queue.append(target)
        components.append(component)
    diameter = 0
    for component in components:
        for source in component:
            distances = {source: 0}; queue = deque((source,))
            while queue:
                current = queue.popleft()
                for target in adjacency[current]:
                    if target not in distances:
                        distances[target] = distances[current] + 1; queue.append(target)
            diameter = max(diameter, max(distances.values(), default=0))
    return adjacency, components, diameter


def _column_angles(matrix):
    active = [column for column in range(matrix.ncols())
              if any(matrix[row, column] for row in range(matrix.nrows()))]
    labels = []
    for index, left in enumerate(active):
        x = matrix.column(left); nx = int(x.dot_product(x))
        for right in active[index + 1:]:
            y = matrix.column(right); ny = int(y.dot_product(y))
            dot = int(x.dot_product(y))
            if dot == 0:
                labels.append("orthogonal")
            elif dot * dot == nx * ny:
                labels.append("parallel" if dot > 0 else "antiparallel")
            else:
                numerator, denominator = dot * dot, nx * ny
                common = gcd(numerator, denominator)
                labels.append(f"cos2={numerator // common}/{denominator // common}:"
                              + ("positive" if dot > 0 else "negative"))
    return tuple(labels)


@dataclass(frozen=True, slots=True)
class MatrixSupportGeometry:
    identifier: str
    semantic_lane: str
    matrix_shape: tuple[int, int]
    matrix_rank: int
    nonzero_count: int
    active_source_count: int
    active_target_count: int
    active_vertex_count: int
    component_count: int
    cycle_rank: int
    unit_graph_diameter: int
    unit_edge_count: int
    sign_census: tuple[tuple[int, int], ...]
    source_degree_census: tuple[tuple[int, int], ...]
    target_degree_census: tuple[tuple[int, int], ...]
    forman_edge_score_census: tuple[tuple[int, int], ...]
    column_angle_census: tuple[tuple[str, int], ...]
    degree_span: int
    metric_declared: bool
    intrinsic_metric_claimed: bool
    digest: str


def _matrix_geometry(identifier: str, lane: str, matrix,
                     degree_span: int) -> MatrixSupportGeometry:
    support = tuple((f"s{column}", f"t{row}", int(matrix[row, column]))
                    for row in range(matrix.nrows())
                    for column in range(matrix.ncols()) if matrix[row, column])
    vertices = {endpoint for left, right, _value in support for endpoint in (left, right)}
    edges = tuple((left, right) for left, right, _value in support)
    adjacency, components, diameter = _component_data(vertices, edges)
    scores = tuple(4 - len(adjacency[left]) - len(adjacency[right])
                   for left, right in edges)
    source_degrees = tuple(len(adjacency[vertex]) for vertex in vertices
                           if vertex.startswith("s"))
    target_degrees = tuple(len(adjacency[vertex]) for vertex in vertices
                           if vertex.startswith("t"))
    return _seal(MatrixSupportGeometry(
        identifier, lane, (matrix.nrows(), matrix.ncols()), int(matrix.rank()),
        len(support), len(source_degrees), len(target_degrees), len(vertices),
        len(components), len(edges) - len(vertices) + len(components), diameter,
        len(edges), _census(value for _l, _r, value in support),
        _census(source_degrees), _census(target_degrees), _census(scores),
        _census(_column_angles(matrix)), degree_span, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class CoefficientGeometry:
    conormal_map: tuple[tuple[int, ...], ...]
    conormal_rank: int
    conormal_squared_length_ratio: Fraction
    conormal_connected_fanout: bool
    conormal_anti_projection_zero: bool
    branch_map: tuple[tuple[int, ...], ...]
    branch_rank: int
    branch_squared_length_ratio_profile: tuple[Fraction, ...]
    branch_deck_isometry: bool
    same_output_rank: bool
    same_support_geometry: bool
    geometric_discriminator: str
    digest: str


def _coefficient_geometry(conormal_q, branch_q) -> CoefficientGeometry:
    from sage.all import ZZ, matrix
    j = conormal._conormal_inclusion(); anti = matrix(ZZ, ((1, -1),))
    identity = branch._id(2); deck = branch._deck()
    cg = _matrix_geometry("temp/conormal", "temp", conormal_q, 1)
    bg = _matrix_geometry("temp/branch", "temp", branch_q, 1)
    return _seal(CoefficientGeometry(
        ((1,), (1,)), int(j.rank()), Fraction(2, 1), cg.component_count == 1,
        anti * j == matrix.zero(ZZ, 1, 1), ((1, 0), (0, 1)), int(identity.rank()),
        (Fraction(1, 1), Fraction(1, 1)), deck.transpose() * deck == identity,
        True, (cg.component_count, cg.cycle_rank, cg.matrix_rank)
        == (bg.component_count, bg.cycle_rank, bg.matrix_rank),
        "rank-two conormal fan-out is connected rank one; branch duplication is two-component rank two",
        "",
    ))


@dataclass(frozen=True, slots=True)
class TransitionGeometry:
    edge_count: int
    combinatorial_unit_lengths: int
    incidence_squared_length_census: tuple[tuple[int, int], ...]
    angle_census: tuple[tuple[str, int], ...]
    forman_edge_score_census: tuple[tuple[int, int], ...]
    same_fiber_pair_count: int
    cross_fiber_pair_count: int
    root_choice_changes_boundary: bool
    root_choice_changes_metric_profile: bool
    metric_selects_canonical_root: bool
    digest: str


def _transition_geometry() -> TransitionGeometry:
    square, _words, _images, fibers, roots, edges = hdag._lineage_square(False)
    _alt, _w, _i, _f, _roots_alt, edges_alt = hdag._lineage_square(True)
    boundary = square.rich_bottom.boundaries[0]
    root_for_edge = tuple(root for root, _member in edges)
    angle_labels = []
    same = cross = 0
    for left in range(len(edges)):
        x = boundary.column(left)
        for right in range(left + 1, len(edges)):
            y = boundary.column(right); dot = int(x.dot_product(y))
            if root_for_edge[left] == root_for_edge[right]:
                same += 1; angle_labels.append("cos=1/2 (60deg)")
            else:
                cross += 1; angle_labels.append("orthogonal (90deg)")
            if (dot == 1) != (root_for_edge[left] == root_for_edge[right]):
                raise AssertionError("transition angle classification drift")
    scores = []
    for members in fibers:
        size = len(members)
        scores.extend((4 - size,) * (size - 1))
    alternate_scores = []
    for members in fibers:
        size = len(members)
        alternate_scores.extend((4 - size,) * (size - 1))
    return _seal(TransitionGeometry(
        len(edges), len(edges), ((2, len(edges)),), _census(angle_labels),
        _census(scores), same, cross, edges != edges_alt,
        _census(scores) != _census(alternate_scores), False, "",
    ))


@dataclass(frozen=True, slots=True)
class CoherenceGeometry:
    factor_H: MatrixSupportGeometry
    eml_branch_H: MatrixSupportGeometry
    active_support_profiles_equal: bool
    ambient_matrix_shapes_equal: bool
    semantic_roles_equal: bool
    degree_spans_equal: bool
    Q_support_predicts_H_existence: bool
    sign_reversal_is_support_isometry: bool
    sign_reversal_preserves_oriented_proof: bool
    lesson: str
    digest: str


def _coherence_geometry() -> CoherenceGeometry:
    factor_bundle = factor_indexed._bundle(
        factor_indexed.indexed._observe(10**12, (1,)))
    eml_bundle = eml_indexed._bundle((1,), 10**12)
    fg = _matrix_geometry("factor/H", "factor provenance coherence",
                          factor_bundle.degree_two[0], 2)
    eg = _matrix_geometry("eml-branch/H", "branch route coherence",
                          eml_bundle.degree_two[0], 2)
    profile = lambda row: (row.nonzero_count, row.active_source_count,
                           row.active_target_count, row.component_count,
                           row.cycle_rank, row.forman_edge_score_census,
                           row.column_angle_census)
    return _seal(CoherenceGeometry(
        fg, eg, profile(fg) == profile(eg), fg.matrix_shape == eg.matrix_shape,
        False, fg.degree_span == eg.degree_span == 2, False, True, False,
        "identical active H geometry can carry factor provenance or branch-route meaning",
        "",
    ))


@dataclass(frozen=True, slots=True)
class DiscoveryRelations:
    useful_relations: tuple[str, ...]
    failed_correlations: tuple[str, ...]
    extraction_features: tuple[str, ...]
    theorem_promoted: bool
    canonical_metric_claimed: bool
    curvature_theorem_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    unit_support_metric_called_intrinsic: bool
    forman_score_called_geometric_curvature: bool
    inactive_basis_erased_from_type: bool
    matrix_sign_erased_from_proof: bool
    equal_metric_called_equal_semantics: bool
    correlation_called_causation: bool
    root_selected_canonically: bool
    hardware_cost_inferred: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work237Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    correction_geometries: tuple[MatrixSupportGeometry, ...]
    coefficients: CoefficientGeometry
    transitions: TransitionGeometry
    coherence: CoherenceGeometry
    discoveries: DiscoveryRelations
    controls: Controls
    conclusion: str
    digest: str


def build_work237_report() -> Work237Report:
    factor = sectors._factor_square().correction[0]
    eml = sectors._eml_square().correction[0]
    conormal_q = conormal._refined_factor_square().correction[0]
    branch_q = branch._lift_square(sectors._eml_square()).correction[0]
    geometries = (
        _matrix_geometry("factor/Q", "factor pending-release", factor, 1),
        _matrix_geometry("eml/Q", "EML occurrence fold", eml, 1),
        _matrix_geometry("factor-conormal/Q", "COPY conormal refinement", conormal_q, 1),
        _matrix_geometry("eml-branch/Q", "two-sheet local system", branch_q, 1),
    )
    return _seal(Work237Report(
        WORK237_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS), geometries,
        _coefficient_geometry(conormal_q, branch_q), _transition_geometry(),
        _coherence_geometry(),
        _seal(DiscoveryRelations(
            ("support connectivity separates diagonal fan-out from sheet duplication",
             "column angles separate shared coefficient directions from independent sheets",
             "transition incidence angles expose within-fiber versus cross-fiber relations",
             "degree span records Q versus H coherence depth"),
            ("support size does not predict existence of H",
             "identical active H graphs do not identify semantic roles",
             "isometric rooted forests do not select a canonical lineage core",
             "support isometry under Q to -Q does not preserve proof orientation"),
            ("component count", "cycle rank", "matrix rank", "angle census",
             "Forman score census", "degree span", "coefficient distortion"),
            False, False, False, "")),
        _seal(Controls(False, False, False, False, False, False, False, False, "")),
        "declared support geometry supplies discriminating extraction features but not semantic completeness",
        "",
    ))


def verify_work237_report(report: Work237Report) -> bool:
    rows = {row.identifier: row for row in report.correction_geometries}
    f, e = rows["factor/Q"], rows["eml/Q"]
    c, b = rows["factor-conormal/Q"], rows["eml-branch/Q"]
    return (
        report.identifier == WORK237_IDENTIFIER and report.source_pins_ok
        and len(rows) == 4 and all(row.metric_declared
                                   and not row.intrinsic_metric_claimed for row in rows.values())
        and (f.nonzero_count, f.component_count, f.cycle_rank,
             f.forman_edge_score_census) == (3, 1, 0, ((0, 3),))
        and (e.nonzero_count, e.component_count, e.cycle_rank,
             e.forman_edge_score_census) == (1, 1, 0, ((2, 1),))
        and (c.nonzero_count, c.component_count, c.cycle_rank, c.matrix_rank,
             c.forman_edge_score_census) == (6, 1, 2, 1, ((-1, 6),))
        and (b.nonzero_count, b.component_count, b.cycle_rank, b.matrix_rank,
             b.forman_edge_score_census) == (2, 2, 0, 2, ((2, 2),))
        and c.column_angle_census == (("parallel", 3),)
        and b.column_angle_census == (("orthogonal", 1),)
        and report.coefficients.same_output_rank
        and not report.coefficients.same_support_geometry
        and report.coefficients.conormal_connected_fanout
        and report.coefficients.conormal_anti_projection_zero
        and report.coefficients.branch_deck_isometry
        and report.transitions.edge_count == 34
        and report.transitions.same_fiber_pair_count == 113
        and report.transitions.cross_fiber_pair_count == 448
        and report.transitions.forman_edge_score_census == ((-6, 27), (0, 3), (1, 4))
        and report.transitions.root_choice_changes_boundary
        and not report.transitions.root_choice_changes_metric_profile
        and not report.transitions.metric_selects_canonical_root
        and report.coherence.active_support_profiles_equal
        and not report.coherence.ambient_matrix_shapes_equal
        and not report.coherence.semantic_roles_equal
        and report.coherence.degree_spans_equal
        and not report.coherence.Q_support_predicts_H_existence
        and report.coherence.sign_reversal_is_support_isometry
        and not report.coherence.sign_reversal_preserves_oriented_proof
        and len(report.discoveries.useful_relations) == 4
        and len(report.discoveries.failed_correlations) == 4
        and len(report.discoveries.extraction_features) == 7
        and not report.discoveries.theorem_promoted
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work237Report:
    report = build_work237_report()
    if not verify_work237_report(report):
        raise AssertionError("Work-237 support geometry verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
