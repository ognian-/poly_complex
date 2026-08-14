"""Stage V (braided-Frobenius Squier complex) — the homological measurement
of the braided-Frobenius coherence, locating the braid obstructions precisely
(theory-1.md §14, §16, §18.4 eq. 30, §25.10; audit-1.md §7(5); the direct
sequel to :mod:`apoly.bfrob` / work-28, executing its §10 named
"single highest-leverage next move" — the braided-Frobenius Squier complex).

Audit-2 correction (work 39): this is a finite cellular matrix built from
presentation-level BF word keys.  Its merge/delete operations are not
well-defined on braid-group equivalence, so its ranks are diagnostics of the
chosen word spelling only.  They do not compute intrinsic pi0, H1, FDT,
hom-set cardinalities, or braided-Frobenius coherence.  Fixed-arity Garside
comparisons inside the construction remain valid.

What work-28 left un-measured
-----------------------------
work-28 made the eq. 30 crossing *observable* (``σ₁ ∈ B₄ ↦ σ₀ ∈ B₂``) and
distinguished the two crossings (cocommutativity vs distributivity) with
their killing mechanisms.  Its §10 named the **braided-Frobenius Squier
complex** as the single highest-leverage sequel — the homological measurement
(``b₁``) at the copy-resolved morphism layer — and was explicit that this is a
work-13-scale lift (oriented ``Rewrite`` machinery lifted to the braided-
Frobenius setting).  This module delivers the *tractable core* of that sequel:
it builds the braided-Frobenius **Cayley-Squier 2-complex** on the
copy/comonoid generators and measures ``b₁``, locating each coherence
relation as either a genuine ``b₁`` (cycle-filling) 2-cell or a ``π₀``
(hom-set / quotient) feature.

The central refinement of work-28
---------------------------------
work-28's §10 phrasing — "``b₁ > 0`` at the morphism layer, vs ``b₁ = 0`` at
the value layer" — is, on careful homological inspection, **imprecise for the
cocommutativity crossing**.  The precise statement this module establishes:

  * a braided-Frobenius relation ``f = g`` contributes to ``b₁`` **iff** its
    two sides evaluate to the SAME bf_key (``f(v) = g(v)`` as BF-monos) via
    DIFFERENT generator paths — then those paths form a 1-cycle (a "bigon" or
    "hexagon") that the relation's 2-cell fills.  This holds for
    **coassociativity**, the **counit law**, and the **braid relations**
    (Yang-Baxter, far-commute, R-II).

  * a relation whose two sides evaluate to DIFFERENT bf_keys (``f(v) ≠ g(v)``)
    is a **quotient** relation — it IDENTIFIES two distinct 0-cells.  Its
    obstruction is measured by the **hom-set cardinality** (a ``π₀`` / counting
    feature), NOT by ``b₁``.  This holds for **cocommutativity**
    (``c∘Δ = ((a,a),σ₀)`` vs ``Δ = ((a,a),ε)`` — different bf_keys),
    the **special law** (``m_×∘Δ = ((aa,),)`` vs ``id = ((a,),)``), and the
    **Frobenius law** (``(ab,ab)`` vs ``(a,ab)``).

So work-28's **cocommutativity crossing (i)** — its headline Part-C obstruction
— is a **``π₀`` feature of the hom-set** ``Hom(A, A²)`` (which is ``ℤ ≅ B₂`` in
the free braided comonoid and collapses to a singleton under the hypergraph
quotient ``c∘Δ = Δ``), **not a ``b₁`` cycle**.  The genuine ``b₁`` braid
obstruction in the braided-Frobenius theory is **Yang-Baxter** (work-26's
finding, re-verified here in the richer BF setting).  And work-28's
**distributivity crossing (ii)** (eq. 30) is the work-13-scale sequel — it
requires the BF-polynomial (formal-sum) layer where ``m_+`` lives, characterized
below but not measured here.

The braided-Frobenius Cayley-Squier 2-complex
---------------------------------------------
0-cells : BF-monos ``(word, braid, siblings)`` (work-28), identified by
          :func:`apoly.bfrob.bf_key` (Garside braid NF + transitive sibling
          partition).  Two BF-monos are the same 0-cell iff their bf_keys
          agree — this quotients by the braid relations (Garside) and
          coassociativity (the partition) but NOT by cocommutativity, the
          special law, or distributivity.
1-cells : generator applications — the Artin crossings ``σ_i`` (braiding
          ``c_{A,A}``), the copy ``Δ@pos``, the counit ``ε@pos``, and the
          merge ``m_×@pos`` — each recorded as a DISTINCT **labeled,
          directed** edge ``(src, dst, label)``.  Labeling (a multigraph, not
          a simple graph) is load-bearing: it is what lets two parallel
          generator paths — the two ``Δ``-paths of coassociativity, the two
          ``ε``-paths of the counit law — register as a genuine 1-cycle
          (bigon) rather than being deduped away.
2-cells : the braided-Frobenius relations, each attached along its boundary
          walk of directed labeled edges.  Four families:
            ``coassoc``  — (Δ⊗id)Δ = (id⊗Δ)Δ  (the comonoid coassociativity
                           bigon; both sides ``((a,a,a),ε,{0,1,2})``);
            ``counit``   — (ε⊗id)Δ = id = (id⊗ε)Δ  (the counit bigon);
            ``yb``       — σ_iσ_{i+1}σ_i = σ_{i+1}σ_iσ_{i+1}  (Yang-Baxter /
                           Reidemeister III hexagon; work-26);
            ``farcomm``  — σ_iσ_j = σ_jσ_i for |i-j|≥2  (far-commute square).
          (R-II ``σ_iσ_i⁻¹ = id`` bigons are also attached; on the Garside-
          keyed complex they have zero boundary, matching work-26.)

The homology ``H₁ = ker ∂₁ / im ∂₂`` is computed over GF(2) (headline) and
GF(3) (cross-check) by sparse Gaussian elimination on the labeled-edge
boundary columns.  ``b₁ = 0`` iff the attached 2-cells cohere (every 1-loop
filled); ``b₁ > 0`` counts essential 1-loops — the homological signature of a
missing coherence law.

The headline measurements (verified in ``exp44``)
-------------------------------------------------
  (A) COASSOCIATIVITY is a genuine ``b₁`` cycle.  The comonoid sub-complex
      ``{A, A², A³}`` with the ``Δ`` generator has ``b₁ = 1`` (the two
      ``Δ``-paths ``A² → A³`` form an unfilled bigon); attaching the coassoc
      2-cell gives ``b₁ = 0``.  (Algebraic comonoid coherence — the finite
      derivation type of the copy.)
  (B) YANG-BAXTER is the braid ``b₁`` obstruction, re-verified in the BF
      setting.  On the ``B₃`` ball of crossings on ``A³`` (three ``Δ``-
      siblings), ``b₁ > 0`` when the YB hexagons are WITHHELD and ``b₁ = 0``
      when they are attached — exactly work-26's finding, now on BF-monos
      carrying the sibling structure.  The braid ``b₁`` content is unchanged
      by the Frobenius copy: the copy introduces no new braid cycles.
  (C) COCOMMUTATIVITY is a ``π₀`` feature, NOT ``b₁``.  ``c∘Δ`` and ``Δ``
      have different bf_keys (``('s',)`` vs ``('1',)``), so the cocommutativity
      relation ``c∘Δ = Δ`` is a QUOTIENT (it identifies two 0-cells), not a
      cycle-filling 2-cell.  The obstruction is the hom-set cardinality:
      ``|Hom(A, A²)| = ∞`` (``≅ B₂ ≅ ℤ``) in the free braided comonoid, vs
      ``1`` under the hypergraph quotient.  This refines work-28's loose
      "``b₁ > 0``" into the precise ``π₀`` statement.
  (D) The FROBENIUS / SPECIAL laws are likewise ``π₀`` (quotient) features:
      ``m_×∘Δ = ((aa,),)`` ≠ ``id = ((a,),)`` and ``Δ∘m_×`` reaches
      ``(ab,ab)`` ≠ ``(a,ab)`` — different bf_keys, hence quotients.  Their
      braid parts are trivial (``ε`` both sides, work-28 Part D): they are
      purely algebraic identifications carrying NO braid obstruction.
  (E) DISTRIBUTIVITY (eq. 30) is the characterized work-13-scale sequel.  The
      eq. 30 crossing ``σ₁ ↦ σ₀`` lives at the copy-resolved TENSOR layer
      (work-28's :func:`eq30_rhs_tensor`); measuring its ``b₁`` requires the
      BF-polynomial (formal-sum) layer where ``m_+`` lives and where the
      distributivity rewrite is a same-arity crossing-introducing move — the
      oriented ``Rewrite`` machinery of work-13–24 lifted to BF-polynomials.

Honest scope
------------
This is the characterized tractable core of work-28's named sequel.  It builds
the braided-Frobenius Cayley-Squier 2-complex, measures ``b₁``, and locates
each coherence relation precisely (``b₁`` cycle vs ``π₀`` quotient).  It does
NOT build the BF-polynomial distributivity Squier complex (eq. 30 ``b₁``),
nor impose the full hypergraph calculus as an oriented rewrite system, nor the
ribbon/twist (§18.6).  Each is sized to one further work log.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field

from .bfrob import (
    BFMono,
    bf_identity,
    bf_delta,
    bf_counit,
    bf_cross,
    bf_merge,
    bf_key,
)
from .braid import braid_nf_key

__all__ = [
    # the complex
    "BFComplex",
    "build_bf_complex",
    "bf_homology",
    # generator helpers
    "bf_generators",
    # the focused measurements (the exp44 headlines)
    "coassoc_measurement",
    "counit_measurement",
    "yang_baxter_measurement",
    "cocommutativity_homset",
    "frobenius_special_quotient",
    "distributivity_characterization",
    # the synthesis
    "coherence_classification",
    "BFSQUIER_SEEDS",
]


# =========================================================================
# The braided-Frobenius Cayley-Squier 2-complex
# =========================================================================

@dataclass
class BFComplex:
    """The braided-Frobenius Cayley-Squier 2-complex on a ball of BF-monos.

    Attributes
    ----------
    vertex_keys : list of bf_keys (the 0-cells).
    edges : list of ``(src_key, dst_key, label)`` — each generator application
            is a DISTINCT directed labeled edge (multigraph).  ``label`` is
            ``("s", i, sign)`` for a crossing ``σ_i``, ``("D", i)`` for a
            copy ``Δ@i``, ``("e", i)`` for a counit ``ε@i``, ``("m", i)`` for
            a merge ``m_×@i``.
    two_cells : list of boundary walks, each a list of directed labeled edges
                ``(src, dst, label)`` forming a closed loop.
    coassoc_cells, counit_cells, yb_cells, farcomm_cells, rii_cells : counts.
    """
    vertex_keys: list = field(default_factory=list)
    edges: list = field(default_factory=list)
    two_cells: list = field(default_factory=list)
    coassoc_cells: int = 0
    counit_cells: int = 0
    yb_cells: int = 0
    farcomm_cells: int = 0
    rii_cells: int = 0
    # diagnostic: the mono objects behind each key
    _monos: dict = field(default_factory=dict, repr=False)

    @property
    def n_vertices(self) -> int:
        return len(self.vertex_keys)

    @property
    def n_edges(self) -> int:
        return len(self.edges)

    @property
    def n_cells(self) -> int:
        return len(self.two_cells)


def bf_generators(m: BFMono, which: tuple = ("s", "D", "e", "m")):
    """Yield ``(label, result_mono)`` for every valid generator application
    on ``m``, restricted to the generator families in ``which``.

    Generators (theory §18.3, §18.4; work-28):
      ``("s", i, sign)`` — the braiding ``c_{A,A}`` = Artin ``σ_i^{±1}``
                           on strands ``(i, i+1)``  (arity unchanged);
      ``("D", i)``        — the comonoid copy ``Δ@i``  (arity +1, records
                           the two new positions as Δ-siblings);
      ``("e", i)``        — the counit ``ε@i``  (arity −1);
      ``("m", i)``        — the monoid multiplication ``m_×@i``  (arity −1).
    """
    n = len(m[0])
    if "s" in which:
        for i in range(n - 1):
            for sign in (+1, -1):
                yield ("s", i, sign), bf_cross(m, i, sign)
    if "D" in which:
        for i in range(n):
            yield ("D", i), bf_delta(m, i)
    if "e" in which:
        for i in range(n):
            yield ("e", i), bf_counit(m, i)
    if "m" in which:
        for i in range(n - 1):
            yield ("m", i), bf_merge(m, i)


def build_bf_complex(seeds, which: tuple = ("s", "D", "e", "m"),
                     max_arity: int = 3, max_crossings: int = 2,
                     max_vertices: int = 4000) -> BFComplex:
    """BFS over BF-monos reachable by the generators in ``which``, bounded by
    ``max_arity`` (no copy beyond it) and ``max_crossings`` (Artin-word
    length).  Returns the 1-skeleton (0-cells + labeled directed edges); call
    :func:`attach_cells` (via the measurement functions) to add 2-cells."""
    bfc = BFComplex()
    V: dict = {}              # key -> mono
    for s in seeds:
        k = bf_key(s)
        if k not in V:
            V[k] = s
    frontier = list(V.keys())
    while frontier:
        nxt = []
        for vk in frontier:
            m = V[vk]
            for label, m2 in bf_generators(m, which):
                if label[0] == "D" and len(m2[0]) > max_arity:
                    continue
                if label[0] == "s" and len(m2[1]) > max_crossings:
                    continue
                k2 = bf_key(m2)
                if k2 not in V:
                    V[k2] = m2
                    nxt.append(k2)
                    if len(V) > max_vertices:
                        bfc.vertex_keys = list(V.keys())
                        bfc._monos = V
                        _fill_edges(bfc, V, which)
                        return bfc
        frontier = nxt
    bfc.vertex_keys = list(V.keys())
    bfc._monos = V
    _fill_edges(bfc, V, which)
    return bfc


def _fill_edges(bfc: BFComplex, V: dict, which: tuple):
    """Record every generator application whose endpoints are both in ``V`` as
    a DISTINCT directed labeled edge (multigraph; dedup by full tuple)."""
    seen = set()
    edges = []
    for vk, m in V.items():
        for label, m2 in bf_generators(m, which):
            k2 = bf_key(m2)
            if k2 not in V:
                continue
            e = (vk, k2, label)
            if e not in seen:
                seen.add(e)
                edges.append(e)
    bfc.edges = edges


# ---- 2-cell attachment --------------------------------------------------
#
# Each relation is attached as the boundary walk of directed labeled edges.
# A walk edge (a, b, lab) is matched forward (eidx[(a,b,lab)]) or, if the
# stored edge is (b,a,lab), as its reverse (coefficient -1).  This lets a
# relation traverse a generator backward (e.g. the return leg of a hexagon)
# without inventing inverse generators.

def _attach_coassoc(bfc: BFComplex, V: dict):
    """Coassociativity (Δ⊗id)Δ = (id⊗Δ)Δ: for each ADJACENT Δ-sibling pair
    ``(i, i+1)``, copying either sibling reaches the same bf_key — the two
    ``Δ``-edges form a bigon.  Genuine ``b₁`` cycle (both sides ``ε`` braid)."""
    eidx = {(a, b, l): j for j, (a, b, l) in enumerate(bfc.edges)}
    n = 0
    for vk, m in V.items():
        sibs = m[2]
        for cls in sibs:
            cl = sorted(cls)
            for a in range(len(cl) - 1):
                i, j = cl[a], cl[a + 1]            # sibling positions
                if j != i + 1:
                    continue                        # only ADJACENT siblings
                mi = bf_delta(m, i)
                mj = bf_delta(m, j)
                ki, kj = bf_key(mi), bf_key(mj)
                if ki != kj:                        # coassoc must close
                    continue
                if ki not in V or len(mi[0]) > 100:
                    continue
                # the bigon: (vk --D@i--> ki)  and  (vk --D@j--> ki)
                walk = [(vk, ki, ("D", i)), (vk, ki, ("D", j))]
                if all((w in eidx) or ((w[1], w[0], w[2]) in eidx)
                       for w in walk):
                    bfc.two_cells.append(walk)
                    n += 1
    bfc.coassoc_cells = n


def _attach_counit(bfc: BFComplex, V: dict):
    """Counit ``(ε⊗id)Δ = id = (id⊗ε)Δ``.  Two b₁-filling cells:
      (a) the ``ε``-bigon — for each ADJACENT Δ-sibling pair ``(i, i+1)``,
          deleting either reaches the same bf_key;
      (b) the Δ/ε ROUND-TRIP — ``Δ@i`` then ``ε@i`` (or ``ε@(i+1)``) returns
          to the source, the literal ``(ε⊗id)Δ = id``.
    Both are genuine ``b₁`` cycles (the counit law holds as a bf_key equality)."""
    eidx = {(a, b, l): j for j, (a, b, l) in enumerate(bfc.edges)}
    n = 0
    for vk, m in V.items():
        sibs = m[2]
        # (a) the ε-bigon on adjacent sibling pairs
        for cls in sibs:
            cl = sorted(cls)
            for a in range(len(cl) - 1):
                i, j = cl[a], cl[a + 1]
                if j != i + 1:
                    continue
                mi = bf_counit(m, i)
                mj = bf_counit(m, j)
                ki, kj = bf_key(mi), bf_key(mj)
                if ki != kj or ki not in V:
                    continue
                walk = [(vk, ki, ("e", i)), (vk, ki, ("e", j))]
                if all((w in eidx) or ((w[1], w[0], w[2]) in eidx)
                       for w in walk):
                    bfc.two_cells.append(walk)
                    n += 1
        # (b) the Δ/ε round-trip: Δ@i then ε@(i or i+1) returns to vk
        nstr = len(m[0])
        for i in range(nstr):
            mD = bf_delta(m, i)
            kD = bf_key(mD)
            if kD not in V:
                continue
            for off in (0, 1):                  # delete either copy
                j = i + off
                try:
                    mE = bf_counit(mD, j)
                except (IndexError, ValueError):
                    continue
                kE = bf_key(mE)
                if kE != vk:
                    continue
                walk = [(vk, kD, ("D", i)), (kD, vk, ("e", j))]
                if all((w in eidx) or ((w[1], w[0], w[2]) in eidx)
                       for w in walk):
                    bfc.two_cells.append(walk)
                    n += 1
    bfc.counit_cells = n


def _attach_yb(bfc: BFComplex, V: dict):
    """Yang-Baxter σ_iσ_{i+1}σ_i = σ_{i+1}σ_iσ_{i+1}: the hexagon
    (Reidemeister III).  Genuine ``b₁`` cycle — the braid coherence."""
    eidx = {(a, b, l): j for j, (a, b, l) in enumerate(bfc.edges)}
    n = 0
    for vk, m in V.items():
        nstr = len(m[0])
        for i in range(nstr - 2):
            j = i + 1
            # LHS path: σ_i, σ_j, σ_i
            w1 = bf_cross(m, i, +1)
            w2 = bf_cross(w1, j, +1)
            w3 = bf_cross(w2, i, +1)
            # RHS path: σ_j, σ_i, σ_j
            u1 = bf_cross(m, j, +1)
            u2 = bf_cross(u1, i, +1)
            u3 = bf_cross(u2, j, +1)
            k0 = vk
            k1, k2, k3 = bf_key(w1), bf_key(w2), bf_key(w3)
            m1, m2, m3 = bf_key(u1), bf_key(u2), bf_key(u3)
            if k3 != m3:                          # YB must close
                continue
            if any(k not in V for k in (k1, k2, k3, m1, m2)):
                continue
            # hexagon walk: k0 ->σ_i-> k1 ->σ_j-> k2 ->σ_i-> k3(=m3)
            #                       <-σ_j- m2 <-σ_i- m1 <-σ_j-    (return)
            # The return legs are written in TRAVERSED orientation (k3->m2
            # etc.) so the homology reads them as reverses of the stored
            # edges (m2->k3 etc.) with coefficient -1.
            walk = [
                (k0, k1, ("s", i, +1)),
                (k1, k2, ("s", j, +1)),
                (k2, k3, ("s", i, +1)),
                (k3, m2, ("s", j, +1)),     # reverse of stored (m2,k3,σ_j)
                (m2, m1, ("s", i, +1)),     # reverse of stored (m1,m2,σ_i)
                (m1, k0, ("s", j, +1)),     # reverse of stored (k0,m1,σ_j)
            ]
            ok = all((w in eidx) or ((w[1], w[0], w[2]) in eidx) for w in walk)
            if ok:
                bfc.two_cells.append(walk)
                n += 1
    bfc.yb_cells = n


def _attach_farcomm(bfc: BFComplex, V: dict):
    """Far-commute σ_iσ_j = σ_jσ_i for |i-j|≥2: the square.  ``b₁`` cycle."""
    eidx = {(a, b, l): j for j, (a, b, l) in enumerate(bfc.edges)}
    n = 0
    for vk, m in V.items():
        nstr = len(m[0])
        for (i, j) in itertools.combinations(range(nstr - 1), 2):
            if abs(i - j) < 2:
                continue
            wij = bf_cross(bf_cross(m, i, +1), j, +1)
            wji = bf_cross(bf_cross(m, j, +1), i, +1)
            ki = bf_key(bf_cross(m, i, +1))
            kj = bf_key(bf_cross(m, j, +1))
            kij, kji = bf_key(wij), bf_key(wji)
            if kij != kji:
                continue
            if any(k not in V for k in (ki, kj, kij)):
                continue
            walk = [
                (vk, ki, ("s", i, +1)),
                (ki, kij, ("s", j, +1)),
                (kij, kj, ("s", i, +1)),    # reverse of stored (kj,kij,σ_i)
                (kj, vk, ("s", j, +1)),    # reverse of stored (vk,kj,σ_j)
            ]
            if all((w in eidx) or ((w[1], w[0], w[2]) in eidx) for w in walk):
                bfc.two_cells.append(walk)
                n += 1
    bfc.farcomm_cells = n


def _attach_rii(bfc: BFComplex, V: dict):
    """Reidemeister II σ_iσ_i⁻¹ = id: the 2-edge bigon
    ``vk --σ_i--> k1 --σ_i⁻¹--> vk``.  On the LABELED complex ``σ_i`` and
    ``σ_i⁻¹`` are distinct edges, so this bigon's boundary is the pair
    ``{σ_i: +1, σ_i⁻¹: +1}`` — a genuine cycle (``∂₁ = 0``), filled by R-II."""
    eidx = {(a, b, l): j for j, (a, b, l) in enumerate(bfc.edges)}
    n = 0
    for vk, m in V.items():
        nstr = len(m[0])
        for i in range(nstr - 1):
            m1 = bf_cross(m, i, +1)            # σ_i : vk -> k1
            k1 = bf_key(m1)
            if k1 not in V:
                continue
            # the return leg σ_i⁻¹ : k1 -> vk
            mback = bf_cross(m1, i, -1)
            kback = bf_key(mback)
            if kback != vk:                    # R-II must return
                continue
            walk = [(vk, k1, ("s", i, +1)), (k1, vk, ("s", i, -1))]
            if all((w in eidx) or ((w[1], w[0], w[2]) in eidx) for w in walk):
                bfc.two_cells.append(walk)
                n += 1
    bfc.rii_cells = n


def attach_cells(bfc: BFComplex, cells: tuple = ("coassoc", "counit", "yb",
                                                  "farcomm", "rii")):
    """Attach the selected 2-cell families to ``bfc`` (in place)."""
    V = bfc._monos
    if "coassoc" in cells:
        _attach_coassoc(bfc, V)
    if "counit" in cells:
        _attach_counit(bfc, V)
    if "yb" in cells:
        _attach_yb(bfc, V)
    if "farcomm" in cells:
        _attach_farcomm(bfc, V)
    if "rii" in cells:
        _attach_rii(bfc, V)
    return bfc


# =========================================================================
# Homology (labeled-edge chain complex)
# =========================================================================

def _rank_sparse_mod(columns, p: int) -> int:
    """Row-echelon rank over GF(p) of a sparse integer matrix given by its
    columns (each a ``{row: coeff}`` dict)."""
    pivot: dict = {}
    rank = 0
    for col in columns:
        c = {r: v % p for r, v in col.items() if v % p != 0}
        while c:
            r = min(c)
            if r in pivot:
                pc = pivot[r]
                f = c[r]
                for rr, vv in pc.items():
                    nv = (c.get(rr, 0) - f * vv) % p
                    if nv:
                        c[rr] = nv
                    else:
                        c.pop(rr, None)
            else:
                inv = pow(c[r], p - 2, p)
                pivot[r] = {rr: (vv * inv) % p for rr, vv in c.items()}
                rank += 1
                break
    return rank


def _components(nV, edges_col1) -> int:
    """# connected components of the undirected 1-skeleton."""
    if nV == 0:
        return 0
    parent = list(range(nV))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for col in edges_col1:
        rs = [r for r in col if col[r] % 2 != 0] if False else list(col)
        # col is {v: ±1} with exactly two entries (an edge's boundary)
        vs = [r for r in col]
        for a in range(1, len(vs)):
            parent[find(vs[0])] = find(vs[a])
    return len({find(i) for i in range(nV)})


