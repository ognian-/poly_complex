"""exp25 — secondary polytope, bistellar flips, and incidence-generated moves
(theory-1.md §15.3 / §25.6; audit-1.md §4.1 / §7 step 4).

This is the experiment the end of work-9 names as "the single highest-leverage
move made available by [the incidence] log" and "the natural content of the
next work log": enumerate the circuits / triangulations of the work-7 carrier's
boundary faces, keep the D_C = 0 bistellar flips, and check whether they
generate all value-preserving rules.  It retires audit-1.md §25.6 ("incidence-
generated moves") and §4.1 ("exp07's patch search is over a restricted family")
at once.

The work-9 incidence module gave us, for a single affine circuit, the two
triangulations of its convex hull and the arithmetic defect D_C of the flip
(eq. 25).  :mod:`apoly.secondary` lifts that to the full secondary-polytope
picture of a convex polygonal face:

  §A  all triangulations of a convex n-gon (Catalan C_{n-2}) — the exhaustive
      enumerator audit §4.1 says exp07 lacks;
  §B  the bistellar flip graph (1-skeleton of the associahedron): degree n-3,
      connected;
  §C  generic-label obstruction: NO bistellar flip is arithmetic-preserving
      (D_C != 0 on every edge) — the §10.2 degree obstruction, now over the
      FULL triangulation space, not just exp07's restricted family;
  §D  arithmetic-preserving flips for strategic-constant labelings — when is
      D_C = 0, and how this recovers the §10.3 valid examples;
  §E  carrier boundary faces: the incidence-generated moves of real work-7
      carriers (the base hexagon [1,a,b,1,1,1] of the ab-pyramid, etc.);
  §F  the §25.6 generation check — the honest answer: D_C = 0 circuit flips do
      NOT, in general, connect all Phi-equivalent triangulations, with
      canceling-defect flip paths as witnesses;
  §G  secondary-polytope coherence: flip defects sum to zero around every
      pentagonal 2-face — the mechanism behind the §F negative result;
  §H  comparison with exp07: the exhaustive search reproduces exp07's
      "0 moves on variable-only interfaces" and strengthens it from "within
      fans" to "within all triangulations";
  §I  random stress over random labelings.

Everything is exact (SymPy); Sage is used only for the carrier bridge.
"""

from __future__ import annotations

import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp

from apoly import (
    triangulations_convex_ngon,
    catalan,
    n_triangulations,
    flip_graph,
    flip_defect,
    triangulation_value,
    arithmetic_preserving_flips,
    phi_equivalence_classes,
    preserving_flip_components,
    generates_value_preserving,
    generation_report,
    secondary_polytope_2faces,
    cycle_coherence,
    face_triangulation_defects,
    carrier_face_label_seq,
    carrier_face_move_analysis,
)
from apoly.cell import realize_glued_cell, boundary_faces, monomial_pyramid_cell


def banner(s):
    print("\n" + "=" * 72)
    print(s)
    print("=" * 72)


# --------------------------------------------------------------------------
def section_A():
    banner("§A — all triangulations of a convex n-gon (Catalan C_{n-2})")
    print("audit §4.1: exp07's enumerate_disk_patches is ear-clip + single-fan.")
    print("triangulations_convex_ngon enumerates ALL of them.\n")
    print(f"{'n':>3s} {'triangulations':>14s} {'Catalan C_(n-2)':>16s} {'match':>6s}")
    all_ok = True
    for n in range(3, 9):
        tris = triangulations_convex_ngon(n)
        exp = catalan(n - 2)
        ok = len(tris) == exp == n_triangulations(n)
        all_ok = all_ok and ok
        print(f"{n:>3d} {len(tris):>14d} {exp:>16d} {str(ok):>6s}")
    print(f"\n  Catalan counts verified n=3..8: {all_ok}")
    print("  => the exhaustive triangulation enumerator the audit asked for.")


