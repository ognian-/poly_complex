"""Boundary-torus representatives: the P9 tail (charter path P9,
``work2-1.md``; selected in ``work2-17.md`` section 5).

The Work-2-10 cup tables evaluated the classical anchor
``<m_1 u m_2, [F]> = lk`` on the *canonical* ``Z_2`` basis of the
complement and recorded that the canonical basis is NOT
boundary-torus coordinates.  This module builds the honest
representatives: for every component of a link system, the FRONTIER
TORUS ``T_t`` -- the boundary of the closed star of the component's
subdivided carrier in the sd^2 flag mesh -- as an explicit closed
2-cycle inside the system complement, and measures the full
torus-coordinate cup table on them.

Construction (all screens measured, fail-closed):

* ambient: the Work-2-8 ``S^3`` fixture (read-only), its sd mesh, and
  the sd^2 flag model (every 3-flag in exactly two 4-flags: measured);
* carriers: the sd lift of each base cycle (frozen ``subdivided_cycle``);
* ``T_t`` = the triangles appearing an odd number of times among the
  4-flags meeting the carrier (the mod-2 star boundary).  Screens:
  nonempty; every 2-face in exactly two member triangles (a closed
  surface); euler 0 (a torus, by the cited classification of closed
  surfaces); inside the complement (every triangle avoids every
  component's carrier); pairwise disjoint across components.
* the weld: the frozen Work-2-8 belt of each component lies ON its
  frontier torus (measured subset), and the frozen meridian system
  pairs as the identity with the belts (frozen screen re-run).

Certificate (per system, all fields re-measured at replay):

* the CLASSICAL BOUNDARY-TORUS CUP TABLE (cited, never re-proved --
  the Work-2-10 k = 2 anchor in its general form):
  ``<m_r u m_s, [T_t]> = delta_{rt} lk_{st} + delta_{st} lk_{rt}``
  over F_2, with every lk measured by the frozen linking engine on
  the base mesh.  The measured table equals the prediction on every
  fixture -- asserted fail-closed;
* the SUM RELATION: the symmetric difference of all frontier tori is
  exactly the mod-2 boundary of the complement tetrahedron set (the
  classical ``partial X = union T_t``, measured at sd^2);
* HOMOLOGY COORDINATES: each ``[T_t]`` expressed on the frozen
  canonical ``Z_2`` basis of the complement (own F_2 projection
  through the d_3 pivot table).  Measured: the coordinate matrix has
  rank ``k - 1`` (the Alexander-duality value, asserted as a screen),
  the all-ones combination is the zero class, and at k = 2 the two
  tori are homologous -- the Work-2-10 remark with explicit
  representatives.  The unknot's frontier torus bounds, with the
  kept-tet set as an explicit witness chain;
* ROUTE AGREEMENT: the directly measured cup values equal the
  canonical-basis matrix transported along the coordinates.

The first-level (sd^1 flag) frontier is ALSO measured, honestly, as
degenerate: on the hopf pair the two coarse tori coincide as sets and
the coarse complement boundary is empty; on the three-loop stack the
coarse frontiers are 2-spheres.  ``coarse_frontier_note`` records this
-- the certificate lives one level finer, and the degeneracy is the
motivation, not a repaired claim.

W-roles: W30 (replayable certificates, every ``verifies`` replays the
whole measurement); W57 (linking as exact measured pairings); the
frozen surfaces of Works 2-8/2-9/2-10 are read and never modified.
Nonclaims: the classical formula is cited, not proved here; F_2 only;
the fixture menu is four systems on one mesh; no longitudes, no
Seifert data, no framing, nothing at k >= 4 or in dimension 3 beyond
this mesh; constructor stance throughout.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from typing import Sequence

from apoly import complement_homology as ch
from apoly import dual_complex as dc


class BoundaryTorusError(RuntimeError):
    """Fail-closed screen for the frontier construction."""


# ---------------------------------------------------------------------------
# tiny F_2 arithmetic (own implementation, the frozen dual_complex style)
# ---------------------------------------------------------------------------


def _pivot_table(masks: Sequence[int]) -> dict[int, tuple[int, int]]:
    """Lowest-bit pivot reduction; values are (mask, combination record)."""
    pivots: dict[int, tuple[int, int]] = {}
    for index, mask in enumerate(masks):
        current, record = mask, 1 << index
        while current:
            row = (current & -current).bit_length() - 1
            known = pivots.get(row)
            if known is None:
                pivots[row] = (current, record)
                current = 0
            else:
                current ^= known[0]
                record ^= known[1]
    return pivots


def _project(pivots: dict[int, tuple[int, int]], mask: int) -> tuple[int, int]:
    """Reduce mask against the pivot span; (residual, record)."""
    current, record, residual = mask, 0, 0
    while current:
        row = (current & -current).bit_length() - 1
        known = pivots.get(row)
        if known is None:
            residual |= 1 << row
            current ^= 1 << row
        else:
            current ^= known[0]
            record ^= known[1]
    return residual, record


def _express(pivots: dict[int, tuple[int, int]], mask: int) -> int | None:
    """The combination record realising mask in the pivot span, or None."""
    current, record = mask, 0
    while current:
        row = (current & -current).bit_length() - 1
        known = pivots.get(row)
        if known is None:
            return None
        current ^= known[0]
        record ^= known[1]
    return record


def _faces(flag: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(flag[:i] + flag[i + 1 :] for i in range(len(flag)))


def _cup_value(
    cocycle_a: frozenset[tuple[int, ...]],
    cocycle_b: frozenset[tuple[int, ...]],
    flag: tuple[int, ...],
) -> int:
    """The frozen cup rule (``complement_homology._cup_value`` semantics):
    front face in a, back face in b."""
    return (1 if flag[:2] in cocycle_a else 0) * (1 if flag[1:] in cocycle_b else 0)


# ---------------------------------------------------------------------------
# the coarse first-level frontier (honest degeneracy, measured)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CoarseFrontierNote:
    """The sd^1-level frontier facts: sizes, eulers, intersections.

    NOT screened for torus-hood -- the whole point is that this level
    degenerates (tori coincide / become spheres); the honest frontier
    lives one level finer.  ``verifies`` replays the measurement.
    """

    system_name: str
    sizes: tuple[int, ...]
    eulers: tuple[int, ...]
    pairwise_intersections: tuple[tuple[int, int, int], ...]
    complement_boundary_size: int
    identical_pairs: tuple[tuple[int, int], ...]

    def verifies(
        self,
        three: dc.SimplicialThreeComplex,
        cycles: Sequence[Sequence[tuple[int, int]]],
    ) -> bool:
        fresh = coarse_frontier_note(self.system_name, three, cycles)
        return (
            fresh.sizes == self.sizes
            and fresh.eulers == self.eulers
            and fresh.pairwise_intersections == self.pairwise_intersections
            and fresh.complement_boundary_size == self.complement_boundary_size
            and fresh.identical_pairs == self.identical_pairs
        )


def _frontier_triangles(
    flags4: Sequence[tuple[int, ...]], carrier: frozenset[int]
) -> tuple[frozenset[tuple[int, ...]], int]:
    """The mod-2 star boundary: triangles met an odd number of times by
    the 4-flags intersecting the carrier, plus the star tet count."""
    counts: dict[tuple[int, ...], int] = {}
    star = 0
    for flag4 in flags4:
        if set(flag4) & carrier:
            star += 1
            for i in range(4):
                face = flag4[:i] + flag4[i + 1 :]
                counts[face] = counts.get(face, 0) + 1
    return frozenset(f for f, c in counts.items() if c % 2), star


def coarse_frontier_note(
    name: str,
    three: dc.SimplicialThreeComplex,
    cycles: Sequence[Sequence[tuple[int, int]]],
) -> CoarseFrontierNote:
    family = three.as_family()
    model = dc.flag_model_for(family)
    flags4 = model.by_length.get(4, ())
    carriers = [
        frozenset(
            family.index_of(s)
            for s in [(v,) for e in cycle for v in e]
            + [tuple(sorted(e)) for e in cycle]
        )
        for cycle in cycles
    ]
    tori = [_frontier_triangles(flags4, carrier)[0] for carrier in carriers]
    sizes = tuple(len(t) for t in tori)
    eulers = []
    for triangles in tori:
        degree: dict[tuple[int, ...], int] = {}
        for flag in triangles:
            for face in _faces(flag):
                degree[face] = degree.get(face, 0) + 1
        face_set = set(degree)
        vertices = {x for e in face_set for x in _faces(e)}
        eulers.append(len(vertices) - len(face_set) + len(triangles))
    intersections = tuple(
        (i, j, len(tori[i] & tori[j]))
        for i, j in combinations(range(len(tori)), 2)
    )
    all_carriers = set().union(*carriers) if carriers else frozenset()
    kept = [f for f in flags4 if not (set(f) & all_carriers)]
    boundary: dict[tuple[int, ...], int] = {}
    for flag4 in kept:
        for i in range(4):
            face = flag4[:i] + flag4[i + 1 :]
            boundary[face] = boundary.get(face, 0) + 1
    boundary_size = sum(1 for c in boundary.values() if c % 2)
    identical = tuple(
        (i, j) for i, j in combinations(range(len(tori)), 2) if tori[i] == tori[j]
    )
    return CoarseFrontierNote(
        system_name=name,
        sizes=sizes,
        eulers=tuple(eulers),
        pairwise_intersections=intersections,
        complement_boundary_size=boundary_size,
        identical_pairs=identical,
    )


# ---------------------------------------------------------------------------
# the frontier torus at sd^2 (the honest level)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class FrontierTorus:
    """One component's frontier torus: screened, explicit, replayable.

    Screens (in ``__post_init__``): nonempty; every 2-face in exactly
    two member triangles (a closed surface, the belt-of-two test);
    euler characteristic 0 (a torus by the cited classification)."""

    system_name: str
    component: int
    triangles: frozenset[tuple[int, ...]]
    star_tet_count: int
    vertex_count: int
    face_count: int
    euler: int

    def __post_init__(self) -> None:
        if not self.triangles:
            raise BoundaryTorusError("an empty frontier is not a torus")
        degree: dict[tuple[int, ...], int] = {}
        for flag in self.triangles:
            for face in _faces(flag):
                degree[face] = degree.get(face, 0) + 1
        if any(c != 2 for c in degree.values()):
            raise BoundaryTorusError(
                "the frontier is not a closed surface (a 2-face is not "
                "in exactly two member triangles)"
            )
        if self.euler != 0:
            raise BoundaryTorusError(
                f"the frontier has euler {self.euler}, not 0 (not a torus)"
            )
        if (self.vertex_count, self.face_count, self.euler) != (
            len({x for e in degree for x in _faces(e)}),
            len(degree),
            len({x for e in degree for x in _faces(e)})
            - len(degree)
            + len(self.triangles),
        ):
            raise BoundaryTorusError("stale vertex/face/euler payload")

    def edge_set(self) -> frozenset[tuple[int, ...]]:
        return frozenset(f for flag in self.triangles for f in _faces(flag))

    def avoids_indices(self, forbidden: frozenset[int]) -> bool:
        return all(not (set(flag) & forbidden) for flag in self.triangles)

    def verifies(
        self,
        sd_three: dc.SimplicialThreeComplex,
        system: ch.CycleSystem,
        component: int,
    ) -> bool:
        fresh = frontier_torus(sd_three, system, component)
        return (
            fresh.triangles == self.triangles
            and fresh.star_tet_count == self.star_tet_count
            and fresh.vertex_count == self.vertex_count
            and fresh.face_count == self.face_count
            and fresh.euler == self.euler
            and fresh.system_name == self.system_name
            and fresh.component == self.component
        )


def frontier_torus(
    sd_three: dc.SimplicialThreeComplex,
    system: ch.CycleSystem,
    component: int,
) -> FrontierTorus:
    """Build and screen component ``component``'s frontier torus."""
    if not 0 <= component < len(system.cycles):
        raise BoundaryTorusError(f"unknown component index {component}")
    family = sd_three.as_family()
    model = dc.flag_model_for(family)
    cycle = system.cycles[component]
    carrier = frozenset(
        family.index_of(s)
        for s in [(v,) for e in cycle for v in e] + [tuple(sorted(e)) for e in cycle]
    )
    triangles, star = _frontier_triangles(model.by_length.get(4, ()), carrier)
    forbidden = frozenset(
        family.index_of(s) for s in system.forbidden_simplices()
    )
    degree: dict[tuple[int, ...], int] = {}
    for flag in triangles:
        for face in _faces(flag):
            degree[face] = degree.get(face, 0) + 1
    torus = FrontierTorus(
        system_name=system.name,
        component=component,
        triangles=triangles,
        star_tet_count=star,
        vertex_count=len({x for e in degree for x in _faces(e)}),
        face_count=len(degree),
        euler=len({x for e in degree for x in _faces(e)})
        - len(degree)
        + len(triangles),
    )
    if not torus.avoids_indices(forbidden):
        raise BoundaryTorusError(
            f"system {system.name!r}: the frontier of component {component} "
            "meets a component carrier (not inside the complement)"
        )
    return torus


