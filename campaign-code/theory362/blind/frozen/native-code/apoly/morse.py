"""Discrete and algebraic Morse theory on the geometric carrier (theory §21).

This module is the *most direct consumer* of the work-7 carrier
(:mod:`apoly.cell`) and realizes audit-1.md §7 step (6) — the "carrier Morse"
half.  Theory-1.md §21.1–§21.4 ask for four things, all on a real cell complex:

* §21.1  a discrete Morse matching on the carrier (an acyclic matching on its
  Hasse diagram) that reduces it to a homotopy-equivalent *critical* complex
  with fewer cells — "ordinary Morse reduction preserves the homotopy type of
  the carrier";
* §21.2  *relative* Morse reduction that **freezes the active semantic faces**
  and matches only zero-scaffolding, so that ``Phi`` is *visibly* unchanged;
* §21.3  the **algebraic Morse transfer** of the arithmetic cocycle — the boxed
  equation (37): with ``S = dK``, ``mu in C^2(S;R)`` the arithmetic cochain,
  ``z in C_2(S)`` the fundamental cycle, a Morse matching gives a smaller
  complex ``M_*(S)`` and chain maps ``p, i`` with ``p i = id``, ``i p ~ id``,
  and

      <mu_M, z_M> = <mu, z> = Phi(K),     z_M = p(z),  mu_M = i^*(mu).

* §21.4  the consequence: after reduction a surviving critical 2-cell may carry
  an *arbitrary polynomial weight* ``mu_M(F) in R``, not necessarily the
  product of its remaining vertex labels — the bridge from vertex-product
  complexes to polynomially weighted cell complexes.

How the transfer is computed.  The cellular chain complex ``C_*(dK)`` is built
directly from the carrier's derived boundary (vertices, edges, 2-faces), with a
**consistently oriented** fundamental cycle ``z = [S] = sum_F F`` (every edge of
a closed orientable ``dK`` is traversed once each way).  The arithmetic cocycle
is the face-value decoration ``mu(F) = prod_v ell(v)`` (theory eq. before (1)),
so that ``<mu, z> = sum_F mu(F) = Phi(K)`` exactly (theory eq. 3 / 7).  A
discrete Morse matching (acyclic, greedy with cycle-checking) selects unit
incidence pivots ``(edge, face)`` and ``(vertex, edge)``.  Eliminating a matched
pair is a Schur-complement (Gaussian-elimination) step on the boundary
matrices: it updates the live matrices *and* transfers the cocycle by the
matching column operation

    mu[y] <- mu[y] - (d2[a,y] / lambda) * mu[b]      (lambda = d2[a,b] = +-1).

Because the elimination is performed on the *live* (Schur-updated) matrix, the
transfer accumulates full gradient paths (a weight on an eliminated face flows
through the matched edges into the surviving critical faces).  The pairing
``<mu_M, z_M>`` is then *exactly* conserved — it is ``mu . E . E^{-1} . z`` at
each step — and we verify ``<mu_M, z_M> == Phi(K)`` symbolically on every
example.  For a *cycle* ``z`` the matched-face coordinates vanish after the
column operations, so ``z_M = sum_{critical F} F`` (coefficients unchanged);
this is the chain-side dual of the cocycle transfer and is checked separately.

Orientation-free carrier + oriented boundary.  The work-7 carrier is
orientation-free (it tracks face *identity* and incidence, not oriented
2-faces); this module *derives* a consistent orientation of ``dK`` on the fly
(:func:`orient_boundary`), which is exactly what the fundamental cycle and the
arithmetic pairing need.  Oriented 2-faces are not stored back on the carrier —
they are a derived, choice-dependent view used only here.
"""

from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, fields, is_dataclass
from typing import Sequence

import sympy as sp

from .core import ArithComplex, Label, face_value

__all__ = [
    "CellularBoundary",
    "orient_boundary",
    "cellular_boundary",
    "arithmetic_cocycle",
    "hasse_acyclic_matching",
    "is_acyclic_matching",
    "AcyclicMatchingCatalogue",
    "MatchingProfile",
    "enumerate_acyclic_matchings",
    "morse_reduce",
    "MorseReduction",
    "algebraic_morse_transfer",
    "relative_acyclic_matching",
    "active_faces",
    "morse_homology",
]


# ---- boundary surface as a cellular 2-complex ---------------------------


@dataclass
class CellularBoundary:
    """The boundary surface ``dK`` as a cellular 2-complex.

    Attributes
    ----------
    d1 : sage matrix (V x E) over ZZ
        Edge boundary: an oriented edge maps to (head - tail).
    d2 : sage matrix (E x F) over ZZ
        Face boundary: an oriented polygonal face maps to the signed sum of
        its edges, with signs from a *consistent* orientation of ``dK``.
    verts, edges, faces : list
        Vertex ids / undirected edges (sorted pairs) / face ids of ``dK``.
    oriented_faces : list[tuple[int, ...]]
        The cyclic vertex order of each boundary face, oriented so that
        ``z = sum_F F`` is a cycle (the fundamental class ``[S]``).
    labels : dict[int, Label]
        Vertex-id -> label (shared with the source carrier/complex).
    """

    d1: object
    d2: object
    verts: list
    edges: list
    faces: list           # face ids (carrier ids or ArithComplex indices)
    oriented_faces: list
    labels: dict

    @property
    def num_verts(self) -> int:
        return len(self.verts)

    @property
    def num_edges(self) -> int:
        return len(self.edges)

    @property
    def num_faces(self) -> int:
        return len(self.faces)

    def euler_characteristic(self) -> int:
        return self.num_verts - self.num_edges + self.num_faces


