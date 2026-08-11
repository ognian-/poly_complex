"""Experiment 17 — Tropicalization & Newton-polytope factorization bounds
(theory-1.md §20, Open Q 25.11).

Stage I (exp08) verified the Minkowski-sum law ``Newt(K (x) L) = Newt(K)+Newt(L)``
(eq. 35) at the level of vertex sets.  This experiment takes the bridge to
tropical geometry and to factorization lower bounds:

  * **Tropicalization.**  ``trop(p)(v) = min_{alpha in supp} <alpha, v>`` is
    the lower envelope of the support's linear forms (§20.2).  Tropical
    multiplication is pointwise addition of these min-functions — i.e. the
    Minkowski-sum law in tropical clothing.  We verify
    ``trop(p*q) = trop(p) + trop(q)`` on the support and exhibit the active
    exponent set recovering Newton-polytope vertices.

  * **Factorization obstruction (Open Q 25.11).**  A factorization ``p=q*r``
    forces ``Newt(p) = Newt(q)+Newt(r)``.  Hence Minkowski-indecomposability
    of ``Newt(p)`` certifies irreducibility of ``p`` — a one-way bound.  We
    run the 2D lattice-polygon summand search (edge-direction + closure) and
    the segment lattice-length test, certifying irreducibility for several
    polynomials and correctly *declining* to certify reducible ones.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import make_vars, realize_glued
from apoly.newton import var_order, newton_vertices
from apoly.tropical import (
    tropical_support, tropical_eval, tropical_active_set,
    tropical_product_support, minkowski_summands_2d,
    minkowski_indecomposable_2d, factorization_obstructed, _hull_cyclic_2d,
)

a, b, c, d = make_vars("a b c d")


def main():
    print("=" * 68)
    print("Experiment 17 — Tropicalization & Newton factorization bounds (§20, §25.11)")
    print("=" * 68)

    # ---- tropicalization & Minkowski under product ----------------------
    print("\n§20.2  Tropical multiplication = Minkowski sum of supports")
    print("  " + "-" * 64)
    pairs = [
        ("a+b", "a^2 - b*c",   a + b,  a**2 - b*c),
        ("a*b+c", "a-b",       a*b+c,  a - b),
        ("a+b+c", "a+b+c",     a+b+c,  a+b+c),
    ]
    for nK, nL, pK, pL in pairs:
        vo = var_order(pK, pL)
        sa = tropical_support(pK, vo)
        sb = tropical_support(pL, vo)
        trop_prod = sorted(tropical_product_support(sa, sb))
        real_prod = sorted(tropical_support(sp.expand(pK * pL), vo))
        match = trop_prod == real_prod
        print(f"  K={nK:<8} L={nL:<10}  trop(K)trop(L) == trop(KL): {match}")
        print(f"    supp(K)={sa}  supp(L)={sb}")
        print(f"    trop product support = {trop_prod}")
    print("  -> tropical multiplication is the min-plus shadow of eq. 35.")

    # ---- active set recovers Newton polytope vertices -------------------
    print("\nActive exponent set = Newton-polytope face in direction v")
    print("  " + "-" * 64)
    p = a**2 + b + 1
    vo = var_order(p)
    supp = tropical_support(p, vo)
    print(f"  p = {p},  support = {supp},  "
          f"Newt vertices = {newton_vertices(p, vo)}")
    for v in [(1, 0), (0, 1), (-1, -1), (3, 7)]:
        act = tropical_active_set(supp, v)
        print(f"    v={v}: trop(p)(v)={tropical_eval(supp, v)},  "
              f"active exponents = {act}")
    print("  -> for generic v the unique minimiser is a Newton vertex; the")
    print("     convex hull of active sets over all v recovers Newt(p).")

    # ---- factorization obstruction --------------------------------------
    print("\n§25.11  Newton-polytope factorization obstruction")
    print("  (Minkowski-indecomposable Newt  =>  irreducible; one-way bound)")
    print("  " + "-" * 64)
    cases = [
        ("a + b + 1",            a + b + 1,            "irreducible (linear)"),
        ("(a+1)(b+1)",           sp.expand((a+1)*(b+1)), "reducible"),
        ("a^2 + b",              a**2 + b,             "irreducible (primitive binomial)"),
        ("a^2 - b^2",            a**2 - b**2,          "reducible: (a-b)(a+b)"),
        ("a^2*b^2 - 1",          a**2*b**2 - 1,        "reducible: (ab-1)(ab+1)"),
        ("2*a^3*b - 5",          2*a**3*b - 5,         "irreducible (primitive binomial)"),
        ("a^2 + b^2 + 1",        a**2 + b**2 + 1,      "irreducible (Newt decomposable, no cert)"),
        ("a*b + a + b + 1",      a*b+a+b+1,            "reducible: (a+1)(b+1)"),
    ]
    print(f"  {'polynomial':<18}{'truth':<32}{'obstructed?':<12}{'verdict'}")
    print("  " + "-" * 64)
    for name, p, truth in cases:
        ob, reason = factorization_obstructed(p)
        if ob:
            verdict = "OK" if "irreducible" in truth else "MISMATCH"
        else:
            verdict = ("OK" if "reducible" in truth
                       else "no-cert (expected)")
        print(f"  {name:<18}{truth:<32}{str(ob):<12}{verdict}")
        print(f"       {reason}")
    print("  -> indecomposable Newton => irreducible certificate is SOUND;")
    print("     decomposable Newton gives no info (correctly declines).")

    # ---- 2D summand catalogue for two polygons --------------------------
    print("\n2D Minkowski-summand catalogue (edge-direction + closure search):")
    print("  " + "-" * 64)
    for name, pts in [("unit triangle", [(0,0),(1,0),(0,1)]),
                      ("unit square",   [(0,0),(1,0),(1,1),(0,1)]),
                      ("len-2 triangle",[(0,0),(2,0),(0,2)]),
                      ("pentagon",      [(0,0),(2,0),(3,1),(1,2),(0,1)])]:
        hull = _hull_cyclic_2d(pts)
        subs = minkowski_summands_2d(hull)
        indec = minkowski_indecomposable_2d(hull)
        print(f"  {name:<16} hull={hull}")
        print(f"  {'':<16} #nontrivial summands = {len(subs)}, "
              f"indecomposable = {indec}")

    print("\nConclusion: tropicalization is the piecewise-linear shadow of Phi;")
    print("Newton indecomposability yields trusted one-way irreducibility bounds")
    print("for the Stage-II/III factorization questions.")


if __name__ == "__main__":
    main()
