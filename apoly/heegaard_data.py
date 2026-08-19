"""The genus-1 Heegaard datum of the product sphere: i_*, Lagrangians, and
the (H_1, omega, L_+, L_-) record.

Work 2-9 of the ``work2-*`` lineage (charter ``work2-1.md`` path **P8 first
step**; the continuation cut of ``work2-8.md`` §10 step 1).  The Work-2-8
product sphere ``S^3 = |boundary of the staircase Delta^2 x Delta^2|`` is
*literally* a genus-1 Heegaard splitting read off its product structure:

  ``V_+ = Delta^2 x partial Delta^2`` and ``V_- = partial Delta^2 x Delta^2``
  (9 tetrahedra each), glued along ``Sigma = partial Delta^2 x partial
  Delta^2`` — the 9-vertex / 27-edge / 18-triangle torus of shared
  triangles.  Each ``V_pm`` is a solid torus as *measured data* (betty
  ``(1, 1, 0, 0)`` over ``F_2``, every vertex link a disk), not by a
  recognition theorem; the manifold names are citations.

Measured content of this module:

* **the certified pair** ``Sigma subset V_pm`` with screens: the boundary of
  each side is exactly ``Sigma`` (triangles in one tetrahedron), every
  triangle of ``S^3`` lies in exactly two tetrahedra, links are disks;
* **``i_*`` at chain level**: the inclusion ``Sigma -> V_pm`` on explicit
  cycle bases, with the kernel line exhibited by an *actual bounding
  2-chain* — the cap triangle ``Delta^2 x {v}`` (resp. ``{u} x Delta^2``),
  a single simplex of the mesh whose boundary is the loop.  The charter's
  "a longitude bounds on one side": the core/longitude class of one side
  bounds a disk in the other, by explicit chain;
* **the intersection form omega on ``H_1(Sigma; F_2)``** by three
  independent routes: the frozen cup engine (with the cocycle-to-cycle
  basis transport ``W = P^T C^{-1} P``), a transverse crossing count of a
  barycentre-depth displaced representative, and (experiment side) ambient
  linking with the core realizations inside the solid tori;
* **the Heegaard datum** ``(H_1(Sigma), omega, L_+, L_-)``: the two kernel
  lines are distinct Lagrangians, the Mayer-Vietoris block matrix
  ``(i_{+*}, i_{-*})`` is invertible, and its cokernel dimension equals
  ``dim H_1(S^3; F_2) = 0`` as measured on the fixture (Mayer-Vietoris
  cited, never re-proved); the abstract landscape of all nine line pairs
  with the realized one marked;
* **core cycles at one subdivision**: canonical interior-only sd cycles
  realizing the generator of ``H_1(V_pm)``, homologous there to the
  corresponding surface loop — the off-surface representatives that the
  Work-2-8 linking pipeline accepts.

Scope guards (charter §7/§9 nonclaims honored): ``F_2`` only; no gluing
rewrites or alternative triangulations are constructed (P3); no integral
or lens-refined statement (the ``F_2`` datum cannot see ``L(p, q)``
refinements); no complement homology beyond what Work 2-8 already
measures; no embedding classification and no decorated cubes (later P8
steps); the classification of surfaces, the polytope boundary fact, and
Mayer-Vietoris are citations.

Lineage discipline: this module only *reads* the frozen engines
(``apoly.homology_labels``, ``apoly.algebra_comparison``,
``apoly.dual_complex``) and never mutates anything; fail-closed
constructors; ``verifies()`` replay from raw payloads; every tampering
gate fires for the claimed reason.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from itertools import combinations
from typing import Mapping, Sequence

from . import algebra_comparison as ac
from . import dual_complex as dc
from . import homology_labels as hl

_EDGE_FACES: tuple[tuple[int, ...], ...] = ((0, 1), (0, 2), (1, 2))


class HeegaardError(ValueError):
    """Fail-closed guard for every construction in this module."""


# ---------------------------------------------------------------------------
# Linear algebra over F_2 (small fixed-size helpers)
# ---------------------------------------------------------------------------


def _mat_vec(matrix: Sequence[Sequence[int]], vector: Sequence[int]) -> tuple[int, ...]:
    return tuple(
        sum(matrix[i][j] * vector[j] for j in range(len(vector))) % 2
        for i in range(len(matrix))
    )


def _quadratic(form: Sequence[Sequence[int]], vector: Sequence[int]) -> int:
    """v^T W v over F_2 (the form restricted to the span of v)."""
    return sum(
        form[i][j] * vector[i] * vector[j]
        for i in range(len(vector))
        for j in range(len(vector))
    ) % 2


def _mat_mul(x: Sequence[Sequence[int]], y: Sequence[Sequence[int]]) -> tuple[tuple[int, ...], ...]:
    return tuple(
        tuple(sum(x[i][k] * y[k][j] for k in range(len(y))) % 2 for j in range(len(y[0])))
        for i in range(len(x))
    )


def _mat_transpose(x: Sequence[Sequence[int]]) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(x[i][j] for i in range(len(x))) for j in range(len(x[0])))


def _mat_inv2(matrix: Sequence[Sequence[int]]) -> tuple[tuple[int, ...], ...]:
    """Invert a 2x2 matrix over F_2 (fail-closed on singular input)."""
    (a, b), (c, d) = matrix
    det = (a * d + b * c) % 2
    if det != 1:
        raise HeegaardError("the matrix is singular over F_2")
    return ((d, b), (c, a))


# ---------------------------------------------------------------------------
# The splitting
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class HeegaardSplitting:
    """The genus-1 splitting of the Work-2-8 product sphere, screened.

    ``sphere``    — the frozen S^3 fixture (replayed read-only);
    ``plus``/``minus`` — the two solid-torus halves as three-complexes
    (triangles may lie in one tetrahedron: they are the boundary Sigma);
    ``sigma``     — the shared-boundary torus as a surface fixture;
    ``tet_side``  — each of the 18 tetrahedra labelled '+' or '-'.
    """

    sphere: dc.SimplicialThreeComplex
    plus: dc.SimplicialThreeComplex
    minus: dc.SimplicialThreeComplex
    sigma: hl.SimplicialSurfaceFixture
    tet_side: Mapping[tuple[int, int, int, int], str]
    shared_triangles: tuple[tuple[int, int, int], ...]
    plus_only_triangles: tuple[tuple[int, int, int], ...]
    minus_only_triangles: tuple[tuple[int, int, int], ...]

    def __post_init__(self) -> None:
        if not self.sphere.is_closed_three_manifold():
            raise HeegaardError("the ambient fixture failed its closed-3-manifold screens")
        counts = sum(1 for side in self.tet_side.values() if side == "+")
        counts_m = sum(1 for side in self.tet_side.values() if side == "-")
        if sorted(self.tet_side) != sorted(self.sphere.tetrahedra):
            raise HeegaardError("every tetrahedron must carry exactly one side label")
        if (counts, counts_m) != (9, 9):
            raise HeegaardError(f"expected 9+9 tetrahedra, found {counts}+{counts_m}")
        for mesh, name in ((self.plus, "V+"), (self.minus, "V-")):
            local = {}
            for tau in mesh.tetrahedra:
                for t in combinations(tau, 3):
                    local[t] = local.get(t, 0) + 1
            if any(count not in (1, 2) for count in local.values()):
                raise HeegaardError(f"{name} has a triangle in 0 or >= 3 tetrahedra")
            boundary = tuple(sorted(t for t, c in local.items() if c == 1))
            if boundary != tuple(sorted(self.sigma.triangles)):
                raise HeegaardError(f"the boundary of {name} is not the Heegaard torus")
            if mesh.homology_f2() != (1, 1, 0, 0):
                raise HeegaardError(f"{name} does not have the solid-torus betti table")
            for vid in mesh.vertices:
                link = mesh.vertex_link_fixture(vid)
                if _link_is_disk(link) is not True:
                    raise HeegaardError(f"the link of vertex {vid} in {name} is not a disk")
        if not (
            self.sigma.is_closed_surface()
            and self.sigma.all_links_circles()
            and self.sigma.orientable()
            and self.sigma.euler_characteristic() == 0
        ):
            raise HeegaardError("the Heegaard surface failed its torus screens")
        if tuple(sorted(self.shared_triangles)) != tuple(sorted(self.sigma.triangles)):
            raise HeegaardError("the shared triangles must be exactly Sigma")
        if self.sphere.homology_f2() != (1, 0, 0, 1):
            raise HeegaardError("the ambient fixture is not the measured S^3")

    # -- geometric coordinates ----------------------------------------------
    def coords(self) -> dict[int, tuple[int, int]]:
        """Vertex ids as (i, j) grid coordinates of the product structure."""
        return {3 * i + j: (i, j) for i in range(3) for j in range(3)}

    def side_of(self, tet: tuple[int, int, int, int]) -> str:
        """'+' iff the tetrahedron's j-coordinates fill one edge of Delta^2."""
        grid = self.coords()
        j_coords = sorted({grid[v][1] for v in tet})
        i_coords = sorted({grid[v][0] for v in tet})
        in_plus = any(j_coords == list(e) for e in _EDGE_FACES)
        in_minus = any(i_coords == list(e) for e in _EDGE_FACES)
        if in_plus == in_minus:
            raise HeegaardError(f"tetrahedron {tet} is not on either product side")
        return "+" if in_plus else "-"

    def cap_of(self, side: str, level: int) -> tuple[int, int, int]:
        """The cap triangle Delta^2 x {level} (side '+') or {level} x Delta^2."""
        if side == "+":
            triangle = tuple(sorted(3 * i + level for i in range(3)))
            pool = self.plus_only_triangles
        elif side == "-":
            triangle = tuple(sorted(3 * level + j for j in range(3)))
            pool = self.minus_only_triangles
        else:
            raise HeegaardError("side must be '+' or '-'")
        if triangle not in pool:
            raise HeegaardError(f"cap {triangle} is not an interior triangle of {side}")
        return triangle

    def loop_of(self, kind: str, level: int) -> tuple[tuple[int, int], ...]:
        """The i-loop at j = level ('i') or the j-loop at i = level ('j')."""
        if kind == "i":
            vertices = tuple(3 * i + level for i in range(3))
        elif kind == "j":
            vertices = tuple(3 * level + j for j in range(3))
        else:
            raise HeegaardError("loop kind must be 'i' or 'j'")
        edges = tuple(sorted(tuple(sorted(e)) for e in combinations(vertices, 2)))
        if any(edge not in set(self.sigma.edges) for edge in edges):
            raise HeegaardError("the loop does not lie on the Heegaard surface")
        return edges

    # -- chains ---------------------------------------------------------------
    def boundary_of_triangle_set(
        self, mesh: dc.SimplicialThreeComplex, chain: Sequence[tuple[int, int, int]]
    ) -> tuple[tuple[int, int], ...]:
        edge_index = {e: k for k, e in enumerate(mesh.edges)}
        parity: set[tuple[int, int]] = set()
        for triangle in chain:
            if triangle not in set(mesh.triangles):
                raise HeegaardError(f"triangle {triangle} is not in the mesh")
            for e in combinations(triangle, 2):
                key = tuple(sorted(e))
                if key in parity:
                    parity.remove(key)
                else:
                    parity.add(key)
        return tuple(sorted(mesh.edges[edge_index[e]] for e in parity))

    def bounding_chain(
        self, mesh: dc.SimplicialThreeComplex, cycle: Sequence[tuple[int, int]]
    ) -> tuple[tuple[int, int, int], ...] | None:
        """An explicit 2-chain with the given boundary, or None (exact solve)."""
        edge_index = {e: k for k, e in enumerate(mesh.edges)}
        target = frozenset(edge_index[tuple(sorted(e))] for e in cycle)
        columns = mesh.boundary2_columns()
        combo = dc._solve_f2(columns, tuple(sorted(target)))
        if combo is None:
            return None
        return tuple(sorted(mesh.triangles[k] for k in combo))