def _boundary_face_cycles(obj) -> tuple[list[tuple], list, dict]:
    """Return (cyclic_face_list, face_id_list, labels) for the boundary of obj.

    Accepts a :class:`~apoly.cell.CellComplex` (uses its *derived* boundary) or
    an :class:`~apoly.core.ArithComplex` (uses its declared boundary list).
    """
    if hasattr(obj, "cells") and hasattr(obj, "_face_index"):
        # CellComplex — derive boundary from incidence
        from .cell import boundary_faces
        bf = boundary_faces(obj)
        cyclic = [tuple(obj.faces[fid]) for fid in bf]
        ids = list(bf)
        labels = dict(obj.labels)
        return cyclic, ids, labels
    if isinstance(obj, ArithComplex):
        cyclic = [tuple(f) for f in obj.boundary]
        ids = list(range(len(obj.boundary)))
        labels = dict(obj.labels)
        return cyclic, ids, labels
    raise TypeError(f"cannot read boundary faces from {type(obj).__name__}")


def orient_boundary(cyclic_faces: Sequence[Sequence[int]]) -> list[tuple]:
    """Orient the boundary faces consistently so ``z = sum_F F`` is a cycle.

    Propagates an orientation across the dual graph of the closed surface
    ``dK``: two faces sharing an undirected edge are oriented so they traverse
    it in opposite directions.  For the boundary of a 3-ball (an orientable
    ``S^2``) this always succeeds and yields a fundamental cycle.  Raises
    ``ValueError`` if the surface is not consistently orientable (which would
    indicate a non-3-ball input).
    """
    faces = [tuple(f) for f in cyclic_faces]
    n = len(faces)
    if n == 0:
        return []
    oriented: list[tuple | None] = [None] * n
    edge_faces: dict[tuple, list] = defaultdict(list)
    for fi, f in enumerate(faces):
        k = len(f)
        for i in range(k):
            u, v = f[i], f[(i + 1) % k]
            edge_faces[tuple(sorted((u, v)))].append((fi, (u, v)))

    oriented[0] = faces[0]
    visited = [False] * n
    visited[0] = True
    dq = deque([0])
    while dq:
        fi = dq.popleft()
        f = oriented[fi]
        k = len(f)
        for i in range(k):
            u, v = f[i], f[(i + 1) % k]
            for (fj, _de) in edge_faces[tuple(sorted((u, v)))]:
                if fj == fi or visited[fj]:
                    continue
                g = list(faces[fj])
                k2 = len(g)
                flip = False
                found = False
                for j in range(k2):
                    a, b = g[j], g[(j + 1) % k2]
                    if (a, b) == (u, v):
                        flip = True
                        found = True
                        break
                    if (a, b) == (v, u):
                        flip = False
                        found = True
                        break
                if not found:
                    continue
                if flip:
                    g = list(reversed(g))
                oriented[fj] = tuple(g)
                visited[fj] = True
                dq.append(fj)
    if not all(visited):
        raise ValueError("orient_boundary: boundary surface is not connected")
    # consistency: each undirected edge traversed equally often each way
    cnt: dict[tuple, int] = defaultdict(int)
    for f in oriented:
        k = len(f)
        for i in range(k):
            cnt[(f[i], f[(i + 1) % k])] += 1
    for key in edge_faces:
        u, v = key
        if cnt[(u, v)] != cnt[(v, u)]:
            raise ValueError(
                f"orient_boundary: non-orientable edge {key}: "
                f"{cnt[(u, v)]} vs {cnt[(v, u)]}")
    return [f for f in oriented]  # type: ignore[list-item]


