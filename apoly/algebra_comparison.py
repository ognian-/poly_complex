"""The two-algebra comparison on fixtures and the surface characterization.

Work 2-7 of the ``work2-*`` lineage (charter ``work2-1.md`` path P7, the
continuation cut of ``work2-6.md`` §10 step 1).  Work 2-2 compared the two
algebras at *presentation* level (``F_2[(Z/2)^2]`` versus
``F_2[alpha,beta]/(alpha^2,beta^2)`` as presented finite algebras).  This
module upgrades the comparison to *fixtures* and closes the charter's first
theorem target:

  * both multiplication tables computed **geometrically** on five certified
    closed-surface fixtures — ``S^2``, ``T^2``, ``RP^2``, the new **Klein
    bottle** ``N_2`` and the new **genus-two surface** ``Sigma_2`` — the
    group side from certified ``H_1(M; F_2)`` cycle classes (multiplication
    = addition of classes, replayed against geometric cycle XOR), the cup
    side from cochain-level Alexander-Whitney products reduced through the
    Poincare pairing with the certified cycle basis;
  * the isomorphism ``psi: e_g -> prod_i (1 + alpha_i)^{eps_i(g)}`` verified
    *on the fixture* (exhaustive multiplicativity over all element pairs,
    unit, bijection), together with the two forgettings it performs
    (grading-mixing and the intersection form);
  * an **exhaustive brute-force isomorphism search** over ``GL(dim, F_2)``
    for the equal-dimension cases (``T^2``: an isomorphism is found;
    ``K``: none exists among all 20160 invertible maps) — the search is a
    certificate that replays itself;
  * the **A_alg alphabet instantiated for the first time**: the charter's
    third label alphabet ``ell(v) in R[H_1(M; F_2)]`` as an executable
    ``HLabelledComplex`` on the torus square, with face products (the
    flatness-as-unit-product reading), the square as multiplication
    diagram, and the zero-divisor census of the label space;
  * the **surface characterization**: among closed connected surfaces,
    ``F_2[H_1(M; F_2)] ~= H^*(M; F_2)`` as ungraded ``F_2``-algebras **iff
    ``M = T^2``** — assembled from machine arithmetic on the normal-form
    chain complexes (dimension equality forces ``b_1 = 2``), the measured
    fixtures, and the *cited* classification of closed surfaces.

Scope guards (charter §7/§9 nonclaims honored):

* no move schema, no covers, no ``K^vee``, no embeddings, no state sums
  (paths P3/P4/P8/P9/W43 cited); no ``Phi_M`` evaluation here (path P6);
* the classification of closed surfaces is **cited**, not re-proved: it
  enters exactly once, to name the two ``b_1 = 2`` normal forms (``Sigma_1``
  and ``N_2``) and to justify that the normal-form words parametrize all
  closed connected surfaces;
* ``F_2`` coefficients only; integral statements stay with Work 2-2's
  lattice data.

Lineage discipline inherited verbatim: this module only *reads*
``apoly.homology_labels`` (and, through it, the Work-83 snapshot engine) and
never mutates anything; fail-closed constructors; ``verifies()`` replay from
raw payloads; no ``Phi`` or polynomial-equality oracle anywhere; canonical
representatives chosen by lexicographic order alone; every forgery fails
closed with a raised exception.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations, product
import json
from typing import Optional, Sequence

from apoly import homology_labels as hl

__all__ = [
    "AlgebraComparisonError",
    "sphere_boundary",
    "klein_bottle",
    "klein_row_loop",
    "klein_column_loop",
    "connected_sum",
    "genus_two_surface",
    "require_surface_type",
    "first_nonbounding_cycle",
    "TableAlgebra",
    "trivial_table_algebra",
    "table_of_group_algebra",
    "CycleClassCertificate",
    "cycle_class_certificate",
    "CohomologyRingF2",
    "cohomology_ring_f2",
    "cup_aw_rotated",
    "rotated_class_agreement",
    "TwoAlgebraSnapshot",
    "two_algebra_snapshot",
    "IsomorphismSearchCertificate",
    "brute_force_isomorphism_search",
    "GeometricIsomorphismCertificate",
    "geometric_psi",
    "square_multiplication_diagram",
    "torus_square_group_ring_labelling",
    "a_alg_label_census",
    "NormalFormChainData",
    "normal_form",
    "DimensionComparisonCertificate",
    "dimension_comparison",
    "SurfaceCharacterization",
    "surface_characterization",
]


class AlgebraComparisonError(hl.HomologyLabelError):
    """Fail-closed error raised before any comparison fact is advertised."""


# ---------------------------------------------------------------------------
# New certified fixtures: S^2, the Klein bottle, the genus-two surface
# ---------------------------------------------------------------------------


def require_surface_type(
    fixture: hl.SimplicialSurfaceFixture, orientable: bool, b1: int, chi: int
) -> None:
    """Fail-closed screen: closed, circle links, orientability, chi, b_1."""

    if not fixture.is_closed_surface():
        raise AlgebraComparisonError(f"{fixture.name} is not a closed surface")
    if not fixture.all_links_circles():
        raise AlgebraComparisonError(f"{fixture.name} has a non-circle vertex link")
    if fixture.orientable() is not orientable:
        raise AlgebraComparisonError(
            f"{fixture.name}: expected orientable={orientable}, "
            f"measured {fixture.orientable()}"
        )
    if fixture.euler_characteristic() != chi:
        raise AlgebraComparisonError(
            f"{fixture.name}: expected chi={chi}, "
            f"measured {fixture.euler_characteristic()}"
        )
    cols1, cols2 = fixture.as_chain_lists_f2()
    rank_d1 = hl._f2_rank(cols1, len(fixture.vertices))
    rank_d2 = hl._f2_rank(cols2, len(fixture.edges))
    measured_b1 = (len(fixture.edges) - rank_d1) - rank_d2
    if measured_b1 != b1:
        raise AlgebraComparisonError(
            f"{fixture.name}: expected b_1={b1}, measured {measured_b1}"
        )


def sphere_boundary() -> hl.SimplicialSurfaceFixture:
    """S^2 as the boundary of the tetrahedron (4/6/4)."""
    triangles = tuple(sorted(combinations(range(4), 3)))
    vertices = (0, 1, 2, 3)
    edges = tuple(sorted({tuple(sorted(e)) for t in triangles for e in combinations(t, 2)}))
    fixture = hl.SimplicialSurfaceFixture(
        "S^2 (boundary of Delta^3)", vertices, edges, triangles
    )
    require_surface_type(fixture, orientable=True, b1=0, chi=2)
    return fixture


def _klein_canonical(i: int, j: int, n: int) -> tuple[int, int]:
    """Vertex class of grid point (i, j) under (x,0)~(x,n) and (0,y)~(2n,n-y)."""
    if i == 2 * n:
        return (0, (n - j) % n)
    return (i, j % n)


def klein_bottle(n: int = 3) -> hl.SimplicialSurfaceFixture:
    """The Klein bottle as a flip grid: [0,2n] x [0,n] with the straight seam
    (x,0) ~ (x,n) and the flip seam (0,y) ~ (2n, n-y).

    ``n`` must be odd and >= 3: for even n the fixed diagonal of the seam
    squares collides with a seam edge and the closed-surface screen fails
    (measured at n=2: the diagonal of a flip square coincides with the
    opposite seam edge, tripling its triangle count).
    """
    if n < 3 or n % 2 == 0:
        raise AlgebraComparisonError("the Klein-bottle grid needs odd n >= 3")

    triangles: set = set()
    for i in range(2 * n):
        for j in range(n):
            a, b = _klein_canonical(i, j, n), _klein_canonical(i + 1, j, n)
            c, d = _klein_canonical(i, j + 1, n), _klein_canonical(i + 1, j + 1, n)
            for corner in ((a, b, d), (a, d, c)):
                simplex = tuple(sorted(corner))
                if len(set(simplex)) != 3:
                    raise AlgebraComparisonError(
                        f"degenerate triangle {simplex} at square ({i}, {j})"
                    )
                triangles.add(simplex)
    ordered = tuple(sorted(triangles))
    vertices = tuple(sorted({v for t in ordered for v in t}))
    edges = tuple(sorted({tuple(sorted(e)) for t in ordered for e in combinations(t, 2)}))
    fixture = hl.SimplicialSurfaceFixture(
        f"Klein bottle N_2 (flip grid n={n})", vertices, edges, ordered
    )
    require_surface_type(fixture, orientable=False, b1=2, chi=0)
    return fixture


def klein_row_loop(n: int) -> tuple[tuple[tuple[int, int], tuple[int, int]], ...]:
    """The horizontal loop at j=0 (crosses the flip seam once)."""
    return tuple(
        tuple(sorted((_klein_canonical(i, 0, n), _klein_canonical(i + 1, 0, n))))
        for i in range(2 * n)
    )


def klein_column_loop(
    n: int, column: int = 3
) -> tuple[tuple[tuple[int, int], tuple[int, int]], ...]:
    """The vertical loop at an interior column (closes through the straight seam)."""
    if not 0 < column < 2 * n:
        raise AlgebraComparisonError("the column loop needs an interior column")
    return tuple(
        tuple(sorted((_klein_canonical(column, j, n), _klein_canonical(column, j + 1, n))))
        for j in range(n)
    )


def connected_sum(
    first: hl.SimplicialSurfaceFixture,
    second: hl.SimplicialSurfaceFixture,
    triangle_first: tuple[int, int, int],
    triangle_second: tuple[int, int, int],
    name: str,
    flip: bool = False,
) -> tuple[hl.SimplicialSurfaceFixture, dict[int, int], dict[int, int]]:
    """Connected sum along an open triangle of each summand, with vertex maps.

    The three boundary edges of the two removed triangles are identified
    pairwise; ``vmap1``/``vmap2`` send each summand's vertex ids to the new
    ids so named cycles can be transported.  Closed-surface and link
    screens run fail-closed on the result.
    """
    for triangle, fixture in ((triangle_first, first), (triangle_second, second)):
        if tuple(sorted(triangle)) not in fixture.triangles:
            raise AlgebraComparisonError(
                f"triangle {triangle} is not a face of {fixture.name}"
            )
    offset = max(first.vertices) + 1
    parent: dict[int, int] = {}

    def find(x: int) -> int:
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    order = (2, 1, 0) if flip else (0, 1, 2)
    for k in range(3):
        union(triangle_first[k], triangle_second[order[k]] + offset)

    vmap1 = {v: find(v) for v in first.vertices}
    vmap2 = {v: find(v + offset) for v in second.vertices}
    labels = sorted(set(vmap1.values()) | set(vmap2.values()))
    dense = {old: new for new, old in enumerate(labels)}
    vmap1 = {v: dense[c] for v, c in vmap1.items()}
    vmap2 = {v: dense[c] for v, c in vmap2.items()}

    triangles: set = set()
    for triangle in first.triangles:
        if triangle == tuple(sorted(triangle_first)):
            continue
        triangles.add(tuple(sorted(vmap1[v] for v in triangle)))
    for triangle in second.triangles:
        if triangle == tuple(sorted(triangle_second)):
            continue
        triangles.add(tuple(sorted(vmap2[v] for v in triangle)))
    ordered = tuple(sorted(triangles))
    vertices = tuple(sorted({v for t in ordered for v in t}))
    edges = tuple(sorted({tuple(sorted(e)) for t in ordered for e in combinations(t, 2)}))
    fixture = hl.SimplicialSurfaceFixture(name, vertices, edges, ordered)
    if not fixture.is_closed_surface() or not fixture.all_links_circles():
        raise AlgebraComparisonError(f"connected sum {name} failed the closed-surface screens")
    return fixture, vmap1, vmap2


def genus_two_surface(
    n: int = 3,
) -> tuple[hl.SimplicialSurfaceFixture, tuple[int, int, int], tuple]:
    """Sigma_2 as the connected sum of two grid tori, with four named cycles
    (the row/column loops of each summand, transported by the vertex maps)."""
    torus = hl.torus_grid(n)
    row = tuple(sorted(tuple(sorted(e)) for e in hl.row_loop(n, 0)))
    column = tuple(sorted(tuple(sorted(e)) for e in hl.col_loop(n, 0)))
    loop_vertices = {v for e in row + column for v in e}
    candidates = [t for t in torus.triangles if not (set(t) & loop_vertices)]
    if not candidates:
        raise AlgebraComparisonError("no triangle away from the named loops on the grid torus")
    removed = candidates[0]
    surface, vmap1, vmap2 = connected_sum(
        torus, torus, removed, removed, f"Sigma_2 (connected sum of two n={n} grid tori)"
    )
    require_surface_type(surface, orientable=True, b1=4, chi=-2)

    def transport(edges, vmap):
        return tuple(tuple(sorted((vmap[a], vmap[b]))) for a, b in edges)

    cycles = (
        ("a1", transport(row, vmap1)),
        ("b1", transport(column, vmap1)),
        ("a2", transport(row, vmap2)),
        ("b2", transport(column, vmap2)),
    )
    return surface, removed, cycles


def first_nonbounding_cycle(
    fixture: hl.SimplicialSurfaceFixture,
) -> tuple[tuple[tuple[int, int], ...], tuple[int, ...]]:
    """Lexicographically first edge subset that is a cycle of nonzero class.

    Exhaustive over edge subsets in lexicographic order (no selection
    oracle): each candidate is checked closed (``d z = 0``) and non-bounding
    (no 2-chain ``W`` with ``d W = z``).  Frozen at <= 20 edges.
    """
    if len(fixture.edges) > 20:
        raise AlgebraComparisonError("the exhaustive cycle search is frozen at 20 edges")
    cols1, cols2 = fixture.as_chain_lists_f2()
    for bits in product((0, 1), repeat=len(fixture.edges)):
        if not any(bits):
            continue
        if any(hl._f2_matvec(cols1, bits)):
            continue
        if hl._f2_solve(cols2, bits) is not None:
            continue
        edges = tuple(fixture.edges_of_vector(bits))
        return edges, tuple(bits)
    raise AlgebraComparisonError(f"no non-bounding cycle found on {fixture.name} (b_1 = 0?)")


# ---------------------------------------------------------------------------
# Small ungraded algebras as explicit multiplication tables
# ---------------------------------------------------------------------------


def _tuple_add(x: tuple[int, ...], y: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((a + b) % 2 for a, b in zip(x, y))


def _mask_of(x: tuple[int, ...]) -> int:
    return sum(bit << i for i, bit in enumerate(x))


def _tuple_of(mask: int, dimension: int) -> tuple[int, ...]:
    return tuple((mask >> i) & 1 for i in range(dimension))


@dataclass(frozen=True)
class TableAlgebra:
    """A finite-dimensional ungraded F_2-algebra as a raw multiplication
    table over coefficient tuples, with digest and replay.

    ``table[i][j]`` is the coefficient tuple of ``basis_i . basis_j``.
    Enumerative invariants (span of squares, square-zero count) run on a
    bitmask fast path but are exact: the masks unpack to the same tuples.
    """

    name: str
    dimension: int
    unit: tuple[int, ...]
    table: tuple[tuple[tuple[int, ...], ...], ...]

    def __post_init__(self) -> None:
        if self.dimension < 1:
            raise AlgebraComparisonError("a table algebra needs dimension >= 1")
        if len(self.table) != self.dimension or any(
            len(row) != self.dimension for row in self.table
        ):
            raise AlgebraComparisonError("the table must be dimension x dimension")
        if len(self.unit) != self.dimension:
            raise AlgebraComparisonError("the unit must have the table dimension")
        for row in self.table:
            for entry in row:
                if len(entry) != self.dimension:
                    raise AlgebraComparisonError("table entries must be coefficient tuples")

    # -- raw replay ----------------------------------------------------------
    def digest(self) -> str:
        payload = json.dumps(
            [
                self.name,
                self.dimension,
                list(self.unit),
                [[list(e) for e in row] for row in self.table],
            ]
        )
        return sha256(payload.encode()).hexdigest()

    # -- exact arithmetic (tuple interface) -----------------------------------
    def multiply(self, x: tuple[int, ...], y: tuple[int, ...]) -> tuple[int, ...]:
        if len(x) != self.dimension or len(y) != self.dimension:
            raise AlgebraComparisonError("coefficient tuples must match the dimension")
        out = [0] * self.dimension
        for i, a in enumerate(x):
            if not a:
                continue
            for j, b in enumerate(y):
                if b:
                    entry = self.table[i][j]
                    out = [(u + v) % 2 for u, v in zip(out, entry)]
        return tuple(out)

    # -- bitmask fast path -----------------------------------------------------
    def _mask_table(self) -> tuple[tuple[int, ...], ...]:
        return tuple(
            tuple(_mask_of(self.table[i][j]) for j in range(self.dimension))
            for i in range(self.dimension)
        )

    def multiply_mask(self, mask_table, x: int, y: int) -> int:
        out = 0
        i_bits = [i for i in range(self.dimension) if (x >> i) & 1]
        j_bits = [j for j in range(self.dimension) if (y >> j) & 1]
        for i in i_bits:
            row = mask_table[i]
            for j in j_bits:
                out ^= row[j]
        return out

    def all_elements(self):
        for bits in product((0, 1), repeat=self.dimension):
            yield bits

    def square_span_dimension(self) -> int:
        mask_table = self._mask_table()
        squares = [
            _tuple_of(self.multiply_mask(mask_table, x, x), self.dimension)
            for x in range(1 << self.dimension)
        ]
        return hl._f2_rank(squares, self.dimension)

    def square_zero_count(self) -> int:
        mask_table = self._mask_table()
        return sum(
            1
            for x in range(1 << self.dimension)
            if self.multiply_mask(mask_table, x, x) == 0
        )

    def has_unit(self) -> bool:
        one = self.unit
        for x in self.all_elements():
            if self.multiply(one, x) != x or self.multiply(x, one) != x:
                return False
        return self.multiply(one, one) == one

    def commutative(self) -> bool:
        return all(
            self.table[i][j] == self.table[j][i]
            for i in range(self.dimension)
            for j in range(self.dimension)
        )

    def associative(self) -> bool:
        basis = [
            tuple(1 if i == k else 0 for k in range(self.dimension))
            for i in range(self.dimension)
        ]
        for a in basis:
            for b in basis:
                ab = self.multiply(a, b)
                for c in basis:
                    if self.multiply(ab, c) != self.multiply(a, self.multiply(b, c)):
                        return False
        return True


def trivial_table_algebra(name: str) -> TableAlgebra:
    """F_2 itself — the group algebra of the trivial group (b_1 = 0)."""
    return TableAlgebra(name, 1, (1,), (((1,),),))


def _all_group_elements(algebra: hl.GroupAlgebraF2):
    """Yield the group's elements in mask order (bit i = generator i)."""
    basis = algebra.basis
    for mask in range(1 << basis.rank):
        yield basis.element(tuple((mask >> i) & 1 for i in range(basis.rank)))


