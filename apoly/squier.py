"""Finite rewrite-closure chain experiments (historical ``Squier`` API).

.. warning:: Audit-2 correction (stage 39)

   This module does **not** construct the genuine polygraphic/Squier complex
   of the circuit presentation.  It is retained, with its executable API, as
   a finite exploratory chain model for the work-4--work-6 experiments.

   In particular, ``edges`` are deduplicated *undirected endpoint pairs*.
   They forget the rule label and redex occurrence, collapse parallel rewrite
   steps, and discard rewrite loops.  ``two_cells`` are vertex walks chosen by
   a deterministic reduction strategy, not pairs of typed rewrite paths.
   Branchings with the same one-step reduct are skipped.  The higher
   ``cell_tower`` is the simplex on subsets of distinct reduct endpoints; it
   is an ambient redex-subset construction, not an Anick or polygraphic
   resolution.

   The matrix routines compute homology over the requested finite fields.
   Vanishing ``H1`` does not imply a trivial fundamental group, simple
   connectivity, or finite derivation type.  Likewise, vanishing sampled
   Betti numbers does not prove topological contractibility.  The legacy keys
   ``b1_q``, ``is_simply_connected``, and ``is_contractible`` are preserved
   for compatibility, but their names must be read as finite-field diagnostic
   flags only.

   Finally, distinct 2-cells with the same cellular boundary must not in
   general be identified: their difference can be a genuine 2-cycle, to be
   killed only by an explicit 3-cell.  ``minimal_presentation`` performs that
   historical quotient and is not a homotopy-preserving simplification.

What remains valid is narrower: the code deterministically explores selected
forward closures, records endpoint-level incidence data, verifies chain
identities for the constructed matrices, and reports finite-field ranks.  No
global termination, exhaustive critical-pair theorem, equality with a full
evaluation fiber, FDT theorem, or contractibility theorem follows from those
computations.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from collections import deque

from .circuit import Circuit, canon_key, canonicalize, eval_circuit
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
    # work-5: legacy higher-chain diagnostics
    "three_cell_boundaries",
    "check_chain_complex",
    "homology3",
    "betti2",
    "is_contractible",
    "cell_tower",
    "verify_chain_complex",
    "minimal_presentation",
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
    element is the normal form.  Used to lay out the legacy endpoint-level
    closed-list column associated with a branching.

    Each intermediate circuit is :func:`canonicalize`-d so the walk is
    deterministic modulo structural isomorphism (work-6 fix for the
    work-5 §2.3 arg-order bug): without this, ``dist@mul[slot=0]`` could
    pick a different ADD at each step in two ``canon_key``-equal circuits,
    and the walk's edges would fail to land in the BFS-recorded 1-skeleton."""
    c = canonicalize(c)
    path = [c]
    cur = c
    for _ in range(max_steps):
        step = _one_reduce_step(cur, completion=completion)
        if step is None:
            return path
        cur = canonicalize(step[1])
        path.append(cur)
    raise RuntimeError("reduce_path did not terminate within the step budget")


# ---- legacy endpoint-level construction ---------------------------------

