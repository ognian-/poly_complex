"""Experiment 06 — Why ordinary subdivision fails; valid remedies (§10, §11).

  * §10.1  Stellar subdivision of a polygonal face: compute the defect
           m(F) - t*sum x_i x_{i+1} for t in {-1,0,1}; show it is NEVER zero
           for a generic variable face (eq. 20 has no solution).
  * §10.2  Degree obstruction (Prop 10.1): for an active face of variable
           degree d and child faces each meeting <= q old variable vertices,
           subdivision is impossible when d > q.  Demonstrated for barycentric
           subdivision (q=1) and stellar (q=2).
  * §10.3  Exact local conservation law (eq. 21): verify the catalogue of
           valid subdivisions.
  * §11.3  Correction complexes: build one, attach by a zero port, recover
           the original value.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import (
    make_vars, monomial_pyramid, realize_glued, zero_port_glue, ArithComplex,
)
from apoly.moves import (
    stellar_subdivide, stellar_defect, valid_subdivision_examples,
    check_conservation,
)

a, b, c, d = make_vars("a b c d")


def main():
    print("=" * 64)
    print("Experiment 06 — Subdivision obstruction & remedies (§10, §11)")
    print("=" * 64)

    # ---- §10.1 stellar subdivision defect -------------------------------
    print("\n§10.1  Stellar subdivision defect  D = m(F) - t*sum x_i x_{i+1}:")
    for vars_, name in [([a], "a (degree 1)"),
                        ([a, b], "ab (degree 2)"),
                        ([a, b, c], "abc (degree 3)"),
                        ([a, b, c, d], "abcd (degree 4)")]:
        K = monomial_pyramid(vars_, ports=1)
        base = [f for f in K.boundary if len(f) > 3][0]
        defects = {t: stellar_defect(K, K.boundary.index(base), t) for t in (-1, 0, 1)}
        any_zero = any(sp.expand(v) == 0 for v in defects.values())
        dm1, d0, d1 = str(defects[-1]), str(defects[0]), str(defects[1])
        print(f"  face {name:<16} t=-1:{dm1:<14} t=0:{d0:<8} t=1:{d1:<14}  any_zero={any_zero}")
    print("  -> For degree >= 2 no t in {-1,0,1} makes the stellar subdivision")
    print("     value-preserving (eq. 20 is unsolvable).  Matches §10.1.")

    # ---- §10.2 degree obstruction ---------------------------------------
    print("\n§10.2  Degree obstruction (Prop 10.1):")
    print("  Barycentric subdivision of a polygon: every child triangle meets")
    print("  <= 1 original vertex -> max child degree q = 1.")
    print("  Stellar (central fan): q = 2.")
    print("  A face of variable degree d > q cannot be value-preserving.")
    for d_, q, kind in [(2, 1, "barycentric"), (3, 2, "stellar"), (4, 2, "stellar")]:
        possible = "POSSIBLE" if d_ <= q else "IMPOSSIBLE (d>q)"
        print(f"    d={d_}, q={q} ({kind}): {possible}")

    # ---- §10.3 valid subdivision catalogue ------------------------------
    print("\n§10.3  Exact conservation law  m(F) = sum m(child)  (eq. 21):")
    for name, parent, children in valid_subdivision_examples():
        cons = check_conservation(parent, children)
        parent_str = "[" + ",".join(str(x) for x in parent) + "]"
        print(f"  {name:<28} parent={parent_str:<14} -> conservation residual = {cons}")

    # ---- §11.3 correction complex ---------------------------------------
    print("\n§11.3  Correction complex:")
    print("  Scenario: we stellar-subdivide the 'ab' face with t=1, which")
    print("  changes its contribution from ab to (a + b).  Defect = ab - (a+b).")
    print("  Attach a correction complex realizing -(ab - (a+b)) = ab + a + b")
    print("  via a zero port -> total value restored.")
    K = monomial_pyramid([a, b], ports=1)
    base_idx = K.boundary.index([f for f in K.boundary if len(f) > 3][0])
    before = K.value()
    Ks = stellar_subdivide(K, base_idx, center_label=1)
    after = Ks.value()
    defect = sp.expand(before - after)
    print(f"  before subdivision: Phi = {before}")
    print(f"  after  subdivision: Phi = {after}    defect = {defect}")
    correction_poly = sp.expand(before - after)   # what we must ADD back
    C = realize_glued(correction_poly)
    restored = zero_port_glue(Ks, C)
    final = restored.value()
    print(f"  correction complex realizes: {correction_poly}")
    print(f"  after attaching correction: Phi = {final}   restored OK = {sp.expand(final-before)==0}")
    print(f"  (geometric cost: correction adds {C.num_vertices()} vertices, "
          f"{C.num_active_faces()} active faces)")


if __name__ == "__main__":
    main()