def cellular_boundary(obj) -> CellularBoundary:
    """Build the cellular chain complex ``C_*(dK)`` from a carrier/complex.

    Returns a :class:`CellularBoundary` with consistently oriented boundary
    matrices ``d1`` (V x E), ``d2`` (E x F) over ZZ, satisfying ``d1 d2 = 0``
    and ``d2 z = 0`` for ``z = sum_F F``.
    """
    from sage.all import matrix, ZZ
    cyclic, face_ids, labels = _boundary_face_cycles(obj)
    oriented = orient_boundary(cyclic)
    verts = sorted({v for f in oriented for v in f})
    undirected = sorted({tuple(sorted((f[i], f[(i + 1) % len(f)])))
                         for f in oriented for i in range(len(f))})
    vidx = {v: i for i, v in enumerate(verts)}
    eidx = {e: i for i, e in enumerate(undirected)}
    V, E, F = len(verts), len(undirected), len(oriented)
    d1 = matrix(ZZ, V, E)
    for e, (u, v) in enumerate(undirected):
        d1[vidx[v], e] = 1
        d1[vidx[u], e] = -1
    d2 = matrix(ZZ, E, F)
    for fj, f in enumerate(oriented):
        k = len(f)
        for i in range(k):
            u, v = f[i], f[(i + 1) % k]
            e = eidx[tuple(sorted((u, v)))]
            s = 1 if (u, v) == undirected[e] else -1
            d2[e, fj] += s
    return CellularBoundary(d1=d1, d2=d2, verts=verts, edges=undirected,
                            faces=face_ids, oriented_faces=oriented,
                            labels=labels)


def arithmetic_cocycle(obj) -> dict[int, sp.Expr]:
    """The arithmetic cocycle ``mu in C^2(dK; R)``: ``mu(F) = prod_v ell(v)``.

    This is the face-value decoration (theory eq. before (1)); it pairs with
    the fundamental cycle ``z = sum_F F`` as ``<mu, z> = sum_F mu(F) = Phi(K)``
    (theory eq. 3 / 7).  Keys are the *face ids* of ``obj`` (carrier face ids
    for a :class:`CellComplex`, boundary-list indices for an
    :class:`ArithComplex`), matching :attr:`CellularBoundary.faces`.
    """
    cyclic, face_ids, labels = _boundary_face_cycles(obj)
    out: dict[int, sp.Expr] = {}
    for fid, f in zip(face_ids, cyclic):
        out[fid] = sp.expand(face_value([labels[v] for v in f]))
    return out


def active_faces(obj) -> set:
    """Boundary face ids whose arithmetic value is non-zero (the 'semantic'
    faces).  Freezing these is relative Morse reduction (theory §21.2)."""
    mu = arithmetic_cocycle(obj)
    return {fid for fid, val in mu.items() if val != 0}


# ---- Hasse diagram and acyclic matching ---------------------------------


def _incidence(d1, d2):
    """(V,E) and (E,F) incidence lists from the boundary matrices."""
    incVE = [(v, e) for v in range(d1.nrows()) for e in range(d1.ncols())
             if int(d1[v, e]) != 0]
    incEF = [(e, f) for e in range(d2.nrows()) for f in range(d2.ncols())
             if int(d2[e, f]) != 0]
    return incVE, incEF


def _hasse_directed(incVE, incEF, mset):
    """Directed Hasse graph: matched edges point up (low->high), unmatched
    point down (high->low).  A matching is a discrete Morse matching iff this
    directed graph is acyclic."""
    adj: dict = defaultdict(list)
    for (v, e) in incVE:
        lo, hi = ("V", v), ("E", e)
        adj[lo].append(hi) if (lo, hi) in mset else adj[hi].append(lo)
    for (e, f) in incEF:
        lo, hi = ("E", e), ("F", f)
        adj[lo].append(hi) if (lo, hi) in mset else adj[hi].append(lo)
    return adj


def _has_cycle(adj) -> bool:
    color: dict = {}

    def dfs(u) -> bool:
        color[u] = 1
        for w in adj.get(u, ()):
            c = color.get(w, 0)
            if c == 1:
                return True
            if c == 0 and dfs(w):
                return True
        color[u] = 2
        return False

    for n in list(adj.keys()):
        if color.get(n, 0) == 0 and dfs(n):
            return True
    return False


def is_acyclic_matching(cb: CellularBoundary,
                        matching: Sequence) -> bool:
    """True iff ``matching`` is a well-formed acyclic Hasse matching.

    Besides the directed-cycle test, this fail-closed boundary checks that
    every pair is an actual adjacent-rank incidence, no cell occurs twice, and
    every dimension/index tag is literal.  Earlier callers only constructed
    matchings internally, but Work 66 exposes exhaustive matching data and
    therefore needs malformed or forged external matchings to be rejected.
    """

    if isinstance(matching, (str, bytes)) or not isinstance(matching, Sequence):
        return False
    incVE, incEF = _incidence(cb.d1, cb.d2)
    candidates = {
        (("V", int(vertex)), ("E", int(edge))) for vertex, edge in incVE
    } | {
        (("E", int(edge)), ("F", int(face))) for edge, face in incEF
    }
    normalized = []
    used = set()
    for raw_pair in matching:
        if not isinstance(raw_pair, (tuple, list)) or len(raw_pair) != 2:
            return False
        raw_low, raw_high = raw_pair
        if (
            not isinstance(raw_low, (tuple, list))
            or not isinstance(raw_high, (tuple, list))
            or len(raw_low) != 2
            or len(raw_high) != 2
            or type(raw_low[0]) is not str
            or type(raw_high[0]) is not str
            or type(raw_low[1]) is not int
            or type(raw_high[1]) is not int
        ):
            return False
        pair = ((raw_low[0], raw_low[1]), (raw_high[0], raw_high[1]))
        if pair not in candidates or pair[0] in used or pair[1] in used:
            return False
        used.update(pair)
        normalized.append(pair)
    return not _has_cycle(_hasse_directed(incVE, incEF, set(normalized)))