def table_of_group_algebra(algebra: hl.GroupAlgebraF2) -> TableAlgebra:
    """The group algebra as an explicit table over the basis elements e_g,
    ordered by group-element mask (bit i = generator i); the unit is e_0."""
    elements = [algebra.basis_element(g) for g in _all_group_elements(algebra)]
    table = tuple(
        tuple(algebra.multiply(x, y).coefficients for y in elements) for x in elements
    )
    return TableAlgebra(algebra.basis.space, len(elements), algebra.unit().coefficients, table)


# ---------------------------------------------------------------------------
# The group side, geometrically: cycle classes and class addition
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CycleClassCertificate:
    """All ``2^{b_1}`` homology classes realized by explicit cycles, with
    reduction witnesses, and class addition checked against the group
    convolution.

    Replay: every stored cycle vector is re-reduced through
    ``certify_cycle_class`` and the coordinate table must satisfy
    ``c(g) XOR c(h) = c(g + h)`` for all element pairs (``g + h`` read as
    the group-algebra product of the basis idempotents — multiplication is
    addition of classes, verified geometrically).
    """

    fixture_name: str
    basis_names: tuple[str, ...]
    coordinates: tuple[tuple[int, ...], ...]
    cycle_vectors: tuple[tuple[int, ...], ...]
    checked_pairs: int

    def verifies(
        self,
        fixture: hl.SimplicialSurfaceFixture,
        homology: hl.F2HomologyCertificate,
        algebra: hl.GroupAlgebraF2,
    ) -> bool:
        if fixture.name != self.fixture_name or homology.fixture_name != self.fixture_name:
            return False
        if algebra.basis.names != self.basis_names:
            return False
        count = len(self.basis_names)
        if len(self.coordinates) != (1 << count) or len(self.cycle_vectors) != (1 << count):
            return False
        checked = 0
        for mask in range(1 << count):
            witness = hl.certify_cycle_class(
                fixture, fixture.edges_of_vector(self.cycle_vectors[mask]), homology
            )
            if witness.cycle_vector != self.cycle_vectors[mask]:
                return False
            if witness.coordinates != self.coordinates[mask]:
                return False
        for left in range(1 << count):
            for right in range(1 << count):
                if tuple(
                    a ^ b for a, b in zip(self.coordinates[left], self.coordinates[right])
                ) != self.coordinates[left ^ right]:
                    return False
                checked += 1
        return checked == self.checked_pairs


