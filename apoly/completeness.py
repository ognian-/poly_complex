"""Ball-preserving completeness (theory-1.md §25.2; audit-1.md §5 / §7; the
direct sequel to work-30 / :mod:`apoly.pachner`).

§25.2 asks:

    Can every equality  Phi(K) = Phi(L)  between 3-ball complexes be realized
    by a sequence of local moves for which every intermediate carrier remains
    a 3-ball?

(A stronger version asks for a polynomial bound on the intermediate sizes.)

This module makes that question *computational* on the work-30 Pachner
machinery.  Two findings make it tractable and pin down its exact content:

  (1) THE DEFECT TELESCOPES — §25.2 is pure graph-reachability.

      For a move m : B -> B' the conservation defect is
      Delta(m) = Phi(B) - Phi(B')   (:func:`apoly.pachner.conservation_defect`).
      Along any path  K = B_0 -> B_1 -> ... -> B_n = L  the defects telescope:

          sum_i Delta(m_i) = Phi(B_0) - Phi(B_n) = Phi(K) - Phi(L).

      Hence  Phi(K) = Phi(L)  <=>  the path's total defect is zero — and this
      holds for EVERY path, automatically.  So §25.2 does *not* impose a
      separate "the defects must cancel" constraint beyond Phi-equality: it is
      exactly **graph-reachability** in the ball-preserving move graph.  The
      boundary conservation law (eq. 21) is the local avatar of this global
      telescope; there is no extra arithmetic obstruction to overcome.

  (2) THE ONLY GENUINE INVARIANT is the label structure of the
      NON-COLLAPSIBLE boundary vertices.

      Every ball-preserving move either preserves the boundary vertex set
      (interior 1<->4, 2<->3) or adds / removes a COLLAPSIBLE boundary vertex
      (boundary 1<->3 stellar and inverses).  No move relabels a surviving
      vertex.  A boundary vertex is collapsible by a 3->1 move only when its
      three incident boundary triangles share a single bulk apex
      (:func:`apoly.pachner.find_boundary_3_1_vertices`) — the *original*
      vertices of a single tetrahedron never satisfy this (each has three
      distinct bulk apices), so their labels are path-invariants.  Consequently:

        * with a constant alphabet {0,1} all same-label vertices are identified
          by the canonical form (:func:`canonical_key`), the invariant is
          trivial, and §25.2 reduces to plain connectivity of the move graph;
        * with a symbol alphabet, Phi(K)=Phi(L) does NOT in general force K, L
          into the same component (exhibited in exp46 §E) — §25.2 as literally
          stated is *false* in general; the true statement must quotient by, or
          fix, the non-collapsible boundary labels.

The module builds the ball-preserving move graph (BFS within a vertex / tet
budget, modulo label-preserving isomorphism — :func:`canonical_key`), partitions
it by Phi, and tests Phi-equal reachability — the operational form of §25.2.

Move set (all six directions, so the graph is undirected and connectivity is
well-defined):

    interior  1->4  (add interior vertex, label 0)      Phi-preserving
    interior  4->1  (collapse a degree-4 interior vertex) Phi-preserving
    interior  2->3  (flip two tets to three, guarded)    Phi-preserving
    interior  3->2  (collapse three tets to two)         Phi-preserving
    boundary  1->3  (stellar-subdivide a boundary tri)   Phi changes by Delta
    boundary  3->1  (collapse a degree-3 boundary vertex) Phi changes by -Delta

Every one of these is a ball-preserving PL move (work-30 §B); the graph's nodes
are therefore all 3-balls by construction, and :func:`is_ball` is used as a
cross-checking assertion on each newly discovered node.
"""

from __future__ import annotations

import itertools
from collections import defaultdict, deque
from dataclasses import dataclass
from typing import Callable, Iterable, Sequence

import sympy as sp

from .core import lab_sort_key
from . import pachner as P
from .pachner import TetBall