MatchingPair = tuple[tuple[str, int], tuple[str, int]]


def _exact_payload_equal(left, right) -> bool:
    """Type-sensitive equality for immutable certificate payloads.

    Python's ordinary equality identifies ``True == 1`` and ``4.0 == 4``.
    Certificate replay must not: a Boolean or floating count is malformed even
    when it has the same numerical value as the expected integer.
    """

    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact_payload_equal(getattr(left, field.name),
                                 getattr(right, field.name))
            for field in fields(left)
        )
    if isinstance(left, (tuple, list)):
        return len(left) == len(right) and all(
            _exact_payload_equal(a, b) for a, b in zip(left, right)
        )
    return left == right


def _matching_candidates(cb: CellularBoundary) -> tuple[MatchingPair, ...]:
    incVE, incEF = _incidence(cb.d1, cb.d2)
    return tuple(
        [
            (("V", int(vertex)), ("E", int(edge)))
            for vertex, edge in sorted(incVE)
        ]
        + [
            (("E", int(edge)), ("F", int(face)))
            for edge, face in sorted(incEF)
        ]
    )


def _catalogue_graph(
    cb: CellularBoundary,
    candidates: tuple[MatchingPair, ...],
):
    cells = tuple(
        [("V", index) for index in range(cb.num_verts)]
        + [("E", index) for index in range(cb.num_edges)]
        + [("F", index) for index in range(cb.num_faces)]
    )
    cell_index = {cell: index for index, cell in enumerate(cells)}
    node_edges: list[list[tuple[int, int]]] = [[] for _ in cells]
    directed_edges = []
    for candidate_index, (low, high) in enumerate(candidates):
        low_index = cell_index[low]
        high_index = cell_index[high]
        directed_edges.append((low_index, high_index))
        node_edges[low_index].append((high_index, candidate_index))
        node_edges[high_index].append((low_index, candidate_index))
    return cells, tuple(tuple(sorted(values)) for values in node_edges), tuple(directed_edges)


def _mask_is_acyclic(
    cell_count: int,
    directed_edges: tuple[tuple[int, int], ...],
    matching_mask: int,
) -> bool:
    adjacency = [0] * cell_count
    for edge_index, (low, high) in enumerate(directed_edges):
        if matching_mask & (1 << edge_index):
            adjacency[low] |= 1 << high
        else:
            adjacency[high] |= 1 << low

    visiting = 0
    finished = 0

    def visit(node: int) -> bool:
        nonlocal visiting, finished
        bit = 1 << node
        visiting |= bit
        neighbours = adjacency[node]
        while neighbours:
            neighbour_bit = neighbours & -neighbours
            neighbours -= neighbour_bit
            neighbour = neighbour_bit.bit_length() - 1
            if visiting & neighbour_bit:
                return False
            if not finished & neighbour_bit and not visit(neighbour):
                return False
        visiting ^= bit
        finished |= bit
        return True

    return all(
        finished & (1 << node) or visit(node)
        for node in range(cell_count)
    )


def _enumerate_matching_masks(
    cb: CellularBoundary,
    candidates: tuple[MatchingPair, ...],
    *,
    reverse: bool,
) -> tuple[tuple[int, ...], int]:
    """Enumerate every underlying matching and retain exactly the acyclic ones."""

    cells, node_edges, directed_edges = _catalogue_graph(cb, candidates)
    all_cells = (1 << len(cells)) - 1
    acyclic_masks: list[int] = []
    enumerated = 0

    def recurse(remaining: int, matching_mask: int) -> None:
        nonlocal enumerated
        if not remaining:
            enumerated += 1
            if _mask_is_acyclic(len(cells), directed_edges, matching_mask):
                acyclic_masks.append(matching_mask)
            return
        if reverse:
            node = remaining.bit_length() - 1
        else:
            lowest = remaining & -remaining
            node = lowest.bit_length() - 1
        node_bit = 1 << node
        # The unmatched branch and every possible partner exhaust the choices
        # for the first remaining cell, hence each matching occurs exactly once.
        branches = node_edges[node]
        if reverse:
            branches = tuple(reversed(branches))
        recurse(remaining ^ node_bit, matching_mask)
        for neighbour, candidate_index in branches:
            neighbour_bit = 1 << neighbour
            if remaining & neighbour_bit:
                recurse(
                    remaining ^ node_bit ^ neighbour_bit,
                    matching_mask | (1 << candidate_index),
                )

    recurse(all_cells, 0)
    return tuple(sorted(acyclic_masks)), enumerated


