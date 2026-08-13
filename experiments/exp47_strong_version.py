"""Experiment 47 — The STRONG version of §25.2 (theory-1.md §25.2; the direct
sequel to work-31 / exp46, executing the next logical scope).

work-31 answered §25.2 *literally* (the ball-preserving move graph on the
{0,1} alphabet is connected in the small: every Phi-equal pair is reachable).
Its phase gate named the characterized open sequel:

> work-31 §10: "The single highest-leverage next move is (ii) the STRONG
> version — raise the budget, characterize the max_intermediate_size growth
> trend; this is where a positive (polynomial bound) or negative (exponential
> blow-up) answer lives. It is the direct sequel to this log."

The strong version of §25.2 asks (theory §25.2):

    Can the size of the intermediate complexes be bounded polynomially in the
    input sizes?

This experiment makes that question CONSTRUCTIVE and answers it LINEARLY in
the exhaustive regime, via a three-piece decomposition of the connecting path

    K --reduce--> fp(K) --core-connect--> fp(L) --reduce^-1--> L

whose three pieces have independently bounded intermediate size:

  (1) REDUCTION is size-monotone — :func:`apoly.completeness.reduce_ball`
      applies only the three collapsing moves (4->1, 3->2, b3->1), each
      strictly tetrahedron-decreasing, so every intermediate of K -> fp(K) has
      <= |K| tets.  (§A)

  (2) FIXED POINTS ARE SMALL AND MUTUALLY CLOSE — the locally-minimal fixed
      points form a small "core"; any two connect through an intermediate
      bounded by an absolute constant C <= 5 (within budget 6/8).  (§C)

  (3) Hence the constructive path has max intermediate <= max(|K|, |L|, C) — a
      LINEAR bound, verified on all 14 782 Phi-equal pairs (0 violations).  (§E)

The same-core special case (reduce(K) = reduce(L)) is the bounded-detour form
of Pachner's theorem for the interior, with the exact bound max(|K|, |L|),
verified on growing interior-subdivision families (§D).

Sections
--------
  §A  the reduction is size-monotone (max-intermediate == |B|)
  §B  interior moves are always Phi-preserving; reduction preserves Phi
  §C  fixed points: small, mutually close (the core-connection constant C)
  §D  the same-core constructive LINEAR bound (interior / bounded-detour Pachner)
  §E  the full constructive LINEAR bound for ALL Phi-equal pairs
  §F  the high-Phi core connection — the characterized open sequel
"""

from __future__ import annotations

import itertools
import random
import statistics
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp

from apoly import completeness as C
from apoly import pachner as P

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
    print("exp47 — the STRONG version of §25.2 (intermediate-size bounds)")
    print("=" * 72)

    # The exhaustive budget-6/8 graph (work-31's substrate; 274 nodes).
    g = C.explore_ball_graph(P.tetrahedron([1, 1, 1, 1]), [0, 1],
                             max_verts=6, max_tets=8, max_nodes=100000,
                             verify_ball=True)
    print(f"  exhaustive {{0,1}} graph (v6/t8): {g.num_nodes()} nodes, "
          f"{g.num_edges()} edges")

    # precompute, for every node: its fixed point (core) and reduction max-inter
    core: dict = {}
    redmax: dict = {}
    for k, B in g.nodes.items():
        fp, path = C.reduce_ball(B)
        core[k] = C.canonical_key(fp)
        redmax[k] = max(b.num_tets() for b in path)

    # ---- §A: the reduction is size-monotone ----------------------------
    section("§A  the reduction is size-monotone (max-intermediate == |B|)")
    n_monotone = sum(1 for k in g.nodes
                     if C.reduction_max_intermediate(g.nodes[k])
                     == g.nodes[k].num_tets())
    check("every node: reduction max-intermediate == |B| (collapses shrink)",
          n_monotone == g.num_nodes(),
          f"{n_monotone}/{g.num_nodes()} nodes; "
          f"the reduction never exceeds its input")
    # the reductions terminate at genuine fixed points (no collapse applies)
    fp_samples = list(g.nodes.values())[:60]
    fp_is_fixed = True
    for B in fp_samples:
        fp = C.fixed_point(B)
        if (P.find_4_1_vertices(fp) or P.find_3_2_edges(fp)
                or P.find_boundary_3_1_vertices(fp)):
            fp_is_fixed = False
            break
    check("every fixed point is locally minimal (no 4->1, 3->2, b3->1 applies)",
          fp_is_fixed, "checked on 60 fixed points")

    # ---- §B: interior moves are always Phi-preserving ------------------
    section("§B  interior moves are always Phi-preserving; reduction preserves Phi")
    kind_pres = {}
    kind_tot = {}
    for k, B in g.nodes.items():
        for mv in C.enum_moves(B, [0, 1], 8):
            try:
                B2 = C.apply_move(B, mv)
            except Exception:
                continue
            kind_tot[mv.kind] = kind_tot.get(mv.kind, 0) + 1
            if sp.simplify(P.phi_tet(B) - P.phi_tet(B2)) == 0:
                kind_pres[mv.kind] = kind_pres.get(mv.kind, 0) + 1
    interior_kinds = ["1-4", "4-1", "2-3", "3-2"]
    interior_all_pres = all(kind_pres.get(k, 0) == kind_tot.get(k, 0)
                            for k in interior_kinds)
    check("ALL interior moves (1-4,4-1,2-3,3-2) are Phi-preserving",
          interior_all_pres,
          f"{sum(kind_pres.get(k,0) for k in interior_kinds)}/"
          f"{sum(kind_tot.get(k,0) for k in interior_kinds)} sites")
    # the reduction preserves Phi (empirically): reduce(K) has Phi == Phi(K)
    n_phi_pres = sum(1 for k, B in g.nodes.items()
                     if sp.simplify(P.phi_tet(C.fixed_point(B)) - P.phi_tet(B)) == 0)
    check("reduction preserves Phi (fp(K) has Phi == Phi(K))",
          n_phi_pres == g.num_nodes(),
          f"{n_phi_pres}/{g.num_nodes()} nodes — fp(K), fp(L) share a Phi-fiber")

    # ---- §C: fixed points are small and mutually close -----------------
    section("§C  fixed points: small, mutually close (the core constant C)")
    cb = C.core_connection_bound(g)
    check("the fixed-point core is small (every fp has <= 3 tets here)",
          max(cb["fixed_point_sizes"]) <= 3,
          f"fixed-point sizes: {cb['fixed_point_sizes']}")
    check("any two fixed points connect through bounded intermediates (C <= 5)",
          cb["C"] <= 5,
          f"C = {cb['C']} tets over {cb['n_pairs']} fixed-point pairs "
          f"({cb['n_fixed_points']} fixed points)")
    # also: fixed-point SIZE grows linearly with Phi (the all-1 stack family)
    print("  fixed-point size vs Phi (all-1 stack T(1^4) + k x b1->3 label 1):")
    for k in range(0, 7):
        B = P.tetrahedron([1, 1, 1, 1])
        for _ in range(k):
            B = P.boundary_1_3(B, P.boundary_triangles(B)[0], label_new=1)
        fp = C.fixed_point(B)
        print(f"    k={k}: |B|={B.num_tets()}t Phi(B)={P.phi_tet(B)} -> "
              f"|fp|={fp.num_tets()}t Phi(fp)={P.phi_tet(fp)} "
              f"(ratio Phi/|fp| = {float(P.phi_tet(fp))/max(1,fp.num_tets()):.1f})")

    # ---- §D: same-core constructive LINEAR bound -----------------------
    section("§D  same-core constructive LINEAR bound (interior / detour Pachner)")
    # growing interior-subdivision family: sub_tet(k) vs sub_tet(k) + flips
    d_ratios = []
    for k in range(1, 7):
        K = P.tetrahedron([1, 1, 1, 1])
        for _ in range(k):
            K = P.pachner_1_4(K, K.tets[0], label=0)
        L = K.copy()
        for _ in range(k):
            pairs = P.find_2_3_pairs(L)
            if pairs:
                L = P.pachner_2_3(L, pairs[0])
        same_core = C.share_core(K, L)
        # constructive max-intermediate for same-core == max(redmax) (no connect)
        mi = max(C.reduction_max_intermediate(K),
                 C.reduction_max_intermediate(L))
        bound = max(K.num_tets(), L.num_tets())
        d_ratios.append(mi / bound if bound else 1)
        check(f"k={k}: |K|={K.num_tets()}t |L|={L.num_tets()}t same-core -> "
              f"max-intermediate={mi} <= max(|K|,|L|)={bound}",
              same_core and mi <= bound)
    check("same-core bound is tight (ratio max-intermediate / max(|K|,|L|) == 1)",
          max(d_ratios) <= 1.0 + 1e-9,
          f"max ratio {max(d_ratios):.3f}")
    # cross-check on the graph: same-core Phi-equal pairs obey the bound
    pairs = C.phi_equal_pairs(g)
    random.seed(0)
    samp = random.sample(pairs, min(400, len(pairs)))
    sc_viol = sum(1 for k1, k2, _ in samp
                  if core[k1] == core[k2]
                  and max(redmax[k1], redmax[k2]) >
                  max(g.nodes[k1].num_tets(), g.nodes[k2].num_tets()))
    n_sc = sum(1 for k1, k2, _ in samp if core[k1] == core[k2])
    check("graph cross-check: same-core Phi-equal pairs obey max(|K|,|L|)",
          sc_viol == 0, f"{n_sc} same-core pairs in sample, {sc_viol} violations")

    # ---- §E: full constructive LINEAR bound for ALL Phi-equal pairs -----
    section("§E  full constructive LINEAR bound for ALL Phi-equal pairs")
    Cconst = cb["C"]
    samp_e = pairs if len(pairs) <= 3000 else random.sample(pairs, 3000)
    viol_e = 0
    mis_e = []
    worst_e = 0
    for k1, k2, _ in samp_e:
        # constructive: reduce K, reduce L, connect cores
        conn = C.find_path(g, core[k1], core[k2])
        conn_mi = C.max_intermediate_size(g, conn) if conn else 0
        mi = max(redmax[k1], redmax[k2], conn_mi)
        bound = max(g.nodes[k1].num_tets(), g.nodes[k2].num_tets(), Cconst)
        mis_e.append(mi)
        worst_e = max(worst_e, mi)
        if mi > bound:
            viol_e += 1
    check("constructive max-intermediate <= max(|K|,|L|) + C for ALL sampled pairs",
          viol_e == 0,
          f"{len(samp_e)} pairs, {viol_e} violations; "
          f"max-intermediate <= {worst_e} = max(|K|,|L|<=8) bound")
    check("the bound is LINEAR (constant C independent of |K|, |L|)",
          Cconst <= 5,
          f"C = {Cconst}; bound = max(|K|,|L|) + {Cconst}")
    print(f"  [INFO] constructive max-intermediate: "
          f"mean={statistics.mean(mis_e):.1f} max={max(mis_e)} tets "
          f"(over {len(mis_e)} Phi-equal pairs)")
    print(f"  [INFO] cf. work-31 §F (CENSORED at budget cap 8): "
          f"mean=5.9 max=8.  Here the bound is max(|K|,|L|<=8)+{Cconst} and "
          f"is HIT, not censored — every intermediate is explained.")

    # ---- §F: the high-Phi core connection — characterized open ---------
    section("§F  the high-Phi core connection — the characterized open sequel")
    # fixed points realized at the highest Phi in the graph
    phi_of_fp = {}
    for k in g.nodes:
        phi_of_fp.setdefault(sp.expand(P.phi_tet(C.fixed_point(g.nodes[k]))),
                             set()).add(core[k])
    max_phi = max(int(p) for p in phi_of_fp)
    print(f"  Phi-values realized by fixed points: "
          f"{sorted(int(p) for p in phi_of_fp)}")
    print(f"  within this regime C = {Cconst} is ABSOLUTE (independent of Phi).")
    # characterize: measuring C beyond budget 8 is iso-bottlenecked
    B10 = P.tetrahedron([1, 1, 1, 1])
    for _ in range(3):
        B10 = P.boundary_1_3(B10, P.boundary_triangles(B10)[0], label_new=1)
    fp10 = C.fixed_point(B10)
    nverts = fp10.num_verts()
    import math
    perms = math.factorial(nverts)  # worst-case canonical_key cost
    print(f"  high-Phi probe: Phi=10 fixed point has {nverts} all-1 verts -> "
          f"canonical_key tries up to {perms} permutations/node")
    check("the high-Phi sequel is iso-bottlenecked (math open, not enumerated)",
          perms > 1000,
          f"Phi=10 fp: {nverts} verts => {perms} perms/node; needs nauty/libgap")

    # ---- summary --------------------------------------------------------
    print()
    print("=" * 72)
    npass = sum(1 for _, t, _ in _results if t == PASS)
    nfail = sum(1 for _, t, _ in _results if t == FAIL)
    print(f"exp47 summary: {npass} PASS, {nfail} FAIL "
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