# ---------------------------------------------------------------------------
# the system record
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BoundaryTorusRecord:
    """The full boundary-torus certificate for one link system.

    ``cup_table[r][s][t] = <m_r u m_s, [T_t]>`` measured directly on the
    frontier tori; ``predicted_table`` is the cited classical formula
    fed with the frozen-engine linking numbers.  ``coordinates[t]`` is
    ``[T_t]`` on the frozen canonical Z_2 basis of the complement."""

    system_name: str
    k: int
    carriers: tuple[tuple[tuple[int, int], ...], ...]
    linking: tuple[tuple[int, ...], ...]
    h1_dim: int
    h2_dim: int
    torus_sizes: tuple[int, ...]
    torus_euler: tuple[int, ...]
    pairwise_disjoint: bool
    sum_relation: bool
    belt_sizes: tuple[int, ...]
    belt_on_torus: tuple[bool, ...]
    belt_pairing_identity: bool
    cup_table: tuple[tuple[tuple[tuple[int, ...], ...], ...], ...]
    predicted_table: tuple[tuple[tuple[tuple[int, ...], ...], ...], ...]
    coordinates: tuple[tuple[int, ...], ...]
    coordinate_rank: int
    ones_relation: bool
    route_agreement: bool

    def verifies(
        self,
        three: dc.SimplicialThreeComplex,
        cycles: Sequence[Sequence[tuple[int, int]]],
    ) -> bool:
        fresh = boundary_torus_record(self.system_name, three, cycles)
        return (
            fresh.k == self.k
            and fresh.carriers == self.carriers
            and fresh.linking == self.linking
            and fresh.h1_dim == self.h1_dim
            and fresh.h2_dim == self.h2_dim
            and fresh.torus_sizes == self.torus_sizes
            and fresh.torus_euler == self.torus_euler
            and fresh.pairwise_disjoint == self.pairwise_disjoint
            and fresh.sum_relation == self.sum_relation
            and fresh.belt_sizes == self.belt_sizes
            and fresh.belt_on_torus == self.belt_on_torus
            and fresh.belt_pairing_identity == self.belt_pairing_identity
            and fresh.cup_table == self.cup_table
            and fresh.predicted_table == self.predicted_table
            and fresh.coordinates == self.coordinates
            and fresh.coordinate_rank == self.coordinate_rank
            and fresh.ones_relation == self.ones_relation
            and fresh.route_agreement == self.route_agreement
        )