def _allowed_candidate_mask(
    candidates: tuple[MatchingPair, ...],
    freeze_faces: frozenset[int],
    freeze_edges: frozenset[int],
) -> int:
    allowed = 0
    for index, (_, high) in enumerate(candidates):
        if high[0] == "F" and high[1] in freeze_faces:
            continue
        if high[0] == "E" and high[1] in freeze_edges:
            continue
        allowed |= 1 << index
    return allowed


def _count_underlying_matchings(
    cb: CellularBoundary,
    candidates: tuple[MatchingPair, ...],
    allowed_candidate_mask: int,
) -> int:
    cells, node_edges, _ = _catalogue_graph(cb, candidates)
    memo: dict[int, int] = {}

    def count(remaining: int) -> int:
        if not remaining:
            return 1
        if remaining in memo:
            return memo[remaining]
        lowest = remaining & -remaining
        node = lowest.bit_length() - 1
        total = count(remaining ^ lowest)
        for neighbour, candidate_index in node_edges[node]:
            neighbour_bit = 1 << neighbour
            if (
                allowed_candidate_mask & (1 << candidate_index)
                and remaining & neighbour_bit
            ):
                total += count(remaining ^ lowest ^ neighbour_bit)
        memo[remaining] = total
        return total

    return count((1 << len(cells)) - 1)


@dataclass(frozen=True)
class MatchingProfile:
    """Exact minima after filtering one complete acyclic catalogue."""

    freeze_faces: tuple[int, ...]
    freeze_edges: tuple[int, ...]
    enumerated_matchings: int
    acyclic_matchings: int
    cyclic_matchings: int
    maximum_pairs: int
    minimum_total_critical_cells: int
    minimum_critical_vertices: int
    minimum_critical_edges: int
    minimum_critical_faces: int
    critical_vectors_at_minimum_total: tuple[tuple[int, int, int], ...]
    witness: tuple[MatchingPair, ...]

    def verifies(
        self,
        catalogue: "AcyclicMatchingCatalogue",
        cb: CellularBoundary,
    ) -> bool:
        """Replay this filtered minimum from a complete catalogue."""

        if type(catalogue) is not AcyclicMatchingCatalogue:
            return False
        try:
            rebuilt = catalogue.profile(
                cb,
                freeze_faces=self.freeze_faces,
                freeze_edges=self.freeze_edges,
            )
        except (AttributeError, IndexError, TypeError, ValueError):
            return False
        return _exact_payload_equal(self, rebuilt)


@dataclass(frozen=True)
class AcyclicMatchingCatalogue:
    """Compact exhaustive catalogue of all acyclic Hasse matchings.

    A matching is stored as a bit mask in the fixed ``candidates`` tuple.  The
    catalogue also records how many *all* matchings were visited, so the
    difference from ``len(acyclic_masks)`` is the exact cyclic rejection count.
    """

    cell_counts: tuple[int, int, int]
    candidates: tuple[MatchingPair, ...]
    acyclic_masks: tuple[int, ...]
    enumerated_matchings: int
    cyclic_matchings: int

    def matching(self, mask: int) -> tuple[MatchingPair, ...]:
        if type(mask) is not int or mask < 0 or mask >= 1 << len(self.candidates):
            raise ValueError("matching mask is outside this catalogue")
        return tuple(
            candidate
            for index, candidate in enumerate(self.candidates)
            if mask & (1 << index)
        )

    def verifies(self, cb: CellularBoundary) -> bool:
        """Replay the *complete* catalogue in the reverse traversal order.

        Merely checking that every stored mask is acyclic cannot establish
        completeness: optimal masks could be deleted and reclassified as
        cyclic.  Public certificate verification therefore performs the full
        recount and compares every field with type-sensitive equality.
        """

        if type(cb) is not CellularBoundary:
            return False
        try:
            candidates = _matching_candidates(cb)
            masks, enumerated = _enumerate_matching_masks(
                cb, candidates, reverse=True
            )
            rebuilt = AcyclicMatchingCatalogue(
                (cb.num_verts, cb.num_edges, cb.num_faces),
                candidates,
                masks,
                enumerated,
                enumerated - len(masks),
            )
        except (AttributeError, IndexError, KeyError, TypeError, ValueError):
            return False
        return _exact_payload_equal(self, rebuilt)

    def profile(
        self,
        cb: CellularBoundary,
        *,
        freeze_faces: Sequence[int] = (),
        freeze_edges: Sequence[int] = (),
    ) -> MatchingProfile:
        """Verify completeness, then compute one exact filtered profile."""

        if not self.verifies(cb):
            raise ValueError("matching catalogue failed complete replay")
        return self._profile_from_verified_catalogue(
            cb,
            freeze_faces=freeze_faces,
            freeze_edges=freeze_edges,
        )

    def _profile_from_verified_catalogue(
        self,
        cb: CellularBoundary,
        *,
        freeze_faces: Sequence[int] = (),
        freeze_edges: Sequence[int] = (),
    ) -> MatchingProfile:
        """Internal fast path after this catalogue has replayed successfully."""

        if self.cell_counts != (cb.num_verts, cb.num_edges, cb.num_faces):
            raise ValueError("catalogue and cellular boundary have different sizes")
        try:
            frozen_faces = frozenset(freeze_faces)
            frozen_edges = frozenset(freeze_edges)
        except TypeError as exc:
            raise ValueError("frozen cell indices must be finite sequences") from exc
        if (
            any(type(index) is not int or not 0 <= index < cb.num_faces
                for index in frozen_faces)
            or any(type(index) is not int or not 0 <= index < cb.num_edges
                   for index in frozen_edges)
        ):
            raise ValueError("frozen cell index is outside the cellular boundary")
        allowed = _allowed_candidate_mask(
            self.candidates, frozen_faces, frozen_edges
        )
        masks = tuple(
            mask for mask in self.acyclic_masks if mask & ~allowed == 0
        )
        if not masks:  # the empty matching is always allowed and acyclic
            raise AssertionError("an acyclic matching profile unexpectedly became empty")
        enumerated = _count_underlying_matchings(cb, self.candidates, allowed)
        maximum_pairs = max(mask.bit_count() for mask in masks)
        total_cells = sum(self.cell_counts)
        at_maximum = tuple(
            mask for mask in masks if mask.bit_count() == maximum_pairs
        )

        def critical_vector(mask: int) -> tuple[int, int, int]:
            ve_pairs = sum(
                1
                for index, (low, _) in enumerate(self.candidates)
                if mask & (1 << index) and low[0] == "V"
            )
            ef_pairs = mask.bit_count() - ve_pairs
            return (
                cb.num_verts - ve_pairs,
                cb.num_edges - ve_pairs - ef_pairs,
                cb.num_faces - ef_pairs,
            )

        minimum_vectors = tuple(sorted(set(critical_vector(mask)
                                           for mask in at_maximum)))
        minimum_vertices = cb.num_verts
        minimum_edges = cb.num_edges
        minimum_faces = cb.num_faces
        for mask in masks:
            vector = critical_vector(mask)
            minimum_vertices = min(minimum_vertices, vector[0])
            minimum_edges = min(minimum_edges, vector[1])
            minimum_faces = min(minimum_faces, vector[2])
        witness_mask = min(at_maximum)
        return MatchingProfile(
            tuple(sorted(frozen_faces)),
            tuple(sorted(frozen_edges)),
            enumerated,
            len(masks),
            enumerated - len(masks),
            maximum_pairs,
            total_cells - 2 * maximum_pairs,
            minimum_vertices,
            minimum_edges,
            minimum_faces,
            minimum_vectors,
            self.matching(witness_mask),
        )


