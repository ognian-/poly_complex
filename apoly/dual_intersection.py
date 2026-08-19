"""The dual-cell intersection ring of a closed surface (lineage 2, Work
2-13; charter path P12, first step).

Work 2-8 built the barycentric dual complex ``K^vee`` of a closed mesh
with *point-incidence certificates* and *evaluation as transverse
intersection* (the pairing), and its nonclaims explicitly deferred "the
multiplication algebra on K^vee (path P12)".  This module builds that
algebra on closed surfaces, literally:

* **representatives** — a 1-cocycle ``c`` transports to the dual cycle
  ``c^vee = sum_{c(e)=1} D(e)``: the union of dual arcs, i.e. the sd
  *spokes* ``{b(e), b(t)}`` over the support edges and their incident
  triangles (closedness is the cocycle screen, measured);
* **normal position** — two dual cycles share an sd edge exactly when
  their cocycles share a support edge (the whole arc ``D(e)``); the
  shared arcs of ONE side are rerouted through the vertex side:
  spokes ``{b(e), b(t)}`` replaced by longs ``{b(min e), b(t)}``.  The
  rerouting is a boundary sum: an explicit 2-chain ``W`` (the sd
  triangles ``(b(min e), b(e), b(t))`` of the shared arcs) with
  ``d W = straight + pushed`` is CONSTRUCTED and screen-checked -- the
  two representatives are homologous by measured witness, not by claim.
  After the push the two cycles are provably edge-disjoint (spokes vs
  longs are disjoint sd edge types);
* **multiplication** — the crossing count at each shared sd vertex:
  both cycles pass with degree exactly 2 (screen), their two
  neighbor-pairs are read on the cyclic vertex link (the rotation
  system, walked from the sd triangles), and the vertex contributes a
  crossing iff the pairs INTERLEAVE on that circle -- the literal
  transverse-intersection count of two graph cycles on a surface.  The
  pairing value ``alpha x beta`` is the parity of the total.

The certificate: on every fixture of the frozen closed-surface library
(grid torus, minimal RP^2, Klein bottle, the Work-2-9 Heegaard torus),
for EVERY pair of canonical H^1 classes (including self-pairs, where
ALL arcs are pushed -- the odd intersection form of RP^2 and the Klein
bottle's odd class appear as measured odd crossing counts), the
crossing parity equals the Alexander-Whitney cup value
``<alpha smile beta, [F]>`` of the frozen Work-2-7 ring, entrywise on
the whole multiplication table.  Stability is measured, not assumed:
the opposite routing (push through the greatest-vertex side), the role
swap (push the other side), and cocycle perturbations ``c + delta f``
all leave every parity unchanged.

Citations (never re-proved): Poincare duality -- the cup pairing
equals the intersection pairing of Poincare duals, and the dual-cell
transport realizes the dual class (the matrix-level identity was
measured in Work 2-8); the Alexander-Whitney cup at cochain level
(the frozen engine); mod-2 intersection of graph cycles on a surface
as the rotation-system interleaving count (the fat-graph convention).
What is MEASURED here: every crossing, every witness boundary, every
stability check, and the table agreement itself.

Nonclaims (enforced fail-closed): closed surfaces only (the rotation
system needs circular links); F_2 only; no K^vee multiplication in
dimension 3 (the 3-manifold mesh stays out of scope); no integral or
framed refinements (self-crossing parities are the F_2 shadow of the
framing data, uninterpreted); no claim that the crossing convention is
unique -- it is canonical (least-vertex routing, lex basis from the
frozen ring) and validated, nothing more.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Sequence

from apoly import algebra_comparison as ac
from apoly import dual_complex as dc
from apoly import homology_labels as hl


__all__ = [
    "DualIntersectionError",
    "SdSurface",
    "straight_dual_cycle",
    "pushed_dual_cycle",
    "boundary_witness",
    "interleaved_crossing_count",
    "CrossingCount",
    "CrossingPairRecord",
    "CrossingRingRecord",
    "crossing_ring",
    "dual_intersection_table",
]


class DualIntersectionError(ValueError):
    """Fail-closed error for the dual-cell intersection ring."""


# ---------------------------------------------------------------------------
# The subdivided surface with its rotation system
# ---------------------------------------------------------------------------


class SdSurface:
    """The once-barycentrically-subdivided closed surface, with lazy
    link rotations (each cached as it is first needed).

    ``fixture`` is the primal closed surface (screened); ``index`` maps
    a primal simplex to its barycentre = sd vertex id (the frozen
    family indexing, lexicographic).
    """

    def __init__(self, fixture: hl.SimplicialSurfaceFixture) -> None:
        if not fixture.is_closed_surface() or not fixture.all_links_circles():
            raise DualIntersectionError(
                f"{fixture.name} is not a closed surface (rotation system undefined)"
            )
        self.fixture = fixture
        self._family = dc.family_from_surface(fixture)
        self.sd = dc.sd_surface_fixture(fixture)
        self._rotations: dict[int, tuple[int, ...]] = {}
        self._edge_triangles: dict[tuple[int, int], tuple[tuple[int, int, int], ...]] = {}
        for triangle in fixture.triangles:
            for edge in (
                (triangle[0], triangle[1]),
                (triangle[1], triangle[2]),
                (triangle[0], triangle[2]),
            ):
                self._edge_triangles.setdefault(edge, []).append(triangle)
        self._edge_triangles = {
            e: tuple(t) for e, t in sorted(self._edge_triangles.items())
        }
        for edge, triangles in self._edge_triangles.items():
            if len(triangles) != 2:
                raise DualIntersectionError(
                    f"edge {edge} lies in {len(triangles)} triangles (not closed)"
                )

    def index(self, simplex: tuple[int, ...]) -> int:
        return self._family.index_of(tuple(sorted(simplex)))

    def edge_triangles(self, edge: tuple[int, int]) -> tuple[tuple[int, int, int], ...]:
        return self._edge_triangles[tuple(sorted(edge))]

    def link_rotation(self, vertex: int) -> tuple[int, ...]:
        """The cyclic order of the sd neighbors of ``vertex`` (link walk).

        Fail-closed if the link is not a circle.
        """
        cached = self._rotations.get(vertex)
        if cached is not None:
            return cached
        adjacency: dict[int, set[int]] = {}
        for (a, b, c) in self.sd.triangles:
            for u, w, y in ((a, b, c), (b, c, a), (c, a, b)):
                if w == vertex:
                    adjacency.setdefault(u, set()).add(y)
                    adjacency.setdefault(y, set()).add(u)
        if not adjacency:
            raise DualIntersectionError(f"sd vertex {vertex} has no link")
        if any(len(ns) != 2 for ns in adjacency.values()):
            raise DualIntersectionError(
                f"the link of sd vertex {vertex} is not a circle"
            )
        start = min(adjacency)
        order = [start]
        previous: Optional[int] = None
        current = start
        while True:
            candidates = adjacency[current] - ({previous} if previous is not None else set())
            nxt = next(iter(candidates)) if len(candidates) == 1 else min(candidates)
            if nxt == start:
                break
            order.append(nxt)
            previous, current = current, nxt
        if len(order) != len(adjacency):
            raise DualIntersectionError(
                f"the link walk at sd vertex {vertex} did not close as one circle"
            )
        rotation = tuple(order)
        self._rotations[vertex] = rotation
        return rotation

    # -- cycle utilities -----------------------------------------------------
    def is_cycle(self, cycle: frozenset[tuple[int, int]]) -> bool:
        degrees: dict[int, int] = {}
        for a, b in cycle:
            degrees[a] = degrees.get(a, 0) + 1
            degrees[b] = degrees.get(b, 0) + 1
        return all(value % 2 == 0 for value in degrees.values())

    def cycle_neighbors(self, cycle: frozenset[tuple[int, int]], vertex: int) -> tuple[int, ...]:
        return tuple(
            sorted({a for edge in cycle if vertex in edge for a in edge if a != vertex})
        )

    def degrees(self, cycle: frozenset[tuple[int, int]]) -> dict[int, int]:
        out: dict[int, int] = {}
        for a, b in cycle:
            out[a] = out.get(a, 0) + 1
            out[b] = out.get(b, 0) + 1
        return out


def _xor(cycle: frozenset[tuple[int, int]], edge: tuple[int, int]) -> frozenset:
    return cycle.symmetric_difference({edge})


def _is_cocycle(
    surface: SdSurface, cochain: Sequence[int]
) -> bool:
    fixture = surface.fixture
    if len(cochain) != len(fixture.edges):
        raise DualIntersectionError("cochain length mismatch")
    for triangle in fixture.triangles:
        pairs = (
            (triangle[0], triangle[1]),
            (triangle[1], triangle[2]),
            (triangle[0], triangle[2]),
        )
        total = sum(cochain[fixture.edges.index(e)] for e in pairs)
        if total % 2:
            return False
    return True


# ---------------------------------------------------------------------------
# Representatives: straight and pushed dual cycles
# ---------------------------------------------------------------------------


def straight_dual_cycle(
    surface: SdSurface, cochain: Sequence[int]
) -> frozenset[tuple[int, int]]:
    """``c^vee``: the union of dual arcs, as sd spokes ``{b(e), b(t)}``."""
    if not _is_cocycle(surface, cochain):
        raise DualIntersectionError("the support is not a cocycle (dual chain unclosed)")
    cycle: frozenset = frozenset()
    for position, edge in enumerate(surface.fixture.edges):
        if not cochain[position]:
            continue
        for triangle in surface.edge_triangles(edge):
            cycle = _xor(cycle, tuple(sorted((surface.index(edge), surface.index(triangle)))))
    if not surface.is_cycle(cycle):
        raise DualIntersectionError("the transported dual chain does not close")
    return cycle


def pushed_dual_cycle(
    surface: SdSurface,
    cochain: Sequence[int],
    shared_edges: frozenset[tuple[int, int]],
    side: str = "least",
) -> frozenset[tuple[int, int]]:
    """The normal-position representative: the arcs of ``shared_edges``
    rerouted through the vertex side (``b(min e)`` or ``b(max e)``).

    The rerouting is the boundary sum with the witness of
    :func:`boundary_witness`; the result is edge-disjoint from the
    straight dual cycle of ANY cocycle (longs vs spokes are disjoint
    sd edge types) -- screen-checked by the caller.
    """
    if side not in ("least", "greatest"):
        raise DualIntersectionError("side must be 'least' or 'greatest'")
    if not _is_cocycle(surface, cochain):
        raise DualIntersectionError("the support is not a cocycle")
    for edge in shared_edges:
        if tuple(sorted(edge)) not in set(surface.fixture.edges):
            raise DualIntersectionError(f"shared edge {edge} is not an edge of the fixture")
    cycle: frozenset = frozenset()
    for position, edge in enumerate(surface.fixture.edges):
        if not cochain[position]:
            continue
        rerouted = tuple(sorted(edge)) in shared_edges
        vertex = min(edge) if side == "least" else max(edge)
        for triangle in surface.edge_triangles(edge):
            if rerouted:
                cycle = _xor(
                    cycle, tuple(sorted((surface.index((vertex,)), surface.index(triangle))))
                )
            else:
                cycle = _xor(
                    cycle, tuple(sorted((surface.index(edge), surface.index(triangle))))
                )
    if not surface.is_cycle(cycle):
        raise DualIntersectionError("the pushed dual chain does not close")
    return cycle


def boundary_witness(
    surface: SdSurface,
    cochain: Sequence[int],
    shared_edges: frozenset[tuple[int, int]],
    side: str = "least",
) -> tuple[tuple[int, int, int], ...]:
    """The explicit sd 2-chain ``W`` with ``d W = straight + pushed``.

    ``W`` is the set of sd triangles ``(b(v), b(e), b(t))`` over the
    shared arcs and their incident triangles, ``v`` the routing side.
    Fail-closed unless the boundary identity holds exactly.
    """
    witness: set[tuple[int, int, int]] = set()
    for position, edge in enumerate(surface.fixture.edges):
        if not cochain[position] or tuple(sorted(edge)) not in shared_edges:
            continue
        vertex = min(edge) if side == "least" else max(edge)
        for triangle in surface.edge_triangles(edge):
            witness.add(
                tuple(
                    sorted(
                        (
                            surface.index((vertex,)),
                            surface.index(edge),
                            surface.index(triangle),
                        )
                    )
                )
            )
    # boundary of W in the sd surface
    parity: set[tuple[int, int]] = set()
    for triangle in witness:
        for pair in (
            (triangle[0], triangle[1]),
            (triangle[1], triangle[2]),
            (triangle[0], triangle[2]),
        ):
            key = tuple(sorted(pair))
            if key in parity:
                parity.remove(key)
            else:
                parity.add(key)
    straight = straight_dual_cycle(surface, cochain)
    pushed = pushed_dual_cycle(surface, cochain, shared_edges, side)
    if parity != set(straight) ^ set(pushed):
        raise DualIntersectionError(
            "the boundary witness failed: d W != straight + pushed"
        )
    return tuple(sorted(witness))


# ---------------------------------------------------------------------------
# Multiplication: interleaved crossings
# ---------------------------------------------------------------------------


def _interleave(rotation: tuple[int, ...], first: tuple[int, ...], second: tuple[int, ...]) -> int:
    """1 iff the two neighbor pairs alternate on the cyclic rotation."""
    position = {u: i for i, u in enumerate(rotation)}
    a1, a2 = first
    b1, b2 = second
    n = len(rotation)

    def strictly_between(p: int, q: int, r: int) -> bool:
        span = (q - p) % n
        return 0 < (r - p) % n < span

    return int(
        strictly_between(position[a1], position[a2], position[b1])
        ^ strictly_between(position[a1], position[a2], position[b2])
    )


@dataclass(frozen=True)
class CrossingCount:
    """The measured transverse-intersection count of two sd cycles."""

    total: int
    vertices: tuple[int, ...]
    shared_vertices: int

    @property
    def parity(self) -> int:
        return self.total % 2


def interleaved_crossing_count(
    surface: SdSurface,
    cycle_a: frozenset[tuple[int, int]],
    cycle_b: frozenset[tuple[int, int]],
) -> CrossingCount:
    """Count crossings: shared vertices, degree-2 both sides, interleave.

    Fail-closed: the two cycles must be edge-disjoint (transversality is
    literal here -- a shared sd edge is a shared arc, i.e. the very
    non-transversality the push removes), and at every shared vertex
    both must pass with degree exactly 2.
    """
    if cycle_a & cycle_b:
        raise DualIntersectionError(
            "the two dual cycles share an sd edge (non-transverse; push first)"
        )
    for cycle in (cycle_a, cycle_b):
        if not surface.is_cycle(cycle):
            raise DualIntersectionError("a cycle argument does not close")
    degrees_a = surface.degrees(cycle_a)
    degrees_b = surface.degrees(cycle_b)
    shared = sorted(set(degrees_a) & set(degrees_b))
    total = 0
    crossing_vertices: list[int] = []
    for vertex in shared:
        if degrees_a[vertex] != 2 or degrees_b[vertex] != 2:
            raise DualIntersectionError(
                f"sd vertex {vertex} carries degree {degrees_a[vertex]}/{degrees_b[vertex]}"
                " (not a simple crossing; reroute first)"
            )
        rotation = surface.link_rotation(vertex)
        neighbors_a = surface.cycle_neighbors(cycle_a, vertex)
        neighbors_b = surface.cycle_neighbors(cycle_b, vertex)
        if len(neighbors_a) != 2 or len(neighbors_b) != 2:
            raise DualIntersectionError(
                f"sd vertex {vertex}: neighbor extraction failed"
            )
        for u in neighbors_a + neighbors_b:
            if u not in rotation:
                raise DualIntersectionError(
                    f"sd vertex {vertex}: a cycle neighbor is not a link neighbor"
                )
        if _interleave(rotation, neighbors_a, neighbors_b):
            total += 1
            crossing_vertices.append(vertex)
    return CrossingCount(
        total=total,
        vertices=tuple(crossing_vertices),
        shared_vertices=len(shared),
    )


# ---------------------------------------------------------------------------
# Records with replay
# ---------------------------------------------------------------------------


def _shared_edges_of(
    surface: SdSurface,
    first: Sequence[int],
    second: Sequence[int],
) -> frozenset[tuple[int, int]]:
    return frozenset(
        edge
        for position, edge in enumerate(surface.fixture.edges)
        if first[position] and second[position]
    )


def _all_edges_of(surface: SdSurface, cochain: Sequence[int]) -> frozenset[tuple[int, int]]:
    return frozenset(
        edge for position, edge in enumerate(surface.fixture.edges) if cochain[position]
    )


@dataclass(frozen=True)
class CrossingPairRecord:
    """One measured pair: crossing parity == AW cup value, with the
    witness chain, the crossing vertices, and the stability replays."""

    fixture_name: str
    pair: tuple[int, int]
    routing: str
    shared_edge_count: int
    crossings: CrossingCount
    witness_size: int
    aw_value: int

    def verifies(self) -> bool:
        rebuilt = _rebuild_pair(self.fixture_name, self.pair)
        return (
            rebuilt.routing == self.routing
            and rebuilt.shared_edge_count == self.shared_edge_count
            and rebuilt.crossings == self.crossings
            and rebuilt.witness_size == self.witness_size
            and rebuilt.aw_value == self.aw_value
        )


def _measure_pair(
    surface: SdSurface,
    cocycles: Sequence[Sequence[int]],
    pair: tuple[int, int],
    routing: str = "least",
    perturbation: Optional[Sequence[int]] = None,
) -> tuple[CrossingPairRecord, int]:
    """Measure one pair (optionally on perturbed cocycles); returns the
    record and the raw parity (fail-closed: parity must equal AW)."""
    i, j = pair
    first = cocycles[i]
    second = cocycles[j]
    if perturbation is not None:
        second = _adjust_cocycle(surface, cocycles[j], perturbation)
    shared = _shared_edges_of(surface, first, second)
    straight = straight_dual_cycle(surface, first)
    pushed = pushed_dual_cycle(surface, second, shared, routing)
    count = interleaved_crossing_count(surface, straight, pushed)
    witness = boundary_witness(surface, second, shared, routing)
    aw_value = hl.fundamental_evaluation(
        hl.cup_aw(surface.fixture, first, second)
    )
    if count.parity != aw_value:
        raise DualIntersectionError(
            f"{surface.fixture.name} pair {pair}: crossing parity {count.parity} "
            f"!= AW value {aw_value} (the convention failed)"
        )
    record = CrossingPairRecord(
        fixture_name=surface.fixture.name,
        pair=pair,
        routing=routing,
        shared_edge_count=len(shared),
        crossings=count,
        witness_size=len(witness),
        aw_value=aw_value,
    )
    return record, count.parity


def _adjust_cocycle(
    surface: SdSurface, cochain: Sequence[int], vertex_bits: Sequence[int]
) -> list[int]:
    """``c + delta f`` for the 0-cochain ``f`` given as vertex bits."""
    fixture = surface.fixture
    adjusted = list(cochain)
    for position, (a, b) in enumerate(fixture.edges):
        bit = vertex_bits[fixture.vertices.index(a)] ^ vertex_bits[fixture.vertices.index(b)]
        adjusted[position] ^= bit
    if not _is_cocycle(surface, adjusted):
        raise DualIntersectionError("c + delta f is not a cocycle (impossible)")
    return adjusted


def _rebuild_pair(fixture_name: str, pair: tuple[int, int]) -> CrossingPairRecord:
    surface, cocycles, _ = _fixture_state(fixture_name)
    record, _ = _measure_pair(surface, cocycles, pair)
    return record


def _fixture_state(fixture_name: str):
    fixture, certificate = _load_fixture(fixture_name)
    ring = ac.cohomology_ring_f2(fixture, certificate)
    return SdSurface(fixture), list(ring.h1_cocycles), ring


def _load_fixture(fixture_name: str):
    if fixture_name == hl.torus_grid(3).name:
        fixture = hl.torus_grid(3)
        return fixture, hl.certify_homology_f2(
            fixture, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))]
        )
    if fixture_name == hl.rp2_minimal().name:
        fixture = hl.rp2_minimal()
        return fixture, hl.certify_homology_f2(
            fixture, [("x", ac.first_nonbounding_cycle(fixture)[0])]
        )
    if fixture_name == ac.klein_bottle(3).name:
        fixture = ac.klein_bottle(3)
        return fixture, hl.certify_homology_f2(
            fixture, [("a", ac.klein_row_loop(3)), ("b", ac.klein_column_loop(3))]
        )
    if fixture_name == "Sigma = dDelta^2 x dDelta^2 (Heegaard torus of the product sphere)":
        splitting = dc_product_splitting()
        return splitting.sigma, dc_sigma_certificate(splitting)
    raise DualIntersectionError(f"unknown fixture {fixture_name!r}")


def dc_product_splitting():
    from apoly import heegaard_data as hd

    return hd.heegaard_splitting()


def dc_sigma_certificate(splitting):
    from apoly import heegaard_data as hd

    return hd.sigma_homology_certificate(splitting)


@dataclass(frozen=True)
class CrossingRingRecord:
    """The full dual-cell intersection ring of one closed fixture.

    ``table`` is the crossing ring as an ungraded multiplication table
    in the frozen basis order (unit, canonical H^1 classes, top), built
    PURELY from crossing parities; ``table_aw`` is the frozen AW ring's
    table; equality is fail-closed.  Stability fields record the
    opposite routing, the role swap, and the cocycle-perturbation sweep
    (all must leave every parity unchanged).
    """

    fixture_name: str
    betti: tuple[int, ...]
    pairs: tuple[CrossingPairRecord, ...]
    table: tuple[tuple[tuple[int, ...], ...], ...]
    table_aw: tuple[tuple[tuple[int, ...], ...], ...]
    greatest_routing_parities: tuple[int, ...]
    role_swap_parities: tuple[int, ...]
    perturbation_count: int
    perturbation_parities: tuple[tuple[int, ...], ...]
    witness_total: int

    def verifies(self) -> bool:
        rebuilt = crossing_ring_by_name(self.fixture_name)
        return self == rebuilt


def _crossing_table(
    cocycles: Sequence[Sequence[int]],
    pair_records: dict[tuple[int, int], CrossingPairRecord],
    dimension: int,
) -> tuple[tuple[tuple[int, ...], ...], ...]:
    """The ungraded crossing-ring table in the frozen basis order."""
    b1 = len(cocycles)
    top = dimension - 1

    def unit_vector(k: int) -> tuple[int, ...]:
        return tuple(1 if i == k else 0 for i in range(dimension))

    zero = tuple(0 for _ in range(dimension))
    table: list[list[tuple[int, ...]]] = [[zero] * dimension for _ in range(dimension)]
    # the unit row/column: 1 . e_k = e_k
    for k in range(dimension):
        table[0][k] = unit_vector(k)
        table[k][0] = unit_vector(k)
    # H^1 x H^1: the crossing parity in the top coordinate
    for i in range(b1):
        for j in range(b1):
            entry = list(zero)
            entry[top] = pair_records[(min(i, j), max(i, j))].crossings.parity
            table[1 + i][1 + j] = tuple(entry)
    return tuple(tuple(row) for row in table)


def crossing_ring(
    fixture: hl.SimplicialSurfaceFixture,
    certificate: hl.F2HomologyCertificate,
    perturbation_limit: int = 512,
) -> CrossingRingRecord:
    """Build, validate, and measure the crossing ring (fail-closed)."""
    surface = SdSurface(fixture)
    ring = ac.cohomology_ring_f2(fixture, certificate)
    cocycles = list(ring.h1_cocycles)
    b1 = len(cocycles)
    dimension = 1 + b1 + 1
    pairs = []
    pair_records: dict[tuple[int, int], CrossingPairRecord] = {}
    for i in range(b1):
        for j in range(i, b1):
            record, _ = _measure_pair(surface, cocycles, (i, j))
            pairs.append(record)
            pair_records[(i, j)] = record
    table = _crossing_table(cocycles, pair_records, dimension)
    table_aw = tuple(tuple(tuple(row) for row in row2) for row2 in ring.table)
    if table != table_aw:
        raise DualIntersectionError(
            f"{fixture.name}: the crossing ring table differs from the frozen "
            "AW ring table (entrywise)"
        )
    # stability: greatest-vertex routing, role swap, perturbations
    greatest = []
    role_swap = []
    for i in range(b1):
        for j in range(i, b1):
            greatest.append(_routing_parity(surface, cocycles, (i, j), "greatest"))
            role_swap.append(_role_swap_parity(surface, cocycles, (i, j)))
    base = [pair_records[(i, j)].crossings.parity
            for i in range(b1) for j in range(i, b1)]
    if tuple(greatest) != tuple(base) or tuple(role_swap) != tuple(base):
        raise DualIntersectionError(
            f"{fixture.name}: routing or role-swap instability measured"
        )
    perturbation_parities = []
    count = 0
    vertex_count = len(fixture.vertices)
    for mask in range(min(1 << vertex_count, perturbation_limit)):
        bits = tuple((mask >> k) & 1 for k in range(vertex_count))
        parities = []
        for i in range(b1):
            for j in range(i, b1):
                record, parity = _measure_pair(
                    surface,
                    cocycles,
                    (i, j),
                    perturbation=bits,
                )
                parities.append(parity)
        if tuple(parities) != tuple(base):
            raise DualIntersectionError(
                f"{fixture.name}: perturbation {bits} moved a parity"
            )
        perturbation_parities.append(tuple(parities))
        count += 1
    return CrossingRingRecord(
        fixture_name=fixture.name,
        betti=tuple(certificate.betti),
        pairs=tuple(pairs),
        table=table,
        table_aw=table_aw,
        greatest_routing_parities=tuple(greatest),
        role_swap_parities=tuple(role_swap),
        perturbation_count=count,
        perturbation_parities=tuple(perturbation_parities),
        witness_total=sum(record.witness_size for record in pairs),
    )


def crossing_ring_by_name(fixture_name: str) -> CrossingRingRecord:
    fixture, certificate = _load_fixture(fixture_name)
    return crossing_ring(fixture, certificate)


def _routing_parity(
    surface: SdSurface,
    cocycles: Sequence[Sequence[int]],
    pair: tuple[int, int],
    routing: str,
) -> int:
    i, j = pair
    shared = (
        _all_edges_of(surface, cocycles[i])
        if i == j
        else _shared_edges_of(surface, cocycles[i], cocycles[j])
    )
    straight = straight_dual_cycle(surface, cocycles[i])
    pushed = pushed_dual_cycle(surface, cocycles[j], shared, routing)
    return interleaved_crossing_count(surface, straight, pushed).parity


def _role_swap_parity(
    surface: SdSurface,
    cocycles: Sequence[Sequence[int]],
    pair: tuple[int, int],
) -> int:
    i, j = pair
    shared = (
        _all_edges_of(surface, cocycles[i])
        if i == j
        else _shared_edges_of(surface, cocycles[i], cocycles[j])
    )
    straight = straight_dual_cycle(surface, cocycles[j])
    pushed = pushed_dual_cycle(surface, cocycles[i], shared, "least")
    return interleaved_crossing_count(surface, straight, pushed).parity


def dual_intersection_table() -> tuple[CrossingRingRecord, ...]:
    """The crossing rings of the whole frozen closed-surface library."""
    out = []
    for name in (
        hl.torus_grid(3).name,
        hl.rp2_minimal().name,
        ac.klein_bottle(3).name,
        "Sigma = dDelta^2 x dDelta^2 (Heegaard torus of the product sphere)",
    ):
        out.append(crossing_ring_by_name(name))
    return tuple(out)
