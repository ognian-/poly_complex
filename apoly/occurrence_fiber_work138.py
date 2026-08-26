"""Work 138: exact low-arity occurrence-fold geometry and contextual limits."""

from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
import hashlib
from pathlib import Path
from typing import Callable

from . import integral_chain as ic
from . import occurrence_context_work132 as w132
from . import occurrence_context_work44 as w44
from . import occurrence_fiber as occ
from . import occurrence_partition_adapter as opa
from . import operation_fold as of
from . import partition_forest as pf


__all__ = [
    "WORK138_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "UsePort",
    "NeutralOccurrenceFamily", "PmCensus", "P4TorsionFixture",
    "NegativeControls", "CoreBoundary", "Work138OccurrenceFiberReport",
    "build_work138_occurrence_fiber_report",
    "verify_work138_occurrence_fiber_report", "self_check",
]


WORK138_IDENTIFIER = "Coh_poly/work138-occurrence-partition-fiber/v1"
EXPECTED_REPORT_DIGEST = "c439ba43876ebaadf276082b6ee63f6c2c8b2e7002b2c989a29379656089d1fd"
SOURCE_PINS = (
    ("operation-fold-geometry.md", "853e990cbd8685a21404d376c7b43e321ddf163c2eba79703206294c7506dd34"),
    ("apoly/operation_fold.py", "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"),
    ("hdag-fold-tex/paper3_preview.tex", "39d05dd57cf1c16c6872b910fd3eaa8fa42fda6bb30697ca145bb22e5e7293bc"),
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


@dataclass(frozen=True, slots=True)
class UsePort:
    index: int
    coordinate: str
    sort: str
    digest: str


@dataclass(frozen=True, slots=True)
class NeutralOccurrenceFamily:
    identifier: str
    arity: int
    ports: tuple[UsePort, ...]
    coordinate_count: int
    use_multiplicity: int
    reachable_state_count: int
    expected_bell_count: int
    parentage_retained: bool
    context_retained: bool
    fanout_preserves_use_ports: bool
    typed_obligation_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PmCensus:
    m: int
    states: int
    candidate_families: int
    admitted_cells: int
    chain_ranks: tuple[int, ...]
    boundary_nonzeros: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    boundary_smith: tuple[tuple[int, ...], ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    operational_digest: str
    reference_digest: str
    adapter_digest: str
    independent_builders_match: bool
    digest: str


@dataclass(frozen=True, slots=True)
class P4TorsionFixture:
    cycle_entries: tuple[tuple[int, int], ...]
    filler_entries: tuple[tuple[int, int], ...]
    cycle_labels: tuple[tuple[str, int], ...]
    cycle_closed: bool
    double_is_boundary: bool
    d3_injective: bool
    filler_not_even: bool
    cycle_not_boundary: bool
    exact_order_two: bool
    p3_cycle_closed: bool
    p3_cycle_generates_h2: bool
    singleton_inserted_p3_generator: bool
    mod_two_path_tree_count: int
    mod_two_star_tree_count: int
    occurrence_transport_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class NegativeControls:
    triangle_subset_count: int
    triangle_distinct_outcomes: int
    triangle_is_cell: bool
    duplicate_subset_count: int
    duplicate_distinct_outcomes: int
    duplicate_is_cell: bool
    missing_square_vertices: int
    missing_square_edges: int
    missing_square_boundary_closed: bool
    missing_square_h1_free_rank: int
    missing_square_same_boundary_filler_count: int
    missing_square_native_filler_present: bool
    naive_orientation_d2_nonzeros_m3: int
    naive_orientation_d2_nonzeros_m4: int
    unlabelled_p4_state_count: int
    labelled_p4_state_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class CoreBoundary:
    first_missing_arity: int
    core_represents_one_static_quotient: bool
    required_state_count: int
    required_positive_cell_count: int
    core_pending_axes_present: bool
    merge_decision_reused_as_pending_axis: bool
    disposition: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work138OccurrenceFiberReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    neutral_copy4: NeutralOccurrenceFamily
    censuses: tuple[PmCensus, ...]
    torsion: P4TorsionFixture
    controls: NegativeControls
    core_boundary: CoreBoundary
    work132_context: w132.Work132OccurrenceContextReport
    work44_context: w44.Work44OccurrenceContext
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _hash_path(path: str) -> str:
    if path.startswith("hdag-fold-tex/"):
        resolved = Path.home() / "matsen" / path
    else:
        resolved = Path(path)
    if not resolved.is_absolute():
        resolved = Path(__file__).resolve().parents[1] / resolved
    return hashlib.sha256(resolved.read_bytes()).hexdigest()


def _neutral_copy4() -> NeutralOccurrenceFamily:
    ports = tuple(of._seal(UsePort(index, "x", "safe-real-scalar", ""))
                  for index in range(4))
    source = occ.occurrence_fold_complex(4)
    return of._seal(NeutralOccurrenceFamily(
        "neutral-occurrence-family/copy4(x)", 4, ports, 1, 4,
        source.reachable_state_count, 15, False, False, True,
        len(ports) == len({port.index for port in ports})
            and len({(port.coordinate, port.sort) for port in ports}) == 1,
        "",
    ))


def _boundary_smith(boundary: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    from sage.all import ZZ, matrix

    if not boundary:
        return ()
    diagonal, _left, _right = matrix(ZZ, boundary).smith_form()
    return tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.nrows(), diagonal.ncols()))
        if diagonal[index, index]
    )


