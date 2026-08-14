"""One-seed ball-move exploration (theory-1.md §25.2; work 31--34).

§25.2 asks:

    Can every equality  Phi(K) = Phi(L)  between 3-ball complexes be realized
    by a sequence of local moves for which every intermediate carrier remains
    a 3-ball?

(A stronger version asks for a polynomial bound on the intermediate sizes.)

This module makes that question computational on the work-30 Pachner
machinery.  Audit 2 corrected two interpretations of the resulting data:

  (1) THE DEFECT TELESCOPES, BUT THAT DOES NOT MAKE EACH EDGE SOUND.

      For a move m : B -> B' the conservation defect is
      Delta(m) = Phi(B) - Phi(B')   (:func:`apoly.pachner.conservation_defect`).
      Along any path  K = B_0 -> B_1 -> ... -> B_n = L  the defects telescope:

          sum_i Delta(m_i) = Phi(B_0) - Phi(B_n) = Phi(K) - Phi(L).

      Hence equal-Phi endpoints make the total defect zero automatically.  A
      path with nonzero intermediate defects is a *balanced-debt* path, not a
      path of valid arithmetic rules as defined edgewise in theory §9.  The
      edgewise-sound, quotient-sound, and balanced-debt problems are distinct;
      :mod:`apoly.semantics` keeps them separate.

  (2) THE SEARCH IS A ONE-SEED BFS, NOT A BOUNDED COMPLETENESS ENUMERATION.

      Every ball-preserving move either preserves the boundary vertex set
      (interior 1<->4, 2<->3) or adds / removes a boundary vertex (boundary
      1<->3 stellar and inverses).  No move relabels a surviving vertex, and a
      boundary vertex is collapsible by a 3->1 move only when its three
      incident boundary triangles share a single bulk apex
      (:func:`apoly.pachner.find_boundary_3_1_vertices`).  An early draft of
      this module predicted that the labels of the *non-collapsible* boundary
      vertices (in particular the four original vertices of a single
      tetrahedron) would therefore be path-invariants, fragmenting the
      Phi-fiber and making §25.2 *false* for a symbol alphabet.  THIS
      PREDICTION IS REFUTED, in two stages:

        * for the constant alphabet {0,1} (work-31 / exp46 §D): the path
          T(1,1,1,1) -> T(0,0,0,0) in 8 moves shows a boundary stellar
          subdivision (b1->3) changes the original vertices' bulk-incidence
          and MAKES them collapsible, so their labels are not path-invariants;
        * for the symbol alphabet {0,1,a,b} (work-34 / exp49): the same
          mechanism — (b1->3 add a labelled vertex, b3->1 collapse a
          now-collapsible original vertex) — trades boundary labels while
          preserving Phi up to a path-defect that telescopes to zero.  All
          665 polynomial Phi-fibers in the v6/t8 reachable component are
          connected (10485 nodes), and 1 921 161 of 1 955 883
          Phi-equal pairs have DIFFERENT boundary-label-multisets yet are all
          reachable — the boundary label structure is not an invariant in
          either alphabet.  A candidate bound ``max(|K|,|L|)+C`` with ``C=5``
          had no violations in 3000 sampled pairs inside that component; this
          is finite evidence, not a universal strong-completeness result.
          ``reduce_ball`` preserved ``Phi`` on 200/200 sampled symbol labels.

      The module builds the portion of the ball-preserving move graph reachable
      from one seed (BFS within a vertex/tet budget, modulo label-preserving
      isomorphism -- :func:`canonical_key` or :func:`canonical_key_fast`).
      Its connectedness is true by construction.  The independently built
      targets are useful positive witnesses, but the code does not enumerate
      every ball in the stated budget and does not prove completeness or a
      universal path-size bound.

Move set (all six directions, so the graph is undirected and connectivity is
well-defined):

    interior  1->4  (add interior vertex, label 0)      Phi-preserving
    interior  4->1  (collapse a degree-4 interior vertex) Phi-preserving
    interior  2->3  (flip two tets to three, guarded)    Phi-preserving
    interior  3->2  (collapse three tets to two)         Phi-preserving
    boundary  1->3  (stellar-subdivide a boundary tri)   Phi changes by Delta
    boundary  3->1  (collapse a degree-3 boundary vertex) Phi changes by -Delta

Every move is intended as a ball-preserving PL move and is guarded by the
local incidence conditions implemented in :mod:`apoly.pachner`.  The optional
node check is :func:`apoly.pachner.passes_homology_ball_screen`, a necessary
homology/incidence screen rather than a PL-recognition certificate.  Certified
histories and stronger carrier detectors are kept as a separate obligation.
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
    # fast canonical form via nauty (work-33)
    "build_colored_bipartite",
    "canonical_key_fast",
    "are_label_iso_fast",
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
    # the strong version of §25.2 (work-32: intermediate-size bounds)
    "reduce_ball",
    "reduction_max_intermediate",
    "fixed_point",
    "fixed_point_key",
    "share_core",
    "core_connection_bound",
    "constructive_max_intermediate",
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
# Fast canonical form via nauty (work-33; the direct sequel to work-32)
# ----------------------------------------------------------------------
#
# :func:`canonical_key` is a *complete* invariant under label-preserving iso,
# but its cost is ``prod_i |class_i|!`` permutations — factorial in the size of
# each same-label vertex class.  work-32 showed this is the single bottleneck
# blocking (a) measuring the core-connection constant ``C(Phi)`` beyond
# ``Phi = 8`` (the ``Phi = 10`` fixed point has 7 all-1 vertices => 5040
# perms/node), (b) the symbol-alphabet extension, and (c) exhaustive
# enumeration past budget 7.
#
# The fix is to replace the factorial brute force with a graph-canonical-
# labelling algorithm (nauty, via Sage's ``Graph.canonical_label``).  The
# reduction is the standard one: a labelled simplicial complex is encoded as a
# COLOURED BIPARTITE INCIDENCE GRAPH —
#
#   * one graph-node per complex vertex, coloured by its label;
#   * one graph-node per tetrahedron, coloured with a distinguished "tet"
#     colour;
#   * an edge ``v -- t`` iff vertex ``v`` lies in tetrahedron ``t`` —
#
# and a label-preserving complex isomorphism is EXACTLY a colour-preserving
# graph isomorphism of this bipartite graph.  Nauty computes a canonical form
# of a coloured graph in roughly polynomial time (individualisation-refinement),
# removing the factorial.
#
# :func:`canonical_key_fast` is a drop-in replacement for :func:`canonical_key`:
# a complete invariant with the same equality relation, verified to induce the
# IDENTICAL equivalence relation on the whole budget-6/8 graph (exp48 §C).
#
# This is a computational tool, not a theorem: it does not by itself resolve
# the open math (does ``C(Phi)`` stay bounded?).  But it removes the
# computational obstruction work-32 characterized, so that question becomes
# MEASURABLE (exp48 §E).  The construction is in :mod:`apoly.completeness`
# because it is the canonical form the move graph quotients by.


def build_colored_bipartite(B: TetBall):
    """Encode ``B`` as a coloured bipartite (vertex | tetrahedron) graph.

    Returns ``(G, partition, vids, vidx, lcolor, tet_color)`` where

      * ``G``           a :class:`sage.graphs.graph.Graph`;
      * ``partition``   list of colour classes (a list of graph-node id lists),
                        one per distinct label then one for the tet-nodes —
                        the initial colouring ``canonical_label`` respects;
      * ``vids``        ``sorted(B.labels)`` (complex vertex ids in graph order);
      * ``vidx``        ``{complex vertex id -> graph node index 0..V-1}``;
      * ``lcolor``      ``{label -> colour index}`` (constants before variables,
                        via :func:`apoly.core.lab_sort_key`);
      * ``tet_color``   the colour index of the tetrahedron nodes.

    A label-preserving isomorphism of TetBalls is exactly a colour-preserving
    isomorphism of this bipartite graph (vertex-nodes map to vertex-nodes of
    the same label colour, tet-nodes to tet-nodes, incidence preserved).
    """
    from sage.graphs.graph import Graph
    distinct = sorted(set(B.labels.values()), key=_lbl_tok)
    lcolor = {l: i for i, l in enumerate(distinct)}
    tet_color = len(distinct)            # one more colour, distinct from labels
    vids = sorted(B.labels)
    vidx = {v: i for i, v in enumerate(vids)}
    V = len(vids)
    T = len(B.tets)
    G = Graph()
    G.add_edges((vidx[v], V + ti) for ti, tet in enumerate(B.tets) for v in tet)
    # colour classes: one per label (over the vertex-nodes), then the tet-nodes
    partition = [[] for _ in range(tet_color + 1)]
    for i, v in enumerate(vids):
        partition[lcolor[B.labels[v]]].append(i)
    for ti in range(T):
        partition[tet_color].append(V + ti)
    return G, partition, vids, vidx, lcolor, tet_color


def canonical_key_fast(B: TetBall) -> tuple:
    """Complete invariant of ``B`` under label-preserving isomorphism — the
    nauty-backed replacement for :func:`canonical_key`.

    Two TetBalls are label-preserving-isomorphic iff their fast keys are equal.
    Computed by canonical-labelling the coloured bipartite incidence graph of
    ``B`` (:func:`build_colored_bipartite`) and serialising the canonical
    coloured structure: the sorted list of ``(canonical vertex-id, label-colour)``
    pairs plus the sorted list of canonical tetrahedra (each a sorted 4-tuple of
    canonical vertex-ids).  This pair rebuilds the canonical coloured bipartite
    graph uniquely, hence is a complete invariant.

    Cost is nauty's (roughly polynomial) individualisation-refinement on a
    graph of ``V + T`` nodes, INDEPENDENT of the label-class sizes — so it does
    not pay the ``prod_i |class_i|!`` of :func:`canonical_key`.  On the
    ``Phi = 10`` all-1 fixed point (5040 perms for the brute-force key) it is
    ~100x faster (exp48 §D).
    """
    G, partition, vids, vidx, lcolor, _tet_color = build_colored_bipartite(B)
    _canon, cert = G.canonical_label(partition=partition, certificate=True)
    V = len(vids)
    # canonical coloured incidence structure.  We record the ACTUAL LABEL of
    # each canonical vertex-id (not the local colour index — that is
    # per-complex and would merge e.g. T(1,1,1,1) with T(0,0,0,0), which are
    # both "4 vertex-nodes of colour 0" locally but carry different labels).
    # Sorting by ``cert[i]`` (a bijection onto the canonical ids) is total.
    canon_vlabels = tuple(sorted(
        (cert[i], B.labels[vids[i]]) for i in range(V)))
    canon_tets = tuple(sorted(
        tuple(sorted(cert[vidx[v]] for v in tet)) for tet in B.tets))
    return (canon_vlabels, canon_tets)


def are_label_iso_fast(B1: TetBall, B2: TetBall) -> bool:
    """``True`` iff ``B1`` and ``B2`` are label-preserving isomorphic (fast)."""
    return canonical_key_fast(B1) == canonical_key_fast(B2)


# ----------------------------------------------------------------------
# Graph exploration
# ----------------------------------------------------------------------

@dataclass
class BallGraph:
    """The ball-preserving move graph reachable from a single seed.

    Every stored node has a path to ``seed_key`` by construction.  Thus one
    component, and reachability of every stored pair, are search invariants and
    not evidence that an ambient bounded universe is connected.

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
    # Search provenance.  This graph is never an enumeration of the ambient
    # class of all balls within the numerical caps.
    scope: str = "seed_component"
    truncated: bool = False
    search_exhausted: bool = False
    ambient_universe_enumerated: bool = False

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
                       interior_label: int = INTERIOR_LABEL,
                       key_fn: Callable[[TetBall], object] = canonical_key
                       ) -> BallGraph:
    """BFS over the ball-preserving move graph from ``seed``.

    Stops when ``max_nodes`` distinct canonical nodes have been found, or the
    reachable set within the ``max_verts`` / ``max_tets`` budget is exhausted.
    With ``verify_ball=True``, each newly discovered node is required to pass
    :func:`apoly.pachner.passes_homology_ball_screen`.  This catches many
    incidence errors but is not PL-ball recognition; certified histories and
    stronger detectors are separate evidence.

    ``key_fn`` is the canonical-form routine used to quotient nodes (default
    :func:`canonical_key`, the brute-force complete invariant).  Pass
    :func:`canonical_key_fast` for the nauty-backed variant — essential once
    same-label vertex classes grow past ~6 (work-33 / exp48 §D–§E).
    """
    if max_nodes < 1:
        raise ValueError("max_nodes must be positive")
    g = BallGraph(alphabet=tuple(alphabet), max_verts=max_verts,
                  max_tets=max_tets)
    g.nodes, g.dist, g.edges, g.adj, g.phi = {}, {}, [], defaultdict(list), {}
    seed_key = key_fn(seed)
    g.seed_key = seed_key
    g.nodes[seed_key] = seed
    g.dist[seed_key] = 0
    g.phi[seed_key] = P.phi_tet(seed)
    if verify_ball and not P.passes_homology_ball_screen(seed):
        raise AssertionError("seed fails the homology-ball screen")
    queue = deque([seed_key])
    hit_node_cap = max_nodes == 1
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
            k2 = key_fn(B2)
            # record the (directed) edge + defect
            if mv.is_interior():
                defect = sp.Integer(0)
            else:
                defect = sp.expand(P.phi_tet(B) - P.phi_tet(B2))
            g.edges.append((k, k2, mv.kind, defect))
            g.adj[k].append((k2, mv.kind, defect))
            g.adj[k2].append((k, _inverse_kind(mv.kind), -defect))
            if k2 not in g.nodes:
                if verify_ball and not P.passes_homology_ball_screen(B2):
                    raise AssertionError(
                        f"move {mv.kind} failed the homology-ball screen:\n"
                        f"  from {k}\n  to   {k2}")
                g.nodes[k2] = B2
                g.dist[k2] = g.dist[k] + 1
                g.phi[k2] = P.phi_tet(B2)
                queue.append(k2)
                if len(g.nodes) >= max_nodes:
                    hit_node_cap = True
                    break
    g.truncated = hit_node_cap
    g.search_exhausted = not hit_node_cap and not queue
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
    """Connected components of the stored graph.

    For an unmodified :func:`explore_ball_graph` result this is necessarily one
    component.  The function remains useful for caller-created subgraphs.
    """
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
    """Reachability among Phi-equal pairs already stored in ``g``.

    A one-seed BFS makes every such pair reachable by construction.  This is a
    consistency query, not an ambient completeness test.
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
# Independent-target reachability (a non-tautological positive-target probe)
# ----------------------------------------------------------------------

def sample_verify_ball(g: BallGraph, n: int, rng=None) -> list:
    """Run the homology-ball screen on ``n`` sampled discovered nodes.

    The move guards make ball-preservation provable, so the large enumerations
    run with ``verify_ball=False``; this helper recovers the independent
    Sage-homology cross-check on a sample, catching many residual guard gaps.
    Passing it does not recognize a PL ball.  The returned keys are precisely
    those that fail the necessary screen.
    """
    import random as _r
    rng = rng or _r.Random(0)
    keys = list(g.nodes.keys())
    sample = rng.sample(keys, min(n, len(keys)))
    bad = [k for k in sample
           if not P.passes_homology_ball_screen(g.nodes[k])]
    return bad


def reachability_report(g: BallGraph, targets: list[TetBall]) -> dict:
    """For each *independently constructed* target ball, report whether it lies
    in the explored component (by canonical key), its Phi, BFS distance from
    the seed, and — if reachable — the max intermediate tetrahedron count along
    a shortest connecting path (the quantity the *strong* §25.2 bounds).

    This is a non-tautological positive-target probe: the targets are built
    without reference to the move graph (single tets, bipyramids,
    ``realize_glued`` carriers, ...), so their reachability is genuine
    positive evidence rather than a BFS artefact.  It is not a completeness
    test because the target panel is not an ambient enumeration.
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