def enumerate_acyclic_matchings(
    cb: CellularBoundary,
    *,
    order: str = "lex",
) -> AcyclicMatchingCatalogue:
    """Exhaust every Hasse matching and retain all acyclic matchings exactly.

    ``order`` changes only the traversal, providing a reverse-order recount;
    the returned candidate order and sorted bit masks are canonical.
    """

    if type(order) is not str or order not in {"lex", "reverse"}:
        raise ValueError("matching enumeration order must be 'lex' or 'reverse'")
    candidates = _matching_candidates(cb)
    masks, enumerated = _enumerate_matching_masks(
        cb, candidates, reverse=order == "reverse"
    )
    return AcyclicMatchingCatalogue(
        (cb.num_verts, cb.num_edges, cb.num_faces),
        candidates,
        masks,
        enumerated,
        enumerated - len(masks),
    )


def hasse_acyclic_matching(cb: CellularBoundary,
                           freeze_faces: set = frozenset(),
                           freeze_edges: set = frozenset(),
                           seed: int = 0) -> list:
    """A greedy acyclic discrete Morse matching on the carrier Hasse diagram.

    Pairs unit-incidence ``(vertex, edge)`` and ``(edge, face)`` cells, adding
    a pair only if it keeps the directed Hasse graph acyclic (the defining
    condition of a discrete Morse matching).  Faces in ``freeze_faces`` (and
    edges in ``freeze_edges``) are never matched as the *high* cell, so they
    survive as critical — this is relative Morse reduction (theory §21.2).

    The matching is a list of ``((dim_lo, idx_lo), (dim_hi, idx_hi))`` pairs
    where dims are ``'V'``, ``'E'``, ``'F'`` and indices are into
    :attr:`CellularBoundary.verts` / ``.edges`` / ``.faces``.
    """
    import random as _rng
    incVE, incEF = _incidence(cb.d1, cb.d2)
    # face/edge indices that may not serve as the high element of a pair
    frozen_hi_faces = freeze_faces
    frozen_hi_edges = freeze_edges
    cand = [(("V", v), ("E", e)) for (v, e) in incVE
            if e not in frozen_hi_edges] + \
           [(("E", e), ("F", f)) for (e, f) in incEF
            if f not in frozen_hi_faces]
    _rng.Random(seed).shuffle(cand)
    matching: list = []
    for (lo, hi) in cand:
        used = {c for p in matching for c in p}
        if lo in used or hi in used:
            continue
        trial = matching + [(lo, hi)]
        if not _has_cycle(_hasse_directed(incVE, incEF, set(trial))):
            matching = trial
    return matching


