"""Experiment 16 — Macroface-fiber connectivity (Stage II; Open Q 25.10).

The Stage-I finding (exp11) was sharp: under face-sum local moves the fiber
``F_p`` is DISCONNECTED — ``pyramid(ab)``, ``pyramid(ab)+scaffold`` and the
hand-built ``ab`` cannot be transformed into one another, because every active
face is variable-rigid (exp07).  This experiment records the Stage-II
*positive* result: once §11 remedies are admitted as moves, the SAME fiber
becomes connected.

We lift the exp11 realizations of ``ab`` to weighted macroface complexes
(``apoly.macro.from_arith``) and produce an explicit sound move sequence
(merge -> weighted split -> zero-scaffolding add/remove) connecting every
pair.  Each step provably preserves ``Phi`` (checked), so this is a genuine
fiber-connectivity witness — the macroface layer's answer to Open Q 25.10.

We then sample the larger fiber of ``a+b+c`` and confirm every variant is
macroface-connected to the canonical form, contrasting with exp11's face-sum
collapse-to-one-signature (which connected *signatures*, not *complexes*).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random
import itertools
import sympy as sp

from apoly import (
    make_vars, realize_glued, realize_disjoint, disjoint_union,
    monomial_pyramid, zero_port_glue, ArithComplex,
)
from apoly.macro import (
    from_arith, connectivity_sequence, fiber_connected_via_macrofaces,
)

a, b, c, d = make_vars("a b c d")


def zero_scaffold():
    Z = ArithComplex(name="zero-scaffold")
    Z.add_vertex(0); Z.add_vertex(1); Z.add_vertex(1)
    Z.boundary.append((0, 1, 2))
    return Z


def variants_ab():
    """The three structurally distinct 'ab' realizations from exp11."""
    out = []
    out.append(("pyramid(ab)", monomial_pyramid([a, b], ports=2)))
    out.append(("pyramid(ab) + scaffold",
                disjoint_union(monomial_pyramid([a, b], ports=2), zero_scaffold())))
    H = ArithComplex(name="hand ab")
    ap = H.add_vertex(1); va = H.add_vertex(a); vb = H.add_vertex(b)
    v0 = H.add_vertex(0); v1 = H.add_vertex(1)
    H.boundary = [(ap, va, vb), (ap, vb, v0), (ap, v0, va), (v0, v1, va)]
    out.append(("hand-built ab", H))
    return out


def main():
    print("=" * 68)
    print("Experiment 16 — Macroface-fiber connectivity (Stage II, Open Q 25.10)")
    print("=" * 68)

    variants = variants_ab()
    print("\nThe three 'ab' realizations from exp11 (face-sum-DISCONNECTED):")
    WCs = []
    for name, K in variants:
        W = from_arith(K)
        WCs.append((name, W))
        print(f"  {name:<26} faces={len(W.faces):>2} active={W.num_active()} "
              f"Phi={W.value()}  nonzero-weights={W.nonzero_weights()}")

    # ---- explicit connectivity witness between two variants -------------
    print("\nExplicit Stage-II move sequence connecting 'pyramid(ab)' to "
          "'hand-built ab':")
    print("  " + "-" * 64)
    seq = connectivity_sequence(WCs[0][1], WCs[2][1])
    for i, (mv, wc) in enumerate(seq):
        print(f"  step {i}: {mv:<34} faces={len(wc.faces):>2} "
              f"active={wc.num_active()} Phi={wc.value()}")
    end_ok = sp.expand(seq[-1][1].value() - a * b) == 0
    print(f"  end realizes ab: {end_ok}")
    all_sound = all(sp.expand(w.value() - a * b) == 0 for _, w in seq)
    print(f"  every intermediate preserves Phi=ab: {all_sound}")

    # ---- all pairs connected --------------------------------------------
    print("\nAll-pairs macroface connectivity of the 'ab' fiber:")
    print("  " + "-" * 64)
    n_pairs = 0; n_ok = 0
    for (n1, w1), (n2, w2) in itertools.combinations(WCs, 2):
        ok = fiber_connected_via_macrofaces(w1, w2)
        n_pairs += 1
        n_ok += ok
        print(f"  {n1:<26} <-> {n2:<26} connected: {ok}")
    print(f"  {n_ok}/{n_pairs} pairs connected.")

    # ---- contrast with Stage I ------------------------------------------
    print("\nContrast (Stage I face-sum layer vs Stage II macroface layer):")
    print("  exp11:  F_ab DISCONNECTED under face-sum moves (active faces rigid)")
    print("  exp16:  F_ab CONNECTED   under macroface moves (merge / weighted-")
    print("          split / zero-scaffold add-remove).  Refines Open Q 25.10:")
    print("          the answer depends on the move set / syntax layer.")

    # ---- larger fiber: a+b+c --------------------------------------------
    print("\nLarger fiber F_{a+b+c}:  sampled glued realizations")
    print("  " + "-" * 64)
    p = a + b + c
    rng = random.Random(7)
    sample = []
    for _ in range(8):
        order = rng.sample([a, b, c], 3)
        K = monomial_pyramid([order[0]], ports=2)
        for x in order[1:]:
            K = zero_port_glue(K, monomial_pyramid([x], ports=2))
        sample.append((f"glued {tuple(v.name for v in order)}", K))
    # add a disjoint realization
    sample.append(("disjoint union", realize_disjoint(p)))
    Wsample = [(n, from_arith(K)) for n, K in sample]
    canon = Wsample[0][1]
    n_ok = 0
    for n, w in Wsample:
        ok = fiber_connected_via_macrofaces(w, canon)
        n_ok += ok
        print(f"  {n:<26} connected to canonical: {ok}")
    print(f"  {n_ok}/{len(Wsample)} sampled realizations are macroface-connected.")
    print("  (Stage I collapsed all of these to one SIGNATURE; Stage II")
    print("   connects the COMPLEXES themselves by sound moves.)")


if __name__ == "__main__":
    main()