# ----------------------------------------------------------------------
# The STRONG version of §25.2 — intermediate-size bounds (work-32)
# ----------------------------------------------------------------------
#
# §25.2 asks whether every Phi-equal pair of balls can be joined by a
# ball-preserving path.  Work 31--34 supplied bounded positive witnesses and
# path-size measurements, not even a bounded universal answer: their graph is
# generated by a one-seed BFS and is connected by construction.  The functions
# below measure candidate constructive bounds inside that selected component.
#
#     can the SIZE OF THE INTERMEDIATE COMPLEXES be bounded polynomially in
#     the input sizes?
#
# This section studies a candidate construction inside the reachable
# budget-6/8 component, via a three-piece decomposition of a path K -> L:
#
#   K --reduce--> fp(K) --core-connect--> fp(L) --reduce^-1--> L
#
# where the three pieces have independently bounded intermediate size:
#
#   (1) REDUCTION is size-monotone.  The greedy collapse reduction
#       :func:`reduce_ball` applies only the three collapsing moves
#       (4->1, 3->2, b3->1), each of which strictly DECREASES the tetrahedron
#       count.  Hence every intermediate of K -> fp(K) has <= |K| tets
#       (verified on the whole 274-node graph: 0 violations).  The reduction
#       terminates at a locally-minimal FIXED POINT fp(K) (no collapse
#       applies), a small ball whose size grows ~linearly with Phi (|fp| ~=
#       Phi/2).  Interior moves (1->4, 2->3 and inverses) are ALWAYS
#       Phi-preserving; the reduction tries them first (lex order), and the
#       residual b3->1 collapses that fire are empirically Phi-preserving
#       too (274/274 nodes, and on all-1 stacks of depth 0..6).
#
#   (2) FIXED POINTS ARE SMALL AND MUTUALLY CLOSE.  The fixed points form a
#       small "core" of the move graph (within budget 6/8: 47 fixed points,
#       all of 1..3 tetrahedra), and any two of them — even across DIFFERENT
#       Phi-fibers — connect through a path whose max intermediate is bounded
#       by an absolute constant C (measured C <= 5 within budget 6/8).
#       :func:`core_connection_bound` computes C for a given graph.
#
#   (3) Hence the full constructive path K -> fp(K) -> fp(L) -> reverse(L)
#       has max intermediate <= max(|K|, |L|, C) — a LINEAR bound
#       (:func:`constructive_max_intermediate`).  Within budget 6/8 this
#       holds for ALL 14 782 Phi-equal pairs (0 violations, ratio ~1.00).
#
# The SAME-CORE special case (reduce(K) = reduce(L), e.g. two interior
# re-triangulations of one ball) is even cleaner: the core-connection piece
# vanishes and the bound is exactly max(|K|, |L|) — the bounded-detour form of
# Pachner's theorem for the interior.  Verified on growing interior-
# subdivision families (k = 1..6, ratio 1.00).
#
# OPEN (characterized).  Whether the core-connection constant C stays bounded
# (or grows only polynomially) as Phi grows beyond the exhaustive regime is
# the remaining question.  Measuring it is bottlenecked by the
# canonical-isomorphism cost (n! permutations per node at n same-label
# vertices), not by the move enumeration; the natural sequel is a
# nauty / libgap canonical labelling.