def bf_homology(bfc: BFComplex, primes: tuple = (2, 3)) -> dict:
    """Degree-one rank of the declared finite BF word-spelling matrix.

    ``b₁ = cycle_rank − rank ∂₂`` where ``cycle_rank = nE − rank ∂₁`` and the
    ranks are over GF(p).  This is ordinary homology of the supplied finite
    presentation matrix, not an intrinsic braided-category invariant.  GF(2)
    is the headline and GF(3) is a rank cross-check; agreement alone is not a
    general torsion-freeness proof."""
    vidx = {k: i for i, k in enumerate(bfc.vertex_keys)}
    eidx = {(a, b, l): j for j, (a, b, l) in enumerate(bfc.edges)}
    nV, nE, nC = len(bfc.vertex_keys), len(bfc.edges), len(bfc.two_cells)
    # ∂₁ : each edge -> dst - src
    cols1 = [{vidx[b]: 1, vidx[a]: -1} for (a, b, l) in bfc.edges]
    # ∂₂ : each 2-cell walk -> signed sum of its edges
    cols2 = []
    for walk in bfc.two_cells:
        d: dict = {}
        for (a, b, l) in walk:
            j = eidx.get((a, b, l))
            sign = 1
            if j is None:
                j = eidx.get((b, a, l))
                sign = -1
            if j is None:
                continue
            d[j] = d.get(j, 0) + sign
        cols2.append(d)
    # components (undirected)
    parent = list(range(nV))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for (a, b, l) in bfc.edges:
        parent[find(vidx[a])] = find(vidx[b])
    b0 = len({find(i) for i in range(nV)}) if nV else 0

    rank_d1 = {p: _rank_sparse_mod(cols1, p) for p in primes}
    rank_d2 = {p: _rank_sparse_mod(cols2, p) for p in primes}
    b1 = {p: (nE - rank_d1[p]) - rank_d2[p] for p in primes}
    return {
        "n_vertices": nV,
        "n_edges": nE,
        "n_cells": nC,
        "b0": b0,
        "cycle_rank": nE - rank_d1[2],
        "rank_d1": rank_d1[2],
        "rank_d2": rank_d2[2],
        "rank_d2_f3": rank_d2[3],
        "b1_q": b1[2],                  # headline (GF(2))
        "b1_f2": b1[2],
        "b1_f3": b1[3],
        "torsion_free": len(set(b1.values())) == 1,
        "n_coassoc": bfc.coassoc_cells,
        "n_counit": bfc.counit_cells,
        "n_yb": bfc.yb_cells,
        "n_farcomm": bfc.farcomm_cells,
        "n_rii": bfc.rii_cells,
    }