def _census(m: int) -> PmCensus:
    operational = occ.occurrence_fold_complex(m)
    reference = pf.partition_forest_complex(m)
    adapter = opa.occurrence_partition_adapter(m)
    certificate = operational.chain_certificate
    return of._seal(PmCensus(
        m, operational.reachable_state_count, operational.candidate_family_count,
        operational.admitted_cell_count, operational.chain_ranks,
        tuple(sum(value != 0 for row in boundary for value in row)
              for boundary in operational.boundaries),
        certificate.boundary_ranks,
        tuple(_boundary_smith(boundary) for boundary in operational.boundaries),
        tuple((row.free_rank, row.torsion) for row in certificate.homology),
        operational.digest, reference.digest, adapter.digest,
        adapter.chain_intertwining_checked
            and adapter.symmetric_equivariance_checked
            and adapter.singleton_naturality_checked
            and adapter.boolean_forest.equivalence_checked,
        "",
    ))


def _matvec(matrix: tuple[tuple[int, ...], ...], vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(row[column] * vector[column] for column in range(len(vector)))
                 for row in matrix)


def _transpose_matvec(
    matrix: tuple[tuple[int, ...], ...], vector: tuple[int, ...],
) -> tuple[int, ...]:
    return tuple(sum(matrix[row][column] * vector[row] for row in range(len(matrix)))
                 for column in range(len(matrix[0]) if matrix else 0))


def _torsion_fixture() -> P4TorsionFixture:
    reference = pf.partition_forest_complex(4)
    operational = occ.occurrence_fold_complex(4)
    adapter = opa.occurrence_partition_adapter(4)
    z = tuple(1 if index == 12 else -1 if index == 13 else 1 if index == 14 else 0
              for index in range(reference.chain_ranks[2]))
    y_values = (2, -1, -1, 1, 1, 0, 1, -1, -1, -1, -1, 0, -1, -1, 1, 0)
    y = tuple(y_values[index] if index < len(y_values) else 0
              for index in range(reference.chain_ranks[3]))
    dz = _matvec(reference.boundaries[1], z)
    dy = _matvec(reference.boundaries[2], y)
    occurrence_z = _transpose_matvec(adapter.degrees[2].forward, z)
    occurrence_y = _transpose_matvec(adapter.degrees[3].forward, y)
    transported = (
        _matvec(adapter.degrees[2].forward, occurrence_z) == z
        and _matvec(adapter.degrees[3].forward, occurrence_y) == y
        and all(value == 0 for value in _matvec(operational.boundaries[1], occurrence_z))
        and _matvec(operational.boundaries[2], occurrence_y)
            == tuple(2 * value for value in occurrence_z)
    )
    p3 = pf.partition_forest_complex(3)
    p3_generator = (1, -1, 1)
    p3_cycle_closed = all(value == 0 for value in _matvec(
        p3.boundaries[1], p3_generator,
    ))
    p3_kernel = p3.chain_certificate.homology[2]
    p3_generates = (
        p3_kernel.free_rank == 1 and p3_kernel.torsion == ()
        and len(p3_kernel.kernel_basis_rows) == 1
        and p3_kernel.kernel_basis_rows[0] in (
            p3_generator, tuple(-value for value in p3_generator),
        )
    )
    inserted_labels_and_signs = tuple(
        pf.relabel_cell(pf.singleton_insert_cell(cell), (1, 2, 3, 0))
        for cell in p3.cells[2]
    )
    inserted_indices = tuple(
        reference.cells[2].index(cell) for cell, _sign in inserted_labels_and_signs
    )
    inserted_coefficients = tuple(
        coefficient * sign
        for coefficient, (_cell, sign) in zip(
            p3_generator, inserted_labels_and_signs, strict=True,
        )
    )
    inserted = tuple(
        sum(coefficient for index, coefficient in zip(
            inserted_indices, inserted_coefficients, strict=True,
        )
            if index == position)
        for position in range(reference.chain_ranks[2])
    )
    d3_injective = reference.chain_certificate.boundary_ranks[2] == reference.chain_ranks[3]
    not_even = any(value % 2 for value in y)
    cycle_closed = all(value == 0 for value in dz)
    double_boundary = dy == tuple(2 * value for value in z)
    not_boundary = cycle_closed and double_boundary and d3_injective and not_even
    return of._seal(P4TorsionFixture(
        tuple((index, value) for index, value in enumerate(z) if value),
        tuple((index, value) for index, value in enumerate(y) if value),
        (("12^13", 1), ("12^23", -1), ("13^23", 1)),
        bool(cycle_closed), bool(double_boundary), bool(d3_injective), bool(not_even),
        bool(not_boundary), bool(not_boundary and any(z)),
        bool(p3_cycle_closed), bool(p3_generates),
        p3_cycle_closed and p3_generates and inserted == z,
        sum(value % 2 != 0 for value in y),
        len(y) - sum(value % 2 != 0 for value in y), bool(transported), "",
    ))


