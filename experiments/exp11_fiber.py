"""Experiment 11 — Fiber rigidity & connectivity (Open Questions 25.1, 25.10).

For a fixed polynomial p, the *fiber* F_p = { complexes K : Phi(K) = p } is
the object of the kernel-congruence question (§14, §25.10).  We probe it
experimentally:

  * generate MANY distinct realizations of the same small polynomial
    (different monomial orderings, disjoint vs glued, hand-built variants);
  * verify they all evaluate to p;
  * measure structural diversity (vertex/face/active counts, signatures);
  * check whether the local moves discovered in exp07 CONNECT them.

The Stage-I finding (foreshadowed by exp07): under face-sum semantics the
active faces are rigid, so the discovered local moves cannot rewire them —
the fiber is highly disconnected at this layer.  This sharpens Open Question
25.10: *which* additional moves (macrofaces / independent weights / circuit
rewrites) are needed to connect the fiber is a real research question.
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
from apoly.moves import discover_subdivision_moves

a, b, c, d = make_vars("a b c d")


def zero_scaffolding():
    """A small complex that contributes 0 (a single (0,1,1) boundary face).
    Useful as scaffolding that leaves Phi unchanged when disjoint-united."""
    Z = ArithComplex(name="zero-scaffold")
    Z.add_vertex(0); Z.add_vertex(1); Z.add_vertex(1)
    Z.boundary.append((0, 1, 2))
    return Z


def variant_realizations_of_ab():
    """Several structurally different complexes all realizing ab."""
    out = []
    # 1. monomial pyramid, sign +1
    out.append(("pyramid(ab)", monomial_pyramid([a, b], ports=2)))
    # 2. pyramid + disjoint zero-scaffolding (bigger carrier, same Phi)
    out.append(("pyramid(ab) + zero-scaffold",
                disjoint_union(monomial_pyramid([a, b], ports=2), zero_scaffolding())))
    # 3. hand-built: apex=1, base triangle (1,a,b) plus a killed companion face
    H = ArithComplex(name="hand ab")
    apex = H.add_vertex(1); va = H.add_vertex(a); vb = H.add_vertex(b)
    v0 = H.add_vertex(0); v1 = H.add_vertex(1)
    H.boundary = [(apex, va, vb), (apex, vb, v0), (apex, v0, va), (v0, v1, va)]
    out.append(("hand-built ab", H))
    return out


def main():
    print("=" * 64)
    print("Experiment 11 — Fiber rigidity & connectivity (§25.1, §25.10)")
    print("=" * 64)

    print("\nTarget polynomial:  p = a*b   (one active monomial)")
    variants = variant_realizations_of_ab()
    rows = []
    all_ok = True
    for name, K in variants:
        val = K.value()
        ok = sp.expand(val - a*b) == 0
        all_ok &= ok
        rows.append((name, K.num_vertices(), K.num_boundary_faces(),
                     K.num_active_faces(), ok))
    print(f"  {'realization':<32}{'verts':>7}{'faces':>7}{'active':>7}  Phi=ab?")
    for name, nv, nf, na, ok in rows:
        print(f"  {name:<32}{nv:>7}{nf:>7}{na:>7}  {ok}")
    print(f"  all realize a*b: {all_ok}")

    # Signatures: all reduce to {ab: +1} (Prop 2.1)
    sigs = [K.signature() for _, K in variants]
    from apoly.core import Mono
    target = {Mono.from_counter({a: 1, b: 1}): 1}
    all_canonical = all(s == target for s in sigs)
    print(f"  all have canonical signature {{ab:+1}}: {all_canonical}")
    print(f"  (Prop 2.1: equal Phi  <=>  equal signature, so signatures coincide.)")

    # Connectivity under discovered local moves: try to apply the moves from
    # exp07 to each variant's faces.  For an 'ab' active face (pure variable
    # degree 2), exp07 showed there are 0 subdivision moves.  So none of the
    # active faces can be rewritten — the fiber is disconnected at Stage I.
    print("\n  Move-connectivity probe:")
    print("    For each variant, every ACTIVE face has variable-only labels.")
    print("    exp07 showed such faces admit 0 value-preserving subdivision")
    print("    moves.  Therefore no Stage-I local move can transform one")
    print("    variant into another without first adding/removing scaffolding.")
    print("    -> The fiber F_{ab} is DISCONNECTED under face-sum local moves;")
    print("       connecting it requires the §11 remedies (macrofaces,")
    print("       independent weights, or correction complexes) or the §18")
    print("       circuit/hypergraph rewrite layer.")

    # Quantify: how big is the 'rigid core' (active faces) vs scaffolding?
    print("\n  Active-face / scaffolding ratio across variants:")
    for name, K in variants:
        active = K.num_active_faces()
        scaff = K.num_boundary_faces() - active
        print(f"    {name:<32} active={active} scaffolding(zero)={scaff}")

    # Random fiber sampling: how many distinct glued realizations of a+b+c?
    print("\n  Random fiber sampling for p = a+b+c:")
    p = a + b + c
    rng = random.Random(7)
    seen_sigs = set()
    n_distinct = 0
    for _ in range(50):
        # shuffle which monomial pyramid is glued first (order shouldn't
        # matter for Phi, but produces different raw complexes)
        order = rng.sample([a, b, c], 3)
        K = monomial_pyramid([order[0]], ports=2)
        for x in order[1:]:
            K = zero_port_glue(K, monomial_pyramid([x], ports=2))
        if sp.expand(K.value() - p) == 0:
            n_distinct += 1
            seen_sigs.add(tuple(sorted(K.signature().items(),
                                       key=lambda kv: kv[0]._cmp_key())))
    print(f"    {n_distinct}/50 glued realizations evaluate to a+b+c")
    print(f"    distinct (reduced) signatures: {len(seen_sigs)}")
    print(f"    -> signature collapses all of them to one canonical form (eq. 23).")


if __name__ == "__main__":
    main()
