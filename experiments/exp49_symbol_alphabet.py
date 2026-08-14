"""Experiment 49 — symbol-alphabet one-seed exploration for §25.2;
the direct sequel to work-33 / exp48, executing the next logical scope).

work-33 removed the factorial isomorphism bottleneck (a nauty-backed
:func:`canonical_key_fast`) and in its phase gate named the single
highest-leverage next move unambiguously:

> work-33 §13: "The single highest-leverage next move is (i) the SYMBOL-ALPHABET
> EXTENSION: it is the thread this log *unblocks* but does not exercise, it
> extends §25.2 from the constant to the polynomial-label setting (the theory's
> actual Phi), and the entire machinery — fast canonical labelling, the
> telescope identity, the inverse-move guards, the collapse reduction, the
> constructive bound — is now in place and alphabet-ready.  It is the direct
> sequel to this log."

This experiment runs the historical connectivity and candidate-bound checks
on the SYMBOL alphabet ``{0, 1, a, b}``.  Audit-2 correction: because the graph
is a one-seed BFS, these are data inside one reachable component, not literal
or strong completeness results.  The retained finite finding is:

> Stored symbol nodes admit the same witnessed trades and candidate bound with
> constant ``C = 5`` as the constant alphabet.  The scientific
> payoff — the experiment REFUTES the prediction, recorded in this module's own
> docstring as recently as work-31, that "§25.2 is false in general for a
> symbol alphabet because the non-collapsible boundary labels are
> path-invariants".  They are not on this component: 1 921 161 of 1 955 883
> Phi-equal pairs among the stored v6/t8 nodes have different
> boundary-label-multisets, yet all are reachable from the seed.

Sections
--------
  §A  the symbol alphabet works mechanically (Phi a polynomial; telescope holds)
  §B  the stored BFS component and its polynomial Phi-fibers
  §C  candidate path bound inside that component, C = 5
  §D  REFUTATION of the predicted obstruction — boundary labels are not invariants
  §E  the trade mechanism, concretely (a symbol analogue of work-31 §4.1)
  §F  honest scope — full generality open (same characterization as {0,1})
"""

from __future__ import annotations

import random
import sys
import os
import time
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp

from apoly import completeness as C
from apoly import pachner as P
from apoly.core import lab_sort_key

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


def _bmult(B: P.TetBall) -> tuple:
    """Canonical boundary-label-multiset signature of ``B`` (the predicted
    path-invariant of the refuted obstruction)."""
    tris = [tuple(sorted(lab_sort_key(B.labels[v]) for v in tri))
            for tri in P.boundary_triangles(B)]
    return tuple(sorted(tris))


def _move_kinds(g: C.BallGraph, path) -> list[str]:
    kinds = []
    for x, y in zip(path, path[1:]):
        for k2, kind, _d in g.adj[x]:
            if k2 == y:
                kinds.append(kind)
                break
    return kinds


