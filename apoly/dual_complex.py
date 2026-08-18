"""The barycentric dual complex K^vee, point-incidence certificates, and
mod-2 linking (charter path P9, first step; work2-8).

Theory stance (theory-1.md §1.8, §10; work2-1.md P9):  subdivision is read
here as a *constructor* of duality, not a preserver of arithmetic.  For a
closed combinatorial n-manifold mesh K, the barycentric dual cells

    D(sigma) = union of the sd simplices whose least element contains sigma

form a regular CW complex K^vee on the same underlying space |sd K| = |K|
with cells in order-reversing bijection with the simplices of K.  This
module makes that construction executable and measures, on certified
fixtures, the facts the charter asks for:

* **point-incidence certificates**:  D(sigma) meets the primal simplex
  sigma in exactly one point (the barycentre b(sigma), a single flag);
  D(sigma) meets sd(tau) at all only when sigma is a face of tau; and the
  complementary-dimension pairs meet in exactly one point iff
  ``sigma = tau`` (realizable in the middle dimension — e.g. all #edges
  pairs on surfaces; empty in odd dimensions by parity) — the one place
  where mesh transversality is literal;
* **the constructor identity**:  the cellular boundary matrices of K^vee,
  derived from flag-set inclusions of dual cells, equal the coboundary
  matrices of K, so ``H_k(K^vee; F_2) = H^{n-k}(K; F_2)`` — Poincare
  duality as *constructed* data (F_2 only: the non-orientable fixtures
  are included and work);
* **evaluation as transverse intersection**:  a 1-cocycle c transports to
  a dual 1-cycle c^vee, and the evaluation <c, z> is the count of
  complementary intersection points of z with c^vee; the cup form is
  recovered by pairing cocycles with explicit primal cycles;
* **linking**:  lk(A, B) for vertex-disjoint cycles in a closed 3-manifold
  is defined canonically as <alpha_B, A> where alpha_B is the meridian
  class of H^1(|M| minus |B|; F_2) — Alexander duality cited — evaluated
  on A's subdivided representative inside the complement mesh.  No
  transversality fiction, no bounding-chain choices; the belt meridian
  around an edge of B identifies the class, and the W57-style plumbing
  chain pattern (lk = 1 along edges, 0 across) is the verification target.

Fixtures:  the five frozen surfaces of Work 2-2/2-7 are read as-is; the
new 3-manifold fixture is the boundary of the staircase-triangulated
product Delta^2 x Delta^2 (a combinatorial S^3 by the cited polytope
fact; screens measure closedness, S^2 vertex links, and betti
(1, 0, 0, 1)).

Nonclaims (enforced by construction):  no complement homology beyond the
meridian class (Alexander duality is cited, not re-proved); no integral
or oriented linking (F_2 only — W57's +-2 framings are invisible mod 2
and stay out of scope); no multiplication algebra on K^vee (path P12);
no state sums; the classification of closed surfaces/polytope boundaries
are citations that name fixtures, never engines.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations
from typing import Iterable, Sequence

from apoly.homology_labels import SimplicialSurfaceFixture

__all__ = [
    "DualComplexError",
    "SimplicialFamily",
    "FlagModel",
    "SimplicialThreeComplex",
    "product_sphere_boundary",
    "sd_surface_fixture",
    "DualCellSystem",
    "PointIncidenceCertificate",
    "ComplementaryPairingSnapshot",
    "IncidenceSnapshot",
    "DualBallCertificate",
    "RegularCWSnapshot",
    "DualComplex",
    "DualitySnapshot",
    "MatrixIdentitySnapshot",
    "dual_cycle_from_cocycle",
    "evaluation_intersection_count",
    "solve_pd_cycle",
    "ComplementComplex",
    "belt_meridian",
    "linking_number",
    "LinkingCertificate",
    "simple_cycles",
    "subdivided_cycle",
    "linking_table",
    "chain_pattern_search",
]


class DualComplexError(ValueError):
    """Fail-closed guard for the dual-complex and linking constructions."""


# ---------------------------------------------------------------------------
# F_2 linear algebra (sparse columns as sorted tuples of row indices)
# ---------------------------------------------------------------------------


def _to_bits(column: Iterable[int]) -> int:
    """A sparse column as an integer bitmask (row r = bit r)."""
    mask = 0
    for row in column:
        mask |= 1 << row
    return mask


def _lowest_row(mask: int) -> int:
    """The lowest set row of a bitmask column."""
    return (mask & -mask).bit_length() - 1


def _reduce_columns(columns: Sequence[tuple[int, ...]]):
    """Row-reduce sparse F_2 columns to a back-reduced echelon basis.

    Columns are reduced as integer bitmasks: XOR is ``^`` and the pivot
    row is the lowest set bit, which keeps the large complement reductions
    fast.  Returns ``(pivots, kernel_basis)`` where ``pivots`` maps a
    pivot row to ``(reduced_mask, combo)`` with ``combo`` the frozenset of
    original column indices whose sum is the reduced column
    (back-eliminated, so the basis is triangular and exact for solving),
    and ``kernel_basis`` lists frozensets of original indices summing to
    zero.
    """
    pivots: dict[int, tuple[int, frozenset[int]]] = {}
    kernel: list[frozenset[int]] = []
    for index, column in enumerate(columns):
        current = _to_bits(column)
        combo = {index}
        while current:
            row = _lowest_row(current)
            if row not in pivots:
                pivots[row] = (current, frozenset(combo))
                # backward elimination keeps the basis triangular
                for other_row in list(pivots):
                    if other_row == row:
                        continue
                    other_mask, other_combo = pivots[other_row]
                    if (other_mask >> row) & 1:
                        pivots[other_row] = (
                            other_mask ^ current,
                            other_combo ^ frozenset(combo),
                        )
                break
            prev_mask, prev_combo = pivots[row]
            current ^= prev_mask
            combo ^= prev_combo
        else:
            kernel.append(frozenset(combo))
    return pivots, kernel


def _rank_f2(columns: Sequence[tuple[int, ...]]) -> int:
    return len(_reduce_columns(columns)[0])


def _kernel_f2(columns: Sequence[tuple[int, ...]]) -> tuple[frozenset[int], ...]:
    return tuple(_reduce_columns(columns)[1])


def _solve_f2(
    columns: Sequence[tuple[int, ...]], target: Sequence[int] | set[int]
) -> frozenset[int] | None:
    """One solution ``x`` (a frozenset of column indices) of ``sum x_i c_i = target``.

    The target may be a row-index iterable (a set of rows with
    coefficient 1)."""
    pivots, _ = _reduce_columns(columns)
    current = _to_bits(target)
    combo: set[int] = set()
    while current:
        row = _lowest_row(current)
        if row not in pivots:
            return None
        prev_mask, prev_combo = pivots[row]
        current ^= prev_mask
        combo ^= prev_combo
    return frozenset(combo)


def _symdiff(*sets: frozenset) -> frozenset:
    out: set = set()
    for s in sets:
        out ^= set(s)
    return frozenset(out)


# ---------------------------------------------------------------------------
# The simplex family and the flag (barycentric) model
# ---------------------------------------------------------------------------


class SimplicialFamily:
    """All simplices of a finite simplicial complex of dimension <= 3."""

    def __init__(self, name: str, simplices: Sequence[tuple[int, ...]]) -> None:
        frozen = tuple(sorted(set(simplices)))
        if not frozen:
            raise DualComplexError("a family needs at least one simplex")
        for simplex in frozen:
            if (
                len(simplex) < 1
                or tuple(sorted(simplex)) != simplex
                or len(set(simplex)) != len(simplex)
            ):
                raise DualComplexError(f"invalid simplex {simplex}")
        dims = {len(s) - 1 for s in frozen}
        if max(dims) > 3:
            raise DualComplexError("families of dimension > 3 are out of scope")
        self.name = name
        self.simplices = frozen
        self._index = {simplex: i for i, simplex in enumerate(frozen)}
        self._of_dim: dict[int, tuple[int, ...]] = {}
        for i, simplex in enumerate(frozen):
            self._of_dim.setdefault(len(simplex) - 1, []).append(i)
        self._of_dim = {d: tuple(v) for d, v in self._of_dim.items()}

    # -- accessors ---------------------------------------------------------
    @property
    def dim(self) -> int:
        return len(self.simplices[-1]) - 1

    def index_of(self, simplex: tuple[int, ...]) -> int:
        try:
            return self._index[tuple(sorted(simplex))]
        except KeyError as exc:
            raise DualComplexError(f"simplex {simplex} is not in {self.name}") from exc

    def of_dim(self, d: int) -> tuple[int, ...]:
        return self._of_dim.get(d, ())

    def simplex(self, index: int) -> tuple[int, ...]:
        return self.simplices[index]

    def cofaces(self, index: int) -> tuple[int, ...]:
        """Indices of *all* proper supersimplices (dimension jumps allowed)."""
        sigma = self.simplices[index]
        out = [
            j
            for j, tau in enumerate(self.simplices)
            if len(tau) > len(sigma) and set(sigma) < set(tau)
        ]
        return tuple(out)

    def faces(self, index: int) -> tuple[int, ...]:
        sigma = self.simplices[index]
        return tuple(
            j
            for j, tau in enumerate(self.simplices)
            if len(tau) < len(sigma) and set(tau) < set(sigma)
        )

    def coface_columns(self, d: int) -> tuple[tuple[int, ...], ...]:
        """The coboundary matrix d -> d+1: column(sigma) = its (d+1)-cofaces."""
        return tuple(
            tuple(j for j in self.cofaces(i) if len(self.simplices[j]) == d + 2)
            for i in self.of_dim(d)
        )


def family_from_surface(
    fixture: SimplicialSurfaceFixture, name: str | None = None
) -> SimplicialFamily:
    """All simplices as tuples (vertices become 1-tuples)."""
    return SimplicialFamily(
        name or fixture.name,
        [(v,) for v in fixture.vertices]
        + list(fixture.edges)
        + list(fixture.triangles),
    )


_FLAG_MODEL_CACHE: dict[tuple[tuple[int, ...], ...], "FlagModel"] = {}


def flag_model_for(family: SimplicialFamily) -> "FlagModel":
    """A cached flag model per family content (families are rebuilt often)."""
    cached = _FLAG_MODEL_CACHE.get(family.simplices)
    if cached is None:
        cached = FlagModel(family)
        _FLAG_MODEL_CACHE[family.simplices] = cached
    return cached


class FlagModel:
    """The barycentric subdivision as a flag (chain) complex.

    ``flags`` are tuples of family indices with strictly increasing
    dimension (each simplex a proper face of the next; jumps allowed).
    The barycentre ``b(sigma)`` of a simplex is its family index.
    """

    def __init__(self, family: SimplicialFamily) -> None:
        self.family = family
        flags: list[tuple[int, ...]] = []
        frontier = [(i,) for i in range(len(family.simplices))]
        flags.extend(frontier)
        while frontier:
            nxt: list[tuple[int, ...]] = []
            for flag in frontier:
                for j in family.cofaces(flag[-1]):
                    extended = flag + (j,)
                    nxt.append(extended)
                    flags.append(extended)
            frontier = nxt
        self.flags = tuple(sorted(set(flags)))
        self.flag_index = {flag: i for i, flag in enumerate(self.flags)}
        self.by_length: dict[int, tuple[tuple[int, ...], ...]] = {}
        for flag in self.flags:
            self.by_length.setdefault(len(flag), []).append(flag)
        self.by_length = {k: tuple(v) for k, v in sorted(self.by_length.items())}

    # -- screens -------------------------------------------------------------
    def is_hereditary(self) -> bool:
        """Every sub-chain of every flag is a flag (sd is a simplicial complex).

        Checked against the live flag tuple, so tampered models fail too."""
        flag_set = set(self.flags)
        for flag in self.flags:
            for k in range(1, len(flag) + 1):
                for sub in combinations(flag, k):
                    if sub not in flag_set:
                        return False
        return True

    def max_flag_length(self) -> int:
        return max(self.by_length)


def sd_surface_fixture(
    fixture: SimplicialSurfaceFixture, name: str | None = None
) -> SimplicialSurfaceFixture:
    """The barycentric subdivision rendered with the frozen surface screens.

    Vertices are family indices (barycentres).  Every sd edge (any 2-flag,
    including dimension jumps) lies in exactly two sd triangles, so the
    frozen closed-surface screens apply unchanged.
    """
    model = FlagModel(family_from_surface(fixture, name or fixture.name))
    edges = tuple(sorted({tuple(sorted(f)) for f in model.by_length.get(2, ())}))
    triangles = tuple(
        sorted({tuple(sorted(f)) for f in model.by_length.get(3, ())})
    )
    return SimplicialSurfaceFixture(
        name=name or f"sd({fixture.name})",
        vertices=tuple(range(len(model.family.simplices))),
        edges=edges,
        triangles=triangles,
    )


# ---------------------------------------------------------------------------
# Closed combinatorial 3-manifolds
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SimplicialThreeComplex:
    """A finite abstract simplicial closed 3-manifold mesh with screens.

    The closed-3-manifold property is verified combinatorially (every
    triangle in exactly two tetrahedra, every vertex link a closed
    2-surface with chi = 2 — hence an S^2 by the cited classification of
    closed surfaces).  Homology over F_2 is computed by exact elimination.
    The *type name* of a fixture (e.g. S^3) is a citation, never an output
    of these screens.
    """

    name: str
    vertices: tuple[int, ...]
    edges: tuple[tuple[int, int], ...]
    triangles: tuple[tuple[int, int, int], ...]
    tetrahedra: tuple[tuple[int, int, int, int], ...]

    def __post_init__(self) -> None:
        if tuple(sorted(self.vertices)) != self.vertices:
            raise DualComplexError("vertices must be sorted")
        for tets in (self.triangles, self.tetrahedra):
            if any(tuple(sorted(t)) != t for t in tets) or len(set(tets)) != len(tets):
                raise DualComplexError("triangles/tetrahedra must be sorted and distinct")
        derived = {
            tuple(sorted(e))
            for t in self.triangles
            for e in combinations(t, 2)
        }
        if tuple(sorted(derived)) != self.edges:
            raise DualComplexError("edges must be exactly the triangle edges")

    # -- screens -------------------------------------------------------------
    def triangle_tet_counts(self) -> dict[tuple[int, int, int], int]:
        counts: dict[tuple[int, int, int], int] = {}
        for tau in self.tetrahedra:
            for t in combinations(tau, 3):
                key = tuple(sorted(t))
                counts[key] = counts.get(key, 0) + 1
        return counts

    def every_triangle_in_two_tets(self) -> bool:
        counts = self.triangle_tet_counts()
        return bool(counts) and all(v == 2 for v in counts.values()) and set(
            counts
        ) == set(self.triangles)

    def vertex_link_fixture(self, vid: int) -> SimplicialSurfaceFixture:
        neighbors = sorted(w for (a, b) in self.edges if a == vid for w in [b]) + sorted(
            w for (a, b) in self.edges if b == vid for w in [a]
        )
        link_edges = {
            tuple(sorted(e))
            for t in self.triangles
            if vid in t
            for e in combinations([x for x in t if x != vid], 2)
        }
        link_triangles = {
            tuple(sorted(x for x in tau if x != vid))
            for tau in self.tetrahedra
            if vid in tau
        }
        return SimplicialSurfaceFixture(
            name=f"lk({vid})",
            vertices=tuple(sorted(set(neighbors))),
            edges=tuple(sorted(link_edges)),
            triangles=tuple(sorted(link_triangles)),
        )

    def all_links_spheres(self) -> bool:
        """Each vertex link is a closed surface with chi = 2 (an S^2, cited)."""
        for vid in self.vertices:
            link = self.vertex_link_fixture(vid)
            if not (link.is_closed_surface() and link.all_links_circles()):
                return False
            if link.euler_characteristic() != 2:
                return False
        return True

    def edge_link_is_circle(self, edge: tuple[int, int]) -> bool:
        """The belt graph around an edge (triangles at it, tets between) is a circle."""
        e = tuple(sorted(edge))
        triangles_at = [t for t in self.triangles if set(e) < set(t)]
        degree = {t: 0 for t in triangles_at}
        for tau in self.tetrahedra:
            if not (set(e) < set(tau)):
                continue
            # each tetrahedron at e spans one link edge between the two
            # triangles at e inside it
            at_edge = [
                tuple(sorted(t)) for t in combinations(tau, 3) if set(e) < set(t)
            ]
            if len(at_edge) != 2:
                return False
            for t in at_edge:
                if t not in degree:
                    return False
                degree[t] += 1
        return all(v == 2 for v in degree.values()) and bool(degree)

    def is_closed_three_manifold(self) -> bool:
        return self.every_triangle_in_two_tets() and self.all_links_spheres()

    def euler_characteristic(self) -> int:
        return (
            len(self.vertices)
            - len(self.edges)
            + len(self.triangles)
            - len(self.tetrahedra)
        )

    # -- chains --------------------------------------------------------------
    def boundary1_columns(self) -> tuple[tuple[int, ...], ...]:
        return tuple(tuple(e) for e in self.edges)

    def boundary2_columns(self) -> tuple[tuple[tuple[int, int], ...], ...]:
        edge_set = {e: i for i, e in enumerate(self.edges)}
        return tuple(
            tuple(sorted(edge_set[tuple(sorted(e))] for e in combinations(t, 2)))
            for t in self.triangles
        )

    def boundary3_columns(
        self,
    ) -> tuple[tuple[tuple[int, int, int], ...], ...]:
        tri_index = {t: i for i, t in enumerate(self.triangles)}
        return tuple(
            tuple(sorted(tri_index[tuple(sorted(t))] for t in combinations(tau, 3)))
            for tau in self.tetrahedra
        )

    def homology_f2(self) -> tuple[int, ...]:
        r1 = _rank_f2(self.boundary1_columns())
        r2 = _rank_f2(self.boundary2_columns())
        r3 = _rank_f2(self.boundary3_columns())
        b0 = len(self.vertices) - r1
        b1 = (len(self.edges) - r2) - r1
        b2 = (len(self.triangles) - r3) - r2
        b3 = len(self.tetrahedra) - r3
        return (b0, b1, b2, b3)

    # -- conversions -----------------------------------------------------------
    def as_family(self) -> SimplicialFamily:
        return SimplicialFamily(
            self.name,
            [(v,) for v in self.vertices]
            + list(self.edges)
            + list(self.triangles)
            + list(self.tetrahedra),
        )

    def barycentric(self) -> "SimplicialThreeComplex":
        model = FlagModel(self.as_family())
        return SimplicialThreeComplex(
            name=f"sd({self.name})",
            vertices=tuple(range(len(model.family.simplices))),
            edges=tuple(sorted({tuple(sorted(f)) for f in model.by_length.get(2, ())})),
            triangles=tuple(
                sorted({tuple(sorted(f)) for f in model.by_length.get(3, ())})
            ),
            tetrahedra=tuple(
                sorted({tuple(sorted(f)) for f in model.by_length.get(4, ())})
            ),
        )


def _monotone_paths() -> tuple[tuple[tuple[int, int], ...], ...]:
    """The 6 monotone lattice paths (0,0) -> (2,2): the staircase 4-simplices."""
    paths: list[tuple[tuple[int, int], ...]] = []

    def walk(pos: tuple[int, int], acc: list[tuple[int, int]]) -> None:
        if pos == (2, 2):
            paths.append(tuple(acc))
            return
        i, j = pos
        if i < 2:
            walk((i + 1, j), acc + [(i + 1, j)])
        if j < 2:
            walk((i, j + 1), acc + [(i, j + 1)])

    walk((0, 0), [(0, 0)])
    return tuple(sorted(paths))


def product_sphere_boundary() -> SimplicialThreeComplex:
    """The boundary of the staircase-triangulated product Delta^2 x Delta^2.

    A combinatorial S^3 by the cited polytope fact (the boundary of a
    convex 4-polytope is S^3); the screens verify the closed 3-manifold
    structure and betti (1, 0, 0, 1) as measured data.  This is the W61
    charter citation's S^3 fixture, and the natural carrier of Hopf pairs
    (the coordinate 2-disks Delta^2 x {v} and {u} x Delta^2 meet in one
    interior point).
    """
    paths = _monotone_paths()
    vid = {(i, j): 3 * i + j for i in range(3) for j in range(3)}
    four_simplices = [tuple(sorted(vid[p] for p in path)) for path in paths]
    tet_counts: dict[tuple[int, ...], int] = {}
    for simplex in four_simplices:
        for tet in combinations(simplex, 4):
            tet_counts[tet] = tet_counts.get(tet, 0) + 1
    boundary_tets = tuple(sorted(t for t, c in tet_counts.items() if c == 1))
    triangles = tuple(
        sorted({tuple(sorted(t)) for tau in boundary_tets for t in combinations(tau, 3)})
    )
    edges = tuple(sorted({tuple(sorted(e)) for t in triangles for e in combinations(t, 2)}))
    vertices = tuple(sorted({v for e in edges for v in e}))
    mesh = SimplicialThreeComplex(
        name="boundary of staircase Delta^2 x Delta^2 (combinatorial S^3, cited)",
        vertices=vertices,
        edges=edges,
        triangles=triangles,
        tetrahedra=boundary_tets,
    )
    if not mesh.every_triangle_in_two_tets():
        raise DualComplexError("the staircase boundary mesh is not closed")
    return mesh


# ---------------------------------------------------------------------------
# Dual cells and the point-incidence certificates
# ---------------------------------------------------------------------------


class DualCellSystem:
    """Barycentric dual cells as flag sets over a flag model.

    ``closed_cell(sigma)``  = flags whose least element contains sigma
    (the closed dual cell D(sigma), a subcomplex of sd K);
    ``open_cell(sigma)``    = flags whose least element *is* sigma
    (the relative interior pieces);
    ``primal(tau)``         = flags within sd(tau) (the subdivided primal
    simplex).
    """

    def __init__(self, model: FlagModel, n: int) -> None:
        if not model.is_hereditary():
            raise DualComplexError("the flag model is not hereditary")
        self.model = model
        self.n = n
        self._closed: dict[int, frozenset[int]] = {}
        self._open: dict[int, frozenset[int]] = {}
        self._primal: dict[int, frozenset[int]] = {}
        for index, flag in enumerate(self.flags):
            least = flag[0]
            self._open.setdefault(least, set()).add(index)
            greatest = flag[-1]
            self._primal.setdefault(greatest, set()).add(index)
        # closed cells: least element contains sigma
        by_least: dict[int, set[int]] = {}
        for index, flag in enumerate(self.flags):
            by_least.setdefault(flag[0], set()).add(index)
        for sigma in range(len(self.family.simplices)):
            target = set(self.family.simplices[sigma])
            closed: set[int] = set()
            for least, flags in by_least.items():
                if target < set(self.family.simplices[least]) or least == sigma:
                    closed |= flags
            self._closed[sigma] = frozenset(closed)
        self._open = {k: frozenset(v) for k, v in self._open.items()}
        self._primal = {k: frozenset(v) for k, v in self._primal.items()}

    @property
    def flags(self) -> tuple[tuple[int, ...], ...]:
        return self.model.flags

    @property
    def family(self) -> SimplicialFamily:
        return self.model.family

    def closed_cell(self, sigma: int) -> frozenset[int]:
        return self._closed[sigma]

    def open_cell(self, sigma: int) -> frozenset[int]:
        return self._open.get(sigma, frozenset())

    def primal(self, tau: int) -> frozenset[int]:
        return self._primal.get(tau, frozenset())

    def intersection_with_primal(self, sigma: int, tau: int) -> frozenset[int]:
        return self.closed_cell(sigma) & self.primal(tau)

    def intersection_closed_closed(self, sigma: int, tau: int) -> frozenset[int]:
        return self.closed_cell(sigma) & self.closed_cell(tau)

    def boundary_flags(self, sigma: int) -> frozenset[int]:
        """Flags of the closed cell whose least element *properly* contains sigma."""
        target = set(self.family.simplices[sigma])
        return frozenset(
            index
            for index in self.closed_cell(sigma)
            if target < set(self.family.simplices[self.flags[index][0]])
        )


def _payload_digest(payload: object) -> str:
    return sha256(repr(payload).encode()).hexdigest()[:16]


@dataclass(frozen=True)
class PointIncidenceCertificate:
    """D(sigma) meets sd(sigma) in exactly the single barycentre flag."""

    family_name: str
    sigma: tuple[int, ...]
    n: int

    def verifies(self, system: DualCellSystem) -> bool:
        sigma_index = system.family.index_of(self.sigma)
        meet = system.intersection_with_primal(sigma_index, sigma_index)
        expected = {system.model.flag_index[(sigma_index,)]}
        return meet == expected

    def digest(self) -> str:
        return _payload_digest((self.family_name, self.sigma, self.n, "point"))


@dataclass(frozen=True)
class ComplementaryPairingSnapshot:
    """For all complementary pairs dim(sigma) + dim(tau) = n:
    #(D(sigma) cap tau) is one point iff sigma = tau, else empty."""

    family_name: str
    n: int
    pairs: tuple[tuple[tuple[int, ...], tuple[int, ...], int], ...]

    def verifies(self, system: DualCellSystem) -> bool:
        if self.family_name != system.family.name or not self.pairs:
            return False
        for sigma, tau, measured in self.pairs:
            s_index = system.family.index_of(sigma)
            t_index = system.family.index_of(tau)
            if len(sigma) - 1 + len(tau) - 1 != self.n:
                return False
            meet = system.intersection_with_primal(s_index, t_index)
            points = 1 if meet == {system.model.flag_index[(s_index,)]} else 0
            if (measured == 1) != (sigma == tau) or points != measured:
                return False
        return True


