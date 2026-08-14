"""A faithful finite rewrite fiber and its genuine 2-dimensional cells.

This module is the work-44 replacement for the historical endpoint-level
``apoly.squier`` diagnostics.  It deliberately proves a *small exact theorem*
rather than making a global rewriting claim.

The syntax universe used by :func:`build_x_fiber` consists of rooted trees
over the alphabet ``{x}``, constants ``{0,1}``, and constructors ``ADD`` and
``MUL``.  Its size is the number of leaves plus constructor nodes.  ADD and
MUL are represented as sorted variadic nodes, so flattening and sorting give
an explicit quotient by associativity and commutativity (AC).  The default
bounds are four leaves and three constructors.  Every AC class in this
declared grammar is enumerated directly, and a second pair-closure enumeration
is provided as an independent recount.

The rewrite laws are the sound oriented laws

``ADD(...,0,...) -> ADD(...)``
``MUL(...,1,...) -> MUL(...)``
``MUL(...,0,...) -> 0``
``MUL(...,ADD(t_i),...) -> ADD(MUL(...,t_i,...))``.

Every 1-cell retains its source, target, law, constructor path, and operand
slot.  Equal endpoints therefore do not collapse parallel occurrences, and
loops would be retained as well.  Every 2-cell is a pair of explicitly
composable directed rewrite paths with identical endpoints.  Cells are not
deduplicated by their cellular boundary.

The default universe has at most four leaves and at most three constructor
nodes (hence total size at most seven).  All completeness and section-loop
tests made here are relative to this finite grammar, alphabet, bounds, AC
quotient, and induced rewrite graph.
Nothing in this file proves global termination, AC unification, confluence,
finite derivation type, or contraction of an unrestricted evaluation fiber.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, lcm
from typing import Iterable, Sequence

import sympy as sp

from .circuit import Circuit, Const, Op, Var, eval_circuit

Term = tuple
Path = tuple[int, ...]


def var(name: str = "x") -> Term:
    return ("var", name)


def const(value: int) -> Term:
    if value not in (0, 1):
        raise ValueError("the work-44 grammar has constants 0 and 1 only")
    return ("const", int(value))


ZERO = const(0)
ONE = const(1)
X = var("x")


def is_op(term: Term, op: str | None = None) -> bool:
    answer = term[0] in ("add", "mul")
    return answer if op is None else answer and term[0] == op


def children(term: Term) -> tuple[Term, ...]:
    if not is_op(term):
        raise ValueError("a leaf has no children")
    return term[1]


def term_key(term: Term) -> str:
    """A total, serialization-stable ordering key for AC operands."""
    return repr(term)


def ac(op: str, operands: Iterable[Term]) -> Term:
    """Construct the canonical variadic representative modulo AC."""
    if op not in ("add", "mul"):
        raise ValueError(f"unknown AC constructor {op!r}")
    flat: list[Term] = []
    for operand in operands:
        if is_op(operand, op):
            flat.extend(children(operand))
        else:
            flat.append(operand)
    flat.sort(key=term_key)
    if not flat:
        return ZERO if op == "add" else ONE
    if len(flat) == 1:
        return flat[0]
    return (op, tuple(flat))


def add(*operands: Term) -> Term:
    return ac("add", operands)


def mul(*operands: Term) -> Term:
    return ac("mul", operands)


def term_size(term: Term) -> int:
    """Number of leaves plus ADD/MUL constructor nodes."""
    if not is_op(term):
        return 1
    return 1 + sum(term_size(child) for child in children(term))


@lru_cache(maxsize=None)
def term_bidegree(term: Term) -> tuple[int, int]:
    """Return ``(number of leaves, number of constructor nodes)``."""
    if not is_op(term):
        return 1, 0
    degrees = [term_bidegree(child) for child in children(term)]
    return sum(item[0] for item in degrees), 1 + sum(item[1] for item in degrees)


def pretty(term: Term) -> str:
    if term[0] == "var":
        return term[1]
    if term[0] == "const":
        return str(term[1])
    symbol = "+" if term[0] == "add" else "*"
    return "(" + symbol.join(pretty(x) for x in children(term)) + ")"


def term_to_circuit(term: Term) -> Circuit:
    """Translate a tree occurrence-for-occurrence to :class:`Circuit`."""
    circuit = Circuit()

    def build(node: Term) -> int:
        if node[0] == "var":
            return circuit.add_node(Var(node[1]))
        if node[0] == "const":
            return circuit.add_node(Const(node[1]))
        args = tuple(build(child) for child in children(node))
        return circuit.add_node(Op(node[0], args))

    circuit.outputs = [build(term)]
    return circuit


def exact_eval(term: Term) -> sp.Expr:
    """Evaluate through the established circuit semantics."""
    return sp.expand(eval_circuit(term_to_circuit(term)))


def direct_eval(term: Term) -> sp.Expr:
    """Independent recursive evaluator used as a semantic cross-check."""
    if term[0] == "var":
        # Match apoly.circuit's declared integer-symbol semantics exactly.
        return sp.Symbol(term[1], integer=True)
    if term[0] == "const":
        return sp.Integer(term[1])
    values = [direct_eval(child) for child in children(term)]
    if term[0] == "add":
        return sp.expand(sum(values, sp.Integer(0)))
    product = sp.Integer(1)
    for value in values:
        product *= value
    return sp.expand(product)


def enumerate_universe(
    max_leaves: int = 4,
    max_constructors: int = 3,
    variables: tuple[str, ...] = ("x",),
    constants: tuple[int, ...] = (0, 1),
) -> tuple[Term, ...]:
    """Exhaustively enumerate the declared AC grammar by exact bidegree.

    A canonical ADD/MUL node has at least two children, none headed by the
    same constructor, in nondecreasing :func:`term_key` order.  These are
    exactly the flattened-and-sorted representatives of the AC classes.
    Operand multisets are generated with exact leaf/constructor weights, so
    the enumeration does not depend on a closure or a seed.
    """
    if max_leaves < 1 or max_constructors < 0:
        return ()
    leaves = {var(name) for name in variables} | {const(c) for c in constants}
    by_degree: dict[tuple[int, int], set[Term]] = {(1, 0): leaves}

    def weighted_multisets(
        allowed: tuple[Term, ...], leaf_weight: int, constructor_weight: int,
    ) -> tuple[tuple[Term, ...], ...]:
        degrees = tuple(term_bidegree(term) for term in allowed)

        @lru_cache(maxsize=None)
        def choose(start: int, leaves_left: int, constructors_left: int):
            answers: list[tuple[Term, ...]] = []
            for index in range(start, len(allowed)):
                leaf_count, constructor_count = degrees[index]
                if leaf_count > leaves_left or constructor_count > constructors_left:
                    continue
                if leaf_count == leaves_left and constructor_count == constructors_left:
                    answers.append((allowed[index],))
                if leaf_count < leaves_left:
                    for rest in choose(
                        index,
                        leaves_left - leaf_count,
                        constructors_left - constructor_count,
                    ):
                        answers.append((allowed[index],) + rest)
            return tuple(answers)

        return tuple(
            operands for operands in choose(0, leaf_weight, constructor_weight)
            if len(operands) >= 2
        )

    # Every child of a c-constructor term has strictly fewer constructors, so
    # this constructor-count induction is complete and noncircular.
    for constructor_count in range(1, max_constructors + 1):
        prior = tuple(sorted(
            {term for (leaf_count, prior_c), terms in by_degree.items()
             if prior_c < constructor_count for term in terms},
            key=term_key,
        ))
        for leaf_count in range(1, max_leaves + 1):
            made: set[Term] = set()
            for op in ("add", "mul"):
                allowed = tuple(term for term in prior if not is_op(term, op))
                for operands in weighted_multisets(
                    allowed, leaf_count, constructor_count - 1
                ):
                    made.add((op, operands))
            by_degree[(leaf_count, constructor_count)] = made
    return tuple(sorted(
        {term for terms in by_degree.values() for term in terms}, key=term_key
    ))


def enumerate_universe_by_pair_closure(
    max_leaves: int = 4,
    max_constructors: int = 3,
    variables: tuple[str, ...] = ("x",),
    constants: tuple[int, ...] = (0, 1),
) -> tuple[Term, ...]:
    """Independent exhaustive recount by closure under binary grafting."""
    terms = {var(name) for name in variables} | {const(c) for c in constants}
    changed = True
    while changed:
        changed = False
        old = sorted(terms, key=term_key)
        for i, left in enumerate(old):
            for right in old[i:]:
                for op in ("add", "mul"):
                    term = ac(op, (left, right))
                    leaf_count, constructor_count = term_bidegree(term)
                    if (leaf_count <= max_leaves
                            and constructor_count <= max_constructors
                            and term not in terms):
                        terms.add(term)
                        changed = True
    return tuple(sorted(terms, key=term_key))


def subterm(term: Term, path: Path) -> Term:
    node = term
    for slot in path:
        node = children(node)[slot]
    return node


def replace_subterm(term: Term, path: Path, replacement: Term) -> Term:
    if not path:
        return replacement
    op = term[0]
    operands = list(children(term))
    operands[path[0]] = replace_subterm(operands[path[0]], path[1:], replacement)
    return ac(op, operands)


@dataclass(frozen=True, order=True)
class OccurrenceRedex:
    """A rewrite occurrence in an AC-canonical source tree.

    ``node_path`` locates the ADD/MUL constructor on which the rule acts and
    ``slot`` locates the selected operand.  Slots are retained even when two
    identical operands give equal rewritten endpoints.
    """

    rule: str
    node_path: Path
    slot: int

    @property
    def occurrence_path(self) -> Path:
        return self.node_path + (self.slot,)

    @property
    def label(self) -> str:
        root = "root" if not self.node_path else ".".join(map(str, self.node_path))
        return f"{self.rule}@{root}[{self.slot}]"


def find_redexes(term: Term) -> tuple[OccurrenceRedex, ...]:
    """List every occurrence of the four declared laws."""
    found: list[OccurrenceRedex] = []

    def visit(node: Term, path: Path) -> None:
        if not is_op(node):
            return
        op = node[0]
        for slot, child in enumerate(children(node)):
            if op == "add" and child == ZERO:
                found.append(OccurrenceRedex("add-zero", path, slot))
            if op == "mul" and child == ONE:
                found.append(OccurrenceRedex("mul-one", path, slot))
            if op == "mul" and child == ZERO:
                found.append(OccurrenceRedex("mul-zero", path, slot))
            if op == "mul" and is_op(child, "add"):
                found.append(OccurrenceRedex("distribute", path, slot))
            visit(child, path + (slot,))

    visit(term, ())
    return tuple(sorted(found))


def apply_redex(term: Term, redex: OccurrenceRedex) -> Term:
    """Apply exactly the stated occurrence and return its AC representative."""
    node = subterm(term, redex.node_path)
    if not is_op(node):
        raise ValueError("redex constructor path points to a leaf")
    operands = list(children(node))
    if not (0 <= redex.slot < len(operands)):
        raise ValueError("redex operand slot is out of range")
    selected = operands[redex.slot]

    if redex.rule == "add-zero":
        if node[0] != "add" or selected != ZERO:
            raise ValueError("invalid add-zero occurrence")
        replacement = ac("add", operands[:redex.slot] + operands[redex.slot + 1:])
    elif redex.rule == "mul-one":
        if node[0] != "mul" or selected != ONE:
            raise ValueError("invalid mul-one occurrence")
        replacement = ac("mul", operands[:redex.slot] + operands[redex.slot + 1:])
    elif redex.rule == "mul-zero":
        if node[0] != "mul" or selected != ZERO:
            raise ValueError("invalid mul-zero occurrence")
        replacement = ZERO
    elif redex.rule == "distribute":
        if node[0] != "mul" or not is_op(selected, "add"):
            raise ValueError("invalid distributivity occurrence")
        rest = operands[:redex.slot] + operands[redex.slot + 1:]
        replacement = ac(
            "add", (ac("mul", tuple(rest) + (summand,))
                    for summand in children(selected))
        )
    else:
        raise ValueError(f"unknown rule {redex.rule!r}")
    return replace_subterm(term, redex.node_path, replacement)


@dataclass(frozen=True)
class RewriteEdge:
    id: int
    source: int
    target: int
    redex: OccurrenceRedex

    @property
    def label(self) -> str:
        return self.redex.label


@dataclass
class EvaluationFiber:
    max_leaves: int
    max_constructors: int
    target: sp.Expr
    universe: tuple[Term, ...]
    vertices: tuple[Term, ...]
    edges: tuple[RewriteEdge, ...]
    exits: tuple[tuple[int, OccurrenceRedex, Term], ...]

    def __post_init__(self) -> None:
        self.vertex_index = {term: i for i, term in enumerate(self.vertices)}
        outgoing: dict[int, list[int]] = {i: [] for i in range(len(self.vertices))}
        for edge in self.edges:
            outgoing[edge.source].append(edge.id)
        self.outgoing = {key: tuple(value) for key, value in outgoing.items()}

    @property
    def max_size(self) -> int:
        return self.max_leaves + self.max_constructors


def build_evaluation_fiber(
    max_leaves: int = 4,
    max_constructors: int = 3,
    target: sp.Expr | None = None,
) -> EvaluationFiber:
    """Build the complete induced rewrite fiber in the declared universe."""
    target = sp.Symbol("x", integer=True) if target is None else sp.expand(target)
    universe = enumerate_universe(
        max_leaves=max_leaves, max_constructors=max_constructors
    )
    vertices = tuple(term for term in universe if sp.expand(exact_eval(term) - target) == 0)
    index = {term: i for i, term in enumerate(vertices)}
    edges: list[RewriteEdge] = []
    exits: list[tuple[int, OccurrenceRedex, Term]] = []
    for source, term in enumerate(vertices):
        for redex in find_redexes(term):
            rewritten = apply_redex(term, redex)
            if sp.expand(exact_eval(rewritten) - target) != 0:
                raise AssertionError(f"unsound rewrite {redex.label}")
            if rewritten in index:
                edges.append(RewriteEdge(len(edges), source, index[rewritten], redex))
            else:
                exits.append((source, redex, rewritten))
    return EvaluationFiber(
        max_leaves=max_leaves,
        max_constructors=max_constructors,
        target=target,
        universe=universe,
        vertices=vertices,
        edges=tuple(edges),
        exits=tuple(exits),
    )


def build_x_fiber(
    max_leaves: int = 4, max_constructors: int = 3
) -> EvaluationFiber:
    return build_evaluation_fiber(
        max_leaves=max_leaves,
        max_constructors=max_constructors,
        target=sp.Symbol("x", integer=True),
    )


@dataclass(frozen=True)
class Branching:
    source: int
    first: int
    second: int
    kind: str


@dataclass(frozen=True)
class RewriteTwoCell:
    """Two explicit parallel directed paths; no endpoint-boundary quotient."""

    id: int
    branching: Branching
    left: tuple[int, ...]
    right: tuple[int, ...]
    common_target: int

    @property
    def kind(self) -> str:
        return self.branching.kind

    @property
    def label(self) -> str:
        return f"{self.kind}-branch@v{self.branching.source}:e{self.branching.first}/e{self.branching.second}"

    @property
    def boundary(self) -> tuple[int, ...]:
        """Signed edge ids, encoded as +/- ``(edge.id + 1)``."""
        return tuple(edge + 1 for edge in self.left) + tuple(
            -(edge + 1) for edge in reversed(self.right)
        )


def _prefix(left: Path, right: Path) -> bool:
    return len(left) <= len(right) and right[:len(left)] == left


def branching_kind(first: OccurrenceRedex, second: OccurrenceRedex) -> str:
    """Classify constructor-root overlap of two distinct occurrences."""
    a, b = first.node_path, second.node_path
    return "overlap" if _prefix(a, b) or _prefix(b, a) else "disjoint"


def enumerate_branchings(fiber: EvaluationFiber) -> tuple[Branching, ...]:
    """Enumerate every unordered pair of outgoing occurrence-typed steps."""
    result: list[Branching] = []
    for source in range(len(fiber.vertices)):
        for first, second in combinations(fiber.outgoing[source], 2):
            result.append(Branching(
                source, first, second,
                branching_kind(fiber.edges[first].redex, fiber.edges[second].redex),
            ))
    return tuple(result)


def _directed_paths_from(fiber: EvaluationFiber, start: int) -> dict[int, tuple[int, ...]]:
    paths: dict[int, tuple[int, ...]] = {start: ()}
    queue = deque([start])
    while queue:
        source = queue.popleft()
        for edge_id in fiber.outgoing[source]:
            target = fiber.edges[edge_id].target
            if target not in paths:
                paths[target] = paths[source] + (edge_id,)
                queue.append(target)
    return paths


def compose_path(fiber: EvaluationFiber, start: int, path: Sequence[int]) -> int:
    current = start
    for edge_id in path:
        edge = fiber.edges[edge_id]
        if edge.source != current:
            raise ValueError(f"edge e{edge_id} is not composable at v{current}")
        current = edge.target
    return current


def build_branching_cells(
    fiber: EvaluationFiber,
) -> tuple[tuple[RewriteTwoCell, ...], tuple[Branching, ...]]:
    """Attach an actual join diagram for every joinable finite branching."""
    reach = {vertex: _directed_paths_from(fiber, vertex)
             for vertex in range(len(fiber.vertices))}
    cells: list[RewriteTwoCell] = []
    unresolved: list[Branching] = []
    for branching in enumerate_branchings(fiber):
        first = fiber.edges[branching.first]
        second = fiber.edges[branching.second]
        left_reach = reach[first.target]
        right_reach = reach[second.target]
        common = set(left_reach) & set(right_reach)
        if not common:
            unresolved.append(branching)
            continue
        join = min(common, key=lambda vertex: (
            len(left_reach[vertex]) + len(right_reach[vertex]),
            len(left_reach[vertex]),
            term_key(fiber.vertices[vertex]),
        ))
        left = (first.id,) + left_reach[join]
        right = (second.id,) + right_reach[join]
        if compose_path(fiber, branching.source, left) != join:
            raise AssertionError("left 2-cell path is not composable")
        if compose_path(fiber, branching.source, right) != join:
            raise AssertionError("right 2-cell path is not composable")
        cells.append(RewriteTwoCell(len(cells), branching, left, right, join))
    return tuple(cells), tuple(unresolved)


def graph_components(fiber: EvaluationFiber) -> tuple[tuple[int, ...], ...]:
    adjacency = {v: set() for v in range(len(fiber.vertices))}
    for edge in fiber.edges:
        adjacency[edge.source].add(edge.target)
        adjacency[edge.target].add(edge.source)
    unseen = set(adjacency)
    result: list[tuple[int, ...]] = []
    while unseen:
        root = min(unseen)
        component = {root}
        queue = deque([root])
        unseen.remove(root)
        while queue:
            vertex = queue.popleft()
            for neighbor in sorted(adjacency[vertex]):
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    component.add(neighbor)
                    queue.append(neighbor)
        result.append(tuple(sorted(component)))
    return tuple(result)


def directed_topological_order(fiber: EvaluationFiber) -> tuple[int, ...]:
    """Return the exact finite topological order, or reject a directed cycle."""
    indegree = [0] * len(fiber.vertices)
    for edge in fiber.edges:
        indegree[edge.target] += 1
    queue = deque(vertex for vertex, degree in enumerate(indegree) if degree == 0)
    order: list[int] = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for edge_id in fiber.outgoing[vertex]:
            target = fiber.edges[edge_id].target
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    if len(order) != len(fiber.vertices):
        raise ValueError("the finite induced rewrite graph has a directed cycle")
    return tuple(order)


def maximal_tree(fiber: EvaluationFiber, reverse: bool = False) -> tuple[int, ...]:
    """A deterministic spanning forest; parallel edges remain distinguishable."""
    parent = list(range(len(fiber.vertices)))

    def find(vertex: int) -> int:
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    chosen: list[int] = []
    ordering = list(range(len(fiber.edges)))
    if reverse:
        ordering.reverse()
    for edge_id in ordering:
        edge = fiber.edges[edge_id]
        left, right = find(edge.source), find(edge.target)
        if left != right:
            parent[left] = right
            chosen.append(edge_id)
    return tuple(sorted(chosen))


@dataclass(frozen=True)
class Presentation:
    tree_edges: tuple[int, ...]
    generator_edges: tuple[int, ...]
    relators: tuple[tuple[int, ...], ...]

    @property
    def n_generators(self) -> int:
        return len(self.generator_edges)


def _signed_boundary_to_word(
    boundary: Sequence[int], generator_of_edge: dict[int, int]
) -> tuple[int, ...]:
    word: list[int] = []
    for signed in boundary:
        edge_id = abs(signed) - 1
        if edge_id in generator_of_edge:
            generator = generator_of_edge[edge_id] + 1
            word.append(generator if signed > 0 else -generator)
    return freely_reduce(tuple(word))


def freely_reduce(word: Sequence[int]) -> tuple[int, ...]:
    stack: list[int] = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def fundamental_presentation(
    fiber: EvaluationFiber,
    cells: Sequence[RewriteTwoCell],
    reverse_tree: bool = False,
) -> Presentation:
    tree = maximal_tree(fiber, reverse=reverse_tree)
    tree_set = set(tree)
    generators = tuple(edge.id for edge in fiber.edges if edge.id not in tree_set)
    generator_of_edge = {edge_id: i for i, edge_id in enumerate(generators)}
    relators = tuple(
        _signed_boundary_to_word(cell.boundary, generator_of_edge)
        for cell in cells
    )
    return Presentation(tree, generators, relators)


def exponent_vector(word: Sequence[int], n_generators: int) -> tuple[int, ...]:
    answer = [0] * n_generators
    for letter in word:
        answer[abs(letter) - 1] += 1 if letter > 0 else -1
    return tuple(answer)


def sage_group_summary(presentation: Presentation) -> dict:
    """Construct and Tietze-simplify the exact nonabelian presentation."""
    from sage.all import FreeGroup

    n = presentation.n_generators
    names = tuple(f"g{i}" for i in range(n))
    free = FreeGroup(n, names=names)
    generators = free.gens()

    def as_sage_word(word: Sequence[int]):
        result = free.one()
        for letter in word:
            generator = generators[abs(letter) - 1]
            result *= generator if letter > 0 else generator**-1
        return result

    relations = [as_sage_word(word) for word in presentation.relators]
    quotient = free / relations
    simplified = quotient.simplified()
    return {
        "free_group": free,
        "quotient": quotient,
        "simplified": simplified,
        "original_generators": n,
        "original_relators": len(relations),
        "simplified_generators": simplified.ngens(),
        "simplified_relators": len(simplified.relations()),
        "abelian_invariants": tuple(quotient.abelian_invariants()),
    }


def relation_matrix(presentation: Presentation):
    """Generator-by-relator integral abelianized boundary matrix."""
    from sage.all import ZZ, matrix

    n = presentation.n_generators
    columns = [exponent_vector(word, n) for word in presentation.relators]
    if not columns:
        return matrix(ZZ, n, 0)
    return matrix(ZZ, columns).transpose()


def chain_matrices(fiber: EvaluationFiber, cells: Sequence[RewriteTwoCell]):
    """Return genuine integral cellular ``d1`` and ``d2`` matrices."""
    from sage.all import ZZ, matrix

    d1 = matrix(ZZ, len(fiber.vertices), len(fiber.edges))
    for edge in fiber.edges:
        d1[edge.source, edge.id] -= 1
        d1[edge.target, edge.id] += 1
    d2 = matrix(ZZ, len(fiber.edges), len(cells))
    for column, cell in enumerate(cells):
        for signed in cell.boundary:
            edge_id = abs(signed) - 1
            d2[edge_id, column] += 1 if signed > 0 else -1
    return d1, d2


def _smith_invariants(matrix_) -> tuple[int, tuple[int, ...]]:
    diagonal, _, _ = matrix_.smith_form()
    rank = matrix_.rank()
    torsion = tuple(
        abs(int(diagonal[i, i]))
        for i in range(min(diagonal.nrows(), diagonal.ncols()))
        if abs(int(diagonal[i, i])) > 1
    )
    return rank, torsion


def integral_homology(
    fiber: EvaluationFiber,
    cells: Sequence[RewriteTwoCell],
    presentation: Presentation | None = None,
) -> dict:
    """Compute integral homology exactly from Smith normal form."""
    presentation = presentation or fundamental_presentation(fiber, cells)
    relations = relation_matrix(presentation)
    relation_rank, torsion = _smith_invariants(relations)
    components = len(graph_components(fiber))
    cycle_rank = len(fiber.edges) - len(fiber.vertices) + components
    d1, d2 = chain_matrices(fiber, cells)
    if d1 * d2 != 0:
        raise AssertionError("cellular boundary does not square to zero")
    if cycle_rank != presentation.n_generators:
        raise AssertionError("maximal-tree cycle rank mismatch")
    return {
        "H0_free_rank": components,
        "H1_free_rank": cycle_rank - relation_rank,
        "H1_torsion": torsion,
        "H2_free_rank": len(cells) - d2.rank(),
        "cycle_rank": cycle_rank,
        "relation_rank": relation_rank,
        "d1_rank": d1.rank(),
        "d2_rank": d2.rank(),
        "chain_ok": True,
    }


def _fox_evaluation(word: Sequence[int], character: Sequence[int], generator: int) -> int:
    """Evaluate the Fox derivative at a rank-one sign character."""
    prefix = 1
    answer = 0
    for letter in word:
        index = abs(letter) - 1
        rho = character[index]
        if index == generator:
            answer += prefix if letter > 0 else -prefix * rho
        prefix *= rho
    return answer


def character_value(word: Sequence[int], character: Sequence[int]) -> int:
    result = 1
    for letter in word:
        result *= character[abs(letter) - 1]
    return result


def choose_twisted_subcomplex(presentation: Presentation) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Choose a nontrivial sign character and a nonempty proper law subset."""
    n = presentation.n_generators
    if n < 2:
        raise ValueError("a nonabelian pre-attachment graph is required")
    best = None
    # Single-generator sign characters are deterministic and keep this choice
    # linear in the size of a presentation (the default graph has rank 62).
    # They suffice for the declared work-44 fiber; no classification of all
    # local systems is claimed.
    for negative_generator in range(n):
        character = tuple(
            -1 if i == negative_generator else 1 for i in range(n)
        )
        compatible = tuple(
            i for i, word in enumerate(presentation.relators)
            if character_value(word, character) == 1
        )
        if not compatible or len(compatible) == len(presentation.relators):
            continue
        score = (len(compatible), character)
        if best is None or score > best[0]:
            best = (score, character, compatible)
    if best is None:
        # The 1-skeleton is still a legitimate actual object for a twisted
        # test; this branch keeps the API honest for other finite bounds.
        character = (-1,) + (1,) * (n - 1)
        return character, ()
    return best[1], best[2]