# collapse order: interior collapses (4->1, 3->2) before boundary (b3->1).
# Lexicographically "4-1" < "3-2" < "b3-1", so this tuple is also the sort
# order; interior moves are always Phi-preserving, so trying them first is
# what makes the reduction Phi-preserving in practice (see module note above).
_COLLAPSE_ORDER = ("4-1", "3-2", "b3-1")


def _phi_l1(phi: sp.Expr) -> int:
    """The L1-norm of ``Phi`` — sum of absolute values of its coefficients.

    An ALPHABET-INDEPENDENT notion of the "size" of ``Phi`` used where the
    constant-alphabet code used ``int(Phi)`` (which raises once ``Phi`` is a
    polynomial).  For the constant alphabet ``{0,1}`` ``Phi`` is a
    non-negative integer and its L1-norm EQUALS that integer, so this is
    backward-compatible (``Phi=10 -> 10``).  For a symbol alphabet ``Phi`` is
    a polynomial (e.g. ``2*a**2*b + 2*a*b**2 -> 4``) and the L1-norm is a
    meaningful size invariant (it counts, with multiplicity, the boundary
    triangles that carry a nonzero label product).
    """
    e = sp.expand(phi)
    if not e.free_symbols:                       # constant alphabet: Phi is an int
        return abs(int(e))
    poly = sp.Poly(e)
    if poly.is_zero:
        return 0
    return int(sum(abs(c) for c in poly.coeffs()))