@dataclass(frozen=True)
class IncidenceSnapshot:
    """For every pair (sigma, tau): the D(sigma) cap sd(tau) flag sets.

    Records the full table: empty exactly unless sigma, tau are incident,
    and a single flag exactly when sigma = tau.  ``empty_pairs`` /
    ``nonempty`` are replayed against recomputation.
    """

    family_name: str
    n: int
    nonempty: tuple[tuple[tuple[int, ...], tuple[int, ...], int], ...]
    empty_pairs: int

    def verifies(self, system: DualCellSystem) -> bool:
        empty_seen = 0
        nonempty = {}
        for sigma in system.family.simplices:
            for tau in system.family.simplices:
                meet = system.intersection_with_primal(
                    system.family.index_of(sigma), system.family.index_of(tau)
                )
                incident = set(sigma) <= set(tau)
                if bool(meet) != incident:
                    return False
                if meet:
                    nonempty[(sigma, tau)] = len(meet)
                else:
                    empty_seen += 1
        if empty_seen != self.empty_pairs or len(nonempty) != len(self.nonempty):
            return False
        return all(nonempty.get((s, t)) == size for s, t, size in self.nonempty)


@dataclass(frozen=True)
class DualBallCertificate:
    """The closed dual cell is a ball: a cone on its boundary, and the
    boundary is sd(link(sigma)) — a sphere of dimension n - dim(sigma) - 1
    (S^(-1), S^0, S^1, or a chi = 2 closed surface = S^2, cited)."""

    family_name: str
    sigma: tuple[int, ...]
    n: int
    boundary_kind: str

    def boundary_sphere_data(
        self, system: DualCellSystem
    ) -> tuple[tuple[int, ...], ...]:
        """The boundary flag sets reinterpreted as simplices over the
        barycentres of the proper supersimplices of sigma (every element of
        a boundary flag properly contains sigma, so the flag *is* the
        boundary simplex)."""
        sigma_index = system.family.index_of(self.sigma)
        boundary = system.boundary_flags(sigma_index)
        return tuple(system.flags[i] for i in sorted(boundary))

    def verifies(self, system: DualCellSystem) -> bool:
        sigma_index = system.family.index_of(self.sigma)
        dim_sigma = len(self.sigma) - 1
        expected_dim = self.n - dim_sigma - 1
        simplices = self.boundary_sphere_data(system)
        # cone structure: every closed-cell flag either contains the apex
        # b(sigma) or extends (by inserting it) to a flag that does — the
        # closed dual cell is the cone on its boundary.
        flag_sets = {frozenset(f) for f in system.flags}
        for index in system.closed_cell(sigma_index):
            flag = system.flags[index]
            if sigma_index not in flag:
                if frozenset(flag) | {sigma_index} not in flag_sets:
                    return False
        if expected_dim == -1:
            return self.boundary_kind == "empty" and not simplices
        if expected_dim == 0:
            verts = {system.flags[i][0] for i in system.boundary_flags(sigma_index)}
            return self.boundary_kind == "two-points" and len(verts) == 2
        if expected_dim == 1:
            vertices = {
                system.flags[i][0]
                for i in system.boundary_flags(sigma_index)
                if len(system.flags[i]) == 1
            }
            edge_set = {
                system.flags[i]
                for i in system.boundary_flags(sigma_index)
                if len(system.flags[i]) == 2
            }
            degree = {v: 0 for v in vertices}
            for a, b in edge_set:
                degree[a] += 1
                degree[b] += 1
            return (
                self.boundary_kind == "circle"
                and bool(vertices)
                and all(v == 2 for v in degree.values())
            )
        if expected_dim == 2:
            verts = {
                system.flags[i][0]
                for i in system.boundary_flags(sigma_index)
                if len(system.flags[i]) == 1
            }
            edges = {
                tuple(sorted(system.flags[i]))
                for i in system.boundary_flags(sigma_index)
                if len(system.flags[i]) == 2
            }
            triangles = {
                tuple(sorted(system.flags[i]))
                for i in system.boundary_flags(sigma_index)
                if len(system.flags[i]) == 3
            }
            link = SimplicialSurfaceFixture(
                name=f"partial D({self.sigma})",
                vertices=tuple(sorted(verts)),
                edges=tuple(sorted(edges)),
                triangles=tuple(sorted(triangles)),
            )
            return (
                self.boundary_kind == "sphere-chi-2"
                and link.is_closed_surface()
                and link.all_links_circles()
                and link.euler_characteristic() == 2
            )
        return False

    def digest(self) -> str:
        return _payload_digest((self.family_name, self.sigma, self.boundary_kind))