__all__ = [
    # moves
    "Move",
    "enum_moves",
    "apply_move",
    "INTERIOR_LABEL",
    # canonical form / iso
    "canonical_key",
    "are_label_iso",
    # graph exploration
    "explore_ball_graph",
    "BallGraph",
    # analysis
    "phi_fibers",
    "components",
    "fiber_component_report",
    "telescope_defect",
    "path_total_defect",
    "find_path",
    "max_intermediate_size",
    # completeness queries
    "phi_equal_pairs",
    "phi_equal_reachable",
    "sample_verify_ball",
    "reachability_report",
]


# ----------------------------------------------------------------------
# Moves
# ----------------------------------------------------------------------

INTERIOR_LABEL: int = 0   # interior vertices are always labelled 0 (Phi-irrelevant)


@dataclass(frozen=True)
class Move:
    """A ball-preserving move.  ``kind`` is one of the six tokens below;
    ``arg`` is the move site (a tet / face / edge / vertex id); ``label`` is the
    new vertex label for the two stellar moves (``None`` otherwise)."""
    kind: str          # "1-4" | "4-1" | "2-3" | "3-2" | "b1-3" | "b3-1"
    arg: object
    label: object = None

    def is_boundary(self) -> bool:
        return self.kind.startswith("b")

    def is_interior(self) -> bool:
        return not self.is_boundary()


def enum_moves(B: TetBall, alphabet: Sequence, max_verts: int,
               interior_label: int = INTERIOR_LABEL) -> list[Move]:
    """All admissible ball-preserving moves from ``B`` within ``max_verts``.

    The interior stellar move (1->4) inserts a vertex labelled
    ``interior_label`` (default 0 — its label never enters Phi, so 0 is a
    canonical choice).  Boundary stellar moves (b1->3) try every label in
    ``alphabet``.  All six move kinds are enumerated so the resulting graph is
    undirected.
    """
    moves: list[Move] = []
    n = B.num_verts()
    # interior 1->4 (adds one vertex)
    if n + 1 <= max_verts:
        for t in B.tets:
            moves.append(Move("1-4", t, interior_label))
    # interior 4->1 (removes one vertex)
    for v, _outer in P.find_4_1_vertices(B):
        moves.append(Move("4-1", v))
    # interior 2->3 (no vertex change)
    for f in P.find_2_3_pairs(B):
        moves.append(Move("2-3", f))
    # interior 3->2 (no vertex change)
    for e in P.find_3_2_edges(B):
        moves.append(Move("3-2", e))
    # boundary 1->3 (adds one vertex, labelled from the alphabet)
    if n + 1 <= max_verts:
        for tri in P.boundary_triangles(B):
            for lbl in alphabet:
                moves.append(Move("b1-3", tri, lbl))
    # boundary 3->1 (removes one vertex)
    for v, _outer in P.find_boundary_3_1_vertices(B):
        moves.append(Move("b3-1", v))
    return moves


def apply_move(B: TetBall, mv: Move) -> TetBall:
    """Apply a single move; returns a new :class:`TetBall`."""
    if mv.kind == "1-4":
        return P.pachner_1_4(B, mv.arg, label=mv.label)
    if mv.kind == "4-1":
        return P.pachner_4_1(B, mv.arg)
    if mv.kind == "2-3":
        return P.pachner_2_3(B, mv.arg)
    if mv.kind == "3-2":
        return P.pachner_3_2(B, mv.arg)
    if mv.kind == "b1-3":
        return P.boundary_1_3(B, mv.arg, label_new=mv.label)
    if mv.kind == "b3-1":
        return P.boundary_3_1(B, mv.arg)
    raise ValueError(f"unknown move kind {mv.kind!r}")


# ----------------------------------------------------------------------
# Canonical form (label-preserving isomorphism)
# ----------------------------------------------------------------------

def _lbl_tok(lbl) -> tuple:
    """A hashable total-order token for a label (constants < variables)."""
    return lab_sort_key(lbl)


