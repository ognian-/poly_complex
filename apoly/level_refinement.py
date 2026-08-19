"""The widened separation table (lineage 2, Work 2-12; charter P11
continuation, the cut of ``work2-11.md`` §9 step 1).

Work 2-11 certified one strictness pair per adjacent level of the
chain ``~_embedded subset ~_ring subset ~_hom subset ~_Phi``.  This
module widens the table in the two directions named there:

* **Direction 1 — the shadow closure of ``phi-vs-hom``.**  The labelled
  generic descent of the frozen Work-2-3 evaluator assigns every vertex
  its own variable, so its payload is the strongest arithmetic reading
  available.  Measured here: the payload determines exactly the 2-face
  list and *nothing else* — a bounded slice of the payload-fiber of the
  fan disk (every complex on at most the fan's vertices plus one spare
  vertex whose triangle list is the fan's: 132 members) has ONE common
  payload under both descents, ONE common shadow (the triangle-generated
  subcomplex), and a betti spectrum of ten distinct graded vectors with
  vertex counts 5 and 6 and chi from -5 to 2 — Layer A cannot see free
  edges, isolated vertices, or even the vertex count.  Conversely every
  closed surface in the fixture library (T^2, RP^2, N_2, S^2, Sigma)
  equals its shadow and the five labelled payloads are pairwise
  distinct: for shadow-equal complexes the payload is injective, so the
  phi-vs-hom strictness mechanism is *exactly* the shadow complement —
  necessary (measured on the closed library) and sufficient (measured
  on the slice, which contains the Work-2-11 row-1 pair).

* **Direction 2 — the extrinsic level vs abstract isomorphism.**  The
  Work-2-10 Hopf witness pair (a 4-cycle and a 5-cycle, lk = 1) and a
  measured unlinked (4-cycle, 5-cycle) pair in the same frozen mesh
  (lk = 0, the first such pair in the deterministic enumeration) are
  placements of the *same abstract complex*: an explicit edge-preserving
  bijection is measured (dihedral matching per component, full two-way
  edge correspondence — no classification cited), hence identical
  graded homology and identical canonical graph-ring tables, and the
  complement betti tables agree as well (Alexander does not separate);
  the extrinsic data does: lk 1 vs 0 and complement cup anchors
  ``((0,),(1,))/((1,),(0,))`` vs zero.  So ``~_embedded`` is strictly
  finer than abstract isomorphism of the complex: even full abstract
  iso plus identical ambient mesh plus equal complement graded
  homology does not determine the embedding's cup algebra.

Also measured, as landscape: the lk distribution over all disjoint
triangle pairs of the mesh (139 pairs, all lk = 0 — a fixture-relative
negative: no two triangles link in this mesh, so the strictness witness
needs cycles of length >= 4) and over all disjoint (4-cycle, 5-cycle)
pairs (166 pairs: 164 with lk = 0, 2 with lk = 1 — the frozen Hopf pair
is re-found by the search).  The widened chain, as sets of pairs::

    ~_embedded  subset  ~_iso(abstract)  subset  ~_ring  subset  ~_hom  subset  ~_Phi

with the new row certifying the first inclusion's strictness, the
Work-2-11 row 3 (hopf/split graphs: equal rings, different types) the
second, and the Work-2-11 rows the rest — all by measured pairs.

Discipline: frozen engines only (``phi_m`` through ``layer_separation``,
``hl``/``ac`` fixtures, ``dc`` linking and cycles, ``ch`` complement
engines); every constructor fail-closed; every record replays from raw
payloads; no oracles; deterministic enumeration orders throughout;
``F_2`` only.  No prior module is modified.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from typing import Optional, Sequence

from apoly import algebra_comparison as ac
from apoly import complement_homology as ch
from apoly import dual_complex as dc
from apoly import heegaard_data as hd
from apoly import homology_labels as hl
from apoly import layer_separation as ls


__all__ = [
    "LevelRefinementError",
    "REFINEMENT_STATEMENT",
    "shadow_of",
    "relabel_sequential",
    "graph_of_system",
    "cycle_order",
    "cycle_system_witness",
    "FiberSlice",
    "phi_fiber_slice",
    "ClosedLibrary",
    "closed_library",
    "LkDistribution",
    "lk_distribution",
    "RefinementRow",
    "row_abstract_vs_embedded",
    "RefinementTable",
    "refinement_table",
]


class LevelRefinementError(ValueError):
    """Fail-closed error for the widened separation table."""


REFINEMENT_STATEMENT = (
    "~_embedded subset ~_iso(abstract) subset ~_ring subset ~_hom subset ~_Phi"
)


# ---------------------------------------------------------------------------
# Direction 1: the shadow
# ---------------------------------------------------------------------------


def _triangle_pairs(triangle: tuple[int, int, int]) -> tuple[tuple[int, int], ...]:
    return (
        (triangle[0], triangle[1]),
        (triangle[1], triangle[2]),
        (triangle[0], triangle[2]),
    )


def shadow_of(complex_: ls.SmallComplex) -> ls.SmallComplex:
    """The triangle-generated subcomplex (the Layer-A visible part).

    Fail-closed on complexes with no triangles: their Layer-A value is
    empty and the shadow construction is not the right tool (graphs are
    handled by the ring level, not the arithmetic level).
    """
    if not complex_.triangles:
        raise LevelRefinementError(
            f"{complex_.name} has no triangles; the shadow is undefined"
        )
    vertices = tuple(sorted({v for t in complex_.triangles for v in t}))
    edges = tuple(
        sorted({pair for t in complex_.triangles for pair in _triangle_pairs(t)})
    )
    return ls.SmallComplex(
        name=f"shadow[{complex_.name}]",
        vertices=vertices,
        edges=edges,
        triangles=complex_.triangles,
    )


def _is_shadow_self(complex_: ls.SmallComplex) -> bool:
    shadow = shadow_of(complex_)
    return (
        shadow.vertices == complex_.vertices
        and shadow.edges == complex_.edges
        and shadow.triangles == complex_.triangles
    )


_FIBER_SPARE = 5  # the slice allows at most one spare vertex beyond the fan's


def _fiber_members() -> tuple[tuple[int, tuple[tuple[int, int], ...]], ...]:
    """Every complex on vertices {0..4} or {0..5} whose triangle list is
    the fan's (deterministic order: spare vertex last, free edges as
    lexicographic combinations)."""
    fan = ls.fan_disk()
    base = fan.vertices
    shadow_edges = set(fan.edges)
    base_free = [
        e for e in combinations(base, 2) if e not in shadow_edges
    ]
    spare_free = [tuple(sorted((k, _FIBER_SPARE))) for k in base]
    members: list[tuple[int, tuple[tuple[int, int], ...]]] = []
    for spare in (False, True):
        vertices = tuple(base + ((_FIBER_SPARE,) if spare else ()))
        candidates = tuple(base_free + (spare_free if spare else []))
        for count in range(len(candidates) + 1):
            for chosen in combinations(candidates, count):
                members.append((len(vertices), tuple(sorted(chosen))))
    return tuple(members)


def _fiber_complex(member: tuple[int, tuple[tuple[int, int], ...]]) -> ls.SmallComplex:
    """The complex of a slice member.  The member key's vertex count is
    authoritative: a member with six vertices and no spare free edges is
    the fan plus an ISOLATED vertex -- exactly the vertex-count blindness
    the slice measures."""
    fan = ls.fan_disk()
    if member[0] == 6:
        vertices = tuple(sorted(fan.vertices + (_FIBER_SPARE,)))
    else:
        vertices = tuple(sorted(fan.vertices))
    if member[0] not in (5, 6):
        raise LevelRefinementError(f"bad slice member vertex count {member[0]}")
    edges = tuple(sorted(set(fan.edges) | set(member[1])))
    if not set(vertices) >= {v for e in member[1] for v in e}:
        raise LevelRefinementError("slice member edges escape the vertex set")
    name = f"fiber[{member[0]}v+{len(member[1])}f]"
    return ls.SmallComplex(name=name, vertices=vertices, edges=edges,
                           triangles=fan.triangles)


@dataclass(frozen=True)
class FiberSlice:
    """The measured payload-fiber slice of the fan disk.

    ``member_count`` complexes share the fan triangle list on at most
    one spare vertex; the record certifies: one common generic payload,
    one common unit payload, one common shadow, the betti spectrum, the
    chi range, the vertex counts, and that the Work-2-11 row-1 pair is
    a member (the slice subsumes that row's agreement side).
    """

    member_count: int
    generic_payload: tuple[str, ...]
    unit_payload: tuple[str, ...]
    spectrum: tuple[tuple[int, int, int], ...]
    chi_range: tuple[int, ...]
    vertex_counts: tuple[int, ...]
    shadow_count: int
    contains_row1_pair: bool
    unit_face_count: int

    def verifies(self) -> bool:
        rebuilt = phi_fiber_slice()
        return self == rebuilt


def phi_fiber_slice() -> FiberSlice:
    """Measure the slice (fail-closed: every member must carry the
    identical labelled payload under both descents and the identical
    shadow; otherwise the Layer-A blindness claim would be false)."""
    fan = ls.fan_disk()
    reference_generic = ls.layer_a_phi(fan, "generic")
    reference_unit = ls.layer_a_phi(fan, "unit")
    members = _fiber_members()
    if len(members) != 132:
        raise LevelRefinementError(
            f"the fiber slice enumeration found {len(members)} members, "
            "expected 132 (4 on the fan's vertices + 128 with the spare)"
        )
    shadows: set[tuple] = set()
    spectrum: set[tuple[int, int, int]] = set()
    chis: set[int] = set()
    vertex_counts: set[int] = set()
    contains_row1 = False
    row1_edges = set(ls.fan_disk_with_diagonal().edges)
    for member in members:
        complex_ = _fiber_complex(member)
        generic = ls.layer_a_phi(complex_, "generic")
        unit = ls.layer_a_phi(complex_, "unit")
        if generic.payload != reference_generic.payload:
            raise LevelRefinementError(
                f"{complex_.name}: generic payload differs from the fan's -- "
                "the Layer-A blindness claim is false"
            )
        if unit.payload != reference_unit.payload:
            raise LevelRefinementError(
                f"{complex_.name}: unit payload differs from the fan's"
            )
        if generic.face_count != reference_generic.face_count:
            raise LevelRefinementError(f"{complex_.name}: face count moved")
        shadow = shadow_of(complex_)
        shadows.add((shadow.vertices, shadow.edges, shadow.triangles))
        betti = complex_.betti_f2()
        if betti[2] != 0:
            raise LevelRefinementError(f"{complex_.name}: unexpected H_2")
        if complex_.chi() != betti[0] - betti[1] + betti[2]:
            raise LevelRefinementError(f"{complex_.name}: chi/betti mismatch")
        spectrum.add(betti)
        chis.add(complex_.chi())
        vertex_counts.add(len(complex_.vertices))
        if set(complex_.edges) == row1_edges:
            contains_row1 = True
    if len(shadows) != 1:
        raise LevelRefinementError("the slice has more than one shadow")
    slice_record = FiberSlice(
        member_count=len(members),
        generic_payload=reference_generic.payload,
        unit_payload=reference_unit.payload,
        spectrum=tuple(sorted(spectrum)),
        chi_range=tuple(sorted(chis)),
        vertex_counts=tuple(sorted(vertex_counts)),
        shadow_count=len(shadows),
        contains_row1_pair=contains_row1,
        unit_face_count=reference_unit.face_count,
    )
    if not slice_record.contains_row1_pair:
        raise LevelRefinementError(
            "the Work-2-11 row-1 pair is not in the slice (enumeration bug)"
        )
    return slice_record


_CLOSED_LIBRARY = ("T2", "RP2", "N2", "S2", "Sigma")


def _closed_fixture(key: str):
    if key == "T2":
        return hl.torus_grid(3)
    if key == "RP2":
        return hl.rp2_minimal()
    if key == "N2":
        return ac.klein_bottle(3)
    if key == "S2":
        return ac.sphere_boundary()
    if key == "Sigma":
        return hd.heegaard_splitting().sigma
    raise LevelRefinementError(f"unknown closed fixture {key!r}")


@dataclass(frozen=True)
class ClosedLibrary:
    """The closed-surface library measured against its shadows.

    Each entry ``(key, name, (v, e, t), betti)``; ``shadow_self`` is
    True iff the fixture equals its shadow (no free edges, no isolated
    vertices); ``generic_payloads`` are pairwise distinct (measured);
    ``unit_collisions`` records pairs whose constant-unit payloads
    coincide (the weaker descent genuinely collapses: same face count).
    """

    entries: tuple[tuple[str, str, tuple[int, int, int], tuple[int, ...]], ...]
    shadow_self: tuple[bool, ...]
    generic_payloads: tuple[tuple[str, ...], ...]
    unit_collisions: tuple[tuple[str, str], ...]

    def verifies(self) -> bool:
        return self == closed_library()


def _to_small(key: str, fixture) -> ls.SmallComplex:
    return ls.SmallComplex(
        name=key,
        vertices=tuple(fixture.vertices),
        edges=tuple(fixture.edges),
        triangles=tuple(fixture.triangles),
    )


def closed_library() -> ClosedLibrary:
    """Measure the library (fail-closed: every fixture must be its own
    shadow and the labelled generic payloads must be pairwise distinct,
    else the injectivity side of the closure would be false)."""
    entries = []
    shadow_flags = []
    generic_payloads = []
    unit_payloads = []
    for key in _CLOSED_LIBRARY:
        fixture = _closed_fixture(key)
        if not fixture.is_closed_surface():
            raise LevelRefinementError(f"{key} failed its closed-surface screen")
        complex_ = _to_small(key, fixture)
        entries.append(
            (
                key,
                fixture.name,
                (len(complex_.vertices), len(complex_.edges), len(complex_.triangles)),
                complex_.betti_f2(),
            )
        )
        shadow_flags.append(_is_shadow_self(complex_))
        generic_payloads.append(ls.layer_a_phi(complex_, "generic").payload)
        unit_payloads.append(ls.layer_a_phi(complex_, "unit").payload)
    if not all(shadow_flags):
        raise LevelRefinementError(
            "a closed fixture is not its own shadow (screen failure)"
        )
    for i, j in combinations(range(len(generic_payloads)), 2):
        if generic_payloads[i] == generic_payloads[j]:
            raise LevelRefinementError(
                f"generic payloads collide: {_CLOSED_LIBRARY[i]} vs {_CLOSED_LIBRARY[j]}"
            )
    collisions = tuple(
        sorted(
            (_CLOSED_LIBRARY[i], _CLOSED_LIBRARY[j])
            for i, j in combinations(range(len(unit_payloads)), 2)
            if unit_payloads[i] == unit_payloads[j]
        )
    )
    return ClosedLibrary(
        entries=tuple(entries),
        shadow_self=tuple(shadow_flags),
        generic_payloads=tuple(generic_payloads),
        unit_collisions=collisions,
    )


# ---------------------------------------------------------------------------
# Direction 2: the extrinsic level vs abstract isomorphism
# ---------------------------------------------------------------------------


def graph_of_system(system: Sequence[Sequence[tuple[int, int]]], name: str):
    """The abstract graph of a cycle system (frozen 2-11 helper shape)."""
    vertices = tuple(sorted({v for cycle in system for edge in cycle for v in edge}))
    edges = tuple(sorted({tuple(sorted(edge)) for cycle in system for edge in cycle}))
    return ls.SmallComplex(name=name, vertices=vertices, edges=edges, triangles=())


def relabel_sequential(graph: ls.SmallComplex) -> ls.SmallComplex:
    """Relabel vertices to 0..n-1 preserving order (positional map)."""
    mapping = {v: i for i, v in enumerate(graph.vertices)}
    return ls.SmallComplex(
        name=graph.name,
        vertices=tuple(range(len(graph.vertices))),
        edges=tuple(
            sorted(tuple(sorted((mapping[a], mapping[b]))) for a, b in graph.edges)
        ),
        triangles=tuple(
            sorted(tuple(sorted(mapping[v] for v in t)) for t in graph.triangles)
        ),
    )


def cycle_order(cycle: Sequence[tuple[int, int]]) -> tuple[int, ...]:
    """The cyclic vertex walk of a simple cycle, starting at its least
    vertex (fail-closed: every vertex has degree exactly 2)."""
    adjacency: dict[int, list[int]] = {}
    for a, b in cycle:
        adjacency.setdefault(a, []).append(b)
        adjacency.setdefault(b, []).append(a)
    if any(len(neighbors) != 2 for neighbors in adjacency.values()):
        raise LevelRefinementError("cycle_order needs a simple closed cycle")
    start = min(adjacency)
    walk = [start]
    previous: Optional[int] = None
    current = start
    while True:
        nxt = adjacency[current][0]
        if nxt == previous and len(adjacency[current]) == 2:
            nxt = adjacency[current][1]
        if nxt == start:
            break
        walk.append(nxt)
        previous, current = current, nxt
    if len(walk) != len(adjacency):
        raise LevelRefinementError("the walk did not close (not a cycle)")
    return tuple(walk)


def cycle_system_witness(
    system_a: Sequence[Sequence[tuple[int, int]]],
    system_b: Sequence[Sequence[tuple[int, int]]],
) -> Optional[tuple[tuple[int, int], ...]]:
    """An explicit edge-preserving bijection system_a -> system_b, or None.

    Per component: try every dihedral placement of the matched cycle;
    accept when all edges correspond.  The returned map is checked for
    bijectivity and a full two-way edge correspondence before it is
    returned — a measured isomorphism witness, no classification cited.
    """
    if sorted(len(c) for c in system_a) != sorted(len(c) for c in system_b):
        return None
    used = [False] * len(system_b)
    mapping: dict[int, int] = {}
    for cycle_a in system_a:
        walk_a = cycle_order(cycle_a)
        edges_a = {tuple(sorted(e)) for e in cycle_a}
        matched = None
        for j, cycle_b in enumerate(system_b):
            if used[j] or len(cycle_b) != len(cycle_a):
                continue
            walk_b = cycle_order(cycle_b)
            edges_b = {tuple(sorted(e)) for e in cycle_b}
            for shift in range(len(walk_b)):
                for direction in (0, 1):
                    rotated = walk_b[shift:] + walk_b[:shift]
                    if direction:
                        rotated = (rotated[0],) + tuple(reversed(rotated[1:]))
                    candidate = dict(zip(walk_a, rotated))
                    image = {
                        tuple(sorted((candidate[a], candidate[b]))) for a, b in edges_a
                    }
                    if image == edges_b:
                        matched = (j, candidate)
                        break
                if matched is not None:
                    break
            if matched is not None:
                break
        if matched is None:
            return None
        used[matched[0]] = True
        mapping.update(matched[1])
    if len(set(mapping.values())) != len(mapping):
        return None
    edges_a = {tuple(sorted(e)) for cycle in system_a for e in cycle}
    edges_b = {tuple(sorted(e)) for cycle in system_b for e in cycle}
    image = {tuple(sorted((mapping[a], mapping[b]))) for a, b in edges_a}
    if image != edges_b:
        return None
    return tuple(sorted(mapping.items()))


def _ring_payload(graph: ls.SmallComplex) -> tuple:
    """A name-free payload of the canonical graph-ring table."""
    algebra = ls.graph_ring_table(graph)
    return (algebra.dimension, tuple(algebra.unit), tuple(tuple(r) for r in algebra.table))


_LINKED = (ls._HOPF_A, ls._HOPF_B)


def _system_signature(system) -> tuple[int, ...]:
    return tuple(sorted(len(cycle) for cycle in system))


def _disjoint_pairs(mesh, signature: tuple[int, ...]):
    """Every vertex-disjoint pair of the signature, each unordered pair
    once, in deterministic order (for equal component lengths the
    positional order of the shared cycle list is used)."""
    cycles = dc.simple_cycles(mesh, max_length=6)
    if signature[0] == signature[1]:
        pool = [c for c in cycles if len(c) == signature[0]]
        candidates = list(combinations(range(len(pool)), 2))
        pairs = [(pool[i], pool[j]) for i, j in candidates]
    else:
        left = [c for c in cycles if len(c) == signature[0]]
        right = [c for c in cycles if len(c) == signature[1]]
        pairs = [(a, b) for a in left for b in right]
    out = []
    for a, b in pairs:
        vertices_a = {v for e in a for v in e}
        vertices_b = {v for e in b for v in e}
        if vertices_a & vertices_b:
            continue
        out.append((a, b))
    return tuple(out)


@dataclass(frozen=True)
class LkDistribution:
    """The measured lk landscape of one signature in the frozen mesh."""

    signature: tuple[int, ...]
    pair_count: int
    distribution: tuple[tuple[int, int], ...]
    examples: tuple[tuple[int, tuple[tuple[tuple[int, int], ...], ...]], ...]

    def verifies(self) -> bool:
        return self == lk_distribution(self.signature)


def lk_distribution(signature: tuple[int, ...]) -> LkDistribution:
    """Measure lk over every disjoint pair of the signature (frozen
    engine, deterministic order; examples are the first pair of each
    lk value in that order)."""
    mesh = dc.product_sphere_boundary()
    pairs = _disjoint_pairs(mesh, signature)
    counts: dict[int, int] = {}
    examples: dict[int, tuple] = {}
    for a, b in pairs:
        value = dc.linking_number(mesh, a, b).value
        counts[value] = counts.get(value, 0) + 1
        examples.setdefault(value, (a, b))
    if not pairs:
        raise LevelRefinementError(f"no disjoint pairs for signature {signature}")
    return LkDistribution(
        signature=signature,
        pair_count=len(pairs),
        distribution=tuple(sorted(counts.items())),
        examples=tuple(
            (value, examples[value]) for value in sorted(examples)
        ),
    )


def _first_unlinked_45() -> tuple[tuple[tuple[int, int], ...], tuple[tuple[int, int], ...]]:
    """The first disjoint (4, 5) pair with lk = 0 in the deterministic
    enumeration (fail-closed if none exists)."""
    mesh = dc.product_sphere_boundary()
    for a, b in _disjoint_pairs(mesh, (4, 5)):
        if dc.linking_number(mesh, a, b).value == 0:
            return (a, b)
    raise LevelRefinementError("no unlinked (4, 5) pair found in the mesh")


@dataclass(frozen=True)
class RefinementRow:
    """The abstract-vs-embedded strictness row.

    ``abstract_payloads`` must agree (isomorphism witness, signature,
    union betti, canonical ring table — all intrinsic), the recorded
    ``alexander_payloads`` carry the complement betti tables (measured
    content: they agree here and do NOT separate), and
    ``extrinsic_payloads`` must differ (lk and the complement cup
    anchors).  Fail-closed both ways.
    """

    row_id: str
    left: str
    right: str
    abstract_payloads: tuple[tuple, tuple]
    alexander_payloads: tuple[tuple, tuple]
    extrinsic_payloads: tuple[tuple, tuple]
    witness: tuple[tuple[int, int], ...]
    note: str

    def payload_ok(self) -> bool:
        return (
            self.abstract_payloads[0] == self.abstract_payloads[1]
            and self.extrinsic_payloads[0] != self.extrinsic_payloads[1]
        )

    def verifies(self) -> bool:
        if not self.payload_ok():
            return False
        return self == row_abstract_vs_embedded()


def row_abstract_vs_embedded() -> RefinementRow:
    """Build the row: the frozen linked (4, 5) pair vs the measured
    unlinked (4, 5) pair — the same abstract complex, two embeddings."""
    unlinked = _first_unlinked_45()
    linked = _LINKED
    mesh = dc.product_sphere_boundary()
    witness = cycle_system_witness(linked, unlinked)
    if witness is None:
        raise LevelRefinementError(
            "no abstract isomorphism between the linked and unlinked pairs; "
            "the agreement side of the row cannot be certified"
        )
    graph_l = graph_of_system(linked, "linked-4-5-abstract")
    graph_u = graph_of_system(unlinked, "unlinked-4-5-abstract")
    abstract_payloads = []
    for graph, system in ((graph_l, linked), (graph_u, unlinked)):
        abstract_payloads.append(
            (
                "abstract",
                _system_signature(system),
                graph.betti_f2(),
                _ring_payload(graph),
            )
        )
    if abstract_payloads[0] != abstract_payloads[1]:
        raise LevelRefinementError(
            "the intrinsic payloads differ; the row cannot be built"
        )
    profiles = []
    for system in (linked, unlinked):
        profile = ls.embedded_profile(mesh, system)
        profiles.append(
            (("embedded", profile[0], tuple(tuple(r) for r in profile[2])))
        )
    if profiles[0] == profiles[1]:
        raise LevelRefinementError(
            "the extrinsic profiles agree; no separation to certify"
        )
    alexanders = []
    for system in (linked, unlinked):
        record = ch_alexander(mesh, system)
        alexanders.append(record)
    return RefinementRow(
        row_id="abstract-vs-embedded",
        left="linked-4-5",
        right="unlinked-4-5",
        abstract_payloads=tuple(abstract_payloads),
        alexander_payloads=tuple(alexanders),
        extrinsic_payloads=tuple(profiles),
        witness=witness,
        note=(
            "the same abstract complex (a 4-cycle disjoint from a 5-cycle; "
            "explicit dihedral witness, identical graded homology and "
            "canonical ring tables) placed twice in the one frozen mesh: "
            "lk = 1 vs lk = 0 and complement cup anchors swapped-vs-zero; "
            "the complement betti tables agree (Alexander does not separate)"
        ),
    )


def ch_alexander(mesh, system) -> tuple[int, ...]:
    """The complement betti table of a system (frozen 2-10 engine)."""
    record = ch.alexander_record(
        mesh, ch.system_from_cycles("row", tuple(system), mesh)
    )
    return tuple(record.measured_betti)


# ---------------------------------------------------------------------------
# The widened table
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RefinementTable:
    """The widened separation table with full replay."""

    statement: str
    fiber: FiberSlice
    library: ClosedLibrary
    triangles: LkDistribution
    signature_45: LkDistribution
    row: RefinementRow

    def verifies(self) -> bool:
        return (
            self.statement == REFINEMENT_STATEMENT
            and self.fiber.verifies()
            and self.library.verifies()
            and self.triangles.verifies()
            and self.signature_45.verifies()
            and self.row.verifies()
        )


def refinement_table() -> RefinementTable:
    """Build and replay the widened table (fail-closed)."""
    table = RefinementTable(
        statement=REFINEMENT_STATEMENT,
        fiber=phi_fiber_slice(),
        library=closed_library(),
        triangles=lk_distribution((3, 3)),
        signature_45=lk_distribution((4, 5)),
        row=row_abstract_vs_embedded(),
    )
    if not table.verifies():
        raise LevelRefinementError("the refinement table failed its replay")
    return table