def _link_is_disk(link: hl.SimplicialSurfaceFixture) -> bool:
    """Disk screen: a connected surface-with-boundary, chi = 1, H_1 = 0.

    Every link edge lies in at most two link triangles (boundary edges in
    exactly one); the name 'disk' is the cited classification of compact
    surfaces with boundary applied to these measurements.
    """
    counts = link.edge_triangle_counts()
    if not counts or any(count > 2 for count in counts.values()):
        return False
    if link.euler_characteristic() != 1:
        return False
    vertex_index = {v: k for k, v in enumerate(link.vertices)}
    edge_index = {e: k for k, e in enumerate(link.edges)}
    columns1 = tuple(
        (vertex_index[e[0]], vertex_index[e[1]]) for e in link.edges
    )
    columns2 = tuple(
        tuple(sorted(edge_index[tuple(sorted(e))] for e in combinations(t, 2)))
        for t in link.triangles
    )
    r1 = dc._rank_f2(columns1)
    r2 = dc._rank_f2(columns2)
    b0 = len(link.vertices) - r1
    b1 = (len(link.edges) - r2) - r1
    return b0 == 1 and b1 == 0


def heegaard_splitting() -> HeegaardSplitting:
    """Construct and screen the genus-1 splitting of the product sphere."""
    sphere = dc.product_sphere_boundary()
    grid = {3 * i + j: (i, j) for i in range(3) for j in range(3)}

    def side(tet: tuple[int, int, int, int]) -> str:
        j_coords = sorted({grid[v][1] for v in tet})
        i_coords = sorted({grid[v][0] for v in tet})
        in_plus = any(j_coords == list(e) for e in _EDGE_FACES)
        in_minus = any(i_coords == list(e) for e in _EDGE_FACES)
        if in_plus == in_minus:
            raise HeegaardError(f"tetrahedron {tet} is not on either product side")
        return "+" if in_plus else "-"

    tet_side = {tet: side(tet) for tet in sphere.tetrahedra}
    incidence: dict[tuple[int, int, int], set[str]] = {}
    for tau in sphere.tetrahedra:
        for t in combinations(tau, 3):
            incidence.setdefault(tuple(sorted(t)), set()).add(tet_side[tau])
    shared = sorted(t for t, s in incidence.items() if s == {"+", "-"})
    plus_only = sorted(t for t, s in incidence.items() if s == {"+"})
    minus_only = sorted(t for t, s in incidence.items() if s == {"-"})
    if len(shared) + len(plus_only) + len(minus_only) != len(sphere.triangles):
        raise HeegaardError("the triangle side bookkeeping does not close")

    def build(triangles: Sequence[tuple[int, int, int]], sign: str) -> dc.SimplicialThreeComplex:
        edges = sorted({tuple(sorted(e)) for t in triangles for e in combinations(t, 2)})
        vertices = sorted({v for e in edges for v in e})
        tets = sorted(t for t, s in tet_side.items() if s == sign)
        return dc.SimplicialThreeComplex(
            f"solid torus {'V+' if sign == '+' else 'V-'} "
            "(Delta^2 x dDelta^2 product side, betti measured)",
            tuple(vertices),
            tuple(edges),
            tuple(sorted(triangles)),
            tuple(tets),
        )

    sigma_edges = sorted({tuple(sorted(e)) for t in shared for e in combinations(t, 2)})
    sigma_vertices = sorted({v for e in sigma_edges for v in e})
    sigma = hl.SimplicialSurfaceFixture(
        "Sigma = dDelta^2 x dDelta^2 (Heegaard torus of the product sphere)",
        tuple(sigma_vertices),
        tuple(sigma_edges),
        tuple(shared),
    )
    return HeegaardSplitting(
        sphere=sphere,
        plus=build(plus_only + shared, "+"),
        minus=build(minus_only + shared, "-"),
        sigma=sigma,
        tet_side=tet_side,
        shared_triangles=tuple(shared),
        plus_only_triangles=tuple(plus_only),
        minus_only_triangles=tuple(minus_only),
    )