def _collapse_candidates(B: TetBall) -> list[tuple[str, object]]:
    """All admissible collapsing moves on ``B``, interior-first.

    Returns ``[(kind, site), ...]`` with ``kind`` in ``_COLLAPSE_ORDER``
    (interior 4->1 / 3->2 before boundary 3->1) and sites sorted by their
    string token, so the enumeration is deterministic.
    """
    cands: list[tuple[str, object]] = []
    for v, _outer in P.find_4_1_vertices(B):
        cands.append(("4-1", v))
    for e in P.find_3_2_edges(B):
        cands.append(("3-2", e))
    for v, _outer in P.find_boundary_3_1_vertices(B):
        cands.append(("b3-1", v))
    cands.sort(key=lambda c: (c[0], str(sorted(c[1]))
                              if hasattr(c[1], "__iter__") else str(c[1])))
    return cands


def _apply_collapse(B: TetBall, kind: str, arg) -> TetBall:
    if kind == "4-1":
        return P.pachner_4_1(B, arg)
    if kind == "3-2":
        return P.pachner_3_2(B, arg)
    if kind == "b3-1":
        return P.boundary_3_1(B, arg)
    raise ValueError(f"not a collapse: {kind!r}")


def reduce_ball(B: TetBall, *, max_steps: int = 500) -> tuple[TetBall, list[TetBall]]:
    """Greedy collapse reduction of ``B`` to a locally-minimal fixed point.

    Repeatedly applies the three collapsing moves — interior ``4->1`` and
    ``3->2`` (always ``Phi``-preserving), then boundary ``3->1`` — trying
    interior moves first, until none applies.  Returns
    ``(fixed_point, path)`` where ``path[0] == B`` and ``path[-1] == fixed_point``.

    SIZE-MONOTONE: every move strictly decreases the tetrahedron count
    (``4->1``: -3, ``3->2``: -1, ``b3->1``: -2), so the maximum tetrahedron
    count along the path is exactly ``|B|`` — the reduction never produces an
    intermediate larger than its input.  This is one exact ingredient in work
    32's candidate bound inside a selected component.
    """
    B = B.copy()
    path: list[TetBall] = [B.copy()]
    for _ in range(max_steps):
        moved = False
        for kind, arg in _collapse_candidates(B):
            try:
                B = _apply_collapse(B, kind, arg)
                path.append(B.copy())
                moved = True
                break
            except Exception:
                continue
        if not moved:
            break
    return B, path


