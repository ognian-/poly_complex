"""Experiment 15 — The three §11 remedies in action (Stage II).

Stage I (exp06, exp07) showed ordinary stellar/barycentric subdivision has
nonzero defect (§10) and that no face-sum local move re-triangulates an
active variable-carrying region.  theory-1.md §11 offers three remedies;
this experiment implements each as a first-class operation on the weighted
macroface object (``apoly.macro``) and verifies soundness:

  §11.1  *Semantic macrofaces.*  Barycentric subdivision of the TRIANGULATION
         leaves the semantic faces and their weights untouched -> Phi unchanged.
         (The arithmetic lives on the coarse complex; the mesh is free.)

  §11.2  *Independent face weights.*  A face of weight mu(F) may be split into
         children of arbitrary weights summing to mu(F) (eq. 22).  The
         cohomological "transfer" view: weights are NOT recomputed from new
         vertices.

  §11.3  *Correction complexes.*  Any subdivision defect D can be absorbed by
         attaching a face/complex of weight D, restoring Phi exactly.

Each operation is provably sound (preserves Phi); we check it on concrete
polyhedra and quantify the §11.3 geometric cost (vertices / active faces the
correction demands when realized back at Stage I).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import make_vars, realize_glued, monomial_pyramid, coeff_l1_norm
from apoly.moves import stellar_defect
from apoly.macro import (
    from_arith, barycentric_subdivide_triangulation,
    split_face_weighted, merge_faces, add_zero_scaffolding,
    attach_correction, realize_weighted,
)

a, b, c, d = make_vars("a b c d")


def main():
    print("=" * 68)
    print("Experiment 15 — The three §11 remedies (Stage II)")
    print("=" * 68)

    # ---- §11.1  semantic macrofaces: triangulation subdivision is free ----
    print("\n§11.1  Semantic macrofaces — triangulation refinement is free")
    print("  " + "-" * 64)
    K = realize_glued(a * b + a * c + b)            # the §1.4 example
    W = from_arith(K)
    print(f"  K realizes a*b + a*c + b : Phi = {W.value()}")
    print(f"  lifted to WeightedComplex: {len(W.faces)} semantic faces, "
          f"{W.num_active()} active")
    W2 = barycentric_subdivide_triangulation(W)
    n_tri = sum(len(f.triangulation) for f in W2.faces)
    print(f"  after barycentric subdivision of every face's triangulation:")
    print(f"    semantic faces still {len(W2.faces)}, weights untouched, "
          f"triangles in T now {n_tri}")
    print(f"    Phi = {W2.value()}   preserved: "
          f"{sp.expand(W2.value() - W.value()) == 0}")
    print("  -> the arithmetic lives on the coarse complex S; the mesh T is")
    print("     free to refine.  This is exactly the §11.1 prescription and")
    print("     evades the §10 subdivision defect altogether.")

    # ---- §11.2  independent face weights (eq. 22) -----------------------
    print("\n§11.2  Independent face weights — arbitrary weighted splits")
    print("  " + "-" * 64)
    Kp = monomial_pyramid([a, b], ports=2)          # one face of weight ab
    Wp = from_arith(Kp)
    print(f"  pyramid(ab): Phi = {Wp.value()}, active = {Wp.num_active()}")
    # an INVALID split: a+b != ab  -> conservation law (eq. 22) rejects it
    try:
        split_face_weighted(Wp, 0, [a, b])
        print("  ERROR: invalid split a+b (!= ab) was accepted")
    except ValueError:
        print(f"  invalid split {{a, b}} (sum a+b != ab) correctly REJECTED "
              f"— eq. 22 enforced.")
    # a VALID weighted split: ab -> {ab, 0} (one child keeps the weight)
    Wp3 = split_face_weighted(Wp, 0, [a * b, 0])
    print(f"  valid split ab -> {{ab, 0}}:             Phi = {Wp3.value()}, "
          f"active = {Wp3.num_active()}")
    # an arbitrary-polynomial valid split: ab -> {a, b} is invalid, but
    # ab -> {(a*b - a), a} is valid (weights need not be vertex products).
    Wp4 = split_face_weighted(Wp, 0, [a * b - a, a])
    print(f"  arbitrary split ab -> {{ab-a, a}}:        Phi = {Wp4.value()}, "
          f"active = {Wp4.num_active()}  (weights are free polynomials)")
    # merge back
    Wp5 = merge_faces(Wp4, 0, 1)
    print(f"  merge them back:                       Phi = {Wp5.value()}, "
          f"active = {Wp5.num_active()}")
    print("  -> weights are free polynomial data (not vertex products); the")
    print("     only constraint is the conservation law eq. 22.")

    # ---- §11.3  correction complexes ------------------------------------
    print("\n§11.3  Correction complexes absorb any subdivision defect")
    print("  " + "-" * 64)
    print("  Stellar-subdivide the ab face of pyramid(ab) with t=1;")
    print("  the defect D = m(F) - sum m(child) is exactly compensated by")
    print("  attaching a face of weight D.")
    base = monomial_pyramid([a, b], ports=1)
    big_face_idx = next(i for i, f in enumerate(base.boundary) if len(f) > 3)
    D = stellar_defect(base, big_face_idx, 1)
    print(f"  defect D = {D}    |D|_coeff,1 = {coeff_l1_norm(D)}")
    Wc = from_arith(base)
    print(f"  before: Phi = {Wc.value()}")
    # simulate the subdivision's effect: replace the ab face's weight by
    #   (ab - D)  = sum of child monomials  (= ab - (-a-b-2) = ab+a+b+2)
    Wc_sim = Wc.copy()
    Wc_sim.faces[big_face_idx].weight = sp.expand(a * b - D)
    print(f"  after stellar subdiv (simulated at weight level): "
          f"Phi = {Wc_sim.value()}")
    Wc_fixed = attach_correction(Wc_sim, D)
    print(f"  after attaching correction of weight D:            "
          f"Phi = {Wc_fixed.value()}   "
          f"restored: {sp.expand(Wc_fixed.value() - a * b) == 0}")
    # quantify geometric cost of the correction when realized at Stage I
    corr_K = realize_glued(D)
    print(f"  geometric cost of realizing D at Stage I: "
          f"verts={corr_K.num_vertices()} faces={corr_K.num_boundary_faces()} "
          f"active={corr_K.num_active_faces()}  (cf. exp06)")

    # ---- correction cost vs defect degree (cf. exp12) -------------------
    print("\n  §11.3 correction-complex cost vs stellar-subdivision degree")
    print("  " + "-" * 64)
    print(f"  {'face':<8} | {'defect D':<32} | {'|D|_coeff,1':>11} | "
          f"{'corr. verts':>11} | {'corr. active':>12}")
    print("  " + "-" * 64)
    for vs, name in [(("a", "b"), "ab"), (("a", "b", "c"), "abc"),
                     (("a", "b", "c", "d"), "abcd")]:
        vsy = make_vars(" ".join(vs))
        Kf = monomial_pyramid(list(vsy), ports=1)
        fidx = next(i for i, f in enumerate(Kf.boundary) if len(f) > 3)
        Df = stellar_defect(Kf, fidx, 1)
        cost = int(coeff_l1_norm(Df))
        rK = realize_glued(Df)
        print(f"  {name:<8} | {str(Df):<32} | {cost:>11} | "
              f"{rK.num_vertices():>11} | {rK.num_active_faces():>12}")
    print("  (correction cost grows ~linearly in the face degree d —")
    print("   the 'geometric growth' caveat of §11.3, consistent with exp12.)")


if __name__ == "__main__":
    main()