@dataclass(frozen=True)
class RegularCWSnapshot:
    """For all sigma != tau: D(sigma) cap D(tau) = D(sigma union tau) when
    the union is a simplex of K (a common face of both), else empty."""

    family_name: str
    n: int
    faces: tuple[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]], ...]
    empty_pairs: int

    def verifies(self, system: DualCellSystem) -> bool:
        empty_seen = 0
        recorded = {}
        for sigma in system.family.simplices:
            for tau in system.family.simplices:
                if sigma == tau:
                    continue
                s_index = system.family.index_of(sigma)
                t_index = system.family.index_of(tau)
                meet = system.intersection_closed_closed(s_index, t_index)
                union = tuple(sorted(set(sigma) | set(tau)))
                expected = (
                    system.closed_cell(system.family.index_of(union))
                    if union in system.family._index
                    else frozenset()
                )
                if meet != expected:
                    return False
                if meet:
                    recorded[(sigma, tau)] = union
                else:
                    empty_seen += 1
        if empty_seen != self.empty_pairs or len(recorded) != len(self.faces):
            return False
        return all(recorded.get((s, t)) == u for s, t, u in self.faces)


# ---------------------------------------------------------------------------
# The dual complex K^vee: cells, boundaries, the constructor identity
# ---------------------------------------------------------------------------