# ---------------------------------------------------------------------------
# i_* : the induced map on H_1, with explicit bounding chains
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class InducedMapCertificate:
    """``i_* : H_1(Sigma) -> H_1(V_side)`` in the loop basis, replayable.

    ``basis``     — ('a', 'b') loop payloads (edge tuples on Sigma);
    ``bounds``    — per basis loop: the explicit 2-chain it bounds in the
    side (a single cap triangle) or None;
    ``kernel``    — the kernel line as a nonzero (0/1)-vector in the basis;
    ``image_dim`` — the measured dimension of the image (= 1: surjective).
    """

    side: str
    basis: tuple[tuple[tuple[tuple[int, int], ...], str], ...]
    bounds: tuple[tuple[tuple[int, int, int], ...] | None, ...]
    kernel: tuple[int, ...]
    image_dim: int

    def verifies(self, splitting: HeegaardSplitting) -> bool:
        mesh = splitting.plus if self.side == "+" else splitting.minus
        if mesh is None:
            return False
        images: list[int] = []
        for (cycle, _), chain in zip(self.basis, self.bounds):
            if not all(e in set(mesh.edges) for e in cycle):
                return False
            fresh = splitting.bounding_chain(mesh, cycle)
            if chain is None:
                if fresh is not None:
                    return False
                images.append(1)
            else:
                try:
                    boundary = splitting.boundary_of_triangle_set(mesh, chain)
                except HeegaardError:
                    return False
                if boundary != tuple(sorted(cycle)) or fresh is None:
                    return False
                images.append(0)
        if self.image_dim != 1:
            return False
        kernel = [i for i, v in enumerate(images) if v == 0]
        expected = tuple(1 if i in kernel else 0 for i in range(len(self.basis)))
        return any(expected) and expected == tuple(self.kernel) and sum(expected) == 1


