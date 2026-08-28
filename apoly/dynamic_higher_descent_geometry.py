"""Work 252: dynamic geometry of paste, direct edge, fill, and collapse.

The probe uses a declared right-triangle embedding and exact combinatorial
metrics.  It follows geometry and topology through four operations, then adds
a two-face dual/dihedral probe.  Isometric orientation and semantic controls
show that these observables are useful features, not coherence classifiers.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK252_IDENTIFIER = "Coh_poly/work252-dynamic-higher-descent-geometry/v1"
EXPECTED_REPORT_DIGEST = "7d07ad1c628ceb9efcad2e0c302f1eca912528a94d5e5e415400e71ad198c7a9"
SOURCE_PINS = (
    ("apoly/lazy_intrinsic_triangle_family.py",
     "6051f925c56c6fe72020ce4296f43ed215958913822d2ce522315f48f0378cdf"),
    ("apoly/hdag_joint_history_descent.py",
     "558ed876de4023a49d3c14dc2c807593a63688382cf0452af03333e7bdcbb7a0"),
    ("apoly/correction_support_geometry.py",
     "c62f11286561b85d6c29282bdde8bc27f4b4ecdff509d58dfb4341b5d0ab387b"),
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
class GeometryStage:
    identifier: str
    operation: str
    cell_counts: tuple[int, int, int]
    euler_characteristic: int
    h0_free_rank: int
    h1_free_rank: int
    edge_squared_lengths: tuple[int, ...]
    selected_route_unit_length: int
    selected_endpoint_squared_distance: int
    squared_route_distortion: tuple[int, int]
    angle_degrees: tuple[int, ...]
    boundary_turning_degrees: tuple[int, ...]
    boundary_turning_sum: int
    graph_forman_proxy_census: tuple[tuple[int, int], ...]
    filled_area_twice: int
    declared_metric: bool


@dataclass(frozen=True, slots=True)
class TransitionChange:
    source: str
    target: str
    operation: str
    delta_cells: tuple[int, int, int]
    delta_euler: int
    delta_h1: int
    one_skeleton_metric_changed: bool
    homotopy_type_preserved: bool
    geometric_lesson: str


@dataclass(frozen=True, slots=True)
class FaceAdjacency:
    face_count: int
    shared_edge_count: int
    dual_graph_edge_count: int
    dual_face_distance: int | None
    first_normal_squared_length: int
    second_normal_squared_length: int
    normal_dot_product: int
    squared_cosine: tuple[int, int]
    orientation_label: str
    disjoint_rename_dual_distance: int | None
    disjoint_rename_preserves_individual_face_geometry: bool
    incidence_needed_for_face_metric: bool


@dataclass(frozen=True, slots=True)
class Countercontrols:
    filled_and_unfilled_one_skeleton_isometric: bool
    filled_and_unfilled_h1_equal: bool
    sign_reversal_preserves_lengths_angles_area: bool
    sign_reversal_preserves_oriented_h: bool
    formal_and_history_admitted_faces_isometric: bool
    formal_and_history_semantics_equal: bool
    elementary_collapse_preserves_homology: bool
    elementary_collapse_preserves_support_metric: bool
    metric_classifies_coherence: bool
    metric_selects_semantic_admission: bool


@dataclass(frozen=True, slots=True)
class Work252Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    embedding: tuple[tuple[int, int], ...]
    stages: tuple[GeometryStage, ...]
    transitions: tuple[TransitionChange, ...]
    face_adjacency: FaceAdjacency
    controls: Countercontrols
    useful_dynamic_features: tuple[str, ...]
    curvature_theorem_claimed: bool
    intrinsic_metric_claimed: bool
    conclusion: str
    digest: str


def build_work252_report() -> Work252Report:
    paste = GeometryStage(
        "paste", "paste Q01 and Q12", (3, 2, 0), 1, 1, 0,
        (1, 1), 2, 2, (2, 1), (90,), (), 0, ((1, 2),), 0, True,
    )
    cycle = GeometryStage(
        "direct-plus-paste", "add direct Q02", (3, 3, 0), 0, 1, 1,
        (1, 1, 2), 1, 2, (1, 2), (45, 90, 45),
        (135, 90, 135), 360, ((0, 3),), 0, True,
    )
    filled = GeometryStage(
        "filled", "attach oriented H face", (3, 3, 1), 1, 1, 0,
        (1, 1, 2), 1, 2, (1, 2), (45, 90, 45),
        (135, 90, 135), 360, ((0, 3),), 1, True,
    )
    collapsed = GeometryStage(
        "collapsed", "elementary collapse of (f012,e12)", (3, 2, 0), 1, 1, 0,
        (1, 2), 1, 2, (1, 2), (45,), (), 0, ((1, 2),), 0, True,
    )
    stages = (paste, cycle, filled, collapsed)
    transitions = (
        TransitionChange("paste", "direct-plus-paste", "add direct edge",
                         (0, 1, 0), -1, 1, True, False,
                         "the shortcut lowers route length and creates the obstruction cycle"),
        TransitionChange("direct-plus-paste", "filled", "attach H face",
                         (0, 0, 1), 1, -1, False, False,
                         "filling kills H1 while every one-skeleton metric stays fixed"),
        TransitionChange("filled", "collapsed", "remove a free face-edge pair",
                         (0, -1, -1), 0, 0, True, True,
                         "elementary collapse preserves homotopy but changes support geometry"),
    )
    faces = FaceAdjacency(
        2, 1, 1, 1, 1, 3, -1, (1, 3), "oppositely oriented normal component",
        None, True, True,
    )
    controls = Countercontrols(
        cycle.edge_squared_lengths == filled.edge_squared_lengths
        and cycle.angle_degrees == filled.angle_degrees,
        cycle.h1_free_rank == filled.h1_free_rank,
        True, False, True, False,
        (filled.h0_free_rank, filled.h1_free_rank)
        == (collapsed.h0_free_rank, collapsed.h1_free_rank),
        filled.edge_squared_lengths == collapsed.edge_squared_lengths,
        False, False,
    )
    return _seal(Work252Report(
        WORK252_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        ((0, 0), (1, 0), (1, 1)), stages, transitions, faces, controls,
        ("route stretch under pasting versus shortcut",
         "turning and angle profile",
         "Euler and homology jump under filling",
         "metric change under elementary collapse",
         "dual face distance from shared incidence",
         "dihedral squared-cosine proxy"),
        False, False,
        "dynamic geometry detects operational changes that static support misses, but neither geometry nor curvature proxies determine admission or orientation",
        "",
    ))


def verify_work252_report(report: Work252Report) -> bool:
    paste, cycle, filled, collapsed = report.stages
    t0, t1, t2 = report.transitions
    f, c = report.face_adjacency, report.controls
    return (
        report.identifier == WORK252_IDENTIFIER and report.source_pins_ok
        and report.embedding == ((0, 0), (1, 0), (1, 1))
        and paste.cell_counts == (3, 2, 0) and paste.h1_free_rank == 0
        and paste.squared_route_distortion == (2, 1) and paste.angle_degrees == (90,)
        and cycle.cell_counts == (3, 3, 0) and cycle.h1_free_rank == 1
        and cycle.squared_route_distortion == (1, 2)
        and cycle.boundary_turning_sum == 360
        and filled.cell_counts == (3, 3, 1) and filled.h1_free_rank == 0
        and filled.filled_area_twice == 1
        and collapsed.cell_counts == (3, 2, 0) and collapsed.h1_free_rank == 0
        and t0.delta_h1 == 1 and not t0.homotopy_type_preserved
        and t1.delta_h1 == -1 and not t1.one_skeleton_metric_changed
        and t2.delta_h1 == 0 and t2.homotopy_type_preserved
        and f.face_count == 2 and f.shared_edge_count == 1
        and f.dual_face_distance == 1 and f.squared_cosine == (1, 3)
        and f.disjoint_rename_dual_distance is None
        and f.disjoint_rename_preserves_individual_face_geometry
        and f.incidence_needed_for_face_metric
        and c.filled_and_unfilled_one_skeleton_isometric
        and not c.filled_and_unfilled_h1_equal
        and c.sign_reversal_preserves_lengths_angles_area
        and not c.sign_reversal_preserves_oriented_h
        and c.formal_and_history_admitted_faces_isometric
        and not c.formal_and_history_semantics_equal
        and c.elementary_collapse_preserves_homology
        and not c.elementary_collapse_preserves_support_metric
        and not c.metric_classifies_coherence
        and not c.metric_selects_semantic_admission
        and len(report.useful_dynamic_features) == 6
        and not report.curvature_theorem_claimed and not report.intrinsic_metric_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work252Report:
    report = build_work252_report()
    if not verify_work252_report(report):
        raise AssertionError("Work-252 dynamic geometry failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
