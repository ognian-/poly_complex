"""Exact response-jet helpers introduced in Work 1200.

The primary implementation uses block algebra over ``Fraction``.  A small
hyper-dual scalar supplies an independent coefficient extraction path for
mixed derivatives of Schur complements.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from typing import Iterable, Sequence

from dirichlet_stasheff_common import (
    Matrix, Network, Q, harmonic_extension, inverse, laplacian, matrix,
    mmul, submatrix, transpose,
)


def outer(left: Sequence[object], right: Sequence[object]) -> Matrix:
    return matrix(tuple(tuple(Q(a) * Q(b) for b in right) for a in left))


def mscale(scalar: object, value: Matrix) -> Matrix:
    scalar = Q(scalar)
    return matrix(tuple(tuple(scalar * entry for entry in row) for row in value))


@lru_cache(maxsize=None)
def harmonic_matrix(network: Network) -> Matrix:
    """Return the full-by-boundary harmonic extension matrix."""
    columns = tuple(
        harmonic_extension(network, tuple(Q(i == j) for i in range(len(network.boundary))))
        for j in range(len(network.boundary))
    )
    return matrix(tuple(
        tuple(columns[column][row] for column in range(len(columns)))
        for row in range(len(network.vertices))
    ))


@lru_cache(maxsize=None)
def incidence_vector(network: Network, edge_index: int) -> tuple[Q, ...]:
    edge = network.edges[edge_index]
    return tuple(Q(vertex == edge.left) - Q(vertex == edge.right) for vertex in network.vertices)


def _column(values: Sequence[object]) -> Matrix:
    return matrix(tuple((value,) for value in values))


@lru_cache(maxsize=None)
def edge_boundary_covector(network: Network, edge_index: int) -> tuple[Q, ...]:
    incidence = incidence_vector(network, edge_index)
    return tuple(row[0] for row in mmul(transpose(harmonic_matrix(network)), _column(incidence)))


@lru_cache(maxsize=None)
def interior_green(network: Network) -> Matrix:
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    interior = tuple(positions[vertex] for vertex in network.interior)
    return inverse(submatrix(laplacian(network), interior, interior)) if interior else ()


@lru_cache(maxsize=None)
def edge_interior_covector(network: Network, edge_index: int) -> tuple[Q, ...]:
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    incidence = incidence_vector(network, edge_index)
    return tuple(incidence[positions[vertex]] for vertex in network.interior)


@lru_cache(maxsize=None)
def green_transfer(network: Network, left_edge: int, right_edge: int) -> Q:
    if not network.interior:
        return Q(0)
    left = edge_interior_covector(network, left_edge)
    right = edge_interior_covector(network, right_edge)
    return mmul(mmul(matrix((left,)), interior_green(network)), _column(right))[0][0]


@lru_cache(maxsize=None)
def first_edge_response_jet(network: Network, edge_index: int) -> Matrix:
    g = edge_boundary_covector(network, edge_index)
    return outer(g, g)


@lru_cache(maxsize=None)
def mixed_edge_response_jet(network: Network, left_edge: int, right_edge: int) -> Matrix:
    """Exact mixed derivative of response in conductance coordinates.

    If ``g_e=H^T a_e`` and ``S_ef=a_{e,I}^T L_II^-1 a_{f,I}``, then

    ``d_f d_e Lambda = -S_ef (g_f g_e^T + g_e g_f^T)``.
    """
    ge = edge_boundary_covector(network, left_edge)
    gf = edge_boundary_covector(network, right_edge)
    transfer = green_transfer(network, left_edge, right_edge)
    return mscale(-transfer, tuple(
        tuple(a + b for a, b in zip(left, right))
        for left, right in zip(outer(gf, ge), outer(ge, gf))
    ))


@dataclass(frozen=True, slots=True)
class Hyper2:
    """Coefficient tuple for Q[eps,eta]/(eps^2,eta^2)."""

    value: Q
    eps: Q = Q(0)
    eta: Q = Q(0)
    mixed: Q = Q(0)

    def __init__(self, value=0, eps=0, eta=0, mixed=0):
        object.__setattr__(self, "value", Q(value))
        object.__setattr__(self, "eps", Q(eps))
        object.__setattr__(self, "eta", Q(eta))
        object.__setattr__(self, "mixed", Q(mixed))

    @staticmethod
    def coerce(value) -> "Hyper2":
        return value if isinstance(value, Hyper2) else Hyper2(value)

    def __add__(self, other):
        other = self.coerce(other)
        return Hyper2(self.value + other.value, self.eps + other.eps,
                      self.eta + other.eta, self.mixed + other.mixed)

    __radd__ = __add__

    def __neg__(self):
        return Hyper2(-self.value, -self.eps, -self.eta, -self.mixed)

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) - self

    def __mul__(self, other):
        other = self.coerce(other)
        return Hyper2(
            self.value * other.value,
            self.eps * other.value + self.value * other.eps,
            self.eta * other.value + self.value * other.eta,
            self.mixed * other.value + self.eps * other.eta
            + self.eta * other.eps + self.value * other.mixed,
        )

    __rmul__ = __mul__

    def reciprocal(self):
        if not self.value:
            raise ZeroDivisionError("hyper-dual pivot has zero body")
        return Hyper2(
            1 / self.value,
            -self.eps / self.value**2,
            -self.eta / self.value**2,
            2 * self.eps * self.eta / self.value**3 - self.mixed / self.value**2,
        )

    def __truediv__(self, other):
        return self * self.coerce(other).reciprocal()

    def __rtruediv__(self, other):
        return self.coerce(other) / self


def _generic_inverse(value):
    size = len(value)
    work = [list(value[i]) + [Hyper2(i == j) for j in range(size)] for i in range(size)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column].value), None)
        if pivot is None:
            raise ZeroDivisionError("singular hyper-dual matrix body")
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [entry / scale for entry in work[column]]
        for row in range(size):
            if row == column:
                continue
            scale = work[row][column]
            work[row] = [a - scale * b for a, b in zip(work[row], work[column])]
    return tuple(tuple(row[size:]) for row in work)


def _generic_mmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Hyper2())
                       for j in range(len(right[0]))) for i in range(len(left)))


def hyperdual_laplacian_directions(network: Network, eps_direction, eta_direction, mixed_direction=None):
    """Full Laplacian over the two-direction hyper-dual algebra."""
    if len(eps_direction) != len(network.edges) or len(eta_direction) != len(network.edges):
        raise ValueError("conductance direction has wrong arity")
    if mixed_direction is None:
        mixed_direction = tuple(Q(0) for _ in network.edges)
    if len(mixed_direction) != len(network.edges):
        raise ValueError("mixed conductance direction has wrong arity")
    size = len(network.vertices)
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    value = [[Hyper2() for _ in range(size)] for _ in range(size)]
    for index, edge in enumerate(network.edges):
        weight = Hyper2(edge.conductance, eps_direction[index], eta_direction[index], mixed_direction[index])
        i, j = positions[edge.left], positions[edge.right]
        value[i][i] += weight
        value[j][j] += weight
        value[i][j] -= weight
        value[j][i] -= weight
    return tuple(tuple(row) for row in value)


def hyperdual_eliminate_one(value, position: int):
    pivot = value[position][position]
    if not pivot.value:
        raise ZeroDivisionError("zero hyper-dual pivot body")
    keep = tuple(index for index in range(len(value)) if index != position)
    reduced = tuple(tuple(
        value[i][j] - value[i][position] * value[position][j] / pivot
        for j in keep
    ) for i in keep)
    return reduced, pivot


def hyperdual_sequential_elimination(value, vertices, order):
    active = list(vertices)
    current = value
    trace = []
    for vertex in order:
        position = active.index(vertex)
        current, pivot = hyperdual_eliminate_one(current, position)
        active.pop(position)
        trace.append((vertex, pivot))
    return current, tuple(active), tuple(trace)


def hyperdual_response_directions(network: Network, eps_direction, eta_direction, mixed_direction=None):
    """Compute response with two arbitrary conductance tangent directions."""
    if len(eps_direction) != len(network.edges) or len(eta_direction) != len(network.edges):
        raise ValueError("conductance direction has wrong arity")
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    value = hyperdual_laplacian_directions(network, eps_direction, eta_direction, mixed_direction)
    b = tuple(positions[vertex] for vertex in network.boundary)
    i = tuple(positions[vertex] for vertex in network.interior)
    bb = tuple(tuple(value[row][column] for column in b) for row in b)
    if not i:
        return bb
    bi = tuple(tuple(value[row][column] for column in i) for row in b)
    ib = tuple(tuple(value[row][column] for column in b) for row in i)
    ii = tuple(tuple(value[row][column] for column in i) for row in i)
    correction = _generic_mmul(_generic_mmul(bi, _generic_inverse(ii)), ib)
    return tuple(tuple(bb[row][column] - correction[row][column]
                       for column in range(len(b))) for row in range(len(b)))


def hyperdual_response(network: Network, left_edge: int, right_edge: int):
    """Compute response while perturbing two edge coordinates."""
    count = len(network.edges)
    return hyperdual_response_directions(
        network,
        tuple(Q(index == left_edge) for index in range(count)),
        tuple(Q(index == right_edge) for index in range(count)),
    )


def hyperdual_schur(value, keep: Sequence[int], eliminate: Sequence[int]):
    """Schur complement a hyper-dual matrix without discarding jet terms."""
    keep = tuple(keep)
    eliminate = tuple(eliminate)
    aa = tuple(tuple(value[row][column] for column in keep) for row in keep)
    if not eliminate:
        return aa
    ab = tuple(tuple(value[row][column] for column in eliminate) for row in keep)
    ba = tuple(tuple(value[row][column] for column in keep) for row in eliminate)
    bb = tuple(tuple(value[row][column] for column in eliminate) for row in eliminate)
    correction = _generic_mmul(_generic_mmul(ab, _generic_inverse(bb)), ba)
    return tuple(tuple(aa[row][column] - correction[row][column]
                       for column in range(len(keep))) for row in range(len(keep)))


def hyperdual_coefficients(value, field: str) -> Matrix:
    return matrix(tuple(tuple(getattr(entry, field) for entry in row) for row in value))


def row_sums_zero(value: Matrix) -> bool:
    return all(sum(row, Q(0)) == 0 for row in value)