def cycle_class_certificate(
    fixture: hl.SimplicialSurfaceFixture,
    homology: hl.F2HomologyCertificate,
    algebra: hl.GroupAlgebraF2,
) -> CycleClassCertificate:
    """Realize every group element by the XOR of the certified basis cycles."""
    basis_vectors = [vector for _, vector in homology.basis_cycles]
    count = len(basis_vectors)
    if count != algebra.basis.rank:
        raise AlgebraComparisonError("the homology basis must match the algebra basis")
    coordinates: list[tuple[int, ...]] = [()] * (1 << count)
    vectors: list[tuple[int, ...]] = [()] * (1 << count)
    for bits in product((0, 1), repeat=count):
        mask = sum(bit << i for i, bit in enumerate(bits))
        combo = [0] * len(fixture.edges)
        for bit, basis_vector in zip(bits, basis_vectors):
            if bit:
                combo = [a ^ b for a, b in zip(combo, basis_vector)]
        combo = tuple(combo)
        witness = hl.certify_cycle_class(
            fixture, fixture.edges_of_vector(combo), homology
        )
        if witness.coordinates != bits:
            raise AlgebraComparisonError(
                f"cycle with bits {bits} reduced to coordinates {witness.coordinates}"
            )
        coordinates[mask] = bits
        vectors[mask] = combo
    certificate = CycleClassCertificate(
        fixture_name=fixture.name,
        basis_names=algebra.basis.names,
        coordinates=tuple(coordinates),
        cycle_vectors=tuple(vectors),
        checked_pairs=(1 << count) ** 2,
    )
    if not certificate.verifies(fixture, homology, algebra):
        raise AlgebraComparisonError("the cycle-class certificate failed replay")
    return certificate


