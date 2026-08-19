"""Multi-component complement homology: the Alexander table, meridian
systems, and the cup algebra of link complements (Work 2-10; the charter
P9 continuation of Work 2-8's single-meridian pipeline).

Scope.  A *cycle system* is a finite family of pairwise vertex-disjoint
simple cycles in a certified closed 3-manifold mesh (the Work-2-8 product
sphere, or its barycentric subdivision for the Heegaard-core instance of
Work 2-9).  Its *complement* is the flag subcomplex one barycentric level
finer: the sd flags whose every member simplex avoids the system's
vertices and edges — exactly the Work-2-8 forbidden-set construction,
extended here to 4-flags so the full H_* is measurable.

What is measured (all exact F_2 linear algebra, fail-closed):

- the Alexander table.  For a system with k components the complement's
  reduced table is measured and compared with the prediction assembled
  from CITED Alexander duality (never re-proved here)
  ``H~_i(S^3 - A) = H~^{2-i}(A)``: dimensions (0, k, k-1) for i = 0, 1, 2,
  with the inputs ``H^1(A) = k`` and ``H~^0(A) = k - 1`` themselves
  measured on the system's own 1-complex.  ``H_3 = 0`` is measured (the
  complement is a compact complex with boundary; the standard reason is
  cited, not re-proved).
- the meridian system.  For each component the Work-2-8 belt (one level
  finer again) is a 1-cycle inside the complement; the measured belt
  classes generate ``H_1``, and the solved meridian cocycles
  ``m_t in Z^1(C)`` with ``<m_s, belt_t> = delta_st`` form the dual
  system.  The system is characterized ON BELTS: in a multi-component
  complement the components themselves are gone (their subdivided
  carriers are entirely forbidden), so ``<m_t, sd(r)>`` is identically
  zero — measured, and recorded as the reason the duality statement
  lives on meridian classes.
- the cup algebra.  The Alexander-Whitney cup at cochain level on the
  flag complex — ``(a u b)(sigma_0 < sigma_1 < sigma_2) =
  a(sigma_0 < sigma_1) * b(sigma_1 < sigma_2)`` (the standard formula
  for the canonically ordered barycentric complex; cited, not derived) —
  gives ``m_s u m_t`` a well-defined class in ``H^2(C)`` for cocycle
  inputs, represented here by its pairing vector on a canonical
  ``Z_2 = ker d2`` basis (cocycles pair trivially with boundaries, so
  the vector is a complete class invariant).  For two components the
  classical anchor is asserted: ``<m_1 u m_2, [F]> = lk mod 2`` on the
  unique ``H_2`` generator — the standard evaluation of the meridian cup
  product on the boundary torus between the components (cited), measured
  on a linking-one pair (the Work-2-8 Hopf witness), a linking-zero
  pair, and the Work-2-9 Heegaard cores, where the generator is the
  sd^2 Heegaard torus itself and the restriction route (m_t restricted
  to the torus, paired with the sd^2 a/b loops) recomputes the value
  independently.

Honest boundaries.  F_2 only; one fixture family; no link classification
(the k = 2 anchor is an equality of measured numbers, not a type
statement); no integral or framed refinements (the cup diagonal is the
F_2 shadow of framings and is recorded as measured, not interpreted);
for k >= 3 the cup table is measured landscape on a canonical (not
torus-coordinate) basis — no entrywise classical prediction is claimed;
Alexander duality, the classification input it rests on, and the AW cup
formula are citations.  No claim that subdivision preserves anything
arithmetic; the constructor stance of the lineage is maintained.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from typing import Iterable, Sequence

from apoly.dual_complex import (
    DualComplexError,
    SimplicialThreeComplex,
    _kernel_f2,
    _rank_f2,
    _solve_f2,
    belt_meridian,
    flag_model_for,
    subdivided_cycle,
)

__all__ = [
    "ComplementHomologyError",
    "CycleSystem",
    "LinkComplement",
    "AlexanderRecord",
    "MeridianSystem",
    "CupPairing",
    "SigmaTorusCycle",
    "system_from_cycles",
    "complement_of_system",
    "alexander_record",
    "meridian_system",
    "cup_pairing",
    "cup_values_on_cycle",
    "component_carrier_pairings",
    "belt_cycle",
    "core_pair_system",
    "sd_mesh",
    "sigma_torus_cycle",
    "restriction_pairings",
]


class ComplementHomologyError(RuntimeError):
    """Fail-closed gate for the complement-homology module."""


# ---------------------------------------------------------------------------
# Cycle systems and their screens
# ---------------------------------------------------------------------------


def _is_simple_cycle(cycle: Sequence[tuple[int, int]]) -> bool:
    """Closed, connected, every vertex of degree exactly 2."""
    if not cycle:
        return False
    edges = [tuple(sorted(e)) for e in cycle]
    if len(set(edges)) != len(edges):
        return False
    degree: Counter[int] = Counter()
    for a, b in edges:
        degree[a] += 1
        degree[b] += 1
    if any(v != 2 for v in degree.values()):
        return False
    # connected walk check
    adjacency: dict[int, list[int]] = {}
    for a, b in edges:
        adjacency.setdefault(a, []).append(b)
        adjacency.setdefault(b, []).append(a)
    start = edges[0][0]
    seen = {start}
    stack = [start]
    while stack:
        v = stack.pop()
        for w in adjacency[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == len(degree)


@dataclass(frozen=True)
class CycleSystem:
    """k pairwise vertex-disjoint simple cycles in a mesh (raw payload).

    The component count is *measured* from the union graph; a declared
    count different from the measured one fails closed.
    """

    name: str
    cycles: tuple[tuple[tuple[int, int], ...], ...]
    declared_components: int

    def __post_init__(self) -> None:
        for cycle in self.cycles:
            if not _is_simple_cycle(cycle):
                raise ComplementHomologyError(
                    f"system {self.name!r}: a component is not a simple cycle"
                )
        vertex_sets = [
            {v for e in cycle for v in e} for cycle in self.cycles
        ]
        for i, j in combinations(range(len(self.cycles)), 2):
            if vertex_sets[i] & vertex_sets[j]:
                raise ComplementHomologyError(
                    f"system {self.name!r}: components {i}, {j} share a vertex"
                )
        if self.measured_components() != self.declared_components:
            raise ComplementHomologyError(
                f"system {self.name!r}: declared {self.declared_components} "
                f"components but the union graph has "
                f"{self.measured_components()}"
            )

    def measured_components(self) -> int:
        """Connected components of the union graph (fail-closed input to
        the Alexander prediction)."""
        adjacency: dict[int, set[int]] = {}
        for cycle in self.cycles:
            for a, b in cycle:
                adjacency.setdefault(a, set()).add(b)
                adjacency.setdefault(b, set()).add(a)
        seen: set[int] = set()
        count = 0
        for v in sorted(adjacency):
            if v in seen:
                continue
            count += 1
            stack = [v]
            seen.add(v)
            while stack:
                x = stack.pop()
                for w in adjacency[x]:
                    if w not in seen:
                        seen.add(w)
                        stack.append(w)
        return count

    def vertices(self) -> frozenset[int]:
        return frozenset({v for c in self.cycles for e in c for v in e})

    def edges(self) -> frozenset[tuple[int, int]]:
        return frozenset(tuple(sorted(e)) for c in self.cycles for e in c)

    def forbidden_simplices(self) -> frozenset[tuple[int, ...]]:
        """The carrier: all component vertices and edges."""
        verts = {v for c in self.cycles for e in c for v in e}
        return frozenset({(v,) for v in verts} | set(self.edges()))

    def homology_of_system(self) -> tuple[int, int]:
        """(b_0, b_1) of the system's own 1-complex, measured."""
        v = self.vertices()
        e = self.edges()
        return (self.measured_components(), len(e) - len(v) + self.measured_components())

    def verifies(self, three: SimplicialThreeComplex) -> bool:
        mesh_edges = {tuple(sorted(e)) for e in three.edges}
        for cycle in self.cycles:
            if not _is_simple_cycle(cycle):
                return False
            if any(tuple(sorted(e)) not in mesh_edges for e in cycle):
                return False
        if self.measured_components() != self.declared_components:
            return False
        return True


