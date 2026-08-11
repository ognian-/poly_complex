"""Experiment 07 — Local-move survey (§9, §10.3).

Systematically discovers value-preserving local moves (subdivision moves
'face <-> triangulation/fan' and triangulation-vs-triangulation moves) on a
grid of interface types.  Maps out *where moves exist*:

  * purely-variable interfaces / faces: NO nontrivial moves  (degree obstruction)
  * zero-valued interfaces / faces:     moves exist (subdivide into zero children)
  * unit-padded interfaces:             moves exist via 1-insertion

This is the computational content behind §10 (subdivision fails) and §11
(remedies are needed), and feeds Open Questions 25.1 / 25.10 (is the move
system finitely generated? are fibers connected?).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import make_vars
from apoly.moves import discover_subdivision_moves, discover_moves

a, b, c, d = make_vars("a b c d")
AUX = [-1, 0, 1]


def main():
    print("=" * 64)
    print("Experiment 07 — Local-move survey (§9, §10.3)")
    print("=" * 64)

    print("\n(A) Subdivision moves:  face  <->  triangulation/fan of same disk")
    print("    Conservation law (eq. 21):  prod(parent) = sum m(child)")
    print("    " + "-" * 60)
    parents = [
        ("(a,b,c)",       (a, b, c)),
        ("(a,b,c,d)",     (a, b, c, d)),
        ("(a,b,1,1)",     (a, b, 1, 1)),
        ("(a,0,b)",       (a, 0, b)),
        ("(a,b,0)",       (a, b, 0)),
        ("(0,1,1)",       (0, 1, 1)),
        ("(1,1,1)",       (1, 1, 1)),
        ("(a,a,b,b)",     (a, a, b, b)),
    ]
    for name, parent in parents:
        ms = discover_subdivision_moves(parent, AUX, max_internal=1)
        tag = f"{len(ms)} move(s)"
        print(f"    parent {name:<14} -> {tag}")
        for m in ms[:3]:
            print(f"        {m.describe()}")

    print("\n(B) Triangulation <-> triangulation moves on a fixed interface")
    print("    (both sides fill the same outer cycle; compare relative Phi)")
    print("    " + "-" * 60)
    ifaces = [
        ("(a,b,c)",       (a, b, c)),
        ("(a,b,c,d)",     (a, b, c, d)),
        ("(a,b,c,d,e)",   (a, b, c, d, e := a),),  # placeholder, fixed below
    ]
    fixed = [
        ("triangle (a,b,c)",   (a, b, c)),
        ("quad (a,b,c,d)",     (a, b, c, d)),
        ("pentagon (a,b,c,d,e)", (sp.Symbol("e", integer=True), a, b, c, d)),
        ("quad (a,b,1,1)",     (a, b, 1, 1)),
    ]
    e = sp.Symbol("e", integer=True)
    fixed = [
        ("triangle (a,b,c)",     (a, b, c)),
        ("quad (a,b,c,d)",       (a, b, c, d)),
        ("pentagon (a,b,c,d,e)", (a, b, c, d, e)),
        ("quad (a,b,1,1)",       (a, b, 1, 1)),
    ]
    for name, iface in fixed:
        ms = discover_moves(iface, AUX, max_internal=0)
        # also try with one internal vertex
        ms1 = discover_moves(iface, AUX, max_internal=1)
        print(f"    interface {name:<22} triang-only: {len(ms)} move(s);  +1-vertex-fan: {len(ms1)} move(s)")

    print("\nConclusion:")
    print("  * Variable-only interfaces admit NO nontrivial value-preserving")
    print("    triangulation move (Prop 10.1: degree obstruction).")
    print("  * Moves appear only where a 0-vertex is present (zero regions):")
    print("    the only universally valid local rules are zero-face splits,")
    print("    1-padding insertions, and signed cancellation pairs (§10.3).")
    print("  * Active (variable-carrying) faces are geometrically RIGID under")
    print("    the face-sum semantics -> remedies of §11 are necessary to")
    print("    allow re-triangulation while preserving Phi.")


if __name__ == "__main__":
    main()
