"""Bounded geometric lifts for the selected hexagon Graver chain.

Work 40 decomposed the equal-signature difference ``T0 -> T9`` into four
support-two Graver swaps.  The three proper algebraic intermediate points are
not polygon triangulations.  This module asks a stronger, finite geometric
question: can those points be lifted after adjoining at most two explicitly
labelled interior stellar vertices?

The fixed gadget grammar consists of combinatorial triangulated disks with
outer boundary ``0-1-2-3-4-5-0``, optional named interior vertices ``6,7``,
and auxiliary labels in ``{-1,0,1}``.  It is closed under reversible interior
``2 <-> 2`` flips and ``1 <-> 3`` stellar insertion/collapse, subject to
``<=2`` auxiliary vertices and ``<=8`` triangles.  Exhaustive closure, rather
than a depth-truncated walk from one seed, defines the finite carrier universe.

An algebraic point is lifted only when (1) the incidence vector of triangles
using original vertices is literally that point and (2) the full labelled
face sum has the common target value.  Thus auxiliary faces are genuine
semantic scaffolding; they are not silently projected away.  A move path may
be studied either geometrically or in the edgewise-exact subgraph.  Balanced
endpoint equality is always reported separately from edgewise exactness.

This is a bounded grammar theorem.  It is not a classification of arbitrary
stellar gadgets, embeddings, signed complexes, macrofaces, or geometric
generation.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from typing import Iterable, Literal, Sequence

import sympy as sp

from . import defect_algebra as da
from .secondary import flip_graph, triangulation_value


BOUNDARY_VERTICES = tuple(range(6))
BOUNDARY_EDGES = frozenset(
    frozenset((index, (index + 1) % 6)) for index in range(6)
)
AUXILIARY_VERTICES = (6, 7)
AUXILIARY_LABELS = (-1, 0, 1)


@dataclass(frozen=True)
class GadgetGrammar:
    """The preregistered finite Work-54 carrier and path bounds."""

    auxiliary_vertices: tuple[int, ...] = AUXILIARY_VERTICES
    auxiliary_labels: tuple[int, ...] = AUXILIARY_LABELS
    max_auxiliary_vertices: int = 2
    max_faces: int = 8
    max_moves: int = 8
    state_ceiling: int = 100_000

    def __post_init__(self) -> None:
        integer_fields = (
            self.max_auxiliary_vertices,
            self.max_faces,
            self.max_moves,
            self.state_ceiling,
        )
        if any(type(value) is not int for value in integer_fields):
            raise TypeError("grammar bounds must be exact integers")
        if self.max_auxiliary_vertices != 2 or self.max_faces != 8:
            raise ValueError("Work 54 freezes two auxiliary vertices and eight faces")
        if self.max_moves < 0 or self.state_ceiling <= 0:
            raise ValueError("move bound is nonnegative and state ceiling is positive")
        if self.auxiliary_vertices != AUXILIARY_VERTICES:
            raise ValueError("Work 54 freezes named auxiliary vertices 6 and 7")
        if self.auxiliary_labels != AUXILIARY_LABELS:
            raise ValueError("Work 54 freezes auxiliary labels {-1,0,1}")


GRAMMAR = GadgetGrammar()


def _canonical_triangles(triangles: Iterable[Iterable[int]]) \
        -> tuple[tuple[int, int, int], ...]:
    canonical = []
    for triangle in triangles:
        vertices = tuple(sorted(triangle))
        if len(vertices) != 3 or len(set(vertices)) != 3:
            raise ValueError("every face must contain three distinct vertices")
        if any(type(vertex) is not int for vertex in vertices):
            raise TypeError("vertex names must be exact integers")
        canonical.append(vertices)
    result = tuple(sorted(canonical))
    if len(set(result)) != len(result):
        raise ValueError("a carrier cannot repeat a triangle")
    return result


def _canonical_aux_labels(labels: Iterable[tuple[int, int]]) \
        -> tuple[tuple[int, int], ...]:
    result = tuple(sorted(tuple(pair) for pair in labels))
    if any(len(pair) != 2 for pair in result):
        raise ValueError("auxiliary labels are (vertex,label) pairs")
    if len({vertex for vertex, _ in result}) != len(result):
        raise ValueError("an auxiliary vertex has one label")
    if any(type(vertex) is not int or type(label) is not int
           for vertex, label in result):
        raise TypeError("auxiliary vertices and labels are exact integers")
    return result


def _edge_counts(triangles: Sequence[tuple[int, int, int]]) \
        -> Counter[frozenset[int]]:
    counts: Counter[frozenset[int]] = Counter()
    for triangle in triangles:
        for edge in combinations(triangle, 2):
            counts[frozenset(edge)] += 1
    return counts


def _connected_graph(vertices: set[int], edges: Iterable[frozenset[int]]) -> bool:
    if not vertices:
        return False
    adjacency = {vertex: set() for vertex in vertices}
    for edge in edges:
        left, right = tuple(edge)
        adjacency[left].add(right)
        adjacency[right].add(left)
    seen = {min(vertices)}
    queue = list(seen)
    for vertex in queue:
        for neighbour in sorted(adjacency[vertex]):
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)
    return seen == vertices


def _link_valid(vertex: int, triangles: Sequence[tuple[int, int, int]],
                interior: bool) -> bool:
    link_edges = []
    for triangle in triangles:
        if vertex in triangle:
            link_edges.append(frozenset(set(triangle) - {vertex}))
    if not link_edges:
        return False
    link_vertices = set().union(*link_edges)
    if not _connected_graph(link_vertices, link_edges):
        return False
    degrees = Counter(endpoint for edge in link_edges for endpoint in edge)
    if interior:
        return (len(link_edges) == len(link_vertices)
                and all(degrees[node] == 2 for node in link_vertices))
    previous = (vertex - 1) % 6
    following = (vertex + 1) % 6
    return (
        len(link_edges) == len(link_vertices) - 1
        and degrees[previous] == degrees[following] == 1
        and all(degrees[node] == (1 if node in {previous, following} else 2)
                for node in link_vertices)
    )


def _validate_canonical_carrier(
    triangles: tuple[tuple[int, int, int], ...],
    aux_labels: tuple[tuple[int, int], ...],
) -> bool:
    active_aux = {vertex for vertex, _ in aux_labels}
    if not active_aux <= set(AUXILIARY_VERTICES):
        return False
    if any(label not in AUXILIARY_LABELS for _, label in aux_labels):
        return False
    if len(active_aux) > GRAMMAR.max_auxiliary_vertices:
        return False
    if len(triangles) > GRAMMAR.max_faces:
        return False
    active_vertices = set(BOUNDARY_VERTICES) | active_aux
    used_vertices = {vertex for triangle in triangles for vertex in triangle}
    if used_vertices != active_vertices:
        return False
    if any(vertex not in active_vertices
           for triangle in triangles for vertex in triangle):
        return False

    edge_counts = _edge_counts(triangles)
    actual_boundary = frozenset(edge for edge, count in edge_counts.items()
                                if count == 1)
    if actual_boundary != BOUNDARY_EDGES:
        return False
    if any(count not in (1, 2) for count in edge_counts.values()):
        return False
    if len(active_vertices) - len(edge_counts) + len(triangles) != 1:
        return False
    if not _connected_graph(active_vertices, edge_counts):
        return False
    if any(not _link_valid(vertex, triangles, vertex in active_aux)
           for vertex in active_vertices):
        return False
    return True


def validate_carrier(triangles: Sequence[tuple[int, int, int]],
                     aux_labels: Sequence[tuple[int, int]]) -> bool:
    """Recognize exactly a disk in the fixed combinatorial gadget grammar.

    This predicate fails closed on malformed raw data.  Canonical storage is a
    separate requirement of :class:`DiskCarrier`; recognition itself is
    invariant under input ordering.
    """

    try:
        canonical_triangles = _canonical_triangles(triangles)
        canonical_labels = _canonical_aux_labels(aux_labels)
    except (TypeError, ValueError):
        return False
    return _validate_canonical_carrier(canonical_triangles, canonical_labels)


@dataclass(frozen=True, order=True)
class DiskCarrier:
    """One exact combinatorial disk and its finite auxiliary decoration."""

    triangles: tuple[tuple[int, int, int], ...]
    aux_labels: tuple[tuple[int, int], ...] = ()

    def __post_init__(self) -> None:
        triangles = _canonical_triangles(self.triangles)
        labels = _canonical_aux_labels(self.aux_labels)
        if triangles != self.triangles or labels != self.aux_labels:
            raise ValueError("carrier data must already be canonical")
        if not _validate_canonical_carrier(triangles, labels):
            raise ValueError("carrier is not a valid disk in the Work-54 grammar")

    @property
    def active_auxiliary_vertices(self) -> tuple[int, ...]:
        return tuple(vertex for vertex, _ in self.aux_labels)

    def label_of(self, vertex: int):
        if type(vertex) is not int:
            raise TypeError("carrier vertex names must be exact integers")
        if vertex in BOUNDARY_VERTICES:
            a, b = sp.symbols("a b")
            return (1, a, b, 1, 1, 1)[vertex]
        labels = dict(self.aux_labels)
        if vertex not in labels:
            raise ValueError("inactive auxiliary vertex")
        return sp.Integer(labels[vertex])


def make_carrier(triangles: Iterable[Iterable[int]],
                 aux_labels: Iterable[tuple[int, int]] = ()) -> DiskCarrier:
    """Canonicalizing smart constructor for public enumerators."""

    return DiskCarrier(_canonical_triangles(triangles),
                       _canonical_aux_labels(aux_labels))


@lru_cache(maxsize=None)
def carrier_phi(carrier: DiskCarrier) -> sp.Expr:
    """Exact positive face sum of one labelled disk carrier."""

    if not isinstance(carrier, DiskCarrier):
        raise TypeError("carrier semantics require a DiskCarrier")
    return sp.expand(sum(
        sp.prod(carrier.label_of(vertex) for vertex in triangle)
        for triangle in carrier.triangles
    ))


def core_incidence(carrier: DiskCarrier,
                   configuration: da.SignatureConfiguration) -> da.IntVector:
    """Incidence of faces supported entirely on the six original vertices."""

    index = {
        tuple(column.vertices or ()): position
        for position, column in enumerate(configuration.columns)
    }
    result = [0] * len(configuration.columns)
    for triangle in carrier.triangles:
        if set(triangle) <= set(BOUNDARY_VERTICES):
            result[index[triangle]] += 1
    return tuple(result)


def carrier_boundary_edges(carrier: DiskCarrier) -> frozenset[frozenset[int]]:
    """Return the literal count-one boundary edges of a validated carrier."""

    if not isinstance(carrier, DiskCarrier):
        raise TypeError("carrier boundary requires a DiskCarrier")
    return frozenset(edge for edge, count in _edge_counts(carrier.triangles).items()
                     if count == 1)


@dataclass(frozen=True, order=True)
class GadgetMove:
    """A typed reversible local carrier move with exact source and target."""

    kind: Literal["flip", "insert", "collapse"]
    source: DiskCarrier
    target: DiskCarrier
    data: tuple[object, ...]

    def verify(self) -> bool:
        if not isinstance(self.kind, str) \
                or self.kind not in {"flip", "insert", "collapse"}:
            return False
        if not isinstance(self.source, DiskCarrier) \
                or not isinstance(self.target, DiskCarrier):
            return False
        if not isinstance(self.data, tuple):
            return False
        return any(candidate == self for candidate in elementary_moves(self.source))

    @property
    def edgewise_exact(self) -> bool:
        return sp.expand(carrier_phi(self.source) - carrier_phi(self.target)) == 0


def _flip_moves(carrier: DiskCarrier) -> list[GadgetMove]:
    edge_faces: dict[frozenset[int], list[tuple[int, int, int]]] = {}
    for triangle in carrier.triangles:
        for edge in combinations(triangle, 2):
            edge_faces.setdefault(frozenset(edge), []).append(triangle)
    moves = []
    triangle_set = set(carrier.triangles)
    for edge, incident in edge_faces.items():
        if len(incident) != 2:
            continue
        first, second = incident
        opposite = tuple(sorted((set(first) | set(second)) - set(edge)))
        if len(opposite) != 2:
            continue
        new_edge = frozenset(opposite)
        if new_edge in edge_faces:
            continue
        old_left, old_right = tuple(sorted(edge))
        new_left, new_right = opposite
        replacements = {
            tuple(sorted((new_left, new_right, old_left))),
            tuple(sorted((new_left, new_right, old_right))),
        }
        triangles = (triangle_set - set(incident)) | replacements
        try:
            target = make_carrier(triangles, carrier.aux_labels)
        except (TypeError, ValueError):
            continue
        data = (tuple(sorted(edge)), tuple(sorted(new_edge)))
        moves.append(GadgetMove("flip", carrier, target, data))
    return moves


def _insert_moves(carrier: DiskCarrier) -> list[GadgetMove]:
    moves = []
    active = set(carrier.active_auxiliary_vertices)
    for auxiliary in AUXILIARY_VERTICES:
        if auxiliary in active:
            continue
        for label in AUXILIARY_LABELS:
            for parent in carrier.triangles:
                children = {
                    tuple(sorted((auxiliary, parent[0], parent[1]))),
                    tuple(sorted((auxiliary, parent[1], parent[2]))),
                    tuple(sorted((auxiliary, parent[0], parent[2]))),
                }
                triangles = (set(carrier.triangles) - {parent}) | children
                labels = tuple(carrier.aux_labels) + ((auxiliary, label),)
                try:
                    target = make_carrier(triangles, labels)
                except (TypeError, ValueError):
                    continue
                moves.append(GadgetMove(
                    "insert", carrier, target, (auxiliary, label, parent)
                ))
    return moves


def _collapse_moves(carrier: DiskCarrier) -> list[GadgetMove]:
    moves = []
    labels = dict(carrier.aux_labels)
    for auxiliary, label in carrier.aux_labels:
        incident = [triangle for triangle in carrier.triangles
                    if auxiliary in triangle]
        neighbours = sorted({vertex for triangle in incident
                             for vertex in triangle if vertex != auxiliary})
        if len(incident) != 3 or len(neighbours) != 3:
            continue
        parent = tuple(neighbours)
        triangles = (set(carrier.triangles) - set(incident)) | {parent}
        target_labels = tuple(pair for pair in carrier.aux_labels
                              if pair[0] != auxiliary)
        try:
            target = make_carrier(triangles, target_labels)
        except (TypeError, ValueError):
            continue
        moves.append(GadgetMove(
            "collapse", carrier, target, (auxiliary, label, parent)
        ))
    return moves


@lru_cache(maxsize=None)
def elementary_moves(carrier: DiskCarrier) -> tuple[GadgetMove, ...]:
    """All reversible flip/stellar occurrences from one carrier."""

    if not isinstance(carrier, DiskCarrier):
        raise TypeError("elementary moves require a DiskCarrier")
    candidates = _flip_moves(carrier) + _insert_moves(carrier) + _collapse_moves(carrier)
    unique = {candidate: candidate for candidate in candidates}
    return tuple(sorted(unique.values(), key=lambda move: (
        move.kind, move.target.triangles, move.target.aux_labels, repr(move.data)
    )))


@dataclass(frozen=True)
class GadgetUniverse:
    """Complete finite closure of the declared carrier grammar."""

    grammar: GadgetGrammar
    states: tuple[DiskCarrier, ...]
    moves: tuple[GadgetMove, ...]
    adjacency: tuple[tuple[int, ...], ...]
    reverse_seed_order: bool
    reverse_move_order: bool

    def __post_init__(self) -> None:
        if not isinstance(self.grammar, GadgetGrammar):
            raise TypeError("a gadget universe requires a GadgetGrammar")
        if type(self.reverse_seed_order) is not bool \
                or type(self.reverse_move_order) is not bool:
            raise TypeError("enumeration-order flags must be Boolean")
        if not isinstance(self.states, tuple) \
                or any(not isinstance(state, DiskCarrier) for state in self.states):
            raise TypeError("gadget-universe states must be a tuple of carriers")
        if len(set(self.states)) != len(self.states):
            raise ValueError("gadget-universe states must be unique")
        if not isinstance(self.moves, tuple) \
                or any(not isinstance(move, GadgetMove) for move in self.moves):
            raise TypeError("gadget-universe moves must be a tuple of gadget moves")
        if len(set(self.moves)) != len(self.moves):
            raise ValueError("gadget-universe moves must be unique")
        if any(not move.verify() for move in self.moves):
            raise ValueError("every gadget-universe move must replay exactly")
        if not isinstance(self.adjacency, tuple) \
                or any(not isinstance(row, tuple) for row in self.adjacency):
            raise TypeError("gadget-universe adjacency must be a tuple of rows")
        if len(self.adjacency) != len(self.states):
            raise ValueError("one adjacency row is required per state")
        if any(type(index) is not int
               for row in self.adjacency for index in row):
            raise TypeError("adjacency indices must be exact integers")
        if any(index < 0 or index >= len(self.moves)
               for row in self.adjacency for index in row):
            raise ValueError("adjacency contains a false move index")
        state_set = set(self.states)
        if any(move.source not in state_set or move.target not in state_set
               for move in self.moves):
            raise ValueError("every universe move must stay inside its state set")
        flattened = tuple(index for row in self.adjacency for index in row)
        if sorted(flattened) != list(range(len(self.moves))):
            raise ValueError("adjacency must contain every move index exactly once")
        if any(self.moves[move_index].source != source
               for source, row in zip(self.states, self.adjacency)
               for move_index in row):
            raise ValueError("adjacency row contains a move with a false source")


def base_carriers(reverse: bool = False) -> tuple[DiskCarrier, ...]:
    if type(reverse) is not bool:
        raise TypeError("base-carrier order flag must be Boolean")
    triangulations = flip_graph(6)["triangulations"]
    carriers = tuple(make_carrier(triangulation) for triangulation in triangulations)
    return tuple(reversed(carriers)) if reverse else carriers


@lru_cache(maxsize=4)
def enumerate_gadget_universe(
    grammar: GadgetGrammar = GRAMMAR,
    *,
    reverse_seed_order: bool = False,
    reverse_move_order: bool = False,
) -> GadgetUniverse:
    """Exhaust the finite closure; no path-depth cutoff defines the states."""

    if not isinstance(grammar, GadgetGrammar):
        raise TypeError("a GadgetGrammar is required")
    if type(reverse_seed_order) is not bool \
            or type(reverse_move_order) is not bool:
        raise TypeError("enumeration-order flags must be Boolean")
    seeds = base_carriers(reverse_seed_order)
    discovered = set(seeds)
    queue = deque(seeds)
    all_moves: list[GadgetMove] = []
    while queue:
        source = queue.popleft()
        candidates = elementary_moves(source)
        if reverse_move_order:
            candidates = tuple(reversed(candidates))
        all_moves.extend(candidates)
        for move in candidates:
            if move.target not in discovered:
                discovered.add(move.target)
                if len(discovered) > grammar.state_ceiling:
                    raise MemoryError("preregistered gadget state ceiling exceeded")
                queue.append(move.target)

    states = tuple(sorted(discovered))
    state_index = {state: index for index, state in enumerate(states)}
    moves = tuple(sorted(set(all_moves), key=lambda move: (
        state_index[move.source], state_index[move.target], move.kind,
        repr(move.data)
    )))
    adjacency_lists = [[] for _ in states]
    for move_index, move in enumerate(moves):
        adjacency_lists[state_index[move.source]].append(move_index)
    return GadgetUniverse(
        grammar,
        states,
        moves,
        tuple(tuple(row) for row in adjacency_lists),
        reverse_seed_order,
        reverse_move_order,
    )


@dataclass(frozen=True)
class ToricGraverChain:
    """The exact Work-40 four-swap algebraic path."""

    configuration: da.SignatureConfiguration
    source: da.IntVector
    target: da.IntVector
    steps: tuple[da.IntVector, ...]
    points: tuple[da.IntVector, ...]
    swaps: tuple[tuple[str, str], ...]
    common_signature: da.IntVector
    common_polynomial: sp.Expr


def selected_graver_chain() -> ToricGraverChain:
    a, b = sp.symbols("a b")
    labels = (1, a, b, 1, 1, 1)
    configuration = da.polygon_triangle_signature_configuration(labels, (a, b))
    graph = flip_graph(6)
    vectors = tuple(da.triangulation_incidence_vector(triangulation, configuration)
                    for triangulation in graph["triangulations"])
    source, target = vectors[0], vectors[9]
    macro = tuple(right - left for left, right in zip(source, target))
    steps = da.decompose_positive_unit_move(configuration.matrix, macro)
    points = da.apply_move_path(source, steps)
    swaps = tuple(
        (configuration.columns[next(i for i, value in enumerate(step)
                                    if value == -1)].name,
         configuration.columns[next(i for i, value in enumerate(step)
                                    if value == 1)].name)
        for step in steps
    )
    return ToricGraverChain(
        configuration=configuration,
        source=source,
        target=target,
        steps=steps,
        points=points,
        swaps=swaps,
        common_signature=da.matrix_image(configuration.matrix, source),
        common_polynomial=sp.expand(
            triangulation_value(graph["triangulations"][0], labels)
        ),
    )


def lifts_of_point(universe: GadgetUniverse, point: Sequence[int],
                   chain: ToricGraverChain | None = None) \
        -> tuple[DiskCarrier, ...]:
    """All literal core-and-semantics lifts of one algebraic fiber point."""

    if chain is None:
        chain = selected_graver_chain()
    point = tuple(point)
    if len(point) != len(chain.configuration.columns):
        raise ValueError("algebraic point has the wrong incidence dimension")
    return tuple(state for state in universe.states
                 if core_incidence(state, chain.configuration) == point
                 and sp.expand(carrier_phi(state) - chain.common_polynomial) == 0)


@dataclass(frozen=True)
class GadgetPath:
    """A replayable finite move path."""

    states: tuple[DiskCarrier, ...]
    moves: tuple[GadgetMove, ...]

    def verify(self) -> bool:
        if not isinstance(self.states, tuple) \
                or any(not isinstance(state, DiskCarrier) for state in self.states):
            return False
        if not isinstance(self.moves, tuple) \
                or any(not isinstance(move, GadgetMove) for move in self.moves):
            return False
        return (
            len(self.states) == len(self.moves) + 1
            and all(move.source == self.states[index]
                    and move.target == self.states[index + 1]
                    and move.verify()
                    for index, move in enumerate(self.moves))
        )

    @property
    def edgewise_exact(self) -> bool:
        if not isinstance(self.states, tuple) or not self.states \
                or any(not isinstance(state, DiskCarrier) for state in self.states):
            return False
        if not isinstance(self.moves, tuple) \
                or any(not isinstance(move, GadgetMove) for move in self.moves):
            return False
        return all(move.edgewise_exact for move in self.moves)

    @property
    def balanced(self) -> bool:
        if not self.states or any(not isinstance(state, DiskCarrier)
                                  for state in self.states):
            return False
        return sp.expand(carrier_phi(self.states[0])
                         - carrier_phi(self.states[-1])) == 0

    @property
    def debt_profile(self) -> tuple[sp.Expr, ...]:
        if not self.states or any(not isinstance(state, DiskCarrier)
                                  for state in self.states):
            raise ValueError("semantic debt requires a nonempty carrier path")
        initial = carrier_phi(self.states[0])
        return tuple(sp.expand(initial - carrier_phi(state)) for state in self.states)


def shortest_path(universe: GadgetUniverse,
                  sources: Iterable[DiskCarrier],
                  targets: Iterable[DiskCarrier],
                  *, edgewise_exact: bool,
                  max_moves: int | None = None,
                  allowed_kinds: frozenset[str] | None = None) \
        -> GadgetPath | None:
    """Shortest certified multi-source path in the declared move subgraph."""

    if not isinstance(universe, GadgetUniverse):
        raise TypeError("shortest-path search requires a GadgetUniverse")
    if type(edgewise_exact) is not bool:
        raise TypeError("edgewise_exact must be Boolean")
    if max_moves is None:
        max_moves = universe.grammar.max_moves
    if type(max_moves) is not int:
        raise TypeError("max_moves must be an exact integer")
    if max_moves < 0:
        raise ValueError("max_moves must be nonnegative")
    if allowed_kinds is not None:
        if not isinstance(allowed_kinds, frozenset):
            raise TypeError("allowed move kinds must be a frozenset")
        if not allowed_kinds <= {"flip", "insert", "collapse"}:
            raise ValueError("allowed move kinds contain an unknown kind")
    state_index = {state: index for index, state in enumerate(universe.states)}
    source_states = tuple(sources)
    target_states = tuple(targets)
    if any(not isinstance(state, DiskCarrier)
           for state in source_states + target_states):
        raise TypeError("path endpoints must be DiskCarrier values")
    source_indices = tuple(sorted({state_index[state] for state in source_states
                                   if state in state_index}))
    target_indices = {state_index[state] for state in target_states
                      if state in state_index}
    if not source_indices or not target_indices:
        return None
    predecessor: dict[int, tuple[int, int] | None] = {
        index: None for index in source_indices
    }
    depth = {index: 0 for index in source_indices}
    queue = deque(source_indices)
    found = next((index for index in source_indices if index in target_indices), None)
    while queue and found is None:
        source_index = queue.popleft()
        if depth[source_index] >= max_moves:
            continue
        for move_index in universe.adjacency[source_index]:
            move = universe.moves[move_index]
            if edgewise_exact and not move.edgewise_exact:
                continue
            if allowed_kinds is not None and move.kind not in allowed_kinds:
                continue
            target_index = state_index[move.target]
            if target_index in predecessor:
                continue
            predecessor[target_index] = (source_index, move_index)
            depth[target_index] = depth[source_index] + 1
            if target_index in target_indices:
                found = target_index
                break
            queue.append(target_index)
    if found is None:
        return None
    state_path = [found]
    move_path = []
    while predecessor[state_path[-1]] is not None:
        previous, move_index = predecessor[state_path[-1]]
        move_path.append(move_index)
        state_path.append(previous)
    state_path.reverse()
    move_path.reverse()
    path = GadgetPath(
        tuple(universe.states[index] for index in state_path),
        tuple(universe.moves[index] for index in move_path),
    )
    if not path.verify():
        raise AssertionError("shortest-path reconstruction failed")
    return path


def subgraph_component(universe: GadgetUniverse,
                       seeds: Iterable[DiskCarrier],
                       *, edgewise_exact: bool,
                       allowed_kinds: frozenset[str] | None = None) \
        -> tuple[DiskCarrier, ...]:
    """Exhaust one component of the complete finite declared move subgraph."""

    if not isinstance(universe, GadgetUniverse):
        raise TypeError("component search requires a GadgetUniverse")
    if type(edgewise_exact) is not bool:
        raise TypeError("edgewise_exact must be Boolean")
    if allowed_kinds is not None:
        if not isinstance(allowed_kinds, frozenset):
            raise TypeError("allowed move kinds must be a frozenset")
        if not allowed_kinds <= {"flip", "insert", "collapse"}:
            raise ValueError("allowed move kinds contain an unknown kind")
    state_index = {state: index for index, state in enumerate(universe.states)}
    seed_states = tuple(seeds)
    if any(not isinstance(state, DiskCarrier) for state in seed_states):
        raise TypeError("component seeds must be DiskCarrier values")
    reached = {state_index[state] for state in seed_states if state in state_index}
    queue = deque(sorted(reached))
    while queue:
        source_index = queue.popleft()
        for move_index in universe.adjacency[source_index]:
            move = universe.moves[move_index]
            if edgewise_exact and not move.edgewise_exact:
                continue
            if allowed_kinds is not None and move.kind not in allowed_kinds:
                continue
            target_index = state_index[move.target]
            if target_index not in reached:
                reached.add(target_index)
                queue.append(target_index)
    return tuple(universe.states[index] for index in sorted(reached))


def rename_auxiliary_vertices(carrier: DiskCarrier) -> DiskCarrier:
    """Swap the two named auxiliary slots as an isomorphism control."""

    if not isinstance(carrier, DiskCarrier):
        raise TypeError("auxiliary renaming requires a DiskCarrier")
    swap = {6: 7, 7: 6}
    triangles = tuple(
        tuple(swap.get(vertex, vertex) for vertex in triangle)
        for triangle in carrier.triangles
    )
    labels = tuple((swap.get(vertex, vertex), label)
                   for vertex, label in carrier.aux_labels)
    return make_carrier(triangles, labels)


@dataclass(frozen=True)
class SwapLiftClassification:
    index: int
    swap: tuple[str, str]
    source_lifts: tuple[DiskCarrier, ...]
    target_lifts: tuple[DiskCarrier, ...]
    exact_path: GadgetPath | None
    geometric_path: GadgetPath | None
    obstruction: str | None


def classify_graver_swaps(universe: GadgetUniverse,
                          chain: ToricGraverChain | None = None) \
        -> tuple[SwapLiftClassification, ...]:
    """Minimal path or complete endpoint/component obstruction for each swap."""

    if chain is None:
        chain = selected_graver_chain()
    results = []
    for index, swap in enumerate(chain.swaps):
        source_lifts = lifts_of_point(universe, chain.points[index], chain)
        target_lifts = lifts_of_point(universe, chain.points[index + 1], chain)
        exact_path = shortest_path(
            universe, source_lifts, target_lifts, edgewise_exact=True)
        geometric_path = shortest_path(
            universe, source_lifts, target_lifts, edgewise_exact=False)
        if not source_lifts:
            obstruction = "source algebraic point has no carrier lift in the complete grammar"
        elif not target_lifts:
            obstruction = "target algebraic point has no carrier lift in the complete grammar"
        elif exact_path is None:
            component = set(subgraph_component(
                universe, source_lifts, edgewise_exact=True))
            obstruction = (
                "lift sets are disconnected in the complete edgewise-exact subgraph"
                if component.isdisjoint(target_lifts)
                else "every exact lift path exceeds the preregistered move budget"
            )
        else:
            obstruction = None
        results.append(SwapLiftClassification(
            index, swap, source_lifts, target_lifts,
            exact_path, geometric_path, obstruction,
        ))
    return tuple(results)


def _base_vertex_index(carrier: DiskCarrier) -> int:
    if carrier.aux_labels:
        raise ValueError("carrier is not in the original flip graph")
    triangulations = tuple(map(tuple, flip_graph(6)["triangulations"]))
    try:
        return triangulations.index(carrier.triangles)
    except ValueError as exc:
        raise ValueError("base carrier is not a hexagon triangulation") from exc


def original_occurrence_chain(path: GadgetPath) -> tuple[int, ...]:
    """Map an all-base flip path to the 21 Work-40 edge occurrences."""

    if not isinstance(path, GadgetPath):
        raise TypeError("an occurrence chain requires a GadgetPath")
    if not path.verify() or any(move.kind != "flip" for move in path.moves):
        raise ValueError("an original occurrence chain requires a valid flip path")
    vertices = tuple(_base_vertex_index(state) for state in path.states)
    edges = tuple((source, target) for source, target, _ in flip_graph(6)["edges"])
    edge_index = {edge: index for index, edge in enumerate(edges)}
    result = [0] * len(edges)
    for source, target in zip(vertices, vertices[1:]):
        if (source, target) in edge_index:
            result[edge_index[(source, target)]] += 1
        elif (target, source) in edge_index:
            result[edge_index[(target, source)]] -= 1
        else:
            raise ValueError("path move is absent from the original flip graph")
    return tuple(result)


def selected_endpoint_paths(universe: GadgetUniverse,
                            chain: ToricGraverChain | None = None) -> dict:
    """Classify T0--T9 in exact and geometry-only move subgraphs."""

    if chain is None:
        chain = selected_graver_chain()
    source_lifts = lifts_of_point(universe, chain.source, chain)
    target_lifts = lifts_of_point(universe, chain.target, chain)
    return {
        "source_lifts": source_lifts,
        "target_lifts": target_lifts,
        "exact": shortest_path(
            universe, source_lifts, target_lifts, edgewise_exact=True),
        "geometric": shortest_path(
            universe, source_lifts, target_lifts, edgewise_exact=False),
    }


__all__ = [
    "BOUNDARY_VERTICES", "BOUNDARY_EDGES", "AUXILIARY_VERTICES",
    "AUXILIARY_LABELS", "GadgetGrammar", "GRAMMAR", "DiskCarrier",
    "GadgetMove", "GadgetUniverse", "ToricGraverChain", "GadgetPath",
    "SwapLiftClassification", "validate_carrier", "make_carrier",
    "carrier_phi", "core_incidence", "carrier_boundary_edges",
    "elementary_moves", "base_carriers",
    "enumerate_gadget_universe", "selected_graver_chain", "lifts_of_point",
    "shortest_path", "classify_graver_swaps", "original_occurrence_chain",
    "subgraph_component", "rename_auxiliary_vertices",
    "selected_endpoint_paths",
]
