"""Experiment 01 — Canonical motivating examples (theory-1.md §1.3, §1.4).

Builds by hand the two complexes the theory opens with and checks their Phi.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import ArithComplex, make_vars

a, b, c = make_vars("a b c")


def pyramid_a_plus_b():
    """§1.3: square pyramid, apex=1, base cyclic a,0,b,1, triangulated along
    the 0--1 diagonal.  Expected Phi = a + b."""
    K = ArithComplex(name="(a+b) pyramid")
    apex = K.add_vertex(1)
    va = K.add_vertex(a); v0 = K.add_vertex(0); vb = K.add_vertex(b); v1 = K.add_vertex(1)
    base_tris = [(va, v0, v1), (vb, v1, v0)]
    side_tris = [(apex, va, v0), (apex, v0, vb), (apex, vb, v1), (apex, v1, va)]
    K.boundary = base_tris + side_tris
    return K


def pyramid_a_plus_1():
    """§1.3 variant: replace b by 1.  Expected Phi = a + 1."""
    K = ArithComplex(name="(a+1) pyramid")
    apex = K.add_vertex(1)
    va = K.add_vertex(a); v0 = K.add_vertex(0); vb = K.add_vertex(1); v1 = K.add_vertex(1)
    base_tris = [(va, v0, v1), (vb, v1, v0)]
    side_tris = [(apex, va, v0), (apex, v0, vb), (apex, vb, v1), (apex, v1, va)]
    K.boundary = base_tris + side_tris
    return K


def face_table(K):
    rows = []
    for f in K.boundary:
        labs = K.face_labels(f)
        prod = sp.expand(sp.Mul(*labs))
        rows.append((labs, prod))
    return rows


def main():
    print("=" * 64)
    print("Experiment 01 — Canonical examples (§1.3, §1.4)")
    print("=" * 64)

    K = pyramid_a_plus_b()
    print(f"\n{K.name}:  Phi = {K.value()}")
    print("  face-by-face contributions:")
    for labs, prod in face_table(K):
        print(f"    {labs}  ->  {prod}")
    print(f"  sum = {K.value()}    expected a+b    OK={sp.expand(K.value()-(a+b))==0}")

    K2 = pyramid_a_plus_1()
    print(f"\n{K2.name}:  Phi = {K2.value()}    expected a+1    OK={sp.expand(K2.value()-(a+1))==0}")

    # §1.4 example ab+ac+b via realization
    from apoly import realize_glued
    p = a*b + a*c + b
    K3 = realize_glued(p)
    print(f"\n§1.4 realize(ab+ac+b):  Phi = {K3.value()}    OK={sp.expand(K3.value()-p)==0}")
    print(f"  active faces = {K3.num_active_faces()} (l1 norm = {sum(abs(c) for c in sp.Poly(p,a,b,c).coeffs())})")


if __name__ == "__main__":
    main()