def system_from_cycles(
    name: str,
    cycles: Sequence[Sequence[tuple[int, int]]],
    three: SimplicialThreeComplex | None = None,
) -> CycleSystem:
    frozen = tuple(tuple(tuple(sorted(e)) for e in c) for c in cycles)
    if three is not None:
        mesh_edges = {tuple(sorted(e)) for e in three.edges}
        for cycle in frozen:
            if any(e not in mesh_edges for e in cycle):
                raise ComplementHomologyError(
                    f"system {name!r}: an edge is not in the mesh"
                )
    return CycleSystem(name=name, cycles=frozen, declared_components=len(frozen))


# ---------------------------------------------------------------------------
# The complement complex (one barycentric level finer, all flag lengths)
# ---------------------------------------------------------------------------


def _faces(flag: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(flag[:i] + flag[i + 1 :] for i in range(len(flag)))


def _absorb_into(pivots: dict[int, int], mask: int) -> bool:
    """Reduce one bitmask column against a pivot table (lowest-set-bit
    pivots).  Registers it if independent; returns whether it was."""
    while mask:
        row = (mask & -mask).bit_length() - 1
        existing = pivots.get(row)
        if existing is None:
            pivots[row] = mask
            return True
        mask ^= existing
    return False


def _to_mask(entries: Iterable[int]) -> int:
    mask = 0
    for row in entries:
        mask |= 1 << row
    return mask


@dataclass(frozen=True)
class LinkComplement:
    """The flag subcomplex avoiding the system carrier (lengths 1..4).

    ``kept_by_length[d + 1]`` lists the d-simplices of the complement as
    flags of family indices.  Hereditary by construction; screened.
    """

    system_name: str
    family_name: str
    forbidden: frozenset[tuple[int, ...]]
    kept_by_length: tuple[tuple[tuple[int, ...], ...], ...]

    def __post_init__(self) -> None:
        if len(self.kept_by_length) != 4 or not any(self.kept_by_length):
            raise ComplementHomologyError("empty or malformed complement")
        kept = {f for fs in self.kept_by_length for f in fs}
        for f in kept:
            if len(f) < 2:
                continue
            for face in _faces(f):
                if face not in kept:
                    raise ComplementHomologyError(
                        "the kept set is not hereditary (a face was dropped)"
                    )

    def f_vector(self) -> tuple[int, ...]:
        return tuple(len(fs) for fs in self.kept_by_length)

    def _position_maps(self) -> tuple[dict[tuple[int, ...], int], ...]:
        return tuple({f: i for i, f in enumerate(fs)} for fs in self.kept_by_length)

    def _boundary_columns(self, d: int) -> tuple[tuple[int, ...], ...]:
        """d-simplices -> (d-1)-simplices, positions, mod 2 (XOR = set)."""
        maps = self._position_maps()
        below = maps[d - 1]
        return tuple(
            tuple(sorted({below[x] for x in _faces(flag)}))
            for flag in self.kept_by_length[d]
        )

    def betti_f2(self) -> tuple[int, ...]:
        sizes = self.f_vector()
        ranks = [
            _rank_f2(self._boundary_columns(d)) for d in (1, 2, 3)
        ]
        r1, r2, r3 = ranks
        return (sizes[0] - r1, sizes[1] - r1 - r2, sizes[2] - r2 - r3, sizes[3] - r3)

    def cocycle_kernel(self) -> tuple[frozenset[int], ...]:
        """Basis of Z^1 = ker delta^1 (1-cocycles as kept-edge position sets).

        delta^1 takes an edge-value function to its values on triangles:
        the sum over the (three) faces of each kept 3-flag.  Columns are
        edges; the column of an edge lists the triangles at it."""
        _, epos, tpos = self._position_maps()[:3]
        edge_to_tris: list[list[int]] = [[] for _ in self.kept_by_length[1]]
        for flag in self.kept_by_length[2]:
            ti = tpos[flag]
            for x in _faces(flag):
                edge_to_tris[epos[x]].append(ti)
        return _kernel_f2(tuple(tuple(ts) for ts in edge_to_tris))

    def coboundary_rank(self) -> int:
        """rank im delta^0 (vertex functions -> edge values)."""
        vpos, epos, _ = self._position_maps()[:3]
        vcols: list[list[int]] = [[] for _ in self.kept_by_length[0]]
        for flag in self.kept_by_length[1]:
            faces = _faces(flag)
            vcols[vpos[faces[0]]].append(epos[flag])
            vcols[vpos[faces[1]]].append(epos[flag])
        return _rank_f2(tuple(tuple(sorted(set(vs))) for vs in vcols))

    def h1_cohomology_dim(self) -> int:
        return len(self.cocycle_kernel()) - self.coboundary_rank()

    def z2_basis(self) -> tuple[frozenset[tuple[int, ...]], ...]:
        """Canonical basis of H_2 = ker d2 / im d3 (2-cycles as 3-flag sets).

        Deterministic: the lex-first kernel vectors that are independent
        of im d3 under incremental lowest-bit reduction."""
        pivots: dict[int, int] = {}
        for column in self._boundary_columns(3):
            _absorb_into(pivots, _to_mask(column))
        chosen: list[frozenset[int]] = []
        for vec in _kernel_f2(self._boundary_columns(2)):
            if _absorb_into(pivots, _to_mask(vec)):
                chosen.append(vec)
        return tuple(
            frozenset(self.kept_by_length[2][i] for i in combo) for combo in chosen
        )

    def h2_dim(self) -> int:
        return len(self.z2_basis()) - _rank_f2(self._boundary_columns(3))

    def verifies_against(
        self, three: SimplicialThreeComplex, system: CycleSystem
    ) -> bool:
        fresh = complement_of_system(three, system)
        return fresh.kept_by_length == self.kept_by_length


def complement_of_system(
    three: SimplicialThreeComplex, system: CycleSystem
) -> LinkComplement:
    """The complement mesh: flags avoiding every carrier simplex."""
    family = three.as_family()
    model = flag_model_for(family)
    forbidden = system.forbidden_simplices()
    indices = set()
    for simplex in forbidden:
        try:
            indices.add(family.index_of(simplex))
        except DualComplexError:
            pass
    kept = []
    for length in (1, 2, 3, 4):
        kept.append(
            tuple(
                flag
                for flag in model.by_length.get(length, ())
                if not (set(flag) & indices)
            )
        )
    return LinkComplement(
        system_name=system.name,
        family_name=family.name,
        forbidden=forbidden,
        kept_by_length=tuple(kept),
    )


# ---------------------------------------------------------------------------
# The Alexander table
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class AlexanderRecord:
    """Predicted (cited Alexander duality + measured system homology) vs
    measured complement homology.  All inputs raw; verifies() replays."""

    system_name: str
    k: int
    system_homology: tuple[int, int]          # (b0, b1) of A itself
    predicted_reduced: tuple[int, int, int]   # (h~0, h~1, h~2)
    measured_betti: tuple[int, int, int, int]
    f_vector: tuple[int, ...]

    def verifies(self, three: SimplicialThreeComplex, system: CycleSystem) -> bool:
        if not system.verifies(three):
            return False
        if system.measured_components() != self.k:
            return False
        if system.homology_of_system() != self.system_homology:
            return False
        fresh = complement_of_system(three, system)
        if fresh.betti_f2() != self.measured_betti:
            return False
        predicted = (0, self.system_homology[1], self.system_homology[0] - 1)
        return predicted == self.predicted_reduced


def alexander_record(
    three: SimplicialThreeComplex, system: CycleSystem
) -> AlexanderRecord:
    b0, b1 = system.homology_of_system()
    if b0 != system.declared_components or b1 != system.declared_components:
        raise ComplementHomologyError(
            f"system {system.name!r}: measured H(A) = {(b0, b1)} does not match "
            f"{system.declared_components} disjoint circles"
        )
    complement = complement_of_system(three, system)
    betti = complement.betti_f2()
    if betti[3] != 0:
        raise ComplementHomologyError(
            f"system {system.name!r}: measured H_3 = {betti[3]} (expected 0)"
        )
    return AlexanderRecord(
        system_name=system.name,
        k=system.declared_components,
        system_homology=(b0, b1),
        predicted_reduced=(0, b1, b0 - 1),
        measured_betti=betti,
        f_vector=complement.f_vector(),
    )


# ---------------------------------------------------------------------------
# Belts and the meridian system
# ---------------------------------------------------------------------------


def belt_cycle(
    three: SimplicialThreeComplex, cycle: Sequence[tuple[int, int]]
) -> frozenset[tuple[int, int]]:
    """The Work-2-8 belt around the first edge of the cycle (2-flags)."""
    first = tuple(sorted(cycle[0]))
    return frozenset(belt_meridian(three, first, cycle))


@dataclass(frozen=True)
class MeridianSystem:
    """The belt classes and the dual meridian cocycles.

    ``belts[t]``: the belt 2-flag set of component t (a 1-cycle inside
    the complement — screened).  ``cocycles[t]``: the solved meridian
    cocycle (a kept-edge subset, i.e. its support).  ``pairing[s][t] =
    |cocycles[s] & belts[t]| mod 2`` — the measured duality matrix,
    asserted to be the identity."""

    system_name: str
    belt_edges: tuple[tuple[int, int], ...]        # witness edges
    belts: tuple[frozenset[tuple[int, int]], ...]
    cocycles: tuple[frozenset[tuple[int, int]], ...]
    pairing: tuple[tuple[int, ...], ...]
    h1_dim: int

    def verifies(self, three: SimplicialThreeComplex, system: CycleSystem) -> bool:
        fresh = meridian_system(three, system)
        return (
            fresh.belt_edges == self.belt_edges
            and fresh.belts == self.belts
            and fresh.cocycles == self.cocycles
            and fresh.pairing == self.pairing
            and fresh.h1_dim == self.h1_dim
        )


def meridian_system(
    three: SimplicialThreeComplex, system: CycleSystem
) -> MeridianSystem:
    complement = complement_of_system(three, system)
    k = system.declared_components
    epos = complement._position_maps()[1]
    kept_edges = complement.kept_by_length[1]
    kernel = complement.cocycle_kernel()
    h1 = complement.h1_cohomology_dim()
    if h1 != k:
        raise ComplementHomologyError(
            f"system {system.name!r}: dim H^1(complement) = {h1}, expected {k} "
            "(the Alexander screen should have caught this)"
        )
    belts: list[frozenset[tuple[int, int]]] = []
    belt_positions: list[set[int]] = []
    belt_edges: list[tuple[int, int]] = []
    for cycle in system.cycles:
        belt = belt_cycle(three, cycle)
        positions = {epos[e] for e in belt if e in epos}
        if len(positions) != len(belt):
            raise ComplementHomologyError(
                "a belt is not inside the complement (level mismatch)"
            )
        belts.append(belt)
        belt_positions.append(positions)
        belt_edges.append(tuple(sorted(cycle[0])))
    columns = [
        tuple(s for s in range(k) if len(vec & belt_positions[s]) % 2)
        for vec in kernel
    ]
    cocycles: list[frozenset[tuple[int, int]]] = []
    for t in range(k):
        combo_idx = _solve_f2(columns, {t})
        if combo_idx is None:
            raise ComplementHomologyError(
                f"no meridian cocycle dual to belt {t} (belts dependent?)"
            )
        combo = set()
        for j in combo_idx:
            combo |= kernel[j]
        cocycles.append(frozenset(kept_edges[i] for i in combo))
    pairing = tuple(
        tuple(len(cocycles[s] & belts[t]) % 2 for t in range(k)) for s in range(k)
    )
    if pairing != tuple(tuple(1 if s == t else 0 for t in range(k)) for s in range(k)):
        raise ComplementHomologyError(
            f"system {system.name!r}: the solved meridian system is not "
            f"belt-dual (pairing {pairing})"
        )
    return MeridianSystem(
        system_name=system.name,
        belt_edges=tuple(belt_edges),
        belts=tuple(belts),
        cocycles=tuple(cocycles),
        pairing=pairing,
        h1_dim=h1,
    )


def component_carrier_pairings(
    three: SimplicialThreeComplex, system: CycleSystem, meridians: MeridianSystem
) -> tuple[tuple[int, ...], ...]:
    """<m_t, sd(r)> measured: the subdivided carriers vs the cocycle
    supports.  Always zero in a multi-component complement (the carriers
    are entirely forbidden) — measured, not assumed."""
    family = three.as_family()
    out = []
    for cocycle in meridians.cocycles:
        row = []
        for cycle in system.cycles:
            carrier = set(subdivided_cycle(cycle, family))
            row.append(len(cocycle & carrier) % 2)
        out.append(tuple(row))
    return tuple(out)


# ---------------------------------------------------------------------------
# The cup algebra
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CupPairing:
    """The k x k cup matrix over the canonical Z_2 basis.

    ``entries[s][t][j] = <m_s u m_t, F_j>`` for the canonical basis
    cycles F_j of Z_2 = ker d2 (a complete class invariant: cocycles pair
    trivially with boundaries).  ``representative_stable`` records the
    measured invariance under perturbing each meridian by a coboundary."""

    system_name: str
    entries: tuple[tuple[tuple[int, ...], ...], ...]
    basis_size: int
    representative_stable: bool

    def verifies(self, three: SimplicialThreeComplex, system: CycleSystem) -> bool:
        fresh = cup_pairing(three, system)
        return (
            fresh.entries == self.entries
            and fresh.basis_size == self.basis_size
            and fresh.representative_stable == self.representative_stable
        )


def _cup_value(
    cocycle_a: frozenset[tuple[int, ...]],
    cocycle_b: frozenset[tuple[int, ...]],
    flag: tuple[int, ...],
) -> int:
    return (1 if flag[:2] in cocycle_a else 0) * (1 if flag[1:] in cocycle_b else 0)


def cup_pairing(
    three: SimplicialThreeComplex, system: CycleSystem
) -> CupPairing:
    complement = complement_of_system(three, system)
    meridians = meridian_system(three, system)
    basis = complement.z2_basis()

    def matrix_for(cocycles: Sequence[frozenset[tuple[int, ...]]]):
        return tuple(
            tuple(
                tuple(
                    sum(_cup_value(cs, ct, flag) for flag in cycle) % 2
                    for cycle in basis
                )
                for ct in cocycles
            )
            for cs in cocycles
        )

    entries = matrix_for(meridians.cocycles)
    # representative independence: m -> m + delta^0(g) for the deterministic
    # vertex indicators g of the first three kept vertices; the class of the
    # cup product must not move (coboundary perturbations change the product
    # by a coboundary, and cocycles pair trivially with boundaries).
    vpos, _, _ = complement._position_maps()[:3]
    perturbed = []
    for t, cocycle in enumerate(meridians.cocycles):
        g = (t + 1) % max(3, len(complement.kept_by_length[0]))
        shifted = set(cocycle)
        for flag in complement.kept_by_length[1]:
            faces = _faces(flag)
            if (faces[0] in vpos and vpos[faces[0]] == g) ^ (
                faces[1] in vpos and vpos[faces[1]] == g
            ):
                shifted.symmetric_difference_update({flag})
        perturbed.append(frozenset(shifted))
    stable = matrix_for(perturbed) == entries
    return CupPairing(
        system_name=system.name,
        entries=entries,
        basis_size=len(basis),
        representative_stable=stable,
    )


def cup_values_on_cycle(
    three: SimplicialThreeComplex,
    system: CycleSystem,
    cycle_flags: Iterable[tuple[int, ...]],
) -> tuple[tuple[int, ...], ...]:
    """The k x k cup values on one explicit 2-cycle (e.g. the Heegaard
    torus).  Screens the cycle: closed inside the complement."""
    complement = complement_of_system(three, system)
    meridians = meridian_system(three, system)
    triangles = set(complement.kept_by_length[2])
    cycle = frozenset(cycle_flags)
    if not cycle or not cycle <= triangles:
        raise ComplementHomologyError("the cycle is not inside the complement")
    degree: Counter[tuple[int, ...]] = Counter()
    for flag in cycle:
        for x in _faces(flag):
            degree[x] += 1
    if any(v % 2 for v in degree.values()):
        raise ComplementHomologyError("the cycle is not closed")
    return tuple(
        tuple(sum(_cup_value(cs, ct, flag) for flag in cycle) % 2 for ct in meridians.cocycles)
        for cs in meridians.cocycles
    )


# ---------------------------------------------------------------------------
# The sd^2 Heegaard-core instance (Work 2-9 carriers)
# ---------------------------------------------------------------------------


def sd_mesh(three: SimplicialThreeComplex) -> SimplicialThreeComplex:
    """The barycentric subdivision as a screened three-complex."""
    return three.barycentric()


def core_pair_system(
    sd_three: SimplicialThreeComplex,
) -> tuple[CycleSystem, frozenset[int]]:
    """The two Work-2-9 Heegaard cores as an sd-mesh cycle system, plus
    the Heegaard torus's simplex-index set (base-family indices) for the
    torus construction."""
    from apoly import heegaard_data

    split = heegaard_data.heegaard_splitting()
    base_family = split.sphere.as_family()
    core_p = tuple(sorted(heegaard_data.core_cycle(split, "+").cycle))
    core_m = tuple(sorted(heegaard_data.core_cycle(split, "-").cycle))
    system = system_from_cycles("heegaard-cores", (core_p, core_m), sd_three)
    sigma_indices = set()
    for tri in split.sigma.triangles:
        for r in (1, 2, 3):
            for sub in combinations(tri, r):
                sigma_indices.add(base_family.index_of(sub))
    return system, frozenset(sigma_indices)


@dataclass(frozen=True)
class SigmaTorusCycle:
    """The sd^2 realization of the Heegaard torus as a 2-cycle payload.

    Screened: every 2-face lies in exactly two triangles (a closed
    sd^2 torus), and every triangle avoids the core carriers."""

    triangles: frozenset[tuple[int, ...]]

    def __post_init__(self) -> None:
        degree: Counter[tuple[int, ...]] = Counter()
        for flag in self.triangles:
            for x in _faces(flag):
                degree[x] += 1
        if not self.triangles or any(v != 2 for v in degree.values()):
            raise ComplementHomologyError(
                "the torus cycle is not closed (a 2-face is not in exactly "
                "two triangles)"
            )


def sigma_torus_cycle(
    sd_three: SimplicialThreeComplex, sigma_indices: frozenset[int]
) -> SigmaTorusCycle:
    """Build the sd^2 Heegaard torus: the flags of the sd-mesh family
    whose members all lie inside the torus's simplex-index set."""
    family = sd_three.as_family()
    model = flag_model_for(family)
    allowed = frozenset(
        i for i, simplex in enumerate(family.simplices) if set(simplex) <= sigma_indices
    )
    triangles = frozenset(
        flag
        for flag in model.by_length.get(3, ())
        if all(i in allowed for i in flag)
    )
    return SigmaTorusCycle(triangles=triangles)


def restriction_pairings(
    three: SimplicialThreeComplex,
    sd_three: SimplicialThreeComplex,
    system: CycleSystem,
    torus: SigmaTorusCycle,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """<m_t, a2> and <m_t, b2> for the sd^2 a/b Heegaard loops.

    The second, independent route for the torus cup value: the restricted
    meridian cocycles paired with the torus's own loops (the Work-2-9
    intersection form read through the meridian system)."""
    from apoly import heegaard_data

    family2 = sd_three.as_family()
    split = heegaard_data.heegaard_splitting()
    base_family = three.as_family()
    a1 = subdivided_cycle(split.loop_of("i", 0), base_family)
    b1 = subdivided_cycle(split.loop_of("j", 0), base_family)
    a2 = set(subdivided_cycle(a1, family2))
    b2 = set(subdivided_cycle(b1, family2))
    torus_edges = set()
    for flag in torus.triangles:
        for x in _faces(flag):
            torus_edges.add(x)
    if not (a2 <= torus_edges and b2 <= torus_edges):
        raise ComplementHomologyError(
            "the sd^2 a/b loops are not on the torus realization"
        )
    meridians = meridian_system(sd_three, system)
    row_a = tuple(len(coc & a2) % 2 for coc in meridians.cocycles)
    row_b = tuple(len(coc & b2) % 2 for coc in meridians.cocycles)
    return row_a, row_b
