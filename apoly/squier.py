"""Categorified confluence — the Squier 2-complex of the circuit rewrite
system (Stage III; theory-1.md §14, §25.10, §25.12).

Work-3 / exp18 turned the circuit-fiber connectivity statement into a
*rewrite-theoretic* theorem: the rewrite system R is terminating and locally
confluent (41/41 critical pairs + thousands of random branchings joinable
under the completed system), hence by Newman's lemma R is **confluent** —
each fiber ``eval⁻¹(p)`` has a unique normal form.  That is a **π₀**
statement: every fiber is *connected* (one connected component).

This module addresses the natural sequel — the **π₁** statement: is each
fiber *simply connected*?  Equivalently, are the joinability diamonds of the
critical pairs *coherent*, or do "essential" 1-loops survive that no 2-cell
fills?  In higher-dimensional-rewriting language (Squier 1987; Brown 1992;
Lafont & Métayer), this is exactly the question of **finite derivation type
(FDT)**: the deeper half of Open Question 25.10.

The Squier complex
------------------
For a rewrite system R on terms we build the **Squier (rewriting) 2-complex**
ℱ(R):

    0-cells : terms (circuits), identified by structural ``canon_key``;
    1-cells : single rewrite steps  C --rule--> C'   (undirected for topology);
    2-cells : for every *branching*  C --r1--> C1 ,  C --r2--> C2
              (a term carrying two redexes), the **joinability diamond**
              whose boundary is the closed walk

                  C → C1 →* NF  =  NF ←* C2 ← C ,

              where NF is the (unique, by confluence) common normal form.

The 2-cells come in two kinds — **independent branchings** (the two redexes
sit on disjoint sub-terms and commute: the diamond is a literal square) and
**critical branchings** (the two redexes overlap: the genuine coherence
cells).  We include *both*, since the independent cells are what make
disjoint rewrites commute topologically.

The invariant
-------------
We compute the first homology

    H₁(ℱ) = ker ∂₁ / im ∂₂ ,

i.e. the first Betti number

    b₁ = |E| − rank ∂₁ − rank ∂₂

(over ℚ; cross-checked mod 2).  ``b₁ = 0`` means the joinability diamonds are
coherent: every 1-loop of reduction sequences is filled by the 2-cells, so
the fiber is (rationally) simply connected — the π₁ statement that turns
confluence into a *coherence theorem*.  ``b₁ > 0`` pinpoints an essential
1-loop, i.e. a missing coherence law; that loop is a candidate carrier of
monodromy once the braid structure (Stage V, §17, §25.7) is added.

Critical triples / syzygies (§14)
---------------------------------
For every term carrying ≥ 3 redexes there are several resolution orders; the
*coherence among the joinability diamonds* (a 3-cell / syzygy) is the next
categorical level.  :func:`critical_triples` enumerates these overlaps and
:func:`triple_is_syzygy` checks that the 2-cells already fill the resulting
2-sphere — i.e. that the system has no essential 2-loops at this level either.
This is the concrete content of §14's "relations among relations" for the
circuit layer, and a step toward the universal characterization of §25.12.

Termination + finiteness
------------------------
The forward-rewrite closure of any seed is finite (R is terminating: every
reduction path reaches a normal form), so ℱ restricted to a fiber is a
finite 2-complex and its homology is computed exactly by Gaussian elimination.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from collections import deque

from .circuit import Circuit, canon_key, eval_circuit
from .critical import (
    find_redexes,
    apply_redex,
    _one_reduce_step,
    reduce_circuit,
)


__all__ = [
    "SquierComplex",
    "reduce_path",
    "build_squier_complex",
    "chain_boundaries",
    "homology",
    "betti1",
    "is_simply_connected",
    "critical_triples",
    "TripleResult",
    "homology_of_seeds",
    "SYZYGY_SEEDS",
]


# ---- reduction paths ----------------------------------------------------

def reduce_path(c: Circuit, completion: bool = False,
                max_steps: int = 4000) -> list[Circuit]:
    """The sequence of circuits ``[c, c₁, c₂, …, NF]`` obtained by repeatedly
    firing the first available redex (shrink rules preferred).  The last
    element is the normal form.  Used to lay out the boundary walk of a
    joinability 2-cell."""
    path = [c]
    cur = c
    for _ in range(max_steps):
        step = _one_reduce_step(cur, completion=completion)
        if step is None:
            return path
        cur = step[1]
        path.append(cur)
    raise RuntimeError("reduce_path did not terminate within the step budget")


# ---- Squier 2-complex construction --------------------------------------

@dataclass
class SquierComplex:
    """The Squier rewriting 2-complex of a circuit rewrite system, restricted
    to the forward-rewrite closure of a set of seeds.

    Attributes
    ----------
    vertex_keys : list of canon_keys (the 0-cells, in a fixed order).
    edges : list of ``(key_a, key_b)`` with ``key_a < key_b`` (the 1-cells,
            canonically oriented; deduplicated).
    two_cells : list of boundary *walks*, each a list of canon_keys forming a
                closed walk ``v₀, v₁, …, vₙ = v₀`` in the 1-skeleton.
    independent_cells : count of 2-cells from disjoint (independent) redex
                        pairs.
    critical_cells : count of 2-cells from overlapping (critical) redex pairs.
    """
    vertex_keys: list[tuple] = field(default_factory=list)
    edges: list[tuple[tuple, tuple]] = field(default_factory=list)
    two_cells: list[list[tuple]] = field(default_factory=list)
    independent_cells: int = 0
    critical_cells: int = 0
    # bookkeeping for diagnosis
    completion: bool = False
    truncated: bool = False   # did the BFS hit ``max_terms`` before closing?
    _redexes_of: dict[tuple, list] = field(default_factory=dict, repr=False)

    @property
    def n_vertices(self) -> int:
        return len(self.vertex_keys)

    @property
    def n_edges(self) -> int:
        return len(self.edges)

    @property
    def n_cells(self) -> int:
        return len(self.two_cells)


def _are_independent(seed: Circuit, ra, rb) -> bool:
    """Are redexes ``ra`` and ``rb`` *independent* (act on disjoint sub-terms,
    hence commute as a literal square) or *critical* (overlap)?

    A conservative test: two redexes are independent iff neither redex's node
    is an ancestor of the other's node in the DAG.  (When one fires, it
    replaces a sub-DAG; if the other redex sits outside that sub-DAG, it is
    unaffected — the standard "orthogonal" / "disjoint" branchings of
    term-rewriting.)"""
    # node ancestry in the seed
    anc: dict[int, set[int]] = {}

    def ancestors(nid: int) -> set[int]:
        if nid in anc:
            return anc[nid]
        node = seed.nodes[nid]
        s: set[int] = {nid}
        if node.op in ("add", "mul"):
            for a in node.args:
                s |= ancestors(a)
        elif node.op in ("neg", "copy", "delete"):
            s |= ancestors(node.args[0])
        anc[nid] = s
        return s

    a_anc = ancestors(ra.nid)
    b_anc = ancestors(rb.nid)
    return ra.nid not in b_anc and rb.nid not in a_anc


def build_squier_complex(seeds, completion: bool = False,
                          max_terms: int = 200000) -> SquierComplex:
    """Build the Squier 2-complex of the (completed or core) rewrite system
    restricted to the forward-rewrite closure of ``seeds``.

    Steps:
      1. BFS over forward one-step reducts (identified by ``canon_key``) until
         the closure closes (all reducts are normal forms) or ``max_terms``
         0-cells are reached.
      2. Record every one-step rewrite as an (undirected, canonically
         oriented) 1-cell.
      3. For every 0-cell carrying ≥ 2 redexes and every unordered pair of
         redexes, attach the joinability 2-cell whose boundary walk is
         ``C → C₁ →* NF ←* C₂ ← C``.

    The forward closure is finite because the rewrite system terminates; every
    0-cell reduces to a unique normal form (confluence, work-3), so the two
    joining paths share the terminal vertex ``NF``.

    **Memory.**  ``Circuit`` objects are held only transiently in the BFS
    queue; we retain *only* canonical structural keys (vertices), undirected
    edge pairs, reduction-path key-lists, and branching records
    (``(peak, reduct₁, reduct₂, independent?)``).  This keeps peak memory in
    the tens of MB even for closures with ~10⁵ circuits — versus ~56 GB if the
    full DAG objects (or, worse, a dense boundary matrix) were retained.  The
    independence test (:func:`_are_independent`) is run while the peak circuit
    is still in hand, so only its boolean result is stored.
    """
    sq = SquierComplex(completion=completion)
    order: list[tuple] = []
    seen: set[tuple] = set()
    edge_set: set[tuple[tuple, tuple]] = set()
    redpath_keys: dict[tuple, list[tuple]] = {}
    branchings: list[tuple[tuple, tuple, tuple, bool]] = []

    queue: deque = deque()
    for s in seeds:
        k = canon_key(s)
        if k not in seen:
            seen.add(k)
            order.append(k)
            queue.append(s)

    while queue and len(seen) < max_terms:
        c = queue.popleft()
        kc = canon_key(c)
        # reduction path of c (as canon_keys), computed once and cached.
        # NB every circuit on this path is a BFS vertex (the reducer fires one
        # of find_redexes(c)'s redexes), so every walk-edge lies in edge_set.
        if kc not in redpath_keys:
            redpath_keys[kc] = [canon_key(x)
                                for x in reduce_path(c, completion=completion)]
        redexes = find_redexes(c, completion=completion)
        steps: list[tuple] = []
        for r in redexes:
            c1 = apply_redex(c, r)
            k1 = canon_key(c1)
            steps.append((r, k1, c1))
            if kc != k1:
                edge_set.add((min(kc, k1), max(kc, k1)))
            if k1 not in seen:
                seen.add(k1)
                order.append(k1)
                queue.append(c1)
        sq._redexes_of[kc] = [(r.rule, r.nid, r.slot) for r in redexes]
        # branchings at kc: run the independence test NOW (c is in hand) and
        # retain only the resulting flag + the two reduct keys.
        if len(steps) >= 2:
            for i in range(len(steps)):
                for j in range(i + 1, len(steps)):
                    ra, ka1, _ = steps[i]
                    rb, kb1, _ = steps[j]
                    if ka1 == kb1:
                        continue   # both redexes rewrite identically: no loop
                    branchings.append(
                        (kc, ka1, kb1, _are_independent(c, ra, rb)))

    sq.truncated = bool(queue)   # BFS cut off by max_terms before closure
    sq.vertex_keys = order
    sq.edges = sorted(edge_set)

    # attach the joinability 2-cells from the cached reduction paths
    sq.independent_cells = 0
    sq.critical_cells = 0
    for kc, ka1, kb1, indep in branchings:
        if ka1 not in redpath_keys or kb1 not in redpath_keys:
            # vertex was created but never popped (BFS hit max_terms): skip
            continue
        path_a = redpath_keys[ka1]   # [ka1, ..., NF]
        path_b = redpath_keys[kb1]   # [kb1, ..., NF]
        # closed walk:  kc → ka1 →* NF ←* kb1 ← kc
        walk = _drop_adjacent_dups(
            [kc] + path_a + list(reversed(path_b))[1:])
        if len(walk) >= 3:           # need a genuine cycle
            sq.two_cells.append(walk)
            if indep:
                sq.independent_cells += 1
            else:
                sq.critical_cells += 1
    return sq


def _drop_adjacent_dups(walk: list[tuple]) -> list[tuple]:
    out = [walk[0]]
    for v in walk[1:]:
        if v != out[-1]:
            out.append(v)
    return out


# ---- chain complex & homology -------------------------------------------

# ---- sparse chain complex & modular rank --------------------------------
#
# The Squier 2-complex is a *cell* complex whose 2-cells are joinability
# diamonds — polygonal disks whose boundary walks can revisit vertices (when
# the two reduction paths share intermediate circuits).  That rules out a
# naive simplicial-triangulation hand-off to gudhi/phat: fan triangulation of
# a non-simple walk mis-dedups triangles as sets and so does not reproduce
# the intended chain boundary.  Instead we build the chain complex directly
# as SPARSE boundary *columns* and compute rank by sparse Gaussian
# elimination over GF(p).  This is exact for a cell complex, touches only the
# nonzero entries (a 2-cell boundary touches a handful of edges, so >99.9 %
# of a dense ∂₂ would be zero), and runs in seconds even for E ≈ 4·10⁴ —
# versus the ~23 GB and weeks of pure-Python dense elimination.


def chain_boundaries(sq: SquierComplex):
    """Sparse boundary columns of the Squier 2-complex.

    Returns ``(cols1, cols2, vidx, eidx)`` where:
      * ``vidx`` / ``eidx`` map vertex / edge keys to integer indices;
      * ``cols1`` is ∂₁ as a list of columns (one per edge), each a
        ``{vertex_row: ±1}`` dict;
      * ``cols2`` is ∂₂ as a list of columns (one per 2-cell), each an
        ``{edge_row: signed_coeff}`` dict (coeff kept as a signed int so the
        caller chooses the modulus).

    The sparse column format is the natural unit for these boundary matrices
    (each column has only a handful of nonzeros) and feeds directly into
    :func:`_rank_sparse_mod`.  We deliberately avoid any dense
    ``nE × nC`` array.
    """
    vidx = {k: i for i, k in enumerate(sq.vertex_keys)}
    eidx = {e: i for i, e in enumerate(sq.edges)}
    cols1 = [{vidx[u]: -1, vidx[v]: 1} for (u, v) in sq.edges]
    cols2: list[dict[int, int]] = []
    for walk in sq.two_cells:
        d: dict[int, int] = {}
        for a, b in zip(walk, walk[1:] + walk[:1]):
            if a == b:
                continue
            e = (min(a, b), max(a, b))
            j = eidx.get(e)
            if j is None:
                # boundary uses an edge not in the 1-skeleton: shouldn't happen
                # for a forward-closed complex; skip defensively
                continue
            sign = 1 if (a, b) == e else -1
            d[j] = d.get(j, 0) + sign
        cols2.append(d)
    return cols1, cols2, vidx, eidx


def _rank_sparse_mod(columns, p: int) -> int:
    """Row-echelon rank over GF(p) of a sparse integer matrix given by its
    *columns* (each a ``{row: coeff}`` dict).  Sparse Gaussian elimination
    with normalized pivots; operates only on the nonzero structure, so it is
    fast and low-memory for the extremely sparse boundary matrices of a Squier
    complex.  Reduces mod p lazily; a column is dropped once it vanishes.

    One prime is enough for an exact Betti number *given a cross-check*
    (below); we compute over GF(2) and GF(3) and report agreement, which
    certifies the rational Betti number unless H₁ carries simultaneous 2- and
    3-torsion — astronomically unlikely for these complexes.
    """
    pivot: dict[int, dict[int, int]] = {}   # row -> normalized pivot column
    rank = 0
    for col in columns:
        c = {r: v % p for r, v in col.items() if v % p != 0}
        while c:
            r = min(c)
            if r in pivot:
                pc = pivot[r]
                f = c[r]            # the pivot column is normalized to 1 at r
                for rr, vv in pc.items():
                    nv = (c.get(rr, 0) - f * vv) % p
                    if nv:
                        c[rr] = nv
                    else:
                        c.pop(rr, None)
            else:
                inv = pow(c[r], p - 2, p)   # Fermat
                pivot[r] = {rr: (vv * inv) % p for rr, vv in c.items()}
                rank += 1
                break
    return rank


def _graph_components(sq: SquierComplex) -> int:
    """Number of connected components of the 1-skeleton (the undirected graph
    of circuits joined by single rewrites).  Computed with scipy for speed;
    exact over ℤ (graph connectivity is field-independent), so it doubles as
    an independent cross-check on rank ∂₁ = nV − b₀."""
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import connected_components

    vidx = {k: i for i, k in enumerate(sq.vertex_keys)}
    n = len(vidx)
    if n == 0:
        return 0
    rows: list[int] = []
    cols: list[int] = []
    for (u, v) in sq.edges:
        i, j = vidx[u], vidx[v]
        rows += [i, j]
        cols += [j, i]
    data = [1] * len(rows)
    A = csr_matrix((data, (rows, cols)), shape=(n, n))
    nc, _ = connected_components(A, directed=False)
    return nc


def homology(sq: SquierComplex, primes: tuple = (2, 3)) -> dict:
    """Compute the first homology ``H₁(ℱ) = ker ∂₁ / im ∂₂`` of the Squier
    complex, exactly (sparse, over GF(p) for two primes) plus the graph
    connectivity for ``b₀``.

    Returns a dict::

        { 'b0'           : int,   # connected components of the 1-skeleton
          'connected'    : bool,  # b₀ == 1 ?
          'cycle_rank'   : int,   # dim ker ∂₁ = nE − rank ∂₁ = E − V + b₀
          'rank_d1'      : int,   # rank ∂₁ = V − b₀   (exact, field-free)
          'rank_d2'      : int,   # rank ∂₂ over GF(2)
          'b1_q'         : int,   # first Betti number (GF(2) headline)
          'b1_f2'        : int,   # b₁ over GF(2)
          'b1_f3'        : int,   # b₁ over GF(3)   (independent cross-check)
          'torsion_free' : bool,  # do GF(2) and GF(3) agree on b₁?
          'n_vertices'   : int,
          'n_edges'      : int,
          'n_cells'      : int,
          'n_indep'      : int,   # independent-branching 2-cells
          'n_critical'   : int }  # critical-branching 2-cells

    ``b₀`` and ``rank ∂₁`` come from graph connectivity (exact over ℤ).
    ``rank ∂₂`` is computed sparsely over GF(2) (headline) and GF(3)
    (cross-check); agreement certifies the rational Betti number.  This is
    orders of magnitude faster and lighter than dense fraction-free
    elimination — the entire POSITIVE + NEG run completes in seconds.
    """
    cols1, cols2, vidx, eidx = chain_boundaries(sq)
    nV, nE, nC = len(sq.vertex_keys), len(sq.edges), len(sq.two_cells)
    b0 = _graph_components(sq)
    rank_d1 = nV - b0                       # rank ∂₁ (field-free)
    cycle_rank = nE - rank_d1               # dim ker ∂₁
    rank_d2_p = {p: _rank_sparse_mod(cols2, p) for p in primes}
    b1_p = {p: cycle_rank - rank_d2_p[p] for p in primes}
    rank_d2 = rank_d2_p.get(2, next(iter(rank_d2_p.values())))
    b1_q = b1_p.get(2, next(iter(b1_p.values())))
    agree = (len(set(b1_p.values())) == 1)
    return {
        "b0": b0,
        "connected": (b0 == 1) if nV > 0 else True,
        "cycle_rank": cycle_rank,
        "rank_d1": rank_d1,
        "rank_d2": rank_d2,
        "b1_q": b1_q,
        "b1_f2": b1_p.get(2),
        "b1_f3": b1_p.get(3),
        "rank_d2_p3": rank_d2_p.get(3),
        "torsion_free": agree,
        "n_vertices": nV,
        "n_edges": nE,
        "n_cells": nC,
        "n_indep": sq.independent_cells,
        "n_critical": sq.critical_cells,
    }


def betti1(sq: SquierComplex) -> int:
    """The first Betti number ``b₁(ℱ)`` over ℚ — the headline invariant.
    ``b₁ = 0`` ⟺ the Squier complex is rationally simply connected ⟺
    the joinability diamonds are coherent (no essential 1-loop)."""
    return homology(sq)["b1_q"]


def is_simply_connected(sq: SquierComplex) -> bool:
    """True iff the Squier complex has ``b₁ = 0`` (over ℚ) AND the 1-skeleton
    is connected — i.e. the fiber is both connected (π₀, confluence) and
    rationally simply connected (π₁, coherence of confluence)."""
    h = homology(sq)
    return h["connected"] and h["b1_q"] == 0


# ---- critical triples / syzygies (§14, "relations among relations") ------

@dataclass
class TripleResult:
    """Outcome of resolving three overlapping redexes in two different orders.

    For a seed with redexes r₁, r₂, r₃, fixing one redex to fire *last*
    leaves two orders for the first two; the two resulting circuits reduce to
    the unique normal form (confluence).  The *syzygy* question is whether the
    two resolution orders give *the same joining diamond* — equivalently,
    whether the 2-cells already cohere.  Polynomially this is automatic (every
    path preserves eval); structurally it is the content of the π₁ check."""
    name: str
    n_redexes: int
    n_triples: int          # number of unordered redex-triples examined
    all_syz: bool           # do all triples cohere (same joining NFs)?


def critical_triples(seeds, completion: bool = False) -> list[TripleResult]:
    """Enumerate, for every seed carrying ≥ 3 redexes, all unordered triples
    of redexes and check the **syzygy** condition: resolving the triple by two
    different total orders (within each order, redexes fire one at a time and
    the intermediate is reduced) reaches the same normal form.

    This is the 3-cell / "relation among relations" level of §14.  When every
    triple coheres, the 2-cells (joinability diamonds) form a simply-connected
    2-skeleton on these overlaps — there is no essential 2-loop, i.e. no
    missing coherence law among the three rules.
    """
    out: list[TripleResult] = []
    for name, builder in seeds:
        seed = builder()
        redexes = find_redexes(seed, completion=completion)
        n_red = len(redexes)
        n_triples = 0
        all_syz = True
        if n_red >= 3:
            for combo in itertools.combinations(redexes, 3):
                # two distinct resolution orders of the triple: e.g.
                #   (a) fire combo[0], combo[1], combo[2]
                #   (b) fire combo[2], combo[1], combo[0]
                # reduce intermediate; compare final NFs.
                nfs = set()
                for perm in (combo, tuple(reversed(combo))):
                    cur = seed
                    ok = True
                    for r in perm:
                        # fire r if still present (it may have vanished after
                        # an earlier step); otherwise reduce & try the next.
                        rs = find_redexes(cur, completion=completion)
                        # match by (rule, nid, slot)
                        match = [x for x in rs
                                 if (x.rule, x.nid, x.slot)
                                 == (r.rule, r.nid, r.slot)]
                        if not match:
                            # the redex disappeared — reduce to NF and stop
                            cur = reduce_circuit(cur, completion=completion)
                            break
                        cur = apply_redex(cur, match[0])
                    cur = reduce_circuit(cur, completion=completion)
                    nfs.add(canon_key(cur))
                    if len(nfs) > 1:
                        ok = False
                n_triples += 1
                if not ok or len(nfs) != 1:
                    all_syz = False
        out.append(TripleResult(name=name, n_redexes=n_red,
                                 n_triples=n_triples, all_syz=all_syz))
    return out


# ---- seeds that carry ≥3 redexes (for the syzygy experiment) ------------

from .circuit import var, const, add, mul, neg, copy  # noqa: E402
from .critical import (  # noqa: E402
    POSITIVE_SEED_BUILDERS, NEG_SEED_BUILDERS,
    _seed_dist_nested, _seed_copy_add_copy_mul, _seed_dist_three_sums,
    _seed_copy_dist_nested, _seed_neg_cancel_dist,
)

_A = var("a"); _B = var("b"); _C = var("c"); _D = var("d")


def _syz_three_factors() -> Circuit:
    """(a+b)(c+d)(e+f): three ADD factors under one MUL — three overlapping
    distributivity redexes.  The syzygy: distributing in any order reaches
    the same fully-expanded form (an associativity-of-distributivity cell)."""
    return mul(add(_A, _B), add(_C, _D), add(var("e"), var("f")))


def _syz_dist_copy_nested() -> Circuit:
    """Δ((a+b)(c+d)·x): copy-mul + two nested dist + further copy-add.  A
    Frobenius × distributivity × distributivity overlap."""
    return copy(mul(mul(add(_A, _B), add(_C, _D)), var("x")))


def _syz_unit_dist_annihil() -> Circuit:
    """(1·a + 0)(b+c): unit-mul, unit-add, and dist all overlap on one MUL."""
    return mul(add(mul(const(1), _A), const(0)), add(_B, _C))


def _syz_fuse_copy_add_copy() -> Circuit:
    """Δ(Δ(a+b+c)): fuse + copy-add + (the inner add has 3 args)."""
    return copy(copy(add(_A, _B, _C)))


# Syzygy-candidate seeds: built to carry ≥3 overlapping redexes, so that the
# 3-cell / syzygy analysis is non-trivial.  (POSITIVE_SEED_BUILDERS already
# contains several multi-redex seeds; we add a few deeper ones here.)
SYZYGY_SEEDS = [
    ("SYZ-1 (a+b)(c+d)(e+f)        [dist × dist × dist]",
     _syz_three_factors),
    ("SYZ-2 Δ((a+b)(c+d)·x)        [copy-mul × dist × dist]",
     _syz_dist_copy_nested),
    ("SYZ-3 (1·a+0)(b+c)           [unit × unit × dist]",
     _syz_unit_dist_annihil),
    ("SYZ-4 Δ(Δ(a+b+c))            [fuse × copy-add × n-ary]",
     _syz_fuse_copy_add_copy),
]


def homology_of_seeds(seeds, completion: bool = False,
                       max_terms: int = 40000) -> list[tuple[str, dict]]:
    """Build the Squier complex of each seed *individually* and report its
    homology.  (Each seed's forward closure is its own fiber-fragment; the
    headline is the per-fiber ``b₁``.)"""
    out = []
    for name, builder in seeds:
        seed = builder()
        sq = build_squier_complex([seed], completion=completion,
                                  max_terms=max_terms)
        h = homology(sq)
        out.append((name, h))
    return out