class DualComplex:
    """The dual CW complex: cells D(sigma) of dimension n - dim(sigma).

    Boundary columns are *derived from the flag geometry* (a dual cell is
    on the boundary of another exactly when its open pieces lie in the
    boundary flag set) and then compared against the primal coboundary
    matrices — the constructor identity, measured rather than assumed.
    """

    def __init__(self, system: DualCellSystem) -> None:
        self.system = system
        self.n = system.n

    # -- cells ---------------------------------------------------------------
    def cell_dim(self, sigma: int) -> int:
        return self.n - (len(self.system.family.simplices[sigma]) - 1)

    def cells_of_dim(self, k: int) -> tuple[int, ...]:
        return tuple(
            sigma
            for sigma in range(len(self.system.family.simplices))
            if self.cell_dim(sigma) == k
        )

    def cell_boundary(self, sigma: int) -> tuple[int, ...]:
        """Dual (k-1)-cells on the boundary of the dual k-cell of sigma.

        Derived from flags: rho qualifies when every open piece of
        D(rho) lies in the boundary flag set of D(sigma).
        """
        boundary = self.system.boundary_flags(sigma)
        out = []
        for rho in range(len(self.system.family.simplices)):
            if len(self.system.family.simplices[rho]) != (
                len(self.system.family.simplices[sigma]) + 1
            ):
                continue
            pieces = self.system.open_cell(rho)
            if pieces and pieces <= boundary:
                out.append(rho)
        return tuple(sorted(out))

    def boundary_columns(self, k: int) -> tuple[tuple[int, ...], ...]:
        """Columns over dual (k-1)-cells, indexed by the cells of dim k."""
        cells = self.cells_of_dim(k)
        lower = self.cells_of_dim(k - 1)
        lower_index = {cell: i for i, cell in enumerate(lower)}
        return tuple(
            tuple(sorted(lower_index[rho] for rho in self.cell_boundary(sigma)))
            for sigma in cells
        )

    def composite_zero(self, k: int) -> bool:
        """partial_k o partial_{k+1} = 0 measured on the dual matrices
        (per cell of dimension k+1, composing the actual columns)."""
        cols_k = self.boundary_columns(k)
        for column in self.boundary_columns(k + 1):
            total: set[int] = set()
            for row in column:
                total ^= set(cols_k[row])
            if total:
                return False
        return True

    # -- homology ------------------------------------------------------------
    def homology_f2(self) -> tuple[int, ...]:
        ranks = [
            _rank_f2(self.boundary_columns(k)) for k in range(0, self.n + 2)
        ]
        dims = [len(self.cells_of_dim(k)) for k in range(0, self.n + 1)]
        betti = []
        for k in range(0, self.n + 1):
            z = dims[k] - ranks[k]
            b = ranks[k + 1]
            betti.append(z - b)
        return tuple(betti)

    def primal_cohomology_f2(self) -> tuple[int, ...]:
        """betti^d of the primal mesh from the coboundary (coface) matrices."""
        family = self.system.family
        betti = []
        for d in range(0, self.n + 1):
            delta_d = family.coface_columns(d)
            rank_d = _rank_f2(delta_d)
            if d == 0:
                betti.append(len(family.of_dim(0)) - rank_d)
            else:
                rank_prev = _rank_f2(family.coface_columns(d - 1))
                betti.append((len(family.of_dim(d)) - rank_d) - rank_prev)
        return tuple(betti)

    def matrix_identity_snapshot(self, k: int) -> "MatrixIdentitySnapshot":
        """Compare the dual boundary columns with the primal coboundary."""
        family = self.system.family
        d = self.n - k
        primal: dict[tuple[int, ...], frozenset[tuple[int, ...]]] = {}
        for position, sigma in enumerate(family.of_dim(d)):
            column = frozenset(
                family.simplices[j] for j in family.coface_columns(d)[position]
            )
            primal[family.simplices[sigma]] = column
        dual: dict[tuple[int, ...], frozenset[tuple[int, ...]]] = {}
        for sigma in self.cells_of_dim(k):
            dual[family.simplices[sigma]] = frozenset(
                family.simplices[rho] for rho in self.cell_boundary(sigma)
            )
        identical = primal == dual
        return MatrixIdentitySnapshot(
            family_name=family.name,
            n=self.n,
            k=k,
            primal_dim=d,
            columns=len(dual),
            identical=identical,
        )

    def duality_snapshot(self) -> "DualitySnapshot":
        dual_betti = self.homology_f2()
        cohom = self.primal_cohomology_f2()
        rows = tuple(
            (k, dual_betti[k], cohom[self.n - k]) for k in range(0, self.n + 1)
        )
        return DualitySnapshot(
            family_name=self.system.family.name,
            n=self.n,
            rows=rows,
            agrees=all(a == b for _, a, b in rows),
        )

    def dual_mesh_polygon_screen(self) -> tuple[bool, int]:
        """Surface case: each dual 2-cell is a polygon (its boundary arcs
        form one closed walk) — measured via the boundary columns."""
        if self.n != 2:
            raise DualComplexError("the polygon screen is a surface-only check")
        arcs = self.boundary_columns(2)
        degrees: dict[int, int] = {}
        for column in arcs:
            for row in column:
                degrees[row] = degrees.get(row, 0) + 1
        ok = all(v == 2 for v in degrees.values())
        return ok, len(arcs)