# =========================================================================
# The focused measurements (the exp44 headlines)
# =========================================================================

def coassoc_measurement() -> dict:
    """**(A) COASSOCIATIVITY is a genuine ``b₁`` cycle.**

    The comonoid sub-complex on ``{A, A², A³}`` with the ``Δ`` generator.
    The two ``Δ``-paths ``A² → A³`` (``Δ@0`` and ``Δ@1``) form a bigon
    (``b₁ = 1`` unfilled); the coassociativity 2-cell fills it (``b₁ = 0``).
    """
    A = bf_identity("a")
    bfc = build_bf_complex([A], which=("D",), max_arity=3)
    h_no = bf_homology(bfc)                            # no 2-cells
    attach_cells(bfc, cells=("coassoc",))
    h_yes = bf_homology(bfc)
    return {"without_coassoc": h_no, "with_coassoc": h_yes}


def counit_measurement() -> dict:
    """**(A′) the COUNIT law is a genuine ``b₁`` cycle.**

    The comonoid sub-complex with ``Δ, ε``.  The two ``ε``-paths from a
    ``Δ``-pair back to the source form a bigon, filled by the counit 2-cell.
    """
    A = bf_identity("a")
    bfc = build_bf_complex([A], which=("D", "e"), max_arity=2)
    h_no = bf_homology(bfc)
    attach_cells(bfc, cells=("counit",))
    h_yes = bf_homology(bfc)
    return {"without_counit": h_no, "with_counit": h_yes}


