"""Work 173: integral carrier subdivision and chain equivalence.

The module completes the finite algebraic step left open by Work 172.  Native
Boolean cells are triangulated by their signed monotone routes while every
simplicial face retains the smallest *declared native carrier* containing it.
The resulting subdivision map is equipped with an integral carrier retraction
and an integral chain homotopy.  No identification is made from equal displayed
paths or equal homology tables.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path
from typing import Callable, Iterable

from . import chain_split_obstructions as w160
from . import colored_factorization_fibers as w144
from . import colored_p4_refinements as w148
from . import integral_chain as ic
from . import occurrence_fiber as occ
from . import operation_fold as of
from . import route_cell_core as w170
from . import staircase_route_chains as w172


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "WORK173_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "NativeCarrierCell", "NativeCarrier", "SubdivisionCarrier",
    "ChainEquivalenceSummary", "TorsionTransport",
    "TypedReleaseTransport", "Work173StaircaseChainEquivalenceReport",
    "factor_q4_carrier", "occurrence_carrier", "colored_carrier",
    "staircase_subdivision", "build_work173_staircase_chain_equivalence_report",
    "verify_work173_staircase_chain_equivalence_report", "focused_attacks",
    "self_check",
]


WORK173_IDENTIFIER = "Coh_poly/work173-staircase-chain-equivalence/v1"
EXPECTED_REPORT_DIGEST = "75e24935ce85b040e618e3455f5ef090a769bb854237e243bcbe91318c4adab1"

SOURCE_PINS = (
    ("apoly/staircase_route_chains.py", "3a5f085654e1c23a791a6c0d1f29fa8ec35873b2bbfdbbd390808e80ed09f3c4"),
    ("apoly/occurrence_fiber.py", "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8"),
    ("apoly/colored_factorization_fibers.py", "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951"),
    ("apoly/colored_p4_refinements.py", "5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205"),
    ("apoly/chain_split_obstructions.py", "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75"),
)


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


def _pins_valid(pins: object) -> bool:
    import hashlib
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in pins
    )


def _matrix(rows: int, columns: int, entries: dict[tuple[int, int], int]) -> Matrix:
    return tuple(tuple(entries.get((row, column), 0) for column in range(columns))
                 for row in range(rows))


def _matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    middle = len(left[0])
    if middle != len(right):
        raise ValueError("matrix dimensions do not compose")
    columns = len(right[0]) if right else 0
    return tuple(tuple(sum(left[row][index] * right[index][column]
                           for index in range(middle))
                       for column in range(columns))
                 for row in range(len(left)))


def _matvec(matrix: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(value * vector[column] for column, value in enumerate(row))
                 for row in matrix)


def _identity(rank: int) -> Matrix:
    return tuple(tuple(int(row == column) for column in range(rank))
                 for row in range(rank))


def _add(left: Matrix, right: Matrix, right_scale: int = 1) -> Matrix:
    if len(left) != len(right) or (left and len(left[0]) != len(right[0])):
        raise ValueError("matrix dimensions do not agree")
    return tuple(tuple(a + right_scale * b for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _rank(matrix_: Matrix) -> int:
    from sage.all import ZZ, matrix
    if not matrix_ or not matrix_[0]:
        return 0
    return int(matrix(ZZ, matrix_).rank())


def _nonzeros(matrix_: Matrix) -> int:
    return sum(value != 0 for row in matrix_ for value in row)


def _dense(rank: int, sparse: Iterable[tuple[int, int]]) -> tuple[int, ...]:
    values = [0] * rank
    for index, value in sparse:
        values[index] = value
    return tuple(values)


@dataclass(frozen=True, slots=True)
class NativeCarrierCell:
    token: str
    dimension: int
    corner_tokens: tuple[str, ...]
    boundary: tuple[tuple[str, int], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class NativeCarrier:
    identifier: str
    cells: tuple[tuple[NativeCarrierCell, ...], ...]
    chain_ranks: tuple[int, ...]
    boundaries: tuple[Matrix, ...]
    chain_certificate: ic.IntegralChainCertificate
    digest: str


@dataclass(frozen=True, slots=True)
class SubdivisionCarrier:
    identifier: str
    native_identifier: str
    simplices: tuple[tuple[w172.SimplexBasis, ...], ...]
    chain_ranks: tuple[int, ...]
    boundaries: tuple[Matrix, ...]
    chain_certificate: ic.IntegralChainCertificate
    subdivision_maps: tuple[Matrix, ...]
    retraction_maps: tuple[Matrix, ...]
    homotopy_maps: tuple[Matrix, ...]
    subdivision_chain_map_checks: tuple[bool, ...]
    retraction_chain_map_checks: tuple[bool, ...]
    retraction_after_subdivision_checks: tuple[bool, ...]
    homotopy_equation_checks: tuple[bool, ...]
    homotopy_nonzeros: tuple[int, ...]
    carrier_ambiguity_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class ChainEquivalenceSummary:
    identifier: str
    native_ranks: tuple[int, ...]
    subdivision_ranks: tuple[int, ...]
    native_homology: tuple[tuple[int, tuple[int, ...]], ...]
    subdivision_homology: tuple[tuple[int, tuple[int, ...]], ...]
    subdivision_map_ranks: tuple[int, ...]
    top_simplex_count: int
    full_simplex_count: int
    subdivision_chain_map: bool
    integral_carrier_retraction: bool
    retraction_after_subdivision_is_identity: bool
    integral_carrier_homotopy: bool
    subdivision_after_retraction_homotopic_to_identity: bool
    homology_identical: bool
    carrier_ambiguity_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class TorsionTransport:
    identifier: str
    native_cycle_nonzeros: int
    native_filler_nonzeros: int
    subdivided_cycle_nonzeros: int
    subdivided_filler_nonzeros: int
    subdivided_cycle_closed: bool
    subdivided_double_is_boundary: bool
    retraction_recovers_native_cycle: bool
    retraction_recovers_native_filler: bool
    native_cycle_not_boundary: bool
    subdivided_cycle_not_boundary_by_retraction: bool
    exact_order: int
    subdivision_h2_torsion: tuple[int, ...]
    rational_harmonic_visibility: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TypedReleaseTransport:
    identifier: str
    source_identifier: str
    target_identifier: str
    native_map_ranks: tuple[int, ...]
    transported_map_ranks: tuple[int, ...]
    native_chain_map: bool
    transported_chain_map: bool
    subdivision_square_commutes: bool
    retraction_square_commutes: bool
    native_degreewise_surjective: bool
    transported_onto_full_subdivision_groups: bool
    connecting_class_order: int
    connecting_class_nonzero: bool
    target_class_has_source_homology_lift: bool
    chain_section_exists: bool
    transport_formula: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work173StaircaseChainEquivalenceReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    comparisons: tuple[ChainEquivalenceSummary, ...]
    p4_torsion: TorsionTransport
    colored_releases: tuple[TypedReleaseTransport, ...]
    comparison_count: int
    integral_deformation_retraction_count: int
    exact_homology_match_count: int
    torsion_transport_count: int
    typed_connecting_transport_count: int
    fine_to_coarse_chain_split_retained: bool
    colored_to_neutral_nonsplit_count: int
    direct_simplicial_release_count: int
    predecessor_experiment_replay_count: int
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _native_carrier(identifier: str,
                    by_degree: tuple[tuple[NativeCarrierCell, ...], ...]) -> NativeCarrier:
    token_index = tuple({cell.token: index for index, cell in enumerate(rows)}
                        for rows in by_degree)
    boundaries = []
    for degree in range(1, len(by_degree)):
        entries: dict[tuple[int, int], int] = defaultdict(int)
        for column, cell in enumerate(by_degree[degree]):
            for token, coefficient in cell.boundary:
                entries[(token_index[degree - 1][token], column)] += coefficient
        boundaries.append(_matrix(len(by_degree[degree - 1]), len(by_degree[degree]), entries))
    ranks = tuple(map(len, by_degree))
    certificate = ic.build_integral_chain_certificate(
        f"{identifier}/native-chain", ranks, tuple(boundaries),
    )
    result = of._seal(NativeCarrier(
        identifier, by_degree, ranks, tuple(boundaries), certificate, "",
    ))
    if not _native_carrier_valid(result):
        raise AssertionError("invalid native carrier")
    return result


def _native_carrier_valid(carrier: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(carrier, NativeCarrier)
        and carrier.chain_ranks == tuple(map(len, carrier.cells))
        and len(carrier.boundaries) + 1 == len(carrier.cells)
        and ic.integral_chain_certificate_valid(carrier.chain_certificate)
        and carrier.chain_certificate.boundaries == carrier.boundaries
        and carrier.chain_certificate.square_zero
        and len({cell.token for rows in carrier.cells for cell in rows})
            == sum(carrier.chain_ranks)
        and all(
            of._seal_valid(cell, NativeCarrierCell)
            and cell.dimension == degree
            and len(cell.corner_tokens) == 2 ** degree
            and len(set(cell.corner_tokens)) == len(cell.corner_tokens)
            and all(token in {row.token for row in carrier.cells[degree - 1]}
                    for token, _coefficient in cell.boundary)
            for degree, rows in enumerate(carrier.cells)
            for cell in rows
        )
    ))


@lru_cache(maxsize=1)
def factor_q4_carrier() -> NativeCarrier:
    faces = w172._factor_faces()
    by_status = {row.statuses: row for row in faces}
    rows: list[list[NativeCarrierCell]] = [[] for _ in range(5)]
    for face in faces:
        cell = face.cell
        corner_map = {corner.active_root_ordinals: corner.occurrence_token
                      for corner in cell.corners}
        corners = tuple(corner_map[tuple(sorted(
            cell.base_root_ordinals
            + tuple(cell.axes[index].root_ordinal for index in subset)
        ))] for subset in w170.powerset(cell.dimension))
        boundary = []
        for local_axis, axis in enumerate(cell.axes):
            alternating = -1 if local_axis % 2 else 1
            for executed, coefficient in ((True, alternating), (False, -alternating)):
                statuses = list(face.statuses)
                statuses[axis.root_ordinal] = 1 if executed else -1
                boundary.append((by_status[tuple(statuses)].support_token, coefficient))
        rows[cell.dimension].append(of._seal(NativeCarrierCell(
            face.support_token, cell.dimension, corners, tuple(boundary), "",
        )))
    return _native_carrier(
        "work173/factor-Q4-native", tuple(tuple(sorted(group, key=lambda row: row.token))
                                           for group in rows),
    )


@lru_cache(maxsize=4)
def occurrence_carrier(m: int) -> NativeCarrier:
    source = occ.occurrence_fold_complex(m)
    rows = []
    for degree_cells in source.cells:
        converted = []
        for cell in degree_cells:
            route = w170._occurrence_route_cell(m, cell.degree, 0, cell)
            state_by_subset = {
                corner.active_root_ordinals: corner.displayed_state
                for corner in route.corners
            }
            corners = tuple(
                occ._cell(m, state_by_subset[subset], ()).digest
                for subset in w170.powerset(cell.degree)
            )
            converted.append(of._seal(NativeCarrierCell(
                cell.digest, cell.degree, corners,
                tuple((target.digest, coefficient)
                      for target, coefficient in occ.cell_boundary(cell)), "",
            )))
        rows.append(tuple(converted))
    result = _native_carrier(f"work173/occurrence-P{m}-native", tuple(rows))
    if result.boundaries != source.boundaries:
        raise AssertionError("occurrence carrier boundary drift")
    return result


def colored_carrier(source: w144.ColoredChainRecord) -> NativeCarrier:
    vertex_by_state = {cell.state: cell.identifier for cell in source.cells[0]}
    rows = []
    for degree_cells in source.cells:
        converted = []
        for cell in degree_cells:
            corners = tuple(vertex_by_state[state] for state in cell.corner_states)
            converted.append(of._seal(NativeCarrierCell(
                cell.identifier, cell.degree, corners, cell.boundary, "",
            )))
        rows.append(tuple(converted))
    result = _native_carrier(f"work173/{source.identifier}-native", tuple(rows))
    if result.boundaries != source.chain_certificate.boundaries:
        raise AssertionError("colored carrier boundary drift")
    return result


def _descendants(carrier: NativeCarrier) -> dict[str, frozenset[str]]:
    cells = {cell.token: cell for rows in carrier.cells for cell in rows}
    memo: dict[str, frozenset[str]] = {}

    def visit(token: str) -> frozenset[str]:
        if token not in memo:
            memo[token] = frozenset((token,)).union(*(
                visit(face) for face, _coefficient in cells[token].boundary
            )) if cells[token].boundary else frozenset((token,))
        return memo[token]

    for token in cells:
        visit(token)
    return memo


def _carrier_support(carrier: NativeCarrier, descendants: dict[str, frozenset[str]],
                     parent: str, vertices: tuple[str, ...]) -> str:
    cells = {cell.token: cell for rows in carrier.cells for cell in rows}
    wanted = set(vertices)
    candidates = [cells[token] for token in descendants[parent]
                  if wanted.issubset(set(cells[token].corner_tokens))]
    if not candidates:
        raise AssertionError("simplex face escaped its declared carrier")
    minimum = min(cell.dimension for cell in candidates)
    selected = tuple(cell.token for cell in candidates if cell.dimension == minimum)
    if len(selected) != 1:
        raise AssertionError("ambiguous minimal native carrier")
    return selected[0]


def _integer_solution(entries: Matrix, right: tuple[int, ...]) -> tuple[int, ...]:
    from sage.all import ZZ, matrix, vector
    rows = len(entries)
    columns = len(entries[0]) if entries else 0
    if len(right) != rows:
        raise ValueError("right-hand side has wrong rank")
    if columns == 0:
        if any(right):
            raise ValueError("integral fill is absent")
        return ()
    value = matrix(ZZ, entries)
    diagonal, left, change = value.smith_form()
    transformed = left * vector(ZZ, right)
    coordinates = vector(ZZ, columns)
    diagonal_rank = min(diagonal.nrows(), diagonal.ncols())
    for index in range(diagonal_rank):
        divisor = int(diagonal[index, index])
        numerator = int(transformed[index])
        if divisor:
            if numerator % divisor:
                raise ValueError("carrier fill is not integral")
            coordinates[index] = numerator // divisor
        elif numerator:
            raise ValueError("carrier cycle is not fillable")
    if any(transformed[index] for index in range(diagonal_rank, len(transformed))):
        raise ValueError("carrier cycle is outside the image")
    solution = change * coordinates
    if value * solution != vector(ZZ, right):
        raise AssertionError("Smith solution did not replay")
    return tuple(map(int, solution))


def _carried_solve(matrix_: Matrix, right: tuple[int, ...],
                   row_indices: tuple[int, ...], column_indices: tuple[int, ...],
                   column_rank: int) -> tuple[int, ...]:
    row_set = set(row_indices)
    if any(value and index not in row_set for index, value in enumerate(right)):
        raise ValueError("requested fill leaves its carrier")
    restricted = tuple(tuple(matrix_[row][column] for column in column_indices)
                       for row in row_indices)
    solution = _integer_solution(restricted, tuple(right[row] for row in row_indices))
    result = [0] * column_rank
    for index, value in zip(column_indices, solution, strict=True):
        result[index] = value
    if _matvec(matrix_, tuple(result)) != right:
        raise AssertionError("carried fill did not replay globally")
    return tuple(result)


@lru_cache(maxsize=16)
def staircase_subdivision(carrier: NativeCarrier) -> SubdivisionCarrier:
    if not _native_carrier_valid(carrier):
        raise ValueError("invalid native carrier")
    descendants = _descendants(carrier)
    cells = {cell.token: cell for rows in carrier.cells for cell in rows}
    simplex_sets: list[set[w172.SimplexBasis]] = [set() for _ in carrier.cells]
    top_terms: list[dict[tuple[w172.SimplexBasis, int], int]] = [
        defaultdict(int) for _ in carrier.cells
    ]
    for degree, native_cells in enumerate(carrier.cells):
        for native_index, cell in enumerate(native_cells):
            corner_map = dict(zip(w170.powerset(degree), cell.corner_tokens, strict=True))
            for permutation in permutations(range(degree)):
                active: list[int] = []
                path = [corner_map[()]]
                for axis in permutation:
                    active.append(axis)
                    path.append(corner_map[tuple(sorted(active))])
                sign = w170.permutation_sign(permutation)
                for simplex_degree in range(degree + 1):
                    for chosen in combinations(range(degree + 1), simplex_degree + 1):
                        vertices = tuple(path[index] for index in chosen)
                        support = _carrier_support(
                            carrier, descendants, cell.token, vertices,
                        )
                        basis = w172._basis(simplex_degree, support, vertices)
                        simplex_sets[simplex_degree].add(basis)
                        if simplex_degree == degree and len(chosen) == degree + 1:
                            top_terms[degree][(basis, native_index)] += sign
    simplices = tuple(tuple(sorted(rows, key=lambda row: (
        row.support_cell_token, row.vertex_tokens,
    ))) for rows in simplex_sets)
    simplex_index = tuple({basis: index for index, basis in enumerate(rows)}
                          for rows in simplices)
    boundaries = []
    for degree in range(1, len(simplices)):
        entries: dict[tuple[int, int], int] = defaultdict(int)
        for column, basis in enumerate(simplices[degree]):
            for deleted in range(degree + 1):
                vertices = basis.vertex_tokens[:deleted] + basis.vertex_tokens[deleted + 1:]
                support = _carrier_support(
                    carrier, descendants, basis.support_cell_token, vertices,
                )
                face = w172._basis(degree - 1, support, vertices)
                entries[(simplex_index[degree - 1][face], column)] += (
                    -1 if deleted % 2 else 1
                )
        boundaries.append(_matrix(len(simplices[degree - 1]), len(simplices[degree]), entries))
    ranks = tuple(map(len, simplices))
    certificate = ic.build_integral_chain_certificate(
        f"{carrier.identifier}/staircase-chain", ranks, tuple(boundaries),
    )
    subdivision = []
    for degree in range(len(carrier.cells)):
        entries: dict[tuple[int, int], int] = defaultdict(int)
        for (basis, native_index), coefficient in top_terms[degree].items():
            entries[(simplex_index[degree][basis], native_index)] += coefficient
        subdivision.append(_matrix(ranks[degree], carrier.chain_ranks[degree], entries))
    subdivision_maps = tuple(subdivision)
    subdivision_chain = tuple(
        _matmul(boundaries[degree - 1], subdivision_maps[degree])
        == _matmul(subdivision_maps[degree - 1], carrier.boundaries[degree - 1])
        for degree in range(1, len(ranks))
    )

    native_indices = tuple({cell.token: index for index, cell in enumerate(rows)}
                           for rows in carrier.cells)
    retraction: list[Matrix] = []
    entries0: dict[tuple[int, int], int] = {}
    for column, simplex in enumerate(simplices[0]):
        entries0[(native_indices[0][simplex.support_cell_token], column)] = 1
    retraction.append(_matrix(carrier.chain_ranks[0], ranks[0], entries0))
    for degree in range(1, len(ranks)):
        entries: dict[tuple[int, int], int] = {}
        for column, simplex in enumerate(simplices[degree]):
            boundary_column = tuple(boundaries[degree - 1][row][column]
                                    for row in range(ranks[degree - 1]))
            target = _matvec(retraction[degree - 1], boundary_column)
            allowed = descendants[simplex.support_cell_token]
            row_indices = tuple(index for index, cell in enumerate(carrier.cells[degree - 1])
                                if cell.token in allowed)
            column_indices = tuple(index for index, cell in enumerate(carrier.cells[degree])
                                   if cell.token in allowed)
            solution = _carried_solve(
                carrier.boundaries[degree - 1], target, row_indices,
                column_indices, carrier.chain_ranks[degree],
            )
            for row, value in enumerate(solution):
                if value:
                    entries[(row, column)] = value
        retraction.append(_matrix(carrier.chain_ranks[degree], ranks[degree], entries))
    retraction_maps = tuple(retraction)
    retraction_chain = tuple(
        _matmul(carrier.boundaries[degree - 1], retraction_maps[degree])
        == _matmul(retraction_maps[degree - 1], boundaries[degree - 1])
        for degree in range(1, len(ranks))
    )
    retract_identity = tuple(
        _matmul(retraction_maps[degree], subdivision_maps[degree])
            == _identity(carrier.chain_ranks[degree])
        for degree in range(len(ranks))
    )

    homotopies: list[Matrix] = []
    homotopy_checks: list[bool] = []
    for degree in range(len(ranks)):
        difference = _add(
            _identity(ranks[degree]),
            _matmul(subdivision_maps[degree], retraction_maps[degree]), -1,
        )
        previous = (
            _matmul(homotopies[degree - 1], boundaries[degree - 1])
            if degree else tuple(tuple(0 for _column in range(ranks[0]))
                                  for _row in range(ranks[0]))
        )
        target_matrix = _add(difference, previous, -1)
        if degree + 1 < len(ranks):
            entries: dict[tuple[int, int], int] = {}
            for column, simplex in enumerate(simplices[degree]):
                target = tuple(target_matrix[row][column] for row in range(ranks[degree]))
                allowed = descendants[simplex.support_cell_token]
                row_indices = tuple(index for index, face in enumerate(simplices[degree])
                                    if face.support_cell_token in allowed)
                column_indices = tuple(index for index, coface in enumerate(simplices[degree + 1])
                                       if coface.support_cell_token in allowed)
                solution = _carried_solve(
                    boundaries[degree], target, row_indices, column_indices,
                    ranks[degree + 1],
                )
                for row, value in enumerate(solution):
                    if value:
                        entries[(row, column)] = value
            homotopy = _matrix(ranks[degree + 1], ranks[degree], entries)
            homotopies.append(homotopy)
            homotopy_checks.append(
                _add(_matmul(boundaries[degree], homotopy), previous)
                    == difference
            )
        else:
            homotopy_checks.append(previous == difference)
    result = of._seal(SubdivisionCarrier(
        f"{carrier.identifier}/staircase-subdivision", carrier.identifier,
        simplices, ranks, tuple(boundaries), certificate,
        subdivision_maps, retraction_maps, tuple(homotopies),
        subdivision_chain, retraction_chain, retract_identity,
        tuple(homotopy_checks), tuple(_nonzeros(row) for row in homotopies), 0, "",
    ))
    if not _subdivision_valid(carrier, result):
        raise AssertionError("invalid staircase subdivision equivalence")
    return result


def _subdivision_valid(native: NativeCarrier, value: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(value, SubdivisionCarrier)
        and value.native_identifier == native.identifier
        and value.chain_ranks == tuple(map(len, value.simplices))
        and ic.integral_chain_certificate_valid(value.chain_certificate)
        and value.chain_certificate.boundaries == value.boundaries
        and value.chain_certificate.square_zero
        and all(value.subdivision_chain_map_checks)
        and all(value.retraction_chain_map_checks)
        and all(value.retraction_after_subdivision_checks)
        and all(value.homotopy_equation_checks)
        and value.carrier_ambiguity_count == 0
    ))


def _homology(certificate: ic.IntegralChainCertificate
              ) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((row.free_rank, row.torsion) for row in certificate.homology)


def _summary(native: NativeCarrier, subdivision: SubdivisionCarrier
             ) -> ChainEquivalenceSummary:
    native_homology = _homology(native.chain_certificate)
    subdivision_homology = _homology(subdivision.chain_certificate)
    return of._seal(ChainEquivalenceSummary(
        native.identifier, native.chain_ranks, subdivision.chain_ranks,
        native_homology, subdivision_homology,
        tuple(_rank(row) for row in subdivision.subdivision_maps),
        sum(len(cells) * __import__("math").factorial(degree)
            for degree, cells in enumerate(native.cells)),
        sum(subdivision.chain_ranks), all(subdivision.subdivision_chain_map_checks),
        all(subdivision.retraction_chain_map_checks),
        all(subdivision.retraction_after_subdivision_checks),
        all(subdivision.homotopy_equation_checks),
        all(subdivision.homotopy_equation_checks),
        native_homology == subdivision_homology,
        subdivision.carrier_ambiguity_count, "",
    ))


def _torsion_transport(neutral: NativeCarrier, subdivision: SubdivisionCarrier
                       ) -> TorsionTransport:
    cycle = _dense(neutral.chain_ranks[2], w148.TARGET_CYCLE_ENTRIES)
    filler = _dense(neutral.chain_ranks[3], w148.TARGET_FILLER_ENTRIES)
    transported_cycle = _matvec(subdivision.subdivision_maps[2], cycle)
    transported_filler = _matvec(subdivision.subdivision_maps[3], filler)
    source = w148.build_work148_colored_p4_report()
    return of._seal(TorsionTransport(
        "work173/neutral-P4-explicit-Z2-transport",
        sum(value != 0 for value in cycle), sum(value != 0 for value in filler),
        sum(value != 0 for value in transported_cycle),
        sum(value != 0 for value in transported_filler),
        not any(_matvec(subdivision.boundaries[1], transported_cycle)),
        _matvec(subdivision.boundaries[2], transported_filler)
            == tuple(2 * value for value in transported_cycle),
        _matvec(subdivision.retraction_maps[2], transported_cycle) == cycle,
        _matvec(subdivision.retraction_maps[3], transported_filler) == filler,
        source.coarse.lift_defect.target_class_exact_order == 2,
        source.coarse.lift_defect.target_class_exact_order == 2
            and all(subdivision.retraction_chain_map_checks),
        2, subdivision.chain_certificate.homology[2].torsion, False, "",
    ))


def _release_transport(
    name: str, source_native: NativeCarrier, source_subdivision: SubdivisionCarrier,
    target_native: NativeCarrier, target_subdivision: SubdivisionCarrier,
    native_maps: tuple[Matrix, ...], obstruction: w160.ConnectingSectionObstruction,
) -> TypedReleaseTransport:
    transported = tuple(
        _matmul(
            target_subdivision.subdivision_maps[degree],
            _matmul(native_maps[degree], source_subdivision.retraction_maps[degree]),
        )
        for degree in range(len(native_maps))
    )
    native_chain = all(
        _matmul(target_native.boundaries[degree - 1], native_maps[degree])
            == _matmul(native_maps[degree - 1], source_native.boundaries[degree - 1])
        for degree in range(1, len(native_maps))
    )
    transported_chain = all(
        _matmul(target_subdivision.boundaries[degree - 1], transported[degree])
            == _matmul(transported[degree - 1], source_subdivision.boundaries[degree - 1])
        for degree in range(1, len(native_maps))
    )
    subdivision_square = all(
        _matmul(transported[degree], source_subdivision.subdivision_maps[degree])
            == _matmul(target_subdivision.subdivision_maps[degree], native_maps[degree])
        for degree in range(len(native_maps))
    )
    retraction_square = all(
        _matmul(target_subdivision.retraction_maps[degree], transported[degree])
            == _matmul(native_maps[degree], source_subdivision.retraction_maps[degree])
        for degree in range(len(native_maps))
    )
    native_ranks = tuple(_rank(row) for row in native_maps)
    transported_ranks = tuple(_rank(row) for row in transported)
    return of._seal(TypedReleaseTransport(
        name, source_native.identifier, target_native.identifier,
        native_ranks, transported_ranks, native_chain, transported_chain,
        subdivision_square, retraction_square,
        native_ranks == target_native.chain_ranks,
        transported_ranks == target_subdivision.chain_ranks,
        obstruction.connecting_class_order, obstruction.connecting_class_nonzero,
        obstruction.target_class_has_source_homology_lift,
        obstruction.chain_section_exists,
        "T_target o F_native o R_source", "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work173StaircaseChainEquivalenceReport:
    work144 = w144.build_work144_colored_factorization_report()
    work148 = w148.build_work148_colored_p4_report()
    work160 = w160.build_work160_chain_split_obstructions_report()

    natives = [factor_q4_carrier()]
    natives.extend(occurrence_carrier(m) for m in range(1, 5))
    natives.extend((
        colored_carrier(work144.disjoint_product.colored_complex),
        colored_carrier(work144.coupled_triangle.colored_complex),
        colored_carrier(work148.coarse.colored_complex),
        colored_carrier(work148.fine.colored_complex),
    ))
    subdivisions = tuple(staircase_subdivision(native) for native in natives)
    summaries = tuple(_summary(native, subdivision)
                      for native, subdivision in zip(natives, subdivisions, strict=True))
    neutral = natives[4]
    neutral_subdivision = subdivisions[4]
    coarse, fine = natives[7], natives[8]
    coarse_subdivision, fine_subdivision = subdivisions[7], subdivisions[8]
    coarse_maps = tuple(row.matrix for row in work148.coarse.forgetting_degrees)
    fine_maps = tuple(row.matrix for row in work148.fine.forgetting_degrees)
    releases = (
        _release_transport(
            "work173/coarse-colored-P4-to-neutral-P4", coarse, coarse_subdivision,
            neutral, neutral_subdivision, coarse_maps, work160.coarse_to_neutral,
        ),
        _release_transport(
            "work173/fine-colored-P4-to-neutral-P4", fine, fine_subdivision,
            neutral, neutral_subdivision, fine_maps, work160.fine_to_neutral,
        ),
    )
    torsion = _torsion_transport(neutral, neutral_subdivision)
    return of._seal(Work173StaircaseChainEquivalenceReport(
        WORK173_IDENTIFIER, SOURCE_PINS, summaries, torsion, releases,
        len(summaries), sum(
            row.integral_carrier_retraction and row.integral_carrier_homotopy
            for row in summaries
        ), sum(row.homology_identical for row in summaries),
        int(torsion.exact_order == 2),
        sum(row.transported_chain_map and row.subdivision_square_commutes
            for row in releases),
        work160.fine_to_coarse_left.chain_section,
        sum(not row.chain_section_exists for row in releases), 0, 0,
        (
            "token-preserving staircase subdivision is an integral deformation retract on all nine bounded carriers",
            "the carrier retraction is a chain map and is a strict left inverse to subdivision",
            "the opposite composite is connected to the identity by an explicit integral carrier homotopy",
            "native and subdivided integral homology agree for factor Q4, P1 through P4, disjoint/coupled colors, and coarse/fine colored P4",
            "the transparent neutral P4 order-two cycle and filler transport literally through subdivision",
            "both colored-to-neutral connecting obstructions transport through typed chain maps",
        ),
        (
            "equal homology does not identify the factor, disjoint-color, neutral, or colored carriers",
            "the Smith solves choose carrier fills and do not define a canonical retraction",
            "the transported colored releases are chain maps T_target F R_source, not direct simplicial basis maps",
            "those transported releases hit the subdivision retract, not every subdivided chain generator",
            "no connecting class is transported without the frozen native release map and its typed chain equations",
            "rational homology does not see the neutral P4 order-two class",
            "no simplicial homeomorphism, PL structure, or arbitrary-cell subdivision theorem is claimed",
            "no route-space, Cech, metric, Hodge, indexed, or HDAG compatibility is claimed",
            "no predecessor experiment is replayed",
        ), "",
    ))


def build_work173_staircase_chain_equivalence_report(
) -> Work173StaircaseChainEquivalenceReport:
    report = _assemble()
    if not verify_work173_staircase_chain_equivalence_report(report):
        raise AssertionError("invalid Work-173 chain-equivalence report")
    return report


def verify_work173_staircase_chain_equivalence_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work173StaircaseChainEquivalenceReport)
        assert report == _assemble()
        assert report.identifier == WORK173_IDENTIFIER
        assert report.source_pins == SOURCE_PINS and _pins_valid(report.source_pins)
        assert not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST
        assert report.comparison_count == 9 and len(report.comparisons) == 9
        assert tuple(row.native_ranks for row in report.comparisons[:5]) == (
            (16, 32, 24, 8, 1), (1,), (2, 1), (5, 6, 3), (15, 31, 33, 16),
        )
        assert tuple(row.subdivision_ranks for row in report.comparisons) == (
            (16, 65, 110, 84, 24),
            (1,), (2, 1), (5, 9, 6), (15, 80, 162, 96),
            (16, 65, 110, 84, 24), (5, 12, 6),
            (15, 139, 222, 96), (15, 178, 312, 144),
        )
        assert tuple((row.top_simplex_count, row.full_simplex_count)
                     for row in report.comparisons) == (
            (168, 299), (1, 1), (3, 3), (17, 20), (208, 353),
            (168, 299), (20, 23), (297, 472), (397, 649),
        )
        assert all(
            of._seal_valid(row, ChainEquivalenceSummary)
            and row.subdivision_map_ranks == row.native_ranks
            and row.subdivision_chain_map and row.integral_carrier_retraction
            and row.retraction_after_subdivision_is_identity
            and row.integral_carrier_homotopy
            and row.subdivision_after_retraction_homotopic_to_identity
            and row.homology_identical and row.carrier_ambiguity_count == 0
            for row in report.comparisons
        )
        assert report.integral_deformation_retraction_count == 9
        assert report.exact_homology_match_count == 9
        torsion = report.p4_torsion
        assert of._seal_valid(torsion, TorsionTransport)
        assert (torsion.native_cycle_nonzeros, torsion.native_filler_nonzeros) == (3, 13)
        assert (torsion.subdivided_cycle_nonzeros,
                torsion.subdivided_filler_nonzeros) == (6, 78)
        assert torsion.subdivided_cycle_closed and torsion.subdivided_double_is_boundary
        assert torsion.retraction_recovers_native_cycle
        assert torsion.retraction_recovers_native_filler
        assert torsion.native_cycle_not_boundary
        assert torsion.subdivided_cycle_not_boundary_by_retraction
        assert torsion.exact_order == 2 and torsion.subdivision_h2_torsion == (2,)
        assert not torsion.rational_harmonic_visibility
        assert report.torsion_transport_count == 1
        assert len(report.colored_releases) == 2
        assert tuple(row.native_map_ranks for row in report.colored_releases) == (
            (15, 31, 33, 16), (15, 31, 33, 16),
        )
        assert all(
            of._seal_valid(row, TypedReleaseTransport)
            and row.native_chain_map and row.transported_chain_map
            and row.subdivision_square_commutes and row.retraction_square_commutes
            and row.native_degreewise_surjective
            and not row.transported_onto_full_subdivision_groups
            and row.connecting_class_order == 2 and row.connecting_class_nonzero
            and not row.target_class_has_source_homology_lift
            and not row.chain_section_exists
            for row in report.colored_releases
        )
        assert report.typed_connecting_transport_count == 2
        assert report.fine_to_coarse_chain_split_retained
        assert report.colored_to_neutral_nonsplit_count == 2
        assert report.direct_simplicial_release_count == 0
        assert report.predecessor_experiment_replay_count == 0
        assert len(report.promoted_claims) == 6 and len(report.retained_nonclaims) == 9
        return True
    return _fails_closed(check)


def focused_attacks(report: Work173StaircaseChainEquivalenceReport) -> tuple[bool, ...]:
    mutations = (
        replace(report, comparisons=report.comparisons[:-1]),
        replace(report, comparisons=report.comparisons[:-1] + (
            replace(report.comparisons[-1], integral_carrier_homotopy=False),)),
        replace(report, comparisons=report.comparisons[:-1] + (
            replace(report.comparisons[-1], carrier_ambiguity_count=1),)),
        replace(report, p4_torsion=replace(report.p4_torsion, exact_order=1)),
        replace(report, p4_torsion=replace(
            report.p4_torsion, retraction_recovers_native_cycle=False,
        )),
        replace(report, colored_releases=report.colored_releases[:-1]),
        replace(report, colored_releases=report.colored_releases[:-1] + (
            replace(report.colored_releases[-1], subdivision_square_commutes=False),)),
        replace(report, colored_releases=report.colored_releases[:-1] + (
            replace(report.colored_releases[-1], chain_section_exists=True),)),
        replace(report, direct_simplicial_release_count=2),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work173_staircase_chain_equivalence_report(of._seal(row))
                 for row in mutations)


def self_check() -> Work173StaircaseChainEquivalenceReport:
    report = build_work173_staircase_chain_equivalence_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-173 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