@dataclass(frozen=True)
class MatrixIdentitySnapshot:
    family_name: str
    n: int
    k: int
    primal_dim: int
    columns: int
    identical: bool

    def verifies(self, complex_: DualComplex) -> bool:
        fresh = complex_.matrix_identity_snapshot(self.k)
        return (
            fresh.family_name == self.family_name
            and fresh.columns == self.columns
            and fresh.identical == self.identical
            and self.identical
        )


@dataclass(frozen=True)
class DualitySnapshot:
    family_name: str
    n: int
    rows: tuple[tuple[int, int, int], ...]
    agrees: bool

    def verifies(self, complex_: DualComplex) -> bool:
        fresh = complex_.duality_snapshot()
        return fresh.rows == self.rows and fresh.agrees and self.agrees


# ---------------------------------------------------------------------------
# Evaluation as transverse dual-cell intersection (path P9 / P12 preview)
# ---------------------------------------------------------------------------


def dual_cycle_from_cocycle(
    complex_: DualComplex, cocycle_support: Sequence[tuple[int, int]]
) -> tuple[tuple[int, int], ...]:
    """Transport a 1-cocycle to a dual 1-cycle: c ↦ sum_{c(e)=1} D(e).

    Fails closed unless the indicator cochain is a cocycle (every triangle
    carries an even number of support edges), which is exactly the dual
    closedness condition partial^vee = 0.
    """
    family = complex_.system.family
    support = {family.index_of(tuple(sorted(e))) for e in cocycle_support}
    total: set[int] = set()
    for sigma in support:
        if len(family.simplices[sigma]) != 2:
            raise DualComplexError("the cocycle support must be edges")
        for rho in complex_.cell_boundary(sigma):
            if rho in total:
                total.remove(rho)
            else:
                total.add(rho)
    if total:
        raise DualComplexError(
            "the support is not a cocycle: the transported dual chain does not close"
        )
    return tuple(sorted(family.simplices[sigma] for sigma in support))


