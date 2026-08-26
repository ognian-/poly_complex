"""Clean-room review of the neutral occurrence-fold comparison.

The reconstruction in this module uses only set partitions, finite edge
families, determinant-line orientations, and exact integer matrices.  It does
not import the production occurrence, partition--forest, adapter, or integral
chain modules while constructing its evidence.  :func:`review_public_artifacts`
performs the deliberately narrow comparison with their final public records.

The review keeps two independently described bases.  The reference basis is
a set partition with an oriented forest on its blocks.  The operational basis
is a normalized occurrence state with pending block-label identifications,
admitted when all execute/skip subsets have distinct quotient outcomes.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
from itertools import combinations, permutations
import json
from typing import Callable, Iterable, TypeVar


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_REVIEW_DIGEST", "SparseChain",
    "HomologyReview", "ArityReview", "DegreeMapReview", "AdapterReview",
    "TorsionReview", "NegativeControls", "CleanRoomOccurrenceFiberReview",
    "PublicArityComparison", "PublicArtifactComparison",
    "OccurrenceFiberReview", "build_clean_room_review",
    "review_public_artifacts", "build_occurrence_fiber_review",
    "verify_occurrence_fiber_review", "focused_attack_check", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work138-occurrence-fiber-clean-room-review/v1"
EXPECTED_REVIEW_DIGEST = (
    "9f29e4ffe8f61be5560f670cf5afa409b1ec7547a3870d03eae42f9d5f6f19dc"
)


Block = tuple[int, ...]
Partition = tuple[Block, ...]
BlockEdge = tuple[Block, Block]
Forest = tuple[BlockEdge, ...]
ForestCell = tuple[Partition, Forest]
State = tuple[int, ...]
Proposal = tuple[int, int]
OccurrenceCell = tuple[State, tuple[Proposal, ...]]
Matrix = tuple[tuple[int, ...], ...]

T = TypeVar("T")


def _digest(value: object) -> str:
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _seal(row: T) -> T:
    provisional = replace(row, digest="")
    return replace(
        provisional,
        digest=_digest((type(row).__name__, asdict(provisional))),
    )


def _sealed(row: object, expected: type) -> bool:
    return (
        type(row) is expected
        and type(row.digest) is str
        and len(row.digest) == 64
        and all(character in "0123456789abcdef" for character in row.digest)
        and row.digest
        == _digest((expected.__name__, asdict(replace(row, digest=""))))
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
class SparseChain:
    length: int
    entries: tuple[tuple[int, int], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class HomologyReview:
    degree: int
    chain_rank: int
    kernel_rank: int
    image_rank: int
    free_rank: int
    torsion: tuple[int, ...]
    smith_diagonal: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ArityReview:
    m: int
    partition_count: int
    candidate_family_count: int
    boolean_family_count: int
    forest_family_count: int
    rejected_family_count: int
    boolean_iff_forest: bool
    chain_ranks: tuple[int, ...]
    boundary_shapes: tuple[tuple[int, int], ...]
    boundary_nonzero_counts: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    square_zero: bool
    homology: tuple[HomologyReview, ...]
    symmetric_action_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DegreeMapReview:
    degree: int
    source_rank: int
    target_rank: int
    forward: Matrix
    inverse: Matrix
    nonzero_count: int
    signed_bijection: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AdapterReview:
    m: int
    degrees: tuple[DegreeMapReview, ...]
    chain_intertwining_checked: bool
    symmetric_equivariance_checked: bool
    symmetric_group_law_checked: bool
    singleton_naturality_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TorsionReview:
    m: int
    degree: int
    order: int
    smith_diagonal: tuple[int, ...]
    cycle_z: SparseChain
    filler_y: SparseChain
    cycle_coordinates: SparseChain
    smith_coordinates: SparseChain
    nonboundary_residue: int
    cycle_is_closed: bool
    twice_cycle_is_boundary: bool
    cycle_is_not_boundary: bool
    digest: str


@dataclass(frozen=True, slots=True)
class NegativeControls:
    triangle_outcomes: int
    triangle_boolean_corners: int
    triangle_rejected: bool
    duplicate_outcomes: int
    duplicate_boolean_corners: int
    duplicate_rejected: bool
    missing_square_boundary_terms: int
    missing_square_boundary_closed: bool
    missing_square_native_filler_claimed: bool
    transport_witness_forest: Forest
    transport_witness_contracted_edge: BlockEdge
    transport_witness_sign: int
    naive_p4_square_nonzero_entries: int
    transported_p4_square_nonzero_entries: int
    all_controls_sharp: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomOccurrenceFiberReview:
    identifier: str
    implementation_boundary: str
    forbidden_modules_imported: tuple[str, ...]
    arities: tuple[ArityReview, ...]
    adapters: tuple[AdapterReview, ...]
    p4_torsion: TorsionReview
    controls: NegativeControls
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicArityComparison:
    m: int
    partition_forest_identifier: str
    partition_forest_digest: str
    occurrence_identifier: str
    occurrence_digest: str
    adapter_identifier: str
    adapter_digest: str
    partition_cells_exact: bool
    partition_boundaries_exact: bool
    partition_integer_data_exact: bool
    occurrence_cells_exact: bool
    occurrence_boundaries_exact: bool
    occurrence_integer_data_exact: bool
    boolean_forest_census_exact: bool
    signed_adapter_exact: bool
    chain_intertwining_exact: bool
    symmetric_actions_exact: bool
    singleton_naturality_exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicArtifactComparison:
    module_boundary: tuple[str, ...]
    arities: tuple[PublicArityComparison, ...]
    p4_partition_torsion_witness_valid: bool
    p4_occurrence_torsion_witness_valid_after_adapter: bool
    p4_partition_torsion_witness_matches: bool
    naive_transport_control_exact: bool
    all_public_artifacts_match: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceFiberReview:
    identifier: str
    clean_room: CleanRoomOccurrenceFiberReview
    public_comparison: PublicArtifactComparison
    digest: str


@dataclass(frozen=True, slots=True)
class _ComplexData:
    m: int
    forest_cells: tuple[tuple[ForestCell, ...], ...]
    forest_boundaries: tuple[Matrix, ...]
    occurrence_cells: tuple[tuple[OccurrenceCell, ...], ...]
    occurrence_boundaries: tuple[Matrix, ...]
    homology: tuple[HomologyReview, ...]
    boundary_ranks: tuple[int, ...]
    review: ArityReview


def _canonical_partition(blocks: Iterable[Iterable[int]], m: int) -> Partition:
    result = tuple(sorted(
        (tuple(sorted(block)) for block in blocks), key=lambda block: block[0],
    ))
    if (
        type(m) is not int or m < 1 or not result
        or any(not block or len(block) != len(set(block)) for block in result)
        or tuple(sorted(item for block in result for item in block))
        != tuple(range(m))
    ):
        raise ValueError("not a partition of [m]")
    return result


@lru_cache(maxsize=4)
def _partitions(m: int) -> tuple[Partition, ...]:
    if type(m) is not int or not 1 <= m <= 4:
        raise ValueError("clean-room census is restricted to m=1..4")
    rows: set[Partition] = {((0,),)}
    for item in range(1, m):
        next_rows: set[Partition] = set()
        for partition in rows:
            next_rows.add(_canonical_partition(partition + ((item,),), item + 1))
            for index in range(len(partition)):
                blocks = list(partition)
                blocks[index] = blocks[index] + (item,)
                next_rows.add(_canonical_partition(blocks, item + 1))
        rows = next_rows
    return tuple(sorted(rows))


def _edge(left: Block, right: Block) -> BlockEdge:
    if left == right:
        raise ValueError("a block edge needs distinct endpoints")
    return (left, right) if left < right else (right, left)


def _permutation_sign(sequence: tuple[object, ...], canonical: tuple[object, ...]) -> int:
    if len(sequence) != len(canonical) or set(sequence) != set(canonical):
        raise ValueError("orientation words are not permutations")
    positions = {value: index for index, value in enumerate(canonical)}
    word = tuple(positions[value] for value in sequence)
    inversions = sum(
        word[left] > word[right]
        for left in range(len(word))
        for right in range(left + 1, len(word))
    )
    return -1 if inversions % 2 else 1


def _acyclic(partition: Partition, edges: tuple[BlockEdge, ...]) -> bool:
    parent = {block: block for block in partition}

    def root(block: Block) -> Block:
        while parent[block] != block:
            parent[block] = parent[parent[block]]
            block = parent[block]
        return block

    for left, right in edges:
        left_root, right_root = root(left), root(right)
        if left_root == right_root:
            return False
        parent[right_root] = left_root
    return True


def _quotient_partition(partition: Partition, edges: tuple[BlockEdge, ...]) -> Partition:
    parent = {block: block for block in partition}

    def root(block: Block) -> Block:
        while parent[block] != block:
            parent[block] = parent[parent[block]]
            block = parent[block]
        return block

    for left, right in edges:
        left_root, right_root = root(left), root(right)
        if left_root != right_root:
            parent[right_root] = left_root
    components: dict[Block, list[int]] = {}
    for block in partition:
        components.setdefault(root(block), []).extend(block)
    return _canonical_partition(components.values(), sum(map(len, partition)))


def _edge_outcome_count(partition: Partition, edges: tuple[BlockEdge, ...]) -> int:
    return len({
        _quotient_partition(partition, tuple(edges[index] for index in subset))
        for size in range(len(edges) + 1)
        for subset in combinations(range(len(edges)), size)
    })


def _boolean_edge_family(partition: Partition, edges: tuple[BlockEdge, ...]) -> bool:
    return (
        len(edges) == len(set(edges))
        and _edge_outcome_count(partition, edges) == 2 ** len(edges)
    )


def _forest_basis(m: int) -> tuple[tuple[ForestCell, ...], ...]:
    by_degree: list[list[ForestCell]] = [[] for _ in range(m)]
    for partition in _partitions(m):
        possible = tuple(combinations(partition, 2))
        for degree in range(len(partition)):
            for chosen in combinations(possible, degree):
                forest = tuple(_edge(*edge) for edge in chosen)
                if _acyclic(partition, forest):
                    by_degree[degree].append((partition, tuple(sorted(forest))))
    return tuple(tuple(sorted(rows)) for rows in by_degree)


def _forest_delete(cell: ForestCell, index: int) -> ForestCell:
    partition, forest = cell
    return partition, forest[:index] + forest[index + 1:]


def _forest_contract(
    cell: ForestCell, index: int, *, transport_orientation: bool,
) -> tuple[ForestCell, int]:
    partition, forest = cell
    left, right = forest[index]
    union = tuple(sorted(left + right))
    target_partition = _canonical_partition(
        tuple(block for block in partition if block not in (left, right))
        + (union,), sum(map(len, partition)),
    )

    def image(block: Block) -> Block:
        return union if block in (left, right) else block

    inherited = tuple(
        _edge(image(source), image(target))
        for position, (source, target) in enumerate(forest)
        if position != index
    )
    canonical = tuple(sorted(inherited))
    sign = _permutation_sign(inherited, canonical) if transport_orientation else 1
    return (target_partition, canonical), sign


def _forest_boundary(
    cell: ForestCell, *, transport_orientation: bool,
) -> tuple[tuple[ForestCell, int], ...]:
    partition, forest = cell
    terms: dict[ForestCell, int] = {}
    for index in range(len(forest)):
        alternating = -1 if index % 2 else 1
        contracted, transport = _forest_contract(
            cell, index, transport_orientation=transport_orientation,
        )
        deleted = _forest_delete(cell, index)
        terms[contracted] = terms.get(contracted, 0) + alternating * transport
        terms[deleted] = terms.get(deleted, 0) - alternating
    return tuple((target, coefficient) for target, coefficient in sorted(terms.items())
                 if coefficient)


def _boundary_matrix(
    lower: tuple[ForestCell, ...], upper: tuple[ForestCell, ...],
    *, transport_orientation: bool,
) -> Matrix:
    index = {cell: row for row, cell in enumerate(lower)}
    entries = [[0] * len(upper) for _ in lower]
    for column, cell in enumerate(upper):
        for target, coefficient in _forest_boundary(
            cell, transport_orientation=transport_orientation,
        ):
            entries[index[target]][column] += coefficient
    return tuple(tuple(row) for row in entries)


def _normalize_state(labels: Iterable[int]) -> State:
    renaming: dict[int, int] = {}
    result = []
    for label in labels:
        if label not in renaming:
            renaming[label] = len(renaming)
        result.append(renaming[label])
    if not result:
        raise ValueError("an occurrence state is nonempty")
    return tuple(result)


def _state_from_partition(partition: Partition) -> State:
    state = [-1] * sum(map(len, partition))
    for label, block in enumerate(partition):
        for occurrence in block:
            state[occurrence] = label
    return _normalize_state(state)


def _partition_from_state(state: State) -> Partition:
    normalized = _normalize_state(state)
    return _canonical_partition(
        (
            tuple(index for index, value in enumerate(normalized) if value == label)
            for label in sorted(set(normalized))
        ), len(normalized),
    )


def _execute_occurrence_subset(
    state: State, proposals: tuple[Proposal, ...], subset: tuple[int, ...],
) -> State:
    parent = {label: label for label in set(state)}

    def root(label: int) -> int:
        while parent[label] != label:
            parent[label] = parent[parent[label]]
            label = parent[label]
        return label

    for index in subset:
        left, right = proposals[index]
        left_root, right_root = root(left), root(right)
        if left_root != right_root:
            parent[right_root] = left_root
    return _normalize_state(root(label) for label in state)


def _occurrence_outcome_count(state: State, proposals: tuple[Proposal, ...]) -> int:
    return len({
        _execute_occurrence_subset(state, proposals, subset)
        for size in range(len(proposals) + 1)
        for subset in combinations(range(len(proposals)), size)
    })


def _boolean_occurrence_family(state: State, proposals: tuple[Proposal, ...]) -> bool:
    return (
        len(proposals) == len(set(proposals))
        and _occurrence_outcome_count(state, proposals) == 2 ** len(proposals)
    )


def _occurrence_basis(m: int) -> tuple[tuple[OccurrenceCell, ...], ...]:
    by_degree: list[list[OccurrenceCell]] = [[] for _ in range(m)]
    for partition in _partitions(m):
        state = _state_from_partition(partition)
        possible = tuple(combinations(sorted(set(state)), 2))
        for degree in range(len(possible) + 1):
            for proposals in combinations(possible, degree):
                if _boolean_occurrence_family(state, proposals):
                    by_degree[degree].append((state, tuple(proposals)))
    return tuple(tuple(sorted(rows)) for rows in by_degree)


def _occurrence_delete(cell: OccurrenceCell, index: int) -> OccurrenceCell:
    state, proposals = cell
    return state, proposals[:index] + proposals[index + 1:]


def _occurrence_execute(cell: OccurrenceCell, index: int) -> tuple[OccurrenceCell, int]:
    state, proposals = cell
    left, right = proposals[index]
    raw = tuple(min(left, right) if label == max(left, right) else label
                for label in state)
    target_state = _normalize_state(raw)
    mapping = {
        label: target_state[state.index(label)] for label in set(state)
    }
    inherited = tuple(
        tuple(sorted((mapping[source], mapping[target])))
        for position, (source, target) in enumerate(proposals)
        if position != index
    )
    if any(left == right for left, right in inherited) or len(set(inherited)) != len(inherited):
        raise AssertionError("a Boolean face lost an independent coordinate")
    canonical = tuple(sorted(inherited))
    return (target_state, canonical), _permutation_sign(inherited, canonical)


def _occurrence_boundary(cell: OccurrenceCell) -> tuple[tuple[OccurrenceCell, int], ...]:
    _state, proposals = cell
    terms: dict[OccurrenceCell, int] = {}
    for index in range(len(proposals)):
        alternating = -1 if index % 2 else 1
        executed, transport = _occurrence_execute(cell, index)
        skipped = _occurrence_delete(cell, index)
        terms[executed] = terms.get(executed, 0) + alternating * transport
        terms[skipped] = terms.get(skipped, 0) - alternating
    return tuple((target, coefficient) for target, coefficient in sorted(terms.items())
                 if coefficient)


def _occurrence_boundary_matrix(
    lower: tuple[OccurrenceCell, ...], upper: tuple[OccurrenceCell, ...],
) -> Matrix:
    index = {cell: row for row, cell in enumerate(lower)}
    entries = [[0] * len(upper) for _ in lower]
    for column, cell in enumerate(upper):
        for target, coefficient in _occurrence_boundary(cell):
            entries[index[target]][column] += coefficient
    return tuple(tuple(row) for row in entries)


def _matrix_product(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if not right:
        return tuple(() for _ in left)
    if len(left[0]) != len(right):
        raise ValueError("matrix dimensions do not compose")
    return tuple(tuple(
        sum(left[row][middle] * right[middle][column]
            for middle in range(len(right)))
        for column in range(len(right[0]))
    ) for row in range(len(left)))


def _matrix_vector(matrix_: Matrix, vector_: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(value * vector_[column] for column, value in enumerate(row))
                 for row in matrix_)


def _transpose(matrix_: Matrix) -> Matrix:
    return tuple(tuple(matrix_[row][column] for row in range(len(matrix_)))
                 for column in range(len(matrix_[0]) if matrix_ else 0))


def _identity(size: int) -> Matrix:
    return tuple(tuple(int(row == column) for column in range(size))
                 for row in range(size))


def _tuple_matrix(matrix_) -> Matrix:
    return tuple(tuple(int(value) for value in row) for row in matrix_.rows())


def _sparse(values: Iterable[int]) -> SparseChain:
    dense = tuple(int(value) for value in values)
    return _seal(SparseChain(
        len(dense), tuple((index, value) for index, value in enumerate(dense) if value), "",
    ))


def _dense(chain: SparseChain) -> tuple[int, ...]:
    result = [0] * chain.length
    for index, value in chain.entries:
        result[index] = value
    return tuple(result)


def _sage_matrix(entries: Matrix):
    from sage.all import ZZ, matrix

    return matrix(ZZ, entries)


def _integer_homology(
    ranks: tuple[int, ...], boundaries: tuple[Matrix, ...],
) -> tuple[tuple[HomologyReview, ...], tuple[int, ...]]:
    from sage.all import ZZ, identity_matrix, matrix

    sage_boundaries = tuple(_sage_matrix(entries) for entries in boundaries)
    homology = []
    for degree, chain_rank in enumerate(ranks):
        boundary = (sage_boundaries[degree - 1] if degree > 0
                    else matrix(ZZ, 0, chain_rank))
        next_boundary = (sage_boundaries[degree]
                         if degree < len(sage_boundaries)
                         else matrix(ZZ, chain_rank, 0))
        kernel = (identity_matrix(ZZ, chain_rank)
                  if boundary.nrows() == 0 else boundary.right_kernel_matrix())
        if kernel.nrows() == 0 or next_boundary.ncols() == 0:
            coordinates = matrix(ZZ, kernel.nrows(), next_boundary.ncols())
        else:
            coordinates = matrix(ZZ, kernel.transpose().solve_right(next_boundary))
            if kernel.transpose() * coordinates != next_boundary:
                raise AssertionError("image is not integral in the saturated kernel")
        if coordinates.nrows() and coordinates.ncols():
            diagonal = coordinates.smith_form()[0]
        else:
            diagonal = matrix(ZZ, coordinates.nrows(), coordinates.ncols())
        smith = tuple(
            abs(int(diagonal[index, index]))
            for index in range(min(diagonal.nrows(), diagonal.ncols()))
            if diagonal[index, index]
        )
        image_rank = int(coordinates.rank())
        homology.append(_seal(HomologyReview(
            degree, chain_rank, kernel.nrows(), image_rank,
            kernel.nrows() - image_rank, tuple(value for value in smith if value > 1),
            smith, "",
        )))
    return tuple(homology), tuple(int(matrix_.rank()) for matrix_ in sage_boundaries)


def _pf_relabel(cell: ForestCell, permutation: tuple[int, ...]) -> tuple[ForestCell, int]:
    partition, forest = cell

    def block_image(block: Block) -> Block:
        return tuple(sorted(permutation[item] for item in block))

    target_partition = _canonical_partition(
        (block_image(block) for block in partition), len(permutation),
    )
    inherited = tuple(_edge(block_image(left), block_image(right))
                      for left, right in forest)
    canonical = tuple(sorted(inherited))
    return (target_partition, canonical), _permutation_sign(inherited, canonical)


def _occurrence_relabel(
    cell: OccurrenceCell, permutation: tuple[int, ...],
) -> tuple[OccurrenceCell, int]:
    state, proposals = cell
    raw = [0] * len(state)
    for old, new in enumerate(permutation):
        raw[new] = state[old]
    target_state = _normalize_state(raw)
    mapping = {
        label: target_state[permutation[state.index(label)]] for label in set(state)
    }
    inherited = tuple(tuple(sorted((mapping[left], mapping[right])))
                      for left, right in proposals)
    canonical = tuple(sorted(inherited))
    return (target_state, canonical), _permutation_sign(inherited, canonical)


def _signed_basis_matrix(
    source: tuple[T, ...], target: tuple[T, ...],
    images: Iterable[tuple[T, int]],
) -> Matrix:
    target_index = {cell: row for row, cell in enumerate(target)}
    entries = [[0] * len(source) for _ in target]
    for column, (cell, sign) in enumerate(images):
        entries[target_index[cell]][column] = sign
    return tuple(tuple(row) for row in entries)


def _pf_action_matrix(
    basis: tuple[ForestCell, ...], permutation: tuple[int, ...],
) -> Matrix:
    return _signed_basis_matrix(
        basis, basis, (_pf_relabel(cell, permutation) for cell in basis),
    )


def _occurrence_action_matrix(
    basis: tuple[OccurrenceCell, ...], permutation: tuple[int, ...],
) -> Matrix:
    return _signed_basis_matrix(
        basis, basis, (_occurrence_relabel(cell, permutation) for cell in basis),
    )


def _pf_symmetry_checked(
    cells: tuple[tuple[ForestCell, ...], ...], boundaries: tuple[Matrix, ...], m: int,
) -> bool:
    group = tuple(permutations(range(m)))
    identity = tuple(range(m))
    for degree_cells in cells:
        for cell in degree_cells:
            if _pf_relabel(cell, identity) != (cell, 1):
                return False
            for first in group:
                intermediate, first_sign = _pf_relabel(cell, first)
                for second in group:
                    iterated, second_sign = _pf_relabel(intermediate, second)
                    composite = tuple(second[first[item]] for item in range(m))
                    direct, direct_sign = _pf_relabel(cell, composite)
                    if iterated != direct or first_sign * second_sign != direct_sign:
                        return False
    for permutation in group:
        actions = tuple(_pf_action_matrix(basis, permutation) for basis in cells)
        for degree, boundary in enumerate(boundaries, start=1):
            if (_matrix_product(actions[degree - 1], boundary)
                    != _matrix_product(boundary, actions[degree])):
                return False
    return True


def _occurrence_to_forest(cell: OccurrenceCell) -> tuple[ForestCell, int]:
    state, proposals = cell
    partition = _partition_from_state(state)
    blocks = {label: partition[label] for label in sorted(set(state))}
    inherited = tuple(_edge(blocks[left], blocks[right]) for left, right in proposals)
    canonical = tuple(sorted(inherited))
    return (partition, canonical), _permutation_sign(inherited, canonical)


def _degree_map(
    degree: int, source: tuple[OccurrenceCell, ...], target: tuple[ForestCell, ...],
) -> DegreeMapReview:
    forward = _signed_basis_matrix(
        source, target, (_occurrence_to_forest(cell) for cell in source),
    )
    inverse = _transpose(forward)
    signed = (
        len(source) == len(target)
        and all(sum(value != 0 for value in row) == 1 for row in forward)
        and all(sum(forward[row][column] != 0 for row in range(len(forward))) == 1
                for column in range(len(source)))
        and all(value in (-1, 0, 1) for row in forward for value in row)
        and _matrix_product(inverse, forward) == _identity(len(source))
        and _matrix_product(forward, inverse) == _identity(len(target))
    )
    return _seal(DegreeMapReview(
        degree, len(source), len(target), forward, inverse,
        sum(value != 0 for row in forward for value in row), bool(signed), "",
    ))


@lru_cache(maxsize=4)
def _complex_data(m: int) -> _ComplexData:
    forest_cells = _forest_basis(m)
    occurrence_cells = _occurrence_basis(m)
    forest_boundaries = tuple(
        _boundary_matrix(forest_cells[degree - 1], forest_cells[degree],
                         transport_orientation=True)
        for degree in range(1, m)
    )
    occurrence_boundaries = tuple(
        _occurrence_boundary_matrix(
            occurrence_cells[degree - 1], occurrence_cells[degree],
        ) for degree in range(1, m)
    )
    ranks = tuple(map(len, forest_cells))
    homology, boundary_ranks = _integer_homology(ranks, forest_boundaries)
    candidate = boolean = forest = 0
    equivalent = True
    for partition in _partitions(m):
        possible = tuple(_edge(*edge) for edge in combinations(partition, 2))
        for degree in range(len(possible) + 1):
            for chosen in combinations(possible, degree):
                candidate += 1
                is_boolean = _boolean_edge_family(partition, chosen)
                is_forest = _acyclic(partition, chosen)
                boolean += is_boolean
                forest += is_forest
                equivalent = equivalent and is_boolean == is_forest
    square_zero = all(
        not any(value for row in _matrix_product(
            forest_boundaries[degree - 1], forest_boundaries[degree],
        ) for value in row)
        for degree in range(1, len(forest_boundaries))
    )
    review = _seal(ArityReview(
        m, len(_partitions(m)), candidate, boolean, forest, candidate - boolean,
        bool(equivalent), ranks,
        tuple((len(matrix_), len(matrix_[0])) for matrix_ in forest_boundaries),
        tuple(sum(value != 0 for row in matrix_ for value in row)
              for matrix_ in forest_boundaries),
        boundary_ranks, bool(square_zero), homology,
        _pf_symmetry_checked(forest_cells, forest_boundaries, m), "",
    ))
    return _ComplexData(
        m, forest_cells, forest_boundaries, occurrence_cells,
        occurrence_boundaries, homology, boundary_ranks, review,
    )


@lru_cache(maxsize=4)
def _adapter_review(m: int) -> AdapterReview:
    data = _complex_data(m)
    degrees = tuple(
        _degree_map(degree, data.occurrence_cells[degree], data.forest_cells[degree])
        for degree in range(m)
    )
    chain = all(
        _matrix_product(data.forest_boundaries[degree - 1], degrees[degree].forward)
        == _matrix_product(degrees[degree - 1].forward,
                           data.occurrence_boundaries[degree - 1])
        for degree in range(1, m)
    )
    equivariant = True
    group_law = True
    group = tuple(permutations(range(m)))
    for degree in range(m):
        occurrence_basis = data.occurrence_cells[degree]
        forest_basis = data.forest_cells[degree]
        for cell in occurrence_basis:
            for first in group:
                intermediate, first_sign = _occurrence_relabel(cell, first)
                for second in group:
                    iterated, second_sign = _occurrence_relabel(intermediate, second)
                    composite = tuple(second[first[item]] for item in range(m))
                    direct, direct_sign = _occurrence_relabel(cell, composite)
                    group_law = group_law and (
                        iterated == direct and first_sign * second_sign == direct_sign
                    )
        for permutation in group:
            source_action = _occurrence_action_matrix(occurrence_basis, permutation)
            target_action = _pf_action_matrix(forest_basis, permutation)
            equivariant = equivariant and (
                _matrix_product(target_action, degrees[degree].forward)
                == _matrix_product(degrees[degree].forward, source_action)
            )
    singleton = True
    if m > 1:
        previous = _complex_data(m - 1)
        for degree_cells in previous.occurrence_cells:
            for cell in degree_cells:
                mapped, sign = _occurrence_to_forest(cell)
                state, proposals = cell
                inserted_occurrence = (state + (len(set(state)),), proposals)
                inserted_mapped, inserted_sign = _occurrence_to_forest(inserted_occurrence)
                partition, forest_edges = mapped
                inserted_forest = (
                    _canonical_partition(partition + ((m - 1,),), m), forest_edges,
                )
                singleton = singleton and (
                    inserted_mapped == inserted_forest and sign == inserted_sign
                )
    return _seal(AdapterReview(
        m, degrees, bool(chain), bool(equivariant), bool(group_law),
        bool(singleton), "",
    ))


def _torsion_review() -> TorsionReview:
    from sage.all import ZZ, matrix, vector

    data = _complex_data(4)
    d2, d3 = map(_sage_matrix, data.forest_boundaries[1:3])
    kernel = d2.right_kernel_matrix()
    coordinates = matrix(ZZ, kernel.transpose().solve_right(d3))
    diagonal, left, right = coordinates.smith_form()
    smith = tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.nrows(), diagonal.ncols()))
        if diagonal[index, index]
    )
    diagonal_index = next(index for index, value in enumerate(smith) if value > 1)
    order = smith[diagonal_index]
    smith_unit = vector(ZZ, diagonal.nrows(), {diagonal_index: 1})
    cycle_coordinates = left.inverse() * smith_unit
    cycle = kernel.transpose() * cycle_coordinates
    filler_unit = vector(ZZ, diagonal.ncols(), {diagonal_index: 1})
    filler = right * filler_unit
    smith_coordinates = left * cycle_coordinates
    residue = int(smith_coordinates[diagonal_index] % order)
    return _seal(TorsionReview(
        4, 2, order, smith, _sparse(cycle), _sparse(filler),
        _sparse(cycle_coordinates), _sparse(smith_coordinates), residue,
        bool(d2 * cycle == 0), bool(d3 * filler == order * cycle),
        bool(residue), "",
    ))


def _nonzero_square_entries(boundaries: tuple[Matrix, ...]) -> int:
    return sum(
        value != 0
        for degree in range(1, len(boundaries))
        for row in _matrix_product(boundaries[degree - 1], boundaries[degree])
        for value in row
    )


def _negative_controls() -> NegativeControls:
    state3 = (0, 1, 2)
    triangle = ((0, 1), (0, 2), (1, 2))
    duplicate = ((0, 1), (0, 1))
    data3 = _complex_data(3)
    square_cell: ForestCell = (
        ((0,), (1,), (2,)), (((0,), (1,)), ((1,), (2,))),
    )
    boundary_terms = _forest_boundary(square_cell, transport_orientation=True)
    boundary_index = {cell: index for index, cell in enumerate(data3.forest_cells[1])}
    boundary_vector = [0] * len(data3.forest_cells[1])
    for target, coefficient in boundary_terms:
        boundary_vector[boundary_index[target]] += coefficient
    missing_closed = all(
        value == 0 for value in _matrix_vector(
            data3.forest_boundaries[0], tuple(boundary_vector),
        )
    )
    witness_forest: Forest = (
        ((0,), (1,)), ((0,), (3,)), ((1,), (2,)),
    )
    witness_cell = (((0,), (1,), (2,), (3,)), witness_forest)
    _target, witness_sign = _forest_contract(
        witness_cell, 0, transport_orientation=True,
    )
    data4 = _complex_data(4)
    naive_boundaries = tuple(
        _boundary_matrix(data4.forest_cells[degree - 1], data4.forest_cells[degree],
                         transport_orientation=False)
        for degree in range(1, 4)
    )
    transported_nonzero = _nonzero_square_entries(data4.forest_boundaries)
    naive_nonzero = _nonzero_square_entries(naive_boundaries)
    triangle_outcomes = _occurrence_outcome_count(state3, triangle)
    duplicate_outcomes = _occurrence_outcome_count((0, 1), duplicate)
    return _seal(NegativeControls(
        triangle_outcomes, 8, triangle_outcomes != 8,
        duplicate_outcomes, 4, duplicate_outcomes != 4,
        len(boundary_terms), bool(missing_closed), False,
        witness_forest, ((0,), (1,)), witness_sign,
        naive_nonzero, transported_nonzero,
        bool(
            triangle_outcomes == 5 and duplicate_outcomes == 2
            and len(boundary_terms) == 4 and missing_closed
            and witness_sign == -1 and naive_nonzero == 26
            and transported_nonzero == 0
        ), "",
    ))


@lru_cache(maxsize=1)
def build_clean_room_review() -> CleanRoomOccurrenceFiberReview:
    result = _seal(CleanRoomOccurrenceFiberReview(
        REVIEW_IDENTIFIER + "/independent",
        "stdlib set partitions, Boolean quotient outcomes, determinant-line "
        "forest faces, and Sage exact integer matrices",
        (), tuple(_complex_data(m).review for m in range(1, 5)),
        tuple(_adapter_review(m) for m in range(1, 5)),
        _torsion_review(), _negative_controls(),
        (
            "the neutral complex does not admit typed, colored, or ranked merges",
            "endpoint equality does not supply a native interchange cell",
            "parallel proof lineages are not retained by one block-pair coordinate",
            "no Work132 target-to-target representation arrow is inferred",
            "no Work44 carrier or topology is identified with P4",
        ), "",
    ))
    if not _clean_room_valid(result):
        raise AssertionError("invalid clean-room occurrence-fiber reconstruction")
    return result


def _homology_tuple(rows: Iterable[object]) -> tuple[tuple[object, ...], ...]:
    return tuple((
        row.degree, row.chain_rank, row.kernel_rank, row.image_rank,
        row.free_rank, row.torsion, row.smith_diagonal,
    ) for row in rows)


def _public_sparse(row: object) -> tuple[int, ...]:
    result = [0] * row.length
    for index, value in row.entries:
        result[index] = value
    return tuple(result)


def _witness_valid_in_reference(
    cycle: tuple[int, ...], filler: tuple[int, ...],
) -> bool:
    from sage.all import ZZ, matrix, vector

    data = _complex_data(4)
    d2, d3 = map(_sage_matrix, data.forest_boundaries[1:3])
    z, y = vector(ZZ, cycle), vector(ZZ, filler)
    if not (d2 * z == 0 and d3 * y == 2 * z):
        return False
    kernel = d2.right_kernel_matrix()
    coordinates = matrix(ZZ, kernel.transpose().solve_right(d3))
    cycle_coordinates = vector(ZZ, kernel.transpose().solve_right(z))
    diagonal, left, _right = coordinates.smith_form()
    smith_coordinates = left * cycle_coordinates
    return any(
        diagonal[index, index]
        and int(smith_coordinates[index] % abs(diagonal[index, index])) != 0
        for index in range(min(diagonal.nrows(), diagonal.ncols()))
    )


@lru_cache(maxsize=1)
def review_public_artifacts() -> OccurrenceFiberReview:
    """Compare the clean reconstruction only with released public artifacts."""

    from . import occurrence_fiber as occurrence
    from . import occurrence_partition_adapter as adapter
    from . import partition_forest as partition_forest

    clean = build_clean_room_review()
    rows = []
    public_objects = []
    for m in range(1, 5):
        independent = _complex_data(m)
        independent_adapter = clean.adapters[m - 1]
        partition = partition_forest.partition_forest_complex(m)
        occurrence_complex = occurrence.occurrence_fold_complex(m)
        comparison = adapter.occurrence_partition_adapter(m)
        public_objects.append((partition, occurrence_complex, comparison))
        partition_cells = tuple(tuple((cell.partition, cell.forest) for cell in degree)
                                for degree in partition.cells)
        occurrence_cells = tuple(tuple((cell.state, cell.proposals) for cell in degree)
                                 for degree in occurrence_complex.cells)
        partition_integer = (
            partition.chain_certificate.boundary_ranks == independent.boundary_ranks
            and _homology_tuple(partition.chain_certificate.homology)
                == _homology_tuple(independent.homology)
        )
        occurrence_integer = (
            occurrence_complex.chain_certificate.boundary_ranks
                == independent.boundary_ranks
            and _homology_tuple(occurrence_complex.chain_certificate.homology)
                == _homology_tuple(independent.homology)
        )
        census = comparison.boolean_forest
        clean_arity = clean.arities[m - 1]
        census_exact = (
            (census.state_count, census.candidate_family_count,
             census.boolean_family_count, census.forest_family_count,
             census.rejected_family_count)
            == (clean_arity.partition_count, clean_arity.candidate_family_count,
                clean_arity.boolean_family_count, clean_arity.forest_family_count,
                clean_arity.rejected_family_count)
            and census.equivalence_checked
        )
        signed_adapter = (
            len(comparison.degrees) == len(independent_adapter.degrees)
            and all(
                public.forward == expected.forward
                and public.inverse == expected.inverse
                and public.signed_bijection_checked
                for public, expected in zip(
                    comparison.degrees, independent_adapter.degrees, strict=True,
                )
            )
        )
        symmetric_actions = True
        for permutation in permutations(range(m)):
            for degree in range(m):
                symmetric_actions = symmetric_actions and (
                    partition_forest.permutation_action_matrix(
                        partition, degree, permutation,
                    ) == _pf_action_matrix(independent.forest_cells[degree], permutation)
                    and occurrence.permutation_action_matrix(
                        occurrence_complex, degree, permutation,
                    ) == _occurrence_action_matrix(
                        independent.occurrence_cells[degree], permutation,
                    )
                )
        rows.append(_seal(PublicArityComparison(
            m, partition.identifier, partition.digest,
            occurrence_complex.identifier, occurrence_complex.digest,
            comparison.identifier, comparison.digest,
            partition_cells == independent.forest_cells,
            partition.boundaries == independent.forest_boundaries,
            bool(partition_integer),
            occurrence_cells == independent.occurrence_cells,
            occurrence_complex.boundaries == independent.occurrence_boundaries,
            bool(occurrence_integer), bool(census_exact), bool(signed_adapter),
            bool(comparison.chain_intertwining_checked
                 and independent_adapter.chain_intertwining_checked),
            bool(symmetric_actions and comparison.symmetric_equivariance_checked
                 and independent_adapter.symmetric_equivariance_checked),
            bool(comparison.singleton_naturality_checked
                 and independent_adapter.singleton_naturality_checked), "",
        )))
    partition4, occurrence4, _adapter4 = public_objects[3]
    partition_witnesses = partition4.chain_certificate.torsion_witnesses
    occurrence_witnesses = occurrence4.chain_certificate.torsion_witnesses
    partition_witness_valid = (
        len(partition_witnesses) == 1
        and _witness_valid_in_reference(
            _public_sparse(partition_witnesses[0].cycle),
            _public_sparse(partition_witnesses[0].filler),
        )
    )
    occurrence_witness_valid = False
    if len(occurrence_witnesses) == 1:
        degree2 = clean.adapters[3].degrees[2].forward
        degree3 = clean.adapters[3].degrees[3].forward
        mapped_cycle = _matrix_vector(
            degree2, _public_sparse(occurrence_witnesses[0].cycle),
        )
        mapped_filler = _matrix_vector(
            degree3, _public_sparse(occurrence_witnesses[0].filler),
        )
        occurrence_witness_valid = _witness_valid_in_reference(
            mapped_cycle, mapped_filler,
        )
    independent_torsion = clean.p4_torsion
    partition_witness_matches = bool(
        partition_witnesses
        and _public_sparse(partition_witnesses[0].cycle)
            == _dense(independent_torsion.cycle_z)
        and _public_sparse(partition_witnesses[0].filler)
            == _dense(independent_torsion.filler_y)
    )
    comparison = _seal(PublicArtifactComparison(
        (
            "apoly.partition_forest", "apoly.occurrence_fiber",
            "apoly.occurrence_partition_adapter",
        ), tuple(rows), bool(partition_witness_valid),
        bool(occurrence_witness_valid), partition_witness_matches,
        partition_forest.naive_square_nonzero_entries(4)
            == clean.controls.naive_p4_square_nonzero_entries,
        bool(
            all(all((
                row.partition_cells_exact, row.partition_boundaries_exact,
                row.partition_integer_data_exact, row.occurrence_cells_exact,
                row.occurrence_boundaries_exact, row.occurrence_integer_data_exact,
                row.boolean_forest_census_exact, row.signed_adapter_exact,
                row.chain_intertwining_exact, row.symmetric_actions_exact,
                row.singleton_naturality_exact,
            )) for row in rows)
            and partition_witness_valid and occurrence_witness_valid
            and partition_witness_matches
            and partition_forest.naive_square_nonzero_entries(4) == 26
        ), "",
    ))
    return _seal(OccurrenceFiberReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def build_occurrence_fiber_review() -> OccurrenceFiberReview:
    return review_public_artifacts()


def _clean_room_valid(review: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(review, CleanRoomOccurrenceFiberReview)
        and review.identifier == REVIEW_IDENTIFIER + "/independent"
        and review.forbidden_modules_imported == ()
        and all(_sealed(row, ArityReview) for row in review.arities)
        and all(_sealed(row, AdapterReview) for row in review.adapters)
        and all(_sealed(degree, DegreeMapReview)
                for row in review.adapters for degree in row.degrees)
        and all(_sealed(homology, HomologyReview)
                for row in review.arities for homology in row.homology)
        and _sealed(review.p4_torsion, TorsionReview)
        and _sealed(review.p4_torsion.cycle_z, SparseChain)
        and _sealed(review.p4_torsion.filler_y, SparseChain)
        and _sealed(review.p4_torsion.cycle_coordinates, SparseChain)
        and _sealed(review.p4_torsion.smith_coordinates, SparseChain)
        and _sealed(review.controls, NegativeControls)
        and review.arities == tuple(_complex_data(m).review for m in range(1, 5))
        and review.adapters == tuple(_adapter_review(m) for m in range(1, 5))
        and review.p4_torsion == _torsion_review()
        and review.controls == _negative_controls()
        and tuple(row.chain_ranks for row in review.arities)
            == ((1,), (2, 1), (5, 6, 3), (15, 31, 33, 16))
        and tuple(row.boundary_nonzero_counts for row in review.arities)
            == ((), (2,), (12, 12), (62, 132, 96))
        and tuple(row.boundary_ranks for row in review.arities)
            == ((), (1,), (4, 2), (14, 17, 16))
        and tuple((row.candidate_family_count, row.boolean_family_count,
                   row.forest_family_count, row.rejected_family_count)
                  for row in review.arities)
            == ((1, 1, 1, 0), (3, 3, 3, 0), (15, 14, 14, 1),
                (127, 95, 95, 32))
        and all(row.boolean_iff_forest and row.square_zero
                and row.symmetric_action_checked for row in review.arities)
        and all(row.chain_intertwining_checked
                and row.symmetric_equivariance_checked
                and row.symmetric_group_law_checked
                and row.singleton_naturality_checked
                and all(degree.signed_bijection for degree in row.degrees)
                for row in review.adapters)
        and review.p4_torsion.order == 2
        and review.p4_torsion.smith_diagonal == (1,) * 15 + (2,)
        and review.p4_torsion.cycle_is_closed
        and review.p4_torsion.twice_cycle_is_boundary
        and review.p4_torsion.cycle_is_not_boundary
        and review.controls.all_controls_sharp
        and len(review.retained_nonclaims) == 5
    ))


def verify_occurrence_fiber_review(
    review: object, *, enforce_release_digest: bool = True,
) -> bool:
    def check() -> bool:
        expected = review_public_artifacts()
        return (
            _sealed(review, OccurrenceFiberReview)
            and review == expected
            and review.identifier == REVIEW_IDENTIFIER
            and _clean_room_valid(review.clean_room)
            and _sealed(review.public_comparison, PublicArtifactComparison)
            and all(_sealed(row, PublicArityComparison)
                    for row in review.public_comparison.arities)
            and review.public_comparison.all_public_artifacts_match
            and type(review.public_comparison.p4_partition_torsion_witness_valid) is bool
            and review.public_comparison.p4_partition_torsion_witness_valid
            and type(review.public_comparison.p4_occurrence_torsion_witness_valid_after_adapter) is bool
            and review.public_comparison.p4_occurrence_torsion_witness_valid_after_adapter
            and type(review.public_comparison.p4_partition_torsion_witness_matches) is bool
            and review.public_comparison.p4_partition_torsion_witness_matches
            and type(review.public_comparison.naive_transport_control_exact) is bool
            and review.public_comparison.naive_transport_control_exact
            and (not enforce_release_digest or (
                bool(EXPECTED_REVIEW_DIGEST)
                and review.digest == EXPECTED_REVIEW_DIGEST
            ))
        )
    return _fails_closed(check)


def focused_attack_check() -> tuple[tuple[str, bool], ...]:
    report = review_public_artifacts()
    clean = report.clean_room
    m4 = clean.arities[3]
    bad_m4 = _seal(replace(
        m4, boundary_nonzero_counts=(62, 132, 95), digest="",
    ))
    bad_clean_counts = _seal(replace(
        clean, arities=clean.arities[:3] + (bad_m4,), digest="",
    ))
    bad_report_counts = _seal(replace(
        report, clean_room=bad_clean_counts, digest="",
    ))
    bad_torsion = _seal(replace(
        clean.p4_torsion, twice_cycle_is_boundary=False, digest="",
    ))
    bad_clean_torsion = _seal(replace(
        clean, p4_torsion=bad_torsion, digest="",
    ))
    bad_report_torsion = _seal(replace(
        report, clean_room=bad_clean_torsion, digest="",
    ))
    bad_public = _seal(replace(
        report.public_comparison, all_public_artifacts_match=False, digest="",
    ))
    bad_report_public = _seal(replace(
        report, public_comparison=bad_public, digest="",
    ))
    return (
        ("boundary-nonzero mutation rejected", not verify_occurrence_fiber_review(
            bad_report_counts, enforce_release_digest=False,
        )),
        ("torsion-relation mutation rejected", not verify_occurrence_fiber_review(
            bad_report_torsion, enforce_release_digest=False,
        )),
        ("public-comparison mutation rejected", not verify_occurrence_fiber_review(
            bad_report_public, enforce_release_digest=False,
        )),
    )


def self_check() -> bool:
    return verify_occurrence_fiber_review(
        review_public_artifacts(),
        enforce_release_digest=bool(EXPECTED_REVIEW_DIGEST),
    ) and all(passed for _label, passed in focused_attack_check())


if __name__ == "__main__":
    report = review_public_artifacts()
    print("work138-clean-review", report.digest, self_check())
    print("ranks", tuple(row.chain_ranks for row in report.clean_room.arities))
    print("controls", report.clean_room.controls)