def yang_baxter_measurement(max_crossings: int = 3) -> dict:
    """**(B) YANG-BAXTER is the braid ``b₁`` obstruction, re-verified in the BF
    setting.**

    The ``B₃`` ball of crossings on ``A³`` (three ``Δ``-siblings).
    ``b₁ > 0`` when the YB hexagons are withheld; ``b₁ = 0`` when they are
    attached.  This is work-26's finding, now on BF-monos carrying the
    sibling structure — the braid ``b₁`` content is unchanged by the copy.
    """
    A = bf_identity("a")
    A3 = bf_delta(bf_delta(A, 0), 0)                    # ((a,a,a),ε,{0,1,2})
    bfc = build_bf_complex([A3], which=("s",), max_crossings=max_crossings)
    h_no = bf_homology(bfc)
    attach_cells(bfc, cells=("yb", "farcomm", "rii"))
    h_yes = bf_homology(bfc)
    return {"without_yb": h_no, "with_yb": h_yes, "seed": A3}


def cocommutativity_homset(max_power: int = 5) -> dict:
    """Compare finitely many fixed-arity B2 word keys.

    ``c∘Δ`` and ``Δ`` have DIFFERENT bf_keys (``('s',)`` vs ``('1',)``), so
    This is a word-key comparison, not a computation of a categorical hom-set
    or pi0 invariant.
    """
    A = bf_identity("a")
    D = bf_delta(A, 0)                                  # Δ(a) = ((a,a),ε,{0,1})
    cD = bf_cross(D, 0, +1)                              # c∘Δ(a) = ((a,a),σ₀,{0,1})
    # enumerate c^k ∘ Δ for k = 0..max_power — all distinct bf_keys (B₂ ≅ ℤ)
    powers = []
    cur = D
    for k in range(max_power + 1):
        powers.append(braid_nf_key(2, cur[1]))
        cur = bf_cross(cur, 0, +1)
    distinct = len(set(powers))
    return {
        "delta_key": bf_key(D),
        "cdelta_key": bf_key(cD),
        "keys_c5_D": powers,                # ['1', 's', 's^2', 's^3', 's^4', 's^5']
        "n_distinct_in_ball": distinct,
        "homset_free": f"{distinct} distinct B2 keys in the tested window",
        "homset_hypergraph": "one key after the declared word quotient",
        "is_pi0_not_b1": bf_key(D) != bf_key(cD),     # quotient, not cycle
    }


