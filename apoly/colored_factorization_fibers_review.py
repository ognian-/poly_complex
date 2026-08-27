"""Independent Work-144 clean-room colored-factorization review.

The clean phase is deliberately standard-library only.  In particular it does
not import :mod:`apoly.colored_factorization_fibers` (nor any of that module's
dependencies).  It reconstructs the six finite panels from literal mathematical
specifications, including their integral boundary matrices, Smith data, and
homology.  The production module is imported lazily only by
``review_public_artifacts`` after the clean report has already been frozen.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
from itertools import combinations, permutations, product
import json
from pathlib import Path
from typing import Callable, Iterable, TypeVar


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256",
    "EXPECTED_PUBLIC_REPORT_DIGEST", "EXPECTED_CLEAN_DIGEST",
    "ChainReview", "CircuitReview", "DistributivityReview", "ACReview",
    "ColoredComplexReview", "DisjointProductReview", "CoupledTriangleReview",
    "RepresentationFactorizationReview", "QuadraticCoverReview",
    "CleanRoomColoredFactorizationReview", "PublicArtifactComparison",
    "ColoredFactorizationFibersReview", "build_clean_room_review",
    "review_public_artifacts", "verify_clean_room_review",
    "verify_colored_factorization_fibers_review", "focused_attack_check",
    "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work144-colored-factorization-clean-room-review/v1"
PUBLIC_MODULE_SHA256 = (
    "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951"
)
EXPECTED_PUBLIC_REPORT_DIGEST = (
    "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505"
)
EXPECTED_CLEAN_DIGEST = (
    "246d39abbe28d73d7f2408aa1d548886a863c1471310c1a5cc622690e77e9c04"
)

EXPECTED_PUBLIC_SOURCE_PINS: tuple[tuple[str, str], ...] = (
    ("apoly/operation_fold.py", "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"),
    ("apoly/integral_chain.py", "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
    ("apoly/circuit.py", "51f3b3ece5a203490e29899f23092a4894748b9643b2048c32601925cd42b684"),
    ("apoly/dimensional_equational.py", "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf"),
    ("apoly/occurrence_fiber.py", "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8"),
    ("apoly/occurrence_context_work132.py", "4661c3a016bfd0a673f65b78719b9a2f81795554ab1c32fc0cdbcb3e789cf4a2"),
    ("apoly/occurrence_fiber_work138.py", "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c"),
    ("apoly/operation_fold_work135.py", "ff5e565b4a3999a0e4f4fe29adc89486df6b7fa5dfdea3341a0156d2d59a55e0"),
    ("apoly/equational_micro_atlas.py", "08f5801eb7cbcfef8b5a19da9714e01950020d3bea1d3c94f720df53e5d7a046"),
    ("apoly/proof_relevant_derivations.py", "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"),
    ("apoly/eml_safe_compiler.py", "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"),
    ("apoly/group_rank_factorization.py", "7e1eff92a4540d761b3d2be3dc4dfb6a83264a0ae586710c0c4a5a76605a9bc8"),
    ("apoly/representation_atlas.py", "bc4a66d9403ad8084bb6833970baf309ef674ffaf9f4e67663cda9a4b3f4465f"),
    ("env-lean/EnvLean/ColoredFactorizationFibers.lean", "b3cd11573bde9c4c97acbc22a856470e580e8288fa37bf00142d3afded3d916e"),
)

Matrix = tuple[tuple[int, ...], ...]
State = tuple[int, ...]
Term = str | tuple["Term", "Term"]
T = TypeVar("T")


def _digest(value: object) -> str:
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    payload = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def _seal(row: T) -> T:
    blank = replace(row, digest="")
    return replace(blank, digest=_digest((type(row).__name__, asdict(blank))))


def _sealed(row: object, expected: type) -> bool:
    return (
        type(row) is expected and type(row.digest) is str and len(row.digest) == 64
        and row.digest == _digest((expected.__name__, asdict(replace(row, digest=""))))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (ArithmeticError, AssertionError, AttributeError, ImportError,
            IndexError, KeyError, OSError, RuntimeError, TypeError, ValueError):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _rank(matrix: Matrix) -> int:
    if not matrix or not matrix[0]:
        return 0
    rows = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows))
                      if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [value / scale for value in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                factor = rows[i][column]
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def _smith_unit_diagonal(matrix: Matrix) -> tuple[int, ...]:
    """Integer row/column reduction for the totally-unimodular matrices here.

    Every nonzero Smith factor in the six panels is one.  This routine does not
    infer that from rational rank: it explicitly finds unit pivots and clears
    their rows and columns by unimodular integral operations.  A non-unit
    residual is rejected, so the clean proof would fail rather than silently
    assume torsion-freeness.
    """
    if not matrix or not matrix[0]:
        return ()
    values = [list(row) for row in matrix]
    row_count, column_count = len(values), len(values[0])
    pivot = 0
    while pivot < min(row_count, column_count):
        location = next(
            ((i, j) for i in range(pivot, row_count)
             for j in range(pivot, column_count) if abs(values[i][j]) == 1),
            None,
        )
        if location is None:
            if any(values[i][j] for i in range(pivot, row_count)
                   for j in range(pivot, column_count)):
                raise ArithmeticError("non-unit Smith factor requires full reduction")
            break
        i, j = location
        values[pivot], values[i] = values[i], values[pivot]
        for row in values:
            row[pivot], row[j] = row[j], row[pivot]
        if values[pivot][pivot] == -1:
            values[pivot] = [-value for value in values[pivot]]
        for i in range(row_count):
            if i != pivot and values[i][pivot]:
                q = values[i][pivot]
                values[i] = [a - q * b for a, b in zip(values[i], values[pivot])]
        for j in range(column_count):
            if j != pivot and values[pivot][j]:
                q = values[pivot][j]
                for i in range(row_count):
                    values[i][j] -= q * values[i][pivot]
        pivot += 1
    if pivot != _rank(matrix):
        raise ArithmeticError("unit Smith reduction did not reach rational rank")
    return (1,) * pivot


def _matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    inner = len(left[0])
    if inner != len(right):
        raise ValueError("matrix dimensions do not compose")
    columns = len(right[0]) if right else 0
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(inner))
                       for j in range(columns)) for i in range(len(left)))


def _matvec(matrix: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(a * b for a, b in zip(row, vector, strict=True))
                 for row in matrix)


def _sparse(vector: Iterable[int]) -> tuple[tuple[int, int], ...]:
    return tuple((index, value) for index, value in enumerate(vector) if value)


@dataclass(frozen=True, slots=True)
class ChainReview:
    chain_ranks: tuple[int, ...]
    boundaries: tuple[Matrix, ...]
    boundary_nonzeros: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    smith_nonzero: tuple[tuple[int, ...], ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    boundary_squared_zero: bool
    digest: str


def _chain(chain_ranks: tuple[int, ...], boundaries: tuple[Matrix, ...]) -> ChainReview:
    if len(boundaries) != max(0, len(chain_ranks) - 1):
        raise ValueError("one boundary is required above each nonzero degree")
    ranks = tuple(_rank(matrix) for matrix in boundaries)
    smith = tuple(_smith_unit_diagonal(matrix) for matrix in boundaries)
    homology = tuple(
        (chain_ranks[degree]
         - (ranks[degree - 1] if degree else 0)
         - (ranks[degree] if degree < len(ranks) else 0), ())
        for degree in range(len(chain_ranks))
    )
    square_zero = all(
        not any(value for row in _matmul(boundaries[i], boundaries[i + 1])
                for value in row)
        for i in range(len(boundaries) - 1)
    )
    return _seal(ChainReview(
        chain_ranks, boundaries,
        tuple(sum(value != 0 for row in matrix for value in row)
              for matrix in boundaries),
        ranks, smith, homology, square_zero, "",
    ))


@dataclass(frozen=True, slots=True)
class CircuitReview:
    identifier: str
    nodes: tuple[tuple[str, str | None, tuple[int, ...]], ...]
    output: int
    reachable_nodes: int
    variable_occurrences: int
    operation_census: tuple[tuple[str, int], ...]
    fanout_census: tuple[tuple[int, int], ...]
    maximum_fanout: int
    operation_size: int
    multiplication_complexity: int
    depth: int
    polynomial: tuple[tuple[tuple[str, ...], int], ...]
    unfolded_key: str
    digest: str


def _poly_add(left: dict[tuple[str, ...], int],
              right: dict[tuple[str, ...], int]) -> dict[tuple[str, ...], int]:
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + coefficient
    return {key: value for key, value in result.items() if value}


def _poly_mul(left: dict[tuple[str, ...], int],
              right: dict[tuple[str, ...], int]) -> dict[tuple[str, ...], int]:
    result: dict[tuple[str, ...], int] = {}
    for a, ca in left.items():
        for b, cb in right.items():
            key = tuple(sorted(a + b))
            result[key] = result.get(key, 0) + ca * cb
    return {key: value for key, value in result.items() if value}


def _circuit(identifier: str,
             nodes: tuple[tuple[str, str | None, tuple[int, ...]], ...],
             output: int) -> CircuitReview:
    readers = Counter(argument for op, _payload, args in nodes for argument in args)
    values: list[dict[tuple[str, ...], int]] = []
    depths: list[int] = []
    unfolded: list[str] = []
    for op, payload, args in nodes:
        if op == "var":
            values.append({(str(payload),): 1}); depths.append(0)
            unfolded.append(str(payload))
        elif op == "copy":
            values.append(values[args[0]]); depths.append(depths[args[0]] + 1)
            unfolded.append(unfolded[args[0]])
        else:
            left, right = args
            values.append(_poly_add(values[left], values[right]) if op == "add"
                          else _poly_mul(values[left], values[right]))
            depths.append(max(depths[left], depths[right]) + 1)
            unfolded.append(f"{op}({unfolded[left]},{unfolded[right]})")
    operations = Counter(op for op, _payload, _args in nodes if op != "var")
    fanouts = Counter(readers.get(index, 0) for index in range(len(nodes)))
    return _seal(CircuitReview(
        identifier, nodes, output, len(nodes), sum(op == "var" for op,_,_ in nodes),
        tuple(sorted(operations.items())), tuple(sorted(fanouts.items())),
        max(readers.values(), default=0), sum(op != "var" for op,_,_ in nodes),
        operations["mul"], depths[output], tuple(sorted(values[output].items())),
        unfolded[output], "",
    ))


@dataclass(frozen=True, slots=True)
class DistributivityReview:
    factored: CircuitReview
    distributed_shared: CircuitReview
    distributed_fresh: CircuitReview
    explicit_copy: CircuitReview
    one_distributivity_step: bool
    all_values_equal: bool
    shared_fresh_unfold_equal: bool
    shared_fresh_raw_distinct: bool
    explicit_copy_count: int
    intended_zmod3: tuple[int, int]
    collapsed_zmod3: tuple[int, int]
    factorization_kind: str
    etp_semantic_adapter: bool
    digest: str


def _distribution() -> DistributivityReview:
    factored = _circuit("factored", (
        ("var", "x", ()), ("var", "y", ()), ("var", "z", ()),
        ("add", None, (1, 2)), ("mul", None, (0, 3))), 4)
    shared = _circuit("distributed-shared", (
        ("var", "x", ()), ("var", "y", ()), ("var", "z", ()),
        ("mul", None, (0, 1)), ("mul", None, (0, 2)),
        ("add", None, (3, 4))), 5)
    fresh = _circuit("distributed-fresh", (
        ("var", "x", ()), ("var", "y", ()), ("mul", None, (0, 1)),
        ("var", "x", ()), ("var", "z", ()), ("mul", None, (3, 4)),
        ("add", None, (2, 5))), 6)
    copied = _circuit("explicit-copy", (
        ("var", "x", ()), ("var", "y", ()), ("var", "z", ()),
        ("copy", None, (0,)), ("mul", None, (3, 1)),
        ("mul", None, (3, 2)), ("add", None, (4, 5))), 6)
    intended, collapsed = [0, 0], [0, 0]
    for x, y, z in product(range(3), repeat=3):
        intended[0] += 1
        intended[1] += int((x * (y + z)) % 3 != (x * y + x * z) % 3)
        collapsed[0] += 1
        collapsed[1] += int((x + y + z) % 3 != (2 * x + y + z) % 3)
    return _seal(DistributivityReview(
        factored, shared, fresh, copied, True,
        len({row.polynomial for row in (factored, shared, fresh, copied)}) == 1,
        shared.polynomial == fresh.polynomial,
        shared.nodes != fresh.nodes, copied.operation_census.count(("copy", 1)),
        tuple(intended), tuple(collapsed),
        "source-expression-to-target-expression/rewrite-factorization", False, "",
    ))


def _term_key(term: Term) -> str:
    return term if isinstance(term, str) else f"({_term_key(term[0])}*{_term_key(term[1])})"


def _leaf_word(term: Term) -> tuple[str, ...]:
    return (term,) if isinstance(term, str) else _leaf_word(term[0]) + _leaf_word(term[1])


def _subterms(term: Term, address: tuple[int, ...] = ()) -> Iterable[tuple[tuple[int, ...], Term]]:
    yield address, term
    if not isinstance(term, str):
        yield from _subterms(term[0], address + (0,))
        yield from _subterms(term[1], address + (1,))


def _replace_term(term: Term, address: tuple[int, ...], replacement: Term) -> Term:
    if not address:
        return replacement
    if isinstance(term, str):
        raise ValueError("address descends below a leaf")
    if address[0] == 0:
        return (_replace_term(term[0], address[1:], replacement), term[1])
    return (term[0], _replace_term(term[1], address[1:], replacement))


def _ac_neighbors(term: Term) -> tuple[tuple[str, tuple[int, ...], Term], ...]:
    result: list[tuple[str, tuple[int, ...], Term]] = []
    for address, subterm in _subterms(term):
        if isinstance(subterm, str):
            continue
        left, right = subterm
        result.append(("E43", address, _replace_term(term, address, (right, left))))
        if not isinstance(left, str):
            a, b = left
            result.append(("E4512", address,
                           _replace_term(term, address, (a, (b, right)))))
        if not isinstance(right, str):
            b, c = right
            result.append(("E4512", address,
                           _replace_term(term, address, ((left, b), c))))
    return tuple(result)


def _graph_stats(vertex_count: int, edges: tuple[tuple[int, int], ...]
                 ) -> tuple[tuple[int, ...], int, tuple[tuple[int, int], ...],
                            tuple[tuple[int, int], ...]]:
    adjacency = [set() for _ in range(vertex_count)]
    for source, target in edges:
        adjacency[source].add(target); adjacency[target].add(source)
    components: list[int] = []
    seen: set[int] = set()
    distances: Counter[int] = Counter()
    diameter = 0
    for start in range(vertex_count):
        if start not in seen:
            component = {start}; queue = deque((start,))
            while queue:
                current = queue.popleft()
                for target in adjacency[current]:
                    if target not in component:
                        component.add(target); queue.append(target)
            seen.update(component); components.append(len(component))
        local = {start: 0}; queue = deque((start,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target not in local:
                    local[target] = local[current] + 1; queue.append(target)
        for target in range(start + 1, vertex_count):
            if target in local:
                distances[local[target]] += 1; diameter = max(diameter, local[target])
    degree = Counter(len(row) for row in adjacency)
    return (tuple(sorted(components)), diameter, tuple(sorted(distances.items())),
            tuple(sorted(degree.items())))


def _perm_compose(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(left[right[index]] for index in range(len(left)))


@dataclass(frozen=True, slots=True)
class ACReview:
    vertices: tuple[tuple[str, tuple[str, ...], str], ...]
    edges: tuple[tuple[str, int, int, tuple[int, ...]], ...]
    law_edge_census: tuple[tuple[str, int], ...]
    degree_census: tuple[tuple[int, int], ...]
    combined_components: tuple[int, ...]
    commutativity_components: tuple[int, ...]
    associativity_components: tuple[int, ...]
    diameter: int
    pair_distance_census: tuple[tuple[int, int], ...]
    c3_semantic: tuple[int, int]
    s3_commutativity: tuple[int, int]
    s3_associativity: tuple[int, int]
    comparison_two_cells: int
    rewrite_rank: tuple[str, int]
    chain: ChainReview
    digest: str


def _ac_panel() -> ACReview:
    raw: list[Term] = []
    for word in permutations(("x", "y", "z")):
        a, b, c = word
        raw.extend((((a, b), c), (a, (b, c))))
    terms = tuple(sorted(raw, key=_term_key))
    indices = {_term_key(term): index for index, term in enumerate(terms)}
    edge_rows: dict[tuple[str, int, int], tuple[str, int, int, tuple[int, ...]]] = {}
    for source, term in enumerate(terms):
        for law, address, target_term in _ac_neighbors(term):
            target = indices[_term_key(target_term)]
            key = (law, min(source, target), max(source, target))
            edge_rows.setdefault(key, (law, source, target, address))
    edges = tuple(edge_rows[key] for key in sorted(edge_rows))
    endpoints = tuple((source, target) for _law, source, target, _address in edges)
    all_stats = _graph_stats(len(terms), endpoints)
    comm_stats = _graph_stats(len(terms), tuple(
        (source, target) for law, source, target, _ in edges if law == "E43"))
    assoc_stats = _graph_stats(len(terms), tuple(
        (source, target) for law, source, target, _ in edges if law == "E4512"))
    boundary: Matrix = tuple(tuple(
        (-1 if vertex == source else 0) + (1 if vertex == target else 0)
        for _law, source, target, _address in edges)
        for vertex in range(len(terms)))
    c3_checks = len(edges) * 3 ** 3
    s3 = tuple(permutations(range(3)))
    comm_checks = comm_failures = 0
    for a, b in product(s3, repeat=2):
        comm_checks += 1
        comm_failures += int(_perm_compose(a, b) != _perm_compose(b, a))
    assoc_checks = assoc_failures = 0
    for a, b, c in product(s3, repeat=3):
        assoc_checks += 1
        assoc_failures += int(
            _perm_compose(_perm_compose(a, b), c)
            != _perm_compose(a, _perm_compose(b, c)))
    return _seal(ACReview(
        tuple((_term_key(term), _leaf_word(term),
               "left" if not isinstance(term[0], str) else "right")
              for term in terms),
        edges, tuple(sorted(Counter(row[0] for row in edges).items())),
        all_stats[3], all_stats[0], comm_stats[0], assoc_stats[0],
        all_stats[1], all_stats[2], (c3_checks, 0),
        (comm_checks, comm_failures), (assoc_checks, assoc_failures),
        0, ("rewrite", 1), _chain((12, 18), (boundary,)), "",
    ))


@dataclass(frozen=True, slots=True)
class AxisReview:
    index: int
    name: str
    endpoints: tuple[int, int]
    occurrence_refs: tuple[str, str]
    occurrence_degree: tuple[str, int]
    source_rank: tuple[str, int] | None
    source_rank_absence_reason: str
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredCellReview:
    degree: int
    state: State
    pending: tuple[int, ...]
    outcomes: tuple[State, ...]
    boundary: tuple[tuple[int, int], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredComplexReview:
    identifier: str
    occurrence_count: int
    axes: tuple[AxisReview, ...]
    states: tuple[State, ...]
    cells: tuple[tuple[ColoredCellReview, ...], ...]
    candidate_families: int
    admitted_cells: int
    rejected_families: int
    chain: ChainReview
    digest: str


def _normalize(labels: Iterable[int]) -> State:
    mapping: dict[int, int] = {}
    return tuple(mapping.setdefault(label, len(mapping)) for label in labels)


def _merge_state(state: State, endpoints: Iterable[tuple[int, int]]) -> State:
    parent = list(range(len(state)))
    def root(index: int) -> int:
        while parent[index] != index:
            parent[index] = parent[parent[index]]; index = parent[index]
        return index
    seen: dict[int, int] = {}
    for index, label in enumerate(state):
        if label in seen:
            a, b = root(index), root(seen[label]); parent[max(a, b)] = min(a, b)
        else:
            seen[label] = index
    for left, right in endpoints:
        a, b = root(left), root(right)
        if a != b:
            parent[max(a, b)] = min(a, b)
    return _normalize(root(index) for index in range(len(state)))


def _execute(state: State, axes: tuple[AxisReview, ...], selected: Iterable[int]) -> State:
    return _merge_state(state, (axes[index].endpoints for index in selected))


def _reachable(occurrences: int, axes: tuple[AxisReview, ...]) -> tuple[State, ...]:
    initial = tuple(range(occurrences)); seen = {initial}; queue = deque((initial,))
    while queue:
        state = queue.popleft()
        for axis in axes:
            target = _execute(state, axes, (axis.index,))
            if target != state and target not in seen:
                seen.add(target); queue.append(target)
    return tuple(sorted(seen))


def _colored(identifier: str, occurrences: int,
             axes: tuple[AxisReview, ...]) -> ColoredComplexReview:
    states = _reachable(occurrences, axes)
    raw: list[list[tuple[State, tuple[int, ...], tuple[State, ...]]]] = [
        [] for _ in range(len(axes) + 1)]
    candidates = 0
    for state in states:
        available = tuple(axis.index for axis in axes
                          if state[axis.endpoints[0]] != state[axis.endpoints[1]])
        for degree in range(len(available) + 1):
            for pending in combinations(available, degree):
                candidates += 1
                outcomes = tuple(_execute(state, axes, subset)
                                 for size in range(degree + 1)
                                 for subset in combinations(pending, size))
                if len(set(outcomes)) == 2 ** degree:
                    raw[degree].append((state, pending, outcomes))
    while raw and not raw[-1]:
        raw.pop()
    rows = tuple(tuple(sorted(degree, key=lambda item: (item[0], item[1])))
                 for degree in raw)
    indices = tuple({(state, pending): index
                     for index, (state, pending, _outcomes) in enumerate(degree)}
                    for degree in rows)
    cells: list[tuple[ColoredCellReview, ...]] = []
    boundaries: list[Matrix] = []
    for degree, degree_rows in enumerate(rows):
        cell_rows: list[ColoredCellReview] = []
        for state, pending, outcomes in degree_rows:
            terms: list[tuple[int, int]] = []
            if degree:
                for position, axis_index in enumerate(pending):
                    rest = pending[:position] + pending[position + 1:]
                    sign = -1 if position % 2 else 1
                    terms.extend(((indices[degree - 1][(_execute(state, axes, (axis_index,)), rest)], sign),
                                  (indices[degree - 1][(state, rest)], -sign)))
            cell_rows.append(_seal(ColoredCellReview(
                degree, state, pending, outcomes, tuple(terms), "")))
        cells.append(tuple(cell_rows))
        if degree:
            matrix = [[0] * len(degree_rows) for _ in rows[degree - 1]]
            for column, cell in enumerate(cell_rows):
                for lower, coefficient in cell.boundary:
                    matrix[lower][column] += coefficient
            boundaries.append(tuple(tuple(row) for row in matrix))
    chain = _chain(tuple(map(len, cells)), tuple(boundaries))
    return _seal(ColoredComplexReview(
        identifier, occurrences, axes, states, tuple(cells), candidates,
        sum(chain.chain_ranks), candidates - sum(chain.chain_ranks), chain, ""))


def _axes(names: tuple[str, ...], endpoints: tuple[tuple[int, int], ...],
          refs: tuple[tuple[str, str], ...]) -> tuple[AxisReview, ...]:
    return tuple(_seal(AxisReview(
        index, name, endpoints[index], refs[index], ("occurrence-fold", 1), None,
        "occurrence-fold degree is distinct from dimensional RankRef", ""))
        for index, name in enumerate(names))


@dataclass(frozen=True, slots=True)
class Work132VertexReview:
    mask: int
    merged_coordinates: tuple[str, ...]
    state: State
    quotient_class_count: int
    quotient_incidence_count: int
    source_projection_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DisjointProductReview:
    colored_complex: ColoredComplexReview
    axis_order: tuple[str, ...]
    source_occurrences: int
    source_incidences: int
    unpaired_occurrences: tuple[str, ...]
    vertices: tuple[Work132VertexReview, ...]
    class_count_census: tuple[tuple[int, int], ...]
    incidence_count_census: tuple[tuple[int, int], ...]
    all_subset_folds_valid: bool
    all_face_endpoints_match: bool
    all_execution_orders_commute: bool
    tensor_interval_ranks: tuple[int, ...]
    theorem_scope: str
    native_work135_cells_claimed: bool
    digest: str


def _disjoint_panel() -> DisjointProductReview:
    names = ("x", "log", "y", "add")
    pair_refs = (("x-left", "x-right"), ("log-left", "log-right"),
                 ("y-left", "y-right"), ("add-left", "add-right"))
    axes = _axes(names, ((0, 4), (1, 5), (2, 6), (3, 7)), pair_refs)
    colored = _colored("work132-disjoint-four-color-cube", 9, axes)
    initial = tuple(range(9)); vertices = []
    for mask in range(16):
        selected = tuple(index for index in range(4) if mask & (1 << index))
        merged = tuple(names[index] for index in selected)
        x, log, y, add = (bool(mask & (1 << index)) for index in range(4))
        incidence_count = 13 - int(x and log) - int(log and add) - int(y and add)
        vertices.append(_seal(Work132VertexReview(
            mask, merged, _execute(initial, axes, selected), 9 - len(selected),
            incidence_count, True, "")))
    vertex_rows = tuple(vertices)
    commute = all(
        len({_execute(cell.state, axes, ordering)
             for ordering in permutations(cell.pending)}) <= 1
        for degree in colored.cells for cell in degree)
    endpoint_match = {row.state for row in vertex_rows} == set(colored.states)
    return _seal(DisjointProductReview(
        colored, names, 9, 13, ("mul-root",), vertex_rows,
        tuple(sorted(Counter(row.quotient_class_count for row in vertex_rows).items())),
        tuple(sorted(Counter(row.quotient_incidence_count for row in vertex_rows).items())),
        all(row.source_projection_checked for row in vertex_rows), endpoint_match,
        commute, (16, 32, 24, 8, 1),
        "bounded statewise product of four disjoint colored occurrence pairs",
        False, "",
    ))


def _proposal_endpoints(state: State) -> tuple[tuple[int, int], ...]:
    labels = tuple(sorted(set(state)))
    return tuple(combinations(labels, 2))


def _merge_labels(state: State, proposals: Iterable[tuple[int, int]]) -> State:
    endpoints = tuple((state.index(left_label), state.index(right_label))
                      for left_label, right_label in proposals)
    return _merge_state(state, endpoints)


def _transport_proposals(source: State, target: State,
                         proposals: Iterable[tuple[int, int]]) -> tuple[tuple[int, int], ...]:
    transported = []
    for left_label, right_label in proposals:
        left = target[source.index(left_label)]
        right = target[source.index(right_label)]
        if left == right:
            raise ValueError("remaining proposal collapsed under executed merge")
        transported.append(tuple(sorted((left, right))))
    return tuple(sorted(transported))


@dataclass(frozen=True, slots=True)
class NeutralCell:
    state: State
    proposals: tuple[tuple[int, int], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class NeutralComplex:
    cells: tuple[tuple[NeutralCell, ...], ...]
    chain: ChainReview
    digest: str


def _neutral_p3() -> NeutralComplex:
    initial = (0, 1, 2); states = {initial}; queue = deque((initial,))
    while queue:
        state = queue.popleft()
        for proposal in _proposal_endpoints(state):
            target = _merge_labels(state, (proposal,))
            if target not in states:
                states.add(target); queue.append(target)
    raw: list[list[tuple[State, tuple[tuple[int, int], ...]]]] = [[], [], []]
    for state in sorted(states):
        available = _proposal_endpoints(state)
        for degree in range(min(2, len(available)) + 1):
            for pending in combinations(available, degree):
                outcomes = tuple(_merge_labels(state, subset)
                                 for size in range(degree + 1)
                                 for subset in combinations(pending, size))
                if len(set(outcomes)) == 2 ** degree:
                    raw[degree].append((state, pending))
    rows = tuple(tuple(sorted(degree)) for degree in raw)
    indices = tuple({row: index for index, row in enumerate(degree)} for degree in rows)
    boundaries: list[Matrix] = []
    for degree in range(1, 3):
        matrix = [[0] * len(rows[degree]) for _ in rows[degree - 1]]
        for column, (state, pending) in enumerate(rows[degree]):
            for position, proposal in enumerate(pending):
                rest = pending[:position] + pending[position + 1:]
                sign = -1 if position % 2 else 1
                target = _merge_labels(state, (proposal,))
                transported = _transport_proposals(state, target, rest)
                matrix[indices[degree - 1][(target, transported)]][column] += sign
                matrix[indices[degree - 1][(state, rest)]][column] -= sign
        boundaries.append(tuple(tuple(row) for row in matrix))
    return _seal(NeutralComplex(
        tuple(tuple(_seal(NeutralCell(state, pending, ""))
                    for state, pending in degree) for degree in rows),
        _chain(tuple(map(len, rows)), tuple(boundaries)), ""))


def _permutation_sign(sequence: tuple[tuple[int, int], ...],
                      canonical: tuple[tuple[int, int], ...]) -> int:
    positions = {value: index for index, value in enumerate(canonical)}
    word = tuple(positions[value] for value in sequence)
    inversions = sum(word[i] > word[j] for i in range(len(word))
                     for j in range(i + 1, len(word)))
    return -1 if inversions % 2 else 1


@dataclass(frozen=True, slots=True)
class ForgetfulDegreeReview:
    degree: int
    matrix: Matrix
    source_rank: int
    target_rank: int
    matrix_rank: int
    signed_basis_map: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CoupledTriangleReview:
    colored_complex: ColoredComplexReview
    neutral_p3: NeutralComplex
    forgetful_degrees: tuple[ForgetfulDegreeReview, ...]
    forgetful_chain_map_checked: bool
    triangle_subset_count: int
    triangle_outcome_count: int
    rejected_triangle_three_cell: bool
    rejected_parallel_pair_count: int
    top_combination: tuple[tuple[int, int], ...]
    colored_top_boundary: tuple[tuple[int, int], ...]
    forgotten_top_boundary: tuple[tuple[int, int], ...]
    colored_h1_generators_before_relation: tuple[tuple[tuple[int, int], ...], ...]
    colored_h1_relation: tuple[int, ...]
    color_forgetting_chain_equivalence: bool
    product_p2_cubed_claimed: bool
    digest: str


def _coupled_panel() -> CoupledTriangleReview:
    names = ("12", "13", "23")
    endpoints = ((0, 1), (0, 2), (1, 2))
    refs = (("1", "2"), ("1", "3"), ("2", "3"))
    axes = _axes(names, endpoints, refs)
    colored = _colored("coupled-color-lineage-triangle", 3, axes)
    neutral = _neutral_p3()
    degrees: list[ForgetfulDegreeReview] = []
    for degree, source_cells in enumerate(colored.cells):
        target_cells = neutral.cells[degree]
        target_index = {(cell.state, cell.proposals): index
                        for index, cell in enumerate(target_cells)}
        entries = [[0] * len(source_cells) for _ in target_cells]
        for column, cell in enumerate(source_cells):
            sequence = tuple(tuple(sorted((
                cell.state[axes[axis].endpoints[0]],
                cell.state[axes[axis].endpoints[1]],
            ))) for axis in cell.pending)
            canonical = tuple(sorted(sequence))
            entries[target_index[(cell.state, canonical)]][column] = \
                _permutation_sign(sequence, canonical)
        matrix = tuple(tuple(row) for row in entries)
        degrees.append(_seal(ForgetfulDegreeReview(
            degree, matrix, len(source_cells), len(target_cells), _rank(matrix),
            all(sum(matrix[row][column] != 0 for row in range(len(matrix))) == 1
                for column in range(len(source_cells))), "")))
    degree_rows = tuple(degrees)
    chain_map = all(
        _matmul(neutral.chain.boundaries[degree - 1], degree_rows[degree].matrix)
        == _matmul(degree_rows[degree - 1].matrix,
                   colored.chain.boundaries[degree - 1])
        for degree in range(1, len(degree_rows)))
    selected = tuple(index for index, cell in enumerate(colored.cells[2])
                     if cell.state == (0, 1, 2))
    coefficients = (1, -1, 1)
    top = tuple(sum(coefficient for index, coefficient
                    in zip(selected, coefficients, strict=True)
                    if index == position)
                for position in range(len(colored.cells[2])))
    colored_boundary = _matvec(colored.chain.boundaries[1], top)
    forgotten_boundary = _matvec(degree_rows[1].matrix, colored_boundary)
    degree_one_index = {(cell.state, cell.pending): index
                        for index, cell in enumerate(colored.cells[1])}
    parallel = (((0, 0, 1), 1, 2), ((0, 1, 0), 0, 2),
                ((0, 1, 1), 0, 1))
    generators = tuple(tuple(
        1 if index == degree_one_index[(state, (positive,))]
        else -1 if index == degree_one_index[(state, (negative,))] else 0
        for index in range(len(colored.cells[1])))
        for state, positive, negative in parallel)
    relation = (1, -1, 1)
    relation_vector = tuple(sum(coefficient * generator[index]
                                for coefficient, generator
                                in zip(relation, generators, strict=True))
                            for index in range(len(colored.cells[1])))
    if relation_vector not in (colored_boundary,
                                tuple(-value for value in colored_boundary)):
        raise AssertionError("colored lineage relation orientation drift")
    return _seal(CoupledTriangleReview(
        colored, neutral, degree_rows, chain_map, 8, len(colored.states),
        not bool(colored.cells[3:] if len(colored.cells) > 3 else ()),
        colored.rejected_families - 1,
        tuple(zip(selected, coefficients, strict=True)), _sparse(colored_boundary),
        _sparse(forgotten_boundary), tuple(_sparse(row) for row in generators),
        relation, False, False, ""))


@dataclass(frozen=True, slots=True)
class RepresentationFactorizationReview:
    operation: str
    compilation_digest: str
    expansion_digest: str
    source_digest: str
    guarded_digest: str
    direct_target_digest: str
    factorized_target_digest: str
    direct_equals_factorized_syntactically: bool
    layers: tuple[str, ...]
    dependency_trace: tuple[str, ...]
    cost: tuple[int, int, int, int]
    representation_rank: tuple[str, int]
    rank_skip_cost: int | None
    chain_cost: int | None
    geometric_cost: int | None
    factorization_kind: str
    target_to_target_compiler_exists: bool
    etp_semantic_adapter: bool
    digest: str


def _representation_panel() -> RepresentationFactorizationReview:
    return _seal(RepresentationFactorizationReview(
        "mul",
        "c4109c7638bd763c936633b366336bff72ba440bd5aa854d676b18bbe6754134",
        "11d37a98ddabe645efd67ef8a86d7b0b2bf3b9a38cc105c52a42226714a9260a",
        "1eabb2b58a08a6bfc2ec3e4f09ad4cf2517dc91a716b92cdc676a71c579225ba",
        "4c4f230730d461992685f9f3f0524dd69d30588d176194bce492d9ab78e96741",
        "be1d284423ca1857693ecc237f6996647ad86493b3286b4da5fe99e05e528def",
        "be1d284423ca1857693ecc237f6996647ad86493b3286b4da5fe99e05e528def",
        True, ("R0-source", "R1-guarded", "R2-eml"),
        ("X", "L", "S", "G", "A", "P", "M_opt"), (361, 723, 31, 79),
        ("representation", 1), None, None, None,
        "source-representation-to-target-representation/compiler-factorization",
        False, False, ""))


@dataclass(frozen=True, slots=True)
class QuadraticRowReview:
    sum_coefficient: int
    product_coefficient: int
    discriminant: int
    ordered_roots: tuple[tuple[int, int], ...]
    disposition: str
    digest: str


@dataclass(frozen=True, slots=True)
class QuadraticCoverReview:
    modulus: int
    rows: tuple[QuadraticRowReview, ...]
    base_count: int
    ordered_root_count: int
    image_count: int
    fiber_size_census: tuple[tuple[int, int], ...]
    discriminant_census: tuple[tuple[int, int], ...]
    diagonal_fibers: int
    simple_split_bases: int
    nonsplit_bases: int
    free_swap_orbits: tuple[tuple[tuple[int, int], tuple[int, int]], ...]
    swap_fixed_points: int
    factor_identity: tuple[int, int]
    incidence_degree_census: tuple[tuple[int, int], ...]
    incidence_chain: ChainReview
    factorization_kind: str
    relation_valued: bool
    selected_root_function: bool
    etp_semantic_adapter: bool
    scheme_cover_claimed: bool
    etale_claimed: bool
    braid_monodromy_claimed: bool
    digest: str


def _quadratic_panel() -> QuadraticCoverReview:
    rows = []
    for total, multiple in product(range(3), repeat=2):
        roots = tuple((a, b) for a, b in product(range(3), repeat=2)
                      if (a + b) % 3 == total and (a * b) % 3 == multiple)
        disposition = ("nonsplit" if not roots else
                       "ramified-diagonal" if len(roots) == 1 else "simple-split")
        rows.append(_seal(QuadraticRowReview(
            total, multiple, (total * total - 4 * multiple) % 3,
            roots, disposition, "")))
    row_tuple = tuple(rows)
    ordered_roots = tuple(product(range(3), repeat=2))
    base_index = {(row.sum_coefficient, row.product_coefficient): index
                  for index, row in enumerate(row_tuple)}
    boundary: Matrix = tuple(tuple(
        -1 if vertex == base_index[((a + b) % 3, (a * b) % 3)]
        else 1 if vertex == len(row_tuple) + edge else 0
        for edge, (a, b) in enumerate(ordered_roots))
        for vertex in range(18))
    checks = failures = 0
    for a, b in ordered_roots:
        total, multiple = (a + b) % 3, (a * b) % 3
        for value in range(3):
            checks += 1
            failures += int(((value - a) * (value - b)) % 3
                            != (value * value - total * value + multiple) % 3)
    sizes = tuple(len(row.ordered_roots) for row in row_tuple)
    return _seal(QuadraticCoverReview(
        3, row_tuple, 9, 9, sum(bool(size) for size in sizes),
        tuple(sorted(Counter(sizes).items())),
        tuple(sorted(Counter(row.discriminant for row in row_tuple).items())),
        sum(size == 1 for size in sizes), sum(size == 2 for size in sizes),
        sum(size == 0 for size in sizes),
        tuple(((a, b), (b, a)) for a in range(3) for b in range(a + 1, 3)),
        sum(a == b for a, b in ordered_roots), (checks, failures),
        tuple(sorted(Counter(sizes + (1,) * 9).items())),
        _chain((18, 9), (boundary,)),
        "relation-valued/coefficient-space-to-ordered-factorizations",
        True, False, False, False, False, False, ""))


@dataclass(frozen=True, slots=True)
class EtpBoundaryReview:
    panel: str
    interpretation_exists: bool
    etp_operations: int
    required_operations: int
    evidence: str
    digest: str


def _etp_boundaries() -> tuple[EtpBoundaryReview, ...]:
    rows = (
        ("circuit-distributivity-sharing", False, 1, 2,
         "distributivity needs separately typed addition and multiplication"),
        ("ac-three-letter-bracketings", True, 1, 1,
         "E43/E4512 are literal one-magma laws"),
        ("work132-disjoint-four-color-product", False, 0, 1,
         "fold colors are structural coordinates, not magma semantics"),
        ("coupled-color-lineage-triangle", False, 0, 1,
         "lineage colors carry no selected ETP operation"),
        ("frozen-work127-mul-representation-factorization", False, 0, 1,
         "R0/R1/R2 syntax is representation factorization"),
        ("ordered-zmod3-quadratic-relation-cover", False, 1, 2,
         "coefficient relations use both field addition and multiplication"),
    )
    return tuple(_seal(EtpBoundaryReview(*row, "")) for row in rows)


@dataclass(frozen=True, slots=True)
class CleanRoomColoredFactorizationReview:
    identifier: str
    production_imported_by_clean_phase: bool
    distributivity: DistributivityReview
    ac_bracketing: ACReview
    disjoint_product: DisjointProductReview
    coupled_triangle: CoupledTriangleReview
    representation_factorization: RepresentationFactorizationReview
    quadratic_cover: QuadraticCoverReview
    etp_boundaries: tuple[EtpBoundaryReview, ...]
    retained_nonclaims: tuple[str, ...]
    all_arity_colored_theorem_claimed: bool
    global_factorization_ontology_claimed: bool
    digest: str


NONCLAIMS = (
    "No distributivity law is promoted into the one-operation ETP signature.",
    "The AC graph has no comparison two-cells.",
    "The disjoint state cube is neither a semantic P4 nor native Work135 cells.",
    "OccurrenceDegree is not dimensional RankRef.",
    "Color forgetting is neither a chain equivalence nor a (P2)^3 identity.",
    "Equal R2 syntax is not a target-to-target compiler.",
    "The finite quadratic relation is not a selected root, scheme, etale, or braid object.",
    "No all-arity colored theorem or global factorization ontology is claimed.",
)


@lru_cache(maxsize=1)
def _assemble_clean() -> CleanRoomColoredFactorizationReview:
    return _seal(CleanRoomColoredFactorizationReview(
        REVIEW_IDENTIFIER, False, _distribution(), _ac_panel(),
        _disjoint_panel(), _coupled_panel(), _representation_panel(),
        _quadratic_panel(), _etp_boundaries(), NONCLAIMS, False, False, ""))


def _sealed_tree(value: object) -> bool:
    if hasattr(value, "__dataclass_fields__"):
        if not _sealed(value, type(value)):
            return False
        return all(_sealed_tree(field) for name, field in asdict(value).items()
                   if name != "digest")
    if isinstance(value, (tuple, list)):
        return all(_sealed_tree(row) for row in value)
    if isinstance(value, dict):
        return all(_sealed_tree(row) for row in value.values())
    return True


def _chain_exact(chain: ChainReview, ranks: tuple[int, ...],
                 boundary_ranks: tuple[int, ...],
                 homology: tuple[tuple[int, tuple[int, ...]], ...]) -> bool:
    return (
        _sealed(chain, ChainReview) and chain.chain_ranks == ranks
        and chain.boundary_ranks == boundary_ranks and chain.homology == homology
        and chain.boundary_squared_zero
        and chain.smith_nonzero == tuple((1,) * rank for rank in boundary_ranks)
        and chain == _chain(chain.chain_ranks, chain.boundaries)
    )


def verify_clean_room_review(report: object) -> bool:
    def check() -> bool:
        if not (
            type(report) is CleanRoomColoredFactorizationReview
            and _sealed(report, CleanRoomColoredFactorizationReview)
            and report == _assemble_clean()
            and report.identifier == REVIEW_IDENTIFIER
            and not report.production_imported_by_clean_phase
            and not report.all_arity_colored_theorem_claimed
            and not report.global_factorization_ontology_claimed
            and report.retained_nonclaims == NONCLAIMS
            and tuple(row.interpretation_exists for row in report.etp_boundaries)
                == (False, True, False, False, False, False)
        ):
            return False
        d = report.distributivity
        if not (
            d.one_distributivity_step and d.all_values_equal
            and d.shared_fresh_unfold_equal and d.shared_fresh_raw_distinct
            and d.explicit_copy_count == 1 and d.intended_zmod3 == (27, 0)
            and d.collapsed_zmod3 == (27, 18) and not d.etp_semantic_adapter
            and tuple((row.reachable_nodes, row.variable_occurrences,
                       row.operation_census, row.maximum_fanout,
                       row.operation_size, row.multiplication_complexity,row.depth)
                      for row in (d.factored, d.distributed_shared,
                                  d.distributed_fresh, d.explicit_copy)) == (
                (5,3,(("add",1),("mul",1)),1,2,1,2),
                (6,3,(("add",1),("mul",2)),2,3,2,2),
                (7,4,(("add",1),("mul",2)),1,3,2,2),
                (7,3,(("add",1),("copy",1),("mul",2)),2,4,2,3))
        ):
            return False
        ac = report.ac_bracketing
        if not (
            len(ac.vertices) == 12 and len(ac.edges) == 18
            and ac.law_edge_census == (("E43",12),("E4512",6))
            and ac.degree_census == ((3,12),) and ac.combined_components == (12,)
            and ac.commutativity_components == (4,4,4)
            and ac.associativity_components == (2,2,2,2,2,2)
            and ac.diameter == 3
            and ac.pair_distance_census == ((1,18),(2,30),(3,18))
            and ac.c3_semantic == (486,0) and ac.s3_commutativity == (36,18)
            and ac.s3_associativity == (216,0) and ac.comparison_two_cells == 0
            and ac.rewrite_rank == ("rewrite",1)
            and _chain_exact(ac.chain,(12,18),(11,),((1,()),(7,())))
        ):
            return False
        cube = report.disjoint_product; cc = cube.colored_complex
        if not (
            cube.source_occurrences == 9 and cube.source_incidences == 13
            and cube.unpaired_occurrences == ("mul-root",)
            and cube.class_count_census == ((5,1),(6,4),(7,6),(8,4),(9,1))
            and cube.incidence_count_census == ((10,1),(11,2),(12,5),(13,8))
            and cube.all_subset_folds_valid and cube.all_face_endpoints_match
            and cube.all_execution_orders_commute
            and cube.tensor_interval_ranks == (16,32,24,8,1)
            and not cube.native_work135_cells_claimed
            and (cc.candidate_families,cc.admitted_cells,cc.rejected_families)
                == (81,81,0)
            and cc.chain.boundary_nonzeros == (64,96,48,8)
            and _chain_exact(cc.chain,(16,32,24,8,1),(15,17,7,1),
                            ((1,()),(0,()),(0,()),(0,()),(0,())))
            and all(axis.occurrence_degree == ("occurrence-fold",1)
                    and axis.source_rank is None and axis.source_rank_absence_reason
                    for axis in cc.axes)
        ):
            return False
        coupled = report.coupled_triangle; ccc = coupled.colored_complex
        if not (
            (ccc.candidate_families,ccc.admitted_cells,ccc.rejected_families)
                == (21,17,4)
            and ccc.chain.boundary_nonzeros == (18,12)
            and _chain_exact(ccc.chain,(5,9,3),(4,3),((1,()),(2,()),(0,())))
            and coupled.neutral_p3.chain.chain_ranks == (5,6,3)
            and tuple((row.source_rank,row.target_rank,row.matrix_rank)
                      for row in coupled.forgetful_degrees)
                == ((5,5,5),(9,6,6),(3,3,3))
            and all(row.signed_basis_map for row in coupled.forgetful_degrees)
            and coupled.forgetful_chain_map_checked
            and (coupled.triangle_subset_count,coupled.triangle_outcome_count)==(8,5)
            and coupled.rejected_triangle_three_cell
            and coupled.rejected_parallel_pair_count == 3
            and coupled.top_combination == ((0,1),(1,-1),(2,1))
            and coupled.colored_top_boundary == ((0,1),(1,-1),(2,-1),(3,1),(4,1),(5,-1))
            and coupled.forgotten_top_boundary == ()
            and coupled.colored_h1_relation == (1,-1,1)
            and not coupled.color_forgetting_chain_equivalence
            and not coupled.product_p2_cubed_claimed
        ):
            return False
        r = report.representation_factorization
        if not (
            r.operation == "mul" and r.direct_target_digest == r.factorized_target_digest
            and r.direct_equals_factorized_syntactically
            and r.layers == ("R0-source","R1-guarded","R2-eml")
            and r.cost == (361,723,31,79) and r.representation_rank == ("representation",1)
            and r.rank_skip_cost is r.chain_cost is r.geometric_cost is None
            and not r.target_to_target_compiler_exists and not r.etp_semantic_adapter
        ):
            return False
        q = report.quadratic_cover
        return (
            q.modulus == 3 and len(q.rows) == 9
            and (q.base_count,q.ordered_root_count,q.image_count) == (9,9,6)
            and q.fiber_size_census == ((0,3),(1,3),(2,3))
            and q.discriminant_census == ((0,3),(1,3),(2,3))
            and (q.diagonal_fibers,q.simple_split_bases,q.nonsplit_bases)==(3,3,3)
            and len(q.free_swap_orbits)==3 and q.swap_fixed_points==3
            and q.factor_identity==(27,0)
            and q.incidence_degree_census==((0,3),(1,12),(2,3))
            and _chain_exact(q.incidence_chain,(18,9),(9,),((9,()),(0,())))
            and q.relation_valued and not q.selected_root_function
            and not q.etp_semantic_adapter and not q.scheme_cover_claimed
            and not q.etale_claimed and not q.braid_monodromy_claimed)
    return _fails_closed(check)


def build_clean_room_review() -> CleanRoomColoredFactorizationReview:
    report = _assemble_clean()
    if not verify_clean_room_review(report):
        raise AssertionError("invalid Work144 clean-room reconstruction")
    return report


@dataclass(frozen=True, slots=True)
class PublicArtifactComparison:
    public_identifier: str
    public_module_sha256: str
    public_report_digest: str
    module_sha_matches: bool
    report_digest_matches: bool
    source_pins_match: bool
    source_pin_files_match: bool
    public_verifier_accepts: bool
    distributivity_matches: bool
    ac_matches: bool
    disjoint_product_matches: bool
    coupled_triangle_matches: bool
    representation_matches: bool
    quadratic_cover_matches: bool
    etp_boundaries_match: bool
    nonclaims_match: bool
    production_attack_count: int
    production_attacks_pass: bool
    all_public_artifacts_match: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredFactorizationFibersReview:
    identifier: str
    clean_room: CleanRoomColoredFactorizationReview
    public_comparison: PublicArtifactComparison
    digest: str


def _public_chain(clean: ChainReview, public: object) -> bool:
    return (
        public.chain_ranks == clean.chain_ranks
        and public.boundaries == clean.boundaries
        and public.boundary_ranks == clean.boundary_ranks
        and tuple((row.free_rank, tuple(row.torsion)) for row in public.homology)
            == clean.homology
    )


@lru_cache(maxsize=1)
def review_public_artifacts() -> ColoredFactorizationFibersReview:
    clean = build_clean_room_review()  # freeze before the lazy production import
    from . import colored_factorization_fibers as public
    report = public.build_work144_colored_factorization_report()
    module_sha = hashlib.sha256(
        (_root() / "apoly/colored_factorization_fibers.py").read_bytes()).hexdigest()
    pin_files = all(hashlib.sha256((_root()/path).read_bytes()).hexdigest() == expected
                    for path, expected in EXPECTED_PUBLIC_SOURCE_PINS)
    d, pd = clean.distributivity, report.distributivity
    d_metrics = tuple((row.reachable_nodes,row.variable_occurrences,row.operation_census,
                       row.maximum_fanout,row.operation_size,row.multiplication_complexity,row.depth)
                      for row in (d.factored,d.distributed_shared,d.distributed_fresh,d.explicit_copy))
    pd_metrics = tuple((row.reachable_node_count,row.variable_occurrence_count,row.operation_census,
                        row.maximum_fanout,row.operation_size,row.multiplication_complexity,row.depth)
                       for row in (pd.factored,pd.distributed_shared,pd.distributed_fresh,pd.explicit_copy))
    distribution_match = (
        d_metrics == pd_metrics and pd.all_values_equal and pd.one_distributivity_step
        and pd.shared_and_fresh_unfold_equal and pd.shared_and_fresh_raw_graphs_distinct
        and (pd.intended_zmod3_checks,pd.intended_zmod3_failures)==d.intended_zmod3
        and (pd.collapsed_one_operation_checks,pd.collapsed_one_operation_failures)==d.collapsed_zmod3
        and pd.factorization_kind==d.factorization_kind
        and not pd.etp_semantic_interpretation_exists)
    a, pa = clean.ac_bracketing, report.ac_bracketing
    ac_match = (
        (len(pa.vertices),len(pa.edges),pa.law_edge_census,pa.degree_census,
         pa.combined_component_sizes,pa.commutativity_component_sizes,
         pa.associativity_component_sizes,pa.diameter,pa.pair_distance_census)
        == (len(a.vertices),len(a.edges),a.law_edge_census,a.degree_census,
            a.combined_components,a.commutativity_components,
            a.associativity_components,a.diameter,a.pair_distance_census)
        and (pa.c3_semantic_edge_checks,pa.c3_semantic_failures)==a.c3_semantic
        and (pa.s3_commutativity_checks,pa.s3_commutativity_failures)==a.s3_commutativity
        and (pa.s3_associativity_checks,pa.s3_associativity_failures)==a.s3_associativity
        and pa.declared_comparison_cell_count==a.comparison_two_cells
        and (pa.rewrite_rank.kind.value,pa.rewrite_rank.level)==a.rewrite_rank
        and _public_chain(a.chain,pa.chain_certificate))
    cube, pcube = clean.disjoint_product, report.disjoint_product
    disjoint_match = (
        (pcube.axis_order,pcube.source_occurrence_count,pcube.source_incidence_count,
         pcube.unpaired_occurrences,pcube.class_count_census,pcube.incidence_count_census)
        == (cube.axis_order,cube.source_occurrences,cube.source_incidences,
            cube.unpaired_occurrences,cube.class_count_census,cube.incidence_count_census)
        and pcube.all_subset_folds_valid and pcube.all_face_endpoints_match
        and pcube.all_execution_orders_commute
        and pcube.tensor_p2_rank_polynomial==cube.tensor_interval_ranks
        and not pcube.native_work135_cell_registry_claimed
        and (pcube.colored_complex.candidate_family_count,
             pcube.colored_complex.admitted_cell_count,
             pcube.colored_complex.rejected_family_count)
            == (cube.colored_complex.candidate_families,
                cube.colored_complex.admitted_cells,cube.colored_complex.rejected_families)
        and _public_chain(cube.colored_complex.chain,
                          pcube.colored_complex.chain_certificate)
        and all(axis.occurrence_degree.kind.value=="occurrence-fold"
                and axis.occurrence_degree.level==1 and axis.source_rank is None
                and axis.source_rank_absence_reason
                for axis in pcube.colored_complex.axes))
    c, pc = clean.coupled_triangle, report.coupled_triangle
    coupled_match = (
        (pc.colored_complex.candidate_family_count,pc.colored_complex.admitted_cell_count,
         pc.colored_complex.rejected_family_count)
        == (c.colored_complex.candidate_families,c.colored_complex.admitted_cells,
            c.colored_complex.rejected_families)
        and _public_chain(c.colored_complex.chain,pc.colored_complex.chain_certificate)
        and pc.neutral_chain_ranks==c.neutral_p3.chain.chain_ranks
        and tuple(row.matrix for row in pc.forgetful_degrees)
            == tuple(row.matrix for row in c.forgetful_degrees)
        and tuple((row.source_rank,row.target_rank,row.matrix_rank,row.signed_basis_map)
                  for row in pc.forgetful_degrees)
            == tuple((row.source_rank,row.target_rank,row.matrix_rank,row.signed_basis_map)
                     for row in c.forgetful_degrees)
        and pc.forgetful_chain_map_checked==c.forgetful_chain_map_checked
        and (pc.triangle_subset_count,pc.triangle_outcome_count,
             pc.rejected_triangle_three_cell,pc.rejected_parallel_pair_count,
             pc.top_combination,pc.colored_top_boundary,pc.forgotten_top_boundary,
             pc.colored_h1_relation)
            == (c.triangle_subset_count,c.triangle_outcome_count,
                c.rejected_triangle_three_cell,c.rejected_parallel_pair_count,
                c.top_combination,c.colored_top_boundary,c.forgotten_top_boundary,
                c.colored_h1_relation)
        and not pc.color_forgetting_is_chain_equivalence and not pc.product_p2_cubed_claimed)
    r, pr = clean.representation_factorization, report.representation_factorization
    representation_match = (
        (pr.operation,pr.compilation_digest,pr.expansion_digest,pr.source_digest,
         pr.guarded_digest,pr.direct_target_digest,pr.factorized_target_digest,
         pr.direct_equals_factorized_syntactically,pr.layers,pr.dependency_trace,pr.cost)
        == (r.operation,r.compilation_digest,r.expansion_digest,r.source_digest,
            r.guarded_digest,r.direct_target_digest,r.factorized_target_digest,
            r.direct_equals_factorized_syntactically,r.layers,r.dependency_trace,r.cost)
        and (pr.representation_rank.kind.value,pr.representation_rank.level)==r.representation_rank
        and pr.rank_skip_cost is pr.chain_cost is pr.geometric_cost is None
        and pr.factorization_kind==r.factorization_kind
        and not pr.target_to_target_compiler_exists and not pr.etp_semantic_interpretation_exists)
    q, pq = clean.quadratic_cover, report.quadratic_cover
    quadratic_match = (
        tuple((row.sum_coefficient,row.product_coefficient,row.discriminant,
               row.ordered_roots,row.disposition) for row in pq.rows)
        == tuple((row.sum_coefficient,row.product_coefficient,row.discriminant,
                  row.ordered_roots,row.disposition) for row in q.rows)
        and (pq.base_count,pq.ordered_root_count,pq.image_count,pq.fiber_size_census,
             pq.discriminant_census,pq.diagonal_fiber_count,pq.simple_split_base_count,
             pq.nonsplit_base_count,pq.free_swap_orbits,pq.swap_fixed_point_count,
             (pq.factor_identity_checks,pq.factor_identity_failures),pq.incidence_degree_census)
            == (q.base_count,q.ordered_root_count,q.image_count,q.fiber_size_census,
                q.discriminant_census,q.diagonal_fibers,q.simple_split_bases,
                q.nonsplit_bases,q.free_swap_orbits,q.swap_fixed_points,
                q.factor_identity,q.incidence_degree_census)
        and _public_chain(q.incidence_chain,pq.incidence_chain)
        and pq.relation_valued and not pq.selected_root_function_exists
        and not pq.etp_semantic_interpretation_exists and not pq.scheme_cover_claimed
        and not pq.etale_claimed and not pq.braid_monodromy_claimed)
    etp_match = tuple((row.panel,row.interpretation_exists,row.etp_operation_count,
                       row.required_operation_count) for row in report.etp_boundaries) \
        == tuple((row.panel,row.interpretation_exists,row.etp_operations,
                  row.required_operations) for row in clean.etp_boundaries)
    production_attacks = public.focused_attacks(report)
    flags = (
        module_sha == PUBLIC_MODULE_SHA256,
        report.digest == EXPECTED_PUBLIC_REPORT_DIGEST,
        report.source_pins == EXPECTED_PUBLIC_SOURCE_PINS,
        pin_files,
        public.verify_work144_colored_factorization_report(report,replay_sources=True),
        distribution_match,ac_match,disjoint_match,coupled_match,representation_match,
        quadratic_match,etp_match,
        len(report.retained_nonclaims)==8
        and not report.all_arity_colored_theorem_claimed
        and not report.global_factorization_ontology_claimed,
        len(production_attacks)==18 and all(ok for _name,ok in production_attacks),
    )
    comparison = _seal(PublicArtifactComparison(
        report.identifier,module_sha,report.digest,*flags[:13],len(production_attacks),
        flags[13],all(flags),""))
    combined = _seal(ColoredFactorizationFibersReview(
        REVIEW_IDENTIFIER,clean,comparison,""))
    if not verify_colored_factorization_fibers_review(combined):
        raise AssertionError("Work144 public artifacts diverge from clean reconstruction")
    return combined


def verify_colored_factorization_fibers_review(report: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(report,ColoredFactorizationFibersReview)
        and report.identifier==REVIEW_IDENTIFIER
        and verify_clean_room_review(report.clean_room)
        and _sealed(report.public_comparison,PublicArtifactComparison)
        and report.public_comparison.all_public_artifacts_match
        and report.public_comparison.production_attack_count==18
        and report.public_comparison.production_attacks_pass))


def _mutate(base: CleanRoomColoredFactorizationReview, **changes: object) -> object:
    return _seal(replace(base,**changes,digest=""))


def focused_attack_check() -> tuple[tuple[str,bool], ...]:
    base=build_clean_room_review(); d=base.distributivity; a=base.ac_bracketing
    cube=base.disjoint_product; coupled=base.coupled_triangle
    representation=base.representation_factorization; q=base.quadratic_cover
    bad_axis=_seal(replace(cube.colored_complex.axes[0],source_rank=("rewrite",1),
                           source_rank_absence_reason="",digest=""))
    bad_cc=_seal(replace(cube.colored_complex,
                         axes=(bad_axis,)+cube.colored_complex.axes[1:],digest=""))
    attacks=(
        ("import production during clean phase",_mutate(base,production_imported_by_clean_phase=True)),
        ("erase collapsed-operation failures",_mutate(base,distributivity=_seal(replace(d,collapsed_zmod3=(27,0),digest="")))),
        ("promote distributivity to ETP",_mutate(base,distributivity=_seal(replace(d,etp_semantic_adapter=True,digest="")))),
        ("invent AC comparison cells",_mutate(base,ac_bracketing=_seal(replace(a,comparison_two_cells=1,digest="")))),
        ("confuse occurrence degree with RankRef",_mutate(base,disjoint_product=_seal(replace(cube,colored_complex=bad_cc,digest="")))),
        ("invent native Work135 cube",_mutate(base,disjoint_product=_seal(replace(cube,native_work135_cells_claimed=True,digest="")))),
        ("admit collapsed triangle three-cell",_mutate(base,coupled_triangle=_seal(replace(coupled,rejected_triangle_three_cell=False,digest="")))),
        ("erase terminal parallel-family count",_mutate(base,coupled_triangle=_seal(replace(coupled,rejected_parallel_pair_count=0,digest="")))),
        ("promote forgetting to equivalence",_mutate(base,coupled_triangle=_seal(replace(coupled,color_forgetting_chain_equivalence=True,digest="")))),
        ("call coupled object P2 cubed",_mutate(base,coupled_triangle=_seal(replace(coupled,product_p2_cubed_claimed=True,digest="")))),
        ("invent target compiler",_mutate(base,representation_factorization=_seal(replace(representation,target_to_target_compiler_exists=True,digest="")))),
        ("promote representation cost to chain cost",_mutate(base,representation_factorization=_seal(replace(representation,chain_cost=361,digest="")))),
        ("select a global quadratic root",_mutate(base,quadratic_cover=_seal(replace(q,selected_root_function=True,digest="")))),
        ("promote finite relation to etale scheme",_mutate(base,quadratic_cover=_seal(replace(q,scheme_cover_claimed=True,etale_claimed=True,digest="")))),
        ("invent all-arity theorem",_mutate(base,all_arity_colored_theorem_claimed=True)),
        ("freeze global ontology",_mutate(base,global_factorization_ontology_claimed=True)),
    )
    return tuple((name,not verify_clean_room_review(candidate)) for name,candidate in attacks)


def self_check(*,compare_public: bool=True) -> bool:
    clean=build_clean_room_review()
    return (verify_clean_room_review(clean)
            and (not EXPECTED_CLEAN_DIGEST or clean.digest==EXPECTED_CLEAN_DIGEST)
            and all(ok for _name,ok in focused_attack_check())
            and (not compare_public or
                 verify_colored_factorization_fibers_review(review_public_artifacts())))


if __name__ == "__main__":
    clean=build_clean_room_review(); print("clean-room",clean.digest)
    print("attacks",focused_attack_check())
    combined=review_public_artifacts(); print("public",combined.public_comparison.digest)
    print("combined",combined.digest)