def relative_acyclic_matching(cb: CellularBoundary, mu: dict,
                              seed: int = 0) -> list:
    """Relative Morse matching (theory §21.2): freeze every face with non-zero
    arithmetic value (the active 'semantic' faces).  Only zero-scaffolding and
    edges/vertices are matchable, so ``Phi`` is *visibly* unchanged (the active
    faces survive critical with their original ``mu``)."""
    face_ids = cb.faces
    freeze = {fj for fj, fid in enumerate(face_ids) if mu.get(fid, 0) != 0}
    return hasse_acyclic_matching(cb, freeze_faces=freeze, seed=seed)


# ---- Morse reduction (Schur-complement / Gaussian-elimination form) -----


@dataclass
class MorseReduction:
    """Result of reducing ``C_*(dK)`` by an acyclic Morse matching.

    Attributes
    ----------
    d1m, d2m : sage matrices over ZZ
        The reduced boundary matrices on the *critical* cells.
    crit_verts, crit_edges, crit_faces : list[int]
        Indices (into ``CellularBoundary.verts/edges/faces``) of the critical
        (unmatched) cells — the basis of the Morse complex ``M_*(dK)``.
    matching : list
        The acyclic matching used.
    """

    d1m: object
    d2m: object
    crit_verts: list
    crit_edges: list
    crit_faces: list
    matching: list


def morse_reduce(cb: CellularBoundary, matching: Sequence) -> MorseReduction:
    """Reduce ``C_*(dK)`` to the critical (Morse) complex via Schur complements.

    Eliminates each matched pair ``(a, b)`` (with unit incidence ``d[a,b] =
    +-1``) by a Gaussian-elimination step on the boundary matrices, dropping
    the matched cells.  Returns the reduced boundary matrices and the critical
    (surviving) cell indices.  The result is a chain complex with ``d^2 = 0``
    homotopy-equivalent to ``C_*(dK)`` (the matching is acyclic, verified by
    :func:`is_acyclic_matching`).
    """
    if not is_acyclic_matching(cb, matching):
        raise ValueError("morse_reduce requires a well-formed acyclic matching")
    from sage.all import matrix, ZZ
    d1 = matrix(ZZ, cb.d1)          # live copies
    d2 = matrix(ZZ, cb.d2)
    alive_V = set(range(cb.num_verts))
    alive_E = set(range(cb.num_edges))
    alive_F = set(range(cb.num_faces))

    # vertex-edge pairs first (remove vertices and edges; touch d1 and d2 rows)
    ve = [(lo, hi) for (lo, hi) in matching if lo[0] == "V" and hi[0] == "E"]
    ef = [(lo, hi) for (lo, hi) in matching if lo[0] == "E" and hi[0] == "F"]

    for pair in ve:
        (v, e) = pair[0][1], pair[1][1]
        if v not in alive_V or e not in alive_E:
            continue
        lam = int(d1[v, e])
        if lam == 0:
            continue
        # Schur on d1: d1[v', e'] -= d1[v', e]/lam * d1[v, e']  for v'!=v, e'!=e
        for vp in list(alive_V):
            if vp == v:
                continue
            dv = int(d1[vp, e])
            if dv == 0:
                continue
            for ep in list(alive_E):
                if ep == e:
                    continue
                vv = int(d1[v, ep])
                if vv != 0:
                    d1[vp, ep] = int(d1[vp, ep]) - (dv * vv) // lam
        alive_V.discard(v)
        alive_E.discard(e)

    # edge-face pairs (remove edges and faces; touch d2; d1 cols = edges already
    # removed above are gone from alive_E, so skip them)
    for pair in ef:
        (e, f) = pair[0][1], pair[1][1]
        if e not in alive_E or f not in alive_F:
            continue
        lam = int(d2[e, f])
        if lam == 0:
            continue
        # Schur on d2: d2[e', f'] -= d2[e', f]/lam * d2[e, f']  for e'!=e, f'!=f
        for ep in list(alive_E):
            if ep == e:
                continue
            df = int(d2[ep, f])
            if df == 0:
                continue
            for fp in list(alive_F):
                if fp == f:
                    continue
                ef_coef = int(d2[e, fp])
                if ef_coef != 0:
                    d2[ep, fp] = int(d2[ep, fp]) - (df * ef_coef) // lam
        alive_E.discard(e)
        alive_F.discard(f)

    crit_V = sorted(alive_V)
    crit_E = sorted(alive_E)
    crit_F = sorted(alive_F)
    vi = {v: i for i, v in enumerate(crit_V)}
    ei = {e: i for i, e in enumerate(crit_E)}
    fi = {f: i for i, f in enumerate(crit_F)}
    d1m = matrix(ZZ, len(crit_V), len(crit_E))
    for e in crit_E:
        for v in crit_V:
            d1m[vi[v], ei[e]] = int(d1[v, e])
    d2m = matrix(ZZ, len(crit_E), len(crit_F))
    for f in crit_F:
        for e in crit_E:
            d2m[ei[e], fi[f]] = int(d2[e, f])
    return MorseReduction(d1m=d1m, d2m=d2m, crit_verts=crit_V,
                          crit_edges=crit_E, crit_faces=crit_F,
                          matching=list(matching))


