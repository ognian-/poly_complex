"""Experiment 12 — Active-face vs circuit-size separation (§8.1, §25.5).

The face-sum invariant forgets factorization.  We make this quantitative:

  * For p_n = (a + b + c)^n measure:
      - active-face minimum  = |p_n|_{coeff,1}   (Prop 4.1, exponential)
      - arithmetic-circuit size of the FACTORED form  (polynomial)
    The exponential-vs-polynomial gap is the concrete content of §8.1 and
    motivates the separate circuit layer.

  * Correction-complex scaling (§11.3): when a stellar subdivision of a
    degree-d face creates a defect polynomial D, the correction complex must
    realize D and costs |D|_{coeff,1} active faces.  Measure how this cost
    grows with the face degree — the 'geometric growth' drawback of §11.3.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import make_vars, coeff_l1_norm, realize_glued, monomial_pyramid
from apoly.moves import stellar_defect

a, b, c, d, e, f = make_vars("a b c d e f")


def circuit_size(expr):
    """A simple arithmetic-circuit size proxy: number of + and * nodes in
    the (un-expanded) sympy expression tree.  A factored form scores far
    smaller than its expanded counterpart."""
    n = 0
    for node in sp.preorder_traversal(expr):
        if node.is_Add or node.is_Mul:
            n += 1
    return n


def main():
    print("=" * 64)
    print("Experiment 12 — Active-face vs circuit-size separation (§8.1, §25.5)")
    print("=" * 64)

    # ---- separation: expanded active faces vs factored circuit -----------
    print("\n  p_n = (a+b+c)^n")
    print(f"  {'n':>3} | {'|p_n|_coeff,1 (active faces)':>26} | {'circuit size (factored)':>22} | {'circuit size (expanded)':>22}")
    print("  " + "-" * 84)
    base = a + b + c
    factored = sp.Integer(1)
    for n in range(1, 7):
        factored = factored * base
        expanded = sp.expand(factored)
        af = int(coeff_l1_norm(expanded))
        cs_fact = circuit_size(factored)
        cs_exp = circuit_size(expanded)
        print(f"  {n:>3} | {af:>26} | {cs_fact:>22} | {cs_exp:>22}")

    print("\n  Active-face minimum grows as 3^n ( multinomial expansion ).")
    print("  The FACTORED circuit stays O(n): one add of 3 inputs, then n")
    print("  chained multiplies.  Compression by factorization is impossible")
    print("  in the face-sum layer (Prop 4.1) but trivial in a circuit layer")
    print("  -> the separation that motivates Stage III (§8.1, §18).")

    # ---- correction-complex cost vs defect degree (§11.3) ---------------
    print("\n  §11.3  Correction-complex cost vs stellar-subdivision defect:")
    print("  Stellar-subdivide a degree-d face with t=1; the defect polynomial")
    print("  D = m(F) - sum m(child); correcting costs |D|_{coeff,1} active faces.")
    print(f"  {'face':<10} | {'defect D':<34} | {'|D|_coeff,1':>12}")
    print("  " + "-" * 64)
    faces = [(("a",), "a"),
             (("a", "b"), "ab"),
             (("a", "b", "c"), "abc"),
             (("a", "b", "c", "d"), "abcd"),
             (("a", "b", "c", "d", "e"), "abcde"),
             (("a", "b", "c", "d", "e", "f"), "abcdef")]
    for vars_t, name in faces:
        vs = make_vars(" ".join(vars_t))
        K = monomial_pyramid(list(vs), ports=1)
        base_idx = K.boundary.index([f for f in K.boundary if len(f) > 3][0])
        D = stellar_defect(K, base_idx, 1)
        cost = int(coeff_l1_norm(D))
        print(f"  {name:<10} | {str(D):<34} | {cost:>12}")

    print("\n  The correction cost grows roughly linearly in the face degree d")
    print("  (a stellar fan of an n-gon creates ~n nonzero lower-degree terms).")
    print("  This is the geometric-growth drawback of §11.3 in numbers:")
    print("  a cheap re-triangulation may demand a large correction complex.")


if __name__ == "__main__":
    main()
