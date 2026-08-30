"""Work 456: finite typed dynamics and higher-choice baselines.

This module intentionally starts below any Lorenz, EML, or proof semantics.
It compares what a directed one-skeleton, an oriented cellular carrier, and a
compatibility nerve can actually see.  All linear algebra is exact over Q and
uses only the Python standard library.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
import hashlib
import json


IDENTIFIER = "Coh_poly/work456-typed-finite-dynamics/v1"
EXPECTED_REPORT_DIGEST = "675bf3101780cd624b8bc1c13aa868ca588acfdff4b89571a3288dcecdade34b"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list, set, frozenset)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def rank_q(matrix):
    """Exact rank of a row-major integer/rational matrix."""
    if not matrix:
        return 0
    rows = [[Fraction(item) for item in row] for row in matrix]
    column_count = len(rows[0])
    rank = 0
    for column in range(column_count):
        pivot = next((row for row in range(rank, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [item / scale for item in rows[rank]]
        for row in range(len(rows)):
            if row == rank or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right
                         for left, right in zip(rows[row], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))]
            for i in range(len(left))]


@dataclass(frozen=True, slots=True)
class Edge:
    name: str
    source: str
    target: str


@dataclass(frozen=True, slots=True)
class Face:
    name: str
    boundary: tuple[tuple[str, int], ...]


@dataclass(frozen=True, slots=True)
class DirectedCellComplex:
    vertices: tuple[str, ...]
    edges: tuple[Edge, ...]
    faces: tuple[Face, ...]
    semantics: tuple[tuple[str, str], ...]

    def boundary_one(self):
        vertex_index = {name: index for index, name in enumerate(self.vertices)}
        matrix = [[0 for _ in self.edges] for _ in self.vertices]
        for column, edge in enumerate(self.edges):
            matrix[vertex_index[edge.source]][column] -= 1
            matrix[vertex_index[edge.target]][column] += 1
        return matrix

    def boundary_two(self):
        edge_index = {edge.name: index for index, edge in enumerate(self.edges)}
        matrix = [[0 for _ in self.faces] for _ in self.edges]
        for column, face in enumerate(self.faces):
            for name, coefficient in face.boundary:
                matrix[edge_index[name]][column] += coefficient
        return matrix

    def chain_condition(self):
        product = matmul(self.boundary_one(), self.boundary_two())
        return all(item == 0 for row in product for item in row)

    def semantic_edges_exact(self):
        semantics = dict(self.semantics)
        return all(semantics[edge.source] == semantics[edge.target]
                   for edge in self.edges)

    def betti(self):
        d1 = self.boundary_one()
        d2 = self.boundary_two()
        r1 = rank_q(d1)
        r2 = rank_q(d2)
        return (len(self.vertices) - r1,
                len(self.edges) - r1 - r2,
                len(self.faces) - r2)

    def adjacency(self):
        return {vertex: tuple(edge.target for edge in self.edges
                              if edge.source == vertex)
                for vertex in self.vertices}


def strongly_connected_components(complex_):
    adjacency = complex_.adjacency()
    index = 0
    stack = []
    indices = {}
    low = {}
    on_stack = set()
    components = []

    def visit(vertex):
        nonlocal index
        indices[vertex] = low[vertex] = index
        index += 1
        stack.append(vertex)
        on_stack.add(vertex)
        for target in adjacency[vertex]:
            if target not in indices:
                visit(target)
                low[vertex] = min(low[vertex], low[target])
            elif target in on_stack:
                low[vertex] = min(low[vertex], indices[target])
        if low[vertex] == indices[vertex]:
            component = []
            while True:
                item = stack.pop()
                on_stack.remove(item)
                component.append(item)
                if item == vertex:
                    break
            components.append(tuple(sorted(component)))

    for vertex in complex_.vertices:
        if vertex not in indices:
            visit(vertex)
    return tuple(sorted(components))


def terminal_components(complex_):
    components = strongly_connected_components(complex_)
    owner = {vertex: index for index, component in enumerate(components)
             for vertex in component}
    outgoing = {index: set() for index in range(len(components))}
    for edge in complex_.edges:
        left, right = owner[edge.source], owner[edge.target]
        if left != right:
            outgoing[left].add(right)
    return tuple(components[index] for index in range(len(components))
                 if not outgoing[index])


def basins(complex_):
    reverse = {vertex: set() for vertex in complex_.vertices}
    for edge in complex_.edges:
        reverse[edge.target].add(edge.source)
    result = []
    for terminal in terminal_components(complex_):
        reached = set(terminal)
        frontier = list(terminal)
        while frontier:
            target = frontier.pop()
            for source in reverse[target]:
                if source not in reached:
                    reached.add(source)
                    frontier.append(source)
        result.append((terminal, tuple(sorted(reached))))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class SimplicialComplex:
    simplices: tuple[tuple[str, ...], ...]

    def by_dimension(self):
        maximum = max((len(simplex) - 1 for simplex in self.simplices), default=-1)
        return tuple(tuple(simplex for simplex in self.simplices
                           if len(simplex) == dimension + 1)
                     for dimension in range(maximum + 1))

    def boundary(self, dimension):
        groups = self.by_dimension()
        if dimension <= 0 or dimension >= len(groups):
            rows = len(groups[dimension - 1]) if dimension > 0 and groups else 0
            columns = len(groups[dimension]) if dimension < len(groups) else 0
            return [[0 for _ in range(columns)] for _ in range(rows)]
        lower = {simplex: index for index, simplex in enumerate(groups[dimension - 1])}
        matrix = [[0 for _ in groups[dimension]] for _ in groups[dimension - 1]]
        for column, simplex in enumerate(groups[dimension]):
            for deleted in range(len(simplex)):
                face = simplex[:deleted] + simplex[deleted + 1:]
                matrix[lower[face]][column] += -1 if deleted % 2 else 1
        return matrix

    def betti(self):
        groups = self.by_dimension()
        if not groups:
            return ()
        ranks = [0] + [rank_q(self.boundary(dimension))
                       for dimension in range(1, len(groups))] + [0]
        return tuple(len(group) - ranks[dimension] - ranks[dimension + 1]
                     for dimension, group in enumerate(groups))


def choice_nerve(choice_sets):
    """Nerve of named finite sets of jointly available completions."""
    names = tuple(name for name, _ in choice_sets)
    sets = {name: frozenset(values) for name, values in choice_sets}
    simplices = []
    for size in range(1, len(names) + 1):
        for simplex in combinations(names, size):
            intersection = set(sets[simplex[0]])
            for name in simplex[1:]:
                intersection.intersection_update(sets[name])
            if intersection:
                simplices.append(tuple(sorted(simplex)))
    return SimplicialComplex(tuple(sorted(set(simplices), key=lambda row: (len(row), row))))


def cycle_complex(face_count=0, subdivide=False):
    vertices = ("a", "x", "b", "c", "d") if subdivide else ("a", "b", "c", "d")
    edges = ((Edge("ax", "a", "x"), Edge("xb", "x", "b")) if subdivide
             else (Edge("ab", "a", "b"),))
    edges += (Edge("bc", "b", "c"), Edge("cd", "c", "d"), Edge("da", "d", "a"))
    boundary = tuple((edge.name, 1) for edge in edges)
    faces = tuple(Face(f"f{index}", tuple((name, coefficient * (-1 if index else 1))
                                           for name, coefficient in boundary))
                  for index in range(face_count))
    return DirectedCellComplex(
        vertices, edges, faces, tuple((vertex, "same-semantic-value") for vertex in vertices),
    )


@dataclass(frozen=True, slots=True)
class FixtureResult:
    name: str
    vertices: int
    edges: int
    faces: int
    sccs: tuple[tuple[str, ...], ...]
    terminals: tuple[tuple[str, ...], ...]
    basin_sizes: tuple[int, ...]
    betti: tuple[int, ...]
    chain_condition: bool


def summarize(name, complex_):
    basin_rows = basins(complex_)
    return FixtureResult(
        name, len(complex_.vertices), len(complex_.edges), len(complex_.faces),
        strongly_connected_components(complex_), terminal_components(complex_),
        tuple(len(basin) for _, basin in basin_rows), complex_.betti(),
        complex_.chain_condition() and complex_.semantic_edges_exact(),
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    fixtures: tuple[FixtureResult, ...]
    pairwise_nerve_betti: tuple[int, ...]
    joint_nerve_betti: tuple[int, ...]
    pairwise_nerve_simplex_counts: tuple[int, ...]
    joint_nerve_simplex_counts: tuple[int, ...]
    scc_blind_to_face_attachment: bool
    homology_detects_face_attachment: bool
    pairwise_does_not_imply_joint: bool
    subdivision_control_exact: bool
    conley_claim_promoted: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    open_cycle = cycle_complex(0)
    filled_cycle = cycle_complex(1)
    doubled_cycle = cycle_complex(2)
    subdivided_cycle = cycle_complex(0, True)
    fixtures = tuple(summarize(name, complex_) for name, complex_ in (
        ("open-cycle", open_cycle),
        ("filled-disk", filled_cycle),
        ("double-filled-sphere", doubled_cycle),
        ("subdivided-open-cycle", subdivided_cycle),
    ))
    pairwise = choice_nerve((
        ("left", ("ab", "ca")),
        ("middle", ("ab", "bc")),
        ("right", ("bc", "ca")),
    ))
    joint = choice_nerve((
        ("left", ("joint", "ab", "ca")),
        ("middle", ("joint", "ab", "bc")),
        ("right", ("joint", "bc", "ca")),
    ))
    pairwise_counts = tuple(len(group) for group in pairwise.by_dimension())
    joint_counts = tuple(len(group) for group in joint.by_dimension())
    scc_blind = len({row.sccs for row in fixtures[:3]}) == 1
    homology_detects = tuple(row.betti for row in fixtures[:3]) == (
        (1, 1, 0), (1, 0, 0), (1, 0, 1),
    )
    pairwise_not_joint = (pairwise.betti() == (1, 1)
                          and joint.betti() == (1, 0, 0))
    subdivision = (fixtures[0].betti == fixtures[3].betti
                   and len(fixtures[0].sccs) == len(fixtures[3].sccs) == 1)
    checks = (
        all(row.chain_condition for row in fixtures), scc_blind,
        homology_detects, pairwise_not_joint, subdivision,
        pairwise_counts == (3, 3), joint_counts == (3, 3, 1),
    )
    return _seal(Report(
        IDENTIFIER, fixtures, pairwise.betti(), joint.betti(),
        pairwise_counts, joint_counts, scc_blind, homology_detects,
        pairwise_not_joint, subdivision, False, sum(not check for check in checks),
        "terminal-sccs-are-provably-blind-to-two-dimensional-recurrence-while-oriented-cell-homology-distinguishes-open-filled-and-spherical-carriers-and-the-choice-nerve-distinguishes-pairwise-from-joint-compatibility-without-yet-promoting-a-conley-index",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.scc_blind_to_face_attachment
        and report.homology_detects_face_attachment
        and report.pairwise_does_not_imply_joint
        and report.subdivision_control_exact
        and not report.conley_claim_promoted
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 456 typed finite dynamics")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