def canonical_key(B: TetBall) -> tuple:
    """Complete invariant of ``B`` under label-preserving isomorphism.

    Two TetBalls are label-preserving-isomorphic (a vertex bijection preserving
    labels and the tetrahedron set) iff their canonical keys are equal.  The
    key is the lexicographically-smallest tet-id representation over all
    label-preserving vertex orderings, prefixed by the sorted label signature.

    Correctness: the key ranges over *all* label-preserving bijections (within
    each label class, every permutation is tried) and takes the lex-min, so two
    isomorphic balls attain the same minimum; conversely equal keys give a
    tet-and-label-preserving id bijection, i.e. an isomorphism.  Cost is
    prod_i (|class_i|!) permutations — cheap for the small balls §25.2 is tested
    on (vertex budget <= 7).
    """
    # partition vertices by label token
    classes: dict[tuple, list[int]] = defaultdict(list)
    for v in B.labels:
        classes[_lbl_tok(B.labels[v])].append(v)
    ordered_tokens = sorted(classes)
    class_lists = [sorted(classes[t]) for t in ordered_tokens]
    label_sig = tuple(tok for tok, cl in zip(ordered_tokens, class_lists)
                      for _ in cl)
    # lex-min tet-id representation over permutations within label classes
    best: tuple | None = None
    for perms in itertools.product(*(itertools.permutations(cl)
                                     for cl in class_lists)):
        mapping: dict[int, int] = {}
        cid = 0
        for perm in perms:
            for v in perm:
                mapping[v] = cid
                cid += 1
        tets_canon = sorted(tuple(sorted(mapping[v] for v in t)) for t in B.tets)
        key = tuple(tets_canon)
        if best is None or key < best:
            best = key
    return (label_sig, best)


def are_label_iso(B1: TetBall, B2: TetBall) -> bool:
    """``True`` iff ``B1`` and ``B2`` are label-preserving isomorphic."""
    return canonical_key(B1) == canonical_key(B2)


# ----------------------------------------------------------------------
# Graph exploration
# ----------------------------------------------------------------------

@dataclass
class BallGraph:
    """The ball-preserving move graph reachable from a seed.

    Attributes
    ----------
    nodes : dict[key, TetBall]
        Canonical-key -> a representative TetBall.
    dist : dict[key, int]
        Canonical-key -> BFS distance from the seed.
    edges : list[tuple]
        Each ``(key_from, key_to, kind, defect)``; ``defect`` is the
        conservation defect ``Phi(from) - Phi(to)`` (0 for interior moves).
    adj : dict[key, list[tuple]]
        ``key -> [(neighbour_key, kind, defect), ...]`` (undirected).
    phi : dict[key, sp.Expr]
        Canonical-key -> ``Phi`` (cached).
    """
    nodes: dict = None
    dist: dict = None
    edges: list = None
    adj: dict = None
    phi: dict = None
    seed_key: object = None
    alphabet: tuple = ()
    max_verts: int = 0
    max_tets: int = 0

    def num_nodes(self) -> int:
        return len(self.nodes)

    def num_edges(self) -> int:
        return len(self.edges)

    def representative(self, key) -> TetBall:
        return self.nodes[key]


def explore_ball_graph(seed: TetBall, alphabet: Sequence, *,
                       max_verts: int, max_tets: int,
                       max_nodes: int = 2000,
                       verify_ball: bool = True,
                       interior_label: int = INTERIOR_LABEL) -> BallGraph:
    """BFS over the ball-preserving move graph from ``seed``.

    Stops when ``max_nodes`` distinct canonical nodes have been found, or the
    reachable set within the ``max_verts`` / ``max_tets`` budget is exhausted.
    Each newly discovered node is cross-checked to be a 3-ball
    (``verify_ball``); an implementation bug that produced a non-ball would
    raise here.
    """
    g = BallGraph(alphabet=tuple(alphabet), max_verts=max_verts,
                  max_tets=max_tets)
    g.nodes, g.dist, g.edges, g.adj, g.phi = {}, {}, [], defaultdict(list), {}
    seed_key = canonical_key(seed)
    g.seed_key = seed_key
    g.nodes[seed_key] = seed
    g.dist[seed_key] = 0
    g.phi[seed_key] = P.phi_tet(seed)
    if verify_ball and not P.is_ball(seed):
        raise AssertionError("seed is not a 3-ball")
    queue = deque([seed_key])
    while queue and len(g.nodes) < max_nodes:
        k = queue.popleft()
        B = g.nodes[k]
        for mv in enum_moves(B, alphabet, max_verts, interior_label):
            try:
                B2 = apply_move(B, mv)
            except Exception:
                continue                    # move not applicable at this site
            if B2.num_tets() > max_tets:
                continue
            if B2.num_verts() > max_verts:
                continue
            k2 = canonical_key(B2)
            # record the (directed) edge + defect
            if mv.is_interior():
                defect = sp.Integer(0)
            else:
                defect = sp.expand(P.phi_tet(B) - P.phi_tet(B2))
            g.edges.append((k, k2, mv.kind, defect))
            g.adj[k].append((k2, mv.kind, defect))
            g.adj[k2].append((k, _inverse_kind(mv.kind), -defect))
            if k2 not in g.nodes:
                if verify_ball and not P.is_ball(B2):
                    raise AssertionError(
                        f"move {mv.kind} produced a non-ball from a ball:\n"
                        f"  from {k}\n  to   {k2}")
                g.nodes[k2] = B2
                g.dist[k2] = g.dist[k] + 1
                g.phi[k2] = P.phi_tet(B2)
                queue.append(k2)
                if len(g.nodes) >= max_nodes:
                    break
    return g