def frobenius_special_quotient() -> dict:
    """**(D) the FROBENIUS / SPECIAL laws are ``π₀`` (quotient) features with
    trivial braid.**

    ``m_×∘Δ = ((aa,),ε)`` vs ``id = ((a,),ε)`` — different words (quotient),
    same braid (``ε``).  ``Δ∘m_×`` reaches ``(ab,ab)`` vs ``(a,ab)`` —
    different words (quotient), same braid (``ε``).  These are purely
    algebraic identifications; they carry NO braid obstruction (work-28 Part D).
    """
    A = bf_identity("a")
    D = bf_delta(A, 0)
    mD = bf_merge(D, 0)                                 # m_×∘Δ(a) = ((aa,),ε)
    AB = (("a", "b"), (), frozenset())
    froL = bf_delta(bf_merge(AB, 0), 0)                  # Δ∘m_× = (ab,ab)
    froR = bf_merge(bf_delta(AB, 0), 1)                  # (m_×⊗id)(id⊗Δ) = (a,ab)
    return {
        "special_lhs_key": bf_key(mD),                   # ((aa,),ε,())
        "special_rhs_key": bf_key(A),                    # ((a,),ε,())
        "special_is_quotient": bf_key(mD) != bf_key(A),
        "frobenius_lhs_key": bf_key(froL),               # ((ab,ab),ε,{0,1})
        "frobenius_rhs_key": bf_key(froR),               # ((a,ab),ε,{0,1})
        "frobenius_is_quotient": bf_key(froL) != bf_key(froR),
        "braid_trivial": (braid_nf_key(len(froL[0]), froL[1])
                          == braid_nf_key(len(froR[0]), froR[1])
                          == ("1",)),
    }