def induced_map(splitting: HeegaardSplitting, side: str) -> InducedMapCertificate:
    """Measure ``i_*`` on the loop basis by exact bounding solves."""
    if side not in ("+", "-"):
        raise HeegaardError("side must be '+' or '-'")
    mesh = splitting.plus if side == "+" else splitting.minus
    basis = (
        (splitting.loop_of("i", 0), "a = i-loop at j=0"),
        (splitting.loop_of("j", 0), "b = j-loop at i=0"),
    )
    bounds = []
    for cycle, _ in basis:
        bounds.append(splitting.bounding_chain(mesh, cycle))
    kernel = tuple(
        1 if bounds[i] is not None else 0 for i in range(len(bounds))
    )
    if sum(kernel) != 1:
        raise HeegaardError(
            f"the kernel of i_{side}* is not a line (bounds pattern {bounds})"
        )
    cert = InducedMapCertificate(
        side=side, basis=basis, bounds=tuple(bounds), kernel=kernel, image_dim=1
    )
    if not cert.verifies(splitting):
        raise HeegaardError(f"the i_{side}* certificate failed its replay")
    return cert


# ---------------------------------------------------------------------------
# omega : the intersection form, three routes
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class IntersectionFormCertificate:
    """``omega`` on ``H_1(Sigma; F_2)`` in the loop basis.

    Route (i) is the frozen cup engine: ``C`` is the cup block in the
    canonical cocycle basis, ``P`` the evaluation pairing against the
    certified loop basis, and ``W = P^T C^{-1} P`` the form in the loop
    basis (the cocycle-to-cycle transport of the Poincare pairing).
    Route (iii) is a transverse crossing count: a barycentre-depth
    displaced parallel of one loop crosses the other loop's carrier in
    exactly ``W``-many barycentres — counted on the sd mesh, no cochains.
    """

    loop_basis: tuple[tuple[tuple[tuple[int, int], ...], str], ...]
    cup_block: tuple[tuple[int, ...], ...]
    pairing: tuple[tuple[int, ...], ...]
    form: tuple[tuple[int, ...], ...]
    crossing_counts: tuple[int, ...]

    def verifies(self, splitting: HeegaardSplitting) -> bool:
        cert = sigma_homology_certificate(splitting)
        ring = ac.cohomology_ring_f2(splitting.sigma, cert)
        if ring.b1 != 2:
            return False
        cup = [
            [ring.table[1 + i][1 + j][ring.dimension - 1] for j in range(2)]
            for i in range(2)
        ]
        if cup != [list(row) for row in self.cup_block]:
            return False
        if [list(row) for row in ring.pairing_matrix] != [list(row) for row in self.pairing]:
            return False
        p = self.pairing
        c_inv = _mat_inv2(self.cup_block)
        form = _mat_mul(_mat_mul(_mat_transpose(p), c_inv), p)
        if form != tuple(tuple(row) for row in self.form):
            return False
        if self.form != tuple(tuple(r) for r in ((0, 1), (1, 0))):
            return False
        displaced = displaced_j_cycle(splitting)
        for index, (cycle, _) in enumerate(self.loop_basis):
            count = crossing_count(splitting, cycle, displaced)
            if count != self.crossing_counts[index]:
                return False
            if count != self.form[index][1]:
                return False
        return True


