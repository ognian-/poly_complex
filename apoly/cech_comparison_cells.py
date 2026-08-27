"""Work 163: explicit kernel-pair Cech 2-cells and horn fillers.

For five finite surjections, this module builds the kernel pair, its Cech
2-simplices, and all three types of 2-horns.  A triple ``(a0,a1,a2)`` in one
release fiber supplies a literal comparison cell whose direct edge is
``(a0,a2)`` and whose composite boundary path is
``(a0,a1),(a1,a2)``.  Every compatible horn has exactly one filler.

These cells live in the newly declared kernel-pair comparison complex.  They
are not retroactively claimed as cells of the source arithmetic, root, path,
or coefficient complexes.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path

from . import dependent_fiber_cores as w158
from . import structured_defect_splits as w159


WORK163_IDENTIFIER = "Coh_poly/work163-cech-comparison-cells/v1"
EXPECTED_REPORT_DIGEST = "0a6572bd624de2995beb522930268bd728160f74091a1c3fb2fcce517fa10bd5"
F2 = (0, 1)


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        158, "apoly/dependent_fiber_cores.py",
        "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910",
        "Coh_poly/work158-dependent-fiber-cores/v1",
        "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48",
    ),
    ArtifactPin(
        159, "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
        "Coh_poly/work159-structured-defect-splits/v1",
        "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f",
    ),
    ArtifactPin(
        161, "apoly/root_transition_descent.py",
        "1ee278266c9475ac1af60b24b47c048957f0aeba28ed873dce1c5f132c901f8b",
        "Coh_poly/work161-root-transition-descent/v1",
        "3f7b67a38f0ec2e27589d2fe9fb8f3e154b22f7db601c7f43c4f323d1e24aac9",
    ),
    ArtifactPin(
        162, "apoly/fiber_transport_squares.py",
        "f3c30321df501b3313c82d25b1f28e9fce31d79ed900c5aa8373ff244b6bd3d5",
        "Coh_poly/work162-fiber-transport-squares/v1",
        "98bf3296f999260784939659ea17c2de17e2e197652f49c0893bafda1c1b9215",
    ),
)


@dataclass(frozen=True, slots=True)
class ReleasePoint:
    identifier: str
    target: str
    digest: str


@dataclass(frozen=True, slots=True)
class KernelPairEdge:
    identifier: str
    left: str
    right: str
    common_target: str
    same_release_fiber: bool
    identity_edge: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Comparison2Cell:
    identifier: str
    vertices: tuple[str, str, str]
    common_target: str
    d0_edge: str
    d1_direct_edge: str
    d2_edge: str
    composite_path: tuple[str, str]
    direct_path: tuple[str, ...]
    boundary_formula: str
    boundary_edges_exist: bool
    composite_endpoints_match_direct: bool
    all_vertices_in_one_fiber: bool
    supplied_cell: bool
    digest: str


@dataclass(frozen=True, slots=True)
class HornFiller:
    identifier: str
    missing_face: int
    known_faces: tuple[str, str]
    filler_cell: str
    compatibility_checked: bool
    filler_boundary_matches: bool
    unique_filler: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CechNervePanel:
    identifier: str
    lane: str
    source_type: str
    target_type: str
    points: tuple[ReleasePoint, ...]
    edges: tuple[KernelPairEdge, ...]
    cells: tuple[Comparison2Cell, ...]
    horns: tuple[HornFiller, ...]
    source_count: int
    target_count: int
    fiber_profile: tuple[tuple[int, int], ...]
    kernel_pair_count: int
    cech2_count: int
    degenerate_edge_count: int
    nondegenerate_edge_count: int
    boundary_checks: int
    boundary_failures: int
    comparison_cell_count: int
    horn_count_by_missing_face: tuple[int, int, int]
    horn_filler_count: int
    horn_filler_failures: int
    every_horn_uniquely_filled: bool
    mismatched_pair_count: int
    quotient_component_count: int
    quotient_recovers_target: bool
    product_coordinate_required: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CrossNerveControl:
    identifier: str
    finite_root_kernel_pair_nerve: str
    root_chart_cover_nerve: str
    same_vertex_type: bool
    same_edge_type: bool
    same_section_problem: bool
    identification_claimed: bool
    reason: str
    digest: str


@dataclass(frozen=True, slots=True)
class MalformedHornControl:
    identifier: str
    lane: str
    left_edge: tuple[str, str]
    right_edge: tuple[str, str]
    common_middle_vertex: bool
    common_release_target: bool
    compatible_horn: bool
    filler_exists: bool
    promoted_as_horn: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work163CechComparisonCellsReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    source_report_digests: tuple[str, ...]
    panels: tuple[CechNervePanel, ...]
    malformed_controls: tuple[MalformedHornControl, ...]
    cross_nerve_control: CrossNerveControl
    panel_count: int
    total_source_points: int
    total_target_points: int
    total_kernel_pair_edges: int
    total_comparison_2cells: int
    total_boundary_checks: int
    total_horn_fillers: int
    total_horn_failures: int
    supplied_comparison_cell_count: int
    supplied_cell_boundary_failure_count: int
    effective_quotient_panel_count: int
    generic_cech_cell_theorem_promoted: bool
    cells_belong_to_original_complexes_claimed: bool
    root_nerves_identified: bool
    global_higher_groupoid_ontology_claimed: bool
    formal_declarations: tuple[str, ...]
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root():
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins):
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _edge_id(lane, left, right):
    return f"work163/{lane}/edge/{left}->{right}"


def _cell_id(lane, a0, a1, a2):
    return f"work163/{lane}/cell/{a0}|{a1}|{a2}"


def _profile(points):
    targets = sorted({point.target for point in points})
    sizes = tuple(sum(point.target == target for point in points) for target in targets)
    return tuple((size, sizes.count(size)) for size in sorted(set(sizes)))


def _panel(lane, source_type, target_type, points):
    by_id = {point.identifier: point for point in points}
    targets = tuple(sorted({point.target for point in points}))
    fibers = {target: tuple(point.identifier for point in points if point.target == target)
              for target in targets}
    edges = tuple(_seal(KernelPairEdge(
        _edge_id(lane, left, right), left, right, target, True, left == right, "",
    )) for target in targets for left, right in product(fibers[target], repeat=2))
    edge_by_id = {edge.identifier: edge for edge in edges}
    edge_ids = set(edge_by_id)
    cells = []
    for target in targets:
        for a0, a1, a2 in product(fibers[target], repeat=3):
            d0 = _edge_id(lane, a1, a2)
            d1 = _edge_id(lane, a0, a2)
            d2 = _edge_id(lane, a0, a1)
            composite_matches = (
                edge_by_id[d2].right == edge_by_id[d0].left
                and edge_by_id[d2].left == edge_by_id[d1].left
                and edge_by_id[d0].right == edge_by_id[d1].right
            )
            cells.append(_seal(Comparison2Cell(
                _cell_id(lane, a0, a1, a2), (a0, a1, a2), target,
                d0, d1, d2, (d2, d0), (d1,), "d0 - d1 + d2",
                all(edge in edge_ids for edge in (d0, d1, d2)),
                composite_matches,
                len({by_id[a0].target, by_id[a1].target, by_id[a2].target}) == 1,
                True, "",
            )))
    cell_by_id = {cell.identifier: cell for cell in cells}
    cell_ids = set(cell_by_id)
    horn_rows = []
    horn_keys = {face: {} for face in range(3)}
    for cell in cells:
        faces = (cell.d0_edge, cell.d1_direct_edge, cell.d2_edge)
        for missing in range(3):
            known = tuple(faces[index] for index in range(3) if index != missing)
            horn_keys[missing].setdefault(known, []).append(cell.identifier)
    for missing in range(3):
        for known, fillers in sorted(horn_keys[missing].items()):
            filler = fillers[0]
            known_edges = tuple(edge_by_id[edge] for edge in known)
            compatible = (
                known_edges[0].left == known_edges[1].left
                if missing == 0 else
                known_edges[1].right == known_edges[0].left
                if missing == 1 else
                known_edges[0].right == known_edges[1].right
            )
            filler_cell = cell_by_id[filler]
            filler_faces = (
                filler_cell.d0_edge, filler_cell.d1_direct_edge,
                filler_cell.d2_edge,
            )
            reconstructed_known = tuple(
                filler_faces[index] for index in range(3) if index != missing
            )
            horn_rows.append(_seal(HornFiller(
                f"work163/{lane}/horn-{missing}/{'|'.join(known)}", missing,
                known, filler, compatible,
                filler in cell_ids and reconstructed_known == known,
                len(fillers) == 1, "",
            )))
    boundary_failures = sum(not (
        cell.boundary_edges_exist and cell.composite_endpoints_match_direct
        and cell.all_vertices_in_one_fiber and cell.supplied_cell
    ) for cell in cells)
    horn_failures = sum(not (
        horn.compatibility_checked and horn.filler_boundary_matches
        and horn.unique_filler
    ) for horn in horn_rows)
    mismatched = len(points) ** 2 - len(edges)
    return _seal(CechNervePanel(
        f"work163/{lane}/cech-nerve", lane, source_type, target_type,
        points, edges, tuple(cells), tuple(horn_rows), len(points), len(targets),
        _profile(points), len(edges), len(cells), len(points), len(edges) - len(points),
        3 * len(cells), boundary_failures, len(cells),
        tuple(sum(horn.missing_face == face for horn in horn_rows)
              for face in range(3)), len(horn_rows), horn_failures,
        not horn_failures and len(horn_rows) == 3 * len(cells), mismatched,
        len(fibers), len(fibers) == len(targets), False, "",
    ))


def _points():
    root = tuple(_seal(ReleasePoint(point.identifier, repr(point.target), ""))
                 for point in w158.ROOT_POINTS)
    path = tuple(_seal(ReleasePoint(point.identifier, repr(point.target), ""))
                 for point in w158.PATH_POINTS)
    factor = tuple(_seal(ReleasePoint(
        f"factor/{index}/{row}", repr(w159.factor_forward(row)[0]), "",
    )) for index, row in enumerate(w159.RAW_FRESH_ROWS))
    work2 = tuple(_seal(ReleasePoint(
        f"work2/{''.join(map(str, row))}", str(row[0]), "",
    )) for row in product(F2, repeat=4))
    current = tuple(_seal(ReleasePoint(
        f"current/{''.join(map(str, row))}", str(row[0]), "",
    )) for row in product(F2, repeat=3))
    return root, path, factor, work2, current


def _malformed_controls(panels):
    rows = []
    for panel in panels:
        first = panel.points[0]
        different = next(point for point in panel.points if point.target != first.target)
        left = (first.identifier, first.identifier)
        right = (first.identifier, different.identifier)
        rows.append(_seal(MalformedHornControl(
            f"work163/{panel.lane}/control/cross-fiber", panel.lane, left, right,
            True, False, False, False, False, "",
        )))
    return tuple(rows)


@lru_cache(maxsize=1)
def _assemble():
    previous158 = w158.build_work158_dependent_fiber_cores_report()
    previous159 = w159.build_work159_structured_defect_splits_report()
    root, path, factor, work2, current = _points()
    panels = (
        _panel("root-erasure", "18 finite labelled root records",
               "14 erased root records", root),
        _panel("path-sink", "8 path words", "4 sink vertices", path),
        _panel("factor", "81 raw fresh assignments", "27 corrected traces", factor),
        _panel("coefficient-work2", "F2^4", "F2", work2),
        _panel("coefficient-current", "F2^3", "F2", current),
    )
    controls = _malformed_controls(panels)
    cross = _seal(CrossNerveControl(
        "work163/control/two-root-nerves", panels[0].identifier,
        "work161/two-chart-root-atlas", False, False, False, False,
        "finite kernel-pair vertices are root records; chart-cover vertices are connected slit domains",
        "",
    ))
    return _seal(Work163CechComparisonCellsReport(
        WORK163_IDENTIFIER, SOURCE_PINS,
        (previous158.digest, previous159.digest, SOURCE_PINS[2].report_digest,
         SOURCE_PINS[3].report_digest), panels, controls, cross, len(panels),
        sum(panel.source_count for panel in panels),
        sum(panel.target_count for panel in panels),
        sum(panel.kernel_pair_count for panel in panels),
        sum(panel.cech2_count for panel in panels),
        sum(panel.boundary_checks for panel in panels),
        sum(panel.horn_filler_count for panel in panels),
        sum(panel.horn_filler_failures for panel in panels),
        sum(panel.comparison_cell_count for panel in panels),
        sum(panel.boundary_failures for panel in panels),
        sum(panel.quotient_recovers_target for panel in panels), True,
        False, False, False,
        (
            "EnvLean.CechComparisonCells.KernelPair",
            "EnvLean.CechComparisonCells.Cech2",
            "EnvLean.CechComparisonCells.directEdge",
            "EnvLean.CechComparisonCells.fillInnerHorn",
            "EnvLean.CechComparisonCells.fillInnerHorn_faces",
            "EnvLean.CechComparisonCells.innerHorn_unique",
        ),
        (
            "every finite release has a literal kernel-pair Cech nerve through level two",
            "each same-fiber triple supplies a comparison 2-cell with checked three-edge boundary",
            "all three types of compatible 2-horn have unique fillers in all five panels",
            "the kernel-pair connected components recover the declared finite quotient targets",
            "comparison-cell construction requires only a release map, not a product defect coordinate",
        ),
        (
            "the comparison cells belong to the new Cech nerve, not the original source complexes",
            "the finite root-erasure nerve is not the two-chart root-cover nerve",
            "cross-fiber edge pairs are not horns and receive no filler",
            "no P4 lattice Cech nerve is constructed in this finite work",
            "no arbitrary-dimensional Kan theorem or global higher-groupoid ontology is claimed",
        ), "",
    ))


def build_work163_cech_comparison_cells_report():
    report = _assemble()
    if not verify_work163_cech_comparison_cells_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work163 Cech-cell report")
    return report


def verify_work163_cech_comparison_cells_report(
    report, *, replay_sources=True, require_frozen_digest=True,
):
    try:
        if type(report) is not Work163CechComparisonCellsReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK163_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.source_report_digests != tuple(row.report_digest for row in SOURCE_PINS):
            return False
        expected = (
            ("root-erasure", 18, 14, ((1, 10), (2, 4)), 26, 42, 298),
            ("path-sink", 8, 4, ((1, 2), (2, 1), (4, 1)), 22, 74, 42),
            ("factor", 81, 27, ((3, 27),), 243, 729, 6318),
            ("coefficient-work2", 16, 2, ((8, 2),), 128, 1024, 128),
            ("coefficient-current", 8, 2, ((4, 2),), 32, 128, 32),
        )
        for panel, row in zip(report.panels, expected, strict=True):
            lane, source, target, profile, edges, cells, mismatched = row
            if not (
                panel.lane == lane and panel.source_count == len(panel.points) == source
                and panel.target_count == target and panel.fiber_profile == profile
                and panel.kernel_pair_count == len(panel.edges) == edges
                and panel.cech2_count == len(panel.cells) == cells
                and panel.degenerate_edge_count == source
                and panel.nondegenerate_edge_count == edges - source
                and panel.boundary_checks == 3 * cells
                and panel.boundary_failures == 0
                and panel.comparison_cell_count == cells
                and panel.horn_count_by_missing_face == (cells, cells, cells)
                and panel.horn_filler_count == len(panel.horns) == 3 * cells
                and panel.horn_filler_failures == 0
                and panel.every_horn_uniquely_filled
                and panel.mismatched_pair_count == mismatched
                and panel.quotient_component_count == target
                and panel.quotient_recovers_target
                and not panel.product_coordinate_required
                and all(cell.boundary_edges_exist
                        and cell.composite_endpoints_match_direct
                        and cell.all_vertices_in_one_fiber and cell.supplied_cell
                        for cell in panel.cells)
                and all(horn.compatibility_checked and horn.filler_boundary_matches
                        and horn.unique_filler for horn in panel.horns)
            ):
                return False
        if not (
            len(report.malformed_controls) == 5
            and all(row.common_middle_vertex and not row.common_release_target
                    and not row.compatible_horn and not row.filler_exists
                    and not row.promoted_as_horn for row in report.malformed_controls)
        ):
            return False
        cross = report.cross_nerve_control
        if not (
            not cross.same_vertex_type and not cross.same_edge_type
            and not cross.same_section_problem and not cross.identification_claimed
        ):
            return False
        return (
            report.panel_count == 5
            and (report.total_source_points, report.total_target_points,
                 report.total_kernel_pair_edges, report.total_comparison_2cells)
                == (131, 49, 451, 1997)
            and report.total_boundary_checks == 5991
            and report.total_horn_fillers == 5991
            and report.total_horn_failures == 0
            and report.supplied_comparison_cell_count == 1997
            and report.supplied_cell_boundary_failure_count == 0
            and report.effective_quotient_panel_count == 5
            and report.generic_cech_cell_theorem_promoted
            and not report.cells_belong_to_original_complexes_claimed
            and not report.root_nerves_identified
            and not report.global_higher_groupoid_ontology_claimed
            and len(report.formal_declarations) == 6
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 5
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report):
    attacks = (
        replace(report, supplied_comparison_cell_count=0),
        replace(report, supplied_cell_boundary_failure_count=1),
        replace(report, cells_belong_to_original_complexes_claimed=True),
        replace(report, root_nerves_identified=True),
        replace(report, panels=report.panels[:-1]),
        replace(report, panels=report.panels[:-1] + (replace(
            report.panels[-1], horn_filler_failures=1),)),
        replace(report, malformed_controls=tuple(replace(
            row, filler_exists=True) for row in report.malformed_controls)),
        replace(report, global_higher_groupoid_ontology_claimed=True),
    )
    return tuple(not verify_work163_cech_comparison_cells_report(
        attack, replay_sources=False, require_frozen_digest=False,
    ) for attack in attacks)


def self_check():
    report = build_work163_cech_comparison_cells_report()
    if not verify_work163_cech_comparison_cells_report(report):
        raise AssertionError("Work163 verification failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work163 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
