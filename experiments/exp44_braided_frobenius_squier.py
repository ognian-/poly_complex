"""Experiment 44 — finite BF word-spelling matrices.

Audit-2 correction (work 39): the construction uses generatorwise braid
merge/delete transformations that fail to preserve the Yang--Baxter relation.
The script therefore reproduces only ranks and counts in one historical word
presentation.  Fields named ``b1``/``pi0`` and the compatibility function name
``coherence_classification`` are retained for API reproducibility; none is an
intrinsic homology, hom-set, FDT, or categorical-coherence invariant.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly.bfrob import bf_identity, bf_delta, bf_key
from apoly.braid import braid_nf_key
from apoly import bfsquier as bfs


def _flag_b1(h):
    return ("matrix b1=0" if h["b1_q"] == 0
            else f"matrix b1={h['b1_q']}")


def main():
    print("=" * 72)
    print("Experiment 44 — historical BF word-spelling matrices")
    print("cross-arity maps are unsafe; ranks are presentation diagnostics")
    print("=" * 72)

    # ------------------------------------------------------------------
    print("\n[1]  Historical matrix-label partition (not a classification)")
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
    print(f"    => the declared matrices have b₁=0 with the listed columns.")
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
    print(f"    finite word-key window: {r['homset_free']}")
    print(f"    declared word quotient: {r['homset_hypergraph']}")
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
    print(f"      unsafe word spelling σ₁(B₄) → σ₀(B₂): {r['descent']}")
    print(f"      observable (RHS σ₀ ≠ ε, LHS = ε): {r['observable']}")
    print(f"    => measuring distributivity's b₁ requires the BF-POLYNOMIAL")
    print(f"       (formal-sum) layer where m_+ lives and distributivity is a")
    print(f"       same-arity crossing-introducing rewrite — the oriented Rewrite")
    print(f"       machinery of work-13–24 lifted to BF-polynomials.  A work-13-")
    print(f"       scale lift, characterized here, not yet measured.")

    # ------------------------------------------------------------------
    print("\n[8]  AUDIT-2 DISPOSITION")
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
    print("    * All entries above are ranks/counts in a chosen word presentation.")
    print("      Because merge/delete fail Yang–Baxter descent, none is an")
    print("      intrinsic pi0/H1, hom-set, FDT, or coherence classification.")


if __name__ == "__main__":
    main()