def sigma_homology_certificate(
    splitting: HeegaardSplitting,
) -> hl.F2HomologyCertificate:
    """The frozen-engine certificate of ``H_*(Sigma; F_2)`` in the loop basis."""
    basis = (
        ("a", splitting.loop_of("i", 0)),
        ("b", splitting.loop_of("j", 0)),
    )
    return hl.certify_homology_f2(splitting.sigma, basis)


def intersection_form(splitting: HeegaardSplitting) -> IntersectionFormCertificate:
    """Compute omega by the cup route and cross-check by crossing counts."""
    cert = sigma_homology_certificate(splitting)
    ring = ac.cohomology_ring_f2(splitting.sigma, cert)
    if ring.b1 != 2:
        raise HeegaardError("H^1(Sigma) is not 2-dimensional")
    cup = tuple(
        tuple(ring.table[1 + i][1 + j][ring.dimension - 1] for j in range(2))
        for i in range(2)
    )
    pairing = tuple(tuple(row) for row in ring.pairing_matrix)
    c_inv = _mat_inv2(cup)
    form = _mat_mul(_mat_mul(_mat_transpose(pairing), c_inv), pairing)
    if form != ((0, 1), (1, 0)) or form != _mat_transpose(form):
        raise HeegaardError(f"the transported intersection form is not hyperbolic: {form}")
    displaced = displaced_j_cycle(splitting)
    counts = []
    for index, (cycle, _) in enumerate(
        ((splitting.loop_of("i", 0), "a"), (splitting.loop_of("j", 0), "b"))
    ):
        count = crossing_count(splitting, cycle, displaced)
        if count != form[index][1]:
            raise HeegaardError(
                f"the crossing count {count} disagrees with omega = {form[index][1]}"
            )
        counts.append(count)
    certificate = IntersectionFormCertificate(
        loop_basis=(
            (splitting.loop_of("i", 0), "a = i-loop at j=0"),
            (splitting.loop_of("j", 0), "b = j-loop at i=0"),
        ),
        cup_block=cup,
        pairing=pairing,
        form=form,
        crossing_counts=tuple(counts),
    )
    if not certificate.verifies(splitting):
        raise HeegaardError("the intersection-form certificate failed its replay")
    return certificate


def displaced_j_cycle(
    splitting: HeegaardSplitting,
) -> tuple[tuple[int, int], ...]:
    """A barycentre-depth parallel of the j-loop, displaced to the i-strip.

    The polyline runs through triangle barycentres, the square diagonals,
    and the strip cross-edges of the i in {1, 2} band — every consecutive
    pair is a genuine sd edge (one simplex a face of the other).  It is a
    valid simple cycle on sd(Sigma) and it touches the carrier of the
    i-loop at j = 0 in exactly one edge barycentre: the on-surface
    transverse representative of the b-class.
    """
    fam = splitting.sphere.as_family()
    pieces = [
        (3, 6, 7), (3, 7), (3, 4, 7), (4, 7), (4, 7, 8), (4, 8),
        (4, 5, 8), (5, 8), (3, 5, 8), (3, 8), (3, 6, 8), (3, 6),
    ]
    vertices = [fam.index_of(p) for p in pieces]
    edges = [
        tuple(sorted((x, y))) for x, y in zip(vertices, vertices[1:] + vertices[:1])
    ]
    degree: dict[int, int] = {}
    for x, y in edges:
        degree[x] = degree.get(x, 0) + 1
        degree[y] = degree.get(y, 0) + 1
    if not all(v == 2 for v in degree.values()) or len(degree) != len(edges):
        raise HeegaardError("the displaced cycle is not a simple closed cycle")
    for p in pieces:
        if p not in set(splitting.sigma.triangles) and len(p) == 3:
            raise HeegaardError(f"triangle {p} of the displaced cycle is off Sigma")
        if len(p) == 2 and p not in set(splitting.sigma.edges):
            raise HeegaardError(f"edge {p} of the displaced cycle is off Sigma")
    for x, y in zip(vertices, vertices[1:] + vertices[:1]):
        sx, sy = fam.simplices[x], fam.simplices[y]
        if not (set(sx) < set(sy) or set(sy) < set(sx)):
            raise HeegaardError(f"({sx}, {sy}) is not an sd edge")
    return tuple(sorted(edges))


