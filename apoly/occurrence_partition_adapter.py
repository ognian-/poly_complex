"""Exact adapter between operational occurrence folds and partition forests.

The two sides are constructed independently.  This module discovers the
comparison: a normalized occurrence state determines its blocks, and a
pending identification of two state labels determines an edge between the
corresponding blocks.  Exhaustive low-arity checks retain the stronger fact
that Boolean subset outcomes are equivalent to forest acyclicity.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, permutations
from typing import Callable, Iterable

from . import occurrence_fiber as occ
from . import operation_fold as of
from . import partition_forest as pf


__all__ = [
    "BooleanForestCertificate", "DegreeAdapter", "OccurrencePartitionAdapter",
    "state_partition", "cell_image", "occurrence_partition_adapter",
    "occurrence_partition_adapter_valid",
]


Matrix = tuple[tuple[int, ...], ...]


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


@dataclass(frozen=True, slots=True)
class BooleanForestCertificate:
    m: int
    state_count: int
    candidate_family_count: int
    boolean_family_count: int
    forest_family_count: int
    rejected_family_count: int
    equivalence_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DegreeAdapter:
    degree: int
    source_rank: int
    target_rank: int
    forward: Matrix
    inverse: Matrix
    signed_bijection_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrencePartitionAdapter:
    identifier: str
    m: int
    occurrence_digest: str
    partition_forest_digest: str
    boolean_forest: BooleanForestCertificate
    degrees: tuple[DegreeAdapter, ...]
    chain_intertwining_checked: bool
    symmetric_equivariance_checked: bool
    singleton_naturality_checked: bool
    digest: str


def state_partition(state: occ.OccurrenceState) -> pf.Partition:
    state = occ.normalize_state(state)
    return pf.canonical_partition(
        (
            tuple(position for position, value in enumerate(state) if value == label)
            for label in sorted(set(state))
        ),
        len(state),
    )


def _edge(left: pf.Block, right: pf.Block) -> pf.BlockEdge:
    return (left, right) if left < right else (right, left)


def _orientation_sign(
    inherited: tuple[pf.BlockEdge, ...], canonical: tuple[pf.BlockEdge, ...],
) -> int:
    if len(inherited) != len(canonical) or set(inherited) != set(canonical):
        raise ValueError("edge words are not permutations")
    position = {edge: index for index, edge in enumerate(canonical)}
    word = tuple(position[edge] for edge in inherited)
    inversions = sum(
        word[left] > word[right]
        for left in range(len(word))
        for right in range(left + 1, len(word))
    )
    return -1 if inversions % 2 else 1


def cell_image(cell: occ.OccurrenceFoldCell) -> tuple[pf.PartitionForestCell, int]:
    partition = state_partition(cell.state)
    blocks = {label: partition[label] for label in sorted(set(cell.state))}
    inherited = tuple(_edge(blocks[left], blocks[right])
                      for left, right in cell.proposals)
    canonical = tuple(sorted(inherited))
    return pf._cell(cell.m, partition, canonical), _orientation_sign(inherited, canonical)


def _is_forest(labels: tuple[int, ...], proposals: tuple[occ.Proposal, ...]) -> bool:
    parent = {label: label for label in labels}

    def root(label: int) -> int:
        while parent[label] != label:
            parent[label] = parent[parent[label]]
            label = parent[label]
        return label

    for left, right in proposals:
        left_root, right_root = root(left), root(right)
        if left_root == right_root:
            return False
        parent[right_root] = left_root
    return True


def _boolean_forest_certificate(m: int) -> BooleanForestCertificate:
    candidate_count = boolean_count = forest_count = 0
    equivalent = True
    for state in occ.reachable_states(m):
        labels = tuple(sorted(set(state)))
        possible = tuple(combinations(labels, 2))
        for degree in range(len(possible) + 1):
            for proposals in combinations(possible, degree):
                candidate_count += 1
                boolean = occ.boolean_independent(state, proposals)
                forest = _is_forest(labels, proposals)
                boolean_count += boolean
                forest_count += forest
                equivalent = equivalent and boolean == forest
    return of._seal(BooleanForestCertificate(
        m, len(occ.reachable_states(m)), candidate_count, boolean_count,
        forest_count, candidate_count - boolean_count, bool(equivalent), "",
    ))


def _transpose(matrix: Matrix) -> Matrix:
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0]) if matrix else 0))


def _matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if not right:
        return tuple(() for _ in left)
    return tuple(tuple(
        sum(left[row][middle] * right[middle][column]
            for middle in range(len(right)))
        for column in range(len(right[0]))
    ) for row in range(len(left)))


def _identity(size: int) -> Matrix:
    return tuple(tuple(int(row == column) for column in range(size))
                 for row in range(size))


def _degree_adapter(
    degree: int, source: tuple[occ.OccurrenceFoldCell, ...],
    target: tuple[pf.PartitionForestCell, ...],
) -> DegreeAdapter:
    target_index = {(cell.partition, cell.forest): row
                    for row, cell in enumerate(target)}
    forward_rows = [[0] * len(source) for _ in target]
    for column, source_cell in enumerate(source):
        target_cell, sign = cell_image(source_cell)
        forward_rows[target_index[(target_cell.partition, target_cell.forest)]][column] = sign
    forward = tuple(tuple(row) for row in forward_rows)
    inverse = _transpose(forward)
    signed = (
        len(source) == len(target)
        and all(sum(value != 0 for value in row) == 1 for row in forward)
        and all(sum(forward[row][column] != 0 for row in range(len(forward))) == 1
                for column in range(len(source)))
        and all(value in (-1, 0, 1) for row in forward for value in row)
        and _matmul(inverse, forward) == _identity(len(source))
        and _matmul(forward, inverse) == _identity(len(target))
    )
    return of._seal(DegreeAdapter(
        degree, len(source), len(target), forward, inverse, bool(signed), "",
    ))


def _singleton_natural(m: int, source: occ.OccurrenceFoldComplex) -> bool:
    if m == 1:
        return True
    previous = occ.occurrence_fold_complex(m - 1)
    return all(
        (lambda mapped, inserted_mapped: (
            pf.singleton_insert_cell(mapped[0]) == inserted_mapped[0]
            and mapped[1] == inserted_mapped[1]
        ))(
            cell_image(cell), cell_image(occ.singleton_insert_cell(cell)),
        )
        for degree in range(m - 1)
        for cell in previous.cells[degree]
    ) and source.singleton_insertion_checked


@lru_cache(maxsize=4)
def _assemble(m: int) -> OccurrencePartitionAdapter:
    if not 1 <= m <= 4:
        raise ValueError("the released adapter is m=1..4")
    source = occ.occurrence_fold_complex(m)
    target = pf.partition_forest_complex(m)
    degrees = tuple(
        _degree_adapter(degree, source.cells[degree], target.cells[degree])
        for degree in range(m)
    )
    chain = all(
        _matmul(target.boundaries[degree - 1], degrees[degree].forward)
        == _matmul(degrees[degree - 1].forward, source.boundaries[degree - 1])
        for degree in range(1, m)
    )
    equivariant = True
    for permutation in permutations(range(m)):
        for degree in range(m):
            source_action = occ.permutation_action_matrix(source, degree, permutation)
            target_action = pf.permutation_action_matrix(target, degree, permutation)
            equivariant = equivariant and (
                _matmul(target_action, degrees[degree].forward)
                == _matmul(degrees[degree].forward, source_action)
            )
    return of._seal(OccurrencePartitionAdapter(
        f"occurrence-partition/P{m}/v1", m, source.digest, target.digest,
        _boolean_forest_certificate(m), degrees, bool(chain), bool(equivariant),
        _singleton_natural(m, source), "",
    ))


def occurrence_partition_adapter(m: int) -> OccurrencePartitionAdapter:
    result = _assemble(m)
    if not occurrence_partition_adapter_valid(result):
        raise AssertionError("invalid occurrence--partition adapter")
    return result


def occurrence_partition_adapter_valid(adapter: object) -> bool:
    def check() -> bool:
        return (
            of._seal_valid(adapter, OccurrencePartitionAdapter)
            and type(adapter.m) is int and 1 <= adapter.m <= 4
            and adapter == _assemble(adapter.m)
            and of._seal_valid(adapter.boolean_forest, BooleanForestCertificate)
            and adapter.boolean_forest.equivalence_checked
            and adapter.boolean_forest.boolean_family_count
                == adapter.boolean_forest.forest_family_count
            and all(of._seal_valid(row, DegreeAdapter)
                    and row.signed_bijection_checked for row in adapter.degrees)
            and type(adapter.chain_intertwining_checked) is bool
            and adapter.chain_intertwining_checked
            and type(adapter.symmetric_equivariance_checked) is bool
            and adapter.symmetric_equivariance_checked
            and type(adapter.singleton_naturality_checked) is bool
            and adapter.singleton_naturality_checked
        )
    return _fails_closed(check)