def _inverse_kind(kind: str) -> str:
    return {"1-4": "4-1", "4-1": "1-4", "2-3": "3-2", "3-2": "2-3",
            "b1-3": "b3-1", "b3-1": "b1-3"}[kind]


# ----------------------------------------------------------------------
# Analysis: Phi-fibers, components, the telescope, paths
# ----------------------------------------------------------------------

def phi_fibers(g: BallGraph) -> dict[sp.Expr, list[object]]:
    """Partition nodes by their ``Phi`` value: ``{phi: [key, ...]}``."""
    fib: dict[sp.Expr, list[object]] = defaultdict(list)
    for k, phi in g.phi.items():
        fib[sp.expand(phi)].append(k)
    return dict(fib)


def components(g: BallGraph) -> list[set]:
    """Connected components of the (undirected) move graph."""
    seen: set = set()
    comps: list[set] = []
    for start in g.nodes:
        if start in seen:
            continue
        comp: set = set()
        dq = deque([start])
        seen.add(start)
        while dq:
            k = dq.popleft()
            comp.add(k)
            for k2, _kind, _d in g.adj[k]:
                if k2 not in seen:
                    seen.add(k2)
                    dq.append(k2)
        comps.append(comp)
    return comps


def fiber_component_report(g: BallGraph) -> dict[sp.Expr, dict]:
    """For each ``Phi``-fiber, report its size and how many connected
    components of the move graph it meets."""
    comps = components(g)
    node_comp = {}
    for i, comp in enumerate(comps):
        for k in comp:
            node_comp[k] = i
    fibs = phi_fibers(g)
    report: dict[sp.Expr, dict] = {}
    for phi, keys in fibs.items():
        comp_ids = {node_comp[k] for k in keys}
        report[sp.expand(phi)] = {
            "size": len(keys),
            "n_components": len(comp_ids),
            "components": sorted(comp_ids),
        }
    return report


def find_path(g: BallGraph, k_from, k_to) -> list[object] | None:
    """Shortest undirected path ``k_from -> ... -> k_to`` in the move graph
    (BFS); ``None`` if unreachable."""
    if k_from == k_to:
        return [k_from]
    prev: dict = {k_from: None}
    dq = deque([k_from])
    while dq:
        k = dq.popleft()
        for k2, _kind, _d in g.adj[k]:
            if k2 in prev:
                continue
            prev[k2] = k
            if k2 == k_to:
                # reconstruct
                path = [k2]
                while prev[path[-1]] is not None:
                    path.append(prev[path[-1]])
                path.reverse()
                return path
            dq.append(k2)
    return None


def path_total_defect(g: BallGraph, path: Sequence) -> sp.Expr:
    """``sum_i Delta(m_i)`` along a path, read off the stored directed edges.
    Equals ``Phi(start) - Phi(end)`` by the telescope identity
    (checked in exp46 §B)."""
    total = sp.Integer(0)
    for a, b in zip(path, path[1:]):
        # find the directed edge a -> b
        d = None
        for k2, _kind, delta in g.adj[a]:
            if k2 == b:
                d = delta
                break
        if d is None:
            raise ValueError(f"no edge {a} -> {b} in graph")
        total = sp.expand(total + d)
    return total


