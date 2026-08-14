"""Exact rank-two spherical and branched Dijkgraaf--Witten data.

This module keeps two convention-sensitive constructions separate.

* ``fibonacci_spherical_data`` fixes the positive spherical Fibonacci gauge
  and turns the ordered associator into the tetrahedral tensor

      Tet(a,b,c,d,e,f) = F(a,b,c,d,e,f) / sqrt(d_e d_f).

  The project convention is
  ``(a,b,c,d,e,f)=(g01,g12,g23,g03,g02,g13)``.
* ``PointedZ2DWData`` is branched and oriented.  Its cocycle is deliberately
  not treated as an unbranched, geometric-``S4``-constant tensor.

All enumerators below use exact SymPy algebra.  They are finite regressions
for the displayed local identities, not a classification of arbitrary
rank-two fusion rings.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import itertools
from typing import Callable, Mapping, Sequence

import sympy as sp

from apoly.sixj import geometric_tetrahedral_edge_group

__all__ = [
    "PHI",
    "RankTwoSphericalData",
    "PointedZ2DWData",
    "CubicCohomologyModel",
    "PartitionEvaluation",
    "TVEvaluation",
    "fibonacci_spherical_data",
    "raw_f_to_tet",
    "tet_to_raw_f",
    "multiplicity_free_gauge_factor",
    "tetrahedral_symmetry_residuals",
    "weighted_two_three_residuals",
    "bubble_orthogonality_residuals",
    "one_four_residuals",
    "z2_omega",
    "z2_cocycle_residuals",
    "dw_oriented_two_three_residuals",
    "dw_one_four_residuals",
    "dw_small_manifold_panel",
    "fibonacci_tv_panel",
    "exact_simplify",
    "exact_zero",
]


ZERO = sp.S.Zero
ONE = sp.S.One
PHI = (ONE + sp.sqrt(5)) / 2


@lru_cache(maxsize=None)
def exact_simplify(value: sp.Expr) -> sp.Expr:
    """Normalize expressions in the positive real Fibonacci radical field."""

    return sp.simplify(sp.radsimp(sp.powdenest(sp.sympify(value), force=True)))


def exact_zero(value: sp.Expr) -> bool:
    """Decide the zero expressions produced by this module exactly."""

    return exact_simplify(value) == 0


@dataclass(frozen=True)
class RankTwoSphericalData:
    """Multiplicity-free, self-dual rank-two spherical data in a fixed gauge.

    ``f_entries`` stores the non-unit entries
    ``(d,e,f,F^{111}_d[e,f])``.  The unit normalization fixes every admissible
    ``F`` with at least one of ``a,b,c`` equal to ``unit`` to one.  The
    pivotal signs and dimensions record the common left/right spherical
    traces.  This is enough data for the convention-fixed local TV checks;
    it is not a general fusion-category moduli stack.
    """

    name: str
    labels: tuple[int, int]
    unit: int
    duals: tuple[int, int]
    fusion_11: tuple[int, ...]
    quantum_dimensions: tuple[sp.Expr, sp.Expr]
    pivotal_signs: tuple[int, int]
    f_entries: tuple[tuple[int, int, int, sp.Expr], ...]
    positive_unitary: bool
    gauge_scope: str

    def dual(self, label: int) -> int:
        return self.duals[label]

    def dimension(self, label: int) -> sp.Expr:
        return self.quantum_dimensions[label]

    @property
    def total_dimension_squared(self) -> sp.Expr:
        return exact_simplify(sum(d * d for d in self.quantum_dimensions))

    def fusion(self, a: int, b: int) -> tuple[int, ...]:
        if a not in self.labels or b not in self.labels:
            raise ValueError(f"labels must lie in {self.labels}: {(a, b)}")
        if a == self.unit:
            return (b,)
        if b == self.unit:
            return (a,)
        return self.fusion_11

    def admissible_triple(self, a: int, b: int, c: int) -> bool:
        """Whether ``Hom(a tensor b,c*)`` is one-dimensional."""

        return self.dual(c) in self.fusion(a, b)

    def admissible_channels(
        self, a: int, b: int, c: int, d: int
    ) -> tuple[tuple[int, ...], tuple[int, ...]]:
        rows = tuple(e for e in self.fusion(a, b) if d in self.fusion(e, c))
        cols = tuple(f for f in self.fusion(b, c) if d in self.fusion(a, f))
        return rows, cols

    def raw_f_args(self, a: int, b: int, c: int, d: int, e: int, f: int) -> sp.Expr:
        rows, cols = self.admissible_channels(a, b, c, d)
        if e not in rows or f not in cols:
            return ZERO
        if self.unit in (a, b, c):
            return ONE
        table = {(dd, ee, ff): value for dd, ee, ff, value in self.f_entries}
        return sp.sympify(table.get((d, e, f), ZERO))

    @lru_cache(maxsize=None)
    def raw_f(self, edges: tuple[int, ...]) -> sp.Expr:
        """Raw ``F`` read from project edge order ``g01,g02,g03,g12,g13,g23``."""

        if len(edges) != 6:
            raise ValueError("a tetrahedron has six edge labels")
        g01, g02, g03, g12, g13, g23 = map(int, edges)
        return self.raw_f_args(g01, g12, g23, g03, g02, g13)

    @lru_cache(maxsize=None)
    def tet(self, edges: tuple[int, ...]) -> sp.Expr:
        """Spherically normalized tetrahedral tensor in the project convention."""

        if len(edges) != 6:
            raise ValueError("a tetrahedron has six edge labels")
        _, e, _, _, f, _ = map(int, edges)
        return raw_f_to_tet(self.raw_f(edges), self.dimension(e), self.dimension(f))


def fibonacci_spherical_data() -> RankTwoSphericalData:
    """The positive/unitary Fibonacci spherical root in symmetric vertex gauge.

    Both simples are self-dual, ``tau*tau = 1+tau``, ``d_tau=phi``, and the
    chosen ``F^{tau,tau,tau}_tau`` is real orthogonal with positive
    off-diagonal entries.  Unit trivalent bases and pivotal signs are fixed to
    ``+1``.  This gauge choice, rather than an arbitrary raw ``F`` gauge, is
    the scope in which literal tetrahedral symmetry is asserted.
    """

    return RankTwoSphericalData(
        name="Fibonacci positive spherical",
        labels=(0, 1),
        unit=0,
        duals=(0, 1),
        fusion_11=(0, 1),
        quantum_dimensions=(ONE, PHI),
        pivotal_signs=(1, 1),
        f_entries=(
            (0, 1, 1, ONE),
            (1, 0, 0, ONE / PHI),
            (1, 0, 1, ONE / sp.sqrt(PHI)),
            (1, 1, 0, ONE / sp.sqrt(PHI)),
            (1, 1, 1, -ONE / PHI),
        ),
        positive_unitary=True,
        gauge_scope=(
            "unit-normalized symmetric orthonormal trivalent bases; "
            "positive off-diagonal F entries; canonical positive pivotal structure"
        ),
    )


def raw_f_to_tet(raw_f: sp.Expr, d_e: sp.Expr, d_f: sp.Expr) -> sp.Expr:
    """The fixed-gauge spherical projection ``F -> Tet``."""

    if exact_zero(d_e) or exact_zero(d_f):
        raise ZeroDivisionError("spherical dimensions must be nonzero")
    return exact_simplify(sp.sympify(raw_f) / sp.sqrt(d_e * d_f))


def tet_to_raw_f(tet: sp.Expr, d_e: sp.Expr, d_f: sp.Expr) -> sp.Expr:
    """Inverse of :func:`raw_f_to_tet` when the dimensions are nonzero."""

    if exact_zero(d_e) or exact_zero(d_f):
        raise ZeroDivisionError("spherical dimensions must be nonzero")
    return exact_simplify(sp.sympify(tet) * sp.sqrt(d_e * d_f))


def multiplicity_free_gauge_factor(
    vertex_basis: Mapping[tuple[int, int, int], sp.Expr],
    a: int,
    b: int,
    c: int,
    d: int,
    e: int,
    f: int,
) -> sp.Expr:
    """Gauge factor for an ordered multiplicity-free ``F`` entry.

    For trivalent basis scalars ``u_ab^c`` the transformed entry is this
    factor times the old entry.  A unit-normalized gauge has every scalar with
    a unit input equal to one.  Tetrahedral constancy is only claimed after
    fixing the symmetric spherical gauge used by :func:`fibonacci_spherical_data`.
    """

    def u(x: int, y: int, z: int) -> sp.Expr:
        value = sp.sympify(vertex_basis.get((x, y, z), ONE))
        if exact_zero(value):
            raise ZeroDivisionError("vertex-basis gauge scalars must be nonzero")
        return value

    return exact_simplify(u(a, b, e) * u(e, c, d) / (u(b, c, f) * u(a, f, d)))


def _tetrahedron_edges(
    tetrahedron: Sequence[int], edge_labels: Mapping[frozenset[int], int]
) -> tuple[int, ...]:
    vertices = sorted(tetrahedron)
    return tuple(
        edge_labels[frozenset((vertices[i], vertices[j]))]
        for i in range(4)
        for j in range(i + 1, 4)
    )


def tetrahedral_symmetry_residuals(
    data: RankTwoSphericalData,
) -> tuple[tuple[tuple[int, ...], tuple[int, ...], sp.Expr], ...]:
    """All 64 x 24 exact residuals for geometric tetrahedral symmetry."""

    out = []
    group = sorted(geometric_tetrahedral_edge_group())
    for edges in itertools.product(data.labels, repeat=6):
        base = data.tet(edges)
        for permutation in group:
            moved = tuple(edges[permutation[j]] for j in range(6))
            out.append((edges, permutation, exact_simplify(base - data.tet(moved))))
    return tuple(out)


_BIPYRAMID_BOUNDARY_EDGES = tuple(
    frozenset((i, j))
    for i in range(5)
    for j in range(i + 1, 5)
    if {i, j} != {3, 4}
)


def weighted_two_three_residuals(
    data: RankTwoSphericalData, *, include_internal_dimension: bool = True
) -> tuple[tuple[tuple[int, ...], sp.Expr], ...]:
    """The 512 bipyramid residuals for the weighted (or bare) ``2<->3`` cut."""

    out = []
    for boundary in itertools.product(data.labels, repeat=9):
        labels = dict(zip(_BIPYRAMID_BOUNDARY_EDGES, boundary))
        z2 = data.tet(_tetrahedron_edges((0, 1, 2, 3), labels))
        z2 *= data.tet(_tetrahedron_edges((0, 1, 2, 4), labels))
        z3 = ZERO
        for internal in data.labels:
            extended = dict(labels)
            extended[frozenset((3, 4))] = internal
            term = ONE
            if include_internal_dimension:
                term *= data.dimension(internal)
            for tet in ((0, 1, 3, 4), (1, 2, 3, 4), (0, 2, 3, 4)):
                term *= data.tet(_tetrahedron_edges(tet, extended))
            z3 += term
        out.append((boundary, exact_simplify(z2 - z3)))
    return tuple(out)


def bubble_orthogonality_residuals(
    data: RankTwoSphericalData,
) -> tuple[tuple[tuple[int, int, int, int, int, int], sp.Expr], ...]:
    """Every channel case of the dimension-weighted bubble identity.

    The checked equation is

    ``sum_f d_f Tet(e,f) Tet(e',f) = delta(e,e')/d_e``.
    """

    out = []
    for a, b, c, d in itertools.product(data.labels, repeat=4):
        rows, cols = data.admissible_channels(a, b, c, d)
        for e, e_prime in itertools.product(rows, repeat=2):
            lhs = ZERO
            for f in cols:
                edges = (a, e, d, b, f, c)
                edges_prime = (a, e_prime, d, b, f, c)
                lhs += data.dimension(f) * data.tet(edges) * data.tet(edges_prime)
            rhs = ONE / data.dimension(e) if e == e_prime else ZERO
            key = (a, b, c, d, e, e_prime)
            out.append((key, exact_simplify(lhs - rhs)))
    return tuple(out)


_TETRAHEDRON_BOUNDARY_EDGES = tuple(
    frozenset((i, j)) for i in range(4) for j in range(i + 1, 4)
)


def one_four_residuals(
    data: RankTwoSphericalData,
) -> tuple[tuple[tuple[int, ...], sp.Expr], ...]:
    """The 64 normalized stellar ``1<->4`` residuals.

    A new interior vertex contributes ``D^-2``.  Its four incident edges are
    summed with their quantum dimensions.  This is a finite local identity
    sufficient to fix the normalization used by the closed state sum.
    """

    out = []
    for boundary in itertools.product(data.labels, repeat=6):
        labels = dict(zip(_TETRAHEDRON_BOUNDARY_EDGES, boundary))
        left = data.tet(_tetrahedron_edges((0, 1, 2, 3), labels))
        right = ZERO
        for internal in itertools.product(data.labels, repeat=4):
            extended = dict(labels)
            term = ONE
            for vertex, label in enumerate(internal):
                extended[frozenset((vertex, 4))] = label
                term *= data.dimension(label)
            for tet in ((0, 1, 2, 4), (0, 1, 3, 4), (0, 2, 3, 4), (1, 2, 3, 4)):
                term *= data.tet(_tetrahedron_edges(tet, extended))
            right += term
        right /= data.total_dimension_squared
        out.append((boundary, exact_simplify(left - right)))
    return tuple(out)


def z2_omega(epsilon: int, a: int, b: int, c: int) -> int:
    """The normalized pointed cocycle ``(-1)^(epsilon*a*b*c)``."""

    if epsilon not in (0, 1) or any(x not in (0, 1) for x in (a, b, c)):
        raise ValueError("epsilon and Z/2 labels must be zero or one")
    return -1 if epsilon * a * b * c % 2 else 1


@dataclass(frozen=True)
class PointedZ2DWData:
    """Branched, oriented pointed ``Z/2`` Dijkgraaf--Witten data."""

    epsilon: int
    labels: tuple[int, int] = (0, 1)
    unit: int = 0
    duals: tuple[int, int] = (0, 1)
    quantum_dimensions: tuple[int, int] = (1, 1)

    def __post_init__(self) -> None:
        if self.epsilon not in (0, 1):
            raise ValueError("epsilon must be zero or one")

    @property
    def cohomology_class(self) -> str:
        return "trivial" if self.epsilon == 0 else "nontrivial cubic"

    def omega(self, a: int, b: int, c: int) -> int:
        return z2_omega(self.epsilon, a, b, c)

    @staticmethod
    def flat(edges: Sequence[int]) -> bool:
        if len(edges) != 6:
            raise ValueError("a tetrahedron has six edge labels")
        g01, g02, g03, g12, g13, g23 = map(int, edges)
        return (
            (g01 + g12) % 2 == g02
            and (g01 + g13) % 2 == g03
            and (g02 + g23) % 2 == g03
            and (g12 + g23) % 2 == g13
        )

    def tetrahedron(self, edges: Sequence[int], orientation: int = 1) -> sp.Expr:
        """Branched weight; reversing orientation uses the multiplicative inverse."""

        if orientation not in (-1, 1):
            raise ValueError("orientation must be +1 or -1")
        if not self.flat(edges):
            return ZERO
        g01, _, _, g12, _, g23 = map(int, edges)
        value = sp.Integer(self.omega(g01, g12, g23))
        return value if orientation == 1 else ONE / value


def z2_cocycle_residuals(data: PointedZ2DWData) -> tuple[tuple[tuple[int, ...], int], ...]:
    """All 16 normalized 3-cocycle residuals for one pointed datum."""

    out = []
    for a, b, c, d in itertools.product((0, 1), repeat=4):
        lhs = data.omega(b, c, d) * data.omega(a, (b + c) % 2, d) * data.omega(a, b, c)
        rhs = data.omega((a + b) % 2, c, d) * data.omega(a, b, (c + d) % 2)
        out.append(((a, b, c, d), lhs - rhs))
    return tuple(out)


def _z2_edges_from_vertex_values(values: Mapping[int, int]) -> dict[frozenset[int], int]:
    vertices = sorted(values)
    return {
        frozenset((i, j)): (values[i] + values[j]) % 2
        for pos, i in enumerate(vertices)
        for j in vertices[pos + 1 :]
    }


def dw_oriented_two_three_residuals(
    data: PointedZ2DWData,
) -> tuple[tuple[tuple[int, ...], sp.Expr], ...]:
    """The oriented ``2<->3`` identity on all 16 flat 4-simplex boundaries.

    Face ``i`` of ``[0,1,2,3,4]`` has sign ``(-1)^i``.  Thus the product of
    the five orientation-aware face weights is one; equivalently the three
    even faces equal the two odd faces.  Negative signs call the inverse
    branch explicitly even though the present cocycles happen to be real.
    """

    out = []
    for tail in itertools.product((0, 1), repeat=4):
        values = {0: 0, **{i + 1: tail[i] for i in range(4)}}
        labels = _z2_edges_from_vertex_values(values)
        signed_product = ONE
        for omitted in range(5):
            face = tuple(v for v in range(5) if v != omitted)
            orientation = 1 if omitted % 2 == 0 else -1
            signed_product *= data.tetrahedron(
                _tetrahedron_edges(face, labels), orientation=orientation
            )
        out.append((tail, exact_simplify(signed_product - ONE)))
    return tuple(out)


def dw_one_four_residuals(
    data: PointedZ2DWData,
) -> tuple[tuple[tuple[int, ...], sp.Expr], ...]:
    """The eight boundary cases of normalized branched ``1<->4``.

    The new vertex value has two choices.  Division by ``|Z/2|=2`` cancels
    that gauge multiplicity.  For a new greatest vertex the four oriented
    tetrahedra have signs ``+,-,+,-``.
    """

    out = []
    for tail in itertools.product((0, 1), repeat=3):
        boundary_values = {0: 0, 1: tail[0], 2: tail[1], 3: tail[2]}
        boundary_labels = _z2_edges_from_vertex_values(boundary_values)
        left = data.tetrahedron(_tetrahedron_edges((0, 1, 2, 3), boundary_labels))
        total = ZERO
        for x4 in (0, 1):
            values = {**boundary_values, 4: x4}
            labels = _z2_edges_from_vertex_values(values)
            term = ONE
            for tet, orientation in (
                ((0, 1, 2, 4), 1),
                ((0, 1, 3, 4), -1),
                ((0, 2, 3, 4), 1),
                ((1, 2, 3, 4), -1),
            ):
                term *= data.tetrahedron(_tetrahedron_edges(tet, labels), orientation)
            total += term
        out.append((tail, exact_simplify(left - total / 2)))
    return tuple(out)


@dataclass(frozen=True)
class CubicCohomologyModel:
    """Finite ``H^1(-;F2)`` plus the cubic evaluation on the fundamental class."""

    name: str
    h1_rank: int
    cubic_monomials: tuple[tuple[int, int, int], ...]
    ring_derivation: str

    def cubic_evaluation(self, coordinates: Sequence[int]) -> int:
        if len(coordinates) != self.h1_rank:
            raise ValueError("wrong number of H^1 coordinates")
        total = 0
        for i, j, k in self.cubic_monomials:
            total ^= coordinates[i] * coordinates[j] * coordinates[k]
        return total


@dataclass(frozen=True)
class PartitionEvaluation:
    value: Fraction
    positive_terms: int
    negative_terms: int
    derivation: str


def _dw_partition(model: CubicCohomologyModel, epsilon: int) -> PartitionEvaluation:
    signs = []
    for coordinates in itertools.product((0, 1), repeat=model.h1_rank):
        phase = epsilon * model.cubic_evaluation(coordinates)
        signs.append(-1 if phase % 2 else 1)
    return PartitionEvaluation(
        value=Fraction(sum(signs), 2),
        positive_terms=signs.count(1),
        negative_terms=signs.count(-1),
        derivation=model.ring_derivation,
    )


def dw_small_manifold_panel(epsilon: int) -> dict[str, PartitionEvaluation]:
    """Compute the connected closed ``Z/2`` DW panel from mod-two cup cubes.

    The normalization is
    ``(1/2) sum_{a in H^1(M;F2)} (-1)^(epsilon <a^3,[M]>)``.
    Ring presentations, rather than an oracle table, determine every phase.
    """

    models = (
        CubicCohomologyModel("S3", 0, (), "H^1(S^3;F2)=0"),
        CubicCohomologyModel(
            "S2xS1", 1, (), "H*(S^2xS^1;F2): the degree-one generator u has u^2=0"
        ),
        CubicCohomologyModel(
            "RP3", 1, ((0, 0, 0),), "H*(RP^3;F2)=F2[x]/(x^4), with <x^3,[RP^3]>=1"
        ),
        CubicCohomologyModel(
            "T3", 3, (), "H*(T^3;F2) is exterior on degree-one lifts; every a has a^2=0"
        ),
        CubicCohomologyModel(
            "PoincareSphere", 0, (), "the integral homology sphere has H^1(-;F2)=0"
        ),
    )
    return {model.name: _dw_partition(model, epsilon) for model in models}


@dataclass(frozen=True)
class TVEvaluation:
    value: sp.Expr
    derivation: str


def fibonacci_tv_panel(data: RankTwoSphericalData | None = None) -> dict[str, TVEvaluation]:
    """Exact Fibonacci TV/state-space values justified without a triangulation oracle.

    With the vertex normalization used above, ``TV(S3)=D^-2`` and
    ``TV(Sigma x S1)=dim Z(Sigma)``.  Fibonacci is modular of rank two, so
    its center is ``Fib x Fib^rev`` and the torus state space has rank four.
    No value for a nontrivial homology sphere is inferred from homology alone.
    """

    data = fibonacci_spherical_data() if data is None else data
    return {
        "S3": TVEvaluation(
            exact_simplify(ONE / data.total_dimension_squared),
            "the normalized spherical state sum gives TV(S^3)=1/D^2",
        ),
        "S2xS1": TVEvaluation(
            ONE, "TV(S^2xS^1)=dim Z(S^2)=1 for the indecomposable vacuum sector"
        ),
        "T3": TVEvaluation(
            sp.Integer(len(data.labels) ** 2),
            "TV(T^3)=dim Z(T^2)=rank Z(Fib)=rank(Fib x Fib^rev)=2^2",
        ),
    }
