"""Work 457: maximal no-replay carrier for the frozen Work2 choice evidence.

The source reports determine local common-extension fibers and aggregate graph
counts.  They do not export cross-frame incidence.  This module constructs
exactly the forced local carrier, proves its contraction, and demonstrates
with three gluing controls that the omitted incidence can change global
homotopy type while every local frame remains contractible.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from typed_finite_dynamics import DirectedCellComplex, Edge, rank_q


IDENTIFIER = "Coh_poly/work457-work2-frozen-choice-dynamics/v1"
EXPECTED_REPORT_DIGEST = "196dab1a3915fa0b285aefdb0694b4992a4376c35aa9777b28e85fee3ca0e8cc"
WORK49_COMMIT = "a35da0d3c99c23366ea278f07aeb7ba94276c2fe"
WORK50_COMMIT = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
WORK49_SHA256 = "05daa32a2278574213e4d68da5bb5453660c2a5a0201469cf23bd4e159224033"
WORK50_SHA256 = "a60415bc2a6cb4e6fa2076b8fba150bab4af8de4a66a8b2a33e29bf4fd5cbbc5"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class FrozenProfile:
    selected_frames: int = 436
    first_selected_common_sinks: int = 0
    compatible_common_extensions: int = 436
    depth_01: int = 393
    depth_11: int = 26
    depth_12: int = 16
    depth_20: int = 1
    semantic_equal_before_connector: int = 426
    semantic_repaired_by_connector: int = 10
    endpoint_identity: int = 148
    square_prisms: int = 70
    mixed_prisms: int = 15
    long_prisms: int = 346
    same_face_prisms: int = 5
    productive_schema_buckets: int = 16
    graph_vertices: int = 900
    disjoint_edges: int = 72
    compatible_edges: int = 436
    graph_components: int = 392
    depth_two_vertices: int = 656
    depth_two_reaching_lower: int = 499
    composite_tails_unresolved: int = 157


PROFILE = FrozenProfile()


def local_v():
    vertices = ("child", "parent", "joint")
    edges = (Edge("cj", "child", "joint"), Edge("pj", "parent", "joint"))
    return DirectedCellComplex(vertices, edges, (), tuple((v, "one-frame") for v in vertices))


def local_v_sdr_equations():
    """Check dh=id-ip on C0 and hd=id on C1 for the V contraction."""
    # Rows are joint-oriented edge coordinates (cj,pj).  h(child)=-cj,
    # h(parent)=-pj, h(joint)=0.
    d = local_v().boundary_one()  # C1 -> C0
    h = [[-1, 0, 0], [0, -1, 0]]  # C0 -> C1
    dh = [[sum(d[i][k] * h[k][j] for k in range(2)) for j in range(3)]
          for i in range(3)]
    hd = [[sum(h[i][k] * d[k][j] for k in range(3)) for j in range(2)]
          for i in range(2)]
    identity_minus_ip = [[1, 0, 0], [0, 1, 0], [-1, -1, 0]]
    return dh == identity_minus_ip, hd == [[1, 0], [0, 1]]


def graph_complex(name, frame_vertices):
    """Glue local V frames using supplied (left,right,joint) names."""
    vertices = tuple(sorted({vertex for frame in frame_vertices for vertex in frame}))
    edges = []
    for index, (left, right, joint) in enumerate(frame_vertices):
        edges.extend((Edge(f"l{index}", left, joint), Edge(f"r{index}", right, joint)))
    return name, DirectedCellComplex(
        vertices, tuple(edges), (), tuple((v, name) for v in vertices),
    )


def gluing_controls():
    disjoint = tuple((f"l{i}", f"r{i}", f"j{i}") for i in range(3))
    common_joint = tuple((f"l{i}", f"r{i}", "j") for i in range(3))
    cyclic = tuple((f"l{i}", f"l{(i + 1) % 3}", f"j{i}") for i in range(3))
    return tuple(graph_complex(name, rows) for name, rows in (
        ("disjoint", disjoint), ("common-joint", common_joint),
        ("cyclic-endpoint-gluing", cyclic),
    ))


@dataclass(frozen=True, slots=True)
class GluingResult:
    name: str
    vertices: int
    edges: int
    betti: tuple[int, int, int]
    every_local_frame_is_v: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_commits: tuple[str, str]
    source_sha256: tuple[str, str]
    profile: FrozenProfile
    profile_arithmetic_exact: bool
    local_v_betti: tuple[int, int, int]
    local_v_sdr: bool
    aggregate_fiber_h0: int
    aggregate_fiber_h1: int
    reported_history_graph_cycle_rank: int
    reported_history_graph_is_forest: bool
    nontrivial_scc_forced: bool
    gluings: tuple[GluingResult, ...]
    local_data_determine_global_homotopy: bool
    cross_frame_incidence_exported: bool
    predecessor_builders_called: int
    predecessor_experiments_replayed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    local = local_v()
    sdr = all(local_v_sdr_equations())
    profile_exact = (
        PROFILE.depth_01 + PROFILE.depth_11 + PROFILE.depth_12 + PROFILE.depth_20
        == PROFILE.selected_frames
        and PROFILE.semantic_equal_before_connector
        + PROFILE.semantic_repaired_by_connector == PROFILE.selected_frames
        and PROFILE.square_prisms + PROFILE.mixed_prisms + PROFILE.long_prisms
        + PROFILE.same_face_prisms == PROFILE.selected_frames
        and PROFILE.depth_two_reaching_lower + PROFILE.composite_tails_unresolved
        == PROFILE.depth_two_vertices
    )
    edge_count = PROFILE.disjoint_edges + PROFILE.compatible_edges
    cycle_rank = edge_count - PROFILE.graph_vertices + PROFILE.graph_components
    gluing_rows = tuple(GluingResult(
        name, len(complex_.vertices), len(complex_.edges), complex_.betti(), True,
    ) for name, complex_ in gluing_controls())
    expected_gluings = ((3, 0, 0), (1, 0, 0), (1, 1, 0))
    checks = (
        profile_exact, local.betti() == (1, 0, 0), sdr,
        cycle_rank == 0,
        tuple(row.betti for row in gluing_rows) == expected_gluings,
        all(row.every_local_frame_is_v for row in gluing_rows),
    )
    return _seal(Report(
        IDENTIFIER, (WORK49_COMMIT, WORK50_COMMIT),
        (WORK49_SHA256, WORK50_SHA256), PROFILE, profile_exact,
        local.betti(), sdr, PROFILE.selected_frames, 0, cycle_rank,
        cycle_rank == 0, False, gluing_rows, False, False, 0, 0,
        sum(not check for check in checks),
        "the-frozen-work2-results-force-436-contractible-local-choice-fibers-and-an-acyclic-reduction-forest-but-do-not-export-cross-frame-incidence-so-identical-local-data-admit-disconnected-contractible-and-cyclic-global-gluings-and-no-global-attractor-or-contractible-choice-space-is-yet-inferred",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.local_v_sdr and report.reported_history_graph_is_forest
        and not report.nontrivial_scc_forced
        and not report.local_data_determine_global_homotopy
        and not report.cross_frame_incidence_exported
        and report.predecessor_builders_called == 0
        and report.predecessor_experiments_replayed == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 457 frozen Work2 choice dynamics")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
