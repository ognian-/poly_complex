"""Exact cancellation and low-dimensional carrier certificates.

This module implements the two deliberately limited repairs assigned to
work 46.

``CatPhi`` is presentation data with zero differential.  Here its generators
are collected coefficientwise: even generators are put in degree zero, odd
generators in degree one, and as many opposite signs as possible are paired
by an identity differential.  The construction is a direct sum over
monomial degrees.  It has Euler characteristic ``Phi`` and free homology of
rank equal to the absolute coefficient, but intentionally retains no finer
presentation geometry.

The carrier routines certify only the low-dimensional links that occur in a
pure simplicial 3-complex.  A vertex link is recognized as a combinatorial
``S2`` or ``D2`` and an edge link as a combinatorial ``S1`` or interval using
incidence, local links, connectivity, Euler characteristic, and boundary
components.  These are exact local manifold certificates; they are not an
algorithm for recognizing an arbitrary 3-sphere or 3-ball.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, field
import itertools
from typing import Hashable, Mapping, Sequence

import sympy as sp


__all__ = [
    "IntegralChainComplex",
    "ChainMap",
    "StabilizationCertificate",
    "PermutationCertificate",
    "MonomialCancellationBlock",
    "CoefficientwiseCancellationComplex",
    "coefficientwise_cancellation",
    "stabilize_canceling_pair",
    "permute_chain_basis",
    "identity_chain_map",
    "compose_chain_maps",
    "verify_chain_homotopy",
    "GraphLinkCertificate",
    "SurfaceLinkCertificate",
    "certify_triangulated_surface",
    "Simplicial3Certificate",
    "edge_link_certificate",
    "vertex_link_certificate",
    "certify_simplicial_3complex",
    "FundamentalGroupCertificate",
    "FiniteTargetHomomorphisms",
    "integral_homology_signature",
    "fundamental_group_certificate",
    "enumerate_homomorphisms_to_finite_group",
    "PachnerMove",
    "PachnerHistoryCertificate",
    "replay_pachner_history",
]


# ---------------------------------------------------------------------------
# Integral chain complexes and explicit elementary equivalences
# ---------------------------------------------------------------------------


def _immutable_matrix(value) -> sp.ImmutableMatrix:
    return sp.ImmutableMatrix(value)


def _zero(rows: int, cols: int) -> sp.ImmutableMatrix:
    return sp.ImmutableMatrix.zeros(rows, cols)


def _eye(rank: int) -> sp.ImmutableMatrix:
    return sp.ImmutableMatrix.eye(rank)


@dataclass(frozen=True)
class IntegralChainComplex:
    """A finite based chain complex of free abelian groups.

    ``boundaries[n]`` is the integral matrix ``d_n : C_n -> C_(n-1)``.
    Basis labels are metadata and make the direct-sum and permutation
    certificates inspectable; all identities are checked on the matrices.
    """

    ranks: Mapping[int, int]
    boundaries: Mapping[int, sp.ImmutableMatrix]
    basis: Mapping[int, tuple[Hashable, ...]]

    def __post_init__(self) -> None:
        ranks = {int(n): int(r) for n, r in self.ranks.items() if int(r) != 0}
        if any(n < 0 for n in ranks):
            raise ValueError("chain degrees must be nonnegative")
        if any(r < 0 for r in ranks.values()):
            raise ValueError("chain ranks must be nonnegative")
        basis = {int(n): tuple(xs) for n, xs in self.basis.items() if tuple(xs)}
        if set(basis) - set(ranks):
            raise ValueError("nonempty basis supplied in a degree of rank zero")
        for n, r in ranks.items():
            if len(basis.get(n, ())) != r:
                raise ValueError(f"degree {n}: basis length does not match rank {r}")
        matrices: dict[int, sp.ImmutableMatrix] = {}
        for n, value in self.boundaries.items():
            n = int(n)
            if n < 0 or (n not in ranks and n - 1 not in ranks):
                raise ValueError(f"boundary supplied in absent degree {n}")
            matrix = _immutable_matrix(value)
            expected = (ranks.get(n - 1, 0), ranks.get(n, 0))
            if matrix.shape != expected:
                raise ValueError(
                    f"d_{n} has shape {matrix.shape}, expected {expected}"
                )
            if any(not entry.is_Integer for entry in matrix):
                raise ValueError("boundary matrices must have integral entries")
            if matrix != _zero(*expected):
                matrices[n] = matrix
        object.__setattr__(self, "ranks", ranks)
        object.__setattr__(self, "boundaries", matrices)
        object.__setattr__(self, "basis", basis)
        if not self.is_chain_complex():
            raise ValueError("boundary matrices do not satisfy d^2=0")

    @property
    def degrees(self) -> tuple[int, ...]:
        return tuple(sorted(self.ranks))

    def rank(self, degree: int) -> int:
        return self.ranks.get(degree, 0)

    def differential(self, degree: int) -> sp.ImmutableMatrix:
        return self.boundaries.get(
            degree, _zero(self.rank(degree - 1), self.rank(degree))
        )

    def is_chain_complex(self) -> bool:
        if not self.ranks:
            return True
        lo, hi = min(self.ranks) - 1, max(self.ranks) + 1
        for n in range(lo, hi + 1):
            if self.differential(n - 1) * self.differential(n) != _zero(
                self.rank(n - 2), self.rank(n)
            ):
                return False
        return True

    def euler_characteristic(self) -> int:
        return sum((1 if n % 2 == 0 else -1) * rank
                   for n, rank in self.ranks.items())

    def free_homology_ranks(self) -> dict[int, int]:
        """Exact free ranks ``rank ker(d_n) - rank im(d_(n+1))``.

        The work-46 complexes have split identity differentials, so their
        homology is torsion-free.  This method intentionally reports only the
        free rank rather than pretending to be a general integral homology
        decomposition routine.
        """

        out: dict[int, int] = {}
        for n in self.degrees:
            value = (
                self.rank(n)
                - int(self.differential(n).rank())
                - int(self.differential(n + 1).rank())
            )
            if value:
                out[n] = value
        return out


@dataclass(frozen=True)
class ChainMap:
    """A degree-zero matrix map between based integral chain complexes."""

    source: IntegralChainComplex
    target: IntegralChainComplex
    maps: Mapping[int, sp.ImmutableMatrix]

    def __post_init__(self) -> None:
        degrees = set(self.source.ranks) | set(self.target.ranks)
        if set(self.maps) - degrees:
            raise ValueError("chain-map component supplied in an absent degree")
        matrices: dict[int, sp.ImmutableMatrix] = {}
        for degree, value in self.maps.items():
            matrix = _immutable_matrix(value)
            expected = (self.target.rank(degree), self.source.rank(degree))
            if matrix.shape != expected:
                raise ValueError(
                    f"map in degree {degree} has shape {matrix.shape}, "
                    f"expected {expected}"
                )
            if any(not entry.is_Integer for entry in matrix):
                raise ValueError("chain-map matrices must have integral entries")
            matrices[int(degree)] = matrix
        object.__setattr__(self, "maps", matrices)

    def component(self, degree: int) -> sp.ImmutableMatrix:
        return self.maps.get(
            degree, _zero(self.target.rank(degree), self.source.rank(degree))
        )

    def is_chain_map(self) -> bool:
        degrees = set(self.source.ranks) | set(self.target.ranks)
        for n in degrees:
            lhs = self.target.differential(n) * self.component(n)
            rhs = self.component(n - 1) * self.source.differential(n)
            if lhs != rhs:
                return False
        return True


def identity_chain_map(complex_: IntegralChainComplex) -> ChainMap:
    return ChainMap(
        complex_, complex_, {n: _eye(complex_.rank(n)) for n in complex_.degrees}
    )


def compose_chain_maps(after: ChainMap, before: ChainMap) -> ChainMap:
    """Return ``after o before``."""

    if before.target is not after.source and before.target != after.source:
        raise ValueError("chain-map source/target mismatch")
    degrees = set(before.source.ranks) | set(after.target.ranks)
    result = ChainMap(
        before.source,
        after.target,
        {n: after.component(n) * before.component(n) for n in degrees},
    )
    if not result.is_chain_map():
        raise AssertionError("composition of chain maps failed")
    return result


def verify_chain_homotopy(
    first: ChainMap,
    second: ChainMap,
    homotopy: Mapping[int, sp.ImmutableMatrix],
) -> bool:
    """Verify ``first-second = d h + h d`` exactly over ``ZZ``.

    ``homotopy[n]`` maps ``C_n`` to ``D_(n+1)`` for maps ``C -> D``.
    """

    if first.source != second.source or first.target != second.target:
        return False
    source, target = first.source, first.target
    degrees = set(source.ranks) | set(target.ranks)
    if set(homotopy) - degrees:
        return False
    normalized_homotopy: dict[int, sp.ImmutableMatrix] = {}
    for degree, value in homotopy.items():
        matrix = _immutable_matrix(value)
        if matrix.shape != (target.rank(degree + 1), source.rank(degree)):
            return False
        if any(not entry.is_Integer for entry in matrix):
            return False
        normalized_homotopy[int(degree)] = matrix

    def h(n: int) -> sp.ImmutableMatrix:
        return normalized_homotopy.get(
            n, _zero(target.rank(n + 1), source.rank(n))
        )

    for n in degrees:
        lhs = first.component(n) - second.component(n)
        rhs = target.differential(n + 1) * h(n) + h(n - 1) * source.differential(n)
        if lhs != rhs:
            return False
    return True


@dataclass(frozen=True)
class StabilizationCertificate:
    """Explicit deformation retraction after adding ``Zv -> Zu`` by identity."""

    original: IntegralChainComplex
    stabilized: IntegralChainComplex
    inclusion: ChainMap
    projection: ChainMap
    homotopy: Mapping[int, sp.ImmutableMatrix]
    low_degree: int
    grade: Hashable

    def verifies(self) -> bool:
        if not self.inclusion.is_chain_map() or not self.projection.is_chain_map():
            return False
        pi = compose_chain_maps(self.projection, self.inclusion)
        if any(
            pi.component(n) != _eye(self.original.rank(n))
            for n in set(self.original.ranks)
        ):
            return False
        identity = identity_chain_map(self.stabilized)
        ip = compose_chain_maps(self.inclusion, self.projection)
        return verify_chain_homotopy(identity, ip, self.homotopy)


def stabilize_canceling_pair(
    complex_: IntegralChainComplex,
    *,
    low_degree: int = 0,
    grade: Hashable = (),
) -> StabilizationCertificate:
    """Append a split contractible pair in degrees ``k+1 -> k``.

    The new differential is *literally* ``old d direct-sum [1]``.  It is not
    rebuilt by a canonical sign-pairing rule, which is important when the old
    positive and negative ranks are unequal.
    """

    k = int(low_degree)
    new_ranks = dict(complex_.ranks)
    new_ranks[k] = complex_.rank(k) + 1
    new_ranks[k + 1] = complex_.rank(k + 1) + 1
    new_basis = {n: tuple(xs) for n, xs in complex_.basis.items()}
    new_basis[k] = new_basis.get(k, ()) + (("cancel-low", grade),)
    new_basis[k + 1] = new_basis.get(k + 1, ()) + (("cancel-high", grade),)

    degrees = set(new_ranks) | {n for n in complex_.boundaries}
    new_boundaries: dict[int, sp.ImmutableMatrix] = {}
    for n in range(min(degrees) - 1, max(degrees) + 2):
        matrix = sp.zeros(new_ranks.get(n - 1, 0), new_ranks.get(n, 0))
        old = complex_.differential(n)
        for i in range(old.rows):
            for j in range(old.cols):
                matrix[i, j] = old[i, j]
        if n == k + 1:
            matrix[complex_.rank(k), complex_.rank(k + 1)] = 1
        if matrix != sp.zeros(matrix.rows, matrix.cols):
            new_boundaries[n] = _immutable_matrix(matrix)
    stabilized = IntegralChainComplex(new_ranks, new_boundaries, new_basis)

    inclusion_components: dict[int, sp.ImmutableMatrix] = {}
    projection_components: dict[int, sp.ImmutableMatrix] = {}
    for n in set(complex_.ranks) | set(stabilized.ranks):
        inc = sp.zeros(stabilized.rank(n), complex_.rank(n))
        proj = sp.zeros(complex_.rank(n), stabilized.rank(n))
        for i in range(complex_.rank(n)):
            inc[i, i] = 1
            proj[i, i] = 1
        inclusion_components[n] = _immutable_matrix(inc)
        projection_components[n] = _immutable_matrix(proj)
    inclusion = ChainMap(complex_, stabilized, inclusion_components)
    projection = ChainMap(stabilized, complex_, projection_components)

    h = sp.zeros(stabilized.rank(k + 1), stabilized.rank(k))
    h[complex_.rank(k + 1), complex_.rank(k)] = 1
    homotopy = {k: _immutable_matrix(h)}
    certificate = StabilizationCertificate(
        complex_, stabilized, inclusion, projection, homotopy, k, grade
    )
    if not certificate.verifies():
        raise AssertionError("internal error in canceling-pair stabilization")
    return certificate


@dataclass(frozen=True)
class PermutationCertificate:
    """A degree-preserving change of ordered bases and its inverse."""

    original: IntegralChainComplex
    permuted: IntegralChainComplex
    forward: ChainMap
    inverse: ChainMap

    def verifies(self) -> bool:
        if not self.forward.is_chain_map() or not self.inverse.is_chain_map():
            return False
        left = compose_chain_maps(self.inverse, self.forward)
        right = compose_chain_maps(self.forward, self.inverse)
        return all(
            left.component(n) == _eye(self.original.rank(n))
            for n in set(self.original.ranks)
        ) and all(
            right.component(n) == _eye(self.permuted.rank(n))
            for n in set(self.permuted.ranks)
        )


def permute_chain_basis(
    complex_: IntegralChainComplex,
    permutations: Mapping[int, Sequence[int]],
) -> PermutationCertificate:
    """Conjugate the differentials by arbitrary within-degree permutations.

    ``permutations[n]`` lists old basis indices in the new basis order.  No
    generator changes homological degree (and its grade metadata follows the
    generator), so this supports presentation reorderings without asserting
    any arity-changing or geometric move.
    """

    if set(permutations) - set(complex_.ranks):
        raise ValueError("permutation supplied in an absent chain degree")
    matrices: dict[int, sp.ImmutableMatrix] = {}
    inverse_matrices: dict[int, sp.ImmutableMatrix] = {}
    new_basis: dict[int, tuple[Hashable, ...]] = {}
    for n in complex_.degrees:
        order = tuple(permutations.get(n, tuple(range(complex_.rank(n)))))
        if sorted(order) != list(range(complex_.rank(n))):
            raise ValueError(f"degree {n}: not a permutation")
        matrix = sp.zeros(complex_.rank(n), complex_.rank(n))
        for new_position, old_position in enumerate(order):
            matrix[new_position, old_position] = 1
        matrices[n] = _immutable_matrix(matrix)
        inverse_matrices[n] = _immutable_matrix(matrix.T)
        new_basis[n] = tuple(complex_.basis[n][old] for old in order)

    new_boundaries: dict[int, sp.ImmutableMatrix] = {}
    for n in complex_.degrees:
        value = matrices.get(n - 1, _eye(complex_.rank(n - 1))) * complex_.differential(n)
        value = value * inverse_matrices.get(n, _eye(complex_.rank(n)))
        if value != _zero(value.rows, value.cols):
            new_boundaries[n] = _immutable_matrix(value)
    permuted = IntegralChainComplex(dict(complex_.ranks), new_boundaries, new_basis)
    forward = ChainMap(complex_, permuted, matrices)
    inverse = ChainMap(permuted, complex_, inverse_matrices)
    certificate = PermutationCertificate(complex_, permuted, forward, inverse)
    if not certificate.verifies():
        raise AssertionError("internal error in basis permutation")
    return certificate


# ---------------------------------------------------------------------------
# Coefficientwise minimal cancellation
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class MonomialCancellationBlock:
    """The two-term identity-pairing complex for one monomial degree."""

    monomial_degree: tuple[int, ...]
    positive_count: int
    negative_count: int
    complex: IntegralChainComplex

    @property
    def coefficient(self) -> int:
        return self.positive_count - self.negative_count

    @property
    def paired_count(self) -> int:
        return min(self.positive_count, self.negative_count)

    def homology_ranks(self) -> dict[int, int]:
        paired = self.paired_count
        return {
            n: rank
            for n, rank in (
                (0, self.positive_count - paired),
                (1, self.negative_count - paired),
            )
            if rank
        }

    def verifies(self) -> bool:
        return (
            self.complex.is_chain_complex()
            and self.complex.euler_characteristic() == self.coefficient
            and self.complex.free_homology_ranks() == self.homology_ranks()
            and sum(self.homology_ranks().values()) == abs(self.coefficient)
        )


def _monomial_block(q: tuple[int, ...], positive: int, negative: int) -> MonomialCancellationBlock:
    positive, negative = int(positive), int(negative)
    if positive < 0 or negative < 0:
        raise ValueError("sign multiplicities must be nonnegative")
    paired = min(positive, negative)
    differential = sp.zeros(positive, negative)
    for i in range(paired):
        differential[i, i] = 1
    ranks = {n: r for n, r in ((0, positive), (1, negative)) if r}
    basis = {
        0: tuple((q, "+", i) for i in range(positive)),
        1: tuple((q, "-", i) for i in range(negative)),
    }
    basis = {n: xs for n, xs in basis.items() if xs}
    boundaries = {1: _immutable_matrix(differential)} if paired else {}
    block = MonomialCancellationBlock(
        q, positive, negative, IntegralChainComplex(ranks, boundaries, basis)
    )
    if not block.verifies():
        raise AssertionError("internal error in coefficientwise cancellation")
    return block


@dataclass(frozen=True)
class CoefficientwiseCancellationComplex:
    """Direct sum of independent two-term complexes indexed by monomials."""

    axis: Mapping[str, int]
    symbols: Mapping[str, sp.Symbol]
    blocks: Mapping[tuple[int, ...], MonomialCancellationBlock]

    def coefficient_table(self) -> dict[tuple[int, ...], int]:
        return {
            q: block.coefficient
            for q, block in sorted(self.blocks.items())
            if block.coefficient
        }

    def homology_table(self) -> dict[tuple[int, ...], dict[int, int]]:
        return {
            q: block.homology_ranks()
            for q, block in sorted(self.blocks.items())
            if block.homology_ranks()
        }

    def total_homology_rank(self) -> int:
        return sum(sum(h.values()) for h in self.homology_table().values())

    def monomial(self, q: tuple[int, ...]) -> sp.Expr:
        inverse = {index: name for name, index in self.axis.items()}
        value = sp.S.One
        for index, exponent in enumerate(q):
            if exponent:
                value *= self.symbols[inverse[index]] ** exponent
        return value

    def euler_polynomial(self) -> sp.Expr:
        return sp.expand(
            sum(
                (sp.Integer(block.coefficient) * self.monomial(q)
                 for q, block in self.blocks.items()),
                sp.S.Zero,
            )
        )

    def verifies(self) -> bool:
        return all(block.verifies() for block in self.blocks.values())


def coefficientwise_cancellation(cat) -> CoefficientwiseCancellationComplex:
    """Collapse a historical ``CatPhi`` table to its sign-cancellation complex.

    Only parity of the old homological degree is retained.  This is necessary
    for an identity differential to pair every positive/negative presentation
    of a fixed monomial, and is exactly why the output is a minimal invariant
    of coefficients rather than a refinement of ``Phi``.
    """

    by_q: dict[tuple[int, ...], list[int]] = defaultdict(lambda: [0, 0])
    for (degree, q), rank in cat.counts.items():
        by_q[tuple(q)][degree % 2] += int(rank)
    blocks = {
        q: _monomial_block(q, counts[0], counts[1])
        for q, counts in sorted(by_q.items())
    }
    result = CoefficientwiseCancellationComplex(
        dict(cat.axis), dict(cat.symbols), blocks
    )
    if not result.verifies():
        raise AssertionError("coefficientwise direct sum failed verification")
    return result


# ---------------------------------------------------------------------------
# Exact low-dimensional link certificates
# ---------------------------------------------------------------------------


def _connected(vertices: set[int], edges: set[frozenset[int]]) -> bool:
    if not vertices:
        return False
    adjacency = {v: set() for v in vertices}
    for edge in edges:
        if len(edge) != 2:
            continue
        a, b = tuple(edge)
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen: set[int] = set()
    frontier = [next(iter(vertices))]
    while frontier:
        vertex = frontier.pop()
        if vertex in seen:
            continue
        seen.add(vertex)
        frontier.extend(adjacency[vertex] - seen)
    return seen == vertices


def _component_count(vertices: set[int], edges: set[frozenset[int]]) -> int:
    remaining = set(vertices)
    count = 0
    while remaining:
        count += 1
        start = next(iter(remaining))
        seen: set[int] = set()
        frontier = [start]
        while frontier:
            vertex = frontier.pop()
            if vertex in seen:
                continue
            seen.add(vertex)
            for edge in edges:
                if vertex in edge:
                    frontier.extend(set(edge) - {vertex} - seen)
        remaining -= seen
    return count


@dataclass(frozen=True)
class GraphLinkCertificate:
    """Recognition record for a finite simple graph as ``S1`` or an interval."""

    vertices: tuple[int, ...]
    edges: tuple[tuple[int, int], ...]
    degrees: Mapping[int, int]
    connected: bool
    euler_characteristic: int
    kind: str
    issues: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return self.kind in {"S1", "interval"}


def _graph_link_from_edges(edges: Sequence[Sequence[int]]) -> GraphLinkCertificate:
    edge_set = {frozenset(map(int, edge)) for edge in edges if len(set(edge)) == 2}
    vertices = set().union(*(set(edge) for edge in edge_set)) if edge_set else set()
    degrees = {v: sum(v in edge for edge in edge_set) for v in vertices}
    connected = _connected(vertices, edge_set)
    euler = len(vertices) - len(edge_set)
    issues: list[str] = []
    if not vertices:
        issues.append("empty link")
    if not connected:
        issues.append("link graph is disconnected")
    if connected and all(degree == 2 for degree in degrees.values()) and euler == 0:
        kind = "S1"
    elif (
        connected
        and sum(degree == 1 for degree in degrees.values()) == 2
        and all(degree in (1, 2) for degree in degrees.values())
        and euler == 1
    ):
        kind = "interval"
    else:
        kind = "invalid"
        issues.append("degree/Euler data is neither a circle nor an interval")
    return GraphLinkCertificate(
        tuple(sorted(vertices)),
        tuple(sorted(tuple(sorted(edge)) for edge in edge_set)),
        degrees,
        connected,
        euler,
        kind,
        tuple(dict.fromkeys(issues)),
    )


@dataclass(frozen=True)
class SurfaceLinkCertificate:
    """Recognition record for a triangulated surface as ``S2`` or ``D2``."""

    vertices: tuple[int, ...]
    edges: tuple[tuple[int, int], ...]
    triangles: tuple[tuple[int, int, int], ...]
    connected: bool
    euler_characteristic: int
    boundary_edges: tuple[tuple[int, int], ...]
    boundary_components: int
    local_vertex_links: Mapping[int, GraphLinkCertificate]
    kind: str
    issues: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return self.kind in {"S2", "D2"}


def _surface_link_from_triangles(triangles: Sequence[Sequence[int]]) -> SurfaceLinkCertificate:
    tris = {frozenset(map(int, tri)) for tri in triangles if len(set(tri)) == 3}
    vertices = set().union(*(set(tri) for tri in tris)) if tris else set()
    edges: set[frozenset[int]] = set()
    incidence: Counter = Counter()
    for tri in tris:
        for edge in itertools.combinations(sorted(tri), 2):
            frozen = frozenset(edge)
            edges.add(frozen)
            incidence[frozen] += 1
    connected = _connected(vertices, edges)
    euler = len(vertices) - len(edges) + len(tris)
    boundary = {edge for edge, count in incidence.items() if count == 1}
    boundary_vertices = set().union(*(set(edge) for edge in boundary)) if boundary else set()
    boundary_components = _component_count(boundary_vertices, boundary) if boundary else 0
    local_links: dict[int, GraphLinkCertificate] = {}
    for vertex in sorted(vertices):
        opposite_edges = [tuple(sorted(tri - {vertex})) for tri in tris if vertex in tri]
        local_links[vertex] = _graph_link_from_edges(opposite_edges)

    issues: list[str] = []
    if not tris:
        issues.append("empty 2-dimensional link")
    if any(count not in (1, 2) for count in incidence.values()):
        issues.append("an edge is incident to neither one nor two triangles")
    if not connected:
        issues.append("surface link is disconnected")
    if any(not link.valid for link in local_links.values()):
        issues.append("a surface vertex has a nonmanifold graph link")
    boundary_degrees = {
        vertex: sum(vertex in edge for edge in boundary) for vertex in boundary_vertices
    }
    if boundary and any(degree != 2 for degree in boundary_degrees.values()):
        issues.append("surface boundary is not a disjoint union of circles")

    manifold = not issues
    if manifold and not boundary and euler == 2 and all(
        link.kind == "S1" for link in local_links.values()
    ):
        kind = "S2"
    elif (
        manifold
        and boundary
        and boundary_components == 1
        and euler == 1
        and all(
            link.kind == ("interval" if vertex in boundary_vertices else "S1")
            for vertex, link in local_links.items()
        )
    ):
        kind = "D2"
    else:
        kind = "invalid"
        issues.append("surface classification data is neither S2 nor D2")
    return SurfaceLinkCertificate(
        tuple(sorted(vertices)),
        tuple(sorted(tuple(sorted(edge)) for edge in edges)),
        tuple(sorted(tuple(sorted(tri)) for tri in tris)),
        connected,
        euler,
        tuple(sorted(tuple(sorted(edge)) for edge in boundary)),
        boundary_components,
        local_links,
        kind,
        tuple(dict.fromkeys(issues)),
    )


def _normalize_tetrahedra(facets: Sequence[Sequence[int]]) -> tuple[frozenset[int], ...]:
    normalized = tuple(dict.fromkeys(frozenset(map(int, facet)) for facet in facets))
    if any(len(facet) != 4 for facet in normalized):
        raise ValueError("a pure simplicial 3-complex requires 4-vertex facets")
    return normalized


def certify_triangulated_surface(
    triangles: Sequence[Sequence[int]],
) -> SurfaceLinkCertificate:
    """Classify one finite abstract triangulated surface as ``S2``/``D2``.

    Work 46 used the same exact incidence/link calculation internally for
    vertex links.  Work 61 exposes it for connected components of a
    3-manifold boundary; it remains a two-dimensional combinatorial
    certificate and makes no global three-dimensional recognition claim.
    """

    if isinstance(triangles, (str, bytes)):
        raise TypeError("surface triangles must be a finite sequence")
    try:
        raw_triangles = tuple(triangles)
    except TypeError as exc:
        raise TypeError("surface triangles must be a finite sequence") from exc
    normalized = []
    for index, triangle in enumerate(raw_triangles):
        if isinstance(triangle, (str, bytes)):
            raise ValueError(f"surface triangle {index} is not a vertex sequence")
        try:
            vertices = tuple(triangle)
        except TypeError as exc:
            raise ValueError(
                f"surface triangle {index} is not a vertex sequence"
            ) from exc
        if len(vertices) != 3:
            raise ValueError(f"surface triangle {index} must have three vertices")
        if any(type(vertex) is not int for vertex in vertices):
            raise ValueError("surface vertex names must be exact integers")
        if len(set(vertices)) != 3:
            raise ValueError(f"surface triangle {index} repeats a vertex")
        normalized.append(tuple(sorted(vertices)))
    if len(set(normalized)) != len(normalized):
        raise ValueError("duplicate surface triangle")
    return _surface_link_from_triangles(tuple(sorted(normalized)))


def vertex_link_certificate(
    facets: Sequence[Sequence[int]], vertex: int
) -> SurfaceLinkCertificate:
    """Certify the link of ``vertex`` as a combinatorial ``S2`` or ``D2``."""

    tets = _normalize_tetrahedra(facets)
    triangles = [tuple(sorted(tet - {vertex})) for tet in tets if vertex in tet]
    return _surface_link_from_triangles(triangles)


def edge_link_certificate(
    facets: Sequence[Sequence[int]], edge: Sequence[int]
) -> GraphLinkCertificate:
    """Certify the link of an edge as a combinatorial ``S1`` or interval."""

    tets = _normalize_tetrahedra(facets)
    edge_set = frozenset(map(int, edge))
    if len(edge_set) != 2:
        raise ValueError("an edge has exactly two vertices")
    opposite = [tuple(sorted(tet - edge_set)) for tet in tets if edge_set <= tet]
    return _graph_link_from_edges(opposite)


@dataclass(frozen=True)
class Simplicial3Certificate:
    """Exact local-manifold certificate for a finite pure 3-complex."""

    facets: tuple[tuple[int, int, int, int], ...]
    connected: bool
    triangle_incidence: Mapping[tuple[int, int, int], int]
    boundary_triangles: tuple[tuple[int, int, int], ...]
    vertex_links: Mapping[int, SurfaceLinkCertificate]
    edge_links: Mapping[tuple[int, int], GraphLinkCertificate]
    kind: str
    issues: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return self.kind in {"closed_3_manifold", "3_manifold_with_boundary"}


def certify_simplicial_3complex(
    facets: Sequence[Sequence[int]],
) -> Simplicial3Certificate:
    """Check pure tetrahedral incidence and every vertex/edge link exactly."""

    tets = _normalize_tetrahedra(facets)
    vertices = set().union(*(set(tet) for tet in tets)) if tets else set()
    edges = {
        frozenset(edge)
        for tet in tets
        for edge in itertools.combinations(sorted(tet), 2)
    }
    triangle_counts: Counter = Counter(
        frozenset(triangle)
        for tet in tets
        for triangle in itertools.combinations(sorted(tet), 3)
    )
    connected = _connected(vertices, edges)
    boundary = {tri for tri, count in triangle_counts.items() if count == 1}
    vertex_links = {
        vertex: vertex_link_certificate(tets, vertex) for vertex in sorted(vertices)
    }
    edge_links = {
        tuple(sorted(edge)): edge_link_certificate(tets, edge)
        for edge in sorted(edges, key=lambda item: tuple(sorted(item)))
    }
    issues: list[str] = []
    if not tets:
        issues.append("empty 3-complex")
    if not connected:
        issues.append("3-complex is disconnected")
    if any(count not in (1, 2) for count in triangle_counts.values()):
        issues.append("a triangle has incidence outside {1,2}")
    if any(not link.valid for link in vertex_links.values()):
        issues.append("a vertex link is neither S2 nor D2")
    if any(not link.valid for link in edge_links.values()):
        issues.append("an edge link is neither S1 nor an interval")

    if not issues and not boundary:
        expected = (
            all(link.kind == "S2" for link in vertex_links.values())
            and all(link.kind == "S1" for link in edge_links.values())
        )
        kind = "closed_3_manifold" if expected else "invalid"
        if not expected:
            issues.append("closed complex has boundary-type local links")
    elif not issues and boundary:
        kind = "3_manifold_with_boundary"
    else:
        kind = "invalid"
    return Simplicial3Certificate(
        tuple(sorted(tuple(sorted(tet)) for tet in tets)),
        connected,
        {tuple(sorted(tri)): count for tri, count in sorted(
            triangle_counts.items(), key=lambda item: tuple(sorted(item[0]))
        )},
        tuple(sorted(tuple(sorted(tri)) for tri in boundary)),
        vertex_links,
        edge_links,
        kind,
        tuple(dict.fromkeys(issues)),
    )


# ---------------------------------------------------------------------------
# Sage homology, fundamental-group presentations, and finite-target detectors
# ---------------------------------------------------------------------------


def _sage_complex(facets: Sequence[Sequence[int]]):
    from sage.all import SimplicialComplex

    return SimplicialComplex(
        maximal_faces=[tuple(sorted(map(int, facet))) for facet in facets]
    )


def integral_homology_signature(
    facets: Sequence[Sequence[int]], *, reduced: bool = False
) -> dict[int, tuple[int, ...]]:
    """Integral homology as Sage invariant-factor tuples.

    Sage uses ``0`` for a free ``ZZ`` summand.  Trivial groups are omitted,
    so an ordinary homology 3-sphere is recorded as ``{0:(0,), 3:(0,)}``.
    """

    from sage.all import ZZ

    homology = _sage_complex(facets).homology(base_ring=ZZ, reduced=reduced)
    result: dict[int, tuple[int, ...]] = {}
    for degree, group in homology.items():
        invariants = tuple(int(value) for value in group.invariants())
        if invariants:
            result[int(degree)] = invariants
    return result


@dataclass(frozen=True)
class FundamentalGroupCertificate:
    """The presentation returned by Sage for one explicit simplicial complex."""

    generator_names: tuple[str, ...]
    relator_words: tuple[tuple[int, ...], ...]
    presentation: str
    order: int | None
    group: object = field(repr=False, compare=False)

    @property
    def generator_count(self) -> int:
        return len(self.generator_names)


def fundamental_group_certificate(
    facets: Sequence[Sequence[int]],
) -> FundamentalGroupCertificate:
    """Expose Sage's actual ``pi_1`` presentation and its finite order, if any."""

    from sage.all import Infinity

    group = _sage_complex(facets).fundamental_group()
    raw_order = group.order()
    order = None if raw_order == Infinity else int(raw_order)
    return FundamentalGroupCertificate(
        tuple(str(generator) for generator in group.gens()),
        tuple(tuple(int(letter) for letter in relation.Tietze())
              for relation in group.relations()),
        str(group),
        order,
        group,
    )


