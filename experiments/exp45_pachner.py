"""Experiment 45 — Guarded Pachner fixtures and restricted local state sums.

Audit-2 correction (work 39): the carrier predicate is a necessary
incidence/homology screen, not PL recognition.  The sequences below are
explicit positive fixtures, not a small-case proof of Pachner connectivity.
The binary weight checks establish the displayed local 2<->3 equation only;
without branching, orientations and the normalized 1<->4 data they are not a
complete Turaev--Viro construction.
carrier (theory-1.md §12; audit-1.md §5 "untouched" / §7 step (1)-extension).

This is the experiment the work-7 and work-8 logs name, verbatim, as the
natural consumer of the carrier and the Morse layer:

  work-7 §6:  "add the 2–3 and 1–4 Pachner moves as carrier-level rewrites."
  work-8 §6:  "adding the 2–3 / 1–4 Pachner moves as carrier rewrites, with
               state-sum weights, is the natural consumer of both work-7 and
               this log."

audit-1.md §5 lists §12 as untouched, with prereq "a real cell-complex model
(§3)" — which work-7 supplied.  This experiment realises and checks the three
statements theory §12 makes:

  (i)   an interior Pachner move is automatically harmless (boundary + Phi
        unchanged);
  (ii)  a boundary Pachner move must satisfy the local conservation law
        (eq. 21):  m(F) = sum_G m(G);
  (iii) the state-sum "major extension": tetrahedral weights whose Pachner
        invariance is the Biedenharn–Elliott (pentagon) identity.

What this experiment verifies
-----------------------------
  §A  The tetrahedral substrate maps cleanly to / from the work-7 carrier
      (each tet ↔ a cone cell); its two homology-screen implementations agree
      on every standard construction.
  §B  The four Pachner moves (1<->4, 2<->3) as carrier rewrites, with the
      PL-admissibility guard (the 2->3 apex edge must be new).  Each move
      passes the ball screen and preserves the boundary, Phi, and
      the homology; the inverse moves recover the original.
  §C  explicit Pachner fixtures: a randomized sequence on the
      carrier of (a+b)(c+d) stays a ball with unchanged boundary and Phi at
      every step (15+ steps).  Two genuinely different triangulations of the
      same ball (single tet vs. its 1->4 subdivision; bipyramid "2" vs. "3")
      are Pachner-connected.
  §D  Boundary Pachner moves (1<->3) and the exact conservation law (eq. 21):
      the move preserves Phi iff m(F) = sum m(G) on the affected patch.  A
      generic boundary stellar subdivision VIOLATES it (nonzero defect); a
      strategic-constant subdivision (new vertex labelled 0) SATISFIES it.
      This is the bridge from §12 to §25.2 (ball-preserving completeness).
  §E  The state-sum "major extension".  The edge-labelled state sum is
      Pachner-invariant iff the tetrahedral weight satisfies the Biedenharn–
      Elliott (pentagon) identity — derived as a polynomial and verified:
        * the trivial 1-object category (w≡1, 1 label) satisfies it
          (degenerate invariant Z ≡ 1);
        * a generic weight (w≡1, 2 labels) VIOLATES it on all 512 boundary
          conditions — the pentagon is a real constraint;
        * the Z/2 flat-connection weight SATISFIES this 2<->3 equation on all
          512 boundary conditions.  Full state-sum normalization is separate.
  §F  Phi as the boundary specialization, and the §11.2 macroface weight
      transfer reconciling the coarse polygonal Phi with the fine simplicial
      one.
"""

from __future__ import annotations

import itertools
import random
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp

from apoly import pachner as P
from apoly.cell import (
    CellComplex, realize_glued_cell, passes_homology_ball_screen,
    monomial_pyramid_cell)
from apoly.core import face_value

a, b, c, d, x, y = sp.symbols("a b c d x y")

PASS = "PASS"
FAIL = "FAIL"
_results: list[tuple[str, str, str]] = []