def reduction_max_intermediate(B: TetBall, *, max_steps: int = 500) -> int:
    """``max_{B' in reduce_ball(B)[1]} |B'|`` -- the largest tetrahedron count
    along the reduction.  Equals ``|B|`` exactly (the reduction is
    size-monotone); provided as a checked invariant for instrumentation."""
    _fp, path = reduce_ball(B, max_steps=max_steps)
    return max(b.num_tets() for b in path)


def fixed_point(B: TetBall, *, max_steps: int = 500) -> TetBall:
    """The locally-minimal fixed point ``reduce_ball(B)[0]`` — the
    "collapse-core" of ``B`` (no 4->1, 3->2, or b3->1 move applies)."""
    fp, _path = reduce_ball(B, max_steps=max_steps)
    return fp


def fixed_point_key(B: TetBall, *, max_steps: int = 500,
                        key_fn: Callable[[TetBall], object] = canonical_key):
    """``key_fn(fixed_point(B))`` -- the complete collapse-core invariant.

    Two balls ``K, L`` with the same fixed-point key share a collapse-core and
    connect by the clean same-core linear bound ``max(|K|, |L|)`` (work-32 §D):
    each reduces to the common core, and the core-connection piece vanishes.

    ``key_fn`` defaults to :func:`canonical_key`; pass
    :func:`canonical_key_fast` once same-label vertex classes grow past ~6
    (work-33).  When measuring a graph built with the fast key, pass the same
    ``key_fn`` so the fixed-point keys land in ``g.nodes``."""
    return key_fn(fixed_point(B, max_steps=max_steps))