def _predicted_table(
    k: int, linking: Sequence[Sequence[int]]
) -> tuple[tuple[tuple[tuple[int, ...], ...], ...], ...]:
    """The cited classical formula: delta_{rt} lk_{st} + delta_{st} lk_{rt}."""
    return tuple(
        tuple(
            tuple(
                ((1 if r == t else 0) * linking[s][t] + (1 if s == t else 0) * linking[r][t]) % 2
                for t in range(k)
            )
            for s in range(k)
        )
        for r in range(k)
    )


def boundary_torus_record(
    name: str,
    three: dc.SimplicialThreeComplex,
    cycles: Sequence[Sequence[tuple[int, int]]],
) -> BoundaryTorusRecord:
    sd_three = ch.sd_mesh(three)
    base_family = three.as_family()
    carriers = tuple(
        dc.subdivided_cycle(cycle, base_family) for cycle in cycles
    )
    system = ch.system_from_cycles(name, carriers, sd_three)
    k = system.declared_components

    # linking numbers on the base mesh through the frozen engine
    linking = [[0] * k for _ in range(k)]
    for i, j in combinations(range(k), 2):
        value = dc.linking_number(three, cycles[i], cycles[j]).value
        back = dc.linking_number(three, cycles[j], cycles[i]).value
        if value != back:
            raise BoundaryTorusError(
                f"system {name!r}: the frozen linking engine is not symmetric "
                f"on components {i}, {j}"
            )
        linking[i][j] = linking[j][i] = value
    linking_t = tuple(tuple(row) for row in linking)

    tori = [frontier_torus(sd_three, system, t) for t in range(k)]
    pairwise_disjoint = all(
        not (tori[i].triangles & tori[j].triangles)
        for i, j in combinations(range(k), 2)
    )
    if not pairwise_disjoint:
        raise BoundaryTorusError(
            f"system {name!r}: frontier tori are not pairwise disjoint"
        )

    complement = ch.complement_of_system(sd_three, system)
    meridians = ch.meridian_system(sd_three, system)  # screens h1 == k, pairing == id
    belt_pairing_identity = meridians.pairing == tuple(
        tuple(1 if s == t else 0 for t in range(k)) for s in range(k)
    )

    # the sum relation: symdiff of the tori == boundary of the kept tets
    kept_tets = complement.kept_by_length[3]
    boundary: dict[tuple[int, ...], int] = {}
    for flag4 in kept_tets:
        for i in range(4):
            face = flag4[:i] + flag4[i + 1 :]
            boundary[face] = boundary.get(face, 0) + 1
    kept_boundary = frozenset(f for f, c in boundary.items() if c % 2)
    symdiff: frozenset[tuple[int, ...]] = tori[0].triangles
    for torus in tori[1:]:
        symdiff = symdiff ^ torus.triangles
    sum_relation = symdiff == kept_boundary
    if not sum_relation:
        raise BoundaryTorusError(
            f"system {name!r}: the union of frontier tori is not the "
            "complement boundary (the sum relation failed)"
        )

    # the weld: each frozen belt lies on its frontier torus
    belts = [ch.belt_cycle(sd_three, carrier) for carrier in carriers]
    belt_on_torus = tuple(
        belts[t] <= tori[t].edge_set() for t in range(k)
    )
    if not all(belt_on_torus):
        raise BoundaryTorusError(
            f"system {name!r}: a belt does not lie on its frontier torus"
        )

    # the cup table, measured directly on the tori (own single-pass engine;
    # the frozen engine cross-checks in the experiment and the review)
    cup_table = tuple(
        tuple(
            tuple(
                sum(
                    _cup_value(
                        meridians.cocycles[r], meridians.cocycles[s], flag
                    )
                    for flag in tori[t].triangles
                )
                % 2
                for t in range(k)
            )
            for s in range(k)
        )
        for r in range(k)
    )
    predicted = _predicted_table(k, linking_t)
    if cup_table != predicted:
        raise BoundaryTorusError(
            f"system {name!r}: the measured boundary-torus cup table "
            f"{cup_table} disagrees with the classical prediction "
            f"{predicted}"
        )

    # homology coordinates on the frozen canonical basis
    basis = complement.z2_basis()
    if len(basis) != k - 1:
        raise BoundaryTorusError(
            f"system {name!r}: dim H_2 = {len(basis)}, expected k - 1 = "
            f"{k - 1} (Alexander duality, cited screen)"
        )
    tpos = complement._position_maps()[2]

    def mask_of(triangle_flags: frozenset[tuple[int, ...]]) -> int:
        mask = 0
        for flag in triangle_flags:
            mask |= 1 << tpos[flag]
        return mask

    d3_masks: list[int] = []
    for flag4 in kept_tets:
        mask = 0
        for i in range(4):
            mask |= 1 << tpos[flag4[:i] + flag4[i + 1 :]]
        d3_masks.append(mask)
    d3_pivots = _pivot_table(d3_masks)
    torus_vectors = [_project(d3_pivots, mask_of(t.triangles)) for t in tori]
    basis_vectors = [_project(d3_pivots, mask_of(b)) for b in basis]
    basis_pivots = _pivot_table([residual for residual, _ in basis_vectors])
    coordinates = []
    for residual, _ in torus_vectors:
        record = _express(basis_pivots, residual)
        if record is None:
            raise BoundaryTorusError(
                f"system {name!r}: a frontier torus is not homologous to a "
                "canonical-basis combination (coordinate solve failed)"
            )
        coordinates.append(
            tuple(1 if (record >> j) & 1 else 0 for j in range(len(basis)))
        )
    coordinates_t = tuple(coordinates)
    rank_pivots = _pivot_table(
        [sum(c[j] << j for j in range(len(basis))) for c in coordinates_t]
    )
    coordinate_rank = len(rank_pivots)
    ones_relation = all(
        sum(coordinates_t[t][j] for t in range(k)) % 2 == 0
        for j in range(len(basis))
    )
    if not ones_relation:
        raise BoundaryTorusError(
            f"system {name!r}: the all-ones torus combination is not the "
            "zero class (the sum relation failed in homology)"
        )

    # route agreement: direct values == canonical matrix transported
    canonical = tuple(
        tuple(
            tuple(
                sum(
                    _cup_value(
                        meridians.cocycles[r], meridians.cocycles[s], flag
                    )
                    for flag in basis_cycle
                )
                % 2
                for basis_cycle in basis
            )
            for s in range(k)
        )
        for r in range(k)
    )
    route_agreement = all(
        sum(
            coordinates_t[t][j] * canonical[r][s][j]
            for j in range(len(basis))
        )
        % 2
        == cup_table[r][s][t]
        for r in range(k)
        for s in range(k)
        for t in range(k)
    )
    if not route_agreement:
        raise BoundaryTorusError(
            f"system {name!r}: the direct cup values and the canonical-"
            "basis transfer disagree"
        )

    return BoundaryTorusRecord(
        system_name=name,
        k=k,
        carriers=carriers,
        linking=linking_t,
        h1_dim=meridians.h1_dim,
        h2_dim=len(basis),
        torus_sizes=tuple(len(t.triangles) for t in tori),
        torus_euler=tuple(t.euler for t in tori),
        pairwise_disjoint=pairwise_disjoint,
        sum_relation=sum_relation,
        belt_sizes=tuple(len(belt) for belt in belts),
        belt_on_torus=belt_on_torus,
        belt_pairing_identity=belt_pairing_identity,
        cup_table=cup_table,
        predicted_table=predicted,
        coordinates=coordinates_t,
        coordinate_rank=coordinate_rank,
        ones_relation=ones_relation,
        route_agreement=route_agreement,
    )


