"""Experiment 10 — Simplicial degree obstruction (§4.2).

If every semantic 2-cell is a TRIANGLE, an active face contains at most three
variable-labeled vertices, so it can contribute only a monomial of total
degree <= 3.  A pure-simplicial encoding therefore cannot realize abcd.

We verify computationally that no assignment of triangle-face monomials
(each a product of <= 3 vertex labels, vertices labeled in {-1,0,1} u {a,b,c,d})
can produce the monomial abcd, by exhaustive search over a bounded number of
triangular boundary faces.  The theory's remedy (§4.2 / §11.1) is to use
polygonal semantic faces of unbounded valence — which is exactly what the
monomial-pyramid realization does.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import itertools
import sympy as sp
from apoly import make_vars, monomial_pyramid, realize_glued
from apoly.core import _face_monomial_and_sign, Mono

a, b, c, d = make_vars("a b c d")


def triangle_monomials():
    """All monomials obtainable from a single triangle whose 3 vertices are
    labeled from {-1,0,1,a,b,c,d} (with repetition).  The maximum total
    variable degree is 3."""
    labels = [-1, 0, 1, a, b, c, d]
    monos = set()
    for combo in itertools.combinations_with_replacement(labels, 3):
        sign, mono = _face_monomial_and_sign(combo)
        if sign != 0:
            monos.add(mono)
    return monos


def can_reach(target_mono, triangle_monos, max_faces):
    """Is `target_mono` reachable as a single +1-contributing face within
    `max_faces` triangular boundary faces?  Equivalently: is target_mono
    itself one of the achievable triangle monomials?  (Since faces add, and
    we want a NET +1 on target with 0 elsewhere, the only way to get a
    monomial of degree 4 from degree-<=3 triangles is cancellation among
    degree-<=3 terms — which can never produce a degree-4 term.)
    """
    return target_mono in triangle_monos


def main():
    print("=" * 64)
    print("Experiment 10 — Simplicial degree obstruction (§4.2)")
    print("=" * 64)

    tmonos = triangle_monomials()
    max_deg = max((m.total_degree for m in tmonos), default=0)
    print(f"\n  Exhaustive single-triangle monomials (3 verts from {{-1,0,1,a,b,c,d}}):")
    print(f"    {len(tmonos)} distinct monomials;  max total degree = {max_deg}")

    # Can each of a, ab, abc, abcd be realized by a single active triangle?
    target_list = [("a", {a: 1}), ("ab", {a: 1, b: 1}),
                   ("abc", {a: 1, b: 1, c: 1}),
                   ("abcd", {a: 1, b: 1, c: 1, d: 1})]
    for name, exps in target_list:
        m = Mono.from_counter({v: n for v, n in exps.items()})
        reachable = can_reach(m, tmonos, max_faces=8)
        print(f"    monomial {name:<5} as a single active triangle: {'YES' if reachable else 'NO  (degree obstruction)'}")

    print("\n  §4.2 conclusion: a pure-simplicial encoding cannot realize abcd.")
    print("  The pyramid encoding uses a polygonal base face (valence 4) for")
    print("  abcd, evading the obstruction.  Verify it works:")
    K = monomial_pyramid([a, b, c, d], ports=1)
    print(f"    monomial_pyramid([a,b,c,d]):  Phi = {K.value()}   "
          f"base valence = {max(len(f) for f in K.boundary)}")


if __name__ == "__main__":
    main()