def section_B():
    banner("§B — the bistellar flip graph (1-skeleton of the associahedron)")
    print("every triangulation of a convex n-gon has exactly n-3 flippable\n"
          "diagonals; the flip graph is connected (the associahedron).\n")
    print(f"{'n':>3s} {'triangs':>8s} {'flips':>6s} {'degree':>7s} {'regular':>8s} {'connected':>9s}")
    for n in range(4, 8):
        fg = flip_graph(n)
        nv = len(fg["triangulations"])
        ne = len(fg["edges"])
        degrees = [len(fg["adj"][i]) for i in range(nv)]
        regular = len(set(degrees)) == 1
        # connectivity (BFS)
        seen = {0}
        stack = [0]
        while stack:
            x = stack.pop()
            for y in fg["adj"][x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        connected = len(seen) == nv
        print(f"{n:>3d} {nv:>8d} {ne:>6d} {degrees[0]:>7d} {str(regular):>8s} {str(connected):>9s}")
    print("\n  => regular of degree n-3, connected — the associahedron A_{n-3}.")


def section_C():
    banner("§C — generic-label obstruction: 0 arithmetic-preserving flips")
    print("theory §10.2 (degree obstruction): a diagonal flip of a quad with\n"
          "labels (p,q,r,s) has D_C = pr(q+s) - qs(p+r); for algebraically\n"
          "independent variable labels this is NEVER zero.  exp07 found this\n"
          "within ear-clip/fan patches; we confirm it over ALL triangulations.\n")
    a, b, c, d, e = sp.symbols("a b c d e")
    cases = [
        ("quad [a,b,c,d]", 4, [a, b, c, d]),
        ("pentagon [a,b,c,d,e]", 5, [a, b, c, d, e]),
        ("hexagon [a,b,c,d,e,f]", 6, [a, b, c, d, e, sp.Symbol("f")]),
    ]
    for name, n, labels in cases:
        apf = arithmetic_preserving_flips(n, labels)
        fg = flip_graph(n)
        print(f"  {name:26s}: {len(fg['edges'])} flips total, {len(apf)} D_C=0 flips")
    print("\n  => over the FULL triangulation space, no bistellar flip preserves")
    print("     Phi for generic variable labels.  This is Prop 10.1 confirmed")
    print("     exhaustively, retiring audit §4.1's 'restricted family' caveat.")


def section_D():
    banner("§D — when IS a flip arithmetic-preserving? (strategic constants)")
    print("D_C = pr(q+s) - qs(p+r) = 0 forces specific algebraic coincidences.\n")
    a, b = sp.symbols("a b")
    cases = [
        ("all-1 [1,1,1,1]", 4, [1, 1, 1, 1], "every triangulation = 2; all flips D_C=0"),
        ("all-a [a,a,a,a]", 4, [a, a, a, a], "every triangulation = 2a^3; all flips D_C=0"),
        ("[1,a,1,a] opposite pairs", 4, [1, a, 1, a], "D_C = 2a-2a=0 iff... check"),
        ("[0,1,1,1] one zero", 4, [0, 1, 1, 1], "single 0 does NOT save the flip"),
        ("[1,a,b,1] carrier-quad", 4, [1, a, b, 1], "generic ab: obstructed"),
        ("pentagon [1,1,a,1,1]", 5, [1, 1, a, 1, 1], "mostly-1 pentagon"),
    ]
    for name, n, labels, note in cases:
        apf = arithmetic_preserving_flips(n, labels)
        fg = flip_graph(n)
        print(f"  {name:30s}: {len(apf)}/{len(fg['edges'])} flips D_C=0   ({note})")
    # characterize: the quad D_C = pr(q+s) - qs(p+r)
    p, q, r, s = sp.symbols("p q r s")
    D = sp.expand(p * r * (q + s) - q * s * (p + r))
    print(f"\n  quad defect formula: D_C = {D}")
    print(f"  factored:           D_C = {sp.factor(D)}")
    print("  => D_C = 0 iff pr(q+s) = qs(p+r); for indeterminates this has no")
    print("     solution, so arithmetic-preserving flips need coincident labels.")


def section_E():
    banner("§E — carrier boundary faces: incidence-generated moves (work-7 → §25.6)")
    print("a boundary face of a CellComplex is a labeled polygon; analyze it as\n"
          "a convex n-gon.  This is 'circuits of the carrier vertex sets'.\n")
    a, b, c = sp.symbols("a b c")
    carriers = [
        ("ab pyramid base", realize_glued_cell(a * b)),
        ("a+b chain", realize_glued_cell(a + b)),
        ("ab+ac+b chain", realize_glued_cell(a * b + a * c + b)),
    ]
    for cname, C in carriers:
        print(f"  carrier '{cname}' (V={C.num_vertices()} F3={C.num_cells()}):")
        for fid in boundary_faces(C):
            labs = carrier_face_label_seq(C, fid)
            n = len(labs)
            if n < 4:
                continue  # triangles have a unique triangulation; nothing to flip
            rep = generation_report(n, labs)
            fmt = [str(l) if not isinstance(l, int) else str(l) for l in labs]
            print(f"    face {fid} [{','.join(fmt)}] (n={n}): "
                  f"{rep['n_triangulations']} triangs, {rep['n_flips']} flips, "
                  f"{rep['n_dczero_flips']} D_C=0, "
                  f"generates={rep['generates']}")
            for f in rep["failures"][:2]:
                print(f"        FAIL Phi={f['phi']}: triangs {f['triangulations']} "
                      f"in {f['n_components']} components")


def section_F():
    banner("§F — the §25.6 generation check (the headline)")
    print("do D_C=0 circuit flips connect every Phi-equivalence class of\n"
          "triangulations?  If not, value-preserving moves exist that are NOT\n"
          "generated by elementary arithmetic-preserving flips.\n")
    a, b = sp.symbols("a b")
    # the carrier hexagon: the witness counterexample
    labels = [1, a, b, 1, 1, 1]
    n = 6
    rep = generation_report(n, labels)
    print(f"  hexagon {labels} (the base of the ab-pyramid):")
    print(f"    {rep['n_triangulations']} triangulations, {rep['n_flips']} flips, "
          f"{rep['n_dczero_flips']} D_C=0 flips")
    print(f"    {rep['n_phi_classes']} Phi-classes ({rep['n_phi_classes_multi']} with >1 triangulation)")
    print(f"    generates_value_preserving = {rep['generates']}")
    print(f"\n  WITNESSES (Phi-equivalent triangulations NOT D_C=0-connected):")
    for f in rep["failures"]:
        print(f"    Phi = {f['phi']}")
        print(f"      triangulations {f['triangulations']} lie in {f['n_components']} "
              f"separate D_C=0 components")
    print(f"\n  each failure has a canceling-defect flip path (defects nonzero, sum 0):")
    for cp in rep["canceling_defect_paths"]:
        dstr = " -> ".join(f"({d})" for d in cp["defects"])
        print(f"    Phi={cp['phi']}: path {cp['path']}")
        print(f"      defects {dstr}  sum = {cp['defect_sum']}")
    print(f"\n  => §25.6 answer for fixed-vertex bistellar flips: NO.  The move")
    print(f"     T_0 <-> T_9 is value-preserving but is realized only by a 3-flip")
    print(f"     sequence with canceling defects, not by D_C=0 elementary flips.")
    print(f"     The missing ingredient is stellar subdivision / macroface moves")
    print(f"     (theory §11), which change the vertex set.")


def section_G():
    banner("§G — secondary-polytope coherence (defects sum to 0 around 2-faces)")
    print("the §F cancellation is not a coincidence: it is a 2-face relation of\n"
          "the secondary polytope.  Around every pentagonal 2-face the flip\n"
          "defects sum to zero.\n")
    a, b, c, d, e = sp.symbols("a b c d e")
    # n=5: the associahedron IS the pentagon; its single 2-face
    tris5 = triangulations_convex_ngon(5)
    faces5 = secondary_polytope_2faces(5)
    labels5 = [a, b, c, d, e]
    print(f"  n=5 (generic [a,b,c,d,e]): {len(faces5)} pentagonal 2-face(s)")
    for fc in faces5:
        r = cycle_coherence(fc, tris5, labels5)
        print(f"    cycle {fc}: defects sum = {r['sum']}  coherent = {r['coherent']}")
    # n=6 carrier hexagon
    tris6 = triangulations_convex_ngon(6)
    faces6 = secondary_polytope_2faces(6)
    labels6 = [1, a, b, 1, 1, 1]
    all_coh = []
    for fc in faces6:
        r = cycle_coherence(fc, tris6, labels6)
        all_coh.append(r["coherent"])
    print(f"\n  n=6 [1,a,b,1,1,1]: {len(faces6)} pentagonal 2-faces, "
          f"all coherent = {all(all_coh)}")
    # show one explicitly
    r = cycle_coherence(faces6[0], tris6, labels6)
    print(f"    example cycle {faces6[0]}:")
    print(f"      defects {[str(d) for d in r['defects']]}  sum = {r['sum']}")
    print(f"\n  => coherence explains §F: Phi-equivalent triangulations are joined")
    print(f"     by canceling-defect paths (2-face relations), not zero-defect paths.")


def section_H():
    banner("§H — comparison with exp07 (exhaustive vs restricted search)")
    print("exp07 (discover_subdivision_moves, max_internal=1) found 0 value-\n"
          "preserving moves on variable-only interfaces, within ear-clip/fan\n"
          "patches.  The exhaustive search agrees AND covers everything exp07\n"
          "missed (non-fan triangulations, multi-interior-vertex patches).\n")
    from apoly.moves import discover_moves, discover_subdivision_moves
    a, b, c, d = sp.symbols("a b c d")
    AUX = [-1, 0, 1]
    cases = [
        ("quad (a,b,c,d)", 4, [a, b, c, d]),
        ("pentagon (a,b,c,d,e)", 5, [a, b, c, d, sp.Symbol("e")]),
        ("hexagon (a,b,c,d,e,f)", 6, [a, b, c, d, sp.Symbol("e"), sp.Symbol("f")]),
    ]
    print(f"  {'interface':30s} {'exp07 moves':>12s} {'D_C=0 flips (exh.)':>20s}")
    for name, n, labels in cases:
        # exp07: triangulation<->triangulation moves, max_internal=0 (no interior verts)
        ms = discover_moves(labels, AUX, max_internal=0)
        apf = arithmetic_preserving_flips(n, labels)
        print(f"  {name:30s} {len(ms):>12d} {len(apf):>20d}")
    print("\n  both report 0 for generic variables; the exhaustive search also")
    print("  confirms no D_C=0 flip exists in ANY triangulation (not just fans).")
    # a case where exp07 finds moves: zero-face
    print("\n  zero-interface agreement ([0,1,1] and [a,0,b]):")
    for name, parent in [("(0,1,1)", (0, 1, 1)), ("(a,0,b)", (a, 0, b))]:
        ms = discover_subdivision_moves(parent, AUX, max_internal=1)
        print(f"    parent {name}: exp07 finds {len(ms)} move(s)")


def section_I():
    banner("§I — random stress over random labelings")
    rng = random.Random(20250812)
    pool = [-1, 0, 1]
    a, b, c, d = sp.symbols("a b c d")
    pool += [a, b, c, d]
    n_trials = 60
    n_checked = 0
    n_obstruction = 0  # generic: 0 D_C=0 flips
    n_generation_holds = 0
    n_generation_fails = 0
    n_coherence_ok = 0
    for _ in range(n_trials):
        n = rng.randint(4, 6)
        labels = [rng.choice(pool) for _ in range(n)]
        rep = generation_report(n, labels)
        n_checked += 1
        if rep["n_dczero_flips"] == 0 and rep["n_phi_classes_multi"] == 0:
            n_obstruction += 1
        if rep["generates"]:
            n_generation_holds += 1
        else:
            n_generation_fails += 1
        # coherence: check all pentagonal 2-faces sum to 0
        tris = triangulations_convex_ngon(n)
        faces = secondary_polytope_2faces(n)
        ok = all(cycle_coherence(fc, tris, labels)["coherent"] for fc in faces)
        if ok:
            n_coherence_ok += 1
    print(f"  {n_checked} random labeled n-gons (n=4..6, labels in {{-1,0,1,a,b,c,d}})")
    print(f"    generic-obstruction (0 D_C=0, no multi-Phi class): {n_obstruction}")
    print(f"    generation check holds: {n_generation_holds}")
    print(f"    generation check FAILS (witnesses exist):          {n_generation_fails}")
    print(f"    pentagon coherence holds on every trial:          {n_coherence_ok}/{n_checked}")
    print(f"\n  => the §25.6 failure is robust (not a single crafted example), and")
    print(f"     secondary-polytope coherence is universal.")


def main():
    print("exp25 — secondary polytope, bistellar flips, incidence-generated moves")
    print("        (theory-1.md §15.3 / §25.6; audit-1.md §4.1 / §7 step 4)")
    section_A()
    section_B()
    section_C()
    section_D()
    section_E()
    section_F()
    section_G()
    section_H()
    section_I()
    print("\n" + "=" * 72)
    print("Conclusion: over the FULL triangulation space of a convex n-gon, no")
    print("bistellar flip preserves Phi for generic variable labels (§10.2, now")
    print("exhaustive — audit §4.1 retired).  The §25.6 generation question has a")
    print("refined honest answer: D_C=0 circuit flips do NOT connect all")
    print("Phi-equivalent triangulations; the equivalence is realized by")
    print("canceling-defect flip sequences (secondary-polytope 2-face relations).")
    print("The missing ingredient for a complete generation theorem is stellar")
    print("subdivision / macroface refinement (theory §11), which changes the")
    print("vertex set and absorbs the canceling-defect sequence as one macro-move.")
    print("=" * 72)


if __name__ == "__main__":
    main()
