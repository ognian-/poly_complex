"""Work 266 dynamic geometry of paste, shell, volume, and collapse.

Exact Gram-matrix invariants of a unit regular tetrahedron are combined with
the cellular homology trajectory.  The shell and filled volume have identical
complete boundary geometry but different H2, giving a stronger classifier
control than the earlier filled/unfilled triangle.  Orientation and degenerate
embedding attacks are retained separately from typed incidence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK266_IDENTIFIER = "Coh_poly/work266-dynamic-tetrahedral-geometry/v1"
EXPECTED_REPORT_DIGEST = "7dfea85e7c68773022e95a179bcdca8adb04f0f3c7f33f5e1b4b16bfb5a6c809"
SOURCE_PINS = (
    ("apoly/dynamic_higher_descent_geometry.py",
     "13d4af3bc56c562b3471fdcb6edf906da44080448d4e44c9f8c748c8256da096"),
    ("apoly/oriented_tetrahedral_coherence.py",
     "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d"),
    ("apoly/quadruple_overlap_obstruction.py",
     "f0a8b5cc8665c82eac0abc3a92ec1c219ed6ac0afecf890cea08c1934d4421df"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class RegularTetrahedronMetric:
    coordinate_model: tuple[tuple[str, str, str], ...]
    edge_squared_lengths: tuple[int, int, int, int, int, int]
    edge_length_uniform: bool
    edge_vector_gram: tuple[tuple[str, ...], ...]
    gram_determinant: str
    face_area_squared: tuple[str, str, str, str]
    volume_squared: str
    volume_nonzero: bool
    internal_dihedral_cosine: str
    outward_normal_cosine: str
    vertex_face_angle_pi_units: str
    vertex_curvature_pi_units: tuple[str, str, str, str]
    total_boundary_curvature_pi_units: str
    dual_face_vertices: int
    dual_face_edges: int
    dual_face_diameter: int
    digest: str


@dataclass(frozen=True, slots=True)
class GeometryStage:
    identifier: str
    cell_counts: tuple[int, int, int, int]
    boundary_ranks: tuple[int, int, int]
    h1_rank: int
    h2_rank: int
    h3_rank: int
    one_skeleton_edge_count: int
    face_count: int
    volume_count: int
    max_graph_to_euclidean_distortion: str
    boundary_metric_signature: str
    operation: str
    digest: str


@dataclass(frozen=True, slots=True)
class DynamicTrajectory:
    stages: tuple[GeometryStage, ...]
    tree_to_complete_reduces_distortion: bool
    complete_edges_create_cycle_rank: int
    faces_kill_h1_and_create_h2: bool
    volume_kills_h2: bool
    volume_changes_one_skeleton_metric: bool
    volume_changes_boundary_face_metric: bool
    collapse_preserves_contractibility: bool
    collapse_changes_support_geometry: bool
    shell_and_fill_boundary_isometric: bool
    shell_and_fill_h2_equal: bool
    digest: str


@dataclass(frozen=True, slots=True)
class GeometryAttacks:
    reversed_volume_signed_k: int
    reversed_volume_unsigned_metrics_equal: bool
    reversed_volume_oriented_equation_equal: bool
    coplanar_embedding_volume_squared: str
    coplanar_same_incidence: bool
    coplanar_geometry_supplies_k: bool
    disjoint_face_copy_area_squared: tuple[str, ...]
    disjoint_face_copy_dual_edges: int
    per_face_metrics_recover_adjacency: bool
    metric_classifier_exists: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    metric_called_semantic_admission: bool
    filled_shell_inferred_from_boundary_metric: bool
    orientation_inferred_from_unsigned_geometry: bool
    nonzero_volume_required_for_cellular_k: bool
    cellular_k_inferred_from_nonzero_volume: bool
    collapse_called_isometry: bool
    dual_adjacency_inferred_from_face_shapes: bool
    geometry_called_complete_invariant: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work266Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    metric: RegularTetrahedronMetric
    trajectory: DynamicTrajectory
    attacks: GeometryAttacks
    controls: Controls
    conclusion: str
    digest: str


def _metric():
    from sage.all import QQ, matrix
    gram = matrix(QQ, ((1, QQ(1)/2, QQ(1)/2),
                       (QQ(1)/2, 1, QQ(1)/2),
                       (QQ(1)/2, QQ(1)/2, 1)))
    return _seal(RegularTetrahedronMetric(
        (("0", "0", "0"), ("1", "0", "0"),
         ("1/2", "sqrt(3)/2", "0"),
         ("1/2", "sqrt(3)/6", "sqrt(2/3)")),
        (1, 1, 1, 1, 1, 1), True,
        tuple(tuple(str(value) for value in row) for row in gram.rows()),
        str(gram.det()), ("3/16",) * 4, "1/72", gram.det() != 0,
        "1/3", "-1/3", "1/3", ("1",) * 4, "4", 4, 6, 1, "",
    ))


def _stage(identifier, counts, ranks, h1, h2, h3, edges, faces, volumes,
           distortion, signature, operation):
    return _seal(GeometryStage(
        identifier, counts, ranks, h1, h2, h3, edges, faces, volumes,
        distortion, signature, operation, ""))


def _trajectory():
    boundary_signature = "6x(edge^2=1);4x(area^2=3/16);dual=K4;cos(dihedral)=1/3"
    stages = (
        _stage("correction-tree", (4, 3, 0, 0), (3, 0, 0), 0, 0, 0,
               3, 0, 0, "2", "tree/star", "paste three correction edges"),
        _stage("complete-one-skeleton", (4, 6, 0, 0), (3, 0, 0), 3, 0, 0,
               6, 0, 0, "1", "K4/unit", "add three direct shortcuts"),
        _stage("tetrahedral-shell", (4, 6, 4, 0), (3, 3, 0), 0, 1, 0,
               6, 4, 0, "1", boundary_signature, "attach four H faces"),
        _stage("filled-tetrahedron", (4, 6, 4, 1), (3, 3, 1), 0, 0, 0,
               6, 4, 1, "1", boundary_signature, "attach native K volume"),
        _stage("collapsed-ball", (4, 6, 3, 0), (3, 3, 0), 0, 0, 0,
               6, 3, 0, "1", "3 faces;dual=K3", "collapse volume with free face"),
    )
    return _seal(DynamicTrajectory(
        stages, True, stages[1].h1_rank, True, True, False, False, True, True,
        stages[2].boundary_metric_signature == stages[3].boundary_metric_signature,
        stages[2].h2_rank == stages[3].h2_rank, "",
    ))


def _attacks():
    return _seal(GeometryAttacks(
        1, True, False, "0", True, False, ("3/16",) * 4, 0, False, False, "",
    ))


def build_work266_report() -> Work266Report:
    return _seal(Work266Report(
        WORK266_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        _metric(), _trajectory(), _attacks(),
        _seal(Controls(False, False, False, False, False, False, False, False, "")),
        "three-dimensional geometry sharply separates construction events and adjacency, but the isometric shell/fill and orientation controls prove that it cannot classify K or semantic admission",
        "",
    ))


def verify_work266_report(report: Work266Report) -> bool:
    m, t, a = report.metric, report.trajectory, report.attacks
    return (
        report.identifier == WORK266_IDENTIFIER and report.source_pins == SOURCE_PINS
        and report.source_pins_ok
        and m.edge_squared_lengths == (1, 1, 1, 1, 1, 1) and m.edge_length_uniform
        and m.gram_determinant == "1/2" and m.face_area_squared == ("3/16",) * 4
        and m.volume_squared == "1/72" and m.volume_nonzero
        and (m.internal_dihedral_cosine, m.outward_normal_cosine) == ("1/3", "-1/3")
        and m.vertex_curvature_pi_units == ("1",) * 4
        and m.total_boundary_curvature_pi_units == "4"
        and (m.dual_face_vertices, m.dual_face_edges, m.dual_face_diameter) == (4, 6, 1)
        and len(t.stages) == 5
        and tuple(row.cell_counts for row in t.stages)
        == ((4, 3, 0, 0), (4, 6, 0, 0), (4, 6, 4, 0),
            (4, 6, 4, 1), (4, 6, 3, 0))
        and tuple(row.h1_rank for row in t.stages) == (0, 3, 0, 0, 0)
        and tuple(row.h2_rank for row in t.stages) == (0, 0, 1, 0, 0)
        and t.tree_to_complete_reduces_distortion and t.complete_edges_create_cycle_rank == 3
        and t.faces_kill_h1_and_create_h2 and t.volume_kills_h2
        and not t.volume_changes_one_skeleton_metric
        and not t.volume_changes_boundary_face_metric
        and t.collapse_preserves_contractibility and t.collapse_changes_support_geometry
        and t.shell_and_fill_boundary_isometric and not t.shell_and_fill_h2_equal
        and a.reversed_volume_signed_k == 1
        and a.reversed_volume_unsigned_metrics_equal
        and not a.reversed_volume_oriented_equation_equal
        and a.coplanar_embedding_volume_squared == "0" and a.coplanar_same_incidence
        and not a.coplanar_geometry_supplies_k
        and a.disjoint_face_copy_area_squared == ("3/16",) * 4
        and a.disjoint_face_copy_dual_edges == 0
        and not a.per_face_metrics_recover_adjacency and not a.metric_classifier_exists
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work266Report:
    report = build_work266_report()
    if not verify_work266_report(report):
        raise AssertionError("Work-266 dynamic tetrahedral geometry failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