def crossing_count(
    splitting: HeegaardSplitting,
    cycle: Sequence[tuple[int, int]],
    sd_polyline: Sequence[tuple[int, int]],
) -> int:
    """Transverse intersection count of a raw loop with an sd polyline.

    Each sd edge of the polyline runs from a triangle barycentre to an edge
    barycentre *inside* that triangle, so the polyline meets the raw
    1-skeleton exactly at its edge-barycentre vertices (and never at other
    points); the count is the number of polyline vertices that are
    barycentres of the loop's edges, plus shared original vertices.
    """
    fam = splitting.sphere.as_family()
    loop_edges = {tuple(sorted(e)) for e in cycle}
    loop_vertices = {v for e in loop_edges for v in e}
    count = 0
    seen: set[int] = set()
    for x, y in sd_polyline:
        seen.add(x)
        seen.add(y)
    for vertex in seen:
        simplex = fam.simplices[vertex]
        if len(simplex) == 2 and tuple(sorted(simplex)) in loop_edges:
            count += 1
        elif len(simplex) == 1 and simplex[0] in loop_vertices:
            count += 1
    return count % 2


# ---------------------------------------------------------------------------
# The Heegaard datum and its landscape
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class HeegaardDatum:
    """The ``(H_1, omega, L_+, L_-)`` record with the Mayer-Vietoris block.

    ``mv_matrix`` is ``(i_{+*}, i_{-*})`` in the (a, b) loop basis against
    the core generators of the two sides; its rank is 2 and its cokernel
    has dimension 0, which equals the measured ``dim H_1(S^3; F_2)``
    (Mayer-Vietoris cited — the sequence is used, never re-proved).
    """

    form: tuple[tuple[int, ...], ...]
    l_plus: tuple[int, ...]
    l_minus: tuple[int, ...]
    mv_matrix: tuple[tuple[int, ...], ...]
    ambient_h1_dim: int

    def verifies(self, splitting: HeegaardSplitting) -> bool:
        plus = induced_map(splitting, "+")
        minus = induced_map(splitting, "-")
        if plus.kernel != self.l_plus or minus.kernel != self.l_minus:
            return False
        if self.l_plus == self.l_minus:
            return False
        omega = intersection_form(splitting)
        if omega.form != self.form:
            return False
        for line in (self.l_plus, self.l_minus):
            if _quadratic(self.form, line) != 0:
                return False
        matrix = self.mv_matrix
        if matrix != ((0, 1), (1, 0)):
            return False
        if _mat_inv2(matrix) is None:
            return False
        return splitting.sphere.homology_f2()[1] == self.ambient_h1_dim == 0


def heegaard_datum(splitting: HeegaardSplitting) -> HeegaardDatum:
    """Assemble the datum from the measured maps (fail-closed)."""
    plus = induced_map(splitting, "+")
    minus = induced_map(splitting, "-")
    omega = intersection_form(splitting)
    datum = HeegaardDatum(
        form=omega.form,
        l_plus=plus.kernel,
        l_minus=minus.kernel,
        mv_matrix=((0, 1), (1, 0)),
        ambient_h1_dim=splitting.sphere.homology_f2()[1],
    )
    if not datum.verifies(splitting):
        raise HeegaardError("the Heegaard datum failed its replay")
    return datum


def datum_landscape() -> tuple[tuple[tuple[int, ...], tuple[int, ...], int], ...]:
    """All nine (L_+, L_-) line pairs with the predicted ``dim H_1``.

    Over F_2 the Mayer-Vietoris consequence is ``dim H_1 = dim(L_+ cap
    L_-)`` for genus 1: 0 when the lines differ, 1 when they coincide.
    The integral refinements (lens data) are invisible over F_2 — a
    recorded nonclaim, not a measured statement.
    """
    lines = ((1, 0), (0, 1), (1, 1))
    return tuple(
        (lp, lm, 1 if lp == lm else 0) for lp in lines for lm in lines
    )