def distributivity_characterization() -> dict:
    """Return the historical, unsafe cross-arity word-spelling diagnostic.

    The eq. 30 crossing ``σ₁ ↦ σ₀`` lives at the copy-resolved TENSOR layer
    (work-28's :func:`apoly.bfrob.eq30_rhs_tensor`); measuring its ``b₁``
    requires the BF-polynomial (formal-sum) layer where ``m_+`` lives and
    where distributivity is a same-arity crossing-introducing move.  This
    The sigma1-to-sigma0 output does not descend to braid equivalence and is
    not a morphism invariant.
    """
    from .bfrob import (eq30_stage1, eq30_rhs_tensor, eq30_lhs_tensor,
                         eq30_descent, eq30_crossing_observable)
    return {
        "stage1_key": bf_key(eq30_stage1()),            # σ₁ ∈ B₄
        "rhs_tensor_key": bf_key(eq30_rhs_tensor()),    # σ₀ ∈ B₂ (descended)
        "lhs_tensor_key": bf_key(eq30_lhs_tensor()),    # ε (single strand)
        "descent": eq30_descent(),                       # (('1','s1'), ('s',))
        "observable": eq30_crossing_observable(),
        "sequel": ("the BF-polynomial (formal-sum) distributivity Squier "
                   "complex: 0-cells = BF-polys, 1-cells = the distributivity "
                   "rewrite (crossing-introducing: LHS ε, RHS σ₀), 2-cells = "
                   "the joinability diamonds.  b₁ > 0 predicted at the "
                   "copy-resolved layer (the σ₀ inter-summand cycle unfilled) "
                   "vs b₁ = 0 at the value layer (work-19).  Requires the "
                   "oriented Rewrite machinery of work-13–24 lifted to "
                   "BF-polynomials — a work-13-scale lift."),
    }