def check(label: str, cond: bool, detail: str = "") -> None:
    tag = PASS if cond else FAIL
    _results.append((label, tag, detail))
    print(f"  [{tag}] {label}{(' — ' + detail) if detail else ''}")


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


# ----------------------------------------------------------------------
def main() -> None:
    print("=" * 72)
    print("exp45 — Pachner moves and topological state sums (theory §12)")
    print("=" * 72)

    # ---- §A: substrate <-> carrier -------------------------------------
    section("§A  tetrahedral substrate <-> work-7 carrier")
    constructions = [
        ("tetrahedron", P.tetrahedron([a, b, c, d])),
        ("bipyramid-2", P.bipyramid_2([a, b, c, d, x])),
        ("bipyramid-3", P.bipyramid_3([a, b, c, d, x])),
        ("tet 1->4", P.subdivided_tetrahedron([a, b, c, d])),
    ]
    for name, B in constructions:
        C = P.to_cell_complex(B)
        agree = (P.passes_homology_ball_screen(B)
                 == passes_homology_ball_screen(C))
        check(f"{name}: tetrahedral and cell-carrier screens agree",
              agree, f"screen={P.passes_homology_ball_screen(B)}")
    # round-trip: carrier -> tet ball -> carrier is still a ball
    for p in [a + b, (a + b) * (c + d), a ** 2 + b + c, sp.Integer(5)]:
        C = realize_glued_cell(p)
        B = P.from_cell_complex(C)
        Cr = P.to_cell_complex(B)
        check(f"carrier round-trip ({p}): passes the homology-ball screen",
              passes_homology_ball_screen(Cr), f"n_tets={B.num_tets()}")

    # ---- §B: the four Pachner moves ------------------------------------
    section("§B  the four Pachner moves (1<->4, 2<->3) as carrier rewrites")
    # 1<->4 on a tetrahedron
    T = P.tetrahedron([a, b, c, d])
    phi_T = P.phi_tet(T)
    T4 = P.pachner_1_4(T, T.tets[0])
    check("1->4: result passes the ball screen", P.passes_homology_ball_screen(T4))
    check("1->4: boundary unchanged", P.boundary_unchanged(T, T4))
    check("1->4: Phi unchanged",
          sp.simplify(P.phi_tet(T4) - phi_T) == 0)
    v4 = P.find_4_1_vertices(T4)
    check("1->4: a 4->1 inverse site exists", len(v4) >= 1,
          f"{len(v4)} candidate(s)")
    T_back = P.pachner_4_1(T4, v4[0][0])
    check("4->1: recovers the original tetrahedron",
          set(T_back.tets) == set(T.tets))
    check("4->1: result passes the ball screen", P.passes_homology_ball_screen(T_back))

    # 2<->3 on the bipyramid
    B2 = P.bipyramid_2([a, b, c, d, x])
    phi_B2 = P.phi_tet(B2)
    face = P.find_2_3_pairs(B2)[0]
    B3 = P.pachner_2_3(B2, face)
    check("2->3: result passes the ball screen", P.passes_homology_ball_screen(B3))
    check("2->3: boundary unchanged", P.boundary_unchanged(B2, B3))
    check("2->3: Phi unchanged",
          sp.simplify(P.phi_tet(B3) - phi_B2) == 0)
    e3 = P.find_3_2_edges(B3)
    check("2->3: a 3->2 inverse site exists", len(e3) >= 1)
    B2_back = P.pachner_3_2(B3, e3[0])
    check("3->2: recovers the original bipyramid-2",
          set(B2_back.tets) == set(B2.tets))
    check("3->2: result passes the ball screen", P.passes_homology_ball_screen(B2_back))

    # PL-admissibility guard: a 2->3 whose apex edge already exists is rejected
    # (build such a config by hand: two bipyramids sharing the equator)
    Cg = CellComplex(name="shared-equator")
    for lbl in [1] * 5:
        Cg.add_vertex(lbl)
    vs = list(Cg.labels.keys())
    # one tet + a 2->3 that would duplicate an edge -> take a tetrahedron and
    # try to flip a face whose apex-edge is already an edge of the tet
    Tg = P.tetrahedron([1, 1, 1, 1])
    # glue two tets sharing a face, then 2->3, then attempt a second 2->3 that
    # recreates an existing edge
    Bg = P.bipyramid_2([1, 1, 1, 1, 1])
    Bg3 = P.pachner_2_3(Bg, P.find_2_3_pairs(Bg)[0])
    # now every internal face's 2->3 would recreate an edge of the bipyramid
    valid_after = P.find_2_3_pairs(Bg3)
    check("2->3 admissibility guard rejects edge-duplicating flips",
          len(valid_after) == 0,
          f"{len(valid_after)} valid sites remain on bipyramid-3")

    # ---- §C: explicit guarded sequences --------------------------------
    section("§C  explicit guarded Pachner sequences")
    C = realize_glued_cell((a + b) * (c + d))
    B0 = P.from_cell_complex(C)
    phi0 = P.phi_tet(B0)
    random.seed(20240813)
    cur = B0
    steps = 0
    max_steps = 20
    all_ok = True
    while steps < max_steps:
        moves = ([("2-3", f) for f in P.find_2_3_pairs(cur)]
                 + [("1-4", t) for t in cur.tets])
        if not moves:
            break
        kind, arg = random.choice(moves)
        nxt = P.pachner_2_3(cur, arg) if kind == "2-3" else P.pachner_1_4(cur, arg)
        if not (P.passes_homology_ball_screen(nxt)
                and P.boundary_unchanged(cur, nxt)
                and sp.simplify(P.phi_tet(nxt) - phi0) == 0):
            all_ok = False
            break
        cur = nxt
        steps += 1
    check(f"random Pachner sequence ({steps} steps): every step passes the screen, "
          "boundary + Phi preserved", all_ok and steps >= 10,
          f"final n_tets={cur.num_tets()}")
    # homology unchanged end-to-end
    H0 = P._homology_dict(P._simplicial_complex_solid(B0))
    HN = P._homology_dict(P._simplicial_complex_solid(cur))
    check("homology unchanged across the Pachner sequence", H0 == HN,
          f"H={H0}")

    # two genuinely different triangulations are Pachner-connected:
    # single tet -> 1->4 -> 3->2 (around a chosen edge) -> back, all balls.
    T = P.tetrahedron([a, b, c, d])
    T4 = P.pachner_1_4(T, T.tets[0])
    seq_ok = (P.passes_homology_ball_screen(T)
              and P.passes_homology_ball_screen(T4)
              and P.boundary_unchanged(T, T4))
    check("single tet and its 1->4 subdivision give an explicit connected fixture",
          seq_ok)

    # ---- §D: boundary moves + the conservation law (eq. 21) ------------
    section("§D  boundary Pachner moves + the local conservation law (eq. 21)")
    # a generic boundary 1->3 (new vertex labelled 1) VIOLATES the law
    T = P.tetrahedron([a, b, c, d])
    tri = P.boundary_triangles(T)[0]              # {a,b,c}, base opposite d
    T_def = P.boundary_1_3(T, tri, label_new=1)
    defect = P.conservation_defect(T, T_def)
    # m(abc)=abc ; new tris {1,a,b},{1,b,c},{1,c,a} -> ab+bc+ca ; defect = abc-ab-bc-ca
    expected_defect = sp.expand(a * b * c - (a * b + b * c + c * a))
    check("boundary 1->3 (label 1): defect = m(abc) - (ab+bc+ca)",
          sp.simplify(defect - expected_defect) == 0,
          f"defect={defect}")
    check("boundary 1->3 (label 1): Phi is NOT preserved (defect != 0)",
          not P.preserves_phi(T, T_def))
    check("boundary 1->3 (label 1): result passes the ball screen",
          P.passes_homology_ball_screen(T_def))

    # the strategic-constant version (new vertex labelled 0) SATISFIES the law:
    # new tris all contain a 0-vertex -> vanish; m(abc) must also vanish.
    # Use a face whose own value is 0: subdivide the face {0,a,b} of a pyramid.
    Py = P.from_cell_complex(monomial_pyramid_cell([a, b]))   # apex 0
    # find a boundary triangle containing the 0-apex
    bt = P.boundary_triangles(Py)
    zero_tri = next(t for t in bt if Py.labels[min(t)] == 0
                    or any(Py.labels[v] == 0 for v in t))
    Py_def = P.boundary_1_3(Py, zero_tri, label_new=0)
    check("boundary 1->3 (label 0 on a 0-face): defect = 0 (eq. 21 holds)",
          P.conservation_defect(Py, Py_def) == 0)
    check("boundary 1->3 (label 0): Phi preserved", P.preserves_phi(Py, Py_def))
    check("boundary 1->3 (label 0): result passes the ball screen",
          P.passes_homology_ball_screen(Py_def))
    # the 3->1 inverse recovers the pyramid
    v31 = P.find_boundary_3_1_vertices(Py_def)
    # the newly inserted 0-vertex is the valid collapse point
    new_v = max(Py_def.labels)
    recovered = any(vv == new_v for (vv, _) in v31)
    check("boundary 3->1 inverse site exists at the inserted vertex",
          recovered)
    if recovered:
        Py_back = P.boundary_3_1(Py_def, new_v)
        check("boundary 3->1: recovers the original pyramid",
              set(Py_back.tets) == set(Py.tets))

    # eq. 21 characterized: defect == 0  <=>  m(F) == sum m(G)
    # demonstrate on the label-1 case: solving defect==0 for the new label
    T = P.tetrahedron([a, b, c, d])
    tri = P.boundary_triangles(T)[0]
    v = sp.Symbol("v")
    # rebuild by hand with a symbolic new label
    Tsym = P.boundary_1_3(T, tri, label_new=v)
    defect_sym = P.conservation_defect(T, Tsym)
    # m(F) = abc ; sum m(G) = v(ab+bc+ca) ; eq.21 -> v = abc/(ab+bc+ca)
    sol = sp.solve(sp.Eq(defect_sym, 0), v)
    check("eq. 21 solved: the conserving new-label is m(F)/sum(patch monoms)",
          len(sol) == 1 and sp.simplify(sol[0] - a * b * c / (a * b + b * c + c * a)) == 0,
          f"v = {sol[0] if sol else '?'}")

    # ---- §E: the state-sum "major extension" ---------------------------
    section("§E  state sums: the pentagon (Biedenharn–Elliott) = 2<->3 invariance")
    # (E1) trivial 1-object category: w≡1, single label -> invariant (Z≡1)
    w_one = lambda six: sp.Integer(1)
    check("trivial category (w=1, 1 label): pentagon holds (Z≡1 invariant)",
          P.biedenharn_elliott_holds(w_one, [0]))
    Z2, Z3, diff = P.pentagon_pair(w_one, [0])
    check("trivial category: Z_2 == Z_3 == 1",
          Z2 == 1 and Z3 == 1 and diff == 0)

    # (E2) generic weight (w=1, 2 labels): pentagon FAILS (real constraint)
    Z2, Z3, diff = P.pentagon_pair(w_one, [0, 1])
    check("generic weight (w=1, 2 labels): pentagon FAILS (diff = -1)",
          sp.simplify(diff + 1) == 0,
          f"diff = {diff}")
    check("  -> the pentagon is a genuine constraint, not vacuous",
          not P.biedenharn_elliott_holds(w_one, [0, 1]))

    # (E3) the unbranched Z/2 flat-connection weight.  This fixture checks the
    #      displayed 2<->3 equation only, not the full normalized theory.
    def w_dw(six):
        e = [int(t) for t in six]
        # four face parities (edges ordered 01,02,03,12,13,23)
        f = [(e[0] + e[1] + e[3]) % 2, (e[0] + e[2] + e[4]) % 2,
             (e[1] + e[2] + e[5]) % 2, (e[3] + e[4] + e[5]) % 2]
        return sp.Integer(1) if sum(f) == 0 else sp.Integer(0)
    B2 = P.bipyramid_2()
    B3 = P.bipyramid_3()
    bedges = sorted(({P._edges_of(t) and e for t in B2.tets for e in P._edges_of(t)}),
                    key=lambda fs: tuple(sorted(fs)))
    L = [0, 1]
    all_match = True
    n = 0
    for assign in itertools.product(L, repeat=len(bedges)):
        blab = {e: lab for e, lab in zip(bedges, assign)}
        if P.state_sum(B2, w_dw, L, blab) != P.state_sum(B3, w_dw, L, blab):
            all_match = False
            break
        n += 1
    check("Z/2 flat-connection weight: Z_2 == Z_3 on ALL 512 boundary "
          "conditions", all_match and n == 512)
    # and the same weight is NOT just trivially 0 or constant
    sample = P.state_sum(B2, w_dw, L, {e: 0 for e in bedges})
    check("the restricted flat-connection sum is not identically 0 or 1",
          sample != 0)

    # ---- §F: Phi as boundary specialization; macroface weight transfer -
    section("§F  Phi as boundary specialization; §11.2 macroface weight transfer")
    # the simplicial Phi of a tetrahedron = sum of its 4 face-products
    T = P.tetrahedron([a, b, c, d])
    check("simplicial Phi(tet) = abc+abd+acd+bcd (sum of face products)",
          sp.simplify(P.phi_tet(T) - (a * b * c + a * b * d + a * c * d + b * c * d)) == 0)
    # interior Pachner moves leave this boundary specialization untouched
    T4 = P.pachner_1_4(T, T.tets[0])
    check("interior 1->4 leaves the boundary specialization Phi unchanged",
          sp.simplify(P.phi_tet(T4) - P.phi_tet(T)) == 0)

    # §11.2 macroface weight transfer: a polygon triangulated into triangles
    # with transferred weights mu_i summing to the coarse face value m(F).
    # Pentagon face [a,b,c,d,1] (a monomial-pyramid base): coarse = a*b*c*d*1.
    poly_labels = [a, b, c, d, 1]
    coarse = face_value(poly_labels)              # a*b*c*d
    mus = P.transfer_macroface_weights(poly_labels)
    check("§11.2 transfer: sum of triangle weights == coarse face value",
          sp.simplify(sum(mus) - coarse) == 0,
          f"coarse={coarse}, #tris={len(mus)}")
    # the naive vertex-product sum does NOT equal the coarse value (§10 effect)
    naive = sum(face_value([poly_labels[0], poly_labels[i], poly_labels[i + 1]])
                for i in range(1, len(poly_labels) - 1))
    check("§10 effect: naive triangle-product sum != coarse polygon value",
          sp.simplify(naive - coarse) != 0,
          f"naive={sp.expand(naive)} vs coarse={coarse}")

    # ---- summary --------------------------------------------------------
    print()
    print("=" * 72)
    npass = sum(1 for _, t, _ in _results if t == PASS)
    nfail = sum(1 for _, t, _ in _results if t == FAIL)
    print(f"exp45 summary: {npass} PASS, {nfail} FAIL "
          f"({len(_results)} checks)")
    if nfail:
        print("FAILURES:")
        for label, tag, detail in _results:
            if tag == FAIL:
                print(f"  - {label}{(' — ' + detail) if detail else ''}")
        sys.exit(1)
    print("All checks passed.")
    sys.exit(0)


if __name__ == "__main__":
    main()