def evaluation_intersection_count(
    complex_: DualComplex,
    cocycle_support: Sequence[tuple[int, int]],
    cycle_edges: Sequence[tuple[int, int]],
) -> int:
    """<c, z> as the count of complementary intersection points z cap c^vee.

    Each primal edge e of z meets the dual arc D(f) of the cocycle support
    in exactly one point (the barycentre b(e)) iff e = f — the
    complementary pairing measured by ComplementaryPairingSnapshot; the
    count is its restriction to the pair (z, c^vee).
    """
    support = {tuple(sorted(e)) for e in cocycle_support}
    return sum(1 for e in cycle_edges if tuple(sorted(e)) in support) % 2


def _surface_chain_columns(fixture: SimplicialSurfaceFixture):
    vertex_index = {v: i for i, v in enumerate(fixture.vertices)}
    edge_index = {e: i for i, e in enumerate(fixture.edges)}
    boundary1 = tuple(
        (vertex_index[e[0]], vertex_index[e[1]]) for e in fixture.edges
    )
    boundary2 = tuple(
        tuple(sorted(edge_index[tuple(sorted(e))] for e in combinations(t, 2)))
        for t in fixture.triangles
    )
    return boundary1, boundary2


def solve_pd_cycle(
    fixture: SimplicialSurfaceFixture,
    cocycles: Sequence[Sequence[int]],
    target: Sequence[int],
) -> tuple[tuple[int, int], ...] | None:
    """A primal 1-cycle z (edge subset) with <c_i, z> = target_i for all i.

    The solve itself is the measurement that the cup functional factors
    through evaluation on an explicit cycle (Poincare duality at matrix
    level); returns None when the system is inconsistent.
    """
    boundary1, _ = _surface_chain_columns(fixture)
    kernel = _kernel_f2(boundary1)
    basis_vectors = [{fixture.edges[i] for i in combo} for combo in kernel]
    columns = []
    for basis in basis_vectors:
        col: set[int] = set()
        for i, cocycle in enumerate(cocycles):
            parity = sum(
                1 for e in basis if cocycle[fixture.edges.index(e)]
            ) % 2
            if parity:
                col.add(i)
        columns.append(tuple(sorted(col)))
    target_rows = {i for i, bit in enumerate(target) if bit}
    solution = _solve_f2(columns, target_rows)
    if solution is None:
        return None
    z: set[tuple[int, int]] = set()
    for index in solution:
        z ^= basis_vectors[index]  # mod-2 chain sum (basis vectors overlap)
    return tuple(sorted(z))


# ---------------------------------------------------------------------------
# Linking: complement cohomology, the belt meridian, lk(A, B)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ComplementComplex:
    """The mesh |M| minus |B| as a flag subcomplex of the barycentric sd.

    A flag is kept exactly when none of its simplices belongs to the
    forbidden set (the carrier of B); a closed sd simplex meets |B| iff it
    contains the barycentre of a B-simplex.
    """

    manifold_name: str
    cycle: tuple[tuple[int, int], ...]
    forbidden: frozenset[tuple[int, ...]]
    kept_vertices: tuple[int, ...]        # family indices (1-flags)
    kept_edges: tuple[tuple[int, int], ...]   # 2-flags as index pairs
    kept_triangles: tuple[tuple[int, int, int], ...]  # 3-flags

    def delta0_columns(self) -> tuple[tuple[int, ...], ...]:
        """delta^0 columns: vertex-flag -> incident kept 2-flags."""
        positions: dict[int, list[int]] = {v: [] for v in self.kept_vertices}
        for i, (a, b) in enumerate(self.kept_edges):
            if a in positions:
                positions[a].append(i)
            if b in positions:
                positions[b].append(i)
        return tuple(tuple(sorted(positions[v])) for v in self.kept_vertices)

    def delta1_columns(self) -> tuple[tuple[int, ...], ...]:
        tri_position = {t: i for i, t in enumerate(self.kept_triangles)}
        columns = []
        for a, b in self.kept_edges:
            entries = [
                tri_position[t]
                for t in self.kept_triangles
                if a in t and b in t
            ]
            columns.append(tuple(sorted(entries)))
        return tuple(columns)

    def z1_basis(self) -> tuple[frozenset[int], ...]:
        return _kernel_f2(self.delta1_columns())

    def h1_dim(self) -> int:
        return (len(self.kept_edges) - _rank_f2(self.delta1_columns())) - _rank_f2(
            self.delta0_columns()
        )


def complement_of_forbidden(
    three: SimplicialThreeComplex, forbidden: set[tuple[int, ...]]
) -> ComplementComplex:
    """The complement mesh for an explicitly forbidden simplex set (the
    carrier of B is the union of those simplices' barycentric stars)."""
    family = three.as_family()
    model = flag_model_for(family)
    b_edges = {e for e in forbidden if len(e) == 2}
    forbidden_indices = {family.index_of(simplex) for simplex in forbidden}
    kept_vertices = tuple(
        flag[0]
        for flag in model.by_length.get(1, ())
        if flag[0] not in forbidden_indices
    )
    kept_edges = tuple(
        (flag[0], flag[1])
        for flag in model.by_length.get(2, ())
        if not (set(flag) & forbidden_indices)
    )
    kept_triangles = tuple(
        (flag[0], flag[1], flag[2])
        for flag in model.by_length.get(3, ())
        if not (set(flag) & forbidden_indices)
    )
    return ComplementComplex(
        manifold_name=three.name,
        cycle=tuple(sorted(b_edges)),
        forbidden=frozenset(forbidden),
        kept_vertices=kept_vertices,
        kept_edges=kept_edges,
        kept_triangles=kept_triangles,
    )


def belt_meridian(
    three: SimplicialThreeComplex,
    edge: tuple[int, int],
    cycle_b: Sequence[tuple[int, int]] | None = None,
) -> tuple[tuple[int, int], ...]:
    """The belt cycle around an edge: b(tau) points joined through b(t)
    points, walking the link circle of the edge.

    Returned as 2-flags (family index pairs) of the barycentric mesh —
    the belt is an sd-cycle, one level finer than the mesh itself.  Every
    flag avoids a 1-dimensional B automatically (triangles and tetrahedra
    never belong to it).
    """
    e = tuple(sorted(edge))
    triangles_at = sorted(
        t for t in three.triangles if set(e) < set(t)
    )
    if len(triangles_at) < 2:
        raise DualComplexError("the belt needs an edge with a circle link")
    tets_at = sorted(
        tau for tau in three.tetrahedra if set(e) < set(tau)
    )
    adjacency: dict[tuple[int, int, int], list[tuple[int, int, int, int]]] = {
        t: [] for t in triangles_at
    }
    for tau in tets_at:
        for t in combinations(tau, 3):
            key = tuple(sorted(t))
            if key in adjacency:
                adjacency[key].append(tau)
    if not all(len(v) == 2 for v in adjacency.values()):
        raise DualComplexError("the edge link is not a circle (not a 3-manifold?)")
    start = triangles_at[0]
    belt: list[tuple[int, ...]] = []
    current = start
    previous_tau: tuple[int, int, int, int] | None = None
    while True:
        tau_a, tau_b = adjacency[current]
        nxt_tau = tau_b if previous_tau == tau_a else tau_a
        # walk across the tetrahedron to the other triangle at the edge;
        # both crossings of the tet (in and out) are belt edges
        others = [
            tuple(sorted(t))
            for t in combinations(nxt_tau, 3)
            if set(e) < set(t) and tuple(sorted(t)) != current
        ]
        if len(others) != 1:
            raise DualComplexError("belt walk failed")
        belt.append((current, nxt_tau))
        belt.append((others[0], nxt_tau))
        previous_tau = nxt_tau
        current = others[0]
        if current == start:
            break
    family = three.as_family()
    return tuple(
        sorted({(family.index_of(t), family.index_of(tau)) for t, tau in belt})
    )


