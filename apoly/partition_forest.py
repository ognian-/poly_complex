"""Reference partition--forest complexes over the integers.

This module implements the mathematical carrier from the Paper-3 preview
directly: a cell is a set partition together with an oriented simple forest on
its blocks.  It does not import the operational occurrence-history builder.

Orientations are determinant-line orientations of the forest edges.  After a
contraction, block normalization can reorder surviving edges; the transport
parity is therefore part of the contraction face coefficient.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, permutations
from typing import Callable, Iterable

from . import integral_chain as ic
from . import operation_fold as of


__all__ = [
    "Block", "BlockEdge", "Partition", "PartitionForestCell",
    "PartitionForestComplex", "canonical_partition", "set_partitions",
    "partition_forest_complex", "partition_forest_complex_valid",
    "cell_boundary", "relabel_cell", "singleton_insert_cell",
    "naive_square_nonzero_entries", "permutation_action_matrix",
]


Block = tuple[int, ...]
BlockEdge = tuple[Block, Block]
Partition = tuple[Block, ...]
Matrix = ic.Matrix


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


@dataclass(frozen=True, slots=True)
class PartitionForestCell:
    m: int
    degree: int
    partition: Partition
    forest: tuple[BlockEdge, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PartitionForestComplex:
    identifier: str
    m: int
    cells: tuple[tuple[PartitionForestCell, ...], ...]
    chain_ranks: tuple[int, ...]
    boundaries: tuple[Matrix, ...]
    chain_certificate: ic.IntegralChainCertificate
    symmetric_action_checked: bool
    singleton_insertion_checked: bool
    digest: str


def canonical_partition(blocks: Iterable[Iterable[int]], m: int) -> Partition:
    result = tuple(sorted(
        (tuple(sorted(block)) for block in blocks), key=lambda block: block[0],
    ))
    if (
        type(m) is not int or m < 1 or not result
        or any(not block or len(set(block)) != len(block) for block in result)
        or tuple(sorted(item for block in result for item in block)) != tuple(range(m))
    ):
        raise ValueError("blocks do not form a partition of [m]")
    return result


@lru_cache(maxsize=None)
def set_partitions(m: int) -> tuple[Partition, ...]:
    """Recursive set-partition reference enumeration."""

    if type(m) is not int or m < 1:
        raise ValueError("m must be positive")
    rows: set[Partition] = {((0,),)}
    for item in range(1, m):
        next_rows: set[Partition] = set()
        for partition in rows:
            next_rows.add(canonical_partition(partition + ((item,),), item + 1))
            for index in range(len(partition)):
                blocks = list(partition)
                blocks[index] = blocks[index] + (item,)
                next_rows.add(canonical_partition(blocks, item + 1))
        rows = next_rows
    return tuple(sorted(rows))


def _index_forest(edges: tuple[tuple[int, int], ...], block_count: int) -> bool:
    parent = list(range(block_count))

    def root(item: int) -> int:
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    for left, right in edges:
        left_root, right_root = root(left), root(right)
        if left_root == right_root:
            return False
        parent[right_root] = left_root
    return True


def _forest_edges(partition: Partition, degree: int) -> tuple[tuple[BlockEdge, ...], ...]:
    possible = tuple(combinations(range(len(partition)), 2))
    return tuple(
        tuple((partition[left], partition[right]) for left, right in chosen)
        for chosen in combinations(possible, degree)
        if _index_forest(chosen, len(partition))
    )


def _cell(m: int, partition: Partition, forest: tuple[BlockEdge, ...]) -> PartitionForestCell:
    result = of._seal(PartitionForestCell(m, len(forest), partition, forest, ""))
    return result


def _edge(left: Block, right: Block) -> BlockEdge:
    return (left, right) if left < right else (right, left)


def _permutation_sign(sequence: tuple[BlockEdge, ...], canonical: tuple[BlockEdge, ...]) -> int:
    if set(sequence) != set(canonical) or len(sequence) != len(canonical):
        raise ValueError("orientation transport is not a permutation")
    positions = {edge: index for index, edge in enumerate(canonical)}
    word = tuple(positions[edge] for edge in sequence)
    inversions = sum(word[left] > word[right]
                     for left in range(len(word))
                     for right in range(left + 1, len(word)))
    return -1 if inversions % 2 else 1


def _delete(cell: PartitionForestCell, index: int) -> PartitionForestCell:
    return _cell(cell.m, cell.partition,
                 cell.forest[:index] + cell.forest[index + 1:])


def _contract(
    cell: PartitionForestCell, index: int, *, transport_orientation: bool,
) -> tuple[PartitionForestCell, int]:
    left, right = cell.forest[index]
    union = tuple(sorted(left + right))
    partition = canonical_partition(
        tuple(block for block in cell.partition if block not in (left, right))
        + (union,), cell.m,
    )

    def image(block: Block) -> Block:
        return union if block in (left, right) else block

    inherited = tuple(
        _edge(image(source), image(target))
        for position, (source, target) in enumerate(cell.forest)
        if position != index
    )
    canonical = tuple(sorted(inherited))
    sign = _permutation_sign(inherited, canonical) if transport_orientation else 1
    return _cell(cell.m, partition, canonical), sign


def cell_boundary(
    cell: PartitionForestCell, *, transport_orientation: bool = True,
) -> tuple[tuple[PartitionForestCell, int], ...]:
    terms: dict[tuple[Partition, tuple[BlockEdge, ...]], int] = {}
    for index in range(cell.degree):
        alternating = -1 if index % 2 else 1
        contracted, transport = _contract(
            cell, index, transport_orientation=transport_orientation,
        )
        deleted = _delete(cell, index)
        for target, coefficient in (
            (contracted, alternating * transport),
            (deleted, -alternating),
        ):
            key = (target.partition, target.forest)
            terms[key] = terms.get(key, 0) + coefficient
    return tuple(
        (_cell(cell.m, partition, forest), coefficient)
        for (partition, forest), coefficient in sorted(terms.items())
        if coefficient
    )


def _basis(m: int) -> tuple[tuple[PartitionForestCell, ...], ...]:
    by_degree: list[list[PartitionForestCell]] = [[] for _ in range(m)]
    for partition in set_partitions(m):
        for degree in range(len(partition)):
            by_degree[degree].extend(
                _cell(m, partition, forest)
                for forest in _forest_edges(partition, degree)
            )
    return tuple(tuple(sorted(rows, key=lambda cell: (cell.partition, cell.forest)))
                 for rows in by_degree)


def _boundary_matrix(
    lower: tuple[PartitionForestCell, ...], upper: tuple[PartitionForestCell, ...],
    *, transport_orientation: bool,
) -> Matrix:
    index = {(cell.partition, cell.forest): row for row, cell in enumerate(lower)}
    entries = [[0] * len(upper) for _ in lower]
    for column, cell in enumerate(upper):
        for target, coefficient in cell_boundary(
            cell, transport_orientation=transport_orientation,
        ):
            entries[index[(target.partition, target.forest)]][column] += coefficient
    return tuple(tuple(row) for row in entries)


def relabel_cell(
    cell: PartitionForestCell, permutation: tuple[int, ...],
) -> tuple[PartitionForestCell, int]:
    if tuple(sorted(permutation)) != tuple(range(cell.m)):
        raise ValueError("not a permutation of [m]")

    def block_image(block: Block) -> Block:
        return tuple(sorted(permutation[item] for item in block))

    partition = canonical_partition((block_image(block) for block in cell.partition), cell.m)
    inherited = tuple(
        _edge(block_image(left), block_image(right)) for left, right in cell.forest
    )
    canonical = tuple(sorted(inherited))
    return _cell(cell.m, partition, canonical), _permutation_sign(inherited, canonical)


def singleton_insert_cell(cell: PartitionForestCell) -> PartitionForestCell:
    partition = canonical_partition(cell.partition + ((cell.m,),), cell.m + 1)
    return _cell(cell.m + 1, partition, cell.forest)


def _signed_basis_matrix(
    source: tuple[PartitionForestCell, ...], target: tuple[PartitionForestCell, ...],
    images: Iterable[tuple[PartitionForestCell, int]],
) -> Matrix:
    target_index = {(cell.partition, cell.forest): index
                    for index, cell in enumerate(target)}
    entries = [[0] * len(source) for _ in target]
    for column, (cell, sign) in enumerate(images):
        entries[target_index[(cell.partition, cell.forest)]][column] = sign
    return tuple(tuple(row) for row in entries)


def permutation_action_matrix(
    complex_: PartitionForestComplex, degree: int, permutation: tuple[int, ...],
) -> Matrix:
    basis = complex_.cells[degree]
    return _signed_basis_matrix(
        basis, basis, (relabel_cell(cell, permutation) for cell in basis),
    )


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


def _symmetric_action_checked(
    cells: tuple[tuple[PartitionForestCell, ...], ...], boundaries: tuple[Matrix, ...],
    m: int,
) -> bool:
    shell = PartitionForestComplex("shell", m, cells, tuple(map(len, cells)),
                                   boundaries, None, False, False, "")  # type: ignore[arg-type]
    group = tuple(permutations(range(m)))
    identity = tuple(range(m))
    for degree_cells in cells:
        for cell in degree_cells:
            fixed, fixed_sign = relabel_cell(cell, identity)
            if fixed != cell or fixed_sign != 1:
                return False
            for first in group:
                intermediate, first_sign = relabel_cell(cell, first)
                for second in group:
                    iterated, second_sign = relabel_cell(intermediate, second)
                    composite = tuple(second[first[item]] for item in range(m))
                    direct, direct_sign = relabel_cell(cell, composite)
                    if iterated != direct or first_sign * second_sign != direct_sign:
                        return False
    for permutation in group:
        actions = tuple(permutation_action_matrix(shell, degree, permutation)
                        for degree in range(m))
        for degree, boundary in enumerate(boundaries, start=1):
            if _matmul(actions[degree - 1], boundary) != _matmul(boundary, actions[degree]):
                return False
    return True


def _singleton_checked(
    cells: tuple[tuple[PartitionForestCell, ...], ...],
    boundaries: tuple[Matrix, ...], m: int,
) -> bool:
    if m == 1:
        return True
    previous = _basis(m - 1)
    previous_boundaries = tuple(
        _boundary_matrix(previous[degree - 1], previous[degree],
                         transport_orientation=True)
        for degree in range(1, m - 1)
    )
    maps = tuple(_signed_basis_matrix(
        previous[degree], cells[degree],
        ((singleton_insert_cell(cell), 1) for cell in previous[degree]),
    ) for degree in range(m - 1))
    chain_map = all(
        _matmul(maps[degree - 1], previous_boundaries[degree - 1])
            == _matmul(boundaries[degree - 1], maps[degree])
        for degree in range(1, m - 1)
    )
    equivariant = all(
        (lambda left, right: left == right)(
            (lambda image: (singleton_insert_cell(image[0]), image[1]))(
                relabel_cell(cell, permutation)
            ),
            relabel_cell(singleton_insert_cell(cell), permutation + (m - 1,)),
        )
        for degree_cells in previous
        for cell in degree_cells
        for permutation in permutations(range(m - 1))
    )
    return chain_map and equivariant


@lru_cache(maxsize=4)
def _assemble(m: int) -> PartitionForestComplex:
    if not 1 <= m <= 4:
        raise ValueError("the released partition--forest census is m=1..4")
    cells = _basis(m)
    ranks = tuple(map(len, cells))
    boundaries = tuple(
        _boundary_matrix(cells[degree - 1], cells[degree],
                         transport_orientation=True)
        for degree in range(1, m)
    )
    certificate = ic.build_integral_chain_certificate(
        f"partition-forest/P{m}", ranks, boundaries,
    )
    return of._seal(PartitionForestComplex(
        f"partition-forest/P{m}/v1", m, cells, ranks, boundaries, certificate,
        _symmetric_action_checked(cells, boundaries, m),
        _singleton_checked(cells, boundaries, m), "",
    ))


def partition_forest_complex(m: int) -> PartitionForestComplex:
    result = _assemble(m)
    if not partition_forest_complex_valid(result):
        raise AssertionError("invalid partition--forest complex")
    return result


def partition_forest_complex_valid(complex_: object) -> bool:
    def check() -> bool:
        return (
            of._seal_valid(complex_, PartitionForestComplex)
            and type(complex_.m) is int and 1 <= complex_.m <= 4
            and complex_ == _assemble(complex_.m)
            and complex_.chain_ranks == tuple(map(len, complex_.cells))
            and ic.integral_chain_certificate_valid(complex_.chain_certificate)
            and complex_.chain_certificate.boundaries == complex_.boundaries
            and complex_.chain_certificate.square_zero
            and type(complex_.symmetric_action_checked) is bool
            and complex_.symmetric_action_checked
            and type(complex_.singleton_insertion_checked) is bool
            and complex_.singleton_insertion_checked
        )
    return _fails_closed(check)


def naive_square_nonzero_entries(m: int) -> int:
    cells = _basis(m)
    boundaries = tuple(
        _boundary_matrix(cells[degree - 1], cells[degree],
                         transport_orientation=False)
        for degree in range(1, m)
    )
    return sum(
        value != 0
        for degree in range(1, len(boundaries))
        for row in _matmul(boundaries[degree - 1], boundaries[degree])
        for value in row
    )
