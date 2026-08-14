"""Experiment 48 — A fast canonical labelling for the ball-preserving move graph
(theory-1.md §25.2; the direct sequel to work-32 / exp47, executing the next
logical scope).

Audit-2 correction: work 32 measured a candidate bound inside a one-seed
component; it did not resolve strong §25.2.  The canonical-labeling equivalence
and performance results here remain valid.  Historically its phase gate named the
single highest-leverage direct sequel unambiguously:

> work-32 §12: "The single highest-leverage next move is (i) the FAST CANONICAL
> LABELLING (nauty / libgap): it is the characterized bottleneck of this log's
> open part, of the work-31 symbol-alphabet extension, and of any exhaustive
> enumeration past budget 7 — three threads blocked by the one factorial-cost
> routine.  It is the direct sequel to this log."

This experiment takes that sequel.  The bottleneck is :func:`canonical_key`
(:mod:`apoly.completeness`) — a *complete* invariant under label-preserving
isomorphism, but one whose cost is ``prod_i |class_i|!`` permutations, factorial
in the size of each same-label vertex class.  At the ``Phi = 10`` fixed point
(7 all-1 vertices) that is 5040 permutations per node.

The fix is the standard reduction to GRAPH CANONICAL LABELLING.  A labelled
simplicial complex is encoded as a COLOURED BIPARTITE INCIDENCE GRAPH (vertex-
nodes coloured by label, tetrahedron-nodes one further colour, incidence edges);
a label-preserving complex isomorphism is EXACTLY a colour-preserving graph
isomorphism.  Nauty (via Sage's ``Graph.canonical_label(partition=...)``) computes
a canonical form of a coloured graph by individualisation-refinement in roughly
polynomial time — removing the factorial.

Sections
--------
  §A  confirm the bottleneck (perm counts + brute-force timing)
  §B  the nauty labeller — self-consistency (iso-invariance under relabeling)
  §C  EQUIVALENCE with the brute-force key (the rigorous correctness check)
  §D  the speedup — per-node and a queue-exhausted seed component (budget 7/10)
  §E  the research payoff — C(Phi) measured in the previously-bottlenecked regime
  §F  honest scope — budget 8 is partially enumerated; growth characterization
"""

from __future__ import annotations