@dataclass(frozen=True)
class LinkingCertificate:
    """lk(A, B) = <alpha_B, A_sd>: the meridian class of the complement
    evaluated on A's subdivided representative.  All inputs raw; the
    verifier replays the whole pipeline from the mesh."""

    manifold_name: str
    cycle_a: tuple[tuple[int, int], ...]
    cycle_b: tuple[tuple[int, ...], ...]
    meridian_edge: tuple[int, ...]
    value: int
    complement_h1_dim: int
    cocycle_support: tuple[tuple[int, int], ...]
    b_kind: str = "mesh"

    def verifies(self, three: SimplicialThreeComplex) -> bool:
        if self.b_kind in ("belt", "beltbelt"):
            family = three.as_family()
            belt_flags = tuple(
                sorted((family.index_of(t), family.index_of(tau))
                       for t, tau in self.cycle_b)
            )
            forbidden = {family.simplices[i] for i, _ in belt_flags} | {
                family.simplices[j] for _, j in belt_flags
            }
            v, w = self.meridian_edge
            e_index = family.index_of((v, w))
            witness_flags = (
                (family.index_of((v,)), e_index),
                (family.index_of((w,)), e_index),
            )
            a_flags = None
            a_edges = self.cycle_a  # type: ignore[assignment]
            if self.b_kind == "beltbelt":
                a_flags = [
                    (family.index_of(s), family.index_of(t))
                    for s, t in self.cycle_a
                ]
                a_edges = ()
            fresh = _linking_pipeline(
                three, a_edges, forbidden, witness_flags, self.cycle_b,
                a_flags=a_flags,
            )
        else:
            b_vertices = {v for e in self.cycle_b for v in e}
            b_edges = {tuple(sorted(e)) for e in self.cycle_b}
            forbidden = {(v,) for v in b_vertices} | b_edges
            belt = belt_meridian(three, self.meridian_edge, self.cycle_b)  # type: ignore[arg-type]
            fresh = _linking_pipeline(
                three, self.cycle_a, forbidden, belt, tuple(sorted(b_edges))
            )
        if fresh is None:
            return False
        certificate, _ = fresh
        return (
            certificate.value == self.value
            and certificate.complement_h1_dim == self.complement_h1_dim
            and certificate.cocycle_support == self.cocycle_support
        )

    def digest(self) -> str:
        return _payload_digest(
            (
                self.manifold_name,
                self.cycle_a,
                self.cycle_b,
                self.value,
                self.cocycle_support,
            )
        )


def _linking_pipeline(
    three: SimplicialThreeComplex,
    a_edges: Sequence[tuple[int, int]],
    forbidden: set[tuple[int, ...]],
    belt_flags: Sequence[tuple[int, int]],
    cycle_b_payload: tuple[tuple[int, ...], ...],
    a_flags: Sequence[tuple[int, int]] | None = None,
):
    """The shared pipeline: complement of the forbidden set, the H^1
    dimension check, meridian identification by the belt flags, the
    cocycle choice, and the evaluation on A's subdivided chain (either
    built from mesh edges or given directly as 2-flags, e.g. a belt)."""
    family = three.as_family()
    complement = complement_of_forbidden(three, forbidden)
    basis = complement.z1_basis()
    h1 = len(basis) - _rank_f2(complement.delta0_columns())
    if h1 != 1:
        return None
    edge_position = {e: i for i, e in enumerate(complement.kept_edges)}
    belt_positions = [edge_position[e] for e in belt_flags if e in edge_position]
    if len(belt_positions) != len(belt_flags):
        return None
    chosen: frozenset[int] | None = None
    for combo in basis:
        if len(set(combo) & set(belt_positions)) % 2 == 1:
            chosen = combo
            break
    if chosen is None:
        return None
    support = tuple(sorted(complement.kept_edges[i] for i in chosen))
    # flags are inclusion-ordered (the smaller simplex first), so both
    # halves of a subdivided edge carry the vertex index first
    a_chain: set[tuple[int, int]] = set()
    if a_flags is None:
        for e in a_edges:
            v, w = e
            a_chain.add((family.index_of((v,)), family.index_of(e)))
            a_chain.add((family.index_of((w,)), family.index_of(e)))
    else:
        a_chain = {
            (
                min(i, j, key=lambda k: len(family.simplices[k])),
                max(i, j, key=lambda k: len(family.simplices[k])),
            )
            for i, j in a_flags
        }
    value = sum(1 for f in a_chain if f in support) % 2
    certificate = LinkingCertificate(
        manifold_name=three.name,
        cycle_a=tuple(sorted(set(a_edges))) if a_flags is None else tuple(
            sorted((family.simplices[min(i, j)], family.simplices[max(i, j)])
                   for i, j in a_flags)
        ),
        cycle_b=cycle_b_payload,
        meridian_edge=cycle_b_payload[0],
        value=value,
        complement_h1_dim=h1,
        cocycle_support=support,
    )
    return certificate, support


def linking_number(
    three: SimplicialThreeComplex,
    cycle_a: Sequence[tuple[int, int]],
    cycle_b: Sequence[tuple[int, int]],
) -> LinkingCertificate:
    """The mod-2 linking number of vertex-disjoint simple cycles in S^3.

    Definition (canonical, Alexander duality cited):  build the complement
    mesh |M| minus |B|; its H^1 is one-dimensional (fail-closed otherwise);
    the belt meridian around an edge of B identifies the generator class
    alpha_B; lk(A, B) := <alpha_B, A_sd>.  No bounding chains, no
    transversality choices; subdivision-invariance is measured in the
    experiment, not assumed.
    """
    b_edges = sorted({tuple(sorted(e)) for e in cycle_b})
    a_edges = sorted({tuple(sorted(e)) for e in cycle_a})
    if not a_edges or not b_edges:
        raise DualComplexError("linking needs nonempty cycles")
    b_vertices = {v for e in b_edges for v in e}
    a_vertices = {v for e in a_edges for v in e}
    if a_vertices & b_vertices:
        raise DualComplexError(
            "linking requires vertex-disjoint cycles (geometrically disjoint carriers)"
        )
    degrees: dict[int, int] = {}
    for e in b_edges:
        degrees[e[0]] = degrees.get(e[0], 0) + 1
        degrees[e[1]] = degrees.get(e[1], 0) + 1
    if not all(v == 2 for v in degrees.values()):
        raise DualComplexError("cycle B must be a simple closed cycle")
    forbidden = {(v,) for v in b_vertices} | set(b_edges)
    belt = belt_meridian(three, b_edges[0], b_edges)
    fresh = _linking_pipeline(three, a_edges, forbidden, belt, tuple(b_edges))
    if fresh is None:
        raise DualComplexError(
            "the linking pipeline failed: complement H^1 is not 1-dimensional "
            "(B is not a single null-homologous knot component here) or the "
            "meridian is trivial"
        )
    return fresh[0]


