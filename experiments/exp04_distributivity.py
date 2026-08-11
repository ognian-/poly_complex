"""Experiment 04 — Distributivity and the loss of syntax (§8).

Shows Phi(A (x) (B oplus C)) = Phi((A (x) B) oplus (A (x) C)) (eq. 16) on
concrete complexes, and measures how the two sides differ as raw complexes
even though they evaluate to the same polynomial: the factored form a(b+c)
and the expanded form ab+ac have different *circuit* structure but, in the
face-sum semantics, the SAME minimal active-face count.

Also demonstrates Proposition 4.1's caveat: active-face count is optimal for
the EXPANDED form; factorization cannot reduce it.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import (
    make_vars, realize_glued, disjoint_union, multiply, coeff_l1_norm,
)

a, b, c = make_vars("a b c")


def main():
    print("=" * 64)
    print("Experiment 04 — Distributivity & loss of syntax (§8)")
    print("=" * 64)

    A = realize_glued(a)
    BC = realize_glued(b + c)
    AB = realize_glued(a*b)
    AC = realize_glued(a*c)

    LHS = multiply(A, BC)                       # a (x) (b+c)
    RHS = disjoint_union(AB, AC)                # (a (x) b) oplus (a (x) c)

    print(f"\n  LHS  = A (x) (B oplus C)   realizes a*(b+c)")
    print(f"  RHS  = (A (x) B) oplus (A (x) C)   realizes ab + ac")
    print(f"  Phi(LHS) = {LHS.value()}")
    print(f"  Phi(RHS) = {RHS.value()}")
    eq16 = sp.expand(LHS.value() - RHS.value()) == 0
    print(f"  eq.16 holds (same polynomial): {eq16}")

    print(f"\n  But as RAW complexes the two sides are structurally different:")
    print(f"    LHS: verts={LHS.num_vertices()} boundary_faces={LHS.num_boundary_faces()} active={LHS.num_active_faces()}")
    print(f"    RHS: verts={RHS.num_vertices()} boundary_faces={RHS.num_boundary_faces()} active={RHS.num_active_faces()}")

    print(f"\n  Proposition 4.1 caveat (§8.1): the face-sum invariant forgets")
    print(f"  factorization.  Both sides have active-face count =")
    print(f"    |a(b+c)|_coeff,1 = |ab+ac|_coeff,1 = {coeff_l1_norm(sp.expand(a*(b+c)))}")
    print(f"  which is the expanded-normal-form minimum.  Compression of")
    print(f"  a(b+c) below 2 active faces is impossible in this semantics.")
    print(f"  -> A separate circuit layer is required to represent factorization.")


if __name__ == "__main__":
    main()