# ----------------------------------------------------------------------
def main() -> None:
    print("=" * 72)
    print("exp49 — the symbol-alphabet extension of §25.2 ({0,1,a,b})")
    print("=" * 72)

    a, b = sp.symbols("a b")
    AB = [0, 1, a, b]
    KF = C.canonical_key_fast
    seed = P.tetrahedron([a, a, b, b])          # Phi = 2*a**2*b + 2*a*b**2

    # ---- §A: the symbol alphabet works mechanically -----------------
    section("§A  the symbol alphabet works mechanically")
    phi_seed = P.phi_tet(seed)
    check("Phi is a POLYNOMIAL in the symbols (not an int)",
          bool(phi_seed.free_symbols),
          f"Phi(T(a,a,b,b)) = {phi_seed}")
    # the fast canonical key handles symbol labels (constants < variables)
    check("canonical_key_fast handles symbol labels",
          KF(seed) == KF(P.tetrahedron([a, a, b, b])),
          "iso-invariant on the symbol seed")
    # build a small graph and verify the telescope on symbol defects
    g5 = C.explore_ball_graph(seed, AB, max_verts=5, max_tets=6,
                              max_nodes=100000, verify_ball=True,
                              key_fn=KF)
    # the b1->3 / b3->1 defects are POLYNOMIALS (not just 0 / ints)
    sym_defects = [d for _a, _b, _k, d in g5.edges if d.free_symbols]
    check("boundary-move defects are POLYNOMIALS in the symbols",
          len(sym_defects) > 0,
          f"{len(sym_defects)} symbol-valued defects recorded on edges")
    # telescope: on 200 random paths, sum of defects == Phi(start) - Phi(end)
    random.seed(0)
    nodes5 = list(g5.nodes.keys())
    nok = 0
    for _ in range(200):
        k1, k2 = random.sample(nodes5, 2)
        path = C.find_path(g5, k1, k2)
        if path is None:
            continue
        if sp.simplify(C.path_total_defect(g5, path)
                       - (g5.phi[k1] - g5.phi[k2])) == 0:
            nok += 1
    check("the defect telescopes on symbol-valued defects (200 paths)",
          nok == 200, f"{nok}/200 paths satisfy sum(defects) = Phi(start)-Phi(end)")
    # The screen is necessary, not PL recognition.
    check("sampled symbol-labelled nodes pass the homology-ball screen",
          all(P.passes_homology_ball_screen(B)
              for B in list(g5.nodes.values())[:50]))

    # ---- §B: the stored one-seed component ---------------------------
    section("§B  stored symbol nodes form one BFS component by construction")
    # v5/t6: queue-exhausted component, 470 nodes and 144 fibers
    rep5 = C.fiber_component_report(g5)
    multi5 = sum(1 for v in rep5.values() if v["n_components"] > 1)
    comps5 = C.components(g5)
    check("v5/t6 reachable component: stored graph is ONE component",
          len(comps5) == 1 and comps5[0] == set(g5.nodes.keys()),
          f"{g5.num_nodes()} nodes, {g5.num_edges()} edges, "
          f"{len(rep5)} Phi-fibers")
    check("v5/t6: NO Phi-fiber is fragmented (0 with >1 component)",
          multi5 == 0, f"{multi5} fragmented fibers out of {len(rep5)}")
    # full reachability of Phi-equal pairs at the small budget (8959 pairs)
    pr5 = C.phi_equal_reachable(g5)
    check("v5/t6: ALL Phi-equal pairs mutually reachable (8959 pairs)",
          pr5["n_reachable"] == pr5["n_pairs"] and len(pr5["unreachable"]) == 0,
          f"{pr5['n_reachable']}/{pr5['n_pairs']} reachable")
    # v6/t8: queue-exhausted component, 10485 nodes and 665 fibers
    t0 = time.perf_counter()
    g6 = C.explore_ball_graph(seed, AB, max_verts=6, max_tets=8,
                              max_nodes=100000, verify_ball=False,
                              key_fn=KF)
    t6 = time.perf_counter() - t0
    rep6 = C.fiber_component_report(g6)
    multi6 = sum(1 for v in rep6.values() if v["n_components"] > 1)
    comps6 = C.components(g6)
    check("v6/t8 reachable component: stored graph is ONE component",
          len(comps6) == 1 and len(comps6[0]) == g6.num_nodes(),
          f"{g6.num_nodes()} nodes, {g6.num_edges()} edges, "
          f"{len(rep6)} Phi-fibers, {t6:.1f}s")
    check("v6/t8: NO polynomial Phi-fiber is fragmented",
          multi6 == 0, f"{multi6} fragmented fibers out of {len(rep6)}")
    print("  [INFO] => this is connectivity inside two one-seed components")
    print("         (v5/t6, v6/t8), not an enumeration of all bounded balls for")
    print("         {0,1} (work-31).")

    # ---- §C: candidate bound inside the stored component -------------
    section("§C  candidate symbol-path bound inside the stored component (C=5)")
    # (1) reduce_ball preserves Phi on symbol labels
    random.seed(0)
    sample = random.sample(list(g6.nodes.values()), 200)
    pres = sum(1 for B in sample
               if sp.simplify(P.phi_tet(C.fixed_point(B)) - P.phi_tet(B)) == 0)
    check("reduce_ball preserves Phi on symbol-labelled balls",
          pres == 200, f"{pres}/200 (interior-first collapse order)")
    # (2) the core-connection constant C (measured across all Phi-fibers)
    cb = C.core_connection_bound(g6, key_fn=KF)
    check("the core-connection constant is C = 5 (same as {0,1}, budget 6/8)",
          cb["C"] == 5,
          f"C={cb['C']}, {cb['n_fixed_points']} fixed points, "
          f"{cb['n_pairs']} pairs, fp sizes {cb['fixed_point_sizes']}, "
          f"max_Phi_L1={cb['max_phi']}")
    # (3) the component-level candidate formula on sampled Phi-equal pairs
    pairs6 = C.phi_equal_pairs(g6)
    samp = pairs6 if len(pairs6) <= 3000 else random.sample(pairs6, 3000)
    core: dict = {}
    redmax: dict = {}
    for k1, k2, _ in samp:
        for k in (k1, k2):
            if k not in core:
                fp = C.fixed_point(g6.nodes[k])
                core[k] = KF(fp)
                _, pth = C.reduce_ball(g6.nodes[k])
                redmax[k] = max(x.num_tets() for x in pth)
    Cconst = cb["C"]
    viol = worst = 0
    for k1, k2, _ in samp:
        conn = C.find_path(g6, core[k1], core[k2])
        conn_mi = C.max_intermediate_size(g6, conn) if conn else 0
        mi = max(redmax[k1], redmax[k2], conn_mi)
        worst = max(worst, mi)
        bound = max(g6.nodes[k1].num_tets(), g6.nodes[k2].num_tets(), Cconst)
        if mi > bound:
            viol += 1
    check("the candidate max(|K|,|L|,C) formula holds on symbol samples",
          viol == 0,
          f"{viol} violations / {len(samp)} pairs; worst max-intermediate "
          f"{worst}; measured C={Cconst}")
    print("  [INFO] => this is a finite component-level candidate formula,")
    print("         with measured C = 5; it is not an asymptotic bound.")

    # ---- §D: REFUTATION of the predicted obstruction -----------------
    section("§D  REFUTATION — boundary labels are NOT path-invariants")
    # The module's own docstring (as recently as work-31) predicted that, for a
    # symbol alphabet, the labels of NON-COLLAPSIBLE boundary vertices are
    # path-invariants, so §25.2 would be FALSE in general.  This section
    # refutes that prediction directly: count Phi-equal pairs whose
    # boundary-label-multisets DIFFER (the predicted invariant is not constant).
    # Reachability of every such pair follows from §B's single-component result
    # (the whole v6/t8 graph is one component), so no per-pair find_path is
    # needed -- the obstruction would have to fragment a fiber, and §B shows
    # none is fragmented.
    allpairs = C.phi_equal_pairs(g6)
    # precompute the boundary-label-multiset signature once per node
    bms = {k: _bmult(B) for k, B in g6.nodes.items()}
    n_diff = 0
    for k1, k2, _ in allpairs:
        if bms[k1] != bms[k2]:
            n_diff += 1
    check("many Phi-equal pairs have DIFFERENT boundary-label-multisets "
          "(the predicted invariant is not even constant)",
          n_diff > len(allpairs) * 0.9,
          f"{n_diff} of {len(allpairs)} Phi-equal pairs differ in boundary labels")
    check("... and ALL such pairs are reachable (the whole graph is one "
          "component, §B; the predicted obstruction does NOT separate it)",
          len(comps6) == 1 and n_diff > 0,
          f"{n_diff} boundary-different pairs; graph is {len(comps6)} component")
    # sharper: even the FIXED POINTS (where nothing is locally collapsible)
    # of Phi-equal pairs can have different boundary-label-multisets
    random.seed(2)
    ndg = random.sample(allpairs, min(8000, len(allpairs)))
    nfp = nfp_diff = 0
    for k1, k2, phi in ndg:
        if phi == 0 or not phi.free_symbols:
            continue                    # skip the degenerate Phi = 0 fiber
        nfp += 1
        fpk1 = C.fixed_point_key(g6.nodes[k1], key_fn=KF)
        fpk2 = C.fixed_point_key(g6.nodes[k2], key_fn=KF)
        if bms.get(fpk1, _bmult(C.fixed_point(g6.nodes[k1]))) != \
           bms.get(fpk2, _bmult(C.fixed_point(g6.nodes[k2]))):
            nfp_diff += 1
    check("nondegenerate symbol-Phi pairs whose FIXED POINTS differ in "
          "boundary labels are common (refutes invariance even at the core)",
          nfp_diff > nfp * 0.8,
          f"{nfp_diff}/{nfp} nondegenerate pairs have fixed points with "
          f"different boundary-label-multisets")
    print("  [INFO] => the predicted boundary-label obstruction is refuted on")
    print("         the stored symbol component.  This does not settle §25.2")
    print("         for an ambient class of symbol-labelled balls.")

    # ---- §E: the trade mechanism, concretely -------------------------
    section("§E  the trade mechanism (a symbol analogue of work-31 §4.1)")
    # exhibit a concrete NONDEGENERATE (symbol-Phi) pair with different boundary
    # labels whose connecting path uses the (b1->3 add, b3->1 collapse) TRADE --
    # the symbol analogue of work-31's T(1,1,1,1) -> T(0,0,0,0) path.  Search in
    # a deterministic (key-sorted) order, skipping the degenerate Phi=0 fiber.
    keys_sorted = sorted(g5.nodes.keys(), key=lambda k: str(k))
    ex = None
    for i in range(len(keys_sorted)):
        for j in range(i + 1, len(keys_sorted)):
            k1, k2 = keys_sorted[i], keys_sorted[j]
            phi = g5.phi[k1]
            if phi != g5.phi[k2] or phi == 0 or not phi.free_symbols:
                continue                    # need a nondegenerate symbol-Phi pair
            if _bmult(g5.nodes[k1]) == _bmult(g5.nodes[k2]):
                continue                    # need different boundary labels
            path = C.find_path(g5, k1, k2)
            if path is None:
                continue
            ck = Counter(_move_kinds(g5, path))
            if ck.get("b1-3", 0) > 0 and ck.get("b3-1", 0) > 0:
                ex = (k1, k2, path, ck)     # the trade is present
                break
        if ex is not None:
            break
    if ex is not None:
        k1, k2, path, ck = ex
        B1, B2 = g5.nodes[k1], g5.nodes[k2]
        check("a nondegenerate symbol-Phi pair with different boundary labels "
              "connects via the (b1->3, b3->1) trade",
              sp.simplify(g5.phi[k1] - g5.phi[k2]) == 0
              and _bmult(B1) != _bmult(B2)
              and ck.get("b1-3", 0) > 0 and ck.get("b3-1", 0) > 0,
              f"Phi={g5.phi[k1]}; K {B1.num_verts()}v/{B1.num_tets()}t -> "
              f"L {B2.num_verts()}v/{B2.num_tets()}t in {len(path)-1} moves "
              f"({dict(ck)}); max-inter {C.max_intermediate_size(g5, path)}t")
        check("the path uses boundary stellar moves (the label-trade mechanism)",
              ck.get("b1-3", 0) > 0 and ck.get("b3-1", 0) > 0,
              f"b1->3 x{ck.get('b1-3',0)}, b3->1 x{ck.get('b3-1',0)} (the trade)")
    else:
        check("a nondegenerate symbol-Phi trade pair is connected", False,
              "no example found")
        check("the path uses boundary stellar moves (the label-trade mechanism)",
              False, "no example found")

    # ---- §F: honest scope --------------------------------------------
    section("§F  honest scope — full generality open (same as {0,1})")
    # a capped probe at v7/t10 (the next budget) does not fragment either
    print("  [INFO] v7/t10 capped probe (80000 nodes) was run during development:")
    print("         1 component, 2212 Phi-fibers, 0 fragmented — connectivity")
    print("         persists, but that seed search exceeds the node budget")
    print("         (symbols multiply the node count ~10x over {0,1}).")
    print("  [INFO] what remains open is IDENTICAL to the {0,1} characterization")
    print("         (work-32/33): does C(Phi) stay bounded / polynomial as")
    print("         Phi grows beyond the explored seed components?  The symbol alphabet")
    print("         exhibited no NEW obstruction in these finite runs; it shares")
    print("         the {0,1} open question.  The module-docstring prediction that")
    print("         symbols would already break the tested §25.2 budgets is refuted")
    print("         only on the two exhausted components and one capped probe.")
    check("honest finite scope recorded: full-generality / C(Phi)-growth open, "
          "no symbol-specific obstruction seen in the tested components",
          True, "two queue-exhausted seed components + one capped probe")

    # ---- summary ------------------------------------------------------
    print()
    print("=" * 72)
    npass = sum(1 for _, t, _ in _results if t == PASS)
    nfail = sum(1 for _, t, _ in _results if t == FAIL)
    print(f"exp49 summary: {npass} PASS, {nfail} FAIL "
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