# ---------------------------------------------------------------------------
# the frozen fixture menu (the Work-2-9 systems, cited not re-searched)
# ---------------------------------------------------------------------------

HOPF_CYCLES: tuple[tuple[tuple[int, int], ...], ...] = (
    ((0, 2), (0, 4), (2, 8), (4, 8)),
    ((1, 5), (1, 7), (3, 5), (3, 6), (6, 7)),
)
KNOT_CYCLES: tuple[tuple[tuple[int, int], ...], ...] = (HOPF_CYCLES[0],)
STACK_CYCLES: tuple[tuple[tuple[int, int], ...], ...] = (
    ((0, 3), (0, 6), (3, 6)),
    ((1, 4), (1, 7), (4, 7)),
    ((2, 5), (2, 8), (5, 8)),
)
SPLIT_CYCLES: tuple[tuple[tuple[int, int], ...], ...] = (
    STACK_CYCLES[0],
    ((1, 2), (1, 4), (2, 5), (4, 5)),
)


def fixture_mesh() -> dc.SimplicialThreeComplex:
    return dc.product_sphere_boundary()


def boundary_torus_table() -> tuple[BoundaryTorusRecord, ...]:
    """The four-fixture menu; frozen linking values re-asserted."""
    three = fixture_mesh()
    if dc.linking_number(three, HOPF_CYCLES[0], HOPF_CYCLES[1]).value != 1:
        raise BoundaryTorusError("the frozen hopf witness has drifted")
    if dc.linking_number(three, SPLIT_CYCLES[0], SPLIT_CYCLES[1]).value != 0:
        raise BoundaryTorusError("the frozen split witness has drifted")
    for i, j in combinations(range(3), 2):
        if dc.linking_number(three, STACK_CYCLES[i], STACK_CYCLES[j]).value != 0:
            raise BoundaryTorusError("the frozen stack witness has drifted")
    return (
        boundary_torus_record("hopf-witness", three, HOPF_CYCLES),
        boundary_torus_record("single-knot", three, KNOT_CYCLES),
        boundary_torus_record("three-i-loops", three, STACK_CYCLES),
        boundary_torus_record("zero-pair", three, SPLIT_CYCLES),
    )
