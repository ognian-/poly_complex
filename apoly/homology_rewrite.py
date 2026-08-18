"""The homological local move as a rewrite system on ``F_2`` 1-cycles
(lineage 2, Work 2-4; charter ``work2-1.md`` path P4; ``work2-3.md`` §12
step 1).

Charter §1.5 registers the *fundamental homological local move*::

    Z  <->  Z + partial W            (1)

— "push a cycle across the boundary of a higher-dimensional cell" — with
``Z ~ Z + partial F`` the elementary rerouting for one 2-cell ``F``.  This
module realizes (1) as an executable rewrite system on the ``F_2`` 1-cycles
of a certified surface fixture (Work 2-2's grid torus, minimal ``RP^2``,
and the tetrahedron-boundary ``S^2``) and measures it *exhaustively over
the full state space of each fixture*:

* **states** — ``F_2`` 1-chains as edge subsets (bitmasks over the fixture
  edge list); a state is a *cycle* when its boundary vanishes.  The state
  space is the cycle space ``ker d1``: ``2^19 = 524288`` states on the
  torus, ``2^10 = 1024`` on ``RP^2``, ``2^3 = 8`` on ``S^2`` — enumerated
  completely, never sampled;
* **rules** — one elementary push per 2-cell: ``Z -> Z + partial F``.  Each
  rule is an involution (``e + e = 0`` over ``F_2``, measured on every
  state), rules commute (every peak joins in exactly two steps, measured on
  every peak), and every transition lands in the cycle space again
  (measured on every ``(state, rule)`` pair);
* **soundness** — every push preserves the homology class coordinates
  ``(<gamma_i, Z>)_i`` for a certified dual-cocycle basis (measured on
  every transition; the algebraic reason is ``delta gamma_i = 0``, itself
  replayed);
* **completeness / confluence modulo boundaries** — the connected
  components of the transition graph are *exactly* the cosets of the
  boundary space ``B_1 = im d2``: measured by exhaustive graph partition,
  with component count ``= 2^{b_1}`` and component size ``= 2^{rank d2}``,
  cross-checked against the Work-2-2 exact homology certificates.  Two
  cycles are rewrite-equivalent iff they differ by a boundary iff they
  have the same ``H_1`` coordinates.  No terminating normalizing strategy
  exists or is claimed (every rule is its own inverse); canonical
  representatives are *chosen* per class by lexicographic order alone
  (Work-79 discipline), the zero class having canonical representative the
  empty cycle — the charter §2 dictionary line ``0 = empty cycle``
  realized as measured class data.

Two citation banners govern the scope (charter P4, work2-3 §12):

* **W18 cone-contraction banner** — no contracting homotopy is used,
  built, or needed here: completeness is *measured* by exhaustive
  enumeration on finite fixtures, not proved by a fibre-level contraction
  (which remains unavailable per the Audit-2 retraction).
* **W72 doubled-filler precedent** — the corpus's one literal instance of
  ``e + e = 0`` rewrite behaviour is echoed here: over ``F_2`` the doubled
  push is the identity map (measured on every state), while over ``Z`` on
  the Work-72 three-vertex fixture the doubled filler has boundary
  ``2z != 0`` and leaves ``H_1 = Z/2`` — an exact integral computation on
  the fixture data transcribed from the Work-72 log (cited; presentation
  level).

Scope guards (Work-2-4 nonclaims, honored):

* ``F_2`` coefficients only; no ``Z``-coefficient rewrite system is
  defined (the W72 echo is integral *fixture data*, not a system);
* the rule family is the literal face-push family of one frozen fixture —
  a finite indexed rule set, not a metavariable schema; no arithmetic
  moves are combined in (charter P12 target);
* no move-invariance of any arithmetic invariant is claimed; nothing here
  consults ``Phi``, ``Phi_M``, or any polynomial-equality oracle;
* no covers (P3), no dual complexes (P9), no embeddings (P8), no
  contraction (W18 banner).

Lineage-1 discipline inherited verbatim: this module only *reads*
``apoly.homology_labels`` (and, through it, the Work-83 snapshot engine)
and never mutates it; fail-closed constructors; ``verifies()`` replay from
raw payloads; canonical witnesses by lexicographic order alone (Work 79);
tampered certificates fail closed with :class:`HomologyRewriteError`.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations
import json
from typing import Sequence

from apoly import homology_labels as hl

__all__ = [
    "HomologyRewriteError",
    "REWRITE_FAMILY_VERSION",
    "boundary_masks",
    "cycle_space_basis",
    "enumerate_cycles",
    "chain_is_cycle",
    "mask_of_edges",
    "edges_of_mask",
    "popcount",
    "DualCocycles",
    "dual_cocycles",
    "class_coordinates",
    "coordinates_of_mask",
    "equivalent",
    "RewriteComponent",
    "ExhaustiveRewriteCertificate",
    "certify_rewrite_system",
    "DerivationCertificate",
    "derive",
    "PushHistory",
    "run_pushes",
    "first_nonbounding_cycle",
    "w72_doubled_filler_echo",
]

REWRITE_FAMILY_VERSION = "work2-4.face-push-family.v1"

#: Hard scope guard: the exhaustive certificates enumerate the full cycle
#: space; fixtures whose cycle space exceeds this many states are refused
#: rather than silently sampled.
MAX_CYCLE_STATES = 1 << 20


class HomologyRewriteError(ValueError):
    """Fail-closed error raised before any rewrite fact is advertised."""


# ---------------------------------------------------------------------------
# Chain/bitmask plumbing (states are F_2 1-chains = edge subsets)
# ---------------------------------------------------------------------------


def popcount(value: int) -> int:
    return bin(value).count("1")


def mask_of_edges(
    fixture: hl.SimplicialSurfaceFixture, edges: Sequence[tuple[int, int]]
) -> int:
    index = {e: i for i, e in enumerate(fixture.edges)}
    mask = 0
    for edge in edges:
        key = tuple(sorted(edge))
        if key not in index:
            raise HomologyRewriteError(f"edge {key} is not an edge of the fixture")
        mask |= 1 << index[key]
    return mask


def edges_of_mask(
    fixture: hl.SimplicialSurfaceFixture, mask: int
) -> tuple[tuple[int, int], ...]:
    if not 0 <= mask < (1 << len(fixture.edges)):
        raise HomologyRewriteError("mask out of range for the fixture edge list")
    return tuple(edge for i, edge in enumerate(fixture.edges) if mask & (1 << i))


def _mask_to_vector(fixture: hl.SimplicialSurfaceFixture, mask: int) -> tuple[int, ...]:
    return tuple(1 if mask & (1 << i) else 0 for i in range(len(fixture.edges)))


def chain_is_cycle(fixture: hl.SimplicialSurfaceFixture, mask: int) -> bool:
    """``partial Z = 0`` computed from the frozen boundary snapshot."""
    cols1, _ = fixture.as_chain_lists_f2()
    return not any(hl._f2_matvec(cols1, _mask_to_vector(fixture, mask)))


def boundary_masks(fixture: hl.SimplicialSurfaceFixture) -> tuple[int, ...]:
    """One edge-bitmask per triangle: the rule vectors ``partial F``."""
    _, cols2 = fixture.as_chain_lists_f2()
    masks = []
    for column in cols2:
        mask = 0
        for i, bit in enumerate(column):
            if bit:
                mask |= 1 << i
        masks.append(mask)
    return tuple(masks)


def cycle_space_basis(fixture: hl.SimplicialSurfaceFixture) -> tuple[int, ...]:
    """A deterministic basis of ``ker d1`` by exact Gaussian elimination.

    Free variables are taken in increasing edge order and kernel vectors are
    built from the reduced system — a pure order convention (Work 79).
    """
    cols1, _ = fixture.as_chain_lists_f2()
    nrows, width = len(fixture.vertices), len(fixture.edges)
    rows = [[cols1[c][r] for c in range(width)] for r in range(nrows)]
    pivot_of_column: dict[int, int] = {}
    top = 0
    for col in range(width):
        pivot = next((r for r in range(top, nrows) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[top], rows[pivot] = rows[pivot], rows[top]
        for r in range(nrows):
            if r != top and rows[r][col]:
                rows[r] = [a ^ b for a, b in zip(rows[r], rows[top])]
        pivot_of_column[col] = top
        top += 1
    basis = []
    for free in range(width):
        if free in pivot_of_column:
            continue
        vector = [0] * width
        vector[free] = 1
        for col, row in pivot_of_column.items():
            if rows[row][free]:
                vector[col] = 1
        mask = 0
        for i, bit in enumerate(vector):
            if bit:
                mask |= 1 << i
        basis.append(mask)
    return tuple(basis)


def enumerate_cycles(
    fixture: hl.SimplicialSurfaceFixture,
) -> tuple[int, ...]:
    """Every ``F_2`` 1-cycle of the fixture, sorted (the full state space).

    Fail-closed above :data:`MAX_CYCLE_STATES`: the exhaustive certificates
    must never silently degrade to sampling.
    """
    basis = cycle_space_basis(fixture)
    if len(basis) > 20 or (1 << len(basis)) > MAX_CYCLE_STATES:
        raise HomologyRewriteError(
            f"cycle space of {fixture.name} has 2^{len(basis)} states, above the "
            f"frozen exhaustive scope 2^{MAX_CYCLE_STATES.bit_length() - 1}"
        )
    states = [0]
    for mask in basis:
        states = states + [z ^ mask for z in states]
    return tuple(sorted(states))


def first_nonbounding_cycle(
    fixture: hl.SimplicialSurfaceFixture,
) -> tuple[tuple[int, int], ...]:
    """The lexicographically first nonzero cycle with nontrivial class.

    Deterministic (lexicographic order over edge-subset bitmasks alone —
    Work 79); non-bounding is decided by the exact no-lift test
    ``partial W = z`` (Work-83 discipline).  Fails closed when every cycle
    bounds (trivial ``H_1``).
    """
    _, cols2 = fixture.as_chain_lists_f2()
    for mask in enumerate_cycles(fixture):
        if mask == 0:
            continue
        if hl._f2_solve(cols2, _mask_to_vector(fixture, mask)) is None:
            return edges_of_mask(fixture, mask)
    raise HomologyRewriteError(
        f"every 1-cycle of {fixture.name} bounds: H_1 is trivial and no "
        "non-bounding basis cycle exists"
    )


# ---------------------------------------------------------------------------
# Dual cocycles and class coordinates (soundness data)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DualCocycles:
    """A dual-cocycle basis of ``H^1(fixture; F_2)`` for the named basis cycles.

    Certified content, replayed by :meth:`verifies`: each ``gamma_i`` is
    coclosed (``delta gamma_i = 0``, entry by entry) and the pairing matrix
    with the certified basis cycles is the identity.  Class coordinates
    ``(<gamma_i, Z>)_i`` are then *the* measured invariant of the rewrite
    system: pushes preserve them (``delta gamma_i = 0``), so coordinates are
    constant on rewrite classes — the soundness half of the confluence
    statement, measured exhaustively by
    :class:`ExhaustiveRewriteCertificate`.
    """

    fixture_name: str
    d1_digest: str
    basis_cycle_names: tuple[str, ...]
    cocycles: tuple[tuple[int, ...], ...]  # edge cochains over fixture.edges

    def verifies(self, fixture: hl.SimplicialSurfaceFixture,
                 homology: hl.F2HomologyCertificate) -> bool:
        if fixture.name != self.fixture_name or fixture.boundary1().digest != self.d1_digest:
            return False
        if not homology.verifies(fixture):
            return False
        if len(self.cocycles) != len(self.basis_cycle_names):
            return False
        if tuple(name for name, _ in homology.basis_cycles) != self.basis_cycle_names:
            return False
        for gamma in self.cocycles:
            if any(hl.coboundary_1(fixture, gamma)):
                return False
        for i, gamma in enumerate(self.cocycles):
            for j, (_, basis_vector) in enumerate(homology.basis_cycles):
                if hl.cochain_pairing(gamma, basis_vector) != (1 if i == j else 0):
                    return False
        return True


def dual_cocycles(
    fixture: hl.SimplicialSurfaceFixture, homology: hl.F2HomologyCertificate
) -> DualCocycles:
    """Solve for a dual-cocycle basis by exact elimination (fail-closed).

    Unknowns: one ``F_2`` coefficient per edge.  Equations: coclosedness on
    every triangle (right-hand sides zero) plus one dual-pairing row per
    basis cycle (right-hand side the corresponding unit vector).  The
    augmented system is reduced once over the coefficient columns; free
    unknowns are set to zero in increasing edge order (deterministic; the
    representative choice is immaterial to coordinates, a fact the
    experiment measures).
    """
    if not homology.verifies(fixture):
        raise HomologyRewriteError("the homology certificate does not replay")
    width = len(fixture.edges)
    count = len(homology.basis_cycles)
    d2 = fixture.boundary2()
    rows: list[list[int]] = []
    for triangle_index in range(len(fixture.triangles)):
        rows.append(
            [int(bool(d2.entries[e][triangle_index])) for e in range(width)]
            + [0] * count
        )
    for j, (_, basis_vector) in enumerate(homology.basis_cycles):
        rows.append(list(basis_vector) + [1 if i == j else 0 for i in range(count)])
    pivots = _rref(rows, width)
    for row in rows:
        if not any(row[:width]) and any(row[width:]):
            raise HomologyRewriteError(
                "no dual cocycle basis exists (pairing degenerate on this fixture)"
            )
    cocycles = []
    for i in range(count):
        solution = [0] * width
        for row_index, col in reversed(pivots):
            value = rows[row_index][width + i]
            for c in range(col + 1, width):
                if rows[row_index][c] and solution[c]:
                    value ^= 1
            solution[col] = value
        gamma = tuple(solution)
        if any(hl.coboundary_1(fixture, gamma)):
            raise HomologyRewriteError("solved cochain failed coclosedness replay")
        cocycles.append(gamma)
    certificate = DualCocycles(
        fixture_name=fixture.name,
        d1_digest=fixture.boundary1().digest,
        basis_cycle_names=tuple(name for name, _ in homology.basis_cycles),
        cocycles=tuple(cocycles),
    )
    if not certificate.verifies(fixture, homology):
        raise HomologyRewriteError("the dual-cocycle certificate failed replay")
    return certificate


def _rref(rows: list[list[int]], width: int) -> list[tuple[int, int]]:
    """In-place row reduction of the ``width`` coefficient columns.

    Columns at/after ``width`` are right-hand-side payload carried through
    the row operations.  Returns the ``(row, pivot column)`` pairs.
    """
    nrows = len(rows)
    pivots: list[tuple[int, int]] = []
    top = 0
    for col in range(width):
        pivot = next((r for r in range(top, nrows) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[top], rows[pivot] = rows[pivot], rows[top]
        for r in range(nrows):
            if r != top and rows[r][col]:
                rows[r] = [a ^ b for a, b in zip(rows[r], rows[top])]
        pivots.append((top, col))
        top += 1
    return pivots


def coordinates_of_mask(
    fixture: hl.SimplicialSurfaceFixture, dual: DualCocycles, mask: int
) -> tuple[int, ...]:
    """``(<gamma_i, Z>)_i`` computed directly from the cochain payloads."""
    vector = _mask_to_vector(fixture, mask)
    return tuple(hl.cochain_pairing(gamma, vector) for gamma in dual.cocycles)


def class_coordinates(
    fixture: hl.SimplicialSurfaceFixture, dual: DualCocycles, mask: int
) -> tuple[int, ...]:
    if dual.fixture_name != fixture.name:
        raise HomologyRewriteError("dual cocycles belong to a different fixture")
    return coordinates_of_mask(fixture, dual, mask)


def equivalent(fixture: hl.SimplicialSurfaceFixture, dual: DualCocycles,
               mask_a: int, mask_b: int) -> bool:
    """Rewrite-equivalence test by measured class coordinates.

    Completeness of the rewrite system (measured exhaustively by
    :class:`ExhaustiveRewriteCertificate`) says this coincides with
    joinability; the test itself only consults certified coordinates.
    """
    return class_coordinates(fixture, dual, mask_a) == class_coordinates(
        fixture, dual, mask_b
    )


# ---------------------------------------------------------------------------
# The exhaustive rewrite certificate: confluence modulo boundaries, measured
# ---------------------------------------------------------------------------


def _digest_ints(values: Sequence[int]) -> str:
    return sha256(json.dumps(list(values)).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class RewriteComponent:
    """One connected component of the transition graph, as measured data.

    ``canonical_mask`` is the lexicographically least member (a pure order
    convention, Work 79 — no normalizing strategy is claimed); the zero
    class therefore has canonical representative the empty cycle ``0``.
    ``member_digest`` freezes the full membership list.
    """

    size: int
    canonical_mask: int
    coordinates: tuple[int, ...]
    member_digest: str


@dataclass(frozen=True)
class ExhaustiveRewriteCertificate:
    """The exhaustive measurement of the face-push rewrite system.

    Replay (:meth:`verifies`) re-enumerates the full cycle space from the
    frozen boundary snapshots and re-runs every pass:

    * **closure** — every push of every cycle is a cycle
      (``closure_count == transition_count == |states| * |rules|``);
    * **involution** — pushing twice across the same face is the identity
      on every state (``e + e = 0``, the W72 mod-2 echo, measured);
    * **peak joinability** — every peak over every state and every rule
      pair joins in exactly two steps (the two evaluation orders are
      compared as integers — a translation identity replayed, not a
      mathematical gamble);
    * **class invariance** — every transition preserves the measured class
      coordinates (soundness);
    * **partition** — the connected components, their sizes, canonical
      representatives, coordinates, and membership digests
      (completeness: components are exactly the ``H_1`` cosets; the
      experiment cross-checks ``count = 2^b_1`` and ``size = 2^rank d2``
      against the Work-2-2 homology certificate).
    """

    fixture_name: str
    d1_digest: str
    d2_digest: str
    n_edges: int
    n_faces: int
    cycle_count: int
    cycle_space_digest: str
    boundary_digest: str
    components: tuple[RewriteComponent, ...]
    transition_count: int
    closure_count: int
    involution_count: int
    peak_count: int
    peak_joinable_count: int
    invariance_count: int

    def verifies(self, fixture: hl.SimplicialSurfaceFixture,
                 homology: hl.F2HomologyCertificate,
                 dual: DualCocycles) -> bool:
        try:
            return self._verifies(fixture, homology, dual)
        except (HomologyRewriteError, KeyError, TypeError, ValueError):
            return False

    def _verifies(self, fixture, homology, dual) -> bool:
        if fixture.name != self.fixture_name:
            return False
        if fixture.boundary1().digest != self.d1_digest:
            return False
        if fixture.boundary2().digest != self.d2_digest:
            return False
        if not homology.verifies(fixture) or not dual.verifies(fixture, homology):
            return False
        if len(fixture.edges) != self.n_edges or len(fixture.triangles) != self.n_faces:
            return False
        masks = boundary_masks(fixture)
        if _digest_ints(masks) != self.boundary_digest:
            return False
        cycles = enumerate_cycles(fixture)
        if len(cycles) != self.cycle_count:
            return False
        if _digest_ints(cycles) != self.cycle_space_digest:
            return False
        passes = _run_exhaustive_passes(fixture, dual, cycles, masks)
        if passes["transition_count"] != self.transition_count:
            return False
        if passes["closure_count"] != self.closure_count:
            return False
        if passes["involution_count"] != self.involution_count:
            return False
        if passes["peak_count"] != self.peak_count:
            return False
        if passes["peak_joinable_count"] != self.peak_joinable_count:
            return False
        if passes["invariance_count"] != self.invariance_count:
            return False
        components = _partition_components(fixture, dual, cycles, masks)
        return components == self.components


def _cocycle_masks(fixture: hl.SimplicialSurfaceFixture, dual: DualCocycles) -> tuple[int, ...]:
    out = []
    for gamma in dual.cocycles:
        mask = 0
        for i, bit in enumerate(gamma):
            if bit:
                mask |= 1 << i
        out.append(mask)
    return tuple(out)


def _run_exhaustive_passes(fixture, dual, cycles, masks) -> dict:
    """The four exhaustive passes over the full state space."""
    cycle_set = set(cycles)
    gamma_masks = _cocycle_masks(fixture, dual)
    transition = closure = involution = invariance = 0
    peak_joinable = 0
    pairs = list(combinations(range(len(masks)), 2))
    peak_total = 0
    for Z in cycles:
        z_coords = tuple(popcount(g & Z) & 1 for g in gamma_masks)
        for m in masks:
            transition += 1
            if (Z ^ m) in cycle_set:
                closure += 1
            if (Z ^ m ^ m) == Z:
                involution += 1
            coords = tuple(popcount(g & (Z ^ m)) & 1 for g in gamma_masks)
            if coords == z_coords:
                invariance += 1
        for i, j in pairs:
            peak_total += 1
            if (Z ^ masks[i] ^ masks[j]) == (Z ^ masks[j] ^ masks[i]):
                peak_joinable += 1
    return {
        "transition_count": transition,
        "closure_count": closure,
        "involution_count": involution,
        "peak_count": peak_total,
        "peak_joinable_count": peak_joinable,
        "invariance_count": invariance,
    }


def _partition_components(fixture, dual, cycles, masks) -> tuple[RewriteComponent, ...]:
    """Exhaustive BFS partition of the transition graph on the full space."""
    labels: dict[int, int] = {}
    members: list[list[int]] = []
    gamma_masks = _cocycle_masks(fixture, dual)
    for seed in cycles:  # sorted; deterministic component ordering
        if seed in labels:
            continue
        label = len(members)
        members.append([])
        frontier = [seed]
        labels[seed] = label
        while frontier:
            nxt = []
            for Z in frontier:
                members[label].append(Z)
                for m in masks:
                    Y = Z ^ m
                    if Y not in labels:
                        labels[Y] = label
                        nxt.append(Y)
            frontier = nxt
        members[label].sort()
    components = []
    for member_list in members:
        canonical = member_list[0]
        coordinates = tuple(popcount(g & canonical) & 1 for g in gamma_masks)
        components.append(
            RewriteComponent(
                size=len(member_list),
                canonical_mask=canonical,
                coordinates=coordinates,
                member_digest=_digest_ints(member_list),
            )
        )
    return tuple(components)


def certify_rewrite_system(
    fixture: hl.SimplicialSurfaceFixture,
    homology: hl.F2HomologyCertificate,
    dual: DualCocycles,
) -> ExhaustiveRewriteCertificate:
    """Run every exhaustive pass and freeze the measurement (fail-closed)."""
    masks = boundary_masks(fixture)
    cycles = enumerate_cycles(fixture)
    passes = _run_exhaustive_passes(fixture, dual, cycles, masks)
    if passes["closure_count"] != passes["transition_count"]:
        raise HomologyRewriteError(
            "closure failed: some push of some cycle is not a cycle — the "
            "rule family is not closed on the state space"
        )
    if passes["involution_count"] != passes["transition_count"]:
        raise HomologyRewriteError("involution failed: e + e != 0 somewhere")
    if passes["peak_joinable_count"] != passes["peak_count"]:
        raise HomologyRewriteError("peak joinability failed")
    if passes["invariance_count"] != passes["transition_count"]:
        raise HomologyRewriteError(
            "class invariance failed: some push changes the H_1 coordinates"
        )
    expected_classes = 1 << homology.betti[1]
    expected_size = 1 << homology.rank_d2
    components = _partition_components(fixture, dual, cycles, masks)
    if len(components) != expected_classes:
        raise HomologyRewriteError(
            f"component count {len(components)} != 2^b_1 = {expected_classes}"
        )
    if any(component.size != expected_size for component in components):
        raise HomologyRewriteError(
            f"some component size != 2^rank d2 = {expected_size}"
        )
    if len({component.coordinates for component in components}) != len(components):
        raise HomologyRewriteError("two components share class coordinates")
    certificate = ExhaustiveRewriteCertificate(
        fixture_name=fixture.name,
        d1_digest=fixture.boundary1().digest,
        d2_digest=fixture.boundary2().digest,
        n_edges=len(fixture.edges),
        n_faces=len(fixture.triangles),
        cycle_count=len(cycles),
        cycle_space_digest=_digest_ints(cycles),
        boundary_digest=_digest_ints(masks),
        components=components,
        transition_count=passes["transition_count"],
        closure_count=passes["closure_count"],
        involution_count=passes["involution_count"],
        peak_count=passes["peak_count"],
        peak_joinable_count=passes["peak_joinable_count"],
        invariance_count=passes["invariance_count"],
    )
    if not certificate.verifies(fixture, homology, dual):
        raise HomologyRewriteError("the exhaustive rewrite certificate failed replay")
    return certificate


# ---------------------------------------------------------------------------
# Derivations (Z <-> Z + partial W) and push histories
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DerivationCertificate:
    """One application of the charter's rule (1): ``Z' = Z + partial W``.

    ``faces`` is the *reduced* face set of the 2-chain ``W`` (sorted; over
    ``F_2`` the pushes commute, so the derivation is order-free — itself a
    measured fact of the system).  Replay recomputes the end mask from raw
    payloads, re-checks that both ends are cycles, and replays the
    stepwise derivation with every intermediate a cycle.
    """

    fixture_name: str
    d1_digest: str
    start_mask: int
    faces: tuple[int, ...]
    end_mask: int

    def verifies(self, fixture: hl.SimplicialSurfaceFixture) -> bool:
        try:
            return self._verifies(fixture)
        except (HomologyRewriteError, KeyError, TypeError, ValueError, IndexError):
            return False

    def _verifies(self, fixture) -> bool:
        if fixture.name != self.fixture_name or fixture.boundary1().digest != self.d1_digest:
            return False
        masks = boundary_masks(fixture)
        if len(set(self.faces)) != len(self.faces):
            return False
        if any(f not in range(len(masks)) for f in self.faces):
            return False
        if not chain_is_cycle(fixture, self.start_mask):
            return False
        running = self.start_mask
        for face in self.faces:
            running ^= masks[face]
            if not chain_is_cycle(fixture, running):
                return False
        return running == self.end_mask and chain_is_cycle(fixture, self.end_mask)


def derive(
    fixture: hl.SimplicialSurfaceFixture, start_mask: int, faces: Sequence[int]
) -> DerivationCertificate:
    """Construct ``Z + partial W`` with ``W`` the given face multiset (set form)."""
    masks = boundary_masks(fixture)
    if not chain_is_cycle(fixture, start_mask):
        raise HomologyRewriteError(
            "the start chain is not a cycle: rule (1) acts on cycles"
        )
    if len(set(faces)) != len(faces):
        raise HomologyRewriteError(
            "DerivationCertificate is the reduced form; use run_pushes for multisets"
        )
    if any(f not in range(len(masks)) for f in faces):
        raise HomologyRewriteError("unknown face index")
    end = start_mask
    for face in faces:
        end ^= masks[face]
    certificate = DerivationCertificate(
        fixture_name=fixture.name,
        d1_digest=fixture.boundary1().digest,
        start_mask=start_mask,
        faces=tuple(sorted(faces)),
        end_mask=end,
    )
    if not certificate.verifies(fixture):
        raise HomologyRewriteError("the derivation certificate failed replay")
    return certificate


@dataclass(frozen=True)
class PushHistory:
    """A raw push *sequence* (repetitions allowed), replayed step by step.

    The measured content: pushing the same face twice returns to the start
    exactly (``e + e = 0``); pushing across every face of a closed fixture
    returns to the start (the fundamental 2-cycle has zero boundary);
    arbitrary sequences telescope to the XOR of the pushed boundaries in
    order.  Every intermediate must be a cycle or the history fails.
    """

    fixture_name: str
    d1_digest: str
    start_mask: int
    sequence: tuple[int, ...]
    final_mask: int

    def verifies(self, fixture: hl.SimplicialSurfaceFixture) -> bool:
        try:
            return self._verifies(fixture)
        except (HomologyRewriteError, KeyError, TypeError, ValueError, IndexError):
            return False

    def _verifies(self, fixture) -> bool:
        if fixture.name != self.fixture_name or fixture.boundary1().digest != self.d1_digest:
            return False
        masks = boundary_masks(fixture)
        if any(f not in range(len(masks)) for f in self.sequence):
            return False
        if not chain_is_cycle(fixture, self.start_mask):
            return False
        running = self.start_mask
        for face in self.sequence:
            running ^= masks[face]
            if not chain_is_cycle(fixture, running):
                return False
        return running == self.final_mask


def run_pushes(
    fixture: hl.SimplicialSurfaceFixture, start_mask: int, sequence: Sequence[int]
) -> PushHistory:
    if not chain_is_cycle(fixture, start_mask):
        raise HomologyRewriteError("push histories start at cycles")
    masks = boundary_masks(fixture)
    if any(f not in range(len(masks)) for f in sequence):
        raise HomologyRewriteError("unknown face index in the push sequence")
    final = start_mask
    for face in sequence:
        final ^= masks[face]
    history = PushHistory(
        fixture_name=fixture.name,
        d1_digest=fixture.boundary1().digest,
        start_mask=start_mask,
        sequence=tuple(sequence),
        final_mask=final,
    )
    if not history.verifies(fixture):
        raise HomologyRewriteError("the push history failed replay")
    return history


# ---------------------------------------------------------------------------
# The Work-72 doubled-filler echo (integral fixture data, cited)
# ---------------------------------------------------------------------------


def _smith_normal_form(matrix: Sequence[Sequence[int]]) -> list[list[int]]:
    """Exact integer Smith normal form of a small matrix (deterministic)."""
    a = [list(map(int, row)) for row in matrix]
    rows_count = len(a)
    cols_count = len(a[0]) if a else 0
    for step in range(min(rows_count, cols_count)):
        # find a nonzero pivot at/after (step, step) with minimal absolute value
        while True:
            pivot = None
            best = None
            for r in range(step, rows_count):
                for c in range(step, cols_count):
                    if a[r][c] != 0 and (best is None or abs(a[r][c]) < best):
                        best = abs(a[r][c])
                        pivot = (r, c)
            if pivot is None:
                break
            r0, c0 = pivot
            a[step], a[r0] = a[r0], a[step]
            for r in range(rows_count):
                a[r][step], a[r][c0] = a[r][c0], a[r][step]
            reduced = True
            for r in range(rows_count):
                if r != step and a[r][step]:
                    q = a[r][step] // a[step][step]
                    for c in range(cols_count):
                        a[r][c] -= q * a[step][c]
                    if a[r][step]:
                        reduced = False
            for c in range(cols_count):
                if c != step and a[step][c]:
                    q = a[step][c] // a[step][step]
                    for r in range(rows_count):
                        a[r][c] -= q * a[r][step]
                    if a[step][c]:
                        reduced = False
            if reduced:
                if a[step][step] < 0:
                    a[step] = [-v for v in a[step]]
                break
    return a


def w72_doubled_filler_echo() -> dict:
    """The Work-72 doubled filler as the integral shadow of ``e + e = 0``.

    Fixture transcribed from ``work-72.md`` §2 (cited): vertices
    ``v0 = x+0, v1 = x, v2 = 0+x``; edges ``e0: v0->v1, e1: v0->v2,
    e2: v2->v1``; integral boundary columns ``(-1,1,0), (-1,0,1),
    (0,1,-1)``; the loop ``z = (1,-1,-1)``.  Before attachment
    ``H_1 = Z``; attaching a *doubled* filler along ``2z`` leaves
    ``H_1 = Z/2`` (Work 72's ``Z/2`` control).  Computed here by exact
    integer Smith normal form on both matrices.  Over ``F_2`` the boundary
    of the doubled filler is zero, so the doubled push is the identity —
    measured exhaustively on the surface fixtures by the involution pass.
    """
    d1 = [[-1, -1, 0], [1, 0, 1], [0, 1, -1]]
    z = [1, -1, -1]
    attached = [row + [2 * zk] for row, zk in zip(d1, z)]
    snf_before = _smith_normal_form(d1)
    snf_after = _smith_normal_form(attached)
    diag_before = [snf_before[i][i] for i in range(3)]
    diag_after = [snf_after[i][i] for i in range(3)]
    if diag_before != [1, 1, 0]:
        raise HomologyRewriteError(
            f"Work-72 fixture drift: SNF before attachment = {diag_before}, want [1,1,0]"
        )
    if diag_after != [1, 1, 2]:
        raise HomologyRewriteError(
            f"Work-72 fixture drift: SNF after doubled filler = {diag_after}, want [1,1,2]"
        )
    doubled_z_mod2 = tuple((2 * value) % 2 for value in z)
    if any(doubled_z_mod2):
        raise HomologyRewriteError("2z must vanish mod 2")
    return {
        "fixture": "work-72 three-vertex proof-path complex (transcribed, cited)",
        "H_1 before attachment": "Z",
        "H_1 after doubled filler": "Z/2",
        "snf before": diag_before,
        "snf after": diag_after,
        "2z mod 2": doubled_z_mod2,
        "F_2 reading": "the doubled push is the identity (involution pass, exhaustive)",
    }
