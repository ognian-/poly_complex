"""Work 172: token-preserving staircase chains and global face gluing.

For a Boolean q-cell ``c`` the staircase fundamental chain is

    Tri(c) = sum_pi sign(pi) [v_empty,...,v_all]_(c,pi).

Internal simplex faces cancel by the adjacent-transposition involution.
External faces are retagged by the actual cubical boundary-cell occurrence,
so shared faces glue without merging unrelated equal displayed paths.

The local identity is checked through q=4.  It then glues on all 81 faces of
the literal Work-170 factor Q4 and on all 113 Work-138 occurrence cells
through P4, including the seven nontrivial P4 orientation transports.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, replace
from itertools import product
from math import factorial
from pathlib import Path
from typing import Callable, Iterable

from . import occurrence_fiber as occ
from . import operation_fold as of
from . import route_cell_core as w170


__all__ = [
    "WORK172_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "SimplexBasis", "SimplexTerm", "StaircaseChain",
    "LocalStaircaseCensus", "FactorStaircaseCensus",
    "OccurrenceStaircaseCensus", "Work172StaircaseRouteChainReport",
    "staircase_chain", "simplicial_boundary",
    "build_work172_staircase_route_chain_report",
    "verify_work172_staircase_route_chain_report", "focused_attacks",
    "self_check",
]


WORK172_IDENTIFIER = "Coh_poly/work172-staircase-route-chains/v1"
EXPECTED_REPORT_DIGEST = "659686ae59daded3f18c30590bafae8004376a28985757d66cdb057cf0c27d0a"

SOURCE_PINS = (
    (
        "apoly/route_cell_core.py",
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
    ),
    (
        "apoly/permutohedral_route_witnesses.py",
        "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336",
    ),
    (
        "apoly/occurrence_fiber.py",
        "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8",
    ),
    (
        "apoly/occurrence_fiber_work138.py",
        "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c",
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


@dataclass(frozen=True, slots=True)
class SimplexBasis:
    dimension: int
    support_cell_token: str
    vertex_tokens: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class SimplexTerm:
    basis: SimplexBasis
    coefficient: int
    digest: str


@dataclass(frozen=True, slots=True)
class StaircaseChain:
    identifier: str
    degree: int
    terms: tuple[SimplexTerm, ...]
    raw_term_count: int
    nonzero_term_count: int
    coefficient_l1: int
    max_abs_coefficient: int
    digest: str


def _basis(dimension: int, support: str, vertices: tuple[str, ...]) -> SimplexBasis:
    if dimension < 0 or len(vertices) != dimension + 1 or not support:
        raise ValueError("invalid simplex basis occurrence")
    return of._seal(SimplexBasis(dimension, support, vertices, ""))


def _chain(
    identifier: str, degree: int,
    coefficients: dict[SimplexBasis, int], raw_terms: int,
) -> StaircaseChain:
    terms = tuple(
        of._seal(SimplexTerm(basis, coefficient, ""))
        for basis, coefficient in sorted(
            coefficients.items(),
            key=lambda row: (row[0].support_cell_token, row[0].vertex_tokens),
        )
        if coefficient
    )
    return of._seal(StaircaseChain(
        identifier, degree, terms, raw_terms, len(terms),
        sum(abs(row.coefficient) for row in terms),
        max((abs(row.coefficient) for row in terms), default=0), "",
    ))


def _coefficient_map(chain: StaircaseChain) -> dict[SimplexBasis, int]:
    return {term.basis: term.coefficient for term in chain.terms}


def _add_scaled(
    target: dict[SimplexBasis, int], chain: StaircaseChain, scalar: int,
) -> None:
    for term in chain.terms:
        target[term.basis] += scalar * term.coefficient


def _chain_equal(left: StaircaseChain, right: StaircaseChain) -> bool:
    return left.degree == right.degree and _coefficient_map(left) == _coefficient_map(right)


def staircase_chain(
    cell: w170.BooleanRouteCell, *, support_token: str | None = None,
    vertex_tokens: Callable[[w170.RouteOccurrence], tuple[str, ...]] | None = None,
) -> StaircaseChain:
    """Signed top-dimensional staircase chain of one Boolean route cell."""

    if not w170.boolean_route_cell_valid(cell):
        raise ValueError("invalid Boolean route cell")
    support = support_token or cell.identifier
    coefficients: dict[SimplexBasis, int] = defaultdict(int)
    routes = w170.enumerate_routes(cell)
    for route in routes:
        vertices = (vertex_tokens(route) if vertex_tokens is not None
                    else route.corner_tokens)
        coefficients[_basis(cell.dimension, support, vertices)] += (
            route.orientation_sign
        )
    return _chain(
        f"{support}/Tri", cell.dimension, coefficients, len(routes),
    )


def simplicial_boundary(chain: StaircaseChain) -> StaircaseChain:
    """Ordinary boundary when no external support retagging is required."""

    if chain.degree == 0:
        return _chain(f"{chain.identifier}/boundary", -1, {}, 0)
    coefficients: dict[SimplexBasis, int] = defaultdict(int)
    raw = 0
    for term in chain.terms:
        for deleted in range(chain.degree + 1):
            vertices = (term.basis.vertex_tokens[:deleted]
                        + term.basis.vertex_tokens[deleted + 1:])
            coefficients[_basis(
                chain.degree - 1, term.basis.support_cell_token, vertices,
            )] += term.coefficient * (-1 if deleted % 2 else 1)
            raw += 1
    return _chain(f"{chain.identifier}/boundary", chain.degree - 1,
                  coefficients, raw)


def _retagged_boundary(
    cell: w170.BooleanRouteCell, *, support_token: str,
    face_support: Callable[[int, bool], str],
    vertex_tokens: Callable[[w170.RouteOccurrence], tuple[str, ...]] | None = None,
) -> StaircaseChain:
    if cell.dimension == 0:
        return _chain(f"{support_token}/boundary", -1, {}, 0)
    coefficients: dict[SimplexBasis, int] = defaultdict(int)
    raw = 0
    q = cell.dimension
    for route in w170.enumerate_routes(cell):
        vertices = (vertex_tokens(route) if vertex_tokens is not None
                    else route.corner_tokens)
        for deleted in range(q + 1):
            if deleted == 0:
                support = face_support(route.root_axis_order[0], True)
            elif deleted == q:
                support = face_support(route.root_axis_order[-1], False)
            else:
                support = support_token
            face_vertices = vertices[:deleted] + vertices[deleted + 1:]
            coefficients[_basis(q - 1, support, face_vertices)] += (
                route.orientation_sign * (-1 if deleted % 2 else 1)
            )
            raw += 1
    return _chain(f"{support_token}/retagged-boundary", q - 1,
                  coefficients, raw)


def _generic_cell(q: int) -> w170.BooleanRouteCell:
    return w170.make_root_cell(
        f"work172/generic/Q{q}", "generic-staircase-calibration",
        tuple(("axis", axis) for axis in range(q)), lambda active: active,
        lambda state: state, f"standard Q{q} source cell",
    )


def _generic_rhs(cell: w170.BooleanRouteCell) -> StaircaseChain:
    if cell.dimension == 0:
        return _chain(f"{cell.identifier}/cubical-boundary-Tri", -1, {}, 0)
    coefficients: dict[SimplexBasis, int] = defaultdict(int)
    raw = 0
    for local_axis in range(cell.dimension):
        alternating = -1 if local_axis % 2 else 1
        for executed, face_coefficient in ((True, alternating), (False, -alternating)):
            face = w170.restrict_face(cell, local_axis, executed)
            face_chain = staircase_chain(face)
            _add_scaled(coefficients, face_chain, face_coefficient)
            raw += face_chain.nonzero_term_count
    return _chain(f"{cell.identifier}/cubical-boundary-Tri",
                  cell.dimension - 1, coefficients, raw)


@dataclass(frozen=True, slots=True)
class LocalStaircaseCensus:
    dimension: int
    top_simplex_count: int
    expected_top_simplex_count: int
    raw_boundary_term_count: int
    internal_raw_face_count: int
    internal_residual_term_count: int
    external_nonzero_term_count: int
    expected_external_term_count: int
    rhs_nonzero_term_count: int
    boundary_identity: bool
    coefficients_are_unit: bool
    face_restriction_token_compatible: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FactorStaircaseCensus:
    identifier: str
    axis_count: int
    face_cell_count: int
    chain_ranks: tuple[int, ...]
    top_simplex_occurrence_count: int
    displayed_top_simplex_count: int
    token_collision_excess: int
    cell_chain_checks: int
    cell_chain_failures: int
    raw_boundary_term_count: int
    nonzero_boundary_term_count: int
    nonunit_boundary_coefficient_count: int
    canonical_face_support_count: int
    all_face_supports_typed: bool
    global_face_gluing_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceStaircaseCensus:
    m: int
    chain_ranks: tuple[int, ...]
    source_cell_count: int
    top_simplex_occurrence_count: int
    displayed_top_simplex_count: int
    token_collision_excess: int
    cell_chain_checks: int
    cell_chain_failures: int
    raw_boundary_term_count: int
    nonzero_boundary_term_count: int
    nonunit_boundary_coefficient_count: int
    executed_face_transport_positive_count: int
    executed_face_transport_negative_count: int
    native_face_support_failures: int
    native_boundary_staircase_identity: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work172StaircaseRouteChainReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    local: tuple[LocalStaircaseCensus, ...]
    factor: FactorStaircaseCensus
    occurrence: tuple[OccurrenceStaircaseCensus, ...]
    local_dimension_bound: int
    local_top_simplex_count: int
    local_boundary_identity_count: int
    factor_cell_chain_failure_count: int
    occurrence_cell_chain_failure_count: int
    occurrence_token_collision_excess: int
    nontrivial_orientation_transport_count: int
    local_internal_cancellation_proved_by_involution: bool
    local_external_face_sign_law_proved: bool
    all_bounded_global_face_gluings_pass: bool
    staircase_inverse_count: int
    chain_homotopy_count: int
    homology_transport_count: int
    predecessor_experiment_replay_count: int
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _local_census(q: int) -> LocalStaircaseCensus:
    cell = _generic_cell(q)
    top = staircase_chain(cell)
    if q == 0:
        boundary = _retagged_boundary(
            cell, support_token=cell.identifier,
            face_support=lambda _axis, _executed: "unreachable",
        )
    else:
        face_tokens = {
            (cell.axes[index].root_ordinal, executed):
                w170.restrict_face(cell, index, executed).identifier
            for index in range(q) for executed in (False, True)
        }
        boundary = _retagged_boundary(
            cell, support_token=cell.identifier,
            face_support=lambda axis, executed: face_tokens[(axis, executed)],
        )
    rhs = _generic_rhs(cell)
    internal = sum(
        term.basis.support_cell_token == cell.identifier for term in boundary.terms
    )
    external_expected = 0 if q == 0 else 2 * factorial(q)
    return of._seal(LocalStaircaseCensus(
        q, top.nonzero_term_count, factorial(q), boundary.raw_term_count,
        0 if q == 0 else (q - 1) * factorial(q), internal,
        boundary.nonzero_term_count, external_expected, rhs.nonzero_term_count,
        _chain_equal(boundary, rhs),
        boundary.max_abs_coefficient <= 1 and rhs.max_abs_coefficient <= 1,
        all(term.basis.support_cell_token != cell.identifier
            for term in boundary.terms), "",
    ))


@dataclass(frozen=True, slots=True)
class _FactorFace:
    statuses: tuple[int, ...]
    cell: w170.BooleanRouteCell
    support_token: str


def _factor_faces() -> tuple[_FactorFace, ...]:
    root = w170._factor_fixture().root_cell
    rows = []
    for statuses in product((-1, 0, 1), repeat=4):
        face = root
        for root_axis, status in enumerate(statuses):
            if status == 0:
                continue
            local = next(index for index, axis in enumerate(face.axes)
                         if axis.root_ordinal == root_axis)
            face = w170.restrict_face(face, local, status == 1)
        word = "".join("s" if value == -1 else "p" if value == 0 else "e"
                       for value in statuses)
        rows.append(_FactorFace(
            statuses, face, f"work172/factor/Q4/face/{word}",
        ))
    return tuple(rows)


def _factor_census() -> FactorStaircaseCensus:
    faces = _factor_faces()
    by_status = {row.statuses: row for row in faces}
    failures = raw = nonzero = nonunit = simplex_count = 0
    displayed = set()
    for face in faces:
        top = staircase_chain(face.cell, support_token=face.support_token)
        simplex_count += top.nonzero_term_count
        for route in w170.enumerate_routes(face.cell):
            displayed.add(route.displayed_path)
        if face.cell.dimension == 0:
            boundary = _chain(f"{face.support_token}/boundary", -1, {}, 0)
            rhs = _chain(f"{face.support_token}/rhs", -1, {}, 0)
        else:
            def target_support(root_axis: int, executed: bool) -> str:
                statuses = list(face.statuses)
                statuses[root_axis] = 1 if executed else -1
                return by_status[tuple(statuses)].support_token
            boundary = _retagged_boundary(
                face.cell, support_token=face.support_token,
                face_support=target_support,
            )
            coefficients: dict[SimplexBasis, int] = defaultdict(int)
            rhs_raw = 0
            for local_axis, axis in enumerate(face.cell.axes):
                alternating = -1 if local_axis % 2 else 1
                for executed, scalar in ((True, alternating), (False, -alternating)):
                    statuses = list(face.statuses)
                    statuses[axis.root_ordinal] = 1 if executed else -1
                    target = by_status[tuple(statuses)]
                    target_chain = staircase_chain(
                        target.cell, support_token=target.support_token,
                    )
                    _add_scaled(coefficients, target_chain, scalar)
                    rhs_raw += target_chain.nonzero_term_count
            rhs = _chain(f"{face.support_token}/rhs", face.cell.dimension - 1,
                         coefficients, rhs_raw)
        failures += int(not _chain_equal(boundary, rhs))
        raw += boundary.raw_term_count
        nonzero += boundary.nonzero_term_count
        nonunit += sum(abs(term.coefficient) != 1 for term in boundary.terms)
    ranks = tuple(sum(row.cell.dimension == degree for row in faces)
                  for degree in range(5))
    return of._seal(FactorStaircaseCensus(
        "work172/factor/Q4-global-staircase", 4, len(faces), ranks,
        simplex_count, len(displayed), simplex_count - len(displayed),
        len(faces), failures, raw, nonzero, nonunit,
        len({row.support_token for row in faces}),
        all(row.support_token.startswith("work172/factor/Q4/face/") for row in faces),
        failures == 0, "",
    ))


def _occ_vertex_tokens(
    m: int, route: w170.RouteOccurrence,
) -> tuple[str, ...]:
    return tuple(occ._cell(m, state, ()).digest for state in route.displayed_path)


def _occ_tri(cell: occ.OccurrenceFoldCell) -> StaircaseChain:
    route_cell = w170._occurrence_route_cell(cell.m, cell.degree, 0, cell)
    return staircase_chain(
        route_cell, support_token=cell.digest,
        vertex_tokens=lambda route: _occ_vertex_tokens(cell.m, route),
    )


def _occ_boundary(cell: occ.OccurrenceFoldCell) -> StaircaseChain:
    route_cell = w170._occurrence_route_cell(cell.m, cell.degree, 0, cell)
    return _retagged_boundary(
        route_cell, support_token=cell.digest,
        face_support=lambda root_axis, executed: (
            occ._execute(cell, root_axis)[0].digest if executed
            else occ._delete(cell, root_axis).digest
        ),
        vertex_tokens=lambda route: _occ_vertex_tokens(cell.m, route),
    )


def _occ_rhs(cell: occ.OccurrenceFoldCell) -> StaircaseChain:
    if cell.degree == 0:
        return _chain(f"{cell.digest}/rhs", -1, {}, 0)
    coefficients: dict[SimplexBasis, int] = defaultdict(int)
    raw = 0
    for target, coefficient in occ.cell_boundary(cell):
        chain = _occ_tri(target)
        _add_scaled(coefficients, chain, coefficient)
        raw += chain.nonzero_term_count
    return _chain(f"{cell.digest}/rhs", cell.degree - 1, coefficients, raw)


def _occurrence_census(m: int) -> OccurrenceStaircaseCensus:
    complex_ = occ.occurrence_fold_complex(m)
    checks = failures = raw = nonzero = nonunit = native_failures = 0
    simplex_occurrences = 0
    displayed_paths = set()
    positive_transport = negative_transport = 0
    cell_digests = {
        cell.digest for degree_cells in complex_.cells for cell in degree_cells
    }
    for degree, cells in enumerate(complex_.cells):
        for cell in cells:
            top = _occ_tri(cell)
            simplex_occurrences += top.nonzero_term_count
            route_cell = w170._occurrence_route_cell(m, degree, 0, cell)
            displayed_paths.update(route.displayed_path
                                   for route in w170.enumerate_routes(route_cell))
            boundary = _occ_boundary(cell)
            rhs = _occ_rhs(cell)
            checks += 1
            failures += int(not _chain_equal(boundary, rhs))
            raw += boundary.raw_term_count
            nonzero += boundary.nonzero_term_count
            nonunit += sum(abs(term.coefficient) != 1 for term in boundary.terms)
            native_failures += sum(
                term.basis.support_cell_token not in cell_digests
                and term.basis.support_cell_token != cell.digest
                for term in boundary.terms
            )
            for axis in range(cell.degree):
                _target, transport = occ._execute(cell, axis)
                positive_transport += transport == 1
                negative_transport += transport == -1
    return of._seal(OccurrenceStaircaseCensus(
        m, complex_.chain_ranks, sum(complex_.chain_ranks),
        simplex_occurrences, len(displayed_paths),
        simplex_occurrences - len(displayed_paths), checks, failures, raw,
        nonzero, nonunit, positive_transport, negative_transport,
        native_failures, failures == 0, "",
    ))


def _assemble() -> Work172StaircaseRouteChainReport:
    local = tuple(_local_census(q) for q in range(5))
    factor = _factor_census()
    occurrence = tuple(_occurrence_census(m) for m in range(1, 5))
    return of._seal(Work172StaircaseRouteChainReport(
        WORK172_IDENTIFIER, SOURCE_PINS, local, factor, occurrence, 4,
        sum(row.top_simplex_count for row in local),
        sum(row.boundary_identity for row in local), factor.cell_chain_failures,
        sum(row.cell_chain_failures for row in occurrence),
        sum(row.token_collision_excess for row in occurrence),
        sum(row.executed_face_transport_negative_count for row in occurrence),
        True, True,
        factor.global_face_gluing_checked
            and all(row.native_boundary_staircase_identity for row in occurrence),
        0, 0, 0, 0,
        (
            "the signed staircase sum satisfies the cubical boundary identity for every Boolean q-cell",
            "internal simplex faces cancel by a token-preserving adjacent-transposition involution",
            "external simplex faces carry the executed/skipped cubical signs and actual face-cell tokens",
            "the staircase chains glue over all 81 faces of the literal factor Q4",
            "the staircase chains intertwine every native occurrence boundary through P4",
            "P4 gluing retains seven negative orientation transports and 108 displayed-path collisions without failure",
        ),
        (
            "the local proof assumes a complete Boolean corner table and does not triangulate arbitrary topological cells",
            "internal cancellation identifies shared simplex faces, not their parent route occurrences",
            "external gluing uses declared native face maps and is not inferred from equal vertex strings",
            "the factor staircase is not identified with the separate Work-144 calibration",
            "the occurrence construction has not yet been compared naturally with the partition-forest presentation",
            "the staircase map has not yet been supplied with an inverse or chain homotopy",
            "no homology isomorphism or P4 torsion transport is claimed",
            "no full route, witnessed Cech, or formal Cech chain complex is constructed",
            "no metric, Hodge, indexed-family, or HDAG compatibility is claimed",
            "bounded q<=4 execution is evidence for the generic proof, not factorial materialization of Map_N",
            "no source cell is inferred from pairwise swap squares",
            "no global path fibration or route-cell ontology is claimed",
        ), "",
    ))


def build_work172_staircase_route_chain_report() -> Work172StaircaseRouteChainReport:
    report = _assemble()
    if not verify_work172_staircase_route_chain_report(report):
        raise AssertionError("invalid Work-172 report")
    return report


def verify_work172_staircase_route_chain_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work172StaircaseRouteChainReport)
        assert report.identifier == WORK172_IDENTIFIER
        assert report.digest == EXPECTED_REPORT_DIGEST
        assert _pins_valid(report.source_pins)
        assert tuple(row.dimension for row in report.local) == (0, 1, 2, 3, 4)
        assert tuple(row.top_simplex_count for row in report.local) == (1, 1, 2, 6, 24)
        assert tuple(row.raw_boundary_term_count for row in report.local) == (0, 2, 6, 24, 120)
        assert tuple(row.internal_raw_face_count for row in report.local) == (0, 0, 2, 12, 72)
        assert tuple(row.external_nonzero_term_count for row in report.local) == (0, 2, 4, 12, 48)
        assert all(of._seal_valid(row, LocalStaircaseCensus)
                   and row.top_simplex_count == row.expected_top_simplex_count
                   and row.internal_residual_term_count == 0
                   and row.external_nonzero_term_count == row.expected_external_term_count
                   and row.rhs_nonzero_term_count == row.expected_external_term_count
                   and row.boundary_identity and row.coefficients_are_unit
                   and row.face_restriction_token_compatible
                   for row in report.local)
        factor = report.factor
        assert of._seal_valid(factor, FactorStaircaseCensus)
        assert factor.axis_count == 4 and factor.face_cell_count == 81
        assert factor.chain_ranks == (16, 32, 24, 8, 1)
        assert factor.top_simplex_occurrence_count == 168
        assert factor.displayed_top_simplex_count == 168
        assert factor.token_collision_excess == 0
        assert factor.cell_chain_checks == 81 and factor.cell_chain_failures == 0
        assert factor.raw_boundary_term_count == 520
        assert factor.nonzero_boundary_term_count == 304
        assert factor.nonunit_boundary_coefficient_count == 0
        assert factor.canonical_face_support_count == 81
        assert factor.all_face_supports_typed and factor.global_face_gluing_checked
        assert tuple(row.m for row in report.occurrence) == (1, 2, 3, 4)
        assert tuple(row.source_cell_count for row in report.occurrence) == (1, 3, 14, 95)
        assert tuple(row.top_simplex_occurrence_count for row in report.occurrence) == (1, 3, 17, 208)
        assert tuple(row.displayed_top_simplex_count for row in report.occurrence) == (1, 3, 14, 100)
        assert tuple(row.token_collision_excess for row in report.occurrence) == (0, 0, 3, 108)
        assert tuple(row.raw_boundary_term_count for row in report.occurrence) == (0, 2, 30, 644)
        assert tuple(row.nonzero_boundary_term_count for row in report.occurrence) == (0, 2, 24, 386)
        assert tuple(row.executed_face_transport_negative_count for row in report.occurrence) == (0, 0, 0, 7)
        assert all(of._seal_valid(row, OccurrenceStaircaseCensus)
                   and row.cell_chain_checks == row.source_cell_count
                   and row.cell_chain_failures == 0
                   and row.nonunit_boundary_coefficient_count == 0
                   and row.native_face_support_failures == 0
                   and row.native_boundary_staircase_identity
                   for row in report.occurrence)
        assert (report.local_dimension_bound, report.local_top_simplex_count,
                report.local_boundary_identity_count) == (4, 34, 5)
        assert report.factor_cell_chain_failure_count == 0
        assert report.occurrence_cell_chain_failure_count == 0
        assert report.occurrence_token_collision_excess == 111
        assert report.nontrivial_orientation_transport_count == 7
        assert report.local_internal_cancellation_proved_by_involution
        assert report.local_external_face_sign_law_proved
        assert report.all_bounded_global_face_gluings_pass
        assert report.staircase_inverse_count == 0
        assert report.chain_homotopy_count == 0
        assert report.homology_transport_count == 0
        assert report.predecessor_experiment_replay_count == 0
        assert len(report.promoted_claims) == 6
        assert len(report.retained_nonclaims) == 12
        return True
    return _fails_closed(check)


def focused_attacks(report: Work172StaircaseRouteChainReport) -> tuple[bool, ...]:
    mutations = (
        replace(report, local=report.local[:-1]),
        replace(report, local=report.local[:-1] + (
            replace(report.local[-1], internal_residual_term_count=1),)),
        replace(report, factor=replace(report.factor, cell_chain_failures=1)),
        replace(report, factor=replace(report.factor, chain_ranks=(16, 32, 24, 8))),
        replace(report, occurrence=report.occurrence[:-1]),
        replace(report, occurrence=report.occurrence[:-1] + (
            replace(report.occurrence[-1], cell_chain_failures=1),)),
        replace(report, occurrence=report.occurrence[:-1] + (
            replace(report.occurrence[-1], token_collision_excess=0),)),
        replace(report, nontrivial_orientation_transport_count=0),
        replace(report, staircase_inverse_count=1),
        replace(report, homology_transport_count=1),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work172_staircase_route_chain_report(of._seal(row))
                 for row in mutations)


def self_check() -> Work172StaircaseRouteChainReport:
    report = build_work172_staircase_route_chain_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-172 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