def share_core(K: TetBall, L: TetBall) -> bool:
    """``True`` iff ``K`` and ``L`` reduce to the same locally-minimal fixed
    point (up to label-preserving isomorphism).  Same-core balls connect by the
    bound ``max(|K|, |L|)`` (the interior / bounded-detour-Pachner case)."""
    return fixed_point_key(K) == fixed_point_key(L)


def core_connection_bound(g: BallGraph, *,
                          key_fn: Callable[[TetBall], object] = canonical_key
                          ) -> dict:
    """The fixed-point connection constant ``C`` for graph ``g``.

    Computes, over ALL pairs of distinct fixed points reachable in ``g``
    (across every ``Phi``-fiber), the maximum (shortest-path) intermediate
    tetrahedron count.  This is the measured middle constant in the candidate
    bound ``max(|K|, |L|, C)`` (work-32 §C).  Within the reachable budget-6/8
    component (47 fixed points) ``C == 5``; with the nauty key the reachable
    budget-7/10 graph (219 fixed points, ``Phi <= 10``) gives ``C == 6``
    (work-33 §E).

    ``key_fn`` must match the key used to build ``g`` (default
    :func:`canonical_key`; pass :func:`canonical_key_fast` for graphs built
    with the nauty key).  Returns a dict
    ``{C, n_fixed_points, fixed_point_sizes, n_pairs, max_phi}``."""
    fps = {fixed_point_key(B, key_fn=key_fn) for B in g.nodes.values()}
    fps = [k for k in fps if k in g.nodes]
    # one BFS per fixed point (not one per pair): for each source we compute,
    # for every other fixed point, the max-intermediate along the (parent-
    # pointer) shortest path — exactly :func:`find_path`'s semantics, batched.
    # This is O(#fps * (V+E)) instead of O(#fps^2 * (V+E)); essential once the
    # fixed-point count grows past ~50 (work-33 §E: 219 fps at budget 7/10).
    tset = set(fps)
    cmax = 0
    npairs = 0
    for src in fps:
        prev: dict = {src: None}
        dq = deque([src])
        while dq:
            u = dq.popleft()
            for v, _kind, _d in g.adj[u]:
                if v not in prev:
                    prev[v] = u
                    dq.append(v)
        for t in fps:
            if t == src or t not in prev:
                continue
            # reconstruct the shortest path src -> t (max-intermediate is
            # order-independent, so no reverse needed)
            mi = g.nodes[t].num_tets()
            cur = t
            while prev[cur] is not None:
                cur = prev[cur]
                mi = max(mi, g.nodes[cur].num_tets())
            npairs += 1
            cmax = max(cmax, mi)
    npairs //= 2                       # each unordered pair counted twice
    sizes = {}
    max_phi = 0
    for k in fps:
        nt = g.nodes[k].num_tets()
        sizes[nt] = sizes.get(nt, 0) + 1
        # max over the L1-norm of Phi (sum of |coefficients|) — an
        # alphabet-independent "size" of Phi.  For the constant alphabet
        # {0,1} Phi is a non-negative integer and its L1-norm EQUALS that
        # integer, so this is backward-compatible with work-32/work-33
        # (e.g. Phi=10 -> L1=10).  For a symbol alphabet Phi is a polynomial
        # (e.g. 2*a**2*b + 2*a*b**2 -> L1=4) and int() would raise.
        max_phi = max(max_phi, _phi_l1(P.phi_tet(g.nodes[k])))
    return {"C": cmax, "n_fixed_points": len(fps),
            "fixed_point_sizes": dict(sorted(sizes.items())),
            "n_pairs": npairs, "max_phi": max_phi}


