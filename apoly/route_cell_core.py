"""Work 170: token-preserving Boolean cells and monotone routes.

The generic core is deliberately smaller than a path-space ontology.  A
``BooleanRouteCell`` retains one root cell token, occurrence-rich axes, and a
complete corner table.  A route occurrence is the order in which the pending
axis occurrences are crossed.  Equal displayed states never quotient the
root, corner, axis, face, or route tokens.

Two concrete sectors instantiate the core:

* four coordinatewise corrections of the Work-159 affine factor defect; and
* every admitted Work-138 occurrence-fold cell through arity four.

No permutohedral comparison cells or staircase chains are constructed here;
those are the next obligations.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
from typing import Callable, Iterable

from . import occurrence_fiber as occ
from . import operation_fold as of
from . import structured_defect_splits as w159


__all__ = [
    "WORK170_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "RouteAxis", "CornerOccurrence", "BooleanRouteCell", "RouteOccurrence",
    "GenericDimensionCensus", "FactorRouteFixture", "OccurrenceRouteCensus",
    "TokenRetentionControl", "Work170RouteCellCoreReport", "powerset",
    "permutation_sign", "make_root_cell", "restrict_face", "reorder_cell",
    "route_from_permutation", "route_to_permutation", "enumerate_routes",
    "boolean_route_cell_valid", "route_occurrence_valid",
    "build_work170_route_cell_core_report",
    "verify_work170_route_cell_core_report", "focused_attacks", "self_check",
]


WORK170_IDENTIFIER = "Coh_poly/work170-route-cell-core/v1"
EXPECTED_REPORT_DIGEST = "1f5ece8a4a8a52166e08890b00bcbd7891bd330a64a9fc128ff39e6ef9ed5d83"

SOURCE_PINS = (
    (
        "apoly/route_cell_charter.py",
        "618c7ae4d194bd21d0d7a6aa249d0d9278cd18571b4d52b6b18e4b82a2eee18f",
    ),
    (
        "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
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
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(
            (_root() / path).is_file()
            and __import__("hashlib").sha256((_root() / path).read_bytes()).hexdigest()
                == digest
            for path, digest in pins
        )
    )


def powerset(size: int) -> tuple[tuple[int, ...], ...]:
    """Canonical subsets of ``range(size)``, ordered by size then lexically."""

    if type(size) is not int or size < 0:
        raise ValueError("size must be a nonnegative integer")
    return tuple(
        subset
        for degree in range(size + 1)
        for subset in combinations(range(size), degree)
    )


def permutation_sign(permutation: tuple[int, ...]) -> int:
    if tuple(sorted(permutation)) != tuple(range(len(permutation))):
        raise ValueError("not a permutation")
    inversions = sum(
        permutation[left] > permutation[right]
        for left in range(len(permutation))
        for right in range(left + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


@dataclass(frozen=True, slots=True)
class RouteAxis:
    root_cell: str
    root_ordinal: int
    occurrence_token: str
    displayed_label: object
    digest: str


@dataclass(frozen=True, slots=True)
class CornerOccurrence:
    root_cell: str
    active_root_ordinals: tuple[int, ...]
    occurrence_token: str
    displayed_state: object
    released_value: object
    digest: str


@dataclass(frozen=True, slots=True)
class BooleanRouteCell:
    identifier: str
    root_cell: str
    sector: str
    root_dimension: int
    base_root_ordinals: tuple[int, ...]
    axes: tuple[RouteAxis, ...]
    corners: tuple[CornerOccurrence, ...]
    source_witness: str
    face_word: tuple[tuple[int, bool], ...]
    digest: str

    @property
    def dimension(self) -> int:
        return len(self.axes)


@dataclass(frozen=True, slots=True)
class RouteOccurrence:
    identifier: str
    source_cell: str
    root_cell: str
    local_permutation: tuple[int, ...]
    root_axis_order: tuple[int, ...]
    corner_tokens: tuple[str, ...]
    displayed_path: tuple[object, ...]
    endpoint_state: object
    endpoint_release: object
    orientation_sign: int
    digest: str


def _corner_map(cell: BooleanRouteCell) -> dict[tuple[int, ...], CornerOccurrence]:
    return {corner.active_root_ordinals: corner for corner in cell.corners}


def make_root_cell(
    identifier: str,
    sector: str,
    axis_labels: Iterable[object],
    state: Callable[[tuple[int, ...]], object],
    release: Callable[[object], object],
    source_witness: str,
) -> BooleanRouteCell:
    labels = tuple(axis_labels)
    if not identifier or not sector or not source_witness:
        raise ValueError("cell identifiers, sector, and witness must be nonempty")
    axes = tuple(
        of._seal(RouteAxis(
            identifier, ordinal, f"{identifier}/axis/{ordinal}", label, "",
        ))
        for ordinal, label in enumerate(labels)
    )
    corners = []
    for active in powerset(len(axes)):
        displayed = state(active)
        token_suffix = "empty" if not active else "-".join(map(str, active))
        corners.append(of._seal(CornerOccurrence(
            identifier, active, f"{identifier}/corner/{token_suffix}",
            displayed, release(displayed), "",
        )))
    result = of._seal(BooleanRouteCell(
        identifier, identifier, sector, len(axes), (), axes, tuple(corners),
        source_witness, (), "",
    ))
    if not boolean_route_cell_valid(result):
        raise AssertionError("invalid root Boolean route cell")
    return result


def restrict_face(
    cell: BooleanRouteCell, local_axis: int, executed: bool,
) -> BooleanRouteCell:
    if not boolean_route_cell_valid(cell):
        raise ValueError("invalid source cell")
    if type(local_axis) is not int or not 0 <= local_axis < cell.dimension:
        raise ValueError("face axis is out of range")
    if type(executed) is not bool:
        raise TypeError("face value must be Boolean")
    fixed = cell.axes[local_axis].root_ordinal
    axes = cell.axes[:local_axis] + cell.axes[local_axis + 1:]
    base = tuple(sorted(cell.base_root_ordinals + ((fixed,) if executed else ())))
    allowed = {
        tuple(sorted(base + tuple(axes[index].root_ordinal for index in subset)))
        for subset in powerset(len(axes))
    }
    corner_by_active = _corner_map(cell)
    corners = tuple(corner_by_active[key] for key in sorted(allowed, key=lambda x: (len(x), x)))
    bit = 1 if executed else 0
    result = of._seal(BooleanRouteCell(
        f"{cell.identifier}/face-{fixed}={bit}", cell.root_cell, cell.sector,
        cell.root_dimension, base, axes, corners, cell.source_witness,
        cell.face_word + ((fixed, executed),), "",
    ))
    if not boolean_route_cell_valid(result):
        raise AssertionError("invalid Boolean face")
    return result


def reorder_cell(
    cell: BooleanRouteCell, permutation: tuple[int, ...],
) -> BooleanRouteCell:
    if not boolean_route_cell_valid(cell):
        raise ValueError("invalid source cell")
    if tuple(sorted(permutation)) != tuple(range(cell.dimension)):
        raise ValueError("not an axis permutation")
    result = of._seal(BooleanRouteCell(
        f"{cell.identifier}/reorder-{'-'.join(map(str, permutation))}",
        cell.root_cell, cell.sector, cell.root_dimension,
        cell.base_root_ordinals, tuple(cell.axes[index] for index in permutation),
        cell.corners, cell.source_witness, cell.face_word, "",
    ))
    if not boolean_route_cell_valid(result):
        raise AssertionError("invalid reordered cell")
    return result


def route_from_permutation(
    cell: BooleanRouteCell, permutation: tuple[int, ...],
) -> RouteOccurrence:
    if not boolean_route_cell_valid(cell):
        raise ValueError("invalid route cell")
    if tuple(sorted(permutation)) != tuple(range(cell.dimension)):
        raise ValueError("not a local axis permutation")
    corner_by_active = _corner_map(cell)
    active = list(cell.base_root_ordinals)
    corners = [corner_by_active[tuple(sorted(active))]]
    root_axis_order = []
    for local_axis in permutation:
        root_axis = cell.axes[local_axis].root_ordinal
        root_axis_order.append(root_axis)
        active.append(root_axis)
        corners.append(corner_by_active[tuple(sorted(active))])
    suffix = "empty" if not root_axis_order else "-".join(map(str, root_axis_order))
    result = of._seal(RouteOccurrence(
        f"{cell.identifier}/route/{suffix}", cell.identifier, cell.root_cell,
        permutation, tuple(root_axis_order),
        tuple(corner.occurrence_token for corner in corners),
        tuple(corner.displayed_state for corner in corners),
        corners[-1].displayed_state, corners[-1].released_value,
        permutation_sign(permutation), "",
    ))
    if not route_occurrence_valid(cell, result):
        raise AssertionError("invalid monotone route occurrence")
    return result


def route_to_permutation(
    cell: BooleanRouteCell, route: RouteOccurrence,
) -> tuple[int, ...]:
    if not route_occurrence_valid(cell, route):
        raise ValueError("route is not carried by this cell")
    position = {axis.root_ordinal: local for local, axis in enumerate(cell.axes)}
    return tuple(position[root_axis] for root_axis in route.root_axis_order)


def enumerate_routes(cell: BooleanRouteCell) -> tuple[RouteOccurrence, ...]:
    if not boolean_route_cell_valid(cell):
        raise ValueError("invalid route cell")
    return tuple(
        route_from_permutation(cell, permutation)
        for permutation in permutations(range(cell.dimension))
    )


def boolean_route_cell_valid(cell: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(cell, BooleanRouteCell)
        assert cell.identifier and cell.root_cell and cell.sector and cell.source_witness
        assert type(cell.root_dimension) is int and cell.root_dimension >= 0
        assert type(cell.base_root_ordinals) is tuple
        assert tuple(sorted(set(cell.base_root_ordinals))) == cell.base_root_ordinals
        assert all(0 <= value < cell.root_dimension for value in cell.base_root_ordinals)
        assert type(cell.axes) is tuple and all(
            of._seal_valid(axis, RouteAxis) and axis.root_cell == cell.root_cell
            and 0 <= axis.root_ordinal < cell.root_dimension
            and axis.occurrence_token == f"{cell.root_cell}/axis/{axis.root_ordinal}"
            for axis in cell.axes
        )
        axis_ordinals = tuple(axis.root_ordinal for axis in cell.axes)
        assert len(set(axis_ordinals)) == len(axis_ordinals)
        assert not set(axis_ordinals).intersection(cell.base_root_ordinals)
        assert len(axis_ordinals) + len(cell.base_root_ordinals) <= cell.root_dimension
        expected_active = {
            tuple(sorted(cell.base_root_ordinals + tuple(
                cell.axes[index].root_ordinal for index in subset
            )))
            for subset in powerset(len(cell.axes))
        }
        assert type(cell.corners) is tuple and len(cell.corners) == 2 ** len(cell.axes)
        assert all(
            of._seal_valid(corner, CornerOccurrence)
            and corner.root_cell == cell.root_cell
            and corner.occurrence_token == (
                f"{cell.root_cell}/corner/"
                + ("empty" if not corner.active_root_ordinals else
                   "-".join(map(str, corner.active_root_ordinals)))
            )
            for corner in cell.corners
        )
        assert {corner.active_root_ordinals for corner in cell.corners} == expected_active
        assert len({corner.occurrence_token for corner in cell.corners}) == len(cell.corners)
        assert type(cell.face_word) is tuple
        assert all(
            type(axis) is int and type(value) is bool
            for axis, value in cell.face_word
        )
        return True
    return _fails_closed(check)


def route_occurrence_valid(cell: object, route: object) -> bool:
    def check() -> bool:
        assert boolean_route_cell_valid(cell)
        assert of._seal_valid(route, RouteOccurrence)
        assert route.source_cell == cell.identifier and route.root_cell == cell.root_cell
        assert tuple(sorted(route.local_permutation)) == tuple(range(cell.dimension))
        assert route.root_axis_order == tuple(
            cell.axes[index].root_ordinal for index in route.local_permutation
        )
        assert len(route.corner_tokens) == cell.dimension + 1
        assert len(route.displayed_path) == cell.dimension + 1
        assert route.orientation_sign == permutation_sign(route.local_permutation)
        expected = route_from_permutation_unchecked(cell, route.local_permutation)
        assert replace(route, digest="") == replace(expected, digest="")
        return True
    return _fails_closed(check)


def route_from_permutation_unchecked(
    cell: BooleanRouteCell, permutation: tuple[int, ...],
) -> RouteOccurrence:
    """Internal nonrecursive constructor used only by validation."""

    corner_by_active = _corner_map(cell)
    active = list(cell.base_root_ordinals)
    corners = [corner_by_active[tuple(sorted(active))]]
    order = []
    for local_axis in permutation:
        root_axis = cell.axes[local_axis].root_ordinal
        order.append(root_axis)
        active.append(root_axis)
        corners.append(corner_by_active[tuple(sorted(active))])
    suffix = "empty" if not order else "-".join(map(str, order))
    return of._seal(RouteOccurrence(
        f"{cell.identifier}/route/{suffix}", cell.identifier, cell.root_cell,
        permutation, tuple(order), tuple(row.occurrence_token for row in corners),
        tuple(row.displayed_state for row in corners), corners[-1].displayed_state,
        corners[-1].released_value, permutation_sign(permutation), "",
    ))


@dataclass(frozen=True, slots=True)
class GenericDimensionCensus:
    dimension: int
    corner_count: int
    expected_corner_count: int
    route_count: int
    expected_route_count: int
    route_section_checks: int
    route_section_failures: int
    endpoint_checks: int
    endpoint_failures: int
    face_count: int
    face_corner_checks: int
    face_corner_failures: int
    symmetry_route_checks: int
    symmetry_route_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class FactorRouteFixture:
    identifier: str
    dimension: int
    seed_defects: tuple[int, ...]
    corner_count: int
    distinct_state_count: int
    route_count: int
    distinct_route_token_count: int
    distinct_displayed_path_count: int
    endpoint_state_count: int
    endpoint_release_count: int
    correction_edge_checks: int
    correction_edge_failures: int
    release_preservation_checks: int
    release_preservation_failures: int
    zero_section_checks: int
    zero_section_failures: int
    face_corner_checks: int
    face_corner_failures: int
    route_section_checks: int
    route_section_failures: int
    symmetry_route_checks: int
    symmetry_route_failures: int
    actual_factor_carrier_constructed: bool
    work144_q4_reused_as_carrier: bool
    root_cell: BooleanRouteCell
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceRouteCensus:
    m: int
    chain_ranks: tuple[int, ...]
    admitted_cell_count: int
    route_cell_count: int
    corner_occurrence_count: int
    expected_corner_occurrence_count: int
    route_occurrence_count: int
    expected_route_occurrence_count: int
    route_section_checks: int
    route_section_failures: int
    endpoint_checks: int
    endpoint_failures: int
    native_face_corner_checks: int
    native_face_corner_failures: int
    symmetry_route_checks: int
    symmetry_route_failures: int
    root_token_count: int
    route_token_count: int
    boolean_source_cells_retained: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TokenRetentionControl:
    dimension: int
    corner_occurrence_count: int
    displayed_state_count: int
    route_occurrence_count: int
    route_token_count: int
    displayed_path_count: int
    equal_displayed_paths_retained_as_distinct_routes: bool
    equal_displayed_states_retained_as_distinct_corners: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work170RouteCellCoreReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    generic_censuses: tuple[GenericDimensionCensus, ...]
    factor: FactorRouteFixture
    occurrence: tuple[OccurrenceRouteCensus, ...]
    token_control: TokenRetentionControl
    generic_dimension_bound: int
    generic_corner_count: int
    generic_route_count: int
    factor_corner_count: int
    factor_route_count: int
    occurrence_cell_count: int
    occurrence_corner_occurrence_count: int
    occurrence_route_occurrence_count: int
    total_law_checks: int
    total_law_failures: int
    permutation_route_bijection_checked: bool
    endpoint_law_checked: bool
    face_restriction_law_checked: bool
    route_section_law_checked: bool
    axis_symmetry_law_checked: bool
    token_retention_law_checked: bool
    supplied_permutohedral_comparison_cell_count: int
    supplied_staircase_chain_count: int
    predecessor_experiment_replay_count: int
    formal_declarations: tuple[str, ...]
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _symmetry_checks(cell: BooleanRouteCell) -> tuple[int, int]:
    checks = failures = 0
    routes = enumerate_routes(cell)
    for reordering in permutations(range(cell.dimension)):
        reordered = reorder_cell(cell, reordering)
        position = {
            axis.root_ordinal: local for local, axis in enumerate(reordered.axes)
        }
        for route in routes:
            image = route_from_permutation(
                reordered, tuple(position[axis] for axis in route.root_axis_order),
            )
            checks += 1
            failures += int(not (
                image.root_axis_order == route.root_axis_order
                and image.corner_tokens == route.corner_tokens
                and image.displayed_path == route.displayed_path
                and image.endpoint_state == route.endpoint_state
                and image.endpoint_release == route.endpoint_release
            ))
    return checks, failures


def _generic_census(dimension: int) -> GenericDimensionCensus:
    cell = make_root_cell(
        f"work170/generic/Q{dimension}", "generic-boolean",
        tuple(("a", index) for index in range(dimension)),
        lambda active: active, lambda displayed: ("endpoint", displayed),
        f"standard Boolean {dimension}-cell",
    )
    routes = enumerate_routes(cell)
    section_failures = sum(
        route_to_permutation(cell, route) != route.local_permutation
        for route in routes
    )
    endpoint = tuple(range(dimension))
    endpoint_failures = sum(route.endpoint_state != endpoint for route in routes)
    face_checks = face_failures = 0
    for local_axis in range(dimension):
        fixed = cell.axes[local_axis].root_ordinal
        for executed in (False, True):
            face = restrict_face(cell, local_axis, executed)
            for corner in face.corners:
                face_checks += 1
                face_failures += int(
                    (fixed in corner.active_root_ordinals) != executed
                    or corner not in cell.corners
                )
    symmetry_checks, symmetry_failures = _symmetry_checks(cell)
    return of._seal(GenericDimensionCensus(
        dimension, len(cell.corners), 2 ** dimension, len(routes),
        factorial(dimension), len(routes), section_failures, len(routes),
        endpoint_failures, 2 * dimension, face_checks, face_failures,
        symmetry_checks, symmetry_failures, "",
    ))


def _factor_fixture() -> FactorRouteFixture:
    bases = (
        w159.NAMED_SUPPORT[1], w159.NAMED_SUPPORT[5],
        w159.NAMED_SUPPORT[11], w159.NAMED_SUPPORT[20],
    )
    defects = (1, 2, 1, 2)
    seed = tuple(w159.factor_inverse((base, defect))
                 for base, defect in zip(bases, defects, strict=True))

    def state(active: tuple[int, ...]):
        active_set = set(active)
        return tuple(
            w159.factor_inverse((w159.factor_forward(row)[0], 0))
            if index in active_set else row
            for index, row in enumerate(seed)
        )

    def release(assignment):
        return tuple(w159.factor_forward(row)[0] for row in assignment)

    cell = make_root_cell(
        "work170/factor/map4-normalize", "indexed-affine-factor-normalization",
        tuple(("factor-index", index) for index in range(4)), state, release,
        "one guarded Map_4 seed with four nonzero Work-159 defects",
    )
    corners = _corner_map(cell)
    edge_checks = edge_failures = release_checks = release_failures = 0
    for active in powerset(4):
        active_set = set(active)
        for axis in range(4):
            if axis in active_set:
                continue
            target_active = tuple(sorted(active + (axis,)))
            source_state = corners[active].displayed_state
            target_state = corners[target_active].displayed_state
            edge_checks += 1
            release_checks += 1
            changed = tuple(
                index for index, (left, right) in enumerate(zip(
                    source_state, target_state, strict=True,
                )) if left != right
            )
            edge_failures += int(not (
                changed == (axis,)
                and w159.factor_forward(source_state[axis])[1] != 0
                and w159.factor_forward(target_state[axis])[1] == 0
            ))
            release_failures += int(
                corners[active].released_value
                != corners[target_active].released_value
            )
    routes = enumerate_routes(cell)
    section_failures = sum(route_to_permutation(cell, route)
                           != route.local_permutation for route in routes)
    symmetry_checks, symmetry_failures = _symmetry_checks(cell)
    face_checks = face_failures = 0
    for axis in range(4):
        for executed in (False, True):
            face = restrict_face(cell, axis, executed)
            for corner in face.corners:
                face_checks += 1
                face_failures += int(corner not in cell.corners)
    full_state = corners[(0, 1, 2, 3)].displayed_state
    section_failures_zero = sum(
        w159.factor_forward(row) != (base, 0)
        for row, base in zip(full_state, bases, strict=True)
    )
    return of._seal(FactorRouteFixture(
        "work170/factor/actual-four-coordinate-carrier", 4, defects,
        len(cell.corners), len({corner.displayed_state for corner in cell.corners}),
        len(routes), len({route.identifier for route in routes}),
        len({route.displayed_path for route in routes}),
        len({route.endpoint_state for route in routes}),
        len({route.endpoint_release for route in routes}),
        edge_checks, edge_failures, release_checks, release_failures,
        len(bases), section_failures_zero, face_checks, face_failures,
        len(routes), section_failures, symmetry_checks, symmetry_failures,
        True, False, cell, "",
    ))


def _mapped_proposals_after_execution(
    cell: occ.OccurrenceFoldCell, fixed: int,
) -> tuple[occ.OccurrenceFoldCell, tuple[int, ...]]:
    state, mapping = occ._merge_with_map(cell.state, cell.proposals[fixed])
    inherited = tuple(
        tuple(sorted((mapping[left], mapping[right])))
        for index, (left, right) in enumerate(cell.proposals)
        if index != fixed
    )
    canonical = tuple(sorted(inherited))
    target = occ._cell(cell.m, state, canonical)
    return target, tuple(canonical.index(proposal) for proposal in inherited)


def _occurrence_route_cell(
    m: int, degree_index: int, cell_index: int,
    source: occ.OccurrenceFoldCell,
) -> BooleanRouteCell:
    table = {
        row.subset: row.state
        for row in occ.quotient_outcome_table(source.state, source.proposals)
    }
    identifier = f"work170/occurrence/P{m}/d{degree_index}/c{cell_index}"
    return make_root_cell(
        identifier, "occurrence-partition-forest",
        tuple(("proposal", index, proposal)
              for index, proposal in enumerate(source.proposals)),
        lambda active: table[active], lambda displayed: displayed,
        f"Work-138 occurrence cell {source.digest}",
    )


def _occurrence_census(m: int) -> OccurrenceRouteCensus:
    source = occ.occurrence_fold_complex(m)
    route_cells: list[BooleanRouteCell] = []
    route_section_checks = route_section_failures = 0
    endpoint_checks = endpoint_failures = 0
    face_checks = face_failures = 0
    symmetry_checks = symmetry_failures = 0
    route_tokens: set[str] = set()
    corner_count = route_count = 0
    for degree, cells in enumerate(source.cells):
        for cell_index, source_cell in enumerate(cells):
            route_cell = _occurrence_route_cell(m, degree, cell_index, source_cell)
            route_cells.append(route_cell)
            routes = enumerate_routes(route_cell)
            corner_count += len(route_cell.corners)
            route_count += len(routes)
            route_tokens.update(route.identifier for route in routes)
            endpoint = occ.quotient_outcome_table(
                source_cell.state, source_cell.proposals,
            )[-1].state
            for route in routes:
                route_section_checks += 1
                route_section_failures += int(
                    route_to_permutation(route_cell, route)
                    != route.local_permutation
                )
                endpoint_checks += 1
                endpoint_failures += int(
                    route.endpoint_state != endpoint
                    or route.endpoint_release != endpoint
                )
            checked, failed = _symmetry_checks(route_cell)
            symmetry_checks += checked
            symmetry_failures += failed
            for fixed in range(degree):
                skip_native = occ._delete(source_cell, fixed)
                execute_native, execute_order = _mapped_proposals_after_execution(
                    source_cell, fixed,
                )
                for executed in (False, True):
                    face = restrict_face(route_cell, fixed, executed)
                    native = execute_native if executed else skip_native
                    inherited_positions = (
                        execute_order if executed else tuple(range(degree - 1))
                    )
                    native_table = {
                        row.subset: row.state for row in occ.quotient_outcome_table(
                            native.state, native.proposals,
                        )
                    }
                    face_by_active = _corner_map(face)
                    for local_subset in powerset(degree - 1):
                        source_axes = tuple(
                            axis.root_ordinal for index, axis in enumerate(face.axes)
                            if index in local_subset
                        )
                        active = tuple(sorted(
                            face.base_root_ordinals + source_axes,
                        ))
                        native_subset = tuple(sorted(
                            inherited_positions[index] for index in local_subset
                        ))
                        face_checks += 1
                        face_failures += int(
                            face_by_active[active].displayed_state
                            != native_table[native_subset]
                        )
    expected_corners = sum(
        rank * (2 ** degree) for degree, rank in enumerate(source.chain_ranks)
    )
    expected_routes = sum(
        rank * factorial(degree) for degree, rank in enumerate(source.chain_ranks)
    )
    return of._seal(OccurrenceRouteCensus(
        m, source.chain_ranks, source.admitted_cell_count, len(route_cells),
        corner_count, expected_corners, route_count, expected_routes,
        route_section_checks, route_section_failures, endpoint_checks,
        endpoint_failures, face_checks, face_failures, symmetry_checks,
        symmetry_failures, len({cell.root_cell for cell in route_cells}),
        len(route_tokens), source.all_cells_boolean_independent, "",
    ))


def _token_control() -> TokenRetentionControl:
    cell = make_root_cell(
        "work170/control/cardinality-shadow-Q2", "token-retention-control",
        ("a", "b"), lambda active: len(active), lambda state: state,
        "a deliberately noninjective displayed-state shadow",
    )
    routes = enumerate_routes(cell)
    return of._seal(TokenRetentionControl(
        2, len(cell.corners), len({row.displayed_state for row in cell.corners}),
        len(routes), len({row.identifier for row in routes}),
        len({row.displayed_path for row in routes}),
        len({row.displayed_path for row in routes}) < len(routes)
            == len({row.identifier for row in routes}),
        len({row.displayed_state for row in cell.corners}) < len(cell.corners)
            == len({row.occurrence_token for row in cell.corners}),
        "",
    ))


def _assemble() -> Work170RouteCellCoreReport:
    generic = tuple(_generic_census(dimension) for dimension in range(5))
    factor = _factor_fixture()
    occurrence = tuple(_occurrence_census(m) for m in range(1, 5))
    token = _token_control()
    total_checks = sum(
        row.route_section_checks + row.endpoint_checks + row.face_corner_checks
        + row.symmetry_route_checks for row in generic
    ) + (
        factor.correction_edge_checks + factor.release_preservation_checks
        + factor.zero_section_checks + factor.face_corner_checks
        + factor.route_section_checks + factor.symmetry_route_checks
    ) + sum(
        row.route_section_checks + row.endpoint_checks
        + row.native_face_corner_checks + row.symmetry_route_checks
        for row in occurrence
    )
    total_failures = sum(
        row.route_section_failures + row.endpoint_failures
        + row.face_corner_failures + row.symmetry_route_failures
        for row in generic
    ) + (
        factor.correction_edge_failures + factor.release_preservation_failures
        + factor.zero_section_failures + factor.face_corner_failures
        + factor.route_section_failures + factor.symmetry_route_failures
    ) + sum(
        row.route_section_failures + row.endpoint_failures
        + row.native_face_corner_failures + row.symmetry_route_failures
        for row in occurrence
    )
    return of._seal(Work170RouteCellCoreReport(
        WORK170_IDENTIFIER, SOURCE_PINS, generic, factor, occurrence, token, 4,
        sum(row.corner_count for row in generic),
        sum(row.route_count for row in generic), factor.corner_count,
        factor.route_count, sum(row.route_cell_count for row in occurrence),
        sum(row.corner_occurrence_count for row in occurrence),
        sum(row.route_occurrence_count for row in occurrence), total_checks,
        total_failures, total_failures == 0, total_failures == 0,
        total_failures == 0, total_failures == 0, total_failures == 0,
        token.equal_displayed_paths_retained_as_distinct_routes
            and token.equal_displayed_states_retained_as_distinct_corners,
        0, 0, 0,
        (
            "EnvLean.RouteCellCore.corner_count",
            "EnvLean.RouteCellCore.route_count",
            "EnvLean.RouteCellCore.routePrefix_zero",
            "EnvLean.RouteCellCore.routePrefix_full",
            "EnvLean.RouteCellCore.routePrefix_monotone",
            "EnvLean.RouteCellCore.faceEmbed_axis",
            "EnvLean.RouteCellCore.faceEmbed_away",
            "EnvLean.RouteCellCore.relabelCorner_card",
            "EnvLean.RouteCellCore.routeToken_injective",
            "EnvLean.RouteCellCore.release_correctAt",
            "EnvLean.RouteCellCore.correctAt_idempotent",
            "EnvLean.RouteCellCore.correctAt_commute",
        ),
        (
            "a complete tokenized Boolean q-cell has exactly 2^q corner occurrences",
            "permutations of q axis occurrences are in bijection with maximal monotone routes, hence q! routes",
            "coordinatewise normalization of four nonzero Work-159 defects constructs an actual Q4 factor carrier with fixed released trace",
            "every Work-138 occurrence cell through P4 admits the tokenized route construction with native face compatibility",
            "endpoint, route-section, face-restriction, and axis-reordering laws hold on the released bounded carriers",
            "occurrence tokens retain routes and corners even after displayed values collide",
        ),
        (
            "a non-Boolean topological cell has not been assigned 2^q corners or q! routes",
            "a named family of q operations is not an admitted q-cell without a complete Boolean corner table",
            "the q! theorem counts tokenized route occurrences, not distinct displayed paths",
            "axis reordering is not yet a permutohedral comparison cell",
            "commuting endpoint calculations are not yet witnessed adjacent-swap squares",
            "the route collection is not yet a semi-simplicial or cellular complex",
            "no staircase chain map or orientation boundary identity is supplied",
            "no formal or witnessed Cech object is constructed",
            "the factor Q4 is constructed from Work-159 records and is not Work-144's calibration cube",
            "bounded route enumeration does not materialize factorial schedules for symbolic Map_N",
            "no occurrence/partition or neighboring adapter naturality is claimed",
            "no path fibration, route metric, curvature, Hodge, or global route-cell ontology is claimed",
        ), "",
    ))


def build_work170_route_cell_core_report() -> Work170RouteCellCoreReport:
    report = _assemble()
    if not verify_work170_route_cell_core_report(report):
        raise AssertionError("invalid Work-170 report")
    return report


def verify_work170_route_cell_core_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work170RouteCellCoreReport)
        assert report.identifier == WORK170_IDENTIFIER
        assert report.digest == EXPECTED_REPORT_DIGEST
        assert _pins_valid(report.source_pins)
        assert len(report.generic_censuses) == 5
        for row in report.generic_censuses:
            assert of._seal_valid(row, GenericDimensionCensus)
            assert row.corner_count == row.expected_corner_count == 2 ** row.dimension
            assert row.route_count == row.expected_route_count == factorial(row.dimension)
            assert row.route_section_checks == row.route_count
            assert row.endpoint_checks == row.route_count
            assert row.face_count == 2 * row.dimension
            assert row.route_section_failures == row.endpoint_failures == 0
            assert row.face_corner_failures == row.symmetry_route_failures == 0
        factor = report.factor
        assert of._seal_valid(factor, FactorRouteFixture)
        assert boolean_route_cell_valid(factor.root_cell)
        assert factor.dimension == 4 and factor.seed_defects == (1, 2, 1, 2)
        assert factor.corner_count == factor.distinct_state_count == 16
        assert factor.route_count == factor.distinct_route_token_count == 24
        assert factor.distinct_displayed_path_count == 24
        assert factor.endpoint_state_count == factor.endpoint_release_count == 1
        assert factor.correction_edge_checks == factor.release_preservation_checks == 32
        assert factor.zero_section_checks == 4
        assert factor.face_corner_checks == 64
        assert factor.route_section_checks == 24
        assert factor.symmetry_route_checks == 576
        assert not any((
            factor.correction_edge_failures, factor.release_preservation_failures,
            factor.zero_section_failures, factor.face_corner_failures,
            factor.route_section_failures, factor.symmetry_route_failures,
        ))
        assert factor.actual_factor_carrier_constructed
        assert not factor.work144_q4_reused_as_carrier
        assert tuple(row.m for row in report.occurrence) == (1, 2, 3, 4)
        assert tuple(row.chain_ranks for row in report.occurrence) == (
            (1,), (2, 1), (5, 6, 3), (15, 31, 33, 16),
        )
        assert tuple(row.corner_occurrence_count for row in report.occurrence) == (
            1, 4, 29, 337,
        )
        assert tuple(row.route_occurrence_count for row in report.occurrence) == (
            1, 3, 17, 208,
        )
        for row in report.occurrence:
            assert of._seal_valid(row, OccurrenceRouteCensus)
            assert row.admitted_cell_count == row.route_cell_count == sum(row.chain_ranks)
            assert row.corner_occurrence_count == row.expected_corner_occurrence_count
            assert row.route_occurrence_count == row.expected_route_occurrence_count
            assert row.route_section_checks == row.endpoint_checks == row.route_occurrence_count
            assert row.root_token_count == row.route_cell_count
            assert row.route_token_count == row.route_occurrence_count
            assert not any((row.route_section_failures, row.endpoint_failures,
                            row.native_face_corner_failures,
                            row.symmetry_route_failures))
            assert row.boolean_source_cells_retained
        token = report.token_control
        assert of._seal_valid(token, TokenRetentionControl)
        assert (token.dimension, token.corner_occurrence_count,
                token.displayed_state_count) == (2, 4, 3)
        assert (token.route_occurrence_count, token.route_token_count,
                token.displayed_path_count) == (2, 2, 1)
        assert token.equal_displayed_paths_retained_as_distinct_routes
        assert token.equal_displayed_states_retained_as_distinct_corners
        assert (report.generic_dimension_bound, report.generic_corner_count,
                report.generic_route_count) == (4, 31, 34)
        assert (report.factor_corner_count, report.factor_route_count) == (16, 24)
        assert report.occurrence_cell_count == 113
        assert report.occurrence_corner_occurrence_count == 371
        assert report.occurrence_route_occurrence_count == 229
        assert report.total_law_checks > 0 and report.total_law_failures == 0
        assert all((report.permutation_route_bijection_checked,
                    report.endpoint_law_checked,
                    report.face_restriction_law_checked,
                    report.route_section_law_checked,
                    report.axis_symmetry_law_checked,
                    report.token_retention_law_checked))
        assert report.supplied_permutohedral_comparison_cell_count == 0
        assert report.supplied_staircase_chain_count == 0
        assert report.predecessor_experiment_replay_count == 0
        assert len(report.formal_declarations) == 12
        assert all(row.startswith("EnvLean.RouteCellCore.")
                   for row in report.formal_declarations)
        assert len(report.promoted_claims) == 6
        assert len(report.retained_nonclaims) == 12
        assert "q!" in report.promoted_claims[1]
        assert any("not yet a permutohedral" in row for row in report.retained_nonclaims)
        assert any("not yet a semi-simplicial" in row for row in report.retained_nonclaims)
        assert any("not Work-144" in row for row in report.retained_nonclaims)
        return True
    return _fails_closed(check)


def focused_attacks(report: Work170RouteCellCoreReport) -> tuple[bool, ...]:
    mutations = (
        replace(report, generic_route_count=33),
        replace(report, factor=replace(report.factor, actual_factor_carrier_constructed=False)),
        replace(report, factor=replace(report.factor, work144_q4_reused_as_carrier=True)),
        replace(report, factor=replace(report.factor, correction_edge_failures=1)),
        replace(report, occurrence=report.occurrence[:-1]),
        replace(report, occurrence=report.occurrence[:-1] + (
            replace(report.occurrence[-1], route_occurrence_count=207),
        )),
        replace(report, token_control=replace(
            report.token_control,
            equal_displayed_paths_retained_as_distinct_routes=False,
        )),
        replace(report, supplied_permutohedral_comparison_cell_count=1),
        replace(report, supplied_staircase_chain_count=1),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, formal_declarations=report.formal_declarations[:-1]),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work170_route_cell_core_report(of._seal(row))
                 for row in mutations)


def self_check() -> Work170RouteCellCoreReport:
    report = build_work170_route_cell_core_report()
    attacks = focused_attacks(report)
    if not all(attacks):
        raise AssertionError("Work-170 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
