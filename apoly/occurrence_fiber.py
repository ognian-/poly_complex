"""Semantics-neutral cubes of independent occurrence identifications.

This builder is intentionally independent of :mod:`partition_forest`.  States
are reached by normalized binary merges from a discrete tuple.  A set of
pending identifications is admitted exactly when its ``2^q`` execute/skip
outcomes are all distinct.  A later adapter discovers that these Boolean fold
cubes are precisely partition--forest cells.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, permutations
from typing import Callable, Iterable

from . import integral_chain as ic
from . import operation_fold as of


__all__ = [
    "OccurrenceState", "Proposal", "BooleanOutcome", "OccurrenceFoldCell",
    "OccurrenceFoldComplex", "normalize_state", "reachable_states",
    "quotient_outcome_table", "quotient_outcomes", "boolean_independent",
    "occurrence_fold_complex",
    "occurrence_fold_complex_valid", "cell_boundary", "relabel_cell",
    "singleton_insert_cell", "permutation_action_matrix",
]


OccurrenceState = tuple[int, ...]
Proposal = tuple[int, int]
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
class BooleanOutcome:
    subset: tuple[int, ...]
    state: OccurrenceState
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceFoldCell:
    m: int
    degree: int
    state: OccurrenceState
    proposals: tuple[Proposal, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceFoldComplex:
    identifier: str
    m: int
    cells: tuple[tuple[OccurrenceFoldCell, ...], ...]
    chain_ranks: tuple[int, ...]
    boundaries: tuple[Matrix, ...]
    chain_certificate: ic.IntegralChainCertificate
    reachable_state_count: int
    candidate_family_count: int
    admitted_cell_count: int
    reachable_fixed_point_checked: bool
    proposal_family_enumeration_exhaustive: bool
    all_cells_boolean_independent: bool
    symmetric_action_checked: bool
    singleton_insertion_checked: bool
    digest: str


def normalize_state(labels: Iterable[int]) -> OccurrenceState:
    labels = tuple(labels)
    if not labels or any(type(label) is not int or label < 0 for label in labels):
        raise ValueError("state labels must be nonnegative integers")
    renaming: dict[int, int] = {}
    result = []
    for label in labels:
        if label not in renaming:
            renaming[label] = len(renaming)
        result.append(renaming[label])
    return tuple(result)


def _merge_with_map(
    state: OccurrenceState, proposal: Proposal,
) -> tuple[OccurrenceState, dict[int, int]]:
    left, right = proposal
    labels = set(state)
    if left not in labels or right not in labels or left == right:
        raise ValueError("proposal must join two current classes")
    lower, upper = min(left, right), max(left, right)
    raw = tuple(lower if label == upper else label for label in state)
    normalized = normalize_state(raw)
    mapping = {label: normalized[state.index(label)] for label in labels}
    return normalized, mapping


def _execute_subset(
    state: OccurrenceState, proposals: tuple[Proposal, ...], subset: tuple[int, ...],
) -> OccurrenceState:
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
            parent[max(left_root, right_root)] = min(left_root, right_root)
    return normalize_state(root(label) for label in state)


def quotient_outcomes(
    state: OccurrenceState, proposals: Iterable[Proposal],
) -> tuple[OccurrenceState, ...]:
    state = normalize_state(state)
    proposals = tuple(proposals)
    labels = set(state)
    if any(type(row) is not tuple or len(row) != 2
           or row[0] not in labels or row[1] not in labels or row[0] == row[1]
           for row in proposals):
        raise ValueError("invalid proposal family")
    return tuple(sorted({row.state for row in quotient_outcome_table(state, proposals)}))


def quotient_outcome_table(
    state: OccurrenceState, proposals: Iterable[Proposal],
) -> tuple[BooleanOutcome, ...]:
    state = normalize_state(state)
    proposals = tuple(proposals)
    labels = set(state)
    if any(type(row) is not tuple or len(row) != 2
           or row[0] not in labels or row[1] not in labels or row[0] == row[1]
           for row in proposals):
        raise ValueError("invalid proposal family")
    return tuple(
        of._seal(BooleanOutcome(
            subset, _execute_subset(state, proposals, subset), "",
        ))
        for size in range(len(proposals) + 1)
        for subset in combinations(range(len(proposals)), size)
    )


def boolean_independent(
    state: OccurrenceState, proposals: Iterable[Proposal],
) -> bool:
    proposals = tuple(proposals)
    return len(set(proposals)) == len(proposals) and (
        len(quotient_outcomes(state, proposals)) == 2 ** len(proposals)
    )


@lru_cache(maxsize=None)
def reachable_states(m: int) -> tuple[OccurrenceState, ...]:
    """BFS state enumeration, not a recursive set-partition generator."""

    if type(m) is not int or m < 1:
        raise ValueError("m must be positive")
    start = tuple(range(m))
    seen = {start}
    queue = [start]
    while queue:
        state = queue.pop(0)
        labels = tuple(sorted(set(state)))
        for proposal in combinations(labels, 2):
            target, _mapping = _merge_with_map(state, proposal)
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return tuple(sorted(seen))


def _cell(
    m: int, state: OccurrenceState, proposals: tuple[Proposal, ...],
) -> OccurrenceFoldCell:
    return of._seal(OccurrenceFoldCell(m, len(proposals), state, proposals, ""))


def _permutation_sign(sequence: tuple[Proposal, ...], canonical: tuple[Proposal, ...]) -> int:
    if set(sequence) != set(canonical) or len(sequence) != len(canonical):
        raise ValueError("proposal orientation transport is not a permutation")
    positions = {proposal: index for index, proposal in enumerate(canonical)}
    word = tuple(positions[proposal] for proposal in sequence)
    inversions = sum(word[left] > word[right]
                     for left in range(len(word))
                     for right in range(left + 1, len(word)))
    return -1 if inversions % 2 else 1


def _delete(cell: OccurrenceFoldCell, index: int) -> OccurrenceFoldCell:
    return _cell(cell.m, cell.state,
                 cell.proposals[:index] + cell.proposals[index + 1:])


def _execute(cell: OccurrenceFoldCell, index: int) -> tuple[OccurrenceFoldCell, int]:
    state, mapping = _merge_with_map(cell.state, cell.proposals[index])
    inherited = tuple(
        tuple(sorted((mapping[left], mapping[right])))
        for position, (left, right) in enumerate(cell.proposals)
        if position != index
    )
    if any(left == right for left, right in inherited) or len(set(inherited)) != len(inherited):
        raise AssertionError("Boolean cell face lost an independent coordinate")
    canonical = tuple(sorted(inherited))
    return _cell(cell.m, state, canonical), _permutation_sign(inherited, canonical)


def cell_boundary(cell: OccurrenceFoldCell) -> tuple[tuple[OccurrenceFoldCell, int], ...]:
    terms: dict[tuple[OccurrenceState, tuple[Proposal, ...]], int] = {}
    for index in range(cell.degree):
        alternating = -1 if index % 2 else 1
        executed, transport = _execute(cell, index)
        skipped = _delete(cell, index)
        for target, coefficient in (
            (executed, alternating * transport),
            (skipped, -alternating),
        ):
            key = (target.state, target.proposals)
            terms[key] = terms.get(key, 0) + coefficient
    return tuple(
        (_cell(cell.m, state, proposals), coefficient)
        for (state, proposals), coefficient in sorted(terms.items())
        if coefficient
    )


def _basis(m: int) -> tuple[tuple[OccurrenceFoldCell, ...], ...]:
    by_degree: list[list[OccurrenceFoldCell]] = [[] for _ in range(m)]
    for state in reachable_states(m):
        labels = tuple(sorted(set(state)))
        possible = tuple(combinations(labels, 2))
        for degree in range(len(possible) + 1):
            for chosen in combinations(possible, degree):
                if boolean_independent(state, chosen):
                    if degree >= m:
                        raise AssertionError("independent family exceeds rank m-1")
                    by_degree[degree].append(_cell(m, state, chosen))
    return tuple(tuple(sorted(rows, key=lambda cell: (cell.state, cell.proposals)))
                 for rows in by_degree)


def _boundary_matrix(
    lower: tuple[OccurrenceFoldCell, ...], upper: tuple[OccurrenceFoldCell, ...],
) -> Matrix:
    index = {(cell.state, cell.proposals): row for row, cell in enumerate(lower)}
    entries = [[0] * len(upper) for _ in lower]
    for column, cell in enumerate(upper):
        for target, coefficient in cell_boundary(cell):
            entries[index[(target.state, target.proposals)]][column] += coefficient
    return tuple(tuple(row) for row in entries)


def relabel_cell(
    cell: OccurrenceFoldCell, permutation: tuple[int, ...],
) -> tuple[OccurrenceFoldCell, int]:
    if tuple(sorted(permutation)) != tuple(range(cell.m)):
        raise ValueError("not a permutation of occurrence positions")
    raw_state = [0] * cell.m
    for old_position, new_position in enumerate(permutation):
        raw_state[new_position] = cell.state[old_position]
    state = normalize_state(raw_state)
    mapping = {
        label: state[permutation[cell.state.index(label)]] for label in set(cell.state)
    }
    inherited = tuple(
        tuple(sorted((mapping[left], mapping[right])))
        for left, right in cell.proposals
    )
    canonical = tuple(sorted(inherited))
    return _cell(cell.m, state, canonical), _permutation_sign(inherited, canonical)


def singleton_insert_cell(cell: OccurrenceFoldCell) -> OccurrenceFoldCell:
    return _cell(cell.m + 1, cell.state + (len(set(cell.state)),), cell.proposals)


def _signed_basis_matrix(
    source: tuple[OccurrenceFoldCell, ...], target: tuple[OccurrenceFoldCell, ...],
    images: Iterable[tuple[OccurrenceFoldCell, int]],
) -> Matrix:
    target_index = {(cell.state, cell.proposals): index
                    for index, cell in enumerate(target)}
    entries = [[0] * len(source) for _ in target]
    for column, (cell, sign) in enumerate(images):
        entries[target_index[(cell.state, cell.proposals)]][column] = sign
    return tuple(tuple(row) for row in entries)


def permutation_action_matrix(
    complex_: OccurrenceFoldComplex, degree: int, permutation: tuple[int, ...],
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


def _action_checked(
    cells: tuple[tuple[OccurrenceFoldCell, ...], ...], boundaries: tuple[Matrix, ...],
    m: int,
) -> bool:
    shell = OccurrenceFoldComplex(
        "shell", m, cells, tuple(map(len, cells)), boundaries, None,
        0, 0, 0, False, False, True, False, False, "",  # type: ignore[arg-type]
    )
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
    cells: tuple[tuple[OccurrenceFoldCell, ...], ...],
    boundaries: tuple[Matrix, ...], m: int,
) -> bool:
    if m == 1:
        return True
    previous = _basis(m - 1)
    previous_boundaries = tuple(
        _boundary_matrix(previous[degree - 1], previous[degree])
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


def _fixed_point_checked(m: int) -> bool:
    states = set(reachable_states(m))
    return tuple(range(m)) in states and all(
        _merge_with_map(state, proposal)[0] in states
        for state in states
        for proposal in combinations(sorted(set(state)), 2)
    )


def _candidate_family_count(m: int) -> int:
    return sum(
        2 ** len(tuple(combinations(sorted(set(state)), 2)))
        for state in reachable_states(m)
    )


def _proposal_enumeration_exhaustive(
    m: int, cells: tuple[tuple[OccurrenceFoldCell, ...], ...],
) -> bool:
    retained = {
        (cell.state, cell.proposals)
        for degree_cells in cells
        for cell in degree_cells
    }
    independently_enumerated = set()
    candidate_count = 0
    for state in reachable_states(m):
        labels = tuple(sorted(set(state)))
        possible = tuple(combinations(labels, 2))
        for degree in range(len(possible) + 1):
            for proposals in combinations(possible, degree):
                candidate_count += 1
                if boolean_independent(state, proposals):
                    independently_enumerated.add((state, proposals))
    return (
        candidate_count == _candidate_family_count(m)
        and retained == independently_enumerated
    )


@lru_cache(maxsize=4)
def _assemble(m: int) -> OccurrenceFoldComplex:
    if not 1 <= m <= 4:
        raise ValueError("the released occurrence-fiber census is m=1..4")
    cells = _basis(m)
    ranks = tuple(map(len, cells))
    boundaries = tuple(_boundary_matrix(cells[degree - 1], cells[degree])
                       for degree in range(1, m))
    certificate = ic.build_integral_chain_certificate(
        f"occurrence-fold/copy{m}", ranks, boundaries,
    )
    return of._seal(OccurrenceFoldComplex(
        f"occurrence-fold/copy{m}/v1", m, cells, ranks, boundaries, certificate,
        len(reachable_states(m)), _candidate_family_count(m), sum(ranks),
        _fixed_point_checked(m), _proposal_enumeration_exhaustive(m, cells),
        all(boolean_independent(cell.state, cell.proposals)
            for degree in cells for cell in degree),
        _action_checked(cells, boundaries, m),
        _singleton_checked(cells, boundaries, m), "",
    ))


def occurrence_fold_complex(m: int) -> OccurrenceFoldComplex:
    result = _assemble(m)
    if not occurrence_fold_complex_valid(result):
        raise AssertionError("invalid occurrence-fold complex")
    return result


def occurrence_fold_complex_valid(complex_: object) -> bool:
    def check() -> bool:
        return (
            of._seal_valid(complex_, OccurrenceFoldComplex)
            and type(complex_.m) is int and 1 <= complex_.m <= 4
            and complex_ == _assemble(complex_.m)
            and complex_.chain_ranks == tuple(map(len, complex_.cells))
            and ic.integral_chain_certificate_valid(complex_.chain_certificate)
            and complex_.chain_certificate.boundaries == complex_.boundaries
            and complex_.chain_certificate.square_zero
            and type(complex_.reachable_state_count) is int
            and complex_.reachable_state_count == len(reachable_states(complex_.m))
            and type(complex_.candidate_family_count) is int
            and complex_.candidate_family_count == _candidate_family_count(complex_.m)
            and type(complex_.admitted_cell_count) is int
            and complex_.admitted_cell_count == sum(complex_.chain_ranks)
            and type(complex_.reachable_fixed_point_checked) is bool
            and complex_.reachable_fixed_point_checked
            and type(complex_.proposal_family_enumeration_exhaustive) is bool
            and complex_.proposal_family_enumeration_exhaustive
            and type(complex_.all_cells_boolean_independent) is bool
            and complex_.all_cells_boolean_independent
            and type(complex_.symmetric_action_checked) is bool
            and complex_.symmetric_action_checked
            and type(complex_.singleton_insertion_checked) is bool
            and complex_.singleton_insertion_checked
        )
    return _fails_closed(check)
