"""Experiment 44 — the braided-Frobenius Squier complex: locating the braid
obstructions homologically (theory-1.md §14, §16, §18.4 eq. 30, §25.10;
audit-1.md §7(5); the characterized sequel to work-28 / exp43, executing its
§10 named "single highest-leverage next move").

work-28 (exp43) made the eq. 30 crossing *observable* and distinguished the two
crossings (cocommutativity vs distributivity) with their killing mechanisms.
Its §10 named the **braided-Frobenius Squier complex** as the single
highest-leverage sequel — the homological measurement (``b₁``) at the
copy-resolved morphism layer — and was explicit that this is a work-13-scale
lift.  This experiment delivers the *tractable core*: it builds the
braided-Frobenius **Cayley-Squier 2-complex** on the copy/comonoid generators
(``Δ, ε, m_×, σ``) and measures ``b₁``, locating each coherence relation as
either a genuine ``b₁`` (cycle-filling) 2-cell or a ``π₀`` (hom-set / quotient)
feature.

The central refinement of work-28
---------------------------------
work-28's §10 phrasing — "``b₁ > 0`` at the morphism layer, vs ``b₁ = 0`` at the
value layer" — is, on careful homological inspection, **imprecise for the
cocommutativity crossing**.  The precise statement this experiment establishes:

  * a braided-Frobenius relation contributes to ``b₁`` **iff** its two sides
    evaluate to the SAME bf_key via DIFFERENT generator paths (a 1-cycle the
    relation fills).  This holds for **coassociativity**, the **counit law**,
    and the **braid relations** (Yang-Baxter, R-II).
  * a relation whose two sides evaluate to DIFFERENT bf_keys is a **quotient**:
    its obstruction is the **hom-set cardinality** (``π₀``), NOT ``b₁``.  This
    holds for **cocommutativity** (``c∘Δ = σ₀`` vs ``Δ = ε``), the **special
    law**, and the **Frobenius law**.

So work-28's **cocommutativity crossing (i)** is a ``π₀`` feature of
``Hom(A, A²)`` (``≅ B₂ ≅ ℤ`` free, singleton under the hypergraph quotient),
**not a ``b₁`` cycle**.  The genuine ``b₁`` braid obstruction is Yang-Baxter.

Headline results (this experiment)
----------------------------------
  (A) COASSOCIATIVITY is a genuine ``b₁`` cycle: ``b₁ = 1`` (the two ``Δ``-paths
      ``A²→A³`` form an unfilled bigon) → ``b₁ = 0`` with the coassoc 2-cell.
  (A′) the COUNIT law likewise: ``b₁ = 2`` → ``b₁ = 0`` with the counit cells.
  (B) YANG-BAXTER is the braid ``b₁`` obstruction, re-verified in the BF
      setting: ``b₁ > 0`` (growing with radius) with YB withheld, ``b₁ = 0`` at
      every radius with YB+R-II attached — exactly work-26's finding, now on
      BF-monos carrying the sibling structure.
  (C) COCOMMUTATIVITY is a ``π₀`` feature: ``c∘Δ`` and ``Δ`` have different
      bf_keys (``('s',)`` vs ``('1',)``); ``Hom(A, A²) = ℤ`` free, ``1`` under
      the hypergraph quotient.  NOT ``b₁``.
  (D) the FROBENIUS / SPECIAL laws are ``π₀`` quotients with trivial braid
      (``ε`` both sides, work-28 Part D).
  (E) DISTRIBUTIVITY (eq. 30) is the characterized work-13-scale sequel: the
      ``σ₁↦σ₀`` crossing lives at the copy-resolved tensor layer; measuring its
      ``b₁`` requires the BF-polynomial (formal-sum) layer where ``m_+`` lives.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly.bfrob import bf_identity, bf_delta, bf_key
from apoly.braid import braid_nf_key
from apoly import bfsquier as bfs


def _flag_b1(h):
    return "b1=0 (coheres)" if h["b1_q"] == 0 else f"b1={h['b1_q']} (obstruction)"


def main():
    print("=" * 72)
    print("Experiment 44 — the braided-Frobenius Squier complex:")
    print("locating the braid obstructions homologically (§14, §25.10)")
    print("=" * 72)

    # ------------------------------------------------------------------
    print("\n[1]  The classification: b₁ cycle vs π₀ quotient")
    print("    " + "-" * 68)
    print("    A braided-Frobenius relation f=g contributes to b₁ IFF its two")
    print("    sides evaluate to the SAME bf_key via DIFFERENT paths (a 1-cycle")
    print("    the relation fills).  Otherwise it is a QUOTIENT (π₀ feature).")
    cls = bfs.coherence_classification()
    print("\n    b₁ cycles (the relation's 2-cell fills a 1-loop):")
    for k, v in cls["b1_cycles"].items():
        print(f"      {k:18} {v}")
    print("\n    π₀ quotients (the relation identifies distinct 0-cells):")
    for k, v in cls["pi0_quotients"].items():
        print(f"      {k:18} {v}")
    print(f"\n    => {cls['where_braid_lives']}")

    # ------------------------------------------------------------------
    print("\n[2]  (A) COASSOCIATIVITY is a genuine b₁ cycle")
    print("    " + "-" * 68)
    r = bfs.coassoc_measurement()
    wo, wy = r["without_coassoc"], r["with_coassoc"]
    print(f"    comonoid sub-complex {{A, A², A³}} with the Δ generator:")
    print(f"      V={wo['n_vertices']}  E={wo['n_edges']}  cycle_rank={wo['cycle_rank']}")
    print(f"      WITHOUT the coassoc 2-cell: {_flag_b1(wo)}")
    print(f"      WITH    the coassoc 2-cell: {_flag_b1(wy)}  ({wy['n_coassoc']} cell)")
    print(f"    => the two Δ-paths A²→A³ (Δ@0 and Δ@1) form a bigon that the")
    print(f"       coassociativity 2-cell fills.  Algebraic comonoid coherence")

    # ------------------------------------------------------------------
    print("\n[3]  (A′) the COUNIT law is a genuine b₁ cycle")
    print("    " + "-" * 68)
    r = bfs.counit_measurement()
    wo, wy = r["without_counit"], r["with_counit"]
    print(f"    comonoid sub-complex with Δ, ε:")
    print(f"      V={wo['n_vertices']}  E={wo['n_edges']}  cycle_rank={wo['cycle_rank']}")
    print(f"      WITHOUT the counit 2-cells: {_flag_b1(wo)}")
    print(f"      WITH    the counit 2-cells: {_flag_b1(wy)}  ({wy['n_counit']} cells)")
    print(f"    => the ε-bigon + the Δ/ε round-trips are filled by the counit")
    print(f"       law ((ε⊗id)Δ = id).  Genuine b₁ cycles (both sides reach the")
    print(f"       same bf_key).")

    # ------------------------------------------------------------------
    print("\n[4]  (B) YANG-BAXTER — the braid b₁ obstruction, re-verified in BF")
    print("    " + "-" * 68)
    A = bf_identity("a")
    A3 = bf_delta(bf_delta(A, 0), 0)                 # three Δ-siblings
    print(f"    seed: A³ = {A3}  (three Δ-siblings, B₃ ball of crossings)")
    print(f"    {'radius':>7}{'V':>6}{'E':>6}{'with YB':>10}{'no YB':>8}")
    for mc in (2, 3, 4):
        bfc_y = bfs.build_bf_complex([A3], which=("s",), max_crossings=mc)
        bfs.attach_cells(bfc_y, cells=("rii", "yb", "farcomm"))
        hy = bfs.bf_homology(bfc_y)
        bfc_n = bfs.build_bf_complex([A3], which=("s",), max_crossings=mc)
        bfs.attach_cells(bfc_n, cells=("rii",))      # R-II on, YB withheld
        hn = bfs.bf_homology(bfc_n)
        print(f"    {mc:>7}{hy['n_vertices']:>6}{hy['n_edges']:>6}"
              f"{hy['b1_q']:>10}{hn['b1_q']:>8}")
    print(f"    => with YB+R-II: b₁=0 at every radius (the braid relations cohere).")
    print(f"       with R-II only (YB withheld): b₁>0 growing — the Yang-Baxter")
    print(f"       hexagon is the unfilled 1-cycle.  This is work-26's finding,")
    print(f"       now re-verified on BF-monos carrying the sibling structure:")
    print(f"       the Frobenius copy introduces NO new braid b₁ obstruction.")

    # ------------------------------------------------------------------
    print("\n[5]  (C) COCOMMUTATIVITY is a π₀ feature, NOT b₁")
    print("    " + "-" * 68)
    r = bfs.cocommutativity_homset(max_power=5)
    print(f"    Δ(a)   bf_key braid = {r['delta_key'][1]}")
    print(f"    c∘Δ(a) bf_key braid = {r['cdelta_key'][1]}   (DIFFERENT -> quotient)")
    print(f"    the morphisms cᵏ∘Δ (k=0..5) have distinct Garside keys:")
    print(f"      {r['keys_c5_D']}")
    print(f"    |Hom(A, A²)| = {r['homset_free']} (free braided comonoid)")
    print(f"    |Hom(A, A²)| = {r['homset_hypergraph']} (hypergraph quotient c∘Δ = Δ)")
    print(f"    => cocommutativity is a π₀ / hom-set-cardinality obstruction,")
    print(f"       NOT a b₁ cycle.  This REFINES work-28's loose 'b₁>0 at the")
    print(f"       morphism layer': the cocommutativity crossing is detected by")
    print(f"       π₀, while the braid b₁ obstruction is Yang-Baxter (Part B).")

    # ------------------------------------------------------------------
    print("\n[6]  (D) FROBENIUS / SPECIAL laws — π₀ quotients, trivial braid")
    print("    " + "-" * 68)
    r = bfs.frobenius_special_quotient()
    print(f"    special m_×∘Δ = id:")
    print(f"      LHS key {r['special_lhs_key']}  vs  RHS key {r['special_rhs_key']}")
    print(f"      quotient (different bf_key): {r['special_is_quotient']}")
    print(f"    Frobenius Δ∘m_× = (m_×⊗id)(id⊗Δ):")
    print(f"      LHS key {r['frobenius_lhs_key']}  vs  RHS key {r['frobenius_rhs_key']}")
    print(f"      quotient (different bf_key): {r['frobenius_is_quotient']}")
    print(f"      braid trivial (ε both sides): {r['braid_trivial']}")
    print(f"    => purely algebraic identifications (work-28 Part D): they carry")
    print(f"       NO braid obstruction.  π₀ features, not b₁.")

    # ------------------------------------------------------------------
    print("\n[7]  (E) DISTRIBUTIVITY (eq. 30) — the characterized sequel")
    print("    " + "-" * 68)
    r = bfs.distributivity_characterization()
    print(f"    the eq. 30 crossing, made observable by work-28:")
    print(f"      stage-1 tensor (B₄): {r['stage1_key']}")
    print(f"      RHS tensor  (B₂):    {r['rhs_tensor_key']}   (descended σ₀)")
    print(f"      LHS tensor:           {r['lhs_tensor_key']}   (ε, single strand)")
    print(f"      descent σ₁(B₄) → σ₀(B₂): {r['descent']}")
    print(f"      observable (RHS σ₀ ≠ ε, LHS = ε): {r['observable']}")
    print(f"    => measuring distributivity's b₁ requires the BF-POLYNOMIAL")
    print(f"       (formal-sum) layer where m_+ lives and distributivity is a")
    print(f"       same-arity crossing-introducing rewrite — the oriented Rewrite")
    print(f"       machinery of work-13–24 lifted to BF-polynomials.  A work-13-")
    print(f"       scale lift, characterized here, not yet measured.")

    # ------------------------------------------------------------------
    print("\n[8]  SYNTHESIS — the precise homological picture")
    print("    " + "-" * 68)
    print("    * The braided-Frobenius Cayley-Squier 2-complex is built on")
    print("      BF-monos with labeled generator edges (Δ, ε, m_×, σ).")
    print("    * b₁ CYCLES (coherence the relation fills):")
    print("        - coassociativity (Δ⊗id)Δ=(id⊗Δ)Δ   [bigon, ε braid]")
    print("        - counit (ε⊗id)Δ=id=(id⊗ε)Δ          [bigon + round-trip]")
    print("        - Yang-Baxter σ_iσ_{i+1}σ_i=σ_{i+1}σ_iσ_{i+1}  [hexagon, braid]")
    print("        - far-commute, R-II                   [braid]")
    print("    * π₀ QUOTIENTS (the relation identifies 0-cells):")
    print("        - cocommutativity c∘Δ=Δ   [σ₀ vs ε; Hom(A,A²)=ℤ→1]  (work-28 i)")
    print("        - special m_×∘Δ=id        [word quotient, ε braid]")
    print("        - Frobenius Δ∘m_×=(m_×⊗id)(id⊗Δ)  [word quotient, ε braid]")
    print("        - distributivity eq. 30   [σ₁↦σ₀ at the tensor layer]  (work-28 ii)")
    print("    * the ONLY braid b₁ obstruction is Yang-Baxter (work-26).")
    print("      Cocommutativity is a braid π₀ feature.  Frobenius/special carry")
    print("      trivial braid.  Distributivity's braid b₁ is the sequel.")
    print("    * This refines work-28's 'b₁>0 at the morphism layer' into the")
    print("      precise statement: the two crossings of work-28 are homologically")
    print("      DISTINCT — cocommutativity is detected by π₀ (hom-set ℤ vs 1),")
    print("      and the braid b₁ obstruction is Yang-Baxter (not cocommutativity).")


if __name__ == "__main__":
    main()
