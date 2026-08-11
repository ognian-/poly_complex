"""Experiment 08 — Newton polytopes & signed measure (§20).

  * §20.1  The signature c_K is a signed atomic measure on the exponent
           lattice; Phi(K) is its generating function.
  * §20.2  eq. 35:  Newt(K (x) L) = Newt(K) + Newt(L)   (Minkowski sum)
           eq. 36:  Newt(K oplus L) subseteq conv(Newt(K) u Newt(L)),
                    with strict containment under coefficient cancellation.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import make_vars, realize_glued, disjoint_union, multiply
from apoly.newton import (
    newton_vertices, minkowski_sum, check_minkowski_multiplication,
    support_points, newton_of_expr, var_order, _convex_hull,
)

a, b, c, d = make_vars("a b c d")


def main():
    print("=" * 64)
    print("Experiment 08 — Newton polytopes & signed measure (§20)")
    print("=" * 64)

    # ---- §20.2 eq. 35: multiplication = Minkowski sum -------------------
    print("\n§20.2  eq. 35:  Newt(K (x) L) = Newt(K) + Newt(L)")
    print("    " + "-" * 56)
    pairs = [
        ("(a+b)", "(a^2 - b*c)",   a+b,   a**2 - b*c),
        ("(a*b+c)", "(a-b)",        a*b+c, a-b),
        ("(a+b+c)", "(a+b+c)",      a+b+c, a+b+c),
    ]
    for nK, nL, pK, pL in pairs:
        K = realize_glued(pK)
        L = realize_glued(pL)
        ok, Nprod, mink, vo = check_minkowski_multiplication(K, L)
        print(f"    K={nK:<10} L={nL:<12}  vars={[v.name for v in vo]}")
        print(f"        Newt(K) = {newton_vertices(pK, vo)}")
        print(f"        Newt(L) = {newton_vertices(pL, vo)}")
        print(f"        Newt(K*L)      = {sorted(set(Nprod))}")
        print(f"        Newt(K)+Newt(L)= {sorted(set(mink))}   eq.35 OK = {ok}")

    # ---- §20.2 eq. 36: addition can shrink (cancellation) ---------------
    print("\n§20.2  eq. 36:  Newt(K oplus L) subseteq conv(Newt(K) u Newt(L))")
    print("    Cancellation example: K = ab+c, L = -c  -> K+L = ab.")
    print("    " + "-" * 56)
    K = realize_glued(a*b + c)
    L = realize_glued(-c)            # negate via -p
    M = disjoint_union(K, L)
    vo = var_order(K.value(), L.value())
    NK = newton_vertices(K.value(), vo); NL = newton_vertices(L.value(), vo)
    NM = newton_vertices(M.value(), vo)
    # the right-hand convex hull of the union of supports:
    supp_union = support_points(K.value(), vo) + support_points(L.value(), vo)
    conv_union = sorted(set(_convex_hull(supp_union)))
    print(f"    Newt(K)        = {NK}   (K realizes ab+c)")
    print(f"    Newt(L)        = {NL}   (L realizes -c)")
    print(f"    Newt(K oplus L)= {NM}   (K+L = ab)")
    print(f"    conv(supp K u supp L) = {conv_union}")
    shrunk = set(conv_union) != set(NM)
    print(f"    strict containment (cancellation shrank polytope): {shrunk}")

    # ---- §20.1 signed measure view --------------------------------------
    print("\n§20.1  Signed atomic measure view of c_K:")
    K2 = realize_glued(a**2 - 3*b*c + 1)
    sig = K2.signature()
    print(f"    Phi = {K2.value()}")
    print(f"    c_K as (exponent, signed-mass) atoms:")
    for m, s in sorted(sig.items(), key=lambda kv: (-kv[0].total_degree, kv[0]._cmp_key())):
        print(f"        {s:+d} . delta_{tuple((v.name,n) for v,n in m.exps)}")
    print(f"    -> Phi is exactly the generating function of this measure.")


if __name__ == "__main__":
    main()