def constructive_max_intermediate(g: BallGraph, K: TetBall, L: TetBall, *,
                                  key_fn: Callable[[TetBall], object] = canonical_key
                                  ) -> int | None:
    """Max intermediate of the constructive path ``K -> fp(K) -> fp(L) -> L``.

    The path is assembled from three bounded pieces (work-32 §E):

      * ``K -> fp(K)``      the reduction,  max intermediate ``<= |K|``
      * ``fp(K) -> fp(L)``  the core connection in ``g``, max intermediate ``<= C``
      * ``fp(L) -> L``      the reverse reduction, max intermediate ``<= |L|``

    Returns ``max(redmax(K), redmax(L), core_connection_max)``, or ``None`` if
    the two fixed points are not connectable in ``g``.  This is the
    candidate path bound inside ``g``.  In the reachable budget-6/8 component
    it is ``<= max(|K|, |L|) + C`` with ``C = 5`` on all 14 782 stored
    Phi-equal pairs (0 violations).  This is not a universal strong-§25.2
    upper bound.

    ``key_fn`` must match the key used to build ``g`` (default
    :func:`canonical_key`; pass :func:`canonical_key_fast` for graphs built
    with the nauty key, including symbol-alphabet graphs — work-34).
    """
    fpK, pK = reduce_ball(K)
    fpL, pL = reduce_ball(L)
    redmax = max(max(b.num_tets() for b in pK), max(b.num_tets() for b in pL))
    kK = key_fn(fpK)
    kL = key_fn(fpL)
    if kK == kL:
        return redmax                       # same core: connection vanishes
    if kK not in g.nodes or kL not in g.nodes:
        return None
    conn = find_path(g, kK, kL)
    if conn is None:
        return None
    return max(redmax, max_intermediate_size(g, conn))