@dataclass
class SquierComplex:
    """Historical endpoint-level chain model on a finite forward closure.

    This is not a faithful polygraph: a genuine 1-cell would retain its rule
    and redex occurrence, including parallel steps and loops.  Here those
    steps are collapsed to undirected endpoint pairs.  A genuine 2-cell would
    retain two parallel rewrite paths; here it is stored only as a vertex
    walk.  The class name is preserved for API compatibility.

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

    Higher-cell bookkeeping (work-5's ambient redex-subset experiment):
    branch_cells : ``{(peak_key, frozenset({reduct_key_a, reduct_key_b})):
                     2-column index}`` — lets an ambient triple-subset column
                     look up its three pairwise endpoint columns.
    reduct_map : ``{peak_key: [((rule, nid, slot), reduct_key), …]}`` — the
                 one-step reduct of every redex at each 0-cell, for enumerating
                 triples / 3-cells across the whole forward closure.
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
    # work-5: bookkeeping for ambient triple-subset columns
    branch_cells: dict = field(default_factory=dict, repr=False)
    reduct_map: dict = field(default_factory=dict, repr=False)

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
    """Build the legacy endpoint-level complex on a forward rewrite closure.

    Steps:
      1. BFS over forward one-step reducts (identified by ``canon_key``) until
         the closure closes (all reducts are normal forms) or ``max_terms``
         0-cells are reached.
      2. Record every one-step rewrite as an (undirected, canonically
         oriented) 1-cell.
      3. For every 0-cell carrying ≥ 2 redexes and every unordered pair of
         redexes, record an endpoint-level cyclic list intended to have the
         shape ``C → C₁ →* NF ←* C₂ ← C``.

    The routine *attempts* to close the finite search below ``max_terms`` and
    records ``truncated=True`` if it does not.  Its joining paths use the
    deterministic :func:`reduce_path` strategy and therefore presuppose that
    the explored branches terminate at the same endpoint; it does not check
    that equality.  If terminal keys differ, the cyclic list contains a
    non-rewrite adjacency and :func:`chain_boundaries` preserves the legacy
    behavior of omitting an adjacency absent from ``sq.edges``.  The function
    does not prove termination, confluence, or exhaustiveness of critical
    pairs.

    Edges with equal endpoints or parallel occurrence labels are lost, and a
    same-target branching is skipped.  Consequently this object must not be
    used as a presentation of the fundamental group of the genuine rewrite
    fiber.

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
        s = canonicalize(s)
        k = canon_key(s)
        if k not in seen:
            seen.add(k)
            order.append(k)
            queue.append(s)

    while queue and len(seen) < max_terms:
        c = queue.popleft()
        kc = canon_key(c)
        # reduction path of c (as canon_keys), computed once and cached.
        if kc not in redpath_keys:
            redpath_keys[kc] = [canon_key(x)
                                for x in reduce_path(c, completion=completion)]
        redexes = find_redexes(c, completion=completion)
        steps: list[tuple] = []
        for r in redexes:
            c1 = canonicalize(apply_redex(c, r))
            k1 = canon_key(c1)
            steps.append((r, k1, c1))
            if kc != k1:
                edge_set.add((min(kc, k1), max(kc, k1)))
            if k1 not in seen:
                seen.add(k1)
                order.append(k1)
                queue.append(c1)
        sq._redexes_of[kc] = [(r.rule, r.nid, r.slot) for r in redexes]
        # Work-5: record each redex's one-step reduct key so endpoint subsets
        # can be enumerated later.
        sq.reduct_map[kc] = [((r.rule, r.nid, r.slot), k1) for (r, k1, _) in steps]
        # branchings at kc: run the independence test NOW (c is in hand) and
        # retain only the resulting flag + the two reduct keys.
        if len(steps) >= 2:
            for i in range(len(steps)):
                for j in range(i + 1, len(steps)):
                    ra, ka1, _ = steps[i]
                    rb, kb1, _ = steps[j]
                    if ka1 == kb1:
                        # Legacy endpoint collapse omits this occurrence-level
                        # branching; it need not be polygraphically trivial.
                        continue
                    branchings.append(
                        (kc, ka1, kb1, _are_independent(c, ra, rb)))

    sq.truncated = bool(queue)   # BFS cut off by max_terms before closure
    sq.vertex_keys = order
    sq.edges = sorted(edge_set)

    # Record endpoint-level closed lists from the cached reduction paths.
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
        if len(walk) >= 3:           # retain a nontrivial closed-list column
            sq.two_cells.append(walk)
            # Work-5: index this column by (peak, {two reduct keys}) so an
            # ambient triple-subset column can recover its three pair faces.
            sq.branch_cells[(kc, frozenset((ka1, kb1)))] = len(sq.two_cells) - 1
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
# The legacy endpoint model has chosen closed-list boundary walks that can
# revisit vertices (when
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
    """Sparse boundary columns of the endpoint-collapsed chain model.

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
    ``nE × nC`` array.  For compatibility, an adjacency in a stored list
    that has no endpoint edge in ``sq.edges`` is omitted; thus on an
    unjoinable/truncated input ``cols2`` need not be the literal boundary of
    a typed rewrite-path pair.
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
                # Legacy behavior: omit non-recorded endpoint adjacency.
                continue
            sign = 1 if (a, b) == e else -1
            d[j] = d.get(j, 0) + sign
        cols2.append(d)
    return cols1, cols2, vidx, eidx


def _rank_sparse_mod(columns, p: int) -> int:
    """Row-echelon rank over GF(p) of a sparse integer matrix given by its
    *columns* (each a ``{row: coeff}`` dict).  Sparse Gaussian elimination
    with normalized pivots; operates only on the nonzero structure, so it is
    fast and low-memory for the extremely sparse boundary matrices of this
    model.  Reduces mod p lazily; a column is dropped once it vanishes.

    Each returned rank is exact over its stated field.  Agreement over GF(2)
    and GF(3) is only a cross-check; it neither computes integral homology nor
    certifies absence of torsion at other primes.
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
    """Compute homology of the constructed chain model over finite fields.

    The field computations are exact, but the complex itself is the
    endpoint-collapsed model described in the module warning.  With the
    default primes, historical key ``b1_q`` is the GF(2) headline value; if
    2 is omitted it uses the first requested prime.  It is **never** a
    rational computation.

    Returns a dict::

        { 'b0'           : int,   # connected components of the 1-skeleton
          'connected'    : bool,  # b₀ == 1 ?
          'cycle_rank'   : int,   # dim ker ∂₁ = nE − rank ∂₁ = E − V + b₀
          'rank_d1'      : int,   # rank ∂₁ = V − b₀   (exact, field-free)
          'rank_d2'      : int,   # GF(2) by default; else first requested p
          'b1_q'         : int,   # same field convention; never Q
          'b1_f2'        : int,   # b₁ over GF(2)
          'b1_f3'        : int,   # b₁ over GF(3)   (independent cross-check)
          'torsion_free' : bool,  # legacy name: requested-field agreement
          'n_vertices'   : int,
          'n_edges'      : int,
          'n_cells'      : int,
          'n_indep'      : int,   # independent-branching 2-cells
          'n_critical'   : int }  # critical-branching 2-cells

    ``b₀`` and ``rank ∂₁`` come from graph connectivity (exact over ℤ).
    ``rank ∂₂`` is computed sparsely over GF(2) (headline) and GF(3)
    (cross-check); agreement does not certify rational or integral homology.
    This is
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
    # Work-5 legacy second-homology diagnostic for this displayed 2-term
    # endpoint model: H₂ = ker ∂₂ because no ∂₃ is included here.
    b2_p = {p: nC - rank_d2_p[p] for p in primes}
    b2_q = b2_p.get(2, next(iter(b2_p.values())))
    b2_agree = (len(set(b2_p.values())) == 1)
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
        # work-5: legacy GF(p) higher-homology diagnostics
        "b2_q": b2_q,
        "b2_f2": b2_p.get(2),
        "b2_f3": b2_p.get(3),
        "b2_torsion_free": b2_agree,
        "euler": nV - nE + nC,           # χ of the 2-complex
        "n_vertices": nV,
        "n_edges": nE,
        "n_cells": nC,
        "n_indep": sq.independent_cells,
        "n_critical": sq.critical_cells,
    }


def betti1(sq: SquierComplex) -> int:
    """Return the default GF(2) first-Betti diagnostic ``b1_q``.

    Vanishing is an abelian finite-field statement only; it does not imply
    simple connectivity, trivial ``π₁``, coherence, or FDT.
    """
    return homology(sq)["b1_q"]


def is_simply_connected(sq: SquierComplex) -> bool:
    """Legacy predicate: connected 1-skeleton and ``H₁(-; GF(2)) = 0``.

    Despite its preserved name, this does **not** test simple connectivity or
    a fundamental group.  It also does not establish confluence or FDT.
    """
    h = homology(sq)
    return h["connected"] and h["b1_q"] == 0


# ---- work-5: ambient redex-subset higher-chain experiment ----------------
#
# These higher columns are generated combinatorially from subsets of distinct
# one-step reduct *endpoints*.  They do not retain redex occurrences or typed
# faces, and hence are not certified polygraphic syzygies or an Anick
# resolution.  Their finite-field homology remains useful experimental data;
# its former π₂/contractibility interpretation is retracted.

def three_cell_boundaries(sq: SquierComplex) -> list[dict]:
    """Sparse ∂₃ columns of the ambient reduct-endpoint simplex model.

    These columns are indexed by triples of recorded distinct reduct
    endpoints whose three pairwise cells exist.  This is not an enumeration
    of genuine polygraphic 3-cells: occurrence labels and face witnesses have
    already been discarded.

    For a peak term C carrying recorded redexes r₁, r₂, r₃ with distinct
    one-step reduct endpoints k₁, k₂, k₃, the constructed column uses the
    three pairwise endpoint columns

        ∂₃[C; r₁,r₂,r₃] = ±(C;r₁,r₂) ± (C;r₁,r₃) ± (C;r₂,r₃),

    looked up via ``sq.branch_cells``.  Triples whose three pairwise columns
    do not all exist (e.g. two redexes share a reduct key) are skipped.  That
    is an implementation convention, not a theorem that the omitted
    occurrence-level branching is degenerate.

    Over GF(2) the signs are irrelevant; over GF(3) we use the oriented
    boundary of the 3-simplex ``[r₁,r₂,r₃]`` (face opposite rᵢ carries
    sign (−1)ⁱ), an arbitrary simplex-orientation convention for this
    endpoint model.  The closed-list column's orientation is taken as given.
    GF(2) is sign-free and GF(3) is another finite-field check; neither
    computes a rational or polygraphic invariant.
    """
    cols3: list[dict[int, int]] = []
    for kc, reducts in sq.reduct_map.items():
        n = len(reducts)
        if n < 3:
            continue
        for (r1, k1), (r2, k2), (r3, k3) in itertools.combinations(reducts, 3):
            # the three pairwise 2-cells at this peak
            c12 = sq.branch_cells.get((kc, frozenset((k1, k2))))
            c13 = sq.branch_cells.get((kc, frozenset((k1, k3))))
            c23 = sq.branch_cells.get((kc, frozenset((k2, k3))))
            if c12 is None or c13 is None or c23 is None:
                continue          # incomplete under endpoint-key convention
            # oriented boundary of [r1,r2,r3]: +face(23) -face(13) +face(12)
            d: dict[int, int] = {}
            for idx, sgn in ((c23, 1), (c13, -1), (c12, 1)):
                d[idx] = d.get(idx, 0) + sgn
            d = {j: v for j, v in d.items() if v != 0}
            if d:
                cols3.append(d)
    return cols3


def check_chain_complex(sq: SquierComplex, p: int = 2) -> dict:
    """Verify the chain-complex conditions ∂₁∘∂₂ = 0 and ∂₂∘∂₃ = 0 over
    GF(p), sparsely.  These are chain identities for the constructed
    endpoint/subset matrices, not π₁, FDT, π₂, or coherence theorems.
    Since this implementation stores only already-closed vertex walks, a
    passing ``d1d2_ok`` cannot diagnose confluence; it mostly confirms the
    incidence bookkeeping and telescoping identity.

    Returns ``{'d1d2_max': int, 'd2d3_max': int, 'd1d2_ok': bool,
    'd2d3_ok': bool, 'n_three_cells': int}``.
    """
    cols1, cols2, vidx, eidx = chain_boundaries(sq)
    cols3 = three_cell_boundaries(sq)
    # ∂₁∘∂₂: for each 2-cell, sum (mod p) of ∂₁ over its boundary edges.
    d1d2_max = 0
    for c2 in cols2:
        vert: dict[int, int] = {}
        for erow, coeff in c2.items():
            for vrow, sc in cols1[erow].items():
                vert[vrow] = (vert.get(vrow, 0) + coeff * sc) % p
        m = max((abs(v) for v in vert.values()), default=0)
        d1d2_max = max(d1d2_max, m)
    # ∂₂∘∂₃: for each 3-cell, sum (mod p) of ∂₂ over its boundary 2-cells.
    d2d3_max = 0
    for c3 in cols3:
        edge: dict[int, int] = {}
        for c2row, coeff in c3.items():
            for erow, sc in cols2[c2row].items():
                edge[erow] = (edge.get(erow, 0) + coeff * sc) % p
        m = max((abs(v) for v in edge.values()), default=0)
        d2d3_max = max(d2d3_max, m)
    return {
        "d1d2_max": d1d2_max,
        "d2d3_max": d2d3_max,
        "d1d2_ok": d1d2_max == 0,
        "d2d3_ok": d2d3_max == 0,
        "n_three_cells": len(cols3),
    }


def homology3(sq: SquierComplex, primes: tuple = (2, 3)) -> dict:
    """Finite-field homology of the legacy 3-dimensional chain model.

    With the 3-cells attached, ``H₂ = ker ∂₂ / im ∂₃`` and ``H₃ = ker ∂₃``
    (there are no 4-cells).  The returned ``contractible`` field is a legacy
    boolean meaning only that the sampled finite-field Betti numbers vanish
    and the displayed chain identities pass.  Acyclicity over sampled fields
    does not prove topological contractibility, and this construction is not
    an Anick/free resolution.

    Returns the homology-1 dict augmented with ``b2_q``, ``b3_q``, the ∂₃ rank,
    the chain-identity flags, and ``contractible`` (the preserved name for
    the finite-field vanishing predicate described above).
    """
    base = homology(sq, primes=primes)
    cols2 = chain_boundaries(sq)[1]
    cols3 = three_cell_boundaries(sq)
    nC2, nC3 = len(sq.two_cells), len(cols3)
    rank_d2 = base["rank_d2"]
    rank_d3_p = {p: _rank_sparse_mod(cols3, p) for p in primes}
    # H₂ = ker ∂₂ / im ∂₃   (requires ∂₂∂₃ = 0; checked below)
    b2_3_p = {p: (nC2 - rank_d2) - rank_d3_p[p] for p in primes}
    # H₃ = ker ∂₃   (no 4-cells)
    b3_p = {p: nC3 - rank_d3_p[p] for p in primes}
    chk = check_chain_complex(sq, p=2)
    b2_q = b2_3_p.get(2, next(iter(b2_3_p.values())))
    b3_q = b3_p.get(2, next(iter(b3_p.values())))
    contractible = (base["b0"] == 1 and base["b1_q"] == 0
                    and b2_q == 0 and b3_q == 0 and chk["d2d3_ok"])
    out = dict(base)
    out.update({
        "n_three_cells": nC3,
        "rank_d3": rank_d3_p.get(2, next(iter(rank_d3_p.values()))),
        "rank_d3_p3": rank_d3_p.get(3),
        # b₂ of the 2-skeleton (no 3-cells) — kept as b2_q from homology()
        # b₂ of the 3-skeleton (3-cells attached):
        "b2_3_q": b2_q,
        "b2_3_f2": b2_3_p.get(2),
        "b2_3_f3": b2_3_p.get(3),
        "b3_q": b3_q,
        "b3_f2": b3_p.get(2),
        "b3_f3": b3_p.get(3),
        "euler3": base["n_vertices"] - base["n_edges"] + nC2 - nC3,
        "d1d2_ok": chk["d1d2_ok"],
        "d2d3_ok": chk["d2d3_ok"],
        "contractible": contractible,
    })
    return out


def betti2(sq: SquierComplex) -> int:
    """The second Betti number ``b₂(ℱ₂) = ker ∂₂`` of the 2-skeleton (no
    3-cells) over GF(2).  It is a homology dimension for the constructed
    endpoint model; it does not by itself classify ``π₂`` or
    contractibility."""
    return homology(sq)["b2_q"]


def is_contractible(sq: SquierComplex) -> bool:
    """Return the legacy finite-field acyclicity flag from :func:`homology3`.

    Despite its preserved name, this is not a topological contractibility or
    free-resolution test.
    """
    return homology3(sq)["contractible"]


# ---- work-5: ambient reduct-subset simplex tower --------------------------
#
# At dimension d >= 3 this attaches the ordinary simplicial boundary to
# d-element subsets of distinct reduct endpoints.  The construction is useful
# for matrix experiments, but it is not an Anick resolution and has no proved
# implication for the homotopy type of the genuine rewrite polygraph.

def verify_chain_complex(sq: SquierComplex, max_height: int = 12,
                          p: int = 2) -> dict:
    """Check the chain-complex condition ∂ₙ₊₁ ∘ ∂ₙ = 0 over GF(p) at every
    dimension of the cell tower.  Returns ``{'defects': {d: max_defect},
    'all_ok': bool, 'height': int}``.  For d ≥ 3 this is guaranteed by the
    simplicial boundary identity (each (d−2)-face is shared by exactly two
    (d−1)-faces).  The low-dimensional checks confirm telescoping of the
    stored closed lists and compatibility with the ambient reduct-subset
    columns.  Neither identity computes a homotopy group."""
    prof = cell_tower(sq, max_height=max_height)
    cold = prof["boundary_columns"]
    height = prof["height"]
    defects = {}
    cols1, _, _, _ = chain_boundaries(sq)
    for d in range(2, height + 1):
        prev = cols1 if d - 1 == 1 else cold.get(d - 1, [])
        cur = cold.get(d, [])
        if not cur or not prev:
            continue
        dmax = 0
        for col in cur:
            acc: dict[int, int] = {}
            for row, coeff in col.items():
                for rr, sc in prev[row].items():
                    acc[rr] = (acc.get(rr, 0) + coeff * sc) % p
            dmax = max(dmax, max((abs(v) for v in acc.values()), default=0))
        defects[d] = dmax
    return {"defects": defects,
            "all_ok": all(v == 0 for v in defects.values()),
            "height": height}


def cell_tower(sq: SquierComplex, max_height: int = 12) -> dict:
    """Build the ambient reduct-subset simplex tower and report its
    Betti profile ``b₀, b₁, …, bₖ`` (k = tallest peak), the cell counts, and
    the boundary ranks at each dimension.

    Columns of dimension d ≥ 2 are indexed by ``(peak_key, frozenset of d
    one-step reduct keys)``; the d = 2 columns are the stored endpoint-level
    closed walks, and d ≥ 3 columns carry the ambient simplicial boundary
    (sum of d faces).  A d-column is admitted only if all its
    (d−1)-faces exist under the endpoint-key convention.

    Returns a dict with ``'counts'`` (list, counts[d] = #d-cells),
    ``'ranks'`` (ranks[d] = rank ∂d over GF(2)), ``'bettis'``
    (bettis[d] = bd), ``'height'`` (tallest dimension with a cell), and
    ``'contractible'`` (legacy name for vanishing computed GF(2) Betti
    numbers with ``b₀ = 1``; not a topological conclusion).
    """
    cols1, cols2, vidx, eidx = chain_boundaries(sq)
    nV, nE, nC2 = len(sq.vertex_keys), len(sq.edges), len(sq.two_cells)

    # --- index cells by dimension -------------------------------------
    # cell_index[d] : {(peak, frozenset of d reduct keys) -> global d-cell id}
    # boundary columns cold[d] : list of { (d-1)-cell-id : coeff } dicts
    cell_index: dict[int, dict] = {2: dict(sq.branch_cells)}
    cold: dict[int, list] = {2: cols2}
    # seed d=3,4,… from the reduct_map (peaks and their reduct keys)
    for kc, reducts in sq.reduct_map.items():
        rkeys = [k for (_, k) in reducts]
        # Endpoint collapse deduplicates coincident reduct keys, even when
        # they arose from distinct rule/redex occurrences.
        distinct = sorted(set(rkeys))
        n = len(distinct)
        for d in range(3, min(n, max_height) + 1):
            cell_index.setdefault(d, {})
            cold.setdefault(d, [])
            for combo in itertools.combinations(distinct, d):
                fs = frozenset(combo)
                key = (kc, fs)
                if key in cell_index[d]:
                    continue
                # all d faces (drop one reduct each) must exist
                faces = []
                ok = True
                for ri in combo:
                    face = (kc, fs - {ri})
                    fid = cell_index[d - 1].get(face)
                    if fid is None:
                        ok = False
                        break
                    faces.append(fid)
                if not ok:
                    continue
                # simplicial boundary: face i (dropping combo[i]) sign (-1)^i
                col: dict[int, int] = {}
                for i, fid in enumerate(faces):
                    sgn = 1 if i % 2 == 0 else -1
                    col[fid] = col.get(fid, 0) + sgn
                col = {j: v for j, v in col.items() if v != 0}
                cell_index[d][key] = len(cold[d])
                cold[d].append(col)

    # --- ranks & Betti numbers ----------------------------------------
    height = max((d for d in cell_index if cell_index[d]), default=2)
    counts = [0] * (height + 1)
    ranks = [0] * (height + 1)
    counts[0] = nV
    counts[1] = nE
    b0 = _graph_components(sq)
    ranks[1] = nV - b0                      # rank ∂₁ (field-free)
    for d in range(2, height + 1):
        counts[d] = len(cold.get(d, []))
        ranks[d] = _rank_sparse_mod(cold.get(d, []), 2) if counts[d] else 0
    # b_d = ker ∂d / im ∂(d+1)  =>  b_d = (count_d - rank_d) - rank_(d+1)
    bettis = [0] * (height + 1)
    bettis[0] = b0
    for d in range(1, height + 1):
        ker_d = counts[d] - ranks[d]
        im_next = ranks[d + 1] if d + 1 <= height else 0
        bettis[d] = ker_d - im_next
    contractible = (b0 == 1) and all(b == 0 for b in bettis[1:])
    return {
        "counts": counts,
        "ranks": ranks,
        "bettis": bettis,
        "height": height,
        "b0": b0,
        "contractible": contractible,
        "euler": sum(((-1) ** d) * counts[d] for d in range(height + 1)),
        "boundary_columns": cold,     # {dim d: list of sparse {row: coeff} cols}
        "cell_index": cell_index,     # {dim d: {(peak, frozenset): id}}
    }


# ---- work-6: unsafe same-boundary quotient (legacy API) ------------------
#
# Distinct 2-cells with the same attaching boundary can form a genuine
# 2-sphere.  Identifying them is not a presentation simplification unless an
# explicit 3-cell supplies the identification.  The routine below is retained
# only to reproduce the historical matrix quotient; its former "minimal
# presentation" and contractibility interpretation is retracted.

def minimal_presentation(sq: SquierComplex) -> SquierComplex:
    """Apply the historical quotient that merges equal GF(2) ∂₂ columns.

    The function name is preserved for compatibility.  This operation changes
    ``C₂`` and can kill genuine ``H₂``: equal attaching maps do not make two
    disks the same cell.  Use it only to reproduce work-6's quotient matrix,
    not as a homotopy-preserving minimal presentation.  A sound elimination
    would require explicit elementary collapses or 3-cells witnessing each
    identification.
    """
    import copy as _copy
    cols2 = chain_boundaries(sq)[1]
    seen: dict = {}
    keep: list[int] = []          # new 2-cell index -> old representative
    old_to_new: dict[int, int] = {}
    for old_i, col in enumerate(cols2):
        # GF(2) canonical column key: the set of edges with odd coefficient.
        ckey = frozenset(j for j, v in col.items() if v % 2)
        if ckey in seen:
            old_to_new[old_i] = seen[ckey]
        else:
            seen[ckey] = len(keep)
            old_to_new[old_i] = len(keep)
            keep.append(old_i)
    new = _copy.copy(sq)
    new.two_cells = [sq.two_cells[i] for i in keep]
    new.branch_cells = {k: old_to_new[v] for k, v in sq.branch_cells.items()}
    # (independent/critical cell counters are diagnostic; recompute roughly.)
    return new


# ---- sampled triple-order endpoint checks (legacy syzygy API) ------------

@dataclass
class TripleResult:
    """Endpoint result for two sampled orders of three initial redexes.

    For a seed with redexes r₁, r₂, r₃, fixing one redex to fire *last*
    leaves two orders for the first two.  The legacy ``all_syz`` flag records
    whether the two sampled resolution orders reduce to the same terminal
    ``canon_key``.
    This is an endpoint/normal-form check, not equality of 2-cells, a syzygy
    certificate, or a ``π₁`` computation."""
    name: str
    n_redexes: int
    n_triples: int          # number of unordered redex-triples examined
    all_syz: bool           # legacy name: did sampled terminal keys agree?


def critical_triples(seeds, completion: bool = False) -> list[TripleResult]:
    """Enumerate, for every seed carrying ≥ 3 redexes, all unordered triples
    of redexes and compute the legacy endpoint-agreement flag: resolve the
    triple by two sampled total orders (within each order, redexes fire one at
    a time and the intermediate is reduced), then compare terminal keys.

    This checks equality of sampled terminal normal-form keys only.  It does
    not compare rewrite paths modulo 2-cells and therefore does not establish
    a relation among relations, simple connectivity, or absence of 2-loops.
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


# ---- seeds that carry ≥3 redexes (endpoint-order experiment) ------------

from .circuit import var, const, add, mul, neg, copy  # noqa: E402
from .critical import (  # noqa: E402
    POSITIVE_SEED_BUILDERS, NEG_SEED_BUILDERS,
    _seed_dist_nested, _seed_copy_add_copy_mul, _seed_dist_three_sums,
    _seed_copy_dist_nested, _seed_neg_cancel_dist,
)

_A = var("a"); _B = var("b"); _C = var("c"); _D = var("d")


def _syz_three_factors() -> Circuit:
    """(a+b)(c+d)(e+f): three ADD factors under one MUL — three overlapping
    distributivity redexes; a candidate for comparing terminal keys after
    different sampled distribution orders."""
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


# Triple-order candidate seeds: built to carry ≥3 overlapping redexes, so
# the endpoint-agreement experiment is non-trivial.  (POSITIVE_SEED_BUILDERS already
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
    """Build the endpoint-level model of each seed separately and report its
    finite-field homology diagnostics.  A forward closure is only a sampled
    fragment, not a proved full evaluation fiber."""
    out = []
    for name, builder in seeds:
        seed = builder()
        sq = build_squier_complex([seed], completion=completion,
                                  max_terms=max_terms)
        h = homology(sq)
        out.append((name, h))
    return out


def homology3_of_seeds(seeds, completion: bool = False,
                       max_terms: int = 40000) -> list[tuple[str, dict]]:
    """Like :func:`homology_of_seeds`, with ambient triple-subset columns.

    Returns finite-field ``b₂``/``b₃`` diagnostics, the ∂₃ rank,
    chain-identity flags, and the legacy ``contractible`` boolean.  These are
    not π₂ or topological-contractibility computations.
    """
    out = []
    for name, builder in seeds:
        seed = builder()
        sq = build_squier_complex([seed], completion=completion,
                                  max_terms=max_terms)
        h = homology3(sq)
        out.append((name, h))
    return out