def twisted_rational_homology(
    presentation: Presentation,
    character: Sequence[int],
    selected_relators: Sequence[int],
) -> dict:
    """Exact rank-one local-coefficient homology over ``QQ``.

    The maximal tree has been collapsed.  The sign tuple gives the transport
    of every non-tree generator.  Only relators on which the character is one
    may be attached, which is checked before the Fox boundary is built.
    """
    from sage.all import QQ, matrix

    n = presentation.n_generators
    if len(character) != n or any(value not in (-1, 1) for value in character):
        raise ValueError("character must assign +/-1 to every generator")
    words = [presentation.relators[i] for i in selected_relators]
    if any(character_value(word, character) != 1 for word in words):
        raise ValueError("the character does not descend across every selected cell")
    d1 = matrix(QQ, 1, n, [value - 1 for value in character])
    d2 = matrix(QQ, n, len(words))
    for column, word in enumerate(words):
        for generator in range(n):
            d2[generator, column] = _fox_evaluation(word, character, generator)
    if d1 * d2 != 0:
        raise AssertionError("twisted Fox boundary does not square to zero")
    return {
        "character": tuple(character),
        "selected_relators": tuple(selected_relators),
        "d1_rank": d1.rank(),
        "d2_rank": d2.rank(),
        "H0_dimension": 1 - d1.rank(),
        "H1_dimension": n - d1.rank() - d2.rank(),
        "H2_dimension": len(words) - d2.rank(),
        "chain_ok": True,
    }


