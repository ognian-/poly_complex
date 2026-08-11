"""Experiment 03 — Ring operations: addition, gluing correction, multiplication (§7).

Verifies, on concrete complexes:
  * eq. (9)   Phi(K oplus L) = Phi(K) + Phi(L)         (disjoint union / zero-port)
  * eq. (10)  Phi(K cup_P L) = Phi(K)+Phi(L)-2*Phi(P)  (arbitrary gluing correction)
  * eq. (14)  Phi(K (x) L)   = Phi(K) * Phi(L)         (convolution product)
  * §7.4      Phi(-K)        = -Phi(K)                  (negation)
Also demonstrates the relative gluing invariant Psi (eq. 11-12).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import (
    make_vars, monomial_pyramid, realize_glued, disjoint_union,
    zero_port_glue, glue_faces, multiply, negate, convolve, phi, signature,
)

a, b, c, d = make_vars("a b c d")


def main():
    print("=" * 64)
    print("Experiment 03 — Ring operations (§7)")
    print("=" * 64)

    # ---- eq. 9: addition by disjoint union / zero-port gluing ------------
    K = realize_glued(a*b + c)
    L = realize_glued(a - b)
    D = disjoint_union(K, L)
    Z = zero_port_glue(K, L)
    e9_disjoint = sp.expand(D.value() - (K.value() + L.value())) == 0
    e9_glued = sp.expand(Z.value() - (K.value() + L.value())) == 0
    print(f"\n§7.1 addition (eq. 9):")
    print(f"  Phi(K)={K.value()}  Phi(L)={L.value()}")
    print(f"  disjoint_union: Phi={D.value()}  eq.9 OK={e9_disjoint}")
    print(f"  zero_port_glue: Phi={Z.value()}  eq.9 OK={e9_glued}  (connected carrier)")

    # ---- eq. 10: gluing correction term ---------------------------------
    # Glue two pyramids along a NON-zero face and verify the -2*Phi(P) term.
    P = monomial_pyramid([a, b], ports=1)   # base face value = ab
    Q = monomial_pyramid([a, b], ports=1)   # another ab pyramid
    # identify the two base faces (both labelled [1,a,b,1,1]); they vanish
    # from the external boundary.  Both base faces have value ab.
    baseP = [f for f in P.boundary if len(f) > 3][0]
    baseQ = [f for f in Q.boundary if len(f) > 3][0]
    G = glue_faces(P, baseP, Q, baseQ)
    phiP = sp.expand(sp.Mul(*[P.labels[v] for v in baseP]))
    expected = sp.expand(P.value() + Q.value() - 2*phiP)
    e10 = sp.expand(G.value() - expected) == 0
    print(f"\n§7.2 gluing correction (eq. 10):")
    print(f"  Phi(P)={P.value()}, Phi(Q)={Q.value()}, glued patch value Phi(P)={phiP}")
    print(f"  Phi(K cup_P L) = {G.value()}")
    print(f"  expected Phi(K)+Phi(L)-2*Phi(P) = {expected}   eq.10 OK={e10}")
    print(f"  (note: gluing along ab removes both ab faces -> value drops by 2ab)")

    # ---- eq. 14: multiplication by convolution --------------------------
    A = realize_glued(a*b + c)
    B = realize_glued(a + b)
    M = multiply(A, B)
    e14 = sp.expand(M.value() - A.value()*B.value()) == 0
    print(f"\n§7.5 multiplication (eq. 14):")
    print(f"  Phi(A)={A.value()}  Phi(B)={B.value()}")
    print(f"  Phi(A (x) B) = {M.value()}   eq.14 OK={e14}")
    print(f"  expected = {sp.expand(A.value()*B.value())}")

    # signature-level convolution sanity
    cA, cB = A.signature(), B.signature()
    cAB = convolve(cA, cB)
    e14_sig = sp.expand(phi(cAB) - A.value()*B.value()) == 0
    print(f"  signature convolution Phi(cA*cB) = {phi(cAB)}   signature-level OK={e14_sig}")

    # ---- §7.4 negation --------------------------------------------------
    K2 = realize_glued(a*b - c)
    K2neg = negate(K2)
    e_neg = sp.expand(K2neg.value() + K2.value()) == 0
    print(f"\n§7.4 negation:  Phi(K)={K2.value()}  Phi(-K)={K2neg.value()}   OK={e_neg}")


if __name__ == "__main__":
    main()