@dataclass(frozen=True)
class FiniteTargetHomomorphisms:
    """Exhaustive assignments satisfying actual relator words in a finite group."""

    source_generator_count: int
    relator_words: tuple[tuple[int, ...], ...]
    target_order: int
    assignments_checked: int
    homomorphism_count: int
    image_order_counts: Mapping[int, int]

    @property
    def normalized_groupoid_count(self) -> sp.Rational:
        return sp.Rational(self.homomorphism_count, self.target_order)


def enumerate_homomorphisms_to_finite_group(
    presentation: FundamentalGroupCertificate,
    target,
    *,
    max_assignments: int = 1_000_000,
) -> FiniteTargetHomomorphisms:
    """Enumerate ``Hom(pi_1,target)`` from Sage's relators, with no oracle count.

    Each tuple of target elements is substituted into every Tietze word.
    Negative letters use the genuine group inverse ``element ** -1``.  The
    image-order distribution distinguishes the trivial map from surjections.
    """

    elements = tuple(target)
    generator_count = presentation.generator_count
    assignments = len(elements) ** generator_count
    if assignments > max_assignments:
        raise ValueError(
            f"refusing {assignments} assignments; raise max_assignments explicitly"
        )
    identity = target.one()

    def evaluate(word: Sequence[int], images: Sequence[object]):
        value = identity
        for letter in word:
            generator = images[abs(letter) - 1]
            value *= generator if letter > 0 else generator ** -1
        return value

    count = 0
    image_orders: Counter = Counter()
    for images in itertools.product(elements, repeat=generator_count):
        if all(evaluate(word, images) == identity
               for word in presentation.relator_words):
            count += 1
            if images:
                image_order = int(target.subgroup(list(images)).order())
            else:
                image_order = 1
            image_orders[image_order] += 1
    return FiniteTargetHomomorphisms(
        generator_count,
        presentation.relator_words,
        int(target.order()),
        assignments,
        count,
        dict(sorted(image_orders.items())),
    )