def telescope_defect(g: BallGraph, path: Sequence) -> sp.Expr:
    """Alias emphasising the telescope identity: the total defect along any
    path equals ``Phi(start) - Phi(end)``."""
    return path_total_defect(g, path)


def max_intermediate_size(g: BallGraph, path: Sequence) -> int:
    """Largest tetrahedron count along a path (the quantity the *strong* §25.2
    asks to bound polynomially)."""
    return max(g.nodes[k].num_tets() for k in path)


# ----------------------------------------------------------------------
# Completeness queries
# ----------------------------------------------------------------------

def phi_equal_pairs(g: BallGraph) -> list[tuple]:
    """All unordered pairs of *non-isomorphic* nodes with equal ``Phi``
    (the pairs §25.2 asks about)."""
    fibs = phi_fibers(g)
    pairs: list[tuple] = []
    for phi, keys in fibs.items():
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                pairs.append((keys[i], keys[j], phi))
    return pairs


def phi_equal_reachable(g: BallGraph) -> dict:
    """Of the Phi-equal non-isomorphic pairs, how many are reachable by a
    ball-preserving path (every intermediate a ball)?

    Returns a dict with counts and the list of unreachable pairs (if any —
    the honest negative evidence for §25.2).
    """
    pairs = phi_equal_pairs(g)
    reachable = 0
    unreachable: list[tuple] = []
    for k1, k2, phi in pairs:
        if find_path(g, k1, k2) is not None:
            reachable += 1
        else:
            unreachable.append((k1, k2, phi))
    return {
        "n_pairs": len(pairs),
        "n_reachable": reachable,
        "unreachable": unreachable,
    }


# ----------------------------------------------------------------------
# Independent-target reachability (the non-tautological completeness test)
# ----------------------------------------------------------------------

def sample_verify_ball(g: BallGraph, n: int, rng=None) -> list:
    """Cross-check ``is_ball`` on a random sample of ``n`` discovered nodes.

    The move guards make ball-preservation provable, so the large enumerations
    run with ``verify_ball=False``; this helper recovers the independent
    Sage-homology cross-check on a sample, catching any residual guard gap.
    Returns the list of non-ball keys found (empty iff the sample is clean).
    """
    import random as _r
    rng = rng or _r.Random(0)
    keys = list(g.nodes.keys())
    sample = rng.sample(keys, min(n, len(keys)))
    bad = [k for k in sample if not P.is_ball(g.nodes[k])]
    return bad


def reachability_report(g: BallGraph, targets: list[TetBall]) -> dict:
    """For each *independently constructed* target ball, report whether it lies
    in the explored component (by canonical key), its Phi, BFS distance from
    the seed, and — if reachable — the max intermediate tetrahedron count along
    a shortest connecting path (the quantity the *strong* §25.2 bounds).

    This is the non-tautological completeness test: the targets are built
    without reference to the move graph (single tets, bipyramids,
    ``realize_glued`` carriers, ...), so their reachability is genuine
    evidence for / against §25.2 rather than a BFS artefact.
    """
    rows = []
    n_reached = 0
    for T_ in targets:
        key = canonical_key(T_)
        phi = sp.expand(P.phi_tet(T_))
        if key in g.nodes:
            n_reached += 1
            path = find_path(g, g.seed_key, key) or [g.seed_key, key]
            mis = max_intermediate_size(g, path)
            rows.append({
                "name": T_.name, "reached": True, "phi": phi,
                "dist": g.dist.get(key), "max_inter_tets": mis,
                "n_tets": T_.num_tets(),
            })
        else:
            rows.append({
                "name": T_.name, "reached": False, "phi": phi,
                "dist": None, "max_inter_tets": None,
                "n_tets": T_.num_tets(),
            })
    return {"n_targets": len(targets), "n_reached": n_reached, "rows": rows}