def _missing_square_control() -> tuple[int, int, bool, int, int]:
    complex_ = occ.occurrence_fold_complex(3)
    cell = next(
        row for row in complex_.cells[2]
        if row.state == (0, 1, 2) and row.proposals == ((0, 1), (0, 2))
    )
    edges = tuple(target for target, coefficient in occ.cell_boundary(cell) if coefficient)
    vertices = {
        (target.state, target.proposals)
        for edge in edges for target, coefficient in occ.cell_boundary(edge) if coefficient
    }
    vertex_rows = tuple(sorted(vertices))
    vertex_index = {vertex: index for index, vertex in enumerate(vertex_rows)}
    d1 = [[0] * len(edges) for _ in vertex_rows]
    for column, edge in enumerate(edges):
        for vertex, coefficient in occ.cell_boundary(edge):
            d1[vertex_index[(vertex.state, vertex.proposals)]][column] += coefficient
    boundary_certificate = ic.build_integral_chain_certificate(
        "work138/missing-square-boundary", (len(vertex_rows), len(edges)),
        (tuple(tuple(row) for row in d1),),
    )
    coefficients: dict[tuple[tuple[int, ...], tuple[tuple[int, int], ...]], int] = {}
    for edge, edge_coefficient in occ.cell_boundary(cell):
        for vertex, vertex_coefficient in occ.cell_boundary(edge):
            key = (vertex.state, vertex.proposals)
            coefficients[key] = coefficients.get(key, 0) + edge_coefficient * vertex_coefficient
    selected_boundary = {
        (edge.state, edge.proposals): coefficient
        for edge, coefficient in occ.cell_boundary(cell)
    }
    same_boundary_fillers = sum(
        {
            (edge.state, edge.proposals): coefficient
            for edge, coefficient in occ.cell_boundary(candidate)
        } == selected_boundary
        for candidate in complex_.cells[2]
    )
    return (
        len(vertices), len(edges), all(value == 0 for value in coefficients.values()),
        boundary_certificate.homology[1].free_rank, same_boundary_fillers,
    )