def _group_invariants_from_columns(n_generators: int, columns: Sequence[Sequence[int]]) -> dict:
    from sage.all import ZZ, matrix

    if columns:
        relation = matrix(ZZ, columns).transpose()
    else:
        relation = matrix(ZZ, n_generators, 0)
    rank, torsion = _smith_invariants(relation)
    return {
        "free_rank": n_generators - rank,
        "torsion": torsion,
        "torsion_order": int(sp.prod(torsion)) if torsion else 1,
        "relation_rank": rank,
        "matrix": relation,
    }


def _class_order(relation, vector_values: Sequence[int]) -> int | None:
    """Order in ``ZZ^g / im(relation)``; ``None`` means infinite."""
    from sage.all import ZZ, matrix, vector

    g = relation.nrows()
    if relation.ncols() == 0:
        return 1 if all(value == 0 for value in vector_values) else None
    diagonal, left, _ = relation.smith_form()
    transformed = left * vector(ZZ, vector_values)
    rank = relation.rank()
    if any(transformed[i] != 0 for i in range(rank, g)):
        return None
    order = 1
    for i in range(rank):
        divisor = abs(int(diagonal[i, i]))
        coordinate = int(transformed[i])
        order = lcm(order, divisor // gcd(divisor, coordinate))
    return order


def attachment_long_exact_trace(presentation: Presentation) -> tuple[dict, ...]:
    """Check the integral LES identities while attaching every genuine cell."""
    n = presentation.n_generators
    columns: list[tuple[int, ...]] = []
    h2_rank = 0
    trace: list[dict] = []
    for cell_id, word in enumerate(presentation.relators):
        vector_values = exponent_vector(word, n)
        before = _group_invariants_from_columns(n, columns)
        order = _class_order(before["matrix"], vector_values)
        columns.append(vector_values)
        after = _group_invariants_from_columns(n, columns)
        new_h2 = (cell_id + 1) - after["relation_rank"]
        delta_rank = 1 if order is None else 0
        rank_exact = (
            new_h2 == h2_rank + 1 - delta_rank
            and after["free_rank"] == before["free_rank"] - delta_rank
        )
        torsion_exact = True
        if order is not None:
            torsion_exact = (
                after["torsion_order"] * order == before["torsion_order"]
            )
        if not rank_exact or not torsion_exact:
            raise AssertionError("relative attachment LES identity failed")
        trace.append({
            "cell": cell_id,
            "attaching_class_order": "infinite" if order is None else order,
            "delta_rank": delta_rank,
            "H1_before": (before["free_rank"], before["torsion"]),
            "H1_after": (after["free_rank"], after["torsion"]),
            "H2_before_rank": h2_rank,
            "H2_after_rank": new_h2,
            "rank_exact": rank_exact,
            "torsion_exact": torsion_exact,
        })
        h2_rank = new_h2
    return tuple(trace)


def directed_normal_section(fiber: EvaluationFiber, normal: int) -> dict[int, tuple[int, ...]]:
    """Shortest deterministic directed paths ``eta_c : c -> normal``."""
    section: dict[int, tuple[int, ...]] = {}
    for start in range(len(fiber.vertices)):
        paths = _directed_paths_from(fiber, start)
        if normal not in paths:
            raise ValueError(f"v{start} has no directed reduction to v{normal}")
        section[start] = paths[normal]
    return section


def section_naturality_words(
    fiber: EvaluationFiber,
    presentation: Presentation,
    section: dict[int, tuple[int, ...]],
) -> tuple[tuple[int, ...], ...]:
    """Words of ``e ; eta_target`` versus ``eta_source`` for every edge."""
    generator_of_edge = {
        edge_id: index for index, edge_id in enumerate(presentation.generator_edges)
    }
    words: list[tuple[int, ...]] = []
    for edge in fiber.edges:
        left = (edge.id,) + section[edge.target]
        right = section[edge.source]
        boundary = tuple(item + 1 for item in left) + tuple(
            -(item + 1) for item in reversed(right)
        )
        words.append(_signed_boundary_to_word(boundary, generator_of_edge))
    return tuple(words)


def sage_words_are_trivial(
    presentation: Presentation,
    words: Sequence[Sequence[int]],
    group_summary: dict | None = None,
) -> tuple[bool, ...]:
    """Decide the finite section loops in the exact Sage quotient."""
    summary = group_summary or sage_group_summary(presentation)
    free = summary["free_group"]
    quotient = summary["quotient"]
    generators = free.gens()
    answers: list[bool] = []
    for word in words:
        value = free.one()
        for letter in word:
            generator = generators[abs(letter) - 1]
            value *= generator if letter > 0 else generator**-1
        answers.append(bool(quotient(value).is_one()))
    return tuple(answers)


def negative_control_summary(
    fiber: EvaluationFiber,
    cells: Sequence[RewriteTwoCell],
    presentation: Presentation,
) -> dict:
    """Quantify the information lost by both historical shortcuts."""
    components = len(graph_components(fiber))
    endpoint_pairs = {
        (min(edge.source, edge.target), max(edge.source, edge.target))
        for edge in fiber.edges if edge.source != edge.target
    }
    endpoint_cycle_rank = len(endpoint_pairs) - len(fiber.vertices) + components
    faithful_cycle_rank = presentation.n_generators

    d1, d2 = chain_matrices(fiber, cells)
    columns = [tuple(int(value) for value in d2.column(i)) for i in range(d2.ncols())]
    normalized = []
    for column in columns:
        negative = tuple(-value for value in column)
        normalized.append(min(column, negative))
    unique_columns = tuple(dict.fromkeys(normalized))
    unique_rank = 0
    unique_h2 = 0
    if unique_columns:
        from sage.all import ZZ, matrix
        unique_matrix = matrix(ZZ, unique_columns).transpose()
        unique_rank = unique_matrix.rank()
        unique_h2 = len(unique_columns) - unique_rank

    actual_vectors = {
        exponent_vector(word, presentation.n_generators)
        for word in presentation.relators
    }
    ambient_nonlaws = sum(
        tuple(1 if i == j else 0 for i in range(presentation.n_generators))
        not in actual_vectors
        and tuple(-1 if i == j else 0 for i in range(presentation.n_generators))
        not in actual_vectors
        for j in range(presentation.n_generators)
    )
    return {
        "faithful_edges": len(fiber.edges),
        "endpoint_dedup_edges": len(endpoint_pairs),
        "faithful_cycle_rank": faithful_cycle_rank,
        "endpoint_dedup_cycle_rank": endpoint_cycle_rank,
        "parallel_or_loop_excess": len(fiber.edges) - len(endpoint_pairs),
        "faithful_cells": len(cells),
        "endpoint_boundary_classes": len(unique_columns),
        "faithful_H2_rank": len(cells) - d2.rank(),
        "boundary_dedup_H2_rank": unique_h2,
        "ambient_filler_count": faithful_cycle_rank,
        "ambient_nonlaw_fillers": ambient_nonlaws,
        "ambient_H1_rank_by_construction": 0,
    }


def coverage_summary(fiber: EvaluationFiber) -> dict:
    """Fail-fast totals proving the induced graph and branching recounts."""
    all_redexes = sum(len(find_redexes(term)) for term in fiber.vertices)
    expected_branchings = sum(comb(len(fiber.outgoing[v]), 2)
                               for v in range(len(fiber.vertices)))
    branches = enumerate_branchings(fiber)
    return {
        "universe": len(fiber.universe),
        "fiber_vertices": len(fiber.vertices),
        "redexes_scanned": all_redexes,
        "induced_edges": len(fiber.edges),
        "exiting_steps": len(fiber.exits),
        "edge_coverage": all_redexes == len(fiber.edges) + len(fiber.exits),
        "branchings": len(branches),
        "expected_branchings": expected_branchings,
        "branching_coverage": len(branches) == expected_branchings,
        "overlap_branchings": sum(branch.kind == "overlap" for branch in branches),
        "disjoint_branchings": sum(branch.kind == "disjoint" for branch in branches),
    }


__all__ = [
    "Term", "Path", "ZERO", "ONE", "X", "var", "const", "add", "mul",
    "ac", "term_size", "pretty", "term_to_circuit", "exact_eval",
    "direct_eval", "enumerate_universe", "enumerate_universe_by_pair_closure",
    "OccurrenceRedex", "find_redexes", "apply_redex", "RewriteEdge",
    "EvaluationFiber", "build_evaluation_fiber", "build_x_fiber", "Branching",
    "RewriteTwoCell", "enumerate_branchings", "build_branching_cells",
    "compose_path", "graph_components", "directed_topological_order",
    "maximal_tree", "Presentation",
    "fundamental_presentation", "freely_reduce", "exponent_vector",
    "sage_group_summary", "relation_matrix", "chain_matrices",
    "integral_homology", "choose_twisted_subcomplex",
    "twisted_rational_homology", "attachment_long_exact_trace",
    "directed_normal_section", "section_naturality_words",
    "sage_words_are_trivial", "negative_control_summary", "coverage_summary",
]
