"""Experiment 16 — certified macroface endpoint replay (Stage II).

The Stage-I finding (exp11) was sharp: under face-sum local moves the fiber
``F_p`` is DISCONNECTED — ``pyramid(ab)``, ``pyramid(ab)+scaffold`` and the
hand-built ``ab`` cannot be transformed into one another, because every active
face is variable-rigid (exp07).  This experiment records the precisely scoped
Stage-II positive result: the deliberately broad weighted-macroface calculus
admits reversible, typed paths between equal-value endpoints.

We lift the exp11 realizations of ``ab`` to weighted macroface complexes
(``apoly.macro.from_arith``) and produce explicit certificates using merge,
decorated weighted split, zero-face insertion/removal, and rename moves.
Replay reaches the requested structural endpoint (name, face order, labels,
weights, and triangulations), and inverse replay returns to the source.

We then sample the larger fiber of ``a+b+c`` and confirm every variant is
macroface-connected to the chosen endpoint, contrasting with exp11's face-sum
collapse-to-one-signature (which connected *signatures*, not *complexes*).

Audit-3 correction (Work 47): the historical implementation checked only
equality of ``Phi`` at the end and therefore did not establish literal endpoint
replay.  The checks below use the certified API.  This broad macroface theorem
does not settle unrestricted evaluation-fiber connectivity or connectivity by
Stage-I geometric local moves.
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
    certified_connectivity_sequence,
    fiber_connected_via_macrofaces,
    from_arith,
    invert_certificates,
    replay_certificate_trace,
    replay_certificates,
    structural_endpoint_equivalent,
    verify_connectivity_certificate,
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
    print("Experiment 16 — certified macroface endpoint replay (Stage II)")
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
    source, target = WCs[0][1], WCs[2][1]
    certificates = certified_connectivity_sequence(source, target)
    seq = replay_certificate_trace(source, certificates)
    for i, (mv, wc) in enumerate(seq):
        print(f"  step {i}: {mv:<34} faces={len(wc.faces):>2} "
              f"active={wc.num_active()} Phi={wc.value()}")
    end_ok = structural_endpoint_equivalent(seq[-1][1], target)
    print(f"  end is the requested structural endpoint: {end_ok}")
    all_sound = all(sp.expand(w.value() - a * b) == 0 for _, w in seq)
    print(f"  every intermediate preserves Phi=ab: {all_sound}")
    returned = replay_certificates(
        seq[-1][1], invert_certificates(certificates)
    )
    print("  inverse replay returns to the structural source: "
          f"{structural_endpoint_equivalent(returned, source)}")
    print("  complete two-way certificate verifies: "
          f"{verify_connectivity_certificate(source, target, certificates)}")
    if not (end_ok and all_sound
            and structural_endpoint_equivalent(returned, source)
            and verify_connectivity_certificate(source, target, certificates)):
        raise AssertionError("explicit macroface endpoint certificate failed")

    # ---- all pairs connected --------------------------------------------
    print("\nAll-pairs macroface connectivity of the 'ab' fiber:")
    print("  " + "-" * 64)
    n_pairs = 0; n_ok = 0
    for (n1, w1), (n2, w2) in itertools.combinations(WCs, 2):
        certificates = certified_connectivity_sequence(w1, w2)
        ok = (verify_connectivity_certificate(w1, w2, certificates)
              and fiber_connected_via_macrofaces(w1, w2))
        n_pairs += 1
        n_ok += ok
        print(f"  {n1:<26} <-> {n2:<26} connected: {ok}")
    print(f"  {n_ok}/{n_pairs} pairs connected.")
    if n_ok != n_pairs:
        raise AssertionError("an ab endpoint pair lacked a valid certificate")

    # ---- contrast with Stage I ------------------------------------------
    print("\nContrast (Stage I face-sum layer vs Stage II macroface layer):")
    print("  exp11:  F_ab DISCONNECTED under face-sum moves (active faces rigid)")
    print("  exp16:  the three endpoints are connected in the deliberately broad")
    print("          weighted-macroface calculus by typed reversible certificates.")
    print("          This is not a Stage-I geometric or unrestricted theorem.")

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
        certificates = certified_connectivity_sequence(w, canon)
        ok = verify_connectivity_certificate(w, canon, certificates)
        n_ok += ok
        print(f"  {n:<26} connected to canonical: {ok}")
    print(f"  {n_ok}/{len(Wsample)} sampled realizations are macroface-connected.")
    if n_ok != len(Wsample):
        raise AssertionError("a sampled a+b+c endpoint certificate failed")
    print("  (Stage I collapsed all of these to one SIGNATURE; the declared")
    print("   Stage-II macro calculus replays to each requested endpoint.)")


if __name__ == "__main__":
    main()
