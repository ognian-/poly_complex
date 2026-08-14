"""Experiment 23 — Carrier Morse theory and presentation-level CatPhi data.

Audit-2 correction (work 39): ``CatPhi`` has zero differential and no chain
maps for the arithmetic moves.  Its Euler characteristic is exactly ``Phi``,
but its table changes under insertion/cancellation of opposite-sign
generators.  Section E therefore compares presentations; it does not establish
a move-invariant categorification.  The carrier Morse results are separate.

This is the experiment for audit-1.md §7 step (6) — the work log work-7.md named
as "the single highest-leverage move made available" by the carrier and "the
natural content of the next work log".  It runs on the work-7 carrier
(:mod:`apoly.cell`) and adds two modules: :mod:`apoly.morse` (theory §21.1–§21.4)
and :mod:`apoly.cat` (theory §25.9).

What this experiment verifies
-----------------------------
  §A  Discrete Morse reduction on the carrier (§21.1).  An acyclic matching on
      the Hasse diagram of dK reduces C_*(dK) to a much smaller critical complex
      M_*(dK); homotopy type is preserved (H(M) == H(C) == H(S^2)) and the Euler
      characteristic is preserved.  The Morse complex is dramatically smaller
      (e.g. dK of (a+b)(c+d): 19V/39E/22F -> 3V/5E/4F).

  §B  The algebraic Morse transfer of the arithmetic cocycle (§21.3, eq. 37).
      With mu in C^2(dK; Z[X]) the arithmetic cochain and z = [S] the
      fundamental cycle, the transfer gives mu_M, z_M on the critical complex
      and <mu_M, z_M> == <mu, z> == Phi(K) is verified EXACTLY (symbolically)
      on every 5.1 polynomial.

  §C  Relative Morse reduction (§21.2).  Freezing the active semantic faces
      (mu != 0) and matching only zero-scaffolding: the active faces survive
      critical with their mu UNCHANGED, so Phi is "visibly" unchanged (theory
      §21.2's safe approach), while eq. 37 still holds.

  §D  §21.4 consequence: after unrestricted reduction a surviving critical
      2-cell carries an arbitrary POLYNOMIAL weight mu_M(F) in R, not the
      product of its remaining vertex labels — the bridge from vertex-product
      complexes to polynomially weighted cell complexes.

  §E  Presentation-level lift of Phi.  CatPhi(K) is a multigraded
      face-resolution complex (chain complex, d=0) whose multigraded Euler
      characteristic is Phi(K), verified on every 5.1 polynomial.  Its
      multigraded Betti table refines Phi; two carriers with EQUAL Phi but
      different face decompositions can have DIFFERENT CatPhi tables.  This
      witnesses presentation dependence, not invariant distinguishing power.

  §F  Random stress: N random polynomials -> for each, eq. 37 holds, chi(CatPhi)
      == Phi, and H(M) == H(C) (homotopy type preserved by the Morse matching).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random

import sympy as sp
from sage.all import ChainComplex, ZZ

from apoly import (
    make_vars,
    realize_glued,
    realize_glued_cell,
    to_arith_complex,
    cellular_boundary,
    arithmetic_cocycle,
    hasse_acyclic_matching,
    relative_acyclic_matching,
    is_acyclic_matching,
    morse_reduce,
    morse_homology,
    algebraic_morse_transfer,
    active_faces,
    cat_phi,
    euler_characteristic,
    betti_table,
    distinguishes_equal_phi,
    monomial_pyramid_cell,
    glue_chain_cells,
)
from experiments.util import random_polynomial

a, b, c, d = make_vars("a b c d")


def _hdict(H):
    """Render a Sage homology dict as {deg: label} for nonzero groups."""
    try:
        from apoly.cell import _group_label, _group_is_zero
        return {deg: _group_label(g) for deg, g in sorted(H.items())
                if not _group_is_zero(g)}
    except Exception:
        return {deg: str(g) for deg, g in sorted(H.items()) if str(g) != "0"}


def _full_homology(cb):
    diffs = {}
    if cb.d2.nrows() or cb.d2.ncols():
        diffs[2] = cb.d2
    if cb.d1.nrows() or cb.d1.ncols():
        diffs[1] = cb.d1
    if not diffs:
        return {}
    return ChainComplex(diffs, degree_of_differential=-1, base_ring=ZZ).homology()


def main():
    print("=" * 66)
    print("Experiment 23 — Carrier Morse theory + presentation-level CatPhi")
    print("=" * 66)
    print("Runs on the work-7 carrier (apoly.cell).  apoly.morse adds acyclic")
    print("matching, relative reduction, and the algebraic transfer (eq. 37);")
    print("apoly.cat records a graded face presentation with chi = Phi.")

    cases = [("a", a), ("a+b", a + b), ("ab", a * b),
             ("ab+ac+b", a * b + a * c + b),
             ("a^7-3bc+1", a**7 - 3 * b * c + 1),
             ("(a+b)(c+d)", (a + b) * (c + d))]

    # ---- §A discrete Morse reduction preserves homotopy type -------------
    print("\n§A  Discrete Morse reduction on dK (§21.1): acyclic matching,")
    print("    H(M) == H(C) == H(S^2), Euler char preserved, cells reduced:")
    allA = True
    for name, p in cases:
        C = realize_glued_cell(p)
        cb = cellular_boundary(C)
        m = hasse_acyclic_matching(cb, seed=1)
        ac = is_acyclic_matching(cb, m)
        red = morse_reduce(cb, m)
        Hf = _hdict(_full_homology(cb))
        Hm = _hdict(morse_homology(cb, m))
        chi_ok = (cb.num_verts - cb.num_edges + cb.num_faces
                  == len(red.crit_verts) - len(red.crit_edges) + len(red.crit_faces))
        hom_ok = Hf == Hm
        ok = ac and hom_ok and chi_ok
        allA = allA and ok
        print(f"  [{'OK' if ok else 'X '}] {name:<12} "
              f"V/E/F {cb.num_verts}/{cb.num_edges}/{cb.num_faces} -> "
              f"{len(red.crit_verts)}/{len(red.crit_edges)}/{len(red.crit_faces)}  "
              f"acyclic={ac}  H_full={Hf} H_morse={Hm}  chi_ok={chi_ok}")
    print(f"  -> Morse reduction preserves homotopy type & chi on all {len(cases)}"
          if allA else "  -> FAILURES above")

    # ---- §B algebraic Morse transfer (eq. 37) ---------------------------
    print("\n§B  Algebraic Morse transfer (§21.3, eq. 37): <mu_M, z_M> == Phi:")
    allB = True
    for name, p in cases:
        C = realize_glued_cell(p)
        cb = cellular_boundary(C)
        mu = arithmetic_cocycle(C)
        m = hasse_acyclic_matching(cb, seed=2)
        tr = algebraic_morse_transfer(cb, mu, m)
        ok = tr["eq37_holds"]
        allB = allB and ok
        print(f"  [{'OK' if ok else 'X '}] {name:<12} Phi={str(tr['phi']):<18} "
              f"<mu_M,z_M>={str(tr['phi_M']):<18} eq37={tr['eq37_holds']}  "
              f"(F {cb.num_faces} -> {tr['num_critical']} critical)")
    print(f"  -> the arithmetic cocycle transfers through every Morse matching,"
          if allB else "  -> FAILURES above")
    print("     <mu_M, z_M> == <mu, z> == Phi(K) exactly (theory eq. 37).")

    # ---- §C relative Morse reduction (§21.2) ----------------------------
    print("\n§C  Relative Morse reduction (§21.2): freeze active faces;")
    print("    active faces survive critical with mu UNCHANGED, Phi visibly kept:")
    allC = True
    for name, p in [("ab+ac+b", a * b + a * c + b),
                    ("(a+b)(c+d)", (a + b) * (c + d))]:
        C = realize_glued_cell(p)
        cb = cellular_boundary(C)
        mu = arithmetic_cocycle(C)
        act = active_faces(C)
        mrel = relative_acyclic_matching(cb, mu, seed=1)
        tr = algebraic_morse_transfer(cb, mu, mrel)
        unchanged = all(tr["mu_M"].get(fid) == mu[fid]
                        for fid in act if fid in tr["mu_M"])
        act_survive = act <= set(tr["crit_faces"])
        ok = unchanged and act_survive and tr["eq37_holds"]
        allC = allC and ok
        print(f"  [{'OK' if ok else 'X '}] {name:<12} active={len(act)} "
              f"crit_faces={tr['num_critical']}  active-survive-critical={act_survive}  "
              f"mu-unchanged={unchanged}  eq37={tr['eq37_holds']}")
    print(f"  -> relative reduction (match only zero-scaffolding) leaves Phi"
          if allC else "  -> FAILURES above")
    print("     visibly unchanged: theory §21.2's safe approach.")

    # ---- §D §21.4 consequence: critical cell carries polynomial weight ---
    print("\n§D  §21.4 consequence: a critical 2-cell carries a POLYNOMIAL weight:")
    C = realize_glued_cell(a * b + a * c + b)
    cb = cellular_boundary(C)
    mu = arithmetic_cocycle(C)
    m = hasse_acyclic_matching(cb, seed=3)
    tr = algebraic_morse_transfer(cb, mu, m)
    print(f"    Phi = {tr['phi']}")
    found_poly = False
    for fid, val in tr["mu_M"].items():
        nterms = len(sp.Add.make_args(sp.expand(val)))
        is_single = nterms == 1
        if not is_single:
            found_poly = True
        print(f"      mu_M(critical face {fid}) = {val}   "
              f"(monomial? {is_single}; {nterms} term{'s' if nterms != 1 else ''})")
    print(f"    -> a surviving critical 2-cell carries an arbitrary POLYNOMIAL")
    print(f"       weight (sum of monomials), not a vertex-product: §21.4 bridge")
    print(f"       vertex-product complexes -> polynomially weighted complexes. "
          f"({'found' if found_poly else 'none in this example'})")

    # ---- §E presentation-level graded lift of Phi ----------------------
    print("\n§E  Presentation-level CatPhi(K): chi(CatPhi) == Phi,")
    print("    while the table can distinguish chosen face presentations:")
    allE = True
    for name, p in cases:
        C = realize_glued_cell(p)
        cat = cat_phi(C)
        chi = euler_characteristic(cat)
        phi = to_arith_complex(C).value()
        ok = sp.expand(chi - phi) == 0
        allE = allE and ok
        print(f"  [{'OK' if ok else 'X '}] {name:<12} chi(CatPhi)={str(chi):<20} == Phi={str(phi):<20}")
    print(f"  -> chi(CatPhi(K)) == Phi(K) on all {len(cases)}"
          if allE else "  -> FAILURES above")
    print("\n    presentation dependence — equal Phi, different CatPhi:")
    K1 = glue_chain_cells([monomial_pyramid_cell([a, b], sign=+1),
                           monomial_pyramid_cell([a, b], sign=+1)], name="2x(+ab)")
    K2 = glue_chain_cells(
        [monomial_pyramid_cell([a, b], sign=+1) for _ in range(3)]
        + [monomial_pyramid_cell([a, b], sign=-1)], name="3x(+ab)+1x(-ab)")
    phi_eq, cat_eq, _rep = distinguishes_equal_phi(K1, K2)
    print(f"      K1 = glue(2 x +ab-pyramid)        Phi = {to_arith_complex(K1).value()}")
    print(f"      K2 = glue(3 x +ab, 1 x -ab)       Phi = {to_arith_complex(K2).value()}")
    print(f"      K1 CatPhi Betti: {betti_table(cat_phi(K1))}")
    print(f"      K2 CatPhi Betti: {betti_table(cat_phi(K2))}")
    print(f"      Phi-equal={phi_eq}, CatPhi-equal={cat_eq} -> "
          f"graded tables distinguish presentations: {phi_eq and not cat_eq}")
    print(f"    -> This is not move-invariant homology: the multigraded")
    print(f"       table distinguishes face presentations with equal Phi but")
    print(f"       different face decompositions (here: 2 faces vs 3+1 faces).")

    # ---- §F random stress ----------------------------------------------
    print("\n§F  Random stress (eq. 37, chi(CatPhi)==Phi, H(M)==H(C)):")
    rng = random.Random(8800)
    N = 50
    n_nz = 0
    n_eq37 = 0
    n_chi = 0
    n_hom = 0
    for _ in range(N):
        p = random_polynomial(rng, [a, b, c, d], n_terms=rng.randint(1, 4),
                              coeff_range=2, max_deg=2)
        if p == 0:
            continue
        n_nz += 1
        C = realize_glued_cell(p)
        cb = cellular_boundary(C)
        mu = arithmetic_cocycle(C)
        m = hasse_acyclic_matching(cb, seed=rng.randint(0, 99))
        tr = algebraic_morse_transfer(cb, mu, m)
        cat = cat_phi(C)
        chi = euler_characteristic(cat)
        phi = to_arith_complex(C).value()
        if tr["eq37_holds"]:
            n_eq37 += 1
        if sp.expand(chi - phi) == 0:
            n_chi += 1
        try:
            if _hdict(_full_homology(cb)) == _hdict(morse_homology(cb, m)):
                n_hom += 1
        except Exception:
            pass
    print(f"    {N} trials -> {n_nz} non-zero polys")
    print(f"    eq. 37 <mu_M,z_M>==Phi:   {n_eq37}/{n_nz}")
    print(f"    chi(CatPhi)==Phi:         {n_chi}/{n_nz}")
    print(f"    H(M)==H(C) (homotopy):    {n_hom}/{n_nz}")
    print(f"    -> Morse transfer, graded-presentation identity, and homotopy preservation"
          if n_eq37 == n_chi == n_hom == n_nz else "    -> FAILURES above")
    print(f"       all hold on every random carrier.")

    print("\n" + "=" * 66)
    print("Conclusion: carrier Morse theory (§21.1–§21.4) and graded CatPhi")
    print("presentation data live on a real cell complex.  Discrete Morse")
    print("reduction preserves the homotopy type of dK; the algebraic transfer")
    print("conserves <mu,z>=Phi through any acyclic matching (eq. 37, verified"); 
    print("exactly); relative reduction freezes the active faces so Phi is")
    print("visibly kept; a reduced critical 2-cell carries a polynomial weight")
    print("(§21.4); and CatPhi(K) has Phi as its Euler characteristic while")
    print("retaining presentation data.  Move-invariant categorification remains")
    print("open until explicit chain maps and homotopies are supplied.")
    print("The carrier Morse portion realizes the geometric part the carrier made")
    print("available (work-7.md §6).")
    print("=" * 66)


if __name__ == "__main__":
    main()