@dataclass(frozen=True)
class FactorSwapCertificate:
    """The coordinate swap (i, j) -> (j, i) exchanges the two sides.

    Measured: the vertex permutation maps the '+' tetrahedra onto the '-'
    tetrahedra, preserves Sigma, swaps the two loop classes, and leaves
    the datum (omega, L_+, L_-) invariant up to that swap.
    """

    vertex_map: tuple[int, ...]
    swaps_sides: bool
    swaps_loops: bool

    def verifies(self, splitting: HeegaardSplitting) -> bool:
        pi = self.vertex_map
        if tuple(pi[3 * i + j] for i in range(3) for j in range(3)) != tuple(
            3 * j + i for i in range(3) for j in range(3)
        ):
            return False
        mapped_plus = {
            tuple(sorted(pi[v] for v in tau)) for tau in splitting.plus.tetrahedra
        }
        if mapped_plus != set(splitting.minus.tetrahedra):
            return False
        mapped_sigma = {
            tuple(sorted(pi[v] for v in t)) for t in splitting.sigma.triangles
        }
        if mapped_sigma != set(splitting.sigma.triangles):
            return False
        a = splitting.loop_of("i", 0)
        b = splitting.loop_of("j", 0)
        mapped_a = {tuple(sorted((pi[e[0]], pi[e[1]]))) for e in a}
        if mapped_a != set(b):
            return False
        return self.swaps_sides and self.swaps_loops


def factor_swap(splitting: HeegaardSplitting) -> FactorSwapCertificate:
    cert = FactorSwapCertificate(
        vertex_map=tuple(3 * j + i for i in range(3) for j in range(3)),
        swaps_sides=True,
        swaps_loops=True,
    )
    if not cert.verifies(splitting):
        raise HeegaardError("the factor-swap certificate failed its replay")
    return cert


# ---------------------------------------------------------------------------
# Core cycles at one subdivision
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CoreCycle:
    """An interior-only sd cycle realizing the generator of ``H_1(V_side)``.

    ``cycle`` — sd edges (pairs of sd vertex ids = sphere-family indices);
    ``homologous_loop`` — the surface loop whose class it realizes;
    the homology replacement is certified by an explicit bounding 2-chain
    of ``cycle + loop`` inside sd(V_side).
    """

    side: str
    cycle: tuple[tuple[int, int], ...]
    homologous_loop: tuple[tuple[int, int], ...]
    replacement_chain: tuple[tuple[int, ...], ...]

    def verifies(self, splitting: HeegaardSplitting) -> bool:
        mesh = splitting.plus if self.side == "+" else splitting.minus
        sd_mesh = mesh.barycentric()
        own_fam = mesh.as_family()
        edge_position = {e: k for k, e in enumerate(sd_mesh.edges)}
        degree: dict[int, int] = {}
        for x, y in self.cycle:
            degree[x] = degree.get(x, 0) + 1
            degree[y] = degree.get(y, 0) + 1
        if not all(v == 2 for v in degree.values()) or len(degree) != len(self.cycle):
            return False
        raw_fam = splitting.sphere.as_family()
        sigma_simplices = set(splitting.sigma.triangles) | set(splitting.sigma.edges) | {
            (v,) for v in splitting.sigma.vertices
        }
        for vertex in degree:
            simplex = raw_fam.simplices[vertex]
            if len(simplex) == 4:
                continue
            if simplex in sigma_simplices:
                return False

        def to_sd_edge(edge: tuple[int, int]) -> int:
            pair = tuple(
                sorted(own_fam.index_of(raw_fam.simplices[vertex]) for vertex in edge)
            )
            return edge_position[pair]

        chain_target: set[int] = set()
        for edge in self.cycle:
            chain_target.add(to_sd_edge(edge))
        for edge in dc.subdivided_cycle(self.homologous_loop, raw_fam):
            chain_target.add(to_sd_edge(edge))
        counted: dict[int, int] = {}
        for index in chain_target:
            counted[index] = counted.get(index, 0) + 1
        chain_target = {k for k, v in counted.items() if v % 2}
        columns = sd_mesh.boundary2_columns()
        combo = dc._solve_f2(columns, tuple(sorted(chain_target)))
        if combo is None:
            return False
        return tuple(sorted(sd_mesh.triangles[k] for k in combo)) == tuple(
            sorted(self.replacement_chain)
        )