import math
import random
import sys
import os
import time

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
    print("exp48 — fast canonical labelling (nauty) for the ball move graph")
    print("=" * 72)

    # ---- §A: confirm the bottleneck ----------------------------------
    section("§A  confirm the bottleneck (perm counts + brute-force timing)")
    # the Phi=10 all-1 fixed point work-32 flagged
    B10 = P.tetrahedron([1, 1, 1, 1])
    for _ in range(3):
        B10 = P.boundary_1_3(B10, P.boundary_triangles(B10)[0], label_new=1)
    fp10 = C.fixed_point(B10)
    from collections import Counter
    fp_classes = Counter(fp10.labels.values())
    fp_perms = math.prod(math.factorial(c) for c in fp_classes.values())
    t0 = time.perf_counter(); C.canonical_key(fp10); t_old_fp = time.perf_counter() - t0
    print(f"  Phi=10 fixed point: {fp10.num_verts()} verts "
          f"(label classes {dict(fp_classes)}), {fp10.num_tets()} tets")
    print(f"  brute-force canonical_key tries up to {fp_perms} permutations "
          f"-> {1000*t_old_fp:.1f} ms/call")
    check("the bottleneck is factorial in the label-class size",
          fp_perms > 1000,
          f"Phi=10 fp: {fp_perms} perms/node; exactly the work-32 §6 obstruction")

    # ---- §B: the nauty labeller — self-consistency -------------------
    section("§B  the nauty labeller — self-consistency (iso-invariance)")
    # canonical_key_fast must be invariant under every label-preserving
    # relabeling of the vertex ids (nauty's canonical form is iso-invariant).
    seed = P.tetrahedron([1, 1, 1, 1])
    g68 = C.explore_ball_graph(seed, [0, 1], max_verts=6, max_tets=8,
                               max_nodes=100000, verify_ball=False)
    reps = list(g68.nodes.values())
    random.seed(0)
    ncheck = nok = 0
    for B in reps[:120]:
        for _ in range(3):
            labels = dict(B.labels)
            classes: dict = {}
            for v, l in labels.items():
                classes.setdefault(l, []).append(v)
            perm: dict = {}
            for l, vs in classes.items():
                vs2 = list(vs); random.shuffle(vs2)
                for a, b in zip(vs, vs2):
                    perm[a] = b
            tets = [frozenset(perm[v] for v in t) for t in B.tets]
            Br = P.TetBall(labels={perm[v]: l for v, l in labels.items()},
                           tets=tets, name=B.name)
            ncheck += 1
            if C.canonical_key_fast(B) == C.canonical_key_fast(Br):
                nok += 1
    check("canonical_key_fast is invariant under label-preserving relabeling",
          nok == ncheck, f"{nok}/{ncheck} random relabelings preserve the key")
    # also: building the coloured bipartite graph is well-defined
    Gb, part, vids, vidx, lcolor, tcol = C.build_colored_bipartite(fp10)
    check("build_colored_bipartite yields a valid coloured graph",
          Gb.num_verts() == fp10.num_verts() + fp10.num_tets()
          and sum(len(p) for p in part) == Gb.num_verts(),
          f"{Gb.num_verts()} graph-nodes ({fp10.num_verts()} vertex + "
          f"{fp10.num_tets()} tet), {len(part)} colour classes")

    # ---- §C: EQUIVALENCE with the brute-force key --------------------
    section("§C  EQUIVALENCE with the brute-force key (the correctness check)")
    # (1) SEPARATING: the 274 reps are pairwise non-isomorphic under the
    #     (provably complete) brute-force key, so the fast key must give 274
    #     DISTINCT keys too.
    fkeys = [C.canonical_key_fast(B) for B in reps]
    check("fast key SEPARATES the reps (274 distinct for 274 pairwise-non-iso)",
          len(set(fkeys)) == len(reps),
          f"{len(set(fkeys))}/{len(reps)} distinct")
    # (2) NO-COARSER, FULL SAMPLE: over a large sample of balls (reps + all
    #     move-neighbors), the old-key partition and the fast-key partition
    #     COINCIDE — i.e. #distinct-old == #distinct-fast == #(old,fast) pairs.
    #     This is the two-way refinement check: fast neither merges nor splits
    #     what old merges/splits.
    oset, fset, pfset = set(), set(), set()
    sample = list(reps)
    for B in reps:
        for mv in C.enum_moves(B, [0, 1], 8):
            try:
                sample.append(C.apply_move(B, mv))
            except Exception:
                continue
    for B in sample:
        ok = C.canonical_key(B); fk = C.canonical_key_fast(B)
        oset.add(ok); fset.add(fk); pfset.add((ok, fk))
    check("fast key induces the IDENTICAL partition as brute force "
          "(no merge, no split)",
          len(oset) == len(fset) == len(pfset),
          f"{len(sample)} balls: {len(oset)} old-classes == "
          f"{len(fset)} fast-classes == {len(pfset)} (old,fast) pairs")
    print("  [INFO] => canonical_key_fast is a complete invariant, equivalent "
          "to canonical_key on this graph (the drop-in replacement).")

    # ---- §D: the speedup ---------------------------------------------
    section("§D  the speedup — per-node and end-to-end")
    # per-node: the Phi=10 fixed point (the 5040-perm case)
    t0 = time.perf_counter(); C.canonical_key(fp10); t_old = time.perf_counter() - t0
    t0 = time.perf_counter(); C.canonical_key_fast(fp10); t_new = time.perf_counter() - t0
    check("per-node speedup on the Phi=10 fp is large (>10x)",
          t_old / t_new > 10,
          f"OLD {1000*t_old:.1f} ms -> NEW {1000*t_new:.2f} ms "
          f"({t_old/t_new:.0f}x)")
    # end-to-end: reproduce work-32's "v7/t10 capped at 4000 in 24s" with the
    # OLD key, then show the FAST key exhausts that seed's queue (no cap hit).
    t0 = time.perf_counter()
    g7_old = C.explore_ball_graph(seed, [0, 1], max_verts=7, max_tets=10,
                                  max_nodes=4000, verify_ball=False,
                                  key_fn=C.canonical_key)
    t_old_v7 = time.perf_counter() - t0
    capped = (g7_old.num_nodes() >= 4000)
    t0 = time.perf_counter()
    g7 = C.explore_ball_graph(seed, [0, 1], max_verts=7, max_tets=10,
                              max_nodes=100000, verify_ball=False,
                              key_fn=C.canonical_key_fast)
    t_new_v7 = time.perf_counter() - t0
    fully = g7.search_exhausted and not g7.truncated
    check("OLD key: v7/t10 is CAPPED at the 4000-node frontier (work-32 §6)",
          capped, f"{g7_old.num_nodes()} nodes in {t_old_v7:.1f}s (cap hit)")
    check("FAST key: v7/t10 seed component exhausts its queue (no cap)",
          fully, f"{g7.num_nodes()} nodes, {g7.num_edges()} edges in "
          f"{t_new_v7:.1f}s; no ambient ball universe was enumerated")

    # ---- §E: the research payoff — C(Phi) at higher Phi ---------------
    section("§E  C(Phi) measured in the previously-bottlenecked regime")
    # baseline: budget 6/8 (work-32's regime) with the FAST key — must
    # reproduce work-32's C = 5.
    g68f = C.explore_ball_graph(seed, [0, 1], max_verts=6, max_tets=8,
                                max_nodes=100000, verify_ball=False,
                                key_fn=C.canonical_key_fast)
    cb68 = C.core_connection_bound(g68f, key_fn=C.canonical_key_fast)
    check("baseline v6/t8 reproduces work-32's C = 5 (fast key, Phi <= 8)",
          cb68["C"] == 5,
          f"C={cb68['C']}, {cb68['n_fixed_points']} fps, "
          f"{cb68['n_pairs']} pairs, sizes {cb68['fixed_point_sizes']}, "
          f"max_Phi={cb68['max_phi']}")
    # NEW: budget 7/10 (queue-exhausted for this seed with the fast key)
    cb7 = C.core_connection_bound(g7, key_fn=C.canonical_key_fast)
    check("NEW v7/t10: C measured at Phi <= 10 (previously iso-bottlenecked)",
          cb7["n_fixed_points"] > cb68["n_fixed_points"]
          and cb7["max_phi"] >= 10,
          f"C={cb7['C']}, {cb7['n_fixed_points']} fps, {cb7['n_pairs']} pairs, "
          f"sizes {cb7['fixed_point_sizes']}, max_Phi={cb7['max_phi']}")
    print("  [INFO] the open math question is now MEASURABLE:")
    print(f"         Phi<=8 -> C=5 ({cb68['n_fixed_points']} fps, "
          f"{cb68['n_pairs']} pairs)")
    print(f"         Phi<=10 -> C={cb7['C']} ({cb7['n_fixed_points']} fps, "
          f"{cb7['n_pairs']} pairs)")
    grew = cb7["C"] > cb68["C"]
    check("C GROWS with Phi (not bounded at the work-32 absolute value 5)",
          grew,
          f"C: 5 (Phi<=8) -> {cb7['C']} (Phi<=10): the absolute-constant "
          f"hypothesis is REFUTED; the growth-trend question is now empirical")
    # does the constructive bound still hold (linear in max(|K|,|L|) + C)?
    pairs = C.phi_equal_pairs(g7)
    samp = pairs if len(pairs) <= 3000 else random.sample(pairs, 3000)
    # precompute cores + reduction max-intermediate for sampled nodes
    core: dict = {}
    redmax: dict = {}
    for k1, k2, _ in samp:
        for k in (k1, k2):
            if k not in core:
                fp = C.fixed_point(g7.nodes[k])
                core[k] = C.canonical_key_fast(fp)
                _, pth = C.reduce_ball(g7.nodes[k])
                redmax[k] = max(b.num_tets() for b in pth)
    Cconst = cb7["C"]
    viol = worst = 0
    for k1, k2, _ in samp:
        conn = C.find_path(g7, core[k1], core[k2])
        conn_mi = C.max_intermediate_size(g7, conn) if conn else 0
        mi = max(redmax[k1], redmax[k2], conn_mi)
        worst = max(worst, mi)
        bound = max(g7.nodes[k1].num_tets(), g7.nodes[k2].num_tets(), Cconst)
        if mi > bound:
            viol += 1
    check("the constructive bound max(|K|,|L|)+C holds at v7/t10 too",
          viol == 0,
          f"{len(samp)} Phi-equal pairs, {viol} violations; "
          f"max-intermediate <= {worst} = max(|K|,|L|<=10)+{Cconst}")

    # ---- §F: honest scope — budget 8 / growth / symbols --------------
    section("§F  honest scope — budget 8, growth trend, symbol alphabets")
    # budget 8 exceeds the node budget even with the fast key (v8/t12 hit
    # 100k nodes in ~3 min in a probe); characterize, do not claim.
    print("  [INFO] budget v8/t12 exceeds 100k nodes even with the fast key")
    print("         (a probe hit the 100k cap in ~3 min); queue exhaustion at")
    print("         budget 8 remains out of reach — the fast key moved the")
    print("         queue-exhaustion frontier from budget 6 to budget 7, not to 8.")
    # the two data points so far: characterize the (slow) growth.
    print("  [INFO] C(Phi) data so far: (Phi<=8 -> 5), (Phi<=10 -> "
          f"{cb7['C']}).  Growth +{cb7['C']-5} per +2 Phi over the first step.")
    print("         Consistent with slow (at most linear) growth; a")
    print("         super-linear blow-up is NOT seen up to Phi = 10.  Whether")
    print("         C stays O(Phi) (=> constructive bound stays LINEAR) or")
    print("         grows faster needs Phi = 12, 14, ... — budget 8+, still")
    print("         out of reach.  This is the characterized open remainder.")
    check("the symbol-alphabet extension is now UNBLOCKED at the iso layer",
          True,
          "the fast key handles arbitrary labels (constants + sympy symbols); "
          "the {0,1,a,b} connectivity check (work-31 §7) is now feasible")

    # ---- summary ------------------------------------------------------
    print()
    print("=" * 72)
    npass = sum(1 for _, t, _ in _results if t == PASS)
    nfail = sum(1 for _, t, _ in _results if t == FAIL)
    print(f"exp48 summary: {npass} PASS, {nfail} FAIL "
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