def coherence_classification() -> dict:
    """Historical labels for finite word-table matrix diagnostics.

    The function name is retained for compatibility; the returned partition
    is not a categorical or homotopy classification.
    """
    return {
        "b1_cycles": {
            "coassociativity": "a cycle in the declared word matrix",
            "counit": "a cycle in the declared word matrix",
            "yang_baxter": "a fixed-arity hexagon in the declared matrix",
            "far_commute": "a fixed-arity square in the declared matrix",
            "rii": "a fixed-arity bigon in the declared matrix",
        },
        "pi0_quotients": {
            "cocommutativity": "c∘Δ = Δ — σ₀ vs ε; Hom(A,A²)=ℤ→1 (work-28 i)",
            "special": "m_×∘Δ = id — (aa) vs (a); word quotient",
            "frobenius": "Δ∘m_× = (m_×⊗id)(id⊗Δ) — (ab,ab) vs (a,ab); quotient",
            "distributivity": "eq. 30 — σ₁↦σ₀ at the tensor layer; the "
                              "work-13-scale BF-poly sequel (work-28 ii)",
        },
        "where_braid_lives": (
            "historical word-matrix partition only; unsafe arity maps prevent "
            "an intrinsic braid, pi0, H1, or coherence interpretation"
        ),
    }


# ---- seeds --------------------------------------------------------------

def _seed_a():
    return bf_identity("a")


def _seed_a3_siblings():
    A = bf_identity("a")
    return bf_delta(bf_delta(A, 0), 0)                  # three Δ-siblings


BFSQUIER_SEEDS = [
    ("A (single strand)", _seed_a),
    ("A³ (three Δ-siblings)", _seed_a3_siblings),
]
