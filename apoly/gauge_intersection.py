"""Gauge-hierarchy and intersection-lattice certificates (charter paths
P2 and P5, ``work2-1.md`` section 9; selected in ``work2-18.md``
section 6).

P2 -- POTENTIALS AND FLATNESS, as a certificate on the whole fixture
family.  Work 2-2 measured flatness/exactness on individual labellings
of the torus square; Work 2-5 repaired the witness engine.  This
module measures the full discrete-gauge hierarchy

    potentials  --delta0-->  flat labellings  --delta1-->  0

on all five frozen surfaces at once, with labels in the group
``G = H_1(M; F_2)`` (the named basis of the frozen homology
certificates): the containment ``im delta0 <= ker delta1`` (measured
row by row), the dimension identities ``dim B^1 = (V-1) b`` and
``dim Z^1 = (b+V-1) b`` with quotient ``b^2`` (the cited UCT value
``H^1(M;G) = H^1(M;F_2) tensor G``, never re-proved), a quotient basis
of ``b*b`` flat labellings each carrying an explicit witness cycle
pairing nonzero (the Work-2-2 separation at scale), and -- where the
flat space is at most 2^20 -- an EXHAUSTIVE exactness census in which
the cosets of ``B^1`` in ``Z^1`` are the gauge orbits: uniform-size
classes, exactly ``2^{b*b}`` of them, covering the quotient
representatives.  ``S^2`` is the honest degenerate row: ``G`` is
trivial, so the G-valued labelling space is a single point, and the
record says so instead of asserting screens about the (three
dimensional, purely exact) scalar flat space.

P5 -- INTERSECTION ALGEBRA AND LATTICE GEOMETRY, beyond the Work-2-2
basis table.  Four measured certificates:

* the REALIZABILITY CENSUS on the frozen 3x3 grid torus: every one of
  the 2^19 cycles enumerated and classified by integral winding class
  (an explicit Eulerian walk over the covering grid), simplicity
  (connected, every degree 2), and length.  Recorded: which primitive
  classes are realized by simple cycles and at what lengths -- and
  which are NOT (an honest mesh limitation, never repaired); plus the
  measured screen that NO imprimitive class carries a simple cycle
  (the cited classical fact);
* the CROSSING TABLES: mesh-honest intersection between explicit
  edge-disjoint simple representatives.  At every shared vertex the
  local ALTERNATION test in the vertex link (two curves cross iff
  their edges interleave in the cyclic neighbour order), counted mod
  2 -- measured against the cited determinant form ``ps - qr`` mod 2
  entrywise, fail-closed.  The naive shared-vertex parity is recorded
  next to it; every disagreement is an exhibited TANGENCY (a shared
  vertex where the curves do NOT cross), the honest finding that
  motivates the alternation test.  Unimodular pairs (|det| = 1) are
  listed with their mod-2 independence asserted;
* the LATTICE BOX (Work-2-2 convention): the 32 primitive vectors of
  [-3,3]^2 re-measured, unimodular pairs counted, and every
  independent mod-2 pair measured to LIFT to a unimodular integral
  pair inside the box (the Work-83 lift-certificate flavour);
* the GENUS-2 SYMPLECTIC CUBE: on the frozen ``Sigma_2`` connected
  sum, the alternation-crossing table of the four named cycles
  (a1, b1, a2, b2) extends bilinearly to the full 16x16 table on
  ``H_1(Sigma_2;F_2) = F_2^4``; the measured hyperbolic pairs (60)
  and symplectic bases (720) match the cited order of ``Sp(4,F_2) =
  2^{g^2} prod_i (2^{2i}-1)`` -- counted from the measured form,
  never proved as a group theorem.

W-roles: W30 (every record replays its whole measurement); W83 (exact
F_2 elimination with lift/no-lift discipline); W57/W9 (determinant
arithmetic as exact measured data).  The frozen surfaces and engines
of Works 2-2/2-5/2-7 are read and never modified.

Nonclaims: the UCT/duality dimension identities, the classical facts
(simple closed curves are primitive; the surface classification;
|Sp(4,F_2)|) and the determinant form itself are citations, not
theorems of this corpus; F_2 and small-integer data only; the
transverse-pair search is exhaustive over simple representatives on
THIS mesh and records its failures honestly (no general-position
claim); the Sigma_2 diagonal is the alternating-form value, not a
geometric self-intersection measurement; nothing about other meshes,
other genera, or integral homology beyond windings; constructor
stance throughout.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from typing import Sequence

from apoly import algebra_comparison as ac
from apoly import homology_labels as hl


def _gcd(a: int, b: int) -> int:
    """gcd of nonnegative integers (local, keeps the import roots frozen)."""
    while b:
        a, b = b, a % b
    return a


class GaugeLatticeError(RuntimeError):
    """Fail-closed screen for the P2/P5 certificates."""


# ---------------------------------------------------------------------------
# own F_2 engine (bitmask rows; frozen engines cross-check in the
# experiment and the review -- Work-83 discipline, own implementation)
# ---------------------------------------------------------------------------


def _rref(rows: Sequence[int]) -> dict[int, int]:
    """Lowest-set-bit pivot reduction; returns {pivot column: row mask}."""
    pivots: dict[int, int] = {}
    for row in rows:
        current = row
        while current:
            pivot = (current & -current).bit_length() - 1
            known = pivots.get(pivot)
            if known is None:
                pivots[pivot] = current
                current = 0
            else:
                current ^= known
    return pivots


def _reduce_against(pivots: dict[int, int], row: int) -> int:
    """Reduce a row against a pivot table; zero iff the row is in the
    span (the residual is NOT canonical -- use _coset_residual for
    coset labels)."""
    current = row
    while current:
        pivot = (current & -current).bit_length() - 1
        known = pivots.get(pivot)
        if known is None:
            return current
        current ^= known
    return 0


def _coset_residual(pivots: dict[int, int], row: int) -> int:
    """The canonical coset label: reduce every reducible bit, keep and
    accumulate irreducible ones (their bits are never re-set by later
    rows, whose supports start above their pivots)."""
    current, residual = row, 0
    while current:
        pivot = (current & -current).bit_length() - 1
        known = pivots.get(pivot)
        if known is None:
            residual |= 1 << pivot
            current ^= 1 << pivot
        else:
            current ^= known
    return residual


def _rref_with_record(rows: Sequence[int]) -> dict[int, tuple[int, int]]:
    """Pivot reduction carrying combination records over the input list."""
    pivots: dict[int, tuple[int, int]] = {}
    for index, row in enumerate(rows):
        current, record = row, 1 << index
        while current:
            pivot = (current & -current).bit_length() - 1
            known = pivots.get(pivot)
            if known is None:
                pivots[pivot] = (current, record)
                current = 0
            else:
                current, record = current ^ known[0], record ^ known[1]
    return pivots


def _reduce_recorded(
    pivots: dict[int, tuple[int, int]], row: int
) -> tuple[int, int]:
    """Reduce against a recorded pivot table; raises if outside the span."""
    current, record = row, 0
    while current:
        pivot = (current & -current).bit_length() - 1
        known = pivots.get(pivot)
        if known is None:
            raise GaugeLatticeError(
                "a vector reduced against a pivot table is outside its span"
            )
        current, record = current ^ known[0], record ^ known[1]
    return 0, record


def _kernel_basis(rows: Sequence[int], columns: int) -> list[int]:
    """A basis of {x : rows . x = 0} as column bitmasks.

    The pivot rows are first mutually reduced (each stored row cleared
    at every other pivot column), so a row's support is its own pivot
    plus free columns only -- the form the kernel formula needs."""
    pivots = _rref(rows)
    changed = True
    while changed:
        changed = False
        for p in sorted(pivots):
            for q in sorted(pivots):
                if q != p and (pivots[p] >> q) & 1:
                    pivots[p] ^= pivots[q]
                    changed = True
    pivot_columns = set(pivots)
    basis: list[int] = []
    for free in range(columns):
        if free in pivot_columns:
            continue
        vector = 1 << free
        for pivot, row in pivots.items():
            if (row >> free) & 1:
                vector |= 1 << pivot
        basis.append(vector)
    return basis


def _rank(rows: Sequence[int]) -> int:
    return len(_rref(rows))


def _solve_square(matrix: Sequence[Sequence[int]], target: Sequence[int]) -> list[int]:
    """Solve an n x n F_2 system by Gauss-Jordan; raises if singular."""
    size = len(matrix)
    rows = [list(matrix[i]) + [target[i]] for i in range(size)]
    pivot_row: dict[int, int] = {}
    for column in range(size):
        used = set(pivot_row.values())
        pick = next(
            (r for r in range(size) if rows[r][column] and r not in used), None
        )
        if pick is None:
            raise GaugeLatticeError("the pairing system is singular")
        pivot_row[column] = pick
        for r in range(size):
            if r != pick and rows[r][column]:
                for c in range(column, size + 1):
                    rows[r][c] ^= rows[pick][c]
    return [rows[pivot_row[column]][size] for column in range(size)]


# ---------------------------------------------------------------------------
# mesh plumbing: coboundary data and vertex link orders
# ---------------------------------------------------------------------------


def _coboundary_rows(fixture) -> tuple[list[int], list[int]]:
    """delta0 rows (per vertex, over edges) and delta1 rows (per face).

    Vertex labels may be arbitrary hashables (the Klein fixture uses
    coordinate tuples); rows are indexed by vertex position."""
    vertex_position = {vid: i for i, vid in enumerate(fixture.vertices)}
    index = {edge: j for j, edge in enumerate(fixture.edges)}
    delta0 = [0] * len(fixture.vertices)
    for j, edge in enumerate(fixture.edges):
        for vid in edge:
            delta0[vertex_position[vid]] |= 1 << j
    delta1 = []
    for face in fixture.triangles:
        row = 0
        for a, b in combinations(face, 2):
            row |= 1 << index[tuple(sorted((a, b)))]
        delta1.append(row)
    return delta0, delta1


def _vertex_link_orders(fixture) -> dict[int, tuple[int, ...]]:
    """The cyclic neighbour order at every vertex (walk the link circle)."""
    link: dict[int, dict[int, set[int]]] = {vid: {} for vid in fixture.vertices}
    for face in fixture.triangles:
        for vid in face:
            others = [x for x in face if x != vid]
            table = link[vid]
            for a, b in combinations(others, 2):
                table.setdefault(a, set()).add(b)
                table.setdefault(b, set()).add(a)
    orders: dict[int, tuple[int, ...]] = {}
    for vid, table in link.items():
        start = min(table)
        walk = [start]
        previous, current = None, start
        while True:
            following = min(x for x in table[current] if x != previous)
            if following == start:
                break
            walk.append(following)
            previous, current = current, following
            if len(walk) > len(table):
                raise GaugeLatticeError(
                    f"the link of vertex {vid} did not close into a circle"
                )
        if len(walk) != len(table):
            raise GaugeLatticeError(f"the link of vertex {vid} is not a circle")
        orders[vid] = tuple(walk)
    return orders


# ---------------------------------------------------------------------------
# P2: the gauge hierarchy
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class GaugeHierarchyRecord:
    """The discrete-gauge hierarchy on one surface, all fields re-measured.

    ``quotient_reps`` are ``b*b`` flat labellings (one per (cycle j,
    group coordinate g)), each a tuple of ``b`` edge bitmasks pairing
    to the unit label on witness cycle ``j`` and to zero on every
    other basis cycle (full pairing rows recorded).  Census fields are
    ``None`` when the flat space exceeds 2^20.  ``degenerate`` marks
    the trivial-group row (S^2), where the G-valued labelling space is
    a single point."""

    surface_name: str
    b: int
    v: int
    e: int
    f: int
    dim_potentials: int
    dim_b1: int
    dim_z1: int
    quotient_dim: int
    delta1_rank: int
    quotient_reps: tuple[tuple[int, ...], ...]
    witness_names: tuple[str, ...]
    witness_values: tuple[int, ...]
    rep_pairings: tuple[tuple[int, ...], ...]
    census_total: int | None
    census_exact: int | None
    census_orbits: int | None
    census_orbit_size: int | None
    degenerate: bool

    def verifies(self, fixture, certificate) -> bool:
        fresh = gauge_hierarchy(fixture, certificate)
        return (
            fresh.surface_name == self.surface_name
            and fresh.b == self.b
            and fresh.v == self.v
            and fresh.e == self.e
            and fresh.f == self.f
            and fresh.dim_potentials == self.dim_potentials
            and fresh.dim_b1 == self.dim_b1
            and fresh.dim_z1 == self.dim_z1
            and fresh.quotient_dim == self.quotient_dim
            and fresh.delta1_rank == self.delta1_rank
            and fresh.quotient_reps == self.quotient_reps
            and fresh.witness_names == self.witness_names
            and fresh.witness_values == self.witness_values
            and fresh.rep_pairings == self.rep_pairings
            and fresh.census_total == self.census_total
            and fresh.census_exact == self.census_exact
            and fresh.census_orbits == self.census_orbits
            and fresh.census_orbit_size == self.census_orbit_size
            and fresh.degenerate == self.degenerate
        )


def gauge_hierarchy(fixture, certificate) -> GaugeHierarchyRecord:
    """Build the hierarchy certificate from a frozen homology certificate."""
    b = len(certificate.basis_cycles)
    v, e, f = len(fixture.vertices), len(fixture.edges), len(fixture.triangles)
    delta0, delta1 = _coboundary_rows(fixture)

    if b == 0:
        # S^2: G is trivial, so every G-valued labelling is the zero map
        # and the hierarchy is a point.  No screen is asserted about the
        # scalar flat space (it is three dimensional and purely exact).
        return GaugeHierarchyRecord(
            surface_name=fixture.name,
            b=0,
            v=v,
            e=e,
            f=f,
            dim_potentials=0,
            dim_b1=0,
            dim_z1=0,
            quotient_dim=0,
            delta1_rank=_rank(delta1),
            quotient_reps=(),
            witness_names=(),
            witness_values=(),
            rep_pairings=(),
            census_total=1,
            census_exact=1,
            census_orbits=1,
            census_orbit_size=1,
            degenerate=True,
        )

    scalar_kernel = _kernel_basis(delta1, e)
    if len(scalar_kernel) != b + v - 1:
        raise GaugeLatticeError(
            f"{fixture.name}: dim Z^1 = {len(scalar_kernel)}, the cited UCT "
            f"value is (b+V-1) = {b + v - 1}"
        )
    z_pivots = _rref_with_record(scalar_kernel)

    # containment im(delta0) <= ker(delta1): the composition delta1.delta0
    # vanishes, measured row by row (face dot edge parity)
    for row in delta0:
        for face in delta1:
            if bin(face & row).count("1") % 2:
                raise GaugeLatticeError(
                    f"{fixture.name}: im delta0 is not inside ker delta1"
                )

    # the scalar pairing matrix between the kernel basis and the cycle basis
    cycle_masks = []
    for _, vector in certificate.basis_cycles:
        mask = 0
        for j, bit in enumerate(vector):
            if bit:
                mask |= 1 << j
        cycle_masks.append(mask)
    pairing = [
        [bin(phi & z).count("1") % 2 for z in cycle_masks] for phi in scalar_kernel
    ]
    if _rank([sum(row[j] << j for j in range(b)) for row in pairing]) != b:
        raise GaugeLatticeError(
            f"{fixture.name}: the labelling-to-Hom(H_1,G) map is not "
            "surjective (the cited duality line failed to measure)"
        )

    # pick b independent kernel rows and invert the small pairing system
    chosen: list[int] = []
    row_pivots: dict[int, int] = {}
    for k, row in enumerate(pairing):
        current = sum(row[j] << j for j in range(b))
        while current:
            p = (current & -current).bit_length() - 1
            if p not in row_pivots:
                row_pivots[p] = current
                chosen.append(k)
                current = 0
                break
            current ^= row_pivots[p]
    if len(chosen) != b:
        raise GaugeLatticeError("the independent-row selection lost rank")
    chosen.sort()
    small = [[pairing[k][j] for j in range(b)] for k in chosen]

    quotient_reps: list[tuple[int, ...]] = []
    witness_names: list[str] = []
    witness_values: list[int] = []
    rep_pairings: list[tuple[int, ...]] = []
    rep_coordinates: list[int] = []
    for g in range(b):
        for j0 in range(b):
            unit = [1 if j == j0 else 0 for j in range(b)]
            # lambda = sum_i c_i phi_{chosen[i]} pairs with z_j as
            # sum_i c_i small[i][j], so the system is M^T . c = unit
            coeffs = _solve_square(
                [[small[i][j] for i in range(b)] for j in range(b)], unit
            )
            mask = 0
            coordinate = 0
            for i, c in enumerate(coeffs):
                if c:
                    mask ^= scalar_kernel[chosen[i]]
                    coordinate |= 1 << chosen[i]
            rep = tuple(mask if coord == g else 0 for coord in range(b))
            for coord_mask in rep:
                if any(bin(face & coord_mask).count("1") % 2 for face in delta1):
                    raise GaugeLatticeError(
                        f"{fixture.name}: a quotient representative is not flat"
                    )
            pairings = []
            for z in cycle_masks:
                value = 0
                for coord, coord_mask in enumerate(rep):
                    if bin(coord_mask & z).count("1") % 2:
                        value |= 1 << coord
                pairings.append(value)
            if pairings[j0] != (1 << g):
                raise GaugeLatticeError(
                    f"{fixture.name}: the witness pairing of rep ({j0},{g}) "
                    "is not the unit label"
                )
            quotient_reps.append(rep)
            witness_names.append(certificate.basis_cycles[j0][0])
            witness_values.append(1 << g)
            rep_pairings.append(tuple(pairings))
            rep_coordinates.append(coordinate << (g * len(scalar_kernel)))

    # the exhaustive census where the flat space is at most 2^20
    census_total = census_exact = census_orbits = census_orbit_size = None
    total_dim = b * len(scalar_kernel)
    if total_dim <= 20:
        g_b1_rows: list[int] = []
        for row in delta0:
            _, record = _reduce_recorded(z_pivots, row)  # containment proven above
            for g in range(b):
                g_b1_rows.append(record << (g * len(scalar_kernel)))
        g_b1_pivots = _rref(g_b1_rows)
        if len(g_b1_pivots) != (v - 1) * b:
            raise GaugeLatticeError(
                f"{fixture.name}: dim B^1 = {len(g_b1_pivots)}, expected "
                f"{(v - 1) * b}"
            )
        exact = 0
        residuals: set[int] = set()
        for combo in range(1 << total_dim):
            residual = _coset_residual(g_b1_pivots, combo)
            residuals.add(residual)
            if not residual:
                exact += 1
        census_total = 1 << total_dim
        census_exact = exact
        census_orbits = len(residuals)
        census_orbit_size = 1 << ((v - 1) * b)
        if census_orbits != 1 << (b * b):
            raise GaugeLatticeError(
                f"{fixture.name}: the census found {census_orbits} gauge "
                f"orbits, the cited UCT value is {1 << (b * b)}"
            )
        rep_res = [_coset_residual(g_b1_pivots, c) for c in rep_coordinates]
        if 0 in rep_res or len(set(rep_res)) != b * b:
            raise GaugeLatticeError(
                f"{fixture.name}: the quotient representatives do not occupy "
                "distinct nonzero gauge orbits"
            )
        for combo in range(1, 1 << (b * b)):
            combined = 0
            for index, res in enumerate(rep_res):
                if (combo >> index) & 1:
                    combined ^= res
            if not _coset_residual(g_b1_pivots, combined):
                raise GaugeLatticeError(
                    f"{fixture.name}: a nonempty combination of quotient "
                    "representatives is exact (the reps are dependent in the "
                    "quotient)"
                )
        if census_total != census_exact + census_orbit_size * (census_orbits - 1):
            raise GaugeLatticeError(
                f"{fixture.name}: the census orbit sizes are not uniform"
            )

    return GaugeHierarchyRecord(
        surface_name=fixture.name,
        b=b,
        v=v,
        e=e,
        f=f,
        dim_potentials=v * b,
        dim_b1=(v - 1) * b,
        dim_z1=(b + v - 1) * b,
        quotient_dim=b * b,
        delta1_rank=_rank(delta1),
        quotient_reps=tuple(quotient_reps),
        witness_names=tuple(witness_names),
        witness_values=tuple(witness_values),
        rep_pairings=tuple(rep_pairings),
        census_total=census_total,
        census_exact=census_exact,
        census_orbits=census_orbits,
        census_orbit_size=census_orbit_size,
        degenerate=False,
    )


# ---------------------------------------------------------------------------
# P5a: the realizability census on the grid torus
# ---------------------------------------------------------------------------


def _canonical_class(p: int, q: int) -> tuple[int, int]:
    """Identify (p,q) with -(p,q); keep the lexicographically larger sign."""
    return (p, q) if (p, q) >= (-p, -q) else (-p, -q)


def _winding(n: int, edges: Sequence[tuple[int, int]]) -> tuple[int, int]:
    """The integral winding class of a cycle, by walking every loop.

    A cycle (boundary zero) is a disjoint union of closed loops; each
    loop is walked from its smallest unvisited vertex taking the
    smaller neighbour first, and the covering displacements are
    summed IN GRID STEPS.  A closed walk returns to its start vertex,
    so the total is divisible by n componentwise; dividing by n gives
    the winding in H_1(T^2; Z) = Z^2 units (one column loop is one
    winding, not n).  The result is independent of the walk choices
    up to the global sign, which ``_canonical_class`` then fixes."""
    adjacency: dict[int, list[int]] = {}
    for a, b in edges:
        adjacency.setdefault(a, []).append(b)
        adjacency.setdefault(b, []).append(a)
    total_p = total_q = 0
    visited: set[int] = set()
    for start in sorted(adjacency):
        if start in visited:
            continue
        previous, current = None, start
        loop_p = loop_q = 0
        while True:
            visited.add(current)
            following = min(x for x in adjacency[current] if x != previous)
            iu, ju = current % n, current // n
            iv, jv = following % n, following // n
            di = iv - iu if abs(iv - iu) <= 1 else (1 if iv < iu else -1)
            dj = jv - ju if abs(jv - ju) <= 1 else (1 if jv < ju else -1)
            loop_p += di
            loop_q += dj
            previous, current = current, following
            if current == start:
                break
        total_p += loop_p
        total_q += loop_q
    if total_p % n or total_q % n:
        raise GaugeLatticeError(
            f"a closed walk displaced ({total_p % n}, {total_q % n}) mod n; "
            "the winding engine is inconsistent with the fixture"
        )
    return total_p // n, total_q // n


@dataclass(frozen=True)
class ClassRow:
    """One winding class in the realizability census."""

    cls: tuple[int, int]
    cycle_count: int
    simple_count: int
    min_length: int | None
    max_length: int | None
    first_simple: tuple[tuple[int, int], ...] | None


@dataclass(frozen=True)
class RealizabilityCensus:
    """All 2^(E-V+1) - 1 nonzero cycles of the grid torus, counted.

    ``class_rows`` covers the DEGREE-REGULAR universe (every vertex of
    degree 0 or 2 -- disjoint unions of loops, where the winding walk
    is defined), sorted by class; ``mixed_degree_cycles`` counts the
    rest honestly (some vertex of degree 4; the walk engine is
    undefined there and no claim is made).  ``simple_repertoires``
    holds up to 24 sorted simple representatives per realized class
    (the transverse-pair search space); ``f2_check_cycles`` is the
    ENTIRE degree-regular universe as (edges, (p, q)) pairs whose
    F_2 classes the frozen Work-2-2 engine re-derives in the
    experiment."""

    n: int
    v: int
    e: int
    cycle_space_dim: int
    class_rows: tuple[ClassRow, ...]
    total_cycles: int
    mixed_degree_cycles: int
    simple_total: int
    realized_classes: tuple[tuple[int, int], ...]
    unrealized_box: tuple[tuple[int, int], ...]
    simple_repertoires: tuple[tuple[tuple[tuple[int, int], ...], ...], ...]
    f2_check_cycles: tuple[tuple[tuple[int, int], tuple[int, int]], ...]

    def verifies(self, fixture) -> bool:
        fresh = realizability_census(self.n, fixture)
        return self == fresh


def realizability_census(n: int, fixture) -> RealizabilityCensus:
    """The exhaustive cycle census of the n x n grid torus fixture."""
    e = len(fixture.edges)
    v = len(fixture.vertices)
    edge_boundary = [0] * e
    for j, edge in enumerate(fixture.edges):
        for vid in edge:
            edge_boundary[j] |= 1 << vid
    kernel = _kernel_basis(edge_boundary, e)
    dim = len(kernel)
    if dim != e - v + 1:
        raise GaugeLatticeError("the cycle-space dimension identity failed")
    delta0, _ = _coboundary_rows(fixture)

    stats: dict[tuple[int, int], dict[str, object]] = {}
    repertoires: dict[tuple[int, int], list[tuple[tuple[int, int], ...]]] = {}
    total = 0
    mixed = 0
    regular = 0
    simple_total = 0
    sample: list[tuple[tuple[tuple[int, int], ...], tuple[int, int]]] = []
    for combo in range(1, 1 << dim):
        mask = 0
        for k in range(dim):
            if (combo >> k) & 1:
                mask ^= kernel[k]
        total += 1
        degrees_two = True
        for vertex_row in delta0:
            degree = bin(mask & vertex_row).count("1")
            if degree not in (0, 2):
                degrees_two = False
                break
        if not degrees_two:
            mixed += 1
            continue
        regular += 1
        edges = [fixture.edges[j] for j in range(e) if (mask >> j) & 1]
        support = {x for edge in edges for x in edge}
        adjacency: dict[int, list[int]] = {}
        for a, b in edges:
            adjacency.setdefault(a, []).append(b)
            adjacency.setdefault(b, []).append(a)
        seen: set[int] = set()
        stack = [min(support)]
        while stack:
            node = stack.pop()
            if node in seen:
                continue
            seen.add(node)
            stack.extend(x for x in adjacency[node] if x not in seen)
        cls = _canonical_class(*_winding(n, edges))
        row = stats.setdefault(
            cls, {"count": 0, "simple": 0, "min": None, "max": None, "first": None}
        )
        row["count"] = row["count"] + 1
        edge_tuple = tuple(sorted(edges))
        sample.append((edge_tuple, cls))
        if seen != support:
            continue
        simple_total += 1
        row["simple"] = row["simple"] + 1
        length = len(edges)
        if row["min"] is None or length < row["min"]:
            row["min"] = length
        if row["max"] is None or length > row["max"]:
            row["max"] = length
        edge_tuple = tuple(sorted(edges))
        repertoire = repertoires.setdefault(cls, [])
        if len(repertoire) < 24:
            repertoire.append(edge_tuple)
        if row["first"] is None or edge_tuple < row["first"]:
            row["first"] = edge_tuple
    rows: list[ClassRow] = []
    for cls in sorted(stats):
        row = stats[cls]
        essential = cls != (0, 0)
        if essential and _gcd(abs(cls[0]), abs(cls[1])) != 1 and row["simple"]:
            raise GaugeLatticeError(
                f"class {cls}: a simple cycle in an imprimitive essential "
                "class (the cited classical screen failed)"
            )
        rows.append(
            ClassRow(
                cls=cls,
                cycle_count=row["count"],
                simple_count=row["simple"],
                min_length=row["min"],
                max_length=row["max"],
                first_simple=row["first"],
            )
        )
    for repertoire in repertoires.values():
        repertoire.sort()
    if mixed + regular != total:
        raise GaugeLatticeError("the census universe split does not add up")
    realized = tuple(row.cls for row in rows if row.simple_count)
    box_primitives = [
        _canonical_class(p, q)
        for p in range(-n, n + 1)
        for q in range(-n, n + 1)
        if _gcd(abs(p), abs(q)) == 1
    ]
    realized_set = set(realized)
    unrealized = tuple(
        c for c in sorted(set(box_primitives)) if c not in realized_set
    )
    return RealizabilityCensus(
        n=n,
        v=v,
        e=e,
        cycle_space_dim=dim,
        class_rows=tuple(rows),
        total_cycles=total,
        mixed_degree_cycles=mixed,
        simple_total=simple_total,
        realized_classes=realized,
        unrealized_box=unrealized,
        simple_repertoires=tuple(
            tuple(repertoires.get(row.cls, ())) for row in rows if row.simple_count
        ),
        f2_check_cycles=tuple(sample),
    )


# ---------------------------------------------------------------------------
# P5b: mesh-honest crossing counts (the alternation test)
# ---------------------------------------------------------------------------


def crossing_count(
    orders: dict[int, tuple[int, ...]],
    z_edges: Sequence[tuple[int, int]],
    w_edges: Sequence[tuple[int, int]],
) -> tuple[int, int, int]:
    """(alternation parity, naive shared-vertex parity, shared vertices).

    The transversality guard: edge-disjoint cycles only.  At every
    shared vertex the two cycles cross iff their edge pairs interleave
    in the cyclic link order."""
    z_edge_set = {tuple(sorted(e)) for e in z_edges}
    w_edge_set = {tuple(sorted(e)) for e in w_edges}
    if z_edge_set & w_edge_set:
        raise GaugeLatticeError(
            "the alternation counter requires edge-disjoint cycles"
        )
    z_at: dict[int, list[tuple[int, int]]] = {}
    w_at: dict[int, list[tuple[int, int]]] = {}
    for edge in z_edge_set:
        for vid in edge:
            z_at.setdefault(vid, []).append(edge)
    for edge in w_edge_set:
        for vid in edge:
            w_at.setdefault(vid, []).append(edge)
    crossings = 0
    shared = 0
    for vid in sorted(set(z_at) & set(w_at)):
        shared += 1
        order = orders[vid]
        position = {neighbour: i for i, neighbour in enumerate(order)}
        z_ends = sorted(
            position[other] for edge in z_at[vid] for other in edge if other != vid
        )
        w_ends = sorted(
            position[other] for edge in w_at[vid] for other in edge if other != vid
        )
        p1, p2 = z_ends
        q1, q2 = w_ends
        size = len(order)
        arc = (p2 - p1) % size
        if (((q1 - p1) % size) < arc) != (((q2 - p1) % size) < arc):
            crossings += 1
    return crossings % 2, shared % 2, shared


@dataclass(frozen=True)
class CrossingEntry:
    """One measured class pair: the alternation parity vs the determinant."""

    cls_a: tuple[int, int]
    cls_b: tuple[int, int]
    found: bool
    alternation_parity: int | None
    naive_parity: int | None
    shared_vertices: int | None
    determinant_parity: int
    z_length: int | None
    w_length: int | None


@dataclass(frozen=True)
class CrossingTableRecord:
    """The full crossing table over realized classes, with honest failures."""

    entries: tuple[CrossingEntry, ...]
    tangency_pairs: tuple[tuple[tuple[int, int], tuple[int, int]], ...]
    unimodular_pairs: tuple[tuple[tuple[int, int], tuple[int, int]], ...]
    failed_pairs: tuple[tuple[tuple[int, int], tuple[int, int]], ...]

    def verifies(self, census: RealizabilityCensus, orders) -> bool:
        return self == crossing_table_from(census, orders)


def crossing_table_from(
    census: RealizabilityCensus,
    orders: dict[int, tuple[int, ...]] | None = None,
) -> CrossingTableRecord:
    """Measure crossings between transverse simple representatives.

    ``orders`` may be supplied by callers that already built the link
    orders of the census fixture; otherwise it must be given (the
    census fixture is rebuilt by the caller)."""
    if orders is None:
        raise GaugeLatticeError("the crossing table needs the link orders")
    repertoires = {
        cls: list(reps)
        for cls, reps in zip(census.realized_classes, census.simple_repertoires)
    }
    entries: list[CrossingEntry] = []
    tangencies: list[tuple[tuple[int, int], tuple[int, int]]] = []
    unimodular: list[tuple[tuple[int, int], tuple[int, int]]] = []
    failed: list[tuple[tuple[int, int], tuple[int, int]]] = []
    for a, b in combinations(sorted(repertoires), 2):
        p, q = a
        r, s = b
        det = (p * s - q * r) % 2
        found_pair = None
        for z in repertoires[a]:
            z_set = {tuple(sorted(e)) for e in z}
            for w in repertoires[b]:
                if not (z_set & {tuple(sorted(e)) for e in w}):
                    found_pair = (z, w)
                    break
            if found_pair:
                break
        if found_pair is None:
            failed.append((a, b))
            entries.append(
                CrossingEntry(
                    cls_a=a,
                    cls_b=b,
                    found=False,
                    alternation_parity=None,
                    naive_parity=None,
                    shared_vertices=None,
                    determinant_parity=det,
                    z_length=None,
                    w_length=None,
                )
            )
            continue
        z, w = found_pair
        parity, naive, shared = crossing_count(orders, z, w)
        if parity != det:
            raise GaugeLatticeError(
                f"classes {a} x {b}: the measured alternation parity {parity} "
                f"disagrees with the cited determinant parity {det}"
            )
        if naive != parity:
            tangencies.append((a, b))
        entries.append(
            CrossingEntry(
                cls_a=a,
                cls_b=b,
                found=True,
                alternation_parity=parity,
                naive_parity=naive,
                shared_vertices=shared,
                determinant_parity=det,
                z_length=len(z),
                w_length=len(w),
            )
        )
        if abs(p * s - q * r) == 1:
            unimodular.append((a, b))
    return CrossingTableRecord(
        entries=tuple(entries),
        tangency_pairs=tuple(tangencies),
        unimodular_pairs=tuple(unimodular),
        failed_pairs=tuple(failed),
    )


# ---------------------------------------------------------------------------
# P5c: the lattice box (Work-2-2 convention)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class LatticeBoxRecord:
    """Primitive vectors in [-3,3]^2, unimodular pairs, and lifts."""

    bound: int
    primitive_count: int
    unimodular_count: int
    lifts: tuple[tuple[tuple[int, int], tuple[int, int], int], ...]

    def verifies(self) -> bool:
        return self == lattice_box(self.bound)


def lattice_box(bound: int = 3) -> LatticeBoxRecord:
    primitives = [
        (p, q)
        for p in range(-bound, bound + 1)
        for q in range(-bound, bound + 1)
        if _gcd(abs(p), abs(q)) == 1
    ]
    unimodular = [
        (a, b)
        for a, b in combinations(sorted(primitives), 2)
        if abs(a[0] * b[1] - a[1] * b[0]) == 1
    ]
    mod2_targets: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    for a, b in combinations(sorted(primitives), 2):
        first = (a[0] % 2, a[1] % 2)
        second = (b[0] % 2, b[1] % 2)
        if first != (0, 0) and second != (0, 0) and first != second:
            mod2_targets.add((min(first, second), max(first, second)))
    lifts: list[tuple[tuple[int, int], tuple[int, int], int]] = []
    for target in sorted(mod2_targets):
        witness = next(
            (
                (a, b, a[0] * b[1] - a[1] * b[0])
                for a, b in unimodular
                if (
                    min((a[0] % 2, a[1] % 2), (b[0] % 2, b[1] % 2)),
                    max((a[0] % 2, a[1] % 2), (b[0] % 2, b[1] % 2)),
                )
                == target
            ),
            None,
        )
        if witness is None:
            raise GaugeLatticeError(
                f"the mod-2 pair {target} does not lift to a unimodular "
                "integral pair inside the box"
            )
        lifts.append(witness)
    return LatticeBoxRecord(
        bound=bound,
        primitive_count=len(primitives),
        unimodular_count=len(unimodular),
        lifts=tuple(lifts),
    )


# ---------------------------------------------------------------------------
# P5d: the genus-2 symplectic cube
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SymplecticCubeRecord:
    """The Sigma_2 intersection form, measured and extended bilinearly.

    ``measured_offdiagonal`` is the alternation table of the four
    named cycles (diagonal entries are form values, flagged by
    ``diagonal_measured``); the 16x16 table is the bilinear extension;
    ``hyperbolic_pairs`` and ``symplectic_bases`` are counted from the
    measured form."""

    fixture_name: str
    cycle_names: tuple[str, ...]
    edge_disjoint: tuple[bool, ...]
    measured_offdiagonal: tuple[tuple[int, int, int], ...]
    form: tuple[tuple[int, ...], ...]
    bilinear_table: tuple[tuple[int, ...], ...]
    hyperbolic_pairs: int
    symplectic_bases: int
    diagonal_measured: bool

    def verifies(self, fixture, cycles) -> bool:
        return self == _build_cube(fixture, cycles)


def symplectic_cube(fixture, cycles) -> SymplecticCubeRecord:
    """Measure the named-cycle crossing table and extend it bilinearly."""
    return _build_cube(fixture, cycles)


def _build_cube(fixture, cycles) -> SymplecticCubeRecord:
    orders = _vertex_link_orders(fixture)
    names = tuple(name for name, _ in cycles)
    edge_sets = [{tuple(sorted(e)) for e in edges} for _, edges in cycles]
    k = len(cycles)
    disjoint: list[bool] = []
    for i, j in combinations(range(k), 2):
        shared = edge_sets[i] & edge_sets[j]
        if shared:
            raise GaugeLatticeError(
                f"{fixture.name}: named cycles {names[i]} and {names[j]} "
                "share an edge (the alternation counter is inapplicable)"
            )
        disjoint.append(True)
    offdiag: list[tuple[int, int, int]] = []
    form = [[0] * k for _ in range(k)]
    for i, j in combinations(range(k), 2):
        parity, _, _ = crossing_count(orders, cycles[i][1], cycles[j][1])
        form[i][j] = parity
        form[j][i] = parity
        offdiag.append((i, j, parity))
    dim = 1 << k

    def omega(x: int, y: int) -> int:
        value = 0
        for i in range(k):
            if (x >> i) & 1:
                row = form[i]
                for j in range(k):
                    if (y >> j) & 1:
                        value ^= row[j]
        return value

    table = tuple(tuple(omega(x, y) for y in range(dim)) for x in range(dim))
    if any(table[x][x] for x in range(dim)):
        raise GaugeLatticeError("the measured form is not alternating")
    for x in range(1, dim):
        if not any(table[x][y] for y in range(dim)):
            raise GaugeLatticeError("the measured form is degenerate")
    hyperbolic = sum(
        1 for x in range(1, dim) for y in range(x + 1, dim) if table[x][y]
    )
    bases = 0
    for v1 in range(1, dim):
        for v2 in range(1, dim):
            if v2 == v1 or omega(v1, v2) != 1:
                continue
            span12 = {0, v1, v2, v1 ^ v2}
            for v3 in range(1, dim):
                if v3 in span12 or omega(v1, v3) or omega(v2, v3):
                    continue
                for v4 in range(1, dim):
                    if v4 in span12 or v4 == v3:
                        continue
                    if omega(v1, v4) or omega(v2, v4):
                        continue
                    if omega(v3, v4) == 1:
                        bases += 1
    return SymplecticCubeRecord(
        fixture_name=fixture.name,
        cycle_names=names,
        edge_disjoint=tuple(disjoint),
        measured_offdiagonal=tuple(offdiag),
        form=tuple(tuple(row) for row in form),
        bilinear_table=table,
        hyperbolic_pairs=hyperbolic,
        symplectic_bases=bases,
        diagonal_measured=False,
    )


# ---------------------------------------------------------------------------
# the frozen fixture menu (Work-2-7 cert patterns, read-only)
# ---------------------------------------------------------------------------

FROZEN_BETTI: tuple[tuple[str, tuple[int, int, int]], ...] = (
    ("grid torus T^2 (3x3)", (1, 2, 1)),
    ("RP^2 (icosahedral quotient)", (1, 1, 1)),
    ("sphere boundary (tetrahedron)", (1, 0, 1)),
    ("Klein bottle (3x3 half-flip grid)", (1, 2, 1)),
    ("Sigma_2 (connected sum of two n=3 grid tori)", (1, 4, 1)),
)


def surface_menu() -> tuple[tuple[object, object], ...]:
    """The five frozen surfaces with their frozen homology certificates."""
    torus = hl.torus_grid(3)
    cert_t = hl.certify_homology_f2(
        torus, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))]
    )
    rp2 = hl.rp2_minimal()
    cert_r = hl.certify_homology_f2(rp2, [("a", ac.first_nonbounding_cycle(rp2)[0])])
    sphere = ac.sphere_boundary()
    cert_s = hl.certify_homology_f2(sphere, [])
    klein = ac.klein_bottle(3)
    cert_k = hl.certify_homology_f2(
        klein,
        [("a", ac.klein_row_loop(3)), ("b", ac.klein_column_loop(3, 3))],
    )
    sigma2, _, cycles = ac.genus_two_surface(3)
    cert_g = hl.certify_homology_f2(sigma2, list(cycles))
    for cert, expected in (
        (cert_t, (1, 2, 1)),
        (cert_r, (1, 1, 1)),
        (cert_s, (1, 0, 1)),
        (cert_k, (1, 2, 1)),
        (cert_g, (1, 4, 1)),
    ):
        if cert.betti != expected:
            raise GaugeLatticeError(
                f"a frozen fixture drifted: betti {cert.betti}, expected "
                f"{expected}"
            )
    return (
        (torus, cert_t),
        (rp2, cert_r),
        (sphere, cert_s),
        (klein, cert_k),
        (sigma2, cert_g),
    )


def sigma2_named_cycles() -> tuple[tuple[str, tuple[tuple[int, int], ...]], ...]:
    """The four named Sigma_2 cycles (a1, b1, a2, b2), frozen source."""
    _, _, cycles = ac.genus_two_surface(3)
    return tuple((name, tuple(edges)) for name, edges in cycles)


def gauge_lattice_table() -> dict[str, object]:
    """Every certificate of this module, in one deterministic pass."""
    menu = surface_menu()
    hierarchies = tuple(gauge_hierarchy(fx, cert) for fx, cert in menu)
    torus, _ = menu[0]
    census = realizability_census(3, torus)
    crossings = crossing_table_from(census, _vertex_link_orders(torus))
    box = lattice_box(3)
    sigma2, _ = menu[4]
    cube = symplectic_cube(sigma2, list(sigma2_named_cycles()))
    return {
        "hierarchies": hierarchies,
        "census": census,
        "crossings": crossings,
        "box": box,
        "cube": cube,
    }