# ---------------------------------------------------------------------------
# Exact replay certificates for the already guarded Pachner moves
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PachnerMove:
    """One deterministic move instruction for :func:`replay_pachner_history`."""

    kind: str
    simplex: tuple[int, ...]
    label: object = 0


def _canonical_facets(tets: Sequence[Sequence[int]]) -> tuple[tuple[int, ...], ...]:
    return tuple(sorted(tuple(sorted(map(int, tet))) for tet in tets))


@dataclass(frozen=True)
class PachnerHistoryCertificate:
    """Replay record proving only the displayed fixture's construction history."""

    moves: tuple[PachnerMove, ...]
    states: tuple[tuple[tuple[int, ...], ...], ...]
    local_kinds: tuple[str, ...]
    exact_boundary_preserved: tuple[bool, ...]
    moves_applied: bool
    endpoint_matches: bool
    issues: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return (
            self.moves_applied
            and self.endpoint_matches
            and all(kind in {"closed_3_manifold", "3_manifold_with_boundary"}
                    for kind in self.local_kinds)
            and all(self.exact_boundary_preserved)
            and not self.issues
        )


def replay_pachner_history(start, moves: Sequence[PachnerMove], expected_end) \
        -> PachnerHistoryCertificate:
    """Replay a finite 1<->4/2<->3 history and check its exact endpoint.

    This is a construction certificate for the supplied history, not a search
    algorithm and not an invocation of Pachner connectivity for arbitrary
    inputs.
    """

    from . import pachner as P

    current = start.copy()
    states = [_canonical_facets(current.tets)]
    local = [certify_simplicial_3complex(states[-1]).kind]
    boundaries: list[bool] = []
    issues: list[str] = []
    applied = True
    for index, move in enumerate(moves):
        before = current
        try:
            if move.kind == "1-4":
                current = P.pachner_1_4(
                    before, frozenset(move.simplex), label=move.label
                )
            elif move.kind == "4-1":
                if len(move.simplex) != 1:
                    raise ValueError("4-1 instruction requires one vertex")
                current = P.pachner_4_1(before, move.simplex[0])
            elif move.kind == "2-3":
                current = P.pachner_2_3(before, frozenset(move.simplex))
            elif move.kind == "3-2":
                current = P.pachner_3_2(before, frozenset(move.simplex))
            else:
                raise ValueError(f"unknown Pachner move {move.kind!r}")
        except Exception as error:  # preserve a diagnostic certificate
            applied = False
            issues.append(f"step {index} {move.kind}: {error}")
            break
        before_boundary = set(P.boundary_triangles(before))
        after_boundary = set(P.boundary_triangles(current))
        boundary_vertices = set().union(*(set(face) for face in before_boundary))
        same_labels = all(
            before.labels.get(vertex) == current.labels.get(vertex)
            for vertex in boundary_vertices
        )
        boundaries.append(before_boundary == after_boundary and same_labels)
        states.append(_canonical_facets(current.tets))
        link_certificate = certify_simplicial_3complex(states[-1])
        local.append(link_certificate.kind)
        if not link_certificate.valid:
            issues.append(f"step {index} has invalid local links")

    endpoint = (
        _canonical_facets(current.tets) == _canonical_facets(expected_end.tets)
        and current.labels == expected_end.labels
    )
    if not endpoint:
        issues.append("replayed endpoint does not match the declared endpoint")
    return PachnerHistoryCertificate(
        tuple(moves),
        tuple(states),
        tuple(local),
        tuple(boundaries),
        applied,
        endpoint,
        tuple(issues),
    )