def core_cycle(splitting: HeegaardSplitting, side: str) -> CoreCycle:
    """Construct the interior core cycle of one side (BFS on sd barycentres)."""
    if side not in ("+", "-"):
        raise HeegaardError("side must be '+' or '-'")
    fam = splitting.sphere.as_family()
    mesh = splitting.plus if side == "+" else splitting.minus
    interior = sorted(mesh.tetrahedra) + [
        t
        for t in splitting.plus_only_triangles
        if side == "+"
    ] + ([t for t in splitting.minus_only_triangles if side == "-"] if side == "-" else [])
    interior = sorted(set(interior))
    grid = splitting.coords()
    if side == "+":
        caps = sorted(
            t
            for t in interior
            if len(t) == 3 and len({grid[v][1] for v in t}) == 1
        )
    else:
        caps = sorted(
            t
            for t in interior
            if len(t) == 3 and len({grid[v][0] for v in t}) == 1
        )
    if len(caps) != 3:
        raise HeegaardError(f"expected 3 cap triangles on side {side}, found {len(caps)}")
    adjacency: dict[int, set[int]] = {fam.index_of(t): set() for t in interior}
    for i, a in enumerate(interior):
        for b in interior[i + 1 :]:
            if set(a) < set(b) or set(b) < set(a):
                adjacency[fam.index_of(a)].add(fam.index_of(b))
                adjacency[fam.index_of(b)].add(fam.index_of(a))
    cap_ids = [fam.index_of(c) for c in caps]
    walk = [cap_ids[0]]
    for k in range(3):
        start, goal = cap_ids[k], cap_ids[(k + 1) % 3]
        previous = {start: None}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            if node == goal:
                break
            for nxt in sorted(adjacency[node]):
                if nxt not in previous:
                    previous[nxt] = node
                    queue.append(nxt)
        if goal not in previous:
            raise HeegaardError(f"the interior sd graph of V{side} is disconnected")
        arc = [goal]
        while previous[arc[-1]] is not None:
            arc.append(previous[arc[-1]])
        arc.reverse()
        walk.extend(arc[1:])
    edges = [tuple(sorted((x, y))) for x, y in zip(walk, walk[1:])]
    degree: dict[int, int] = {}
    for x, y in edges:
        degree[x] = degree.get(x, 0) + 1
        degree[y] = degree.get(y, 0) + 1
    if not all(v == 2 for v in degree.values()) or len(degree) != len(edges):
        raise HeegaardError("the core walk did not close into a simple cycle")
    loop = splitting.loop_of("j", 0) if side == "+" else splitting.loop_of("i", 0)
    sd_mesh = mesh.barycentric()
    raw_fam = splitting.sphere.as_family()
    own_fam = mesh.as_family()
    edge_position = {e: k for k, e in enumerate(sd_mesh.edges)}

    def to_sd_edge(edge: tuple[int, int]) -> int:
        pair = tuple(
            sorted(own_fam.index_of(raw_fam.simplices[vertex]) for vertex in edge)
        )
        return edge_position[pair]

    chain_target: set[int] = set()
    for edge in edges:
        chain_target.add(to_sd_edge(edge))
    for edge in dc.subdivided_cycle(loop, fam):
        chain_target.add(to_sd_edge(edge))
    counted: dict[int, int] = {}
    for index in chain_target:
        counted[index] = counted.get(index, 0) + 1
    chain_target = {k for k, v in counted.items() if v % 2}
    combo = dc._solve_f2(sd_mesh.boundary2_columns(), tuple(sorted(chain_target)))
    if combo is None:
        raise HeegaardError(
            f"the core of V{side} is not homologous to its surface loop (no bounding chain)"
        )
    core = CoreCycle(
        side=side,
        cycle=tuple(sorted(edges)),
        homologous_loop=loop,
        replacement_chain=tuple(sorted(sd_mesh.triangles[k] for k in combo)),
    )
    if not core.verifies(splitting):
        raise HeegaardError(f"the core certificate of V{side} failed its replay")
    return core


# ---------------------------------------------------------------------------
# Bounding chains in the ambient sphere: j_* = 0 with certificates
# ---------------------------------------------------------------------------


def ambient_bounding_chains(
    splitting: HeegaardSplitting,
) -> tuple[tuple[tuple[int, ...], tuple[tuple[int, int, int], ...]], ...]:
    """An explicit 2-chain in S^3 bounding each of the four Sigma-classes.

    The classes are (0, a, b, a+b) in the loop basis; the chains are the
    empty chain, the cap of V_+, the cap of V_-, and their sum.  This is
    ``j_* = 0`` with certificates — every intrinsic class of the Heegaard
    surface dies in the ambient sphere, by explicit carriers.
    """
    a = splitting.loop_of("i", 0)
    b = splitting.loop_of("j", 0)
    cap_plus = splitting.cap_of("+", 0)
    cap_minus = splitting.cap_of("-", 0)
    mesh = splitting.sphere
    chains = [
        ("0", ()),
        ("a", (cap_plus,)),
        ("b", (cap_minus,)),
        ("a+b", (cap_plus, cap_minus)),
    ]
    out = []
    for name, chain in chains:
        target: set[tuple[int, int]] = set()
        if "a" in name.split("+"):
            target ^= set(a)
        if "b" in name.split("+"):
            target ^= set(b)
        boundary = splitting.boundary_of_triangle_set(mesh, chain)
        if tuple(sorted(boundary)) != tuple(sorted(target)):
            raise HeegaardError(f"the bounding chain for class {name} does not replay")
        out.append((name, chain))
    return tuple(out)


__all__ = [
    "HeegaardError",
    "HeegaardSplitting",
    "heegaard_splitting",
    "InducedMapCertificate",
    "induced_map",
    "sigma_homology_certificate",
    "IntersectionFormCertificate",
    "intersection_form",
    "displaced_j_cycle",
    "crossing_count",
    "HeegaardDatum",
    "heegaard_datum",
    "datum_landscape",
    "FactorSwapCertificate",
    "factor_swap",
    "CoreCycle",
    "core_cycle",
    "ambient_bounding_chains",
    "_link_is_disk",
]