def _negative_controls() -> NegativeControls:
    triangle = occ.quotient_outcome_table(
        (0, 1, 2), ((0, 1), (0, 2), (1, 2)),
    )
    duplicate = occ.quotient_outcome_table((0, 1), ((0, 1), (0, 1)))
    (square_vertices, square_edges, square_closed, square_h1,
     square_fillers) = _missing_square_control()
    return of._seal(NegativeControls(
        len(triangle), len({row.state for row in triangle}),
        occ.boolean_independent((0, 1, 2), ((0, 1), (0, 2), (1, 2))),
        len(duplicate), len({row.state for row in duplicate}),
        occ.boolean_independent((0, 1), ((0, 1), (0, 1))),
        square_vertices, square_edges, square_closed, square_h1,
        square_fillers, square_fillers - 1 > 0,
        pf.naive_square_nonzero_entries(3), pf.naive_square_nonzero_entries(4),
        5, len(occ.reachable_states(4)), "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work138OccurrenceFiberReport:
    result = of._seal(Work138OccurrenceFiberReport(
        WORK138_IDENTIFIER, SOURCE_PINS, _neutral_copy4(),
        tuple(_census(m) for m in range(1, 5)), _torsion_fixture(),
        _negative_controls(), of._seal(CoreBoundary(
            2, True, 2, 1, False, False,
            "retain OperationFold for statewise quotients; add a distinct pending-axis complex layer",
            "",
        )), w132.build_work132_occurrence_context_report(),
        w44.build_work44_occurrence_context(),
        (
            "through m=4, Boolean occurrence-fold cells are naturally S_m-equivariantly integrally chain-isomorphic to partition forests",
            "Boolean execute/skip independence is equivalent to forest acyclicity in the exhaustive released range",
            "P4 carries the explicit singleton-stabilized order-two class z with d y = 2z",
            "orientation transport is necessary first at m=4 for the released census",
            "the two named Work44 identity towers have isomorphic underlying undecorated cellular complexes",
        ),
        (
            "the finite m<=4 comparison is not a proof for all arities",
            "partition forests forget type, port placement, context, and proof lineage",
            "Work132's four differently typed pairs are not one P4 coordinate",
            "the Work44 X_x carrier is not identified with copy4(x)",
            "the augmentation cospan intentionally kills positive-degree topology",
            "no Paper3 matrix artifact existed to compare byte-for-byte",
        ), "",
    ))
    return result


def build_work138_occurrence_fiber_report() -> Work138OccurrenceFiberReport:
    result = _assemble()
    if not verify_work138_occurrence_fiber_report(result, replay_sources=False):
        raise AssertionError("invalid Work138 occurrence-fiber report")
    return result


def verify_work138_occurrence_fiber_report(
    report: object, *, replay_sources: bool = False,
) -> bool:
    def check() -> bool:
        expected = _assemble()
        return (
            of._seal_valid(report, Work138OccurrenceFiberReport)
            and report == expected
            and report.identifier == WORK138_IDENTIFIER
            and (not replay_sources or all(_hash_path(path) == digest
                                           for path, digest in report.source_pins))
            and of._seal_valid(report.neutral_copy4, NeutralOccurrenceFamily)
            and report.neutral_copy4.typed_obligation_checked
            and report.neutral_copy4.reachable_state_count == 15
            and tuple(row.chain_ranks for row in report.censuses)
                == ((1,), (2, 1), (5, 6, 3), (15, 31, 33, 16))
            and tuple(row.boundary_ranks for row in report.censuses)
                == ((), (1,), (4, 2), (14, 17, 16))
            and tuple(row.boundary_nonzeros for row in report.censuses)
                == ((), (2,), (12, 12), (62, 132, 96))
            and tuple(row.boundary_smith for row in report.censuses)
                == ((), ((1,),), ((1, 1, 1, 1), (1, 1)),
                    ((1,) * 14, (1,) * 17, (1,) * 15 + (2,)))
            and all(row.independent_builders_match for row in report.censuses)
            and of._seal_valid(report.torsion, P4TorsionFixture)
            and report.torsion.exact_order_two
            and report.torsion.p3_cycle_closed
            and report.torsion.p3_cycle_generates_h2
            and report.torsion.singleton_inserted_p3_generator
            and report.torsion.mod_two_path_tree_count == 12
            and report.torsion.mod_two_star_tree_count == 4
            and report.torsion.occurrence_transport_checked
            and report.controls.triangle_distinct_outcomes == 5
            and report.controls.duplicate_distinct_outcomes == 2
            and report.controls.missing_square_h1_free_rank == 1
            and report.controls.missing_square_same_boundary_filler_count == 1
            and report.controls.naive_orientation_d2_nonzeros_m3 == 0
            and report.controls.naive_orientation_d2_nonzeros_m4 == 26
            and report.core_boundary.first_missing_arity == 2
            and w132.verify_work132_occurrence_context_report(report.work132_context)
            and w44.work44_occurrence_context_valid(report.work44_context)
            and (not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST)
        )
    return _fails_closed(check)


def self_check(*, replay_sources: bool = True) -> Work138OccurrenceFiberReport:
    report = build_work138_occurrence_fiber_report()
    if not verify_work138_occurrence_fiber_report(report, replay_sources=replay_sources):
        raise AssertionError("Work138 self-check failed")
    return report


def _attack_replace(report: Work138OccurrenceFiberReport, field: str, value: object) -> bool:
    try:
        mutated = of._seal(replace(report, **{field: value, "digest": ""}))
    except (TypeError, ValueError):
        return True
    return not verify_work138_occurrence_fiber_report(mutated)


def focused_attacks(report: Work138OccurrenceFiberReport) -> tuple[bool, ...]:
    return (
        _attack_replace(report, "identifier", "forged"),
        _attack_replace(report, "censuses", report.censuses[:-1]),
        _attack_replace(report, "torsion", replace(report.torsion, exact_order_two=False)),
        _attack_replace(report, "controls", replace(
            report.controls, naive_orientation_d2_nonzeros_m4=0)),
        _attack_replace(report, "work132_context", replace(
            report.work132_context, positive_contextual_p4_adapters=1)),
        _attack_replace(report, "retained_nonclaims", ()),
    )