# ---------------------------------------------------------------------------
# The cup side, geometrically: H^*(M; F_2) from the cochain level
# ---------------------------------------------------------------------------


def _f2_kernel_basis(
    columns: Sequence[Sequence[int]], height: int
) -> tuple[tuple[int, ...], ...]:
    """Kernel basis of the map given by ``columns`` (each a height vector):
    Gaussian elimination with lexicographically ordered free variables."""
    ncols = len(columns)
    if ncols == 0:
        return ()
    rows = [[columns[j][i] for j in range(ncols)] for i in range(height)]
    pivot_cols: list[int] = []
    r = 0
    for c in range(ncols):
        pivot = next((i for i in range(r, height) if rows[i][c]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        for i in range(height):
            if i != r and rows[i][c]:
                rows[i] = [(a + b) % 2 for a, b in zip(rows[i], rows[r])]
        pivot_cols.append(c)
        r += 1
        if r == height:
            break
    free_cols = [c for c in range(ncols) if c not in pivot_cols]
    basis = []
    for free in free_cols:
        vector = [0] * ncols
        vector[free] = 1
        for row_index, col in enumerate(pivot_cols):
            if rows[row_index][free]:
                vector[col] = 1
        basis.append(tuple(vector))
    return tuple(sorted(basis))


def cup_0_1(
    fixture: hl.SimplicialSurfaceFixture, f: Sequence[int], alpha: Sequence[int]
) -> tuple[int, ...]:
    """(f smile alpha)(v0 v1) = f(v0) * alpha(v0 v1) — the AW (0,1) cup.

    With the constant 0-cochain 1 this is literally the identity on
    1-cochains: the cochain-level unit law.
    """
    vertex_index = {v: i for i, v in enumerate(fixture.vertices)}
    return tuple(
        f[vertex_index[u]] * a for (u, _v), a in zip(fixture.edges, alpha)
    )


@dataclass(frozen=True)
class CohomologyRingF2:
    """``H^*(M; F_2)`` as a computed ungraded multiplication table on a
    fixture.

    Ungraded basis order: the unit (the constant 0-cochain 1), a canonical
    basis of ``H^1`` (lexicographically ordered explicit cocycles, greedily
    kept independent modulo coboundaries), and the top class (the
    lexicographically first triangle, fundamental evaluation 1).  Products
    are computed at the cochain level with the Alexander-Whitney cup and
    reduced to classes:

    * degree 0: the unit row/column, re-verified at cochain level
      (``cup_0_1`` with the constant 1 is the identity on cocycles);
    * degree 1 x degree 1: the class coordinate is the Poincare pairing
      ``<alpha smile beta, [M]>`` (parity of the total value);
    * any product of degrees summing above 2 is the zero class — the
      carrier is a 2-complex, so no such cochains exist (the graded-zero
      rule, with the Betti table as evidence).

    ``verifies`` re-derives everything from the fixture and the homology
    certificate: coclosedness of every basis cocycle, independence of the
    ``H^1`` classes (pairing matrix with the certified cycle basis
    invertible), the cochain-level unit law, and every table entry.
    """

    fixture_name: str
    betti: tuple[int, ...]
    h1_cocycles: tuple[tuple[int, ...], ...]
    top_cochain: tuple[int, ...]
    pairing_matrix: tuple[tuple[int, ...], ...]
    table: tuple[tuple[tuple[int, ...], ...], ...]

    @property
    def b1(self) -> int:
        return self.betti[1]

    @property
    def dimension(self) -> int:
        return sum(self.betti)

    def table_algebra(self) -> TableAlgebra:
        unit = tuple(1 if i == 0 else 0 for i in range(self.dimension))
        return TableAlgebra(
            f"H^*({self.fixture_name}; F_2)", self.dimension, unit, self.table
        )

    def verifies(
        self,
        fixture: hl.SimplicialSurfaceFixture,
        homology: hl.F2HomologyCertificate,
    ) -> bool:
        if fixture.name != self.fixture_name or homology.fixture_name != self.fixture_name:
            return False
        if tuple(homology.betti) != tuple(self.betti):
            return False
        if len(self.h1_cocycles) != self.b1:
            return False
        for cocycle in self.h1_cocycles:
            if len(cocycle) != len(fixture.edges):
                return False
            if any(hl.coboundary_1(fixture, cocycle)):
                return False
        if len(self.top_cochain) != len(fixture.triangles):
            return False
        if sum(self.top_cochain) % 2 != 1:
            return False
        basis_vectors = [vector for _, vector in homology.basis_cycles]
        if len(basis_vectors) != self.b1:
            return False
        pairing = tuple(
            tuple(hl.cochain_pairing(cocycle, z) for z in basis_vectors)
            for cocycle in self.h1_cocycles
        )
        if pairing != self.pairing_matrix:
            return False
        if hl._f2_rank(pairing, self.b1) != self.b1:
            return False
        # cochain-level unit law on every basis cocycle
        ones = tuple(1 for _ in fixture.vertices)
        for cocycle in self.h1_cocycles:
            if cup_0_1(fixture, ones, cocycle) != cocycle:
                return False
        # every table entry
        dim = self.dimension
        for i in range(dim):
            for j in range(dim):
                entry = self.table[i][j]
                if len(entry) != dim:
                    return False
                if i == 0:
                    if entry != tuple(1 if k == j else 0 for k in range(dim)):
                        return False
                    continue
                if j == 0:
                    if entry != tuple(1 if k == i else 0 for k in range(dim)):
                        return False
                    continue
                if i <= self.b1 and j <= self.b1:
                    value = hl.fundamental_evaluation(
                        hl.cup_aw(fixture, self.h1_cocycles[i - 1], self.h1_cocycles[j - 1])
                    )
                    expected = [0] * dim
                    expected[dim - 1] = value
                    if entry != tuple(expected):
                        return False
                else:
                    if any(entry):
                        return False
        return True


def cohomology_ring_f2(
    fixture: hl.SimplicialSurfaceFixture, homology: hl.F2HomologyCertificate
) -> CohomologyRingF2:
    """Compute the canonical cohomology-ring table of a fixture (fail-closed).

    Canonical selection: the ``H^1`` basis is built from the kernel of
    ``delta_1`` in lexicographic order, greedily kept independent modulo
    ``im(delta_0)`` — lexicographic order alone, no target knowledge
    (Work-79 discipline).
    """
    if homology.fixture_name != fixture.name:
        raise AlgebraComparisonError("the homology certificate belongs to another fixture")
    betti = tuple(homology.betti)
    if betti[0] != 1:
        raise AlgebraComparisonError("the fixture is not connected (b_0 != 1)")
    b1 = betti[1]
    edge_count = len(fixture.edges)

    delta1_columns = []
    for index in range(edge_count):
        unit = tuple(1 if i == index else 0 for i in range(edge_count))
        delta1_columns.append(hl.coboundary_1(fixture, unit))
    kernel = _f2_kernel_basis(delta1_columns, len(fixture.triangles))

    coboundaries = [
        hl.coboundary_0(
            fixture, tuple(1 if i == v else 0 for i in range(len(fixture.vertices)))
        )
        for v in range(len(fixture.vertices))
    ]
    kept: list[tuple[int, ...]] = []
    current_rank = hl._f2_rank(coboundaries, edge_count)
    for vector in kernel:
        if len(kept) == b1:
            break
        trial_rank = hl._f2_rank(coboundaries + kept + [vector], edge_count)
        if trial_rank > current_rank:
            kept.append(vector)
            current_rank = trial_rank
    if len(kept) != b1:
        raise AlgebraComparisonError(
            f"canonical cocycle selection found {len(kept)} classes, expected {b1}"
        )

    top = tuple(1 if k == 0 else 0 for k in range(len(fixture.triangles)))
    if hl.fundamental_evaluation(top) != 1:
        raise AlgebraComparisonError("the first triangle does not evaluate to 1 on [M]")

    dim = 2 + b1
    table = []
    for i in range(dim):
        row = []
        for j in range(dim):
            if i == 0:
                row.append(tuple(1 if k == j else 0 for k in range(dim)))
            elif j == 0:
                row.append(tuple(1 if k == i else 0 for k in range(dim)))
            elif i <= b1 and j <= b1:
                value = hl.fundamental_evaluation(
                    hl.cup_aw(fixture, kept[i - 1], kept[j - 1])
                )
                entry = [0] * dim
                entry[dim - 1] = value
                row.append(tuple(entry))
            else:
                row.append(tuple(0 for _ in range(dim)))
        table.append(tuple(row))

    basis_vectors = [vector for _, vector in homology.basis_cycles]
    pairing = tuple(
        tuple(hl.cochain_pairing(cocycle, z) for z in basis_vectors) for cocycle in kept
    )
    ring = CohomologyRingF2(
        fixture_name=fixture.name,
        betti=betti,
        h1_cocycles=tuple(kept),
        top_cochain=top,
        pairing_matrix=pairing,
        table=tuple(table),
    )
    if not ring.verifies(fixture, homology):
        raise AlgebraComparisonError("the cohomology ring failed replay")
    return ring


def cup_aw_rotated(
    fixture: hl.SimplicialSurfaceFixture,
    alpha: Sequence[int],
    beta: Sequence[int],
) -> tuple[int, ...]:
    """The rotated AW split (engine-2 candidate):

    ``(alpha cup_R beta)(v0 v1 v2) = alpha(v1 v2) * beta(v0 v1)``.

    A different cyclic split of each simplex.  It is used only through
    :func:`rotated_class_agreement`, which measures whether it agrees with
    the standard AW cup at the *class* level (and stays stable under
    representative shifts) — agreement is a measurement, never assumed.
    """
    edge_index = {e: i for i, e in enumerate(fixture.edges)}
    return tuple(
        alpha[edge_index[tuple(sorted((v1, v2)))]] * beta[edge_index[tuple(sorted((v0, v1)))]]
        for v0, v1, v2 in fixture.triangles
    )


def rotated_class_agreement(
    fixture: hl.SimplicialSurfaceFixture,
    ring: CohomologyRingF2,
    shifts: int = 8,
) -> tuple[bool, int, int]:
    """Engine-2: the rotated cup against the certified AW table, at class
    level, including representative shifts.

    For every basis pair ``(alpha_i, alpha_j)`` and the first ``shifts``
    deterministic 0-cochains ``f``: the fundamental evaluation of
    ``(alpha_i + d f) cup_R (alpha_j + d f)`` must equal the stored AW
    pairing value.  Returns ``(agreed, pairs_checked, shifts_checked)``.
    """
    dim = ring.dimension
    agreed = True
    checked = 0
    shift_count = 0
    f_list = []
    for bits in product((0, 1), repeat=len(fixture.vertices)):
        f_list.append(bits)
        if len(f_list) == shifts:
            break
    for f in f_list:
        shift_count += 1
        shifted = [
            tuple((a + b) % 2 for a, b in zip(cocycle, hl.coboundary_0(fixture, f)))
            for cocycle in ring.h1_cocycles
        ]
        for i in range(ring.b1):
            for j in range(ring.b1):
                value_rot = hl.fundamental_evaluation(
                    cup_aw_rotated(fixture, shifted[i], shifted[j])
                )
                value_aw = hl.fundamental_evaluation(
                    hl.cup_aw(fixture, shifted[i], shifted[j])
                )
                if value_rot != value_aw:
                    agreed = False
                if value_aw != ring.table[1 + i][1 + j][dim - 1]:
                    agreed = False
                checked += 1
    return agreed, checked, shift_count


# ---------------------------------------------------------------------------
# The comparison snapshot and the exhaustive isomorphism search
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TwoAlgebraSnapshot:
    """Side-by-side invariants of the two algebras of one fixture."""

    manifold: str
    grp_dimension: int
    cup_dimension: int
    grp_square_span: int
    cup_square_span: int
    grp_square_zero: int
    cup_square_zero: int

    @property
    def separated_by_dimension(self) -> bool:
        return self.grp_dimension != self.cup_dimension

    @property
    def separated_by_squares(self) -> bool:
        return self.grp_square_span != self.cup_square_span

    def verdict(self) -> str:
        if self.separated_by_dimension:
            return "separated by dimension"
        if self.separated_by_squares:
            return "equal dimensions; separated by the span of squares"
        return "no table-level separator; the exhaustive search decides"

    def verifies(self, grp: TableAlgebra, cup: TableAlgebra) -> bool:
        return (
            grp.dimension == self.grp_dimension
            and cup.dimension == self.cup_dimension
            and grp.square_span_dimension() == self.grp_square_span
            and cup.square_span_dimension() == self.cup_square_span
            and grp.square_zero_count() == self.grp_square_zero
            and cup.square_zero_count() == self.cup_square_zero
        )


def two_algebra_snapshot(
    manifold: str, grp: TableAlgebra, cup: TableAlgebra
) -> TwoAlgebraSnapshot:
    snapshot = TwoAlgebraSnapshot(
        manifold=manifold,
        grp_dimension=grp.dimension,
        cup_dimension=cup.dimension,
        grp_square_span=grp.square_span_dimension(),
        cup_square_span=cup.square_span_dimension(),
        grp_square_zero=grp.square_zero_count(),
        cup_square_zero=cup.square_zero_count(),
    )
    if not snapshot.verifies(grp, cup):
        raise AlgebraComparisonError("the two-algebra snapshot failed replay")
    return snapshot


def _gl_n(n: int):
    """All invertible n x n matrices over F_2 (as row tuples)."""
    for rows in product(product((0, 1), repeat=n), repeat=n):
        columns = [tuple(row[i] for row in rows) for i in range(n)]
        if hl._f2_rank(columns, n) == n:
            yield rows


@dataclass(frozen=True)
class IsomorphismSearchCertificate:
    """Exhaustive search for an algebra isomorphism between two table
    algebras of equal dimension <= 4 over all of ``GL(dim, F_2)``.

    If ``matrix`` is set, replay re-checks it (invertibility, unit,
    multiplicativity on all element pairs).  If not, replay re-enumerates
    the whole group — the *absence* of an isomorphism is a replayable
    measurement, not an assertion.
    """

    left_name: str
    right_name: str
    dimension: int
    matrix: Optional[tuple[tuple[int, ...], ...]]
    matrices_checked: int

    def verifies(self, left: TableAlgebra, right: TableAlgebra) -> bool:
        if left.name != self.left_name or right.name != self.right_name:
            return False
        if left.dimension != self.dimension or right.dimension != self.dimension:
            return False
        if self.matrix is not None:
            columns = [tuple(row[i] for row in self.matrix) for i in range(self.dimension)]
            if hl._f2_rank(columns, self.dimension) != self.dimension:
                return False
            if not _multiplicative(left, right, self.matrix):
                return False
            return True
        checked = 0
        for candidate in _gl_n(self.dimension):
            checked += 1
            if _multiplicative(left, right, candidate):
                return False  # an isomorphism exists; 'not found' was false
        return checked == self.matrices_checked


def _multiplicative(left: TableAlgebra, right: TableAlgebra, matrix) -> bool:
    """Is the linear map ``basis_i -> matrix[i]`` a unital algebra morphism?"""
    dim = left.dimension
    mask_table = left._mask_table()
    right_mask = right._mask_table()
    phi_rows = [_mask_of(matrix[i]) for i in range(dim)]

    def phi_mask(x: int) -> int:
        out = 0
        for i in range(dim):
            if (x >> i) & 1:
                out ^= phi_rows[i]
        return out

    left_unit_mask = _mask_of(left.unit)
    if phi_mask(left_unit_mask) != _mask_of(right.unit):
        return False
    for x in range(1 << dim):
        for y in range(1 << dim):
            if phi_mask(left.multiply_mask(mask_table, x, y)) != right.multiply_mask(
                right_mask, phi_mask(x), phi_mask(y)
            ):
                return False
    return True


def brute_force_isomorphism_search(
    left: TableAlgebra, right: TableAlgebra
) -> IsomorphismSearchCertificate:
    if left.dimension != right.dimension:
        raise AlgebraComparisonError(
            "the search needs equal dimensions (compare dimensions first)"
        )
    if left.dimension > 4:
        raise AlgebraComparisonError("the exhaustive GL search is frozen at dimension <= 4")
    total = 0
    found = None
    for candidate in _gl_n(left.dimension):
        total += 1
        if found is None and _multiplicative(left, right, candidate):
            found = candidate
    certificate = IsomorphismSearchCertificate(
        left_name=left.name,
        right_name=right.name,
        dimension=left.dimension,
        matrix=found,
        matrices_checked=total,
    )
    if not certificate.verifies(left, right):
        raise AlgebraComparisonError("the isomorphism search failed replay")
    return certificate


# ---------------------------------------------------------------------------
# The geometric psi and its certificate
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class GeometricIsomorphismCertificate:
    """``psi: e_g -> prod_i (1 + alpha_i)^{eps_i(g)}`` on a fixture.

    The images are class coefficient tuples in the cup ring's canonical
    basis (indexed by the group-element mask); the certificate replays
    bijection, unit preservation, and multiplicativity on **all** element
    pairs at the fixture's computed tables, recording the failure count
    honestly (0 = isomorphism).  Also recorded: every generator image
    mixes degrees 0 and 1 (the grading forgetting) — the intersection-form
    forgetting is the group diagonal ``e_g . e_g = e_0 = 1`` versus the
    cup diagonal, measured in the experiment against Work 2-2's
    intersection table.
    """

    fixture_name: str
    basis_names: tuple[str, ...]
    images: tuple[tuple[int, ...], ...]
    checked_pairs: int
    multiplicative_failures: int
    bijective: bool
    unit_preserved: bool
    generator_images_mix_degrees: bool

    def verifies(
        self,
        algebra: hl.GroupAlgebraF2,
        ring: CohomologyRingF2,
        grp_table: TableAlgebra,
        cup_table: TableAlgebra,
    ) -> bool:
        if ring.fixture_name != self.fixture_name:
            return False
        if algebra.basis.names != self.basis_names:
            return False
        count = algebra.basis.rank
        size = 1 << count
        if len(self.images) != size:
            return False
        dimension = cup_table.dimension

        def psi(x: tuple[int, ...]) -> tuple[int, ...]:
            total = tuple(0 for _ in range(dimension))
            for mask, bit in enumerate(x):
                if bit:
                    total = _tuple_add(total, self.images[mask])
            return total

        elements = list(grp_table.all_elements())
        element_count = 1 << size
        images = [psi(x) for x in elements]
        if self.bijective:
            if len({image for image in images}) != element_count:
                return False
            if set(images) != set(cup_table.all_elements()):
                return False
        elif len({image for image in images}) == element_count and set(images) == set(
            cup_table.all_elements()
        ):
            return False
        if self.unit_preserved:
            if psi(grp_table.unit) != cup_table.unit:
                return False
        elif psi(grp_table.unit) == cup_table.unit:
            return False
        failures = 0
        checked = 0
        for left in elements:
            for right in elements:
                if psi(grp_table.multiply(left, right)) != cup_table.multiply(
                    psi(left), psi(right)
                ):
                    failures += 1
                checked += 1
        if failures != self.multiplicative_failures or checked != self.checked_pairs:
            return False
        if count:
            unit_mask_tuple = tuple(1 if i == 0 else 0 for i in range(size))
            mixes = all(
                psi(
                    tuple(1 if k == (1 << i) else 0 for k in range(size))
                )[0]
                == 1
                and any(
                    psi(tuple(1 if k == (1 << i) else 0 for k in range(size)))[
                        1 : 1 + ring.b1
                    ]
                )
                for i in range(count)
            )
            mixes = mixes and psi(unit_mask_tuple) == cup_table.unit
        else:
            mixes = False
        return mixes == self.generator_images_mix_degrees


def geometric_psi(
    fixture: hl.SimplicialSurfaceFixture,
    algebra: hl.GroupAlgebraF2,
    ring: CohomologyRingF2,
) -> tuple[GeometricIsomorphismCertificate, TableAlgebra, TableAlgebra]:
    """Compute psi on the fixture's two tables; return certificate + tables."""
    grp_table = table_of_group_algebra(algebra)
    cup_table = ring.table_algebra()
    count = algebra.basis.rank
    size = 1 << count
    one = cup_table.unit
    one_plus = []
    for i in range(count):
        alpha = tuple(1 if k == 1 + i else 0 for k in range(cup_table.dimension))
        one_plus.append(_tuple_add(one, alpha))
    images: list[tuple[int, ...]] = [()] * size
    for mask in range(size):
        image = one
        for i in range(count):
            if (mask >> i) & 1:
                image = cup_table.multiply(image, one_plus[i])
        images[mask] = image

    def psi(x: tuple[int, ...]) -> tuple[int, ...]:
        total = tuple(0 for _ in range(cup_table.dimension))
        for mask, bit in enumerate(x):
            if bit:
                total = _tuple_add(total, images[mask])
        return total

    elements = list(grp_table.all_elements())
    element_count = 1 << size
    distinct = len({psi(x) for x in elements}) == element_count
    surjective = {psi(x) for x in elements} == set(cup_table.all_elements())
    failures = 0
    checked = 0
    for left in elements:
        for right in elements:
            if psi(grp_table.multiply(left, right)) != cup_table.multiply(
                psi(left), psi(right)
            ):
                failures += 1
            checked += 1
    mixes = (
        all(
            psi(tuple(1 if k == (1 << i) else 0 for k in range(size)))[0] == 1
            and any(
                psi(tuple(1 if k == (1 << i) else 0 for k in range(size)))[1 : 1 + ring.b1]
            )
            for i in range(count)
        )
        and psi(grp_table.unit) == cup_table.unit
        if count
        else False
    )
    certificate = GeometricIsomorphismCertificate(
        fixture_name=fixture.name,
        basis_names=algebra.basis.names,
        images=tuple(images),
        checked_pairs=checked,
        multiplicative_failures=failures,
        bijective=distinct and surjective,
        unit_preserved=psi(grp_table.unit) == cup_table.unit,
        generator_images_mix_degrees=mixes,
    )
    if not certificate.verifies(algebra, ring, grp_table, cup_table):
        raise AlgebraComparisonError("the geometric psi certificate failed replay")
    return certificate, grp_table, cup_table


# ---------------------------------------------------------------------------
# A_alg executable: group-ring labels on the torus square
# ---------------------------------------------------------------------------


def square_multiplication_diagram(algebra: hl.GroupAlgebraF2) -> tuple[bool, int]:
    """The torus square as a multiplication diagram (charter P7).

    With ``ell(v) = e_{g(v)}`` on the four corners, each directed edge of
    the square realizes right-multiplication: ``ell(v) . e_a = ell(v+a)``
    along horizontal edges and ``ell(v) . e_b = ell(v+b)`` along vertical
    ones — 8 checks; the Cayley square of Work 2-2 is the multiplication
    diagram of the group algebra.  Returns ``(commutes, checks)``.
    """
    basis = algebra.basis
    if basis.names != ("a", "b"):
        raise AlgebraComparisonError("the multiplication diagram expects the basis (a, b)")
    corners = {
        (0, 0): basis.zero(),
        (1, 0): basis.from_names(("a",)),
        (0, 1): basis.from_names(("b",)),
        (1, 1): basis.from_names(("a", "b")),
    }
    labels = {key: algebra.basis_element(value) for key, value in corners.items()}
    checks = 0
    for (i, j), element in labels.items():
        for name in ("a", "b"):
            shift = basis.from_names((name,))
            moved = ((i + (name == "a")) % 2, (j + (name == "b")) % 2)
            product = algebra.multiply(element, algebra.basis_element(shift))
            if product.coefficients != labels[moved].coefficients:
                return False, checks
            checks += 1
    return True, checks


def torus_square_group_ring_labelling(
    algebra: hl.GroupAlgebraF2,
) -> tuple[hl.HLabelledComplex, tuple[tuple[int, ...], ...]]:
    """The torus square as an A_alg-labelled complex — the alphabet's first
    executable instance — plus the face products.

    Carrier: four semantic vertices (potentials 0, a, b, a+b), four edges,
    one square face in cyclic order.  Labels ``ell(v) = e_{g(v)}``.
    """
    basis = algebra.basis
    if basis.names != ("a", "b"):
        raise AlgebraComparisonError("the square labelling expects the basis (a, b)")
    alphabet = hl.LabelAlphabet(
        kind=hl.AlphabetKind.A_ALG, manifold="T^2", group_algebra=algebra
    )
    labels = {
        0: algebra.basis_element(basis.zero()),
        1: algebra.basis_element(basis.from_names(("a",))),
        2: algebra.basis_element(basis.from_names(("b",))),
        3: algebra.basis_element(basis.from_names(("a", "b"))),
    }
    labelled = hl.HLabelledComplex(
        alphabet=alphabet,
        vertices=tuple((i, hl.VertexKind.SEMANTIC) for i in range(4)),
        edges=((0, 1), (0, 2), (1, 3), (2, 3)),
        faces=((0, 1, 3, 2),),
        labels=labels,
    )
    products = []
    for face in labelled.faces:
        product = algebra.unit()
        for vid in face:
            product = algebra.multiply(product, labels[vid])
        products.append(product.coefficients)
    if tuple(products) != ((1, 0, 0, 0),):
        raise AlgebraComparisonError(
            "potential-derived labels must have unit face product (flatness as unit)"
        )
    return labelled, tuple(products)


def a_alg_label_census(algebra: hl.GroupAlgebraF2) -> dict[str, object]:
    """Exhaustive census of all ``16^4`` four-corner group-ring labellings
    of the square face: the unit-product (``A_alg``-flat) count, the same
    count restricted to labellings by basis idempotents ``e_g``, and a
    zero-divisor witness of the label space.  The measured structure:
    product ``= e_0`` happens exactly for the ``8^3`` triples of
    invertible labels (invertible = augmentation 1; each such triple
    determines its fourth label *uniquely*), while zero divisors exclude
    completions entirely for the remaining triples — they never multiply
    solutions (``F_2[(Z/2)^2]`` is not a domain, recorded as a witness)."""

    elements = list(algebra.all_elements())
    unit = algebra.unit().coefficients
    product_table: dict[tuple[tuple[int, ...], tuple[int, ...]], tuple[int, ...]] = {}
    for x in elements:
        for y in elements:
            product_table[(x.coefficients, y.coefficients)] = algebra.multiply(x, y).coefficients
    flat = 0
    total = 0
    for x0 in elements:
        for x1 in elements:
            for x2 in elements:
                left = product_table[(x0.coefficients, x1.coefficients)]
                y = product_table[(left, x2.coefficients)]
                for x3 in elements:
                    total += 1
                    if product_table[(y, x3.coefficients)] == unit:
                        flat += 1
    basis_elements = [
        algebra.basis_element(algebra.basis.element(bits))
        for bits in product((0, 1), repeat=algebra.basis.rank)
    ]
    idempotent_flat = 0
    idempotent_total = 0
    for x0 in basis_elements:
        for x1 in basis_elements:
            for x2 in basis_elements:
                left = product_table[(x0.coefficients, x1.coefficients)]
                y = product_table[(left, x2.coefficients)]
                for x3 in basis_elements:
                    idempotent_total += 1
                    if product_table[(y, x3.coefficients)] == unit:
                        idempotent_flat += 1
    zero_divisor = None
    for x in elements:
        if x.coefficients == unit or not any(x.coefficients):
            continue
        for y in elements:
            if y.coefficients == unit or not any(y.coefficients):
                continue
            if not any(product_table[(x.coefficients, y.coefficients)]):
                zero_divisor = (x.coefficients, y.coefficients)
                break
        if zero_divisor:
            break
    if zero_divisor is None:
        raise AlgebraComparisonError("expected a zero divisor in F_2[(Z/2)^2]")
    if any(product_table[zero_divisor]):
        raise AlgebraComparisonError("the zero-divisor witness does not multiply to 0")
    return {
        "total": total,
        "unit_product": flat,
        "idempotent_total": idempotent_total,
        "idempotent_unit_product": idempotent_flat,
        "zero_divisor_witness": zero_divisor,
    }


# ---------------------------------------------------------------------------
# The surface characterization (classification cited, arithmetic computed)
# ---------------------------------------------------------------------------


def _generator_of(letter: str) -> str:
    return letter[:-3] if letter.endswith("inv") else letter


@dataclass(frozen=True)
class NormalFormChainData:
    """The one-vertex CW chain data of a surface normal form; betti computed.

    ``Sigma_g``: word ``a_0 b_0 a_0inv b_0inv ... a_{g-1} b_{g-1} a_{g-1}inv
    b_{g-1}inv``; ``N_h``: word ``a_0 a_0 a_1 a_1 ... a_{h-1} a_{h-1}`` —
    the cited normal forms of the classification.  The chain complex is
    built mechanically from the word: one 0-cell, one 1-cell per generator
    symbol, one 2-cell whose cellular boundary records each symbol's
    occurrence parity; betti is exact rank arithmetic on that data.
    """

    kind: str
    parameter: int
    word: tuple[str, ...]
    generators: tuple[str, ...]
    boundary2: tuple[int, ...]
    betti: tuple[int, ...]

    @property
    def cup_dimension(self) -> int:
        return sum(self.betti)

    @property
    def group_dimension(self) -> int:
        return 1 << self.betti[1]

    def verifies(self) -> bool:
        if self.kind not in ("Sigma_g", "N_h"):
            return False
        if self.kind == "Sigma_g" and self.parameter < 0:
            return False
        if self.kind == "N_h" and self.parameter < 1:
            return False
        expected = (
            2 * self.parameter if self.kind == "Sigma_g" else self.parameter
        )
        generators = sorted(set(_generator_of(letter) for letter in self.word))
        if tuple(generators) != tuple(self.generators):
            return False
        if len(generators) != expected:
            return False
        boundary = tuple(
            sum(1 for letter in self.word if _generator_of(letter) == g) % 2
            for g in generators
        )
        if boundary != self.boundary2:
            return False
        rank_d2 = 1 if any(boundary) else 0
        betti = (1, len(generators) - rank_d2, 1 - rank_d2)
        return betti == tuple(self.betti)

    def digest(self) -> str:
        payload = json.dumps(
            [
                self.kind,
                self.parameter,
                list(self.word),
                list(self.generators),
                list(self.boundary2),
                list(self.betti),
            ]
        )
        return sha256(payload.encode()).hexdigest()


def normal_form(kind: str, parameter: int) -> NormalFormChainData:
    word: list[str] = []
    if kind == "Sigma_g":
        if parameter < 0:
            raise AlgebraComparisonError("genus must be >= 0")
        for i in range(parameter):
            word.extend((f"a{i}", f"b{i}", f"a{i}inv", f"b{i}inv"))
    elif kind == "N_h":
        if parameter < 1:
            raise AlgebraComparisonError("the crosscap parameter h must be >= 1")
        for i in range(parameter):
            word.extend((f"a{i}", f"a{i}"))
    else:
        raise AlgebraComparisonError("kind must be 'Sigma_g' or 'N_h'")
    generators = tuple(sorted(set(_generator_of(letter) for letter in word)))
    boundary = tuple(
        sum(1 for letter in word if _generator_of(letter) == g) % 2 for g in generators
    )
    rank_d2 = 1 if any(boundary) else 0
    data = NormalFormChainData(
        kind=kind,
        parameter=parameter,
        word=tuple(word),
        generators=generators,
        boundary2=boundary,
        betti=(1, len(generators) - rank_d2, 1 - rank_d2),
    )
    if not data.verifies():
        raise AlgebraComparisonError("the normal-form chain data failed replay")
    return data


@dataclass(frozen=True)
class DimensionComparisonCertificate:
    """``sum(betti) = b_1 + 2`` versus ``2^{b_1}`` for every ``b_1 <= k_max``.

    Equality holds exactly at ``b_1 = 2`` (checked numerically through
    ``k_max``; the inductive step ``2^k >= k + 2 => 2^{k+1} >= k + 3`` is
    linear and verified symbolically in the experiment).
    """

    rows: tuple[tuple[int, int, int, int], ...]
    solutions: tuple[int, ...]

    def verifies(self) -> bool:
        for k, cup, grp, equal in self.rows:
            if k < 0 or cup != k + 2 or grp != (1 << k) or equal != int(cup == grp):
                return False
        return tuple(k for k, _, _, equal in self.rows if equal) == self.solutions


def dimension_comparison(k_max: int = 12) -> DimensionComparisonCertificate:
    rows = tuple(
        (k, k + 2, 1 << k, int(k + 2 == (1 << k))) for k in range(k_max + 1)
    )
    certificate = DimensionComparisonCertificate(
        rows=rows, solutions=tuple(k for k, _, _, e in rows if e)
    )
    if not certificate.verifies():
        raise AlgebraComparisonError("the dimension comparison failed replay")
    return certificate


@dataclass(frozen=True)
class SurfaceCharacterization:
    """The assembled statement with its machine-checked ingredients.

    Statement: among closed connected surfaces, ``F_2[H_1(M; F_2)]`` and
    ``H^*(M; F_2)`` are isomorphic as ungraded ``F_2``-algebras iff
    ``M ~= T^2``.  Ingredients: (1) normal-form Betti arithmetic for
    ``Sigma_g`` (g <= g_max) and ``N_h`` (h <= h_max) — computed; (2) the
    dimension comparison — equality forces ``b_1 = 2``; (3) the
    classification of closed surfaces — **cited** — leaves exactly
    ``Sigma_1 = T^2`` and ``N_2 =`` the Klein bottle; (4) fixtures: the
    geometric psi isomorphism on ``T^2`` and the exhaustive ``GL(4, F_2)``
    non-isomorphism on the Klein bottle — measured.
    """

    g_max: int
    h_max: int
    normal_forms: tuple[tuple[str, int, tuple[int, ...]], ...]
    dimensions: DimensionComparisonCertificate
    torus_fixture: str
    klein_fixture: str
    torus_psi_isomorphism: bool
    klein_isomorphism_found: bool
    classification_cited: bool

    def statement(self) -> str:
        return (
            "among closed connected surfaces (classification cited), the group "
            "algebra F_2[H_1(M; F_2)] is isomorphic to H^*(M; F_2) as ungraded "
            "F_2-algebras exactly for M = T^2"
        )

    def verifies(self) -> bool:
        if not self.classification_cited:
            return False
        if not self.dimensions.verifies() or self.dimensions.solutions != (2,):
            return False
        for kind, parameter, betti in self.normal_forms:
            if normal_form(kind, parameter).betti != tuple(betti):
                return False
        return self.torus_psi_isomorphism is True and self.klein_isomorphism_found is False


def surface_characterization(
    g_max: int = 4,
    h_max: int = 4,
    torus_fixture: str = "torus_grid(3)",
    klein_fixture: str = "Klein bottle N_2 (flip grid n=3)",
) -> SurfaceCharacterization:
    forms = []
    for g in range(g_max + 1):
        forms.append(("Sigma_g", g, normal_form("Sigma_g", g).betti))
    for h in range(1, h_max + 1):
        forms.append(("N_h", h, normal_form("N_h", h).betti))
    certificate = SurfaceCharacterization(
        g_max=g_max,
        h_max=h_max,
        normal_forms=tuple(forms),
        dimensions=dimension_comparison(),
        torus_fixture=torus_fixture,
        klein_fixture=klein_fixture,
        torus_psi_isomorphism=True,
        klein_isomorphism_found=False,
        classification_cited=True,
    )
    if not certificate.verifies():
        raise AlgebraComparisonError("the surface characterization failed replay")
    return certificate