def morse_homology(cb: CellularBoundary, matching: Sequence):
    """Homology of the Morse (critical) complex, as a Sage homology dict."""
    from sage.all import ChainComplex, ZZ
    red = morse_reduce(cb, matching)
    # ChainComplex expects differentials keyed by degree; build from d1m, d2m.
    diffs = {}
    if red.d2m.nrows() or red.d2m.ncols():
        diffs[2] = red.d2m
    if red.d1m.nrows() or red.d1m.ncols():
        diffs[1] = red.d1m
    if not diffs:
        return {}
    cc = ChainComplex(diffs, degree_of_differential=-1, base_ring=ZZ)
    return cc.homology()


# ---- the algebraic Morse transfer of the arithmetic cocycle (eq. 37) ----


def algebraic_morse_transfer(cb: CellularBoundary, mu: dict,
                             matching: Sequence) -> dict:
    """Transfer the arithmetic cocycle ``mu`` and cycle ``z`` through a Morse
    matching; return a dict recording the transferred objects and the pairing.

    Computes (theory eq. 37):

    * ``z_M = p(z)`` — for the fundamental cycle ``z = sum_F F`` (a cycle, so
      the matched-face coordinates vanish under the matching column ops) this
      is the sum of the *critical* faces, each with coefficient 1;
    * ``mu_M = i^*(mu)`` — the cocycle transferred onto the critical faces by
      the live Schur-complement column operations
      ``mu[y] <- mu[y] - (d2[a,y]/lambda) mu[b]`` (accumulating gradient paths);
    * ``<mu_M, z_M>`` — verified to equal ``<mu, z> = Phi(K)`` *exactly*
      (the pairing is ``mu . E . E^{-1} . z`` at every elimination step).

    The returned dict has keys ``phi`` (``<mu,z>``), ``phi_M`` (``<mu_M,z_M>``),
    ``eq37_holds`` (bool), ``mu_M`` (dict critical-face-id -> expr),
    ``z_M`` (dict critical-face-id -> coeff), ``crit_faces`` (list of face ids),
    ``num_critical``, ``num_matched``.
    """
    if not is_acyclic_matching(cb, matching):
        raise ValueError(
            "algebraic_morse_transfer requires a well-formed acyclic matching"
        )
    from sage.all import matrix, ZZ
    d2 = matrix(ZZ, cb.d2)             # live copy (Schur-updated)
    face_ids = cb.faces
    mu_live = {fj: sp.expand(mu.get(face_ids[fj], 0)) for fj in range(cb.num_faces)}
    alive_F = set(range(cb.num_faces))
    alive_E = set(range(cb.num_edges))
    z_live = {fj: 1 for fj in range(cb.num_faces)}   # z = sum_F F

    ef_pairs = [(lo, hi) for (lo, hi) in matching if lo[0] == "E" and hi[0] == "F"]
    n_matched = 0
    for pair in ef_pairs:
        (e, f) = pair[0][1], pair[1][1]
        if e not in alive_E or f not in alive_F:
            continue
        lam = int(d2[e, f])
        if lam == 0:
            continue
        # cocycle transfer (uses the LIVE pivot row e)
        for y in list(alive_F):
            if y == f:
                continue
            c = int(d2[e, y])
            if c != 0:
                mu_live[y] = sp.expand(mu_live[y] - sp.Rational(c, lam) * mu_live[f])
        # full Schur on the surviving submatrix (so gradient paths accumulate)
        for ep in list(alive_E):
            if ep == e:
                continue
            db = int(d2[ep, f])
            if db == 0:
                continue
            for y in list(alive_F):
                if y == f:
                    continue
                ay = int(d2[e, y])
                if ay != 0:
                    d2[ep, y] = int(d2[ep, y]) - (db * ay) // lam
        alive_E.discard(e)
        alive_F.discard(f)
        del mu_live[f]
        del z_live[f]
        n_matched += 1

    crit_fj = sorted(alive_F)
    crit_face_ids = [face_ids[fj] for fj in crit_fj]
    mu_M = {face_ids[fj]: mu_live[fj] for fj in crit_fj}
    z_M = {face_ids[fj]: z_live[fj] for fj in crit_fj}
    phi = sp.expand(sum(mu.get(fid, 0) for fid in face_ids))
    phi_M = sp.expand(sum(mu_M[fid] * z_M[fid] for fid in crit_face_ids))
    return {
        "phi": phi,
        "phi_M": phi_M,
        "eq37_holds": sp.expand(phi - phi_M) == 0,
        "mu_M": mu_M,
        "z_M": z_M,
        "crit_faces": crit_face_ids,
        "num_critical": len(crit_face_ids),
        "num_matched": n_matched,
    }
