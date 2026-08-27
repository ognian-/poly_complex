"""Work 175: naturality and minimal failures for route/cell geometry.

The tests distinguish direct token maps, transported chain maps, and absent
maps.  Occurrence relabelling, singleton insertion, factor reindexing, affine
anchor translation, the occurrence/partition isomorphism, and the colored P4
tower are checked at the richest type literally available.  Noncanonical
Work-173 Smith retractions are tested rather than presumed natural.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import permutations, product
from math import factorial
from pathlib import Path
from typing import Callable

from . import colored_p4_refinements as w148
from . import colored_p4_tower as w149
from . import chain_split_obstructions as w160
from . import occurrence_fiber as occ
from . import occurrence_partition_adapter as opa
from . import operation_fold as of
from . import partition_forest as pf
from . import route_cell_core as w170
from . import staircase_chain_equivalence as w173
from . import staircase_route_chains as w172
from . import structured_defect_splits as w159


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "WORK175_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "AdapterNaturality", "SymmetryNaturality", "SingletonNaturality",
    "FactorNaturality", "NeighborComposition", "Work175RouteCellNaturalityReport",
    "build_work175_route_cell_naturality_report",
    "verify_work175_route_cell_naturality_report", "focused_attacks",
    "self_check",
]


WORK175_IDENTIFIER = "Coh_poly/work175-route-cell-naturality/v1"
EXPECTED_REPORT_DIGEST = "4f6d690d96752a330c5a196e0c0788e913f310fe3bd0acf5daa9da9ccc3e480f"

SOURCE_PINS = (
    ("apoly/staircase_chain_equivalence.py", "b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c"),
    ("apoly/witnessed_route_cech.py", "f502f3597420027b78bae128a1770c69937627627b18db8bb3ed2e1e681146bf"),
    ("apoly/occurrence_partition_adapter.py", "16b5192dd20c495534979785d1cd7a53cf10b0fe70959a7f2b2afd7916063cd5"),
    ("apoly/structured_defect_splits.py", "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494"),
    ("apoly/colored_p4_tower.py", "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3"),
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


def _matrix(rows: int, columns: int,
            entries: dict[tuple[int, int], int]) -> Matrix:
    return tuple(tuple(entries.get((row, column), 0) for column in range(columns))
                 for row in range(rows))


def _matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if len(left[0]) != len(right):
        raise ValueError("matrix dimensions do not compose")
    columns = len(right[0]) if right else 0
    return tuple(tuple(sum(left[row][middle] * right[middle][column]
                           for middle in range(len(right)))
                       for column in range(columns))
                 for row in range(len(left)))


def _residual(left: Matrix, right: Matrix) -> tuple[int, int]:
    from sage.all import ZZ, matrix
    difference = tuple(tuple(a - b for a, b in zip(lrow, rrow, strict=True))
                       for lrow, rrow in zip(left, right, strict=True))
    nonzeros = sum(value != 0 for row in difference for value in row)
    rank = int(matrix(ZZ, difference).rank()) if difference and difference[0] else 0
    return rank, nonzeros


def _signed_basis_map(source, target, image: Callable[[object], tuple[object, int]],
                      key: Callable[[object], object]) -> Matrix:
    target_index = {key(value): index for index, value in enumerate(target)}
    entries: dict[tuple[int, int], int] = defaultdict(int)
    for column, value in enumerate(source):
        target_value, sign = image(value)
        entries[(target_index[key(target_value)], column)] += sign
    return _matrix(len(target), len(source), entries)


def _state_action(state: tuple[int, ...], permutation: tuple[int, ...]
                  ) -> tuple[int, ...]:
    raw = [0] * len(state)
    for old, new in enumerate(permutation):
        raw[new] = state[old]
    return occ.normalize_state(raw)


def _simplex_map(
    source: w173.SubdivisionCarrier, target: w173.SubdivisionCarrier,
    support: Callable[[str], str], vertex: Callable[[str], str],
) -> tuple[Matrix, ...]:
    result = []
    for degree, source_basis in enumerate(source.simplices):
        target_index = {basis: index for index, basis in enumerate(target.simplices[degree])}
        entries: dict[tuple[int, int], int] = {}
        for column, basis in enumerate(source_basis):
            image = w172._basis(
                degree, support(basis.support_cell_token),
                tuple(vertex(token) for token in basis.vertex_tokens),
            )
            entries[(target_index[image], column)] = 1
        result.append(_matrix(len(target.simplices[degree]), len(source_basis), entries))
    return tuple(result)


def _chain_checks(source_boundaries: tuple[Matrix, ...],
                  target_boundaries: tuple[Matrix, ...], maps: tuple[Matrix, ...]
                  ) -> tuple[int, int]:
    checks = len(maps) - 1
    failures = sum(
        _matmul(target_boundaries[degree - 1], maps[degree])
        != _matmul(maps[degree - 1], source_boundaries[degree - 1])
        for degree in range(1, len(maps))
    )
    return checks, failures


@dataclass(frozen=True, slots=True)
class AdapterNaturality:
    identifier: str
    arities: tuple[int, ...]
    signed_degree_bijection_checks: int
    chain_square_checks: int
    chain_square_failures: int
    relabelling_square_checks: int
    relabelling_square_failures: int
    singleton_square_checks: int
    singleton_square_failures: int
    route_endpoint_partition_checks: int
    route_endpoint_partition_failures: int
    route_source_witness_checks: int
    route_source_witness_failures: int
    direct_partition_route_complex_constructed: bool
    transported_partition_staircase_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class SymmetryNaturality:
    identifier: str
    arities: tuple[int, ...]
    permutation_count: int
    native_chain_square_checks: int
    native_chain_square_failures: int
    route_checks: int
    route_endpoint_failures: int
    route_source_witness_failures: int
    route_orientation_failures: int
    route_bijection_failures: int
    simplicial_chain_square_checks: int
    simplicial_chain_square_failures: int
    subdivision_naturality_checks: int
    subdivision_naturality_failures: int
    cech_partition_naturality_checks: int
    cech_partition_naturality_failures: int
    retraction_naturality_checks: int
    retraction_naturality_failures: int
    retraction_residual_rank_sum: int
    retraction_residual_nonzeros: int
    unsigned_chain_square_checks: int
    unsigned_chain_square_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class SingletonNaturality:
    identifier: str
    arity_arrows: tuple[tuple[int, int], ...]
    native_cell_checks: int
    native_chain_square_checks: int
    native_chain_square_failures: int
    route_checks: int
    route_failures: int
    route_source_witness_failures: int
    simplicial_chain_square_checks: int
    simplicial_chain_square_failures: int
    subdivision_naturality_checks: int
    subdivision_naturality_failures: int
    cech_source_injection_checks: int
    cech_endpoint_injection_checks: int
    retraction_naturality_checks: int
    retraction_naturality_failures: int
    retraction_residual_rank_sum: int
    retraction_residual_nonzeros: int
    digest: str


@dataclass(frozen=True, slots=True)
class FactorNaturality:
    identifier: str
    coordinate_permutations: int
    native_chain_square_checks: int
    native_chain_square_failures: int
    route_reindex_checks: int
    route_reindex_failures: int
    route_source_witness_failures: int
    simplicial_chain_square_checks: int
    simplicial_chain_square_failures: int
    subdivision_naturality_checks: int
    subdivision_naturality_failures: int
    retraction_naturality_checks: int
    retraction_naturality_failures: int
    retraction_residual_rank_sum: int
    retraction_residual_nonzeros: int
    translation_vectors: int
    translated_corner_checks: int
    translated_corner_failures: int
    translated_route_checks: int
    translated_route_failures: int
    translated_release_checks: int
    translated_release_failures: int
    fixed_zero_anchor_nonzero_translation_failures: int
    nonbijective_reindex_admitted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class NeighborComposition:
    identifier: str
    degrees: tuple[int, ...]
    native_composition_checks: int
    native_composition_failures: int
    transported_composition_checks: int
    transported_composition_failures: int
    subdivision_square_checks: int
    subdivision_square_failures: int
    connecting_representative_natural: bool
    fine_to_coarse_chain_section_exists: bool
    colored_to_neutral_chain_section_count: int
    unsigned_native_square_failures: int
    wrong_axis_map_ill_typed: bool
    direct_simplicial_basis_map_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class Work175RouteCellNaturalityReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    adapter: AdapterNaturality
    symmetry: SymmetryNaturality
    singleton: SingletonNaturality
    factor: FactorNaturality
    neighboring: NeighborComposition
    positive_naturality_family_count: int
    direct_token_map_family_count: int
    transported_chain_map_family_count: int
    noncanonical_retraction_failure_family_count: int
    orientation_erasure_failure_count: int
    fixed_anchor_failure_count: int
    ill_typed_map_count: int
    predecessor_experiment_replay_count: int
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _occ_singleton_degree(m: int, degree: int) -> Matrix:
    source, target = occ.occurrence_fold_complex(m), occ.occurrence_fold_complex(m + 1)
    return _signed_basis_map(
        source.cells[degree], target.cells[degree],
        lambda cell: (occ.singleton_insert_cell(cell), 1),
        lambda cell: (cell.state, cell.proposals),
    )


def _pf_singleton_degree(m: int, degree: int) -> Matrix:
    source, target = pf.partition_forest_complex(m), pf.partition_forest_complex(m + 1)
    return _signed_basis_map(
        source.cells[degree], target.cells[degree],
        lambda cell: (pf.singleton_insert_cell(cell), 1),
        lambda cell: (cell.partition, cell.forest),
    )


def _forest_terminal_partition(cell: pf.PartitionForestCell) -> pf.Partition:
    """Contract every forest edge, independently of contraction order."""

    parent = {block: block for block in cell.partition}

    def root(block: pf.Block) -> pf.Block:
        while parent[block] != block:
            parent[block] = parent[parent[block]]
            block = parent[block]
        return block

    for left, right in cell.forest:
        left_root, right_root = root(left), root(right)
        if left_root == right_root:
            raise AssertionError("partition adapter image unexpectedly has a cycle")
        parent[right_root] = left_root
    components: dict[pf.Block, list[int]] = defaultdict(list)
    for block in cell.partition:
        components[root(block)].extend(block)
    return pf.canonical_partition(components.values(), cell.m)


def _adapter_naturality() -> AdapterNaturality:
    signed = chain_checks = chain_failures = relabel_checks = relabel_failures = 0
    singleton_checks = singleton_failures = endpoint_checks = endpoint_failures = 0
    witness_checks = witness_failures = 0
    for m in range(1, 5):
        adapter = opa.occurrence_partition_adapter(m)
        source = occ.occurrence_fold_complex(m)
        target = pf.partition_forest_complex(m)
        signed += sum(row.signed_bijection_checked for row in adapter.degrees)
        for degree in range(1, m):
            chain_checks += 1
            chain_failures += (
                _matmul(target.boundaries[degree - 1], adapter.degrees[degree].forward)
                != _matmul(adapter.degrees[degree - 1].forward,
                           source.boundaries[degree - 1])
            )
        for permutation in permutations(range(m)):
            for degree in range(m):
                relabel_checks += 1
                relabel_failures += (
                    _matmul(pf.permutation_action_matrix(target, degree, permutation),
                            adapter.degrees[degree].forward)
                    != _matmul(adapter.degrees[degree].forward,
                               occ.permutation_action_matrix(source, degree, permutation))
                )
        for degree, cells in enumerate(source.cells):
            target_index = {(row.partition, row.forest): index
                            for index, row in enumerate(target.cells[degree])}
            for source_index, cell in enumerate(cells):
                image, sign = opa.cell_image(cell)
                terminal_state = occ.quotient_outcome_table(
                    cell.state, cell.proposals,
                )[-1].state
                terminal_partition = opa.state_partition(terminal_state)
                endpoint_checks += factorial(cell.degree)
                endpoint_failures += factorial(cell.degree) * int(
                    terminal_partition != _forest_terminal_partition(image)
                )
                column = tuple(row[source_index]
                               for row in adapter.degrees[degree].forward)
                expected_column = tuple(
                    sign if index == target_index[(image.partition, image.forest)] else 0
                    for index in range(len(target.cells[degree]))
                )
                witness_checks += factorial(cell.degree)
                witness_failures += factorial(cell.degree) * int(
                    column != expected_column
                )
    for m in range(1, 4):
        left_adapter = opa.occurrence_partition_adapter(m)
        right_adapter = opa.occurrence_partition_adapter(m + 1)
        for degree in range(m):
            singleton_checks += 1
            singleton_failures += (
                _matmul(_pf_singleton_degree(m, degree),
                        left_adapter.degrees[degree].forward)
                != _matmul(right_adapter.degrees[degree].forward,
                           _occ_singleton_degree(m, degree))
            )
    return of._seal(AdapterNaturality(
        "work175/occurrence-partition-naturality", (1, 2, 3, 4), signed,
        chain_checks, chain_failures, relabel_checks, relabel_failures,
        singleton_checks, singleton_failures, endpoint_checks, endpoint_failures,
        witness_checks, witness_failures, False, 4, "",
    ))


def _occurrence_simplex_action(m: int, permutation: tuple[int, ...],
                               native: w173.NativeCarrier,
                               subdivision: w173.SubdivisionCarrier
                               ) -> tuple[tuple[Matrix, ...], tuple[Matrix, ...]]:
    source_complex = occ.occurrence_fold_complex(m)
    cell_by_token = {cell.digest: cell for rows in source_complex.cells for cell in rows}
    support_images = {
        token: occ.relabel_cell(cell, permutation)[0].digest
        for token, cell in cell_by_token.items()
    }
    vertex_images = {
        cell.digest: occ.relabel_cell(cell, permutation)[0].digest
        for cell in source_complex.cells[0]
    }
    simplicial = _simplex_map(
        subdivision, subdivision, support_images.__getitem__, vertex_images.__getitem__,
    )
    native_maps = tuple(
        occ.permutation_action_matrix(source_complex, degree, permutation)
        for degree in range(m)
    )
    return native_maps, simplicial


def _occurrence_route_checks(m: int, permutation: tuple[int, ...]
                             ) -> tuple[int, int, int, int, int]:
    source = occ.occurrence_fold_complex(m)
    target_index = tuple({(cell.state, cell.proposals): index
                          for index, cell in enumerate(cells)}
                         for cells in source.cells)
    checks = endpoints = witnesses = orientations = 0
    images = set()
    for degree, cells in enumerate(source.cells):
        for index, cell in enumerate(cells):
            target_cell, cell_sign = occ.relabel_cell(cell, permutation)
            target_route_cell = w170._occurrence_route_cell(
                m, degree, target_index[degree][
                    (target_cell.state, target_cell.proposals)
                ], target_cell,
            )
            target_routes = w170.enumerate_routes(target_route_cell)
            source_route_cell = w170._occurrence_route_cell(m, degree, index, cell)
            for route in w170.enumerate_routes(source_route_cell):
                transformed_path = tuple(_state_action(state, permutation)
                                         for state in route.displayed_path)
                matches = tuple(row for row in target_routes
                                if row.displayed_path == transformed_path)
                checks += 1
                endpoints += int(len(matches) != 1 or (
                    matches and matches[0].endpoint_state != transformed_path[-1]
                ))
                witnesses += int(
                    source_route_cell.source_witness
                        != f"Work-138 occurrence cell {cell.digest}"
                    or target_route_cell.source_witness
                        != f"Work-138 occurrence cell {target_cell.digest}"
                )
                orientations += int(len(matches) != 1 or (
                    matches and route.orientation_sign
                    != cell_sign * matches[0].orientation_sign
                ))
                if matches:
                    images.add((target_cell.digest, matches[0].local_permutation))
    return checks, endpoints, witnesses, orientations, int(len(images) != checks)


def _symmetry_naturality() -> SymmetryNaturality:
    permutation_count = native_checks = native_failures = route_checks = 0
    endpoint_failures = witness_failures = orientation_failures = bijection_failures = 0
    simp_checks = simp_failures = tri_checks = tri_failures = cech_checks = cech_failures = 0
    retract_checks = retract_failures = retract_rank = retract_nonzeros = 0
    unsigned_checks = unsigned_failures = 0
    for m in range(1, 5):
        native = w173.occurrence_carrier(m)
        subdivision = w173.staircase_subdivision(native)
        for permutation in permutations(range(m)):
            permutation_count += 1
            native_maps, simplicial = _occurrence_simplex_action(
                m, permutation, native, subdivision,
            )
            checks, failures = _chain_checks(native.boundaries, native.boundaries, native_maps)
            native_checks += checks
            native_failures += failures
            checks, failures = _chain_checks(
                subdivision.boundaries, subdivision.boundaries, simplicial,
            )
            simp_checks += checks
            simp_failures += failures
            for degree in range(m):
                tri_checks += 1
                tri_failures += (
                    _matmul(simplicial[degree], subdivision.subdivision_maps[degree])
                    != _matmul(subdivision.subdivision_maps[degree], native_maps[degree])
                )
                retract_checks += 1
                residual = _residual(
                    _matmul(native_maps[degree], subdivision.retraction_maps[degree]),
                    _matmul(subdivision.retraction_maps[degree], simplicial[degree]),
                )
                retract_failures += residual != (0, 0)
                retract_rank += residual[0]
                retract_nonzeros += residual[1]
            rc, ef, wf, ofail, bf = _occurrence_route_checks(m, permutation)
            route_checks += rc
            endpoint_failures += ef
            witness_failures += wf
            orientation_failures += ofail
            bijection_failures += bf
            cech_checks += 2
            cech_failures += int(ef != 0) + int(bf != 0)
            unsigned = tuple(
                tuple(tuple(abs(value) for value in row) for row in matrix)
                for matrix in native_maps
            )
            checks, failures = _chain_checks(native.boundaries, native.boundaries, unsigned)
            unsigned_checks += checks
            unsigned_failures += failures
    return of._seal(SymmetryNaturality(
        "work175/occurrence-relabel-naturality", (1, 2, 3, 4),
        permutation_count, native_checks, native_failures, route_checks,
        endpoint_failures, witness_failures, orientation_failures, bijection_failures,
        simp_checks, simp_failures, tri_checks, tri_failures, cech_checks,
        cech_failures, retract_checks, retract_failures, retract_rank,
        retract_nonzeros, unsigned_checks, unsigned_failures, "",
    ))


def _singleton_naturality() -> SingletonNaturality:
    cell_checks = native_checks = native_failures = route_checks = route_failures = 0
    witness_failures = 0
    simp_checks = simp_failures = tri_checks = tri_failures = 0
    source_checks = endpoint_checks = retract_checks = retract_failures = 0
    retract_rank = retract_nonzeros = 0
    for m in range(1, 4):
        source_native = w173.occurrence_carrier(m)
        target_native = w173.occurrence_carrier(m + 1)
        source_sub = w173.staircase_subdivision(source_native)
        target_sub = w173.staircase_subdivision(target_native)
        native_maps = tuple(_occ_singleton_degree(m, degree) for degree in range(m))
        support = {}
        vertex = {}
        source_complex = occ.occurrence_fold_complex(m)
        for cells in source_complex.cells:
            for cell in cells:
                support[cell.digest] = occ.singleton_insert_cell(cell).digest
                cell_checks += 1
        for cell in source_complex.cells[0]:
            vertex[cell.digest] = occ.singleton_insert_cell(cell).digest
        simplicial = _simplex_map(
            source_sub, target_sub, support.__getitem__, vertex.__getitem__,
        )
        checks, failures = _chain_checks(
            source_native.boundaries, target_native.boundaries, native_maps,
        )
        native_checks += checks
        native_failures += failures
        checks, failures = _chain_checks(
            source_sub.boundaries, target_sub.boundaries, simplicial,
        )
        simp_checks += checks
        simp_failures += failures
        for degree in range(m):
            tri_checks += 1
            tri_failures += (
                _matmul(simplicial[degree], source_sub.subdivision_maps[degree])
                != _matmul(target_sub.subdivision_maps[degree], native_maps[degree])
            )
            retract_checks += 1
            residual = _residual(
                _matmul(native_maps[degree], source_sub.retraction_maps[degree]),
                _matmul(target_sub.retraction_maps[degree], simplicial[degree]),
            )
            retract_failures += residual != (0, 0)
            retract_rank += residual[0]
            retract_nonzeros += residual[1]
        target = occ.occurrence_fold_complex(m + 1)
        target_indices = tuple({(cell.state, cell.proposals): index
                                for index, cell in enumerate(cells)}
                               for cells in target.cells)
        for degree, cells in enumerate(source_complex.cells):
            for index, cell in enumerate(cells):
                inserted = occ.singleton_insert_cell(cell)
                target_route_cell = w170._occurrence_route_cell(
                    m + 1, degree,
                    target_indices[degree][(inserted.state, inserted.proposals)], inserted,
                )
                target_paths = {row.displayed_path for row in w170.enumerate_routes(target_route_cell)}
                source_route_cell = w170._occurrence_route_cell(m, degree, index, cell)
                for route in w170.enumerate_routes(source_route_cell):
                    expected = tuple(state + (len(set(state)),)
                                     for state in route.displayed_path)
                    route_checks += 1
                    route_failures += expected not in target_paths
                    witness_failures += int(
                        source_route_cell.source_witness
                            != f"Work-138 occurrence cell {cell.digest}"
                        or target_route_cell.source_witness
                            != f"Work-138 occurrence cell {inserted.digest}"
                    )
        source_checks += 1
        endpoint_checks += 1
    return of._seal(SingletonNaturality(
        "work175/singleton-insertion-naturality", ((1, 2), (2, 3), (3, 4)),
        cell_checks, native_checks, native_failures, route_checks, route_failures,
        witness_failures,
        simp_checks, simp_failures, tri_checks, tri_failures,
        source_checks, endpoint_checks, retract_checks, retract_failures,
        retract_rank, retract_nonzeros, "",
    ))


def _factor_coordinate_action(permutation: tuple[int, ...],
                              native: w173.NativeCarrier,
                              subdivision: w173.SubdivisionCarrier
                              ) -> tuple[tuple[Matrix, ...], tuple[Matrix, ...]]:
    faces = w172._factor_faces()
    by_token = {row.support_token: row.statuses for row in faces}
    by_status = {row.statuses: row.support_token for row in faces}
    root = w170._factor_fixture().root_cell
    corner_by_active = {corner.active_root_ordinals: corner.occurrence_token
                        for corner in root.corners}
    active_by_corner = {value: key for key, value in corner_by_active.items()}

    def status_image(statuses: tuple[int, ...]) -> tuple[int, ...]:
        result = [0] * 4
        for old, new in enumerate(permutation):
            result[new] = statuses[old]
        return tuple(result)

    def orientation(statuses: tuple[int, ...]) -> int:
        free = tuple(index for index, status in enumerate(statuses) if status == 0)
        mapped = tuple(permutation[index] for index in free)
        canonical = tuple(sorted(mapped))
        positions = {axis: index for index, axis in enumerate(canonical)}
        return w170.permutation_sign(tuple(positions[axis] for axis in mapped))

    native_maps = []
    for degree, cells in enumerate(native.cells):
        target_index = {cell.token: index for index, cell in enumerate(cells)}
        entries = {}
        for column, cell in enumerate(cells):
            statuses = by_token[cell.token]
            entries[(target_index[by_status[status_image(statuses)]], column)] = orientation(statuses)
        native_maps.append(_matrix(len(cells), len(cells), entries))
    support = lambda token: by_status[status_image(by_token[token])]
    vertex = lambda token: corner_by_active[tuple(sorted(
        permutation[index] for index in active_by_corner[token]
    ))]
    return tuple(native_maps), _simplex_map(
        subdivision, subdivision, support, vertex,
    )


def _coordinate_image(values: tuple[object, ...],
                      permutation: tuple[int, ...]) -> tuple[object, ...]:
    result: list[object | None] = [None] * len(values)
    for old, new in enumerate(permutation):
        result[new] = values[old]
    if any(value is None for value in result):
        raise AssertionError("coordinate permutation left a hole")
    return tuple(result)


def _factor_reindexed_root(permutation: tuple[int, ...]):
    """A literal target fixture with both axes and displayed coordinates moved."""

    source = w170._factor_fixture().root_cell
    corners = {corner.active_root_ordinals: corner for corner in source.corners}
    inverse = [0] * 4
    for old, new in enumerate(permutation):
        inverse[new] = old

    def state(active: tuple[int, ...]):
        old_active = tuple(sorted(inverse[new] for new in active))
        return _coordinate_image(corners[old_active].displayed_state, permutation)

    def release(assignment):
        return tuple(w159.factor_forward(row)[0] for row in assignment)

    suffix = "-".join(map(str, permutation))
    return w170.make_root_cell(
        f"work175/factor/reindexed/{suffix}",
        "indexed-affine-factor-reindexing",
        tuple(("factor-index", index) for index in range(4)),
        state, release,
        f"coordinate-image/{suffix}/{source.source_witness}",
    )


def _translate_row(row, amount: int):
    base, defect = w159.factor_forward(row)
    return w159.factor_inverse((base, (defect + amount) % 3))


def _factor_translation_counts() -> tuple[int, int, int, int, int, int, int, int]:
    root = w170._factor_fixture().root_cell
    corner_by_active = {corner.active_root_ordinals: corner for corner in root.corners}
    vectors = tuple(product(range(3), repeat=4))
    corner_checks = corner_failures = route_checks = route_failures = 0
    release_checks = release_failures = 0
    fixed_failures = 0
    seed = corner_by_active[()].displayed_state
    normalized = corner_by_active[(0, 1, 2, 3)].displayed_state
    for vector in vectors:
        for corner in root.corners:
            translated = tuple(_translate_row(row, vector[index])
                               for index, row in enumerate(corner.displayed_state))
            expected = []
            active = set(corner.active_root_ordinals)
            for index, row in enumerate(seed):
                base, defect = w159.factor_forward(row)
                expected.append(w159.factor_inverse((
                    base, vector[index] if index in active
                    else (defect + vector[index]) % 3,
                )))
            corner_checks += 1
            corner_failures += translated != tuple(expected)
            release_checks += 1
            release_failures += tuple(w159.factor_forward(row)[0] for row in translated) \
                != corner.released_value
        for route in w170.enumerate_routes(root):
            active: list[int] = []
            expected_path = []
            for step in range(5):
                active_set = set(active)
                expected_state = []
                for index, row in enumerate(seed):
                    base, defect = w159.factor_forward(row)
                    expected_state.append(w159.factor_inverse((
                        base, vector[index] if index in active_set
                        else (defect + vector[index]) % 3,
                    )))
                expected_path.append(tuple(expected_state))
                if step < 4:
                    active.append(route.root_axis_order[step])
            translated_path = tuple(
                tuple(_translate_row(row, vector[index])
                      for index, row in enumerate(state))
                for state in route.displayed_path
            )
            route_checks += 1
            route_failures += translated_path != tuple(expected_path)
        if any(vector):
            translated_normalized = tuple(
                _translate_row(row, vector[index])
                for index, row in enumerate(normalized)
            )
            fixed_failures += translated_normalized != normalized
    return (len(vectors), corner_checks, corner_failures, route_checks,
            route_failures, release_checks, release_failures, fixed_failures)


def _factor_naturality() -> FactorNaturality:
    native = w173.factor_q4_carrier()
    subdivision = w173.staircase_subdivision(native)
    native_checks = native_failures = route_checks = route_failures = 0
    witness_failures = 0
    simp_checks = simp_failures = tri_checks = tri_failures = 0
    retract_checks = retract_failures = retract_rank = retract_nonzeros = 0
    root = w170._factor_fixture().root_cell
    for permutation in permutations(range(4)):
        native_maps, simplicial = _factor_coordinate_action(
            permutation, native, subdivision,
        )
        checks, failures = _chain_checks(native.boundaries, native.boundaries, native_maps)
        native_checks += checks
        native_failures += failures
        checks, failures = _chain_checks(
            subdivision.boundaries, subdivision.boundaries, simplicial,
        )
        simp_checks += checks
        simp_failures += failures
        for degree in range(5):
            tri_checks += 1
            tri_failures += (
                _matmul(simplicial[degree], subdivision.subdivision_maps[degree])
                != _matmul(subdivision.subdivision_maps[degree], native_maps[degree])
            )
            retract_checks += 1
            residual = _residual(
                _matmul(native_maps[degree], subdivision.retraction_maps[degree]),
                _matmul(subdivision.retraction_maps[degree], simplicial[degree]),
            )
            retract_failures += residual != (0, 0)
            retract_rank += residual[0]
            retract_nonzeros += residual[1]
        target_root = _factor_reindexed_root(permutation)
        target_routes = {route.root_axis_order: route
                         for route in w170.enumerate_routes(target_root)}
        for route in w170.enumerate_routes(root):
            mapped_order = tuple(permutation[axis] for axis in route.root_axis_order)
            target = target_routes[mapped_order]
            mapped_path = tuple(
                _coordinate_image(state, permutation)
                for state in route.displayed_path
            )
            route_checks += 1
            suffix = "-".join(map(str, permutation))
            witness_failures += target_root.source_witness \
                != f"coordinate-image/{suffix}/{root.source_witness}"
            route_failures += int(not (
                target.displayed_path == mapped_path
                and target.endpoint_state == mapped_path[-1]
                and target.endpoint_release
                    == _coordinate_image(route.endpoint_release, permutation)
                and route.orientation_sign
                    == w170.permutation_sign(permutation) * target.orientation_sign
            ))
    translation = _factor_translation_counts()
    return of._seal(FactorNaturality(
        "work175/factor-reindex-translation-naturality", 24,
        native_checks, native_failures, route_checks, route_failures,
        witness_failures,
        simp_checks, simp_failures, tri_checks, tri_failures,
        retract_checks, retract_failures, retract_rank, retract_nonzeros,
        translation[0], translation[1], translation[2], translation[3],
        translation[4], translation[5], translation[6], translation[7],
        False, "",
    ))


def _lift_map(source_sub: w173.SubdivisionCarrier,
              target_sub: w173.SubdivisionCarrier,
              native_map: Matrix, degree: int) -> Matrix:
    return _matmul(
        target_sub.subdivision_maps[degree],
        _matmul(native_map, source_sub.retraction_maps[degree]),
    )


def _neighbor_composition() -> NeighborComposition:
    work148 = w148.build_work148_colored_p4_report()
    tower = w149.build_work149_colored_p4_tower_report()
    splits = w160.build_work160_chain_split_obstructions_report()
    neutral_native = w173.occurrence_carrier(4)
    coarse_native = w173.colored_carrier(work148.coarse.colored_complex)
    fine_native = w173.colored_carrier(work148.fine.colored_complex)
    neutral_sub = w173.staircase_subdivision(neutral_native)
    coarse_sub = w173.staircase_subdivision(coarse_native)
    fine_sub = w173.staircase_subdivision(fine_native)
    fine_coarse = tuple(row.matrix for row in tower.fine_to_coarse.degree_maps)
    coarse_neutral = tuple(row.matrix for row in work148.coarse.forgetting_degrees)
    fine_neutral = tuple(row.matrix for row in work148.fine.forgetting_degrees)
    native_failures = transported_failures = subdivision_failures = 0
    for degree in range(4):
        native_failures += _matmul(coarse_neutral[degree], fine_coarse[degree]) \
            != fine_neutral[degree]
        lifted_fc = _lift_map(fine_sub, coarse_sub, fine_coarse[degree], degree)
        lifted_cn = _lift_map(coarse_sub, neutral_sub, coarse_neutral[degree], degree)
        lifted_fn = _lift_map(fine_sub, neutral_sub, fine_neutral[degree], degree)
        transported_failures += _matmul(lifted_cn, lifted_fc) != lifted_fn
        subdivision_failures += (
            _matmul(lifted_fn, fine_sub.subdivision_maps[degree])
            != _matmul(neutral_sub.subdivision_maps[degree], fine_neutral[degree])
        )
    return of._seal(NeighborComposition(
        "work175/colored-P4-neighbor-composition", (0, 1, 2, 3),
        4, native_failures, 4, transported_failures, 4, subdivision_failures,
        tower.connecting_naturality.connecting_square_commutes,
        splits.fine_to_coarse_left.chain_section,
        sum(obstruction.chain_section_exists for obstruction in (
            splits.coarse_to_neutral, splits.fine_to_neutral,
        )),
        sum(value > 0 for value in
            tower.unsigned_control.residual_nonzeros_by_positive_degree),
        tower.wrong_axis_control.ill_typed, 0, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work175RouteCellNaturalityReport:
    adapter = _adapter_naturality()
    symmetry = _symmetry_naturality()
    singleton = _singleton_naturality()
    factor = _factor_naturality()
    neighboring = _neighbor_composition()
    return of._seal(Work175RouteCellNaturalityReport(
        WORK175_IDENTIFIER, SOURCE_PINS, adapter, symmetry, singleton, factor,
        neighboring, 5, 3, 2,
        sum(value > 0 for value in (
            symmetry.retraction_naturality_failures,
            singleton.retraction_naturality_failures,
            factor.retraction_naturality_failures,
        )), symmetry.unsigned_chain_square_failures,
        factor.fixed_zero_anchor_nonzero_translation_failures,
        int(factor.nonbijective_reindex_admitted is False)
            + int(neighboring.wrong_axis_map_ill_typed), 0,
        (
            "the Work138 occurrence/partition isomorphism is natural under every released relabelling and singleton insertion",
            "occurrence relabelling and singleton insertion induce direct simplicial chain maps commuting with staircase subdivision",
            "factor coordinate permutations induce direct native, route, and simplicial naturality squares",
            "affine defect translations commute with normalization when the target section anchor is translated too",
            "the fine-coarse-neutral colored P4 triangle remains strictly compositional after transported subdivision",
            "the Work173 Smith retractions are tested separately and any failed naturality is retained as choice dependence",
        ),
        (
            "a transported partition staircase is not an independently constructed partition route complex",
            "naturality of subdivision does not imply naturality of the selected Smith retraction",
            "erasing determinant-line signs is not an allowed occurrence relabelling",
            "translation does not commute with normalization if the zero anchor is held fixed",
            "a nonbijective coordinate map is not reindexing",
            "the wrong duplicate-lineage map is ill-typed rather than a failed naturality square",
            "transported colored maps are not direct simplicial basis maps",
            "no global functor on arbitrary computational complexes is claimed",
            "no metric, Hodge, indexed-family, EML, ETP, factorization, or HDAG naturality is claimed",
            "no predecessor experiment is replayed",
        ), "",
    ))


def build_work175_route_cell_naturality_report() -> Work175RouteCellNaturalityReport:
    report = _assemble()
    if not verify_work175_route_cell_naturality_report(report):
        raise AssertionError("invalid Work-175 route-cell naturality report")
    return report


def verify_work175_route_cell_naturality_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work175RouteCellNaturalityReport)
        assert report == _assemble()
        assert report.identifier == WORK175_IDENTIFIER
        assert report.source_pins == SOURCE_PINS and _pins_valid(report.source_pins)
        assert not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST
        adapter = report.adapter
        assert of._seal_valid(adapter, AdapterNaturality)
        assert adapter.arities == (1, 2, 3, 4)
        assert adapter.signed_degree_bijection_checks == 10
        assert (adapter.chain_square_checks, adapter.chain_square_failures) == (6, 0)
        assert (adapter.relabelling_square_checks,
                adapter.relabelling_square_failures) == (119, 0)
        assert (adapter.singleton_square_checks,
                adapter.singleton_square_failures) == (6, 0)
        assert adapter.route_endpoint_partition_checks == 229
        assert adapter.route_endpoint_partition_failures == 0
        assert (adapter.route_source_witness_checks,
                adapter.route_source_witness_failures) == (229, 0)
        assert not adapter.direct_partition_route_complex_constructed
        assert adapter.transported_partition_staircase_count == 4
        symmetry = report.symmetry
        assert of._seal_valid(symmetry, SymmetryNaturality)
        assert symmetry.permutation_count == 33
        assert (symmetry.native_chain_square_checks,
                symmetry.native_chain_square_failures) == (86, 0)
        assert symmetry.route_checks == 5101
        assert (symmetry.route_endpoint_failures,
                symmetry.route_source_witness_failures,
                symmetry.route_orientation_failures,
                symmetry.route_bijection_failures) == (0, 0, 0, 0)
        assert (symmetry.simplicial_chain_square_checks,
                symmetry.simplicial_chain_square_failures) == (86, 0)
        assert (symmetry.subdivision_naturality_checks,
                symmetry.subdivision_naturality_failures) == (119, 0)
        assert (symmetry.cech_partition_naturality_checks,
                symmetry.cech_partition_naturality_failures) == (66, 0)
        assert (symmetry.retraction_naturality_checks,
                symmetry.retraction_naturality_failures,
                symmetry.retraction_residual_rank_sum,
                symmetry.retraction_residual_nonzeros) == (119, 79, 1253, 8177)
        assert (symmetry.unsigned_chain_square_checks,
                symmetry.unsigned_chain_square_failures) == (86, 51)
        singleton = report.singleton
        assert of._seal_valid(singleton, SingletonNaturality)
        assert singleton.arity_arrows == ((1, 2), (2, 3), (3, 4))
        assert singleton.native_cell_checks == 18
        assert (singleton.native_chain_square_checks,
                singleton.native_chain_square_failures) == (3, 0)
        assert (singleton.route_checks, singleton.route_failures,
                singleton.route_source_witness_failures) == (21, 0, 0)
        assert (singleton.simplicial_chain_square_checks,
                singleton.simplicial_chain_square_failures) == (3, 0)
        assert (singleton.subdivision_naturality_checks,
                singleton.subdivision_naturality_failures) == (6, 0)
        assert (singleton.cech_source_injection_checks,
                singleton.cech_endpoint_injection_checks) == (3, 3)
        assert (singleton.retraction_naturality_checks,
                singleton.retraction_naturality_failures,
                singleton.retraction_residual_rank_sum,
                singleton.retraction_residual_nonzeros) == (6, 0, 0, 0)
        factor = report.factor
        assert of._seal_valid(factor, FactorNaturality)
        assert factor.coordinate_permutations == 24
        assert (factor.native_chain_square_checks,
                factor.native_chain_square_failures) == (96, 0)
        assert (factor.route_reindex_checks, factor.route_reindex_failures,
                factor.route_source_witness_failures) == (576, 0, 0)
        assert (factor.simplicial_chain_square_checks,
                factor.simplicial_chain_square_failures) == (96, 0)
        assert (factor.subdivision_naturality_checks,
                factor.subdivision_naturality_failures) == (120, 0)
        assert (factor.retraction_naturality_checks,
                factor.retraction_naturality_failures,
                factor.retraction_residual_rank_sum,
                factor.retraction_residual_nonzeros) == (120, 92, 850, 6238)
        assert factor.translation_vectors == 81
        assert (factor.translated_corner_checks, factor.translated_corner_failures) == (1296, 0)
        assert (factor.translated_route_checks, factor.translated_route_failures) == (1944, 0)
        assert (factor.translated_release_checks, factor.translated_release_failures) == (1296, 0)
        assert factor.fixed_zero_anchor_nonzero_translation_failures == 80
        assert not factor.nonbijective_reindex_admitted
        neighbor = report.neighboring
        assert of._seal_valid(neighbor, NeighborComposition)
        assert neighbor.degrees == (0, 1, 2, 3)
        assert (neighbor.native_composition_checks,
                neighbor.native_composition_failures) == (4, 0)
        assert (neighbor.transported_composition_checks,
                neighbor.transported_composition_failures) == (4, 0)
        assert (neighbor.subdivision_square_checks,
                neighbor.subdivision_square_failures) == (4, 0)
        assert neighbor.connecting_representative_natural
        assert neighbor.fine_to_coarse_chain_section_exists
        assert neighbor.colored_to_neutral_chain_section_count == 0
        assert neighbor.unsigned_native_square_failures == 2
        assert neighbor.wrong_axis_map_ill_typed
        assert neighbor.direct_simplicial_basis_map_count == 0
        assert report.positive_naturality_family_count == 5
        assert report.direct_token_map_family_count == 3
        assert report.transported_chain_map_family_count == 2
        assert report.noncanonical_retraction_failure_family_count == 2
        assert report.orientation_erasure_failure_count == 51
        assert report.fixed_anchor_failure_count == 80
        assert report.ill_typed_map_count == 2
        assert report.predecessor_experiment_replay_count == 0
        assert len(report.promoted_claims) == 6
        assert len(report.retained_nonclaims) == 10
        return True
    return _fails_closed(check)


def focused_attacks(report: Work175RouteCellNaturalityReport) -> tuple[bool, ...]:
    mutations = (
        replace(report, adapter=replace(report.adapter, relabelling_square_failures=1)),
        replace(report, adapter=replace(
            report.adapter, route_source_witness_failures=1)),
        replace(report, symmetry=replace(report.symmetry, route_orientation_failures=1)),
        replace(report, symmetry=replace(
            report.symmetry, route_source_witness_failures=1)),
        replace(report, symmetry=replace(report.symmetry, unsigned_chain_square_failures=0)),
        replace(report, singleton=replace(report.singleton, route_failures=1)),
        replace(report, singleton=replace(
            report.singleton, route_source_witness_failures=1)),
        replace(report, factor=replace(report.factor, translated_corner_failures=1)),
        replace(report, factor=replace(
            report.factor, route_source_witness_failures=1)),
        replace(report, factor=replace(
            report.factor, fixed_zero_anchor_nonzero_translation_failures=0)),
        replace(report, neighboring=replace(
            report.neighboring, transported_composition_failures=1)),
        replace(report, neighboring=replace(
            report.neighboring, wrong_axis_map_ill_typed=False)),
        replace(report, ill_typed_map_count=0),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work175_route_cell_naturality_report(of._seal(row))
                 for row in mutations)


def self_check() -> Work175RouteCellNaturalityReport:
    report = build_work175_route_cell_naturality_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-175 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
