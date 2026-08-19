"""The three-layer hierarchy as a measured separation table (lineage 2,
Work 2-11; charter ``work2-1.md`` path P11, first step; the continuation
cut of ``work2-10.md`` §9 step 1).

The charter fixes four equivalence relations on complexes, as sets of
pairs increasingly small::

    ~_embedded  C  ~_ring  C  ~_hom  C  ~_Phi

Layer A is the arithmetic ``Phi`` (here: the frozen Work-2-3 cup-face
evaluator on labelled carriers, evaluated through its two canonical
unlabelled descents), Layer B the intrinsic topology (graded ``F_2``
homology, then the cohomology ring), Layer C the embedding topology
(ambient linking and the complement's cup algebra).  P11's first step
asks for a *fixture table*: for each adjacent pair of levels, one
certified pair of complexes agreeing at the weaker level and separated
at the stronger.  This module measures exactly that:

* **row ``phi-vs-hom``** — the fan disk and the fan disk with one free
  diagonal edge: *identical* Layer-A values under both descents (the
  generic vertex-variable reading gives the same polynomial, because
  the arithmetic carrier re-derives its edge set from the face list and
  the free edge is invisible by construction — measured; the
  constant-unit reading gives the same face count), but different
  graded homology ``(1, 0, 0)`` vs ``(1, 1, 0)``.  Even the *strongest*
  unlabelled Layer-A reading (the full 2-face monomial list) cannot see
  the free 1-skeleton; ``H_1`` can.
* **row ``hom-vs-ring``** — the grid torus ``T^2`` and the Klein bottle
  ``N_2``: equal betti ``(1, 2, 1)`` over ``F_2``, non-isomorphic
  cohomology rings — certified by the frozen Work-2-7 exhaustive
  ``GL(4, F_2)`` search (20160 invertible maps, none an isomorphism;
  the absence replays) and by the square-zero counts ``8/16`` vs
  ``4/16``.  Over ``Z`` the pair is already Layer-B separated
  (``H_1 = Z^2`` vs ``Z + Z/2``, Work 2-7's Sage cross-check, cited);
  the ``F_2`` measurement is the harder instance.
* **row ``ring-vs-embedded``** — the Work-2-10 Hopf witness pair and
  linking-zero pair, as intrinsic graph complexes: identical graded
  homology and *identical canonical cohomology-ring tables* (the frozen
  search finds the identity isomorphism), identical complement betti
  tables (the Work-2-10 Alexander records), yet different extrinsic
  data: ``lk = 1`` vs ``lk = 0`` (frozen engine) and complement cup
  anchors ``((0,1),(1,0))`` vs zero.  W45's shape inside one fixture.
* **bonus row ``ring-vs-iso``** (outside the registered chain — the
  charter has no combinatorial-isomorphism level): the Work-2-9
  Heegaard torus ``Sigma`` and the grid torus: equal betti, ring
  isomorphism *found* by the same frozen search, and no combinatorial
  isomorphism among all ``9!`` relabellings (fresh exhaustive
  measurement, replayable).

Discipline (all prior works): the *forward* inclusions of the chain
(isomorphic graded rings have equal graded dimensions; ambient-equal
complexes have equal intrinsic invariants) are structural citations,
never re-proved here.  What this module certifies is the *strictness*
of each inclusion: measured pairs for which the weaker values agree and
the stronger values differ.  Every constructor is fail-closed — a pair
that does not agree at the weaker level, or does not separate at the
stronger level, cannot become a row; every ``verifies()`` replays the
measurement from raw payloads; no oracles; canonical representatives by
lexicographic order alone; ``F_2`` only.

Scope guards (honored): no claim that any row fixture is a closed
surface unless screened so; no integral statements (the ``Z`` remark
above is a citation); no link classification; no ``Phi_M`` move
invariance claims (Work 2-3 measured the opposite); no construction of
new exotic invariants — every measurement runs on frozen engines
(``phi_m``, ``hl``, ``ac``, ``dc``, ``hd``, ``ch``) or on the fresh
exact elimination defined here for small 2-complexes.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations
from typing import Optional, Sequence

from apoly import algebra_comparison as ac
from apoly import complement_homology as ch
from apoly import dual_complex as dc
from apoly import heegaard_data as hd
from apoly import homology_labels as hl
from apoly import phi_m


__all__ = [
    "LayerSeparationError",
    "LEVELS",
    "CHAIN_STATEMENT",
    "SmallComplex",
    "LayerAValue",
    "fan_disk",
    "fan_disk_with_diagonal",
    "layer_a_phi",
    "graph_ring_table",
    "replay_ring_axioms",
    "canonical_edge_form",
    "LevelRow",
    "LevelTable",
    "row_phi_vs_hom",
    "row_hom_vs_ring",
    "row_ring_vs_embedded",
    "bonus_ring_vs_iso",
    "level_table",
    "embedded_profile",
]


class LayerSeparationError(ValueError):
    """Fail-closed error for the level-separation table."""


# The registered chain (charter §1.8 and P11, direction repaired by the
# charter's own D1: as sets of pairs, stronger equivalence means fewer pairs).
LEVELS = ("embedded", "ring", "hom", "phi")
CHAIN_STATEMENT = "~_embedded subset ~_ring subset ~_hom subset ~_Phi"


# ---------------------------------------------------------------------------
# Small chain-level 2-complexes with exact F_2 homology (fresh engine)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SmallComplex:
    """A finite abstract simplicial complex of dimension <= 2.

    ``vertices`` sorted; ``edges``/``triangles`` sorted tuples of sorted
    tuples; the hereditary screen demands every triangle's vertex pairs
    to be edges (simplicial complexes are closed under taking faces).
    Free edges (in no triangle) and isolated vertices are legal data --
    that is exactly the room Layer A cannot see and Layer B can.
    """

    name: str
    vertices: tuple[int, ...]
    edges: tuple[tuple[int, int], ...]
    triangles: tuple[tuple[int, int, int], ...]

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise LayerSeparationError("a small complex needs a name")
        if tuple(sorted(self.vertices)) != self.vertices or not self.vertices:
            raise LayerSeparationError("vertices must be a nonempty sorted tuple")
        if len(set(self.vertices)) != len(self.vertices):
            raise LayerSeparationError("vertices must be distinct")
        if len(set(self.edges)) != len(self.edges):
            raise LayerSeparationError("edges must be distinct")
        if len(set(self.triangles)) != len(self.triangles):
            raise LayerSeparationError("triangles must be distinct")
        vertex_set = set(self.vertices)
        for edge in self.edges:
            if (
                type(edge) is not tuple
                or len(edge) != 2
                or edge[0] >= edge[1]
                or any(v not in vertex_set for v in edge)
            ):
                raise LayerSeparationError(f"malformed edge {edge!r}")
        for triangle in self.triangles:
            if (
                type(triangle) is not tuple
                or len(triangle) != 3
                or triangle[0] >= triangle[1]
                or triangle[1] >= triangle[2]
                or any(v not in vertex_set for v in triangle)
            ):
                raise LayerSeparationError(f"malformed triangle {triangle!r}")
            pairs = {
                (triangle[0], triangle[1]),
                (triangle[1], triangle[2]),
                (triangle[0], triangle[2]),
            }
            if not pairs <= set(self.edges):
                raise LayerSeparationError(
                    f"triangle {triangle!r} is not hereditary: a vertex pair "
                    "is missing from the edge set"
                )

    # -- chain data ---------------------------------------------------------
    def _vertex_bits(self) -> dict[int, int]:
        return {v: 1 << i for i, v in enumerate(self.vertices)}

    def _edge_bits(self) -> dict[tuple[int, int], int]:
        return {e: 1 << i for i, e in enumerate(self.edges)}

    def _rank_d1(self) -> int:
        vbits = self._vertex_bits()
        columns = [vbits[a] ^ vbits[b] for a, b in self.edges]
        return _mask_rank(columns)

    def _rank_d2(self) -> int:
        ebits = self._edge_bits()
        columns = []
        for (a, b, c) in self.triangles:
            columns.append(ebits[(a, b)] ^ ebits[(b, c)] ^ ebits[(a, c)])
        return _mask_rank(columns)

    def betti_f2(self) -> tuple[int, ...]:
        """``(b0, b1, b2)`` by exact F_2 elimination (lowest-pivot absorber)."""
        r1 = self._rank_d1()
        r2 = self._rank_d2()
        b0 = len(self.vertices) - r1
        b1 = len(self.edges) - r1 - r2
        b2 = len(self.triangles) - r2
        return (b0, b1, b2)

    def chi(self) -> int:
        return len(self.vertices) - len(self.edges) + len(self.triangles)

    def components(self) -> tuple[tuple[int, ...], ...]:
        """Connected components as sorted vertex tuples (measured, BFS)."""
        adjacency: dict[int, set[int]] = {v: set() for v in self.vertices}
        for a, b in self.edges:
            adjacency[a].add(b)
            adjacency[b].add(a)
        seen: set[int] = set()
        out = []
        for v in self.vertices:
            if v in seen:
                continue
            queue = [v]
            seen.add(v)
            group = []
            while queue:
                u = queue.pop()
                group.append(u)
                for w in sorted(adjacency[u]):
                    if w not in seen:
                        seen.add(w)
                        queue.append(w)
            out.append(tuple(sorted(group)))
        return tuple(out)


def _mask_rank(columns: Sequence[int]) -> int:
    """Exact F_2 rank of bitmask columns (fresh lowest-pivot elimination)."""
    pivots: dict[int, int] = {}
    count = 0
    for column in columns:
        residual = _reduce_by(column, pivots)
        if residual:
            pivots[residual & -residual] = residual
            count += 1
    return count


def _reduce_by(value: int, pivots: dict[int, int]) -> int:
    residual = value
    while residual:
        key = residual & -residual
        if key not in pivots:
            return residual
        residual ^= pivots[key]
    return 0


# ---------------------------------------------------------------------------
# The fan disk fixtures (row 1)
# ---------------------------------------------------------------------------

_FAN_TRIANGLES = ((0, 1, 4), (1, 2, 4), (2, 3, 4), (0, 3, 4))
_FAN_EDGES = tuple(
    sorted(
        {
            pair
            for triangle in _FAN_TRIANGLES
            for pair in (
                (triangle[0], triangle[1]),
                (triangle[1], triangle[2]),
                (triangle[0], triangle[2]),
            )
        }
    )
)


def fan_disk() -> SmallComplex:
    """The 4-triangle fan disk: 5 vertices, 8 edges, boundary the square."""
    return SmallComplex(
        name="fan-disk",
        vertices=(0, 1, 2, 3, 4),
        edges=_FAN_EDGES,
        triangles=_FAN_TRIANGLES,
    )


def fan_disk_with_diagonal() -> SmallComplex:
    """The fan disk plus the free boundary diagonal edge (0, 2).

    The diagonal is a legal simplicial edge (its endpoints are vertices)
    but lies in no triangle: the 2-face list, hence the Layer-A value,
    is unchanged while ``H_1`` grows.
    """
    return SmallComplex(
        name="fan-disk-with-diagonal",
        vertices=(0, 1, 2, 3, 4),
        edges=tuple(sorted(set(_FAN_EDGES) | {(0, 2)})),
        triangles=_FAN_TRIANGLES,
    )


# ---------------------------------------------------------------------------
# Layer A: the frozen cup-face evaluator through its canonical descents
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class LayerAValue:
    """A measured Layer-A value on a small complex (frozen phi_m engine).

    ``kind`` is ``"generic"`` (every vertex its own variable — the
    strongest unlabelled reading) or ``"unit"`` (constant 1 — the face
    count).  ``payload`` is the engine's canonical polynomial payload;
    ``face_count`` and ``carrier_edge_count`` record the measured
    mechanism: the carrier re-derives its edges from the face list.
    """

    name: str
    kind: str
    payload: tuple[str, ...]
    display: str
    face_count: int
    carrier_edge_count: int

    def verifies(self, complex_: SmallComplex) -> bool:
        if complex_.name != self.name:
            return False
        measured = layer_a_phi(complex_, self.kind)
        return (
            measured.payload == self.payload
            and measured.display == self.display
            and measured.face_count == self.face_count
            and measured.carrier_edge_count == self.carrier_edge_count
        )


def layer_a_phi(complex_: SmallComplex, kind: str) -> LayerAValue:
    """Evaluate the Layer-A cup-face sum on a small complex (fail-closed).

    The carrier handed to the frozen Work-2-3 engine is built from the
    complex's vertex list and triangle list with every vertex labelled;
    the engine derives the edge set from the faces, so free edges are
    invisible to Layer A by construction (the row-1 mechanism, measured
    here as ``carrier_edge_count``).
    """
    if kind not in ("generic", "unit"):
        raise LayerSeparationError(f"unknown Layer-A descent {kind!r}")
    algebra = phi_m.ZXAlgebra()
    if kind == "generic":
        labels = tuple(
            (v, (f"Symbol('x{v}')",)) for v in complex_.vertices
        )
    else:
        labels = tuple((v, ("Integer(1)",)) for v in complex_.vertices)
    carrier = phi_m.CupCarrier(
        algebra=algebra,
        name=f"{complex_.name}[{kind}]",
        vertices=complex_.vertices,
        faces=complex_.triangles,
        labels=labels,
    )
    value = carrier.phi_m()
    return LayerAValue(
        name=complex_.name,
        kind=kind,
        payload=algebra.payload(value),
        display=str(value),
        face_count=len(carrier.face_tuple),
        carrier_edge_count=len(carrier.edge_set()),
    )


# ---------------------------------------------------------------------------
# The cohomology ring of a graph as a frozen TableAlgebra (row 3)
# ---------------------------------------------------------------------------


def graph_ring_table(graph: SmallComplex) -> ac.TableAlgebra:
    """``H^*(G; F_2)`` of a 1-complex as a canonical ungraded table.

    Basis: the component indicator cocycles ``1_i`` (components sorted by
    least vertex), then the canonical ``H^1`` classes (lexicographically
    first edge classes independent modulo ``im delta^0`` — lowest-bit
    pivot absorber, no selection oracle).  Products are measured at the
    cochain level with the Alexander-Whitney splits on canonically
    ordered (sorted) simplices:

    * ``(f cup g)(v) = f(v) g(v)`` for 0-cochains (the (0,0) split);
    * ``(f cup alpha)(uv) = f(min(u,v)) alpha(uv)`` (the (0,1) split) --
      both endpoints of an edge lie in one component, so the class is
      the component projection;
    * degree ``1 x 1`` lands in ``H^2 = 0`` because the carrier has no
      2-simplices (measured screen, the graded-zero rule).

    The builder replays the ring axioms (unit law, commutativity,
    associativity on all basis triples) before returning -- fail-closed.
    """
    if graph.triangles:
        raise LayerSeparationError(
            "the graph ring is defined on 1-complexes; triangles present"
        )
    vertices = graph.vertices
    edges = graph.edges
    ebits = graph._edge_bits()
    components = graph.components()

    # im(delta^0): the cut space, spanned by the vertex gradients.
    gradients = []
    for v in vertices:
        mask = 0
        for i, (a, b) in enumerate(edges):
            if v in (a, b):
                mask |= 1 << i
        gradients.append(mask)
    # canonical H^1 basis: lex-first edges independent modulo the cut space,
    # tracked with source combinations for class coordinate reads.
    sources: list[tuple[str, int]] = [("gradient", v) for v in vertices]
    pivots: dict[int, tuple[int, int]] = {}

    def _absorb(vector: int, source_bit: Optional[int]) -> Optional[int]:
        """Reduce ``vector``; if independent, insert with ``source_bit``.

        Returns the accumulated source mask on success (insertion), or
        ``None`` when the vector lies in the current span.
        """
        residual = vector
        accumulated = 0 if source_bit is None else 1 << source_bit
        while residual:
            key = residual & -residual
            if key not in pivots:
                pivots[key] = (residual, accumulated)
                return accumulated
            other_vector, other_sources = pivots[key]
            residual ^= other_vector
            accumulated ^= other_sources
        return None

    for bit, gradient in enumerate(gradients):
        _absorb(gradient, bit)
    kept: list[tuple[int, int]] = []  # (edge index, source bit)
    for i, edge in enumerate(edges):
        source_bit = len(sources)
        sources.append(("edge", i))
        if _absorb(ebits[edge], source_bit) is not None:
            kept.append((i, source_bit))
    b1 = len(kept)
    expected_b1 = len(edges) - len(vertices) + len(components)
    if b1 != expected_b1:
        raise LayerSeparationError(
            f"canonical H^1 basis has {b1} classes, the dimension law says "
            f"{expected_b1}"
        )

    def class_coordinates(cochain_mask: int) -> tuple[int, ...]:
        """Coordinates of a 1-cochain's class in the canonical H^1 basis.

        The pivot reduction expresses the cochain as a combination of
        gradient sources (the cut part, killed in the quotient) and kept
        edge classes; the kept coefficients are the class coordinates.
        """
        residual = cochain_mask
        accumulated = 0
        while residual:
            key = residual & -residual
            if key not in pivots:
                raise LayerSeparationError(
                    "a 1-cochain is not in cut-space + canonical classes"
                )
            other_vector, other_sources = pivots[key]
            residual ^= other_vector
            accumulated ^= other_sources
        return tuple((accumulated >> source_bit) & 1 for _, source_bit in kept)

    dimension = len(components) + b1
    if dimension < 1:
        raise LayerSeparationError("the ring must have a unit")

    def indicator(component_index: int) -> tuple[int, ...]:
        component = components[component_index]
        return tuple(1 if v in component else 0 for v in vertices)

    def cup_00(f: Sequence[int], g: Sequence[int]) -> tuple[int, ...]:
        """The AW (0,0) split: ``(f cup g)(v) = f(v) g(v)``."""
        return tuple(a * b for a, b in zip(f, g))

    def cup_01_front(f: Sequence[int], alpha_mask: int) -> int:
        """The AW (0,1) split on sorted pairs: ``(f cup alpha)(e) =
        f(min e) alpha(e)``, returned as an edge mask."""
        out = 0
        for i, (a, b) in enumerate(edges):
            if (alpha_mask >> i) & 1 and f[vertices.index(a)]:
                out |= 1 << i
        return out

    def cup_01_back(f: Sequence[int], alpha_mask: int) -> int:
        """The AW (1,0) split on sorted pairs: ``(alpha cup f)(e) =
        alpha(e) f(max e)``, returned as an edge mask."""
        out = 0
        for i, (a, b) in enumerate(edges):
            if (alpha_mask >> i) & 1 and f[vertices.index(b)]:
                out |= 1 << i
        return out

    unit = tuple(1 if i < len(components) else 0 for i in range(dimension))
    table: list[list[tuple[int, ...]]] = [
        [tuple(0 for _ in range(dimension)) for _ in range(dimension)]
        for _ in range(dimension)
    ]
    n_components = len(components)
    # H^0 x H^0: pointwise product of component indicators (the AW (0,0)
    # split); the zero product (distinct components) is the zero class.
    for i in range(n_components):
        for j in range(n_components):
            product = cup_00(indicator(i), indicator(j))
            entry = [0] * dimension
            if any(product):
                matched = None
                for k in range(n_components):
                    if product == indicator(k):
                        matched = k
                        break
                if matched is None:
                    raise LayerSeparationError("indicator product left H^0")
                entry[matched] = 1
            table[i][j] = tuple(entry)
    # H^0 x H^1 and H^1 x H^0: the component projection, measured at the
    # cochain level with both AW splits on sorted pairs (both endpoints of
    # an edge lie in one component, so front and back splits must agree).
    for i in range(n_components):
        for j, (edge_index, _) in enumerate(kept):
            mask = ebits[edges[edge_index]]
            left = cup_01_front(indicator(i), mask)
            right = cup_01_back(indicator(i), mask)
            if left != right:
                raise LayerSeparationError("the two AW splits disagree on a class")
            coordinates = class_coordinates(left)
            entry = [0] * dimension
            for position, value in enumerate(coordinates):
                entry[n_components + position] = value
            table[i][n_components + j] = tuple(entry)
            table[n_components + j][i] = tuple(entry)
    # H^1 x H^1: zero -- the carrier has no 2-simplices (graded-zero rule,
    # measured screen).
    for j in range(b1):
        for k in range(b1):
            table[n_components + j][n_components + k] = tuple(
                0 for _ in range(dimension)
            )
    algebra = ac.TableAlgebra(
        name=f"H^*({graph.name}; F_2)",
        dimension=dimension,
        unit=unit,
        table=tuple(tuple(row) for row in table),
    )
    if not replay_ring_axioms(algebra):
        raise LayerSeparationError(
            f"the graph ring of {graph.name} failed its ring-axiom replay"
        )
    return algebra


def replay_ring_axioms(algebra: ac.TableAlgebra) -> bool:
    """Unit law + commutativity + associativity on all basis triples."""
    dim = algebra.dimension
    unit = algebra.unit
    for i in range(dim):
        e_i = tuple(1 if k == i else 0 for k in range(dim))
        if algebra.multiply(unit, e_i) != e_i or algebra.multiply(e_i, unit) != e_i:
            return False
        for j in range(dim):
            e_j = tuple(1 if k == j else 0 for k in range(dim))
            if algebra.multiply(e_i, e_j) != algebra.multiply(e_j, e_i):
                return False
            left = algebra.multiply(e_i, e_j)
            for k in range(dim):
                e_k = tuple(1 if m == k else 0 for m in range(dim))
                if algebra.multiply(left, e_k) != algebra.multiply(
                    e_i, algebra.multiply(e_j, e_k)
                ):
                    return False
    return True


# ---------------------------------------------------------------------------
# The extrinsic profile (row 3): frozen engines only
# ---------------------------------------------------------------------------


def embedded_profile(
    mesh, cycles: Sequence[Sequence[tuple[int, int]]]
) -> tuple[tuple, ...]:
    """The measured Layer-C profile of a cycle system in a mesh.

    Returns ``((lk values pairwise), complement betti, complement cup
    anchor entries)`` — all from the frozen Work-2-8/2-10 engines.
    """
    if len(cycles) != 2:
        raise LayerSeparationError("the embedded profile here covers pairs")
    system = ch.system_from_cycles("profile", tuple(cycles), mesh)
    lk = dc.linking_number(mesh, cycles[0], cycles[1]).value
    alexander = ch.alexander_record(mesh, system)
    cup = ch.cup_pairing(mesh, system)
    return (
        (lk,),
        tuple(alexander.measured_betti),
        tuple(tuple(tuple(row) for row in cup.entries)),
    )


# ---------------------------------------------------------------------------
# Rows
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class LevelRow:
    """One certified separation row: agreement at ``weaker``, difference
    at ``stronger``, both stored as canonical measured payloads.

    ``search_found``/``matrices_checked`` carry the frozen ``GL`` search
    outcome when the row's certificate at that level is the exhaustive
    search (agreement rows: an isomorphism found; separation rows: none).
    ``permutations_checked`` carries the fresh relabelling count for the
    bonus row.
    """

    row_id: str
    weaker: str
    stronger: str
    left: str
    right: str
    weaker_payloads: tuple[tuple, tuple]
    stronger_payloads: tuple[tuple, tuple]
    note: str
    search_found: Optional[bool] = None
    matrices_checked: int = 0
    permutations_checked: int = 0

    def payload_ok(self) -> bool:
        return self.weaker_payloads[0] == self.weaker_payloads[1] and (
            self.stronger_payloads[0] != self.stronger_payloads[1]
        )

    def verifies(self) -> bool:
        if not self.payload_ok():
            return False
        rebuilt = _REBUILDERS[self.row_id]()
        return (
            rebuilt.weaker_payloads == self.weaker_payloads
            and rebuilt.stronger_payloads == self.stronger_payloads
            and rebuilt.search_found == self.search_found
            and rebuilt.matrices_checked == self.matrices_checked
            and rebuilt.permutations_checked == self.permutations_checked
        )


def _require_agreement_and_separation(
    row_id: str,
    weaker: str,
    stronger: str,
    left: str,
    right: str,
    weaker_payloads: tuple[tuple, tuple],
    stronger_payloads: tuple[tuple, tuple],
) -> None:
    if weaker_payloads[0] != weaker_payloads[1]:
        raise LayerSeparationError(
            f"row {row_id}: {left} and {right} do not agree at the weaker "
            f"level {weaker!r} -- {weaker_payloads[0]} vs {weaker_payloads[1]}"
        )
    if stronger_payloads[0] == stronger_payloads[1]:
        raise LayerSeparationError(
            f"row {row_id}: {left} and {right} do not separate at the "
            f"stronger level {stronger!r} -- no separation to certify"
        )


def row_phi_vs_hom() -> LevelRow:
    """Layer A vs Layer B: the fan disk and its free-diagonal variant."""
    fan = fan_disk()
    fand = fan_disk_with_diagonal()
    for complex_, expected in ((fan, (1, 0, 0)), (fand, (1, 1, 0))):
        measured = complex_.betti_f2()
        if measured != expected:
            raise LayerSeparationError(
                f"{complex_.name}: betti {measured}, expected {expected}"
            )
        if len(complex_.components()) != 1:
            raise LayerSeparationError(f"{complex_.name} is not connected")
        if complex_.chi() != sum((-1) ** i * b for i, b in enumerate(measured)):
            raise LayerSeparationError(f"{complex_.name}: chi/betti mismatch")
    generic = (layer_a_phi(fan, "generic"), layer_a_phi(fand, "generic"))
    unit = (layer_a_phi(fan, "unit"), layer_a_phi(fand, "unit"))
    weaker_payloads = tuple(
        (
            "phi",
            generic[index].payload,
            unit[index].payload,
            generic[index].face_count,
            generic[index].carrier_edge_count,
        )
        for index in (0, 1)
    )
    stronger_payloads = (
        ("hom", fan.betti_f2(), fan.chi(), _counts(fan)),
        ("hom", fand.betti_f2(), fand.chi(), _counts(fand)),
    )
    _require_agreement_and_separation(
        "phi-vs-hom",
        "phi",
        "hom",
        fan.name,
        fand.name,
        weaker_payloads,
        stronger_payloads,
    )
    return LevelRow(
        row_id="phi-vs-hom",
        weaker="phi",
        stronger="hom",
        left=fan.name,
        right=fand.name,
        weaker_payloads=weaker_payloads,
        stronger_payloads=stronger_payloads,
        note=(
            "identical Layer-A values under both canonical descents (the "
            "generic vertex-variable polynomial and the constant-unit face "
            "count); the arithmetic carrier re-derives its edge set from "
            "the face list, so the free diagonal (0,2) is invisible to "
            "Layer A by construction, while H_1 sees it (0 -> 1)"
        ),
    )


def _counts(complex_: SmallComplex) -> tuple[int, int, int]:
    return (len(complex_.vertices), len(complex_.edges), len(complex_.triangles))


def row_hom_vs_ring() -> LevelRow:
    """Layer B graded vs Layer B ring: the grid torus and the Klein bottle."""
    torus = hl.torus_grid(3)
    klein = ac.klein_bottle(3)
    for fixture in (torus, klein):
        if not (fixture.is_closed_surface() and fixture.all_links_circles()):
            raise LayerSeparationError(f"{fixture.name} failed its surface screens")
    cert_t = hl.certify_homology_f2(
        torus, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))]
    )
    cert_k = hl.certify_homology_f2(
        klein, [("a", ac.klein_row_loop(3)), ("b", ac.klein_column_loop(3))]
    )
    if cert_t.betti != cert_k.betti or cert_t.betti != (1, 2, 1):
        raise LayerSeparationError(
            f"betti agreement failed: {cert_t.betti} vs {cert_k.betti}"
        )
    ring_t = ac.cohomology_ring_f2(torus, cert_t)
    ring_k = ac.cohomology_ring_f2(klein, cert_k)
    table_t = ring_t.table_algebra()
    table_k = ring_k.table_algebra()
    search = ac.brute_force_isomorphism_search(table_t, table_k)
    if search.matrix is not None:
        raise LayerSeparationError(
            "an unexpected ring isomorphism T^2 -> K was found; the "
            "separation row cannot be certified"
        )
    weaker_payloads = (("hom", tuple(cert_t.betti)), ("hom", tuple(cert_k.betti)))
    stronger_payloads = (
        ("ring",) + (_table_payload(table_t),) + (_square_zero_count(table_t),),
        ("ring",) + (_table_payload(table_k),) + (_square_zero_count(table_k),),
    )
    _require_agreement_and_separation(
        "hom-vs-ring",
        "hom",
        "ring",
        torus.name,
        klein.name,
        weaker_payloads,
        stronger_payloads,
    )
    return LevelRow(
        row_id="hom-vs-ring",
        weaker="hom",
        stronger="ring",
        left=torus.name,
        right=klein.name,
        weaker_payloads=weaker_payloads,
        stronger_payloads=stronger_payloads,
        note=(
            "equal F_2 betti (1, 2, 1); non-isomorphic cohomology rings, "
            "certified by the frozen exhaustive GL(4, F_2) search (none of "
            "20160 maps) and the square-zero counts 8/16 vs 4/16; over Z "
            "the pair is already Layer-B separated (H_1 = Z^2 vs Z + Z/2, "
            "Work 2-7's Sage cross-check, cited) -- the F_2 measurement "
            "is the harder instance"
        ),
        search_found=False,
        matrices_checked=search.matrices_checked,
    )


def _table_payload(algebra: ac.TableAlgebra) -> tuple:
    """A name-free canonical payload of a table algebra."""
    return (
        algebra.dimension,
        tuple(algebra.unit),
        tuple(tuple(row) for row in algebra.table),
    )


def _square_zero_count(algebra: ac.TableAlgebra) -> int:
    dim = algebra.dimension
    count = 0
    for mask in range(1 << dim):
        element = tuple((mask >> i) & 1 for i in range(dim))
        if not any(algebra.multiply(element, element)):
            count += 1
    return count


_HOPF_A = ((0, 2), (0, 4), (2, 8), (4, 8))
_HOPF_B = ((1, 5), (1, 7), (3, 5), (3, 6), (6, 7))
_SPLIT_A = ((0, 3), (0, 6), (3, 6))
_SPLIT_B = ((1, 2), (1, 4), (2, 5), (4, 5))


def _graph_of(cycles, name: str) -> SmallComplex:
    vertices = tuple(sorted({v for cycle in cycles for edge in cycle for v in edge}))
    edges = tuple(sorted({tuple(sorted(edge)) for cycle in cycles for edge in cycle}))
    return SmallComplex(name=name, vertices=vertices, edges=edges, triangles=())


def row_ring_vs_embedded() -> LevelRow:
    """Layer B ring vs Layer C: the Hopf pair and the split pair."""
    hopf = _graph_of((_HOPF_A, _HOPF_B), "hopf-pair-graph")
    split = _graph_of((_SPLIT_A, _SPLIT_B), "split-pair-graph")
    for graph, expected in ((hopf, (2, 2, 0)), (split, (2, 2, 0))):
        measured = graph.betti_f2()
        if measured != expected:
            raise LayerSeparationError(
                f"{graph.name}: betti {measured}, expected {expected}"
            )
    table_h = graph_ring_table(hopf)
    table_s = graph_ring_table(split)
    search = ac.brute_force_isomorphism_search(table_h, table_s)
    if search.matrix is None:
        raise LayerSeparationError(
            "no ring isomorphism between the two graph rings; the "
            "agreement side of the row cannot be certified"
        )
    mesh = dc.product_sphere_boundary()
    profile_h = embedded_profile(mesh, (_HOPF_A, _HOPF_B))
    profile_s = embedded_profile(mesh, (_SPLIT_A, _SPLIT_B))
    if profile_h[1] != profile_s[1]:
        raise LayerSeparationError(
            "complement betti tables differ; the intended sub-level "
            "agreement failed"
        )
    weaker_payloads = (
        ("ring",) + (_table_payload(table_h),) + (hopf.betti_f2(),),
        ("ring",) + (_table_payload(table_s),) + (split.betti_f2(),),
    )
    stronger_payloads = (("embedded",) + profile_h, ("embedded",) + profile_s)
    _require_agreement_and_separation(
        "ring-vs-embedded",
        "ring",
        "embedded",
        hopf.name,
        split.name,
        weaker_payloads,
        stronger_payloads,
    )
    return LevelRow(
        row_id="ring-vs-embedded",
        weaker="ring",
        stronger="embedded",
        left=hopf.name,
        right=split.name,
        weaker_payloads=weaker_payloads,
        stronger_payloads=stronger_payloads,
        note=(
            "identical canonical graph-ring tables (the frozen search finds "
            "the isomorphism) and identical complement betti tables "
            "(1, 2, 1, 0); the extrinsic data separates: lk = 1 vs 0 "
            "(frozen engine) and complement cup anchors ((0,1),(1,0)) vs "
            "zero -- W45's shape inside one fixture"
        ),
        search_found=True,
        matrices_checked=search.matrices_checked,
    )


def bonus_ring_vs_iso() -> LevelRow:
    """Outside the registered chain: ring agreement, no complex isomorphism.

    The charter's four levels contain no combinatorial-isomorphism level;
    this row records that even a found ring isomorphism (plus equal
    betti) does not force combinatorial equality: the Work-2-9 Heegaard
    torus and the grid torus are ring-isomorphic yet no relabelling of
    the nine vertices matches their edge sets (all 9! measured).
    """
    splitting = hd.heegaard_splitting()
    sigma = splitting.sigma
    grid = hl.torus_grid(3)
    cert_s = hd.sigma_homology_certificate(splitting)
    cert_g = hl.certify_homology_f2(
        grid, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))]
    )
    if cert_s.betti != cert_g.betti or cert_s.betti != (1, 2, 1):
        raise LayerSeparationError(
            f"betti agreement failed: {cert_s.betti} vs {cert_g.betti}"
        )
    ring_s = ac.cohomology_ring_f2(sigma, cert_s)
    ring_g = ac.cohomology_ring_f2(grid, cert_g)
    search = ac.brute_force_isomorphism_search(ring_s.table_algebra(), ring_g.table_algebra())
    if search.matrix is None:
        raise LayerSeparationError(
            "no ring isomorphism Sigma -> grid; the agreement side of the "
            "bonus row cannot be certified"
        )
    checked_s, form_s = canonical_edge_form(sigma)
    checked_g, form_g = canonical_edge_form(grid)
    if checked_s != checked_g:
        raise LayerSeparationError("the two canonical-form searches differ in size")
    if form_s == form_g:
        raise LayerSeparationError(
            "an unexpected combinatorial isomorphism Sigma -> grid was found"
        )
    weaker_payloads = (
        ("hom+ring", tuple(cert_s.betti),) + (_table_payload(ring_s.table_algebra()),),
        ("hom+ring", tuple(cert_g.betti),) + (_table_payload(ring_g.table_algebra()),),
    )
    stronger_payloads = (("iso", form_s), ("iso", form_g))
    return LevelRow(
        row_id="bonus-ring-vs-iso",
        weaker="ring",
        stronger="iso",
        left=sigma.name,
        right=grid.name,
        weaker_payloads=weaker_payloads,
        stronger_payloads=stronger_payloads,
        note=(
            "equal betti and a ring isomorphism found by the frozen search, "
            "yet different canonical edge forms (each the lexicographic "
            "minimum over all 9! relabellings) -- no combinatorial "
            "isomorphism exists; the charter chain has no isomorphism "
            "level, so this row is recorded outside it, witnessing that "
            "ring agreement is strictly coarser than combinatorial type"
        ),
        search_found=True,
        matrices_checked=search.matrices_checked,
        permutations_checked=checked_s + checked_g,
    )


def canonical_edge_form(fixture: hl.SimplicialSurfaceFixture) -> tuple[int, tuple]:
    """The canonical edge form: the lexicographically least sorted edge
    list over all vertex relabellings, with the permutation count.

    Two complexes on the same vertex count are combinatorially
    isomorphic (edge sets correspond under a bijection) exactly when
    their canonical forms are equal: relabellings compose, so the
    minimum is achieved on both sides of any isomorphism.  The count is
    the measured exhaustive-search size (``n!``), replayed by ``verifies``.
    """
    vertices = tuple(sorted(fixture.vertices))
    if vertices != tuple(range(len(vertices))):
        raise LayerSeparationError(
            "the canonical-form search needs vertices 0..n-1 (relabel first)"
        )
    pairs = tuple((a, b) for a, b in fixture.edges)
    if not pairs:
        raise LayerSeparationError("the canonical form of an edgeless complex")
    checked = 0
    best: Optional[tuple] = None
    for permutation in permutations(range(len(vertices))):
        checked += 1
        mapped = tuple(
            sorted(tuple(sorted((permutation[a], permutation[b]))) for a, b in pairs)
        )
        if best is None or mapped < best:
            best = mapped
    expected = 1
    for value in range(2, len(vertices) + 1):
        expected *= value
    if checked != expected or best is None:
        raise LayerSeparationError("the canonical-form enumeration was truncated")
    return checked, best


# ---------------------------------------------------------------------------
# The table
# ---------------------------------------------------------------------------

_REBUILDERS = {
    "phi-vs-hom": row_phi_vs_hom,
    "hom-vs-ring": row_hom_vs_ring,
    "ring-vs-embedded": row_ring_vs_embedded,
    "bonus-ring-vs-iso": bonus_ring_vs_iso,
}


@dataclass(frozen=True)
class LevelTable:
    """The measured separation table with replay."""

    chain: str
    rows: tuple[LevelRow, ...]

    def verifies(self) -> bool:
        if self.chain != CHAIN_STATEMENT:
            return False
        if tuple(row.row_id for row in self.rows) != (
            "phi-vs-hom",
            "hom-vs-ring",
            "ring-vs-embedded",
            "bonus-ring-vs-iso",
        ):
            return False
        return all(row.verifies() for row in self.rows)


def level_table() -> LevelTable:
    """Build and replay the full separation table (fail-closed)."""
    table = LevelTable(
        chain=CHAIN_STATEMENT,
        rows=(
            row_phi_vs_hom(),
            row_hom_vs_ring(),
            row_ring_vs_embedded(),
            bonus_ring_vs_iso(),
        ),
    )
    if not table.verifies():
        raise LayerSeparationError("the level table failed its replay")
    return table
