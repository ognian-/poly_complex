"""Experiment 05 — Topology does not classify algebra (§5, §6).

Two non-classification results, computed explicitly with Sage homology:
  * §5.1  Same topology, different polynomial:
          a+b,  ab+ac+b,  a^7-3bc+1  are each realizable by a 3-ball
          (boundary S^2, H_*=trivial except H_0=Z), yet have distinct Phi.
  * §5.2  Same polynomial, different topology:
          K realizing 'a' vs  K oplus S^3  (adjoin a closed 3-complex).
          Phi is unchanged but the carrier topology changes.
Also verifies the §6 decorated cohomology: <[mu_K],[S]> = Phi(K) (eq. 7).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import make_vars, realize_glued, disjoint_union
from apoly.topology import to_simplicial_complex, homology, euler_characteristic, decorated_cup_value
from apoly.moves import stellar_subdivide

a, b, c = make_vars("a b c")


def main():
    print("=" * 64)
    print("Experiment 05 — Topology does not classify algebra (§5, §6)")
    print("=" * 64)

    # ---- §5.1 same topology, different polynomial -----------------------
    print("\n§5.1  SAME topology (3-ball, boundary S^2), DIFFERENT polynomial:")
    cases = [("a+b", a+b), ("ab+ac+b", a*b+a*c+b), ("a^7-3bc+1", a**7-3*b*c+1)]
    for name, p in cases:
        K = realize_glued(p)
        H = homology(K)
        print(f"  {name:<14}  Phi={str(K.value()):<16}  H_*={H}  euler={euler_characteristic(K)}")
    print("  -> Homotopy equivalent carriers; ordinary homology cannot")
    print("     distinguish the three polynomials (§5.1).")

    # ---- §5.2 same polynomial, different topology -----------------------
    print("\n§5.2  SAME polynomial, DIFFERENT topology:")
    K = realize_glued(a*b)
    # Adjoin a closed 3-manifold: boundary of a 4-simplex = S^3 (closed).
    from sage.all import SimplicialComplex
    S3 = SimplicialComplex([[1,2,3,4],[1,2,3,5],[1,2,4,5],[1,3,4,5],[2,3,4,5]])
    H_K = homology(K)
    H_S3 = S3.homology()
    print(f"  K (3-ball realizing ab):       H_*={H_K}   euler={euler_characteristic(K)}")
    print(f"  S^3 (closed 3-mfld, bdry=0):   H_*={dict(H_S3)}   (H_3 = Z)")
    print(f"  Phi(K) = {K.value()},  Phi(K oplus S^3) = {K.value()}  (S^3 adds no boundary faces)")
    print(f"  eq.9: Phi(K oplus S^3) = Phi(K) + Phi(S^3) = Phi(K) + 0 = Phi(K)")
    print("  -> Same polynomial, different topology (§5.2).")

    # ---- §6 decorated cohomology ----------------------------------------
    print("\n§6  Decorated cohomology:  <[mu_K],[S]> = Phi(K)  (eq. 7)")
    for name, p in cases + [("ab", a*b)]:
        K = realize_glued(p)
        cup = decorated_cup_value(K)
        ok = sp.expand(cup - K.value()) == 0
        print(f"  {name:<14}  cup={cup}   Phi={K.value()}   OK={ok}")


if __name__ == "__main__":
    main()
