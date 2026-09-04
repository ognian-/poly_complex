"""Exact finite-network helpers for Works 1170--1195.

The module intentionally uses only :class:`fractions.Fraction`.  It provides
small, auditable fixtures rather than a numerical graph package.  Symbolic
coefficient calculations live in the individual Sage-backed work scripts.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from typing import Iterable, Sequence


Q = Fraction
Matrix = tuple[tuple[Q, ...], ...]


def q(value) -> Q:
    return value if isinstance(value, Q) else Q(value)


def matrix(rows: Iterable[Iterable[object]]) -> Matrix:
    answer = tuple(tuple(q(value) for value in row) for row in rows)
    if answer and any(len(row) != len(answer[0]) for row in answer):
        raise ValueError("ragged matrix")
    return answer


def zero(rows: int, columns: int) -> Matrix:
    return tuple(tuple(Q(0) for _ in range(columns)) for _ in range(rows))


def identity(size: int) -> Matrix:
    return tuple(tuple(Q(i == j) for j in range(size)) for i in range(size))


def transpose(value: Matrix) -> Matrix:
    if not value:
        return ()
    return tuple(tuple(value[i][j] for i in range(len(value))) for j in range(len(value[0])))


def madd(left: Matrix, right: Matrix) -> Matrix:
    return matrix(tuple(tuple(a + b for a, b in zip(x, y)) for x, y in zip(left, right)))


def msub(left: Matrix, right: Matrix) -> Matrix:
    return matrix(tuple(tuple(a - b for a, b in zip(x, y)) for x, y in zip(left, right)))


def mmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if not right:
        return tuple(() for _ in left)
    if len(left[0]) != len(right):
        raise ValueError("matrix dimensions do not compose")
    return matrix(tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Q(0))
                              for j in range(len(right[0])))
                        for i in range(len(left))))


def mvec(left: Matrix, right: Sequence[object]) -> tuple[Q, ...]:
    vector = tuple(q(value) for value in right)
    return tuple(sum((entry * value for entry, value in zip(row, vector)), Q(0)) for row in left)


def quadratic(form: Matrix, vector: Sequence[object]) -> Q:
    values = tuple(q(value) for value in vector)
    return sum((values[i] * form[i][j] * values[j]
                for i in range(len(values)) for j in range(len(values))), Q(0))


def submatrix(value: Matrix, rows: Sequence[int], columns: Sequence[int]) -> Matrix:
    return matrix(tuple(tuple(value[i][j] for j in columns) for i in rows))


def determinant(value: Matrix) -> Q:
    if len(value) != (len(value[0]) if value else 0):
        raise ValueError("determinant requires a square matrix")
    if not value:
        return Q(1)
    work = [list(row) for row in value]
    answer = Q(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        pivot_value = work[column][column]
        answer *= pivot_value
        for row in range(column + 1, len(work)):
            if not work[row][column]:
                continue
            scale = work[row][column] / pivot_value
            for target in range(column, len(work)):
                work[row][target] -= scale * work[column][target]
    return answer


def inverse(value: Matrix) -> Matrix:
    size = len(value)
    if size != (len(value[0]) if value else 0):
        raise ValueError("inverse requires a square matrix")
    if not value:
        return ()
    work = [list(value[i]) + list(identity(size)[i]) for i in range(size)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column]), None)
        if pivot is None:
            raise ZeroDivisionError("singular matrix")
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [entry / scale for entry in work[column]]
        for row in range(size):
            if row == column or not work[row][column]:
                continue
            scale = work[row][column]
            work[row] = [a - scale * b for a, b in zip(work[row], work[column])]
    return matrix(tuple(tuple(row[size:]) for row in work))


def rank(value: Matrix) -> int:
    if not value:
        return 0
    work = [list(row) for row in value]
    pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(pivot_row, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry / scale for entry in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [a - scale * b for a, b in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def schur(value: Matrix, keep: Sequence[int], eliminate: Sequence[int]) -> Matrix:
    keep = tuple(keep); eliminate = tuple(eliminate)
    if not eliminate:
        return submatrix(value, keep, keep)
    aa = submatrix(value, keep, keep)
    ab = submatrix(value, keep, eliminate)
    bb = submatrix(value, eliminate, eliminate)
    ba = submatrix(value, eliminate, keep)
    return msub(aa, mmul(mmul(ab, inverse(bb)), ba))


def eliminate_one(value: Matrix, position: int) -> Matrix:
    pivot = value[position][position]
    if not pivot:
        raise ZeroDivisionError("zero Schur pivot")
    keep = tuple(index for index in range(len(value)) if index != position)
    return matrix(tuple(tuple(value[i][j] - value[i][position] * value[position][j] / pivot
                              for j in keep) for i in keep))


def sequential_elimination(value: Matrix, vertices: Sequence[str], order: Sequence[str]):
    active = list(vertices); current = value; trace = []
    for vertex in order:
        position = active.index(vertex)
        pivot = current[position][position]
        current = eliminate_one(current, position)
        active.pop(position)
        trace.append({"vertex": vertex, "pivot": pivot, "active_after": tuple(active)})
    return current, tuple(active), tuple(trace)


@dataclass(frozen=True, slots=True)
class Edge:
    left: str
    right: str
    conductance: Q
    label: str

    def __init__(self, left: str, right: str, conductance=1, label: str = ""):
        if left == right:
            raise ValueError("ordinary network edges need distinct endpoints")
        object.__setattr__(self, "left", left)
        object.__setattr__(self, "right", right)
        object.__setattr__(self, "conductance", q(conductance))
        object.__setattr__(self, "label", label or f"{left}-{right}")


@dataclass(frozen=True, slots=True)
class Network:
    vertices: tuple[str, ...]
    edges: tuple[Edge, ...]
    boundary: tuple[str, ...]
    name: str = "network"

    def __post_init__(self):
        if len(set(self.vertices)) != len(self.vertices):
            raise ValueError("vertices must be unique")
        if len(set(self.boundary)) != len(self.boundary) or not set(self.boundary) <= set(self.vertices):
            raise ValueError("boundary must be an ordered subset")
        if any(edge.left not in self.vertices or edge.right not in self.vertices for edge in self.edges):
            raise ValueError("edge endpoint outside network")

    @property
    def interior(self) -> tuple[str, ...]:
        return tuple(vertex for vertex in self.vertices if vertex not in self.boundary)


def laplacian(network: Network) -> Matrix:
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    answer = [[Q(0) for _ in network.vertices] for _ in network.vertices]
    for edge in network.edges:
        i, j, weight = positions[edge.left], positions[edge.right], edge.conductance
        answer[i][i] += weight; answer[j][j] += weight
        answer[i][j] -= weight; answer[j][i] -= weight
    return matrix(answer)


def response(network: Network) -> Matrix:
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    boundary = tuple(positions[vertex] for vertex in network.boundary)
    interior = tuple(positions[vertex] for vertex in network.interior)
    return schur(laplacian(network), boundary, interior)


def harmonic_extension(network: Network, boundary_values: Sequence[object]) -> tuple[Q, ...]:
    if len(boundary_values) != len(network.boundary):
        raise ValueError("wrong boundary arity")
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    b = tuple(positions[vertex] for vertex in network.boundary)
    i = tuple(positions[vertex] for vertex in network.interior)
    values = {vertex: q(value) for vertex, value in zip(network.boundary, boundary_values)}
    if i:
        lii = submatrix(laplacian(network), i, i)
        lib = submatrix(laplacian(network), i, b)
        interior_values = mvec(inverse(lii), tuple(-value for value in mvec(lib, boundary_values)))
        values.update({vertex: value for vertex, value in zip(network.interior, interior_values)})
    return tuple(values[vertex] for vertex in network.vertices)


def network_energy(network: Network, values: Sequence[object]) -> Q:
    position = {vertex: index for index, vertex in enumerate(network.vertices)}
    vector = tuple(q(value) for value in values)
    return sum((edge.conductance * (vector[position[edge.left]] - vector[position[edge.right]]) ** 2
                for edge in network.edges), Q(0))


def connected(network: Network) -> bool:
    if not network.vertices:
        return True
    adjacency = {vertex: set() for vertex in network.vertices}
    for edge in network.edges:
        if edge.conductance:
            adjacency[edge.left].add(edge.right); adjacency[edge.right].add(edge.left)
    reached = {network.vertices[0]}; stack = [network.vertices[0]]
    while stack:
        vertex = stack.pop()
        for neighbour in adjacency[vertex] - reached:
            reached.add(neighbour); stack.append(neighbour)
    return len(reached) == len(network.vertices)


def edge_subsets(network: Network, size: int):
    return combinations(range(len(network.edges)), size)


def component_partition(network: Network, edge_indices: Iterable[int]) -> tuple[tuple[str, ...], ...]:
    parent = {vertex: vertex for vertex in network.vertices}

    def find(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]; vertex = parent[vertex]
        return vertex

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left

    for index in edge_indices:
        edge = network.edges[index]; union(edge.left, edge.right)
    blocks = {}
    for vertex in network.vertices:
        blocks.setdefault(find(vertex), []).append(vertex)
    return tuple(sorted((tuple(sorted(block)) for block in blocks.values())))


def spanning_trees(network: Network):
    target = len(network.vertices) - 1
    answer = []
    for chosen in edge_subsets(network, target):
        partition = component_partition(network, chosen)
        if len(partition) == 1:
            answer.append(tuple(chosen))
    return tuple(answer)


def boundary_rooted_forests(network: Network):
    """Forests whose components contain exactly one boundary vertex."""
    target = len(network.vertices) - len(network.boundary)
    answer = []
    for chosen in edge_subsets(network, target):
        partition = component_partition(network, chosen)
        if len(partition) != len(network.boundary):
            continue
        if all(len(set(block) & set(network.boundary)) == 1 for block in partition):
            answer.append((tuple(chosen), partition))
    return tuple(answer)


def weight(network: Network, edge_indices: Iterable[int]) -> Q:
    answer = Q(1)
    for index in edge_indices:
        answer *= network.edges[index].conductance
    return answer


def qstr(value: Q) -> str:
    value = q(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def matrix_rows(value: Matrix):
    return tuple(tuple(qstr(entry) for entry in row) for row in value)


def fixtures() -> tuple[Network, ...]:
    return (
        Network(("s", "u", "t"), (Edge("s", "u", 2, "a"), Edge("u", "t", 3, "b")), ("s", "t"), "series"),
        Network(("s", "a", "b", "t"), (Edge("s", "a", 1, "a"), Edge("a", "t", 2, "b"), Edge("s", "b", 3, "c"), Edge("b", "t", 4, "d")), ("s", "t"), "diamond"),
        Network(("a", "b", "c", "o"), (Edge("a", "o", 1, "a"), Edge("b", "o", 2, "b"), Edge("c", "o", 4, "c")), ("a", "b", "c"), "three-port-star"),
        Network(("a", "b", "c"), (Edge("a", "b", 2, "a"), Edge("b", "c", 3, "b"), Edge("c", "a", 5, "c")), ("a", "b", "c"), "triangle"),
        Network(("a", "b", "c", "x"), (Edge("a", "b", 1, "ab"), Edge("b", "c", 2, "bc"), Edge("c", "a", 3, "ca"), Edge("a", "x", 4, "ax"), Edge("b", "x", 5, "bx"), Edge("c", "x", 6, "cx")), ("a", "b", "c"), "K4-three-port"),
    )
