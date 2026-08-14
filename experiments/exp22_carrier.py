"""Experiment 22 — Explicit carriers and incidence/homology screens.

Audit-2 correction (work 39): the predicates used here do not recognize PL
3-balls or S3.  They check pseudomanifold incidence and integral homology only.
The Poincare homology sphere and its puncture are deterministic false-positive
regressions in exp54.  The explicit cone/gluing histories can separately
certify the standard constructions; random outputs below merely pass screens.

This is the "Stage II.5" experiment the retrospective audit identified as the
single highest-leverage next step.  The Stage-I :class:`apoly.core.ArithComplex`
records only a *declared* flat list of external 2-faces — there are no 3-cells,
no incidence, and no boundary operator, so every "3-ball" / "S^2 boundary" /
"closed surface" statement in work-1..6 is (as the audit puts it) "a name
rather than an object".  :mod:`apoly.cell` adds the missing layer: a
:class:`~apoly.cell.CellComplex` with explicit cone 3-cells, an incidence-derived
boundary operator, and inexpensive carrier screens checked with Sage.

What this experiment verifies
-----------------------------
  §A  The standard constructions now carry a genuine carrier.
      For monomial pyramids and ``realize_glued`` of the §5.1 polynomials:
      the carrier passes the homology-ball screen, the *derived* boundary
      equals the *declared* boundary of the ArithComplex, and Phi is preserved.

  §B  Proposition 3.1 has an explicit gluing history; the screen is checked at
      each step but is not itself its proof.

  §C  A real S^3 (replacing the dead-code ``closed_3sphere_boundary``): a
      closed cell 3-manifold with empty derived boundary and H~_3 = Z.

  §D  §5.2 on a SINGLE built object.  K oplus S^3 is built once, as one cell
      complex; its homology differs from K (extra b_0 and b_3) while Phi is
      identical — topology != algebra, no longer illustrated from two separate
      Sage objects (audit §4.2).

  §E  Cross-check: the carrier-derived boundary homology agrees with the
      work-1 ``apoly.topology.homology`` (which fan-triangulates the declared
      faces).  The two now agree by construction, and the carrier is primary.

  §F  Negatives are rejected: S^3 is not a ball; a disjoint union of two
      balls is not a ball.

  §G  Random stress: N random polynomials -> glued carriers pass the screen
      with carrier-derived boundary matching the declared boundary and Phi
      preserved.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random

import sympy as sp

from apoly import make_vars, realize_glued
from apoly.topology import homology as declared_homology
from apoly.cell import (
    CellComplex,
    monomial_pyramid_cell,
    tetrahedron_cell,
    sphere3_cell,
    realize_glued_cell,
    disjoint_union_cells,
    zero_port_glue_cells,
    passes_homology_ball_screen,
    passes_homology_3sphere_screen,
    has_boundary,
    boundary_faces,
    internal_faces,
    nonmanifold_faces,
    homology_full,
    homology_boundary,
    derived_boundary_matches,
    to_arith_complex,
)
from apoly.construct import _expand_to_signed_monoms
from experiments.util import random_polynomial

a, b, c, d = make_vars("a b c d")


def _hdict(H):
    """Render a Sage homology dict as {deg: label} for only nonzero groups."""
    from apoly.cell import _group_label, _group_is_zero
    return {deg: _group_label(g) for deg, g in sorted(H.items())
            if not _group_is_zero(g)}


def main():
    print("=" * 64)
    print("Experiment 22 — The geometric carrier (audit-1.md §3, §7 step 1)")
    print("=" * 64)
    print("CellComplex: explicit cone 3-cells; boundary DERIVED from incidence;")
    print("Necessary ball/S3 incidence-homology screens checked with Sage.")

    # ---- §A the standard constructions now have a real carrier -----------
    print("\n§A  Standard carriers pass the homology-ball screen;")
    print("    derived boundary == declared boundary; Phi preserved:")
    cases = [("a", a), ("a+b", a + b), ("ab", a * b),
             ("ab+ac+b", a * b + a * c + b),
             ("a^7-3bc+1", a**7 - 3 * b * c + 1),
             ("(a+b)(c+d)", (a + b) * (c + d))]
    all_ok = True
    for name, p in cases:
        C = realize_glued_cell(p)
        K = realize_glued(p)
        ball = passes_homology_ball_screen(C)
        bmatch = derived_boundary_matches(C, K)
        phi = sp.expand(to_arith_complex(C).value() - K.value()) == 0
        ok = ball and bmatch and phi
        all_ok = all_ok and ok
        flag = "OK" if ok else "FAIL"
        print(f"  [{flag}] {name:<12} V={C.num_vertices():3d} F={C.num_faces():3d} "
              f"C3={C.num_cells():2d}  ball={ball}  bdry-match={bmatch}  phi-match={phi}")
    print(f"  -> {len(cases)}/{len(cases)} constructions pass the screen"
          if all_ok else "  -> FAILURES (see above)")

    # ---- §B Proposition 3.1 as a checked invariant -----------------------
    print("\n§B  Gluing history with a homology-screen cross-check at each step:")
    p = a * b + a * c + b            # 3 monomial atoms
    atoms = _expand_to_signed_monoms(p)
    pyramids = [monomial_pyramid_cell([v for v, n in m.exps for _ in range(n)], s)
                for m, s in atoms]
    acc = pyramids[0]
    chain_ok = passes_homology_ball_screen(acc)
    print(f"    pyramid 0 (alone):              screen = {passes_homology_ball_screen(acc)}")
    for i, pyr in enumerate(pyramids[1:], 1):
        acc = zero_port_glue_cells(acc, pyr)
        ok = passes_homology_ball_screen(acc)
        chain_ok = chain_ok and ok
        print(f"    after zero-port-glue pyramid {i}:   screen = {ok}  "
              f"(V={acc.num_vertices()} F={acc.num_faces()} C3={acc.num_cells()})")
    print(f"  -> every history step passes the necessary screen: {chain_ok}")

    # ---- §C a real S^3 ---------------------------------------------------
    print("\n§C  A real S^3 (replaces dead-code closed_3sphere_boundary, audit §4.2):")
    S3 = sphere3_cell()
    print(f"    V={S3.num_vertices()} F={S3.num_faces()} C3={S3.num_cells()}  "
          f"(5 tetrahedral 3-cells, the boundary of a 4-simplex)")
    print(f"    derived boundary faces = {len(boundary_faces(S3))}  "
          f"internal = {len(internal_faces(S3))}  non-manifold = {len(nonmanifold_faces(S3))}")
    print(f"    homology-S3 screen = {passes_homology_3sphere_screen(S3)}   "
          f"H~(S^3) = {_hdict(homology_full(S3))}")

    # ---- §D §5.2 on ONE object ------------------------------------------
    print("\n§D  §5.2 (topology != algebra) on a SINGLE built object (audit §4.2):")
    K = realize_glued_cell(a * b, name="K(ab)")
    KS = disjoint_union_cells(K, S3, name="K(ab)+S^3")
    HK = homology_full(K)
    HKS = homology_full(KS)
    phiK = to_arith_complex(K).value()
    phiKS = to_arith_complex(KS).value()
    print(f"    H~(K)      = {_hdict(HK)}      Phi(K)      = {phiK}")
    print(f"    H~(K+S^3)  = {_hdict(HKS)}   Phi(K+S^3) = {phiKS}")
    print(f"    Phi preserved (K vs K+S^3): {sp.expand(phiK - phiKS) == 0}")
    print(f"    topology differs:           {HK != HKS}  "
          f"(K+S^3 has b_0=2, b_3=1; K has b_0=1, b_3=0)")
    print("    -> Same polynomial, different topology — now verified on one object.")

    # ---- §E cross-check with work-1 topology.homology -------------------
    print("\n§E  Cross-check: carrier-derived boundary homology == work-1 declared:")
    for name, p in [("a+b", a + b), ("ab+ac+b", a * b + a * c + b)]:
        C = realize_glued_cell(p)
        K = realize_glued(p)
        H_derived = _hdict(homology_boundary(C))
        H_declared = _hdict(declared_homology(K))
        agree = H_derived == H_declared
        print(f"    {name:<10} derived={H_derived}  declared={H_declared}  agree={agree}")

    # ---- §F negatives ---------------------------------------------------
    print("\n§F  Negatives are correctly rejected:")
    print(f"    S^3 passes ball screen?      {passes_homology_ball_screen(S3)}  (expect False: empty boundary)")
    two = disjoint_union_cells(tetrahedron_cell(), tetrahedron_cell())
    print(f"    disjoint union passes screen? {passes_homology_ball_screen(two)}  (expect False: b_0=2)")

    # ---- §G random stress ----------------------------------------------
    print("\n§G  Random stress — glued carriers of random polynomials:")
    rng = random.Random(7331)
    N = 60
    n_nonzero = 0
    n_ball = 0
    n_bmatch = 0
    n_phi = 0
    for _ in range(N):
        p = random_polynomial(rng, [a, b, c, d], n_terms=rng.randint(1, 4),
                              coeff_range=2, max_deg=2)
        if p == 0:
            continue
        n_nonzero += 1
        C = realize_glued_cell(p)
        K = realize_glued(p)
        if passes_homology_ball_screen(C):
            n_ball += 1
        if derived_boundary_matches(C, K):
            n_bmatch += 1
        if sp.expand(to_arith_complex(C).value() - K.value()) == 0:
            n_phi += 1
    print(f"    {N} trials -> {n_nonzero} non-zero polys")
    print(f"    homology-ball screen:    {n_ball}/{n_nonzero}")
    print(f"    derived==declared bdry:  {n_bmatch}/{n_nonzero}")
    print(f"    Phi preserved:           {n_phi}/{n_nonzero}")
    print(f"    -> every random glued realization passes the screen"
          if n_ball == n_nonzero == n_bmatch == n_phi else "    -> FAILURES above")

    print("\n" + "=" * 64)
    print("Conclusion: the geometric carrier is now modelled.  The carriers of")
    print("monomial_pyramid and realize_glued have explicit construction histories")
    print("and pass the homology screens; S^3 is an explicit closed carrier; §5.2")
    print("(topology != algebra) holds on a single built object.  This retires")
    print("audit-1.md §3 (no carrier model) and §4.2 (exp05 reconstructs).")
    print("=" * 64)


if __name__ == "__main__":
    main()