def linking_number_belt(
    three: SimplicialThreeComplex,
    cycle_a: Sequence[tuple[int, int]],
    belt_flags: Sequence[tuple[int, int]],
    witness_edge: tuple[int, int],
) -> LinkingCertificate:
    """lk(A, m) where B *is* a belt meridian (an sd-cycle given as flags).

    The belt is the meridian *of* ``witness_edge``: the generator of the
    complement cohomology is identified by pairing it with the subdivided
    witness edge (which pierces the belt's spanning disk once — the
    belt-of-the-edge relation).  The forbidden set is the belt's carrier
    (its flag elements), which is point-set disjoint from any mesh cycle
    because belts are built from triangles and tetrahedra only."""
    a_edges = sorted({tuple(sorted(e)) for e in cycle_a})
    family = three.as_family()
    forbidden: set[tuple[int, ...]] = set()
    for i, j in belt_flags:
        forbidden.add(family.simplices[i])
        forbidden.add(family.simplices[j])
    v, w = tuple(sorted(witness_edge))
    e_index = family.index_of((v, w))
    witness_flags = (
        (family.index_of((v,)), e_index),
        (family.index_of((w,)), e_index),
    )
    payload = tuple(
        sorted((family.simplices[i], family.simplices[j]) for i, j in belt_flags)
    )
    fresh = _linking_pipeline(three, a_edges, forbidden, witness_flags, payload)
    certificate = fresh[0] if fresh is not None else None
    if certificate is None:
        raise DualComplexError(
            "the belt linking pipeline failed: complement H^1 is not "
            "1-dimensional or the meridian identification failed"
        )
    return LinkingCertificate(
        manifold_name=certificate.manifold_name,
        cycle_a=certificate.cycle_a,
        cycle_b=certificate.cycle_b,
        meridian_edge=tuple(sorted(witness_edge)),
        value=certificate.value,
        complement_h1_dim=certificate.complement_h1_dim,
        cocycle_support=certificate.cocycle_support,
        b_kind="belt",
    )


def complement_flag_model(
    three: SimplicialThreeComplex, cycle_b: Sequence[tuple[int, int]]
) -> ComplementComplex:
    b_vertices = {v for e in cycle_b for v in e}
    b_edges = {tuple(sorted(e)) for e in cycle_b}
    forbidden = {(v,) for v in b_vertices} | b_edges
    return complement_of_forbidden(three, forbidden)


# ---------------------------------------------------------------------------
# Cycle enumeration, tables, and the plumbing-chain search
# ---------------------------------------------------------------------------


def simple_cycles(
    three: SimplicialThreeComplex, max_length: int = 8
) -> tuple[tuple[tuple[int, int], ...], ...]:
    """All simple cycles of the 1-skeleton (up to max_length edges).

    Deterministic: each cycle is the sorted edge tuple of the unique
    cyclic walk starting at its least vertex.
    """
    adjacency: dict[int, set[int]] = {v: set() for v in three.vertices}
    for a, b in three.edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    found: set[tuple[tuple[int, int], ...]] = set()

    def dfs(start: int, current: int, path: list[int]) -> None:
        if len(path) > max_length:
            return
        for nxt in sorted(adjacency[current]):
            if nxt == start and len(path) >= 3:
                edges = [
                    tuple(sorted((path[i], path[i + 1])))
                    for i in range(len(path) - 1)
                ] + [tuple(sorted((path[-1], start)))]
                found.add(tuple(sorted(edges)))
            elif nxt > start and nxt not in path:
                dfs(start, nxt, path + [nxt])

    for start in three.vertices:
        dfs(start, start, [start])
    return tuple(sorted(found))


def linking_number_belt_belt(
    three: SimplicialThreeComplex,
    belt_a_flags: Sequence[tuple[int, int]],
    belt_b_flags: Sequence[tuple[int, int]],
    witness_edge: tuple[int, int],
) -> LinkingCertificate:
    """lk of two belt meridians (both sd-cycles given as flags).

    The generator of the complement of belt B is identified by the
    subdivided witness edge (the mesh edge whose belt B is); A is given
    directly as its flag chain."""
    family = three.as_family()
    forbidden: set[tuple[int, ...]] = set()
    for i, j in belt_b_flags:
        forbidden.add(family.simplices[i])
        forbidden.add(family.simplices[j])
    v, w = tuple(sorted(witness_edge))
    e_index = family.index_of((v, w))
    witness_flags = (
        (family.index_of((v,)), e_index),
        (family.index_of((w,)), e_index),
    )
    payload = tuple(
        sorted((family.simplices[i], family.simplices[j]) for i, j in belt_b_flags)
    )
    fresh = _linking_pipeline(
        three, (), forbidden, witness_flags, payload, a_flags=belt_a_flags
    )
    certificate = fresh[0] if fresh is not None else None
    if certificate is None:
        raise DualComplexError(
            "the belt-belt linking pipeline failed: complement H^1 is not "
            "1-dimensional or the meridian identification failed"
        )
    return LinkingCertificate(
        manifold_name=certificate.manifold_name,
        cycle_a=certificate.cycle_a,
        cycle_b=certificate.cycle_b,
        meridian_edge=tuple(sorted(witness_edge)),
        value=certificate.value,
        complement_h1_dim=certificate.complement_h1_dim,
        cocycle_support=certificate.cocycle_support,
        b_kind="beltbelt",
    )


def subdivided_cycle(
    cycle: Sequence[tuple[int, int]],
    family: SimplicialFamily,
) -> tuple[tuple[int, int], ...]:
    """A cycle lifted to the barycentric mesh: edges through edge
    barycentres, as pairs of sd vertex (= family index) ids."""
    out: list[tuple[int, int]] = []
    for e in cycle:
        v, w = tuple(sorted(e))
        e_index = family.index_of((v, w))
        out.append((family.index_of((v,)), e_index))
        out.append((family.index_of((w,)), e_index))
    return tuple(sorted(out))


def linking_table(
    three: SimplicialThreeComplex,
    cycles: Sequence[tuple[tuple[int, int], ...]],
) -> tuple[tuple[tuple[int, int, int], ...], bool]:
    """lk on all vertex-disjoint pairs, plus the symmetry verdict."""
    entries: list[tuple[int, int, int]] = []
    symmetric = True
    for i, a in enumerate(cycles):
        for j, b in enumerate(cycles):
            if i >= j:
                continue
            va = {v for e in a for v in e}
            vb = {v for e in b for v in e}
            if va & vb:
                continue
            try:
                lk = linking_number(three, a, b).value
                lk_back = linking_number(three, b, a).value
            except DualComplexError:
                continue
            if lk != lk_back:
                symmetric = False
            entries.append((i, j, lk))
    return tuple(entries), symmetric


def chain_pattern_search(
    three: SimplicialThreeComplex,
    cycles: Sequence[tuple[tuple[int, int], ...]],
    max_triples: int = 200000,
) -> tuple[tuple[int, int, int], tuple[tuple[int, ...], ...]] | None:
    """Search three pairwise vertex-disjoint cycles with the A_3 plumbing
    pattern: lk = 1 along the chain, 0 across it."""
    vertices_of = [frozenset(v for e in c for v in e) for c in cycles]
    lk_cache: dict[tuple[int, int], int] = {}
    checked = 0
    n = len(cycles)
    for i in range(n):
        for j in range(i + 1, n):
            if vertices_of[i] & vertices_of[j]:
                continue
            try:
                lk_cache[(i, j)] = linking_number(three, cycles[i], cycles[j]).value
            except DualComplexError:
                lk_cache[(i, j)] = -1
    for (i, j), lk in lk_cache.items():
        if lk != 1:
            continue
        for k in range(n):
            if k in (i, j):
                continue
            if vertices_of[k] & vertices_of[i] or vertices_of[k] & vertices_of[j]:
                continue
            lk_ik = lk_cache.get((min(i, k), max(i, k)), -1)
            lk_jk = lk_cache.get((min(j, k), max(j, k)), -1)
            if lk_ik == -1 or lk_jk == -1:
                checked += 1
                if checked > max_triples:
                    return None
                try:
                    lk_ik = linking_number(three, cycles[i], cycles[k]).value
                    lk_jk = linking_number(three, cycles[j], cycles[k]).value
                except DualComplexError:
                    continue
                lk_cache[(min(i, k), max(i, k))] = lk_ik
                lk_cache[(min(j, k), max(j, k))] = lk_jk
            if lk_ik == 0 and lk_jk == 1:
                indices = (i, j, k)
                matrix = (
                    (None, 1, lk_ik),
                    (1, None, lk_jk),
                    (lk_ik, 1, None),
                )
                return indices, matrix
    return None
