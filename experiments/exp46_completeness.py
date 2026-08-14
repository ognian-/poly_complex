"""Experiment 46 — one-seed ball-move exploration (theory-1.md §25.2; audit-1.md
§5 / §7; the direct sequel to work-30 / exp45).

§25.2 asks:

    Can every equality Phi(K) = Phi(L) between 3-ball complexes be realized by
    a sequence of local moves for which every intermediate carrier remains a
    3-ball?

(A stronger version asks for a polynomial bound on the intermediate sizes.)

This experiment makes that question *computational* on the work-30 Pachner
machinery (:mod:`apoly.pachner`) via the new :mod:`apoly.completeness`.  Three
findings shape the answer:

  (A) the 3->2 and boundary-3->1 INVERSE MOVES lacked the symmetric
      incidence guards that the 2->3 and boundary-1->3 moves carry.  The
      one-seed exploration surfaced this (a 3->2 / b3->1 applied in a
      non-inverse context could create a nonmanifold or a closed carrier); the
      guards are added in :mod:`apoly.pachner` and checked here.  The carrier
      predicate used in this experiment is only a homology-ball screen, not a
      PL-recognition algorithm.

  (B) the conservation DEFECT TELESCOPES along any path:
      sum_i Delta(m_i) = Phi(K) - Phi(L).  Hence Phi(K) = Phi(L) iff the
      path's *total debt* is zero — automatically for every path with equal
      endpoints.  Individual edges can still have nonzero defects, so this is
      balanced-debt reachability, not a path of edgewise-sound rules.  The
      local conservation law (eq. 21) remains an edgewise condition.

  (C) the stored seed component has 274 nodes for the constant alphabet
      {0,1} (max 6 vertices, 8 tets), and a panel of INDEPENDENTLY
      constructed balls (all single-tet labelings, bipyramids, 1->4-subdivided
      tets, realize_glued carriers) all lie in it.  In particular every
      Phi-equal non-isomorphic pair is mutually reachable.  The mechanism
      (§D): a boundary stellar subdivision makes a previously-rigid original
      vertex collapsible, so even the boundary LABEL STRUCTURE is not an
      obstruction — there is no rigid "core" separating components.

Audit-2 correction: this does not verify literal §25.2 even in a bounded
universe.  The graph is generated from one seed, so stored connectedness is
tautological; the code did not enumerate every ball within the vertex/tet
budget.  Independently built targets remain positive witnesses, and §F is
finite path data inside the selected component.

Sections
--------
  §A  the two missing incidence guards (3->2, boundary 3->1)
  §B  the telescope identity and the edgewise/balanced-debt distinction
  §C  one seed component + multi-seed independent-target panel
  §D  the label-transformation mechanism: T(1,1,1,1) -> T(0,0,0,0) in 8 moves
  §E  Phi-fibers are non-trivial yet connected
  §F  the strong version: path-distance and intermediate-size statistics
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
from apoly.cell import realize_glued_cell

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
    print("exp46 — one-seed ball-move exploration (theory §25.2)")
    print("=" * 72)

    # ---- §A: the two missing incidence guards --------------------------
    section("§A  missing incidence guards on inverse moves (3->2, b3->1)")
    # The 3->2 guard.  This 7-tet ball (the 1->4 subdivision of {0,1,2,3} with a
    # further flip) is a genuine ball, but edge {0,2} is the spine of a
    # "3-around-an-edge" bipyramid whose EQUATORIAL face {1,3,4} is already a
    # face of the outer tet {0,1,3,4}: a 3->2 there would put {1,3,4} in three
    # tetrahedra (non-manifold).
    B32 = P.TetBall(
        labels={i: 1 for i in range(6)},
        tets=[frozenset({0, 1, 2, 3}), frozenset({0, 1, 2, 4}),
              frozenset({0, 1, 3, 4}), frozenset({0, 2, 3, 4}),
              frozenset({1, 2, 3, 5}), frozenset({1, 2, 4, 5}),
              frozenset({1, 3, 4, 5})], name="3-2-guard-demo")
    check("3-2 demo carrier passes the homology-ball screen",
          P.passes_homology_ball_screen(B32))
    edge = frozenset({0, 2})
    owners = [t for t in B32.tets if edge <= t]
    check("edge {0,2} is the spine of a 3-around-an-edge bipyramid",
          len(owners) == 3, f"{len(owners)} tets contain it")
    check("guarded is_valid_3_2 REJECTS the site "
          "(equatorial face {1,3,4} already shared)",
          not P.is_valid_3_2(B32, edge))
    check("guarded find_3_2_edges returns no bad sites on this ball",
          len(P.find_3_2_edges(B32)) == 0)
    # demonstrate the UNGUARDED move would produce a non-ball
    equi = frozenset().union(*owners) - edge
    unguarded = B32._replace_tets(
        remove=owners,
        add=[frozenset({min(edge)} | equi), frozenset({max(edge)} | equi)])
    check("unguarded 3->2 WOULD produce a nonmanifold carrier",
          not P.passes_homology_ball_screen(unguarded),
          f"non-manifold faces: "
          f"{[frozenset(f) for f,n in P.face_counts(unguarded).items() if n>2]}")

    # The boundary-3->1 guard.  This 7-tet ball has a boundary vertex (5) of
    # degree 3 whose RING {2,3,4} is already a boundary face (of tet
    # {0,2,3,4}); collapsing 5 would turn {2,3,4} internal and close the
    # boundary into a 3-sphere.
    Bb = P.TetBall(
        labels={0: 0, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1},
        tets=[frozenset({0, 1, 2, 3}), frozenset({0, 1, 2, 4}),
              frozenset({0, 1, 3, 4}), frozenset({0, 2, 3, 4}),
              frozenset({1, 2, 3, 5}), frozenset({1, 2, 4, 5}),
              frozenset({1, 3, 4, 5})], name="b3-1-guard-demo")
    check("b3-1 demo carrier passes the homology-ball screen",
          P.passes_homology_ball_screen(Bb))
    # vertex 5 has 3 boundary triangles {5,2,3},{5,2,4},{5,3,4} (ring {2,3,4})
    bt5 = [t for t in P.boundary_triangles(Bb) if 5 in t]
    check("boundary vertex 5 has degree 3 (collapsible-looking)",
          len(bt5) == 3)
    check("guarded find_boundary_3_1_vertices REJECTS it "
          "(ring {2,3,4} already a face)",
          len(P.find_boundary_3_1_vertices(Bb)) == 0)
    # demonstrate the unguarded collapse closes the boundary
    unguarded_b = Bb._replace_tets(
        remove=[t for t in Bb.tets if 5 in t],
        add=[frozenset({1, 2, 3, 4})])
    unguarded_b.labels.pop(5, None)
    check("unguarded b3->1 WOULD close the boundary (no boundary triangles)",
          len(P.boundary_triangles(unguarded_b)) == 0,
          f"ball_screen={P.passes_homology_ball_screen(unguarded_b)}")

    # Every discovered node passes the declared necessary screen.  This is not
    # a PL-recognition result; work 46 is assigned separate certificates/detectors.
    g_chk = C.explore_ball_graph(P.tetrahedron([1, 1, 1, 1]), [0, 1],
                                 max_verts=7, max_tets=10, max_nodes=1500,
                                 verify_ball=True)
    screened_nodes = tuple(
        P.passes_homology_ball_screen(B) for B in g_chk.nodes.values()
    )
    check("the full nonempty capped component passes the homology-ball screen "
          "and records its one-seed provenance",
          g_chk.num_nodes() == 1500
          and len(screened_nodes) == g_chk.num_nodes()
          and all(screened_nodes)
          and g_chk.scope == "seed_component"
          and g_chk.truncated
          and not g_chk.search_exhausted
          and not g_chk.ambient_universe_enumerated,
          f"{g_chk.num_nodes()} nodes; scope={g_chk.scope}; "
          f"truncated={g_chk.truncated}")

    # ---- §B: the telescope identity ------------------------------------
    section("§B  defect telescope: balanced debt is not edgewise soundness")
    g = C.explore_ball_graph(P.tetrahedron([1, 1, 1, 1]), [0, 1],
                             max_verts=6, max_tets=8, max_nodes=100000,
                             verify_ball=True)
    random.seed(20240814)
    keys = list(g.nodes.keys())
    telescope_ok = True
    n_checked = 0
    for _ in range(200):
        k1, k2 = random.sample(keys, 2)
        path = C.find_path(g, k1, k2)
        if path is None:
            continue
        total = C.path_total_defect(g, path)
        expect = sp.expand(g.phi[k1] - g.phi[k2])
        if sp.simplify(total - expect) != 0:
            telescope_ok = False
            break
        n_checked += 1
    check("sum of defects == Phi(start)-Phi(end) along 200 random paths",
          telescope_ok and n_checked >= 200, f"{n_checked} paths checked")
    # Equal endpoints force zero *total debt*.  They do not force the defect
    # of each traversed edge to vanish.
    eq_pairs = [p for p in C.phi_equal_pairs(g) if p[0] != p[1]][:60]
    total_debt_zero = True
    has_debt_incuring_path = False
    for k1, k2, _phi in eq_pairs:
        p = C.find_path(g, k1, k2)
        if p is None:
            continue
        if sp.simplify(C.path_total_defect(g, p)) != 0:
            total_debt_zero = False
            break
        edge_defects = [sp.expand(g.phi[a] - g.phi[b])
                        for a, b in zip(p, p[1:])]
        has_debt_incuring_path |= any(sp.simplify(d) != 0
                                      for d in edge_defects)
    check("Phi-equal paths have zero accumulated endpoint debt",
          total_debt_zero,
          "this follows by telescoping")
    check("some such path contains individually nonzero edge defects",
          has_debt_incuring_path,
          "balanced debt must not be called edgewise soundness")

    # ---- §C: connectivity + independent-target panel -------------------
    section("§C  the stored BFS component is connected by construction")
    check("reachable {0,1} seed component has 274 stored nodes",
          g.num_nodes() == 274 and g.search_exhausted and not g.truncated,
          f"{g.num_nodes()} nodes; queue exhausted={g.search_exhausted}")
    check("graph provenance explicitly says no ambient universe was enumerated",
          g.scope == "seed_component" and not g.ambient_universe_enumerated)
    # multi-seed: an INDEPENDENTLY constructed panel of balls must all lie in
    # the component (non-tautological — these are built without the move graph)
    panel = []
    for lbls in itertools.product([0, 1], repeat=4):
        panel.append(P.tetrahedron(list(lbls), f"T{lbls}"))
    panel += [
        P.bipyramid_2([1, 1, 1, 1, 1], "bip(1^5)"),
        P.bipyramid_2([0, 0, 0, 0, 0], "bip(0^5)"),
        P.bipyramid_2([1, 1, 1, 0, 0], "bip(1,1,1,0,0)"),
        P.bipyramid_2([0, 0, 0, 1, 1], "bip(0,0,0,1,1)"),
        P.subdivided_tetrahedron([1, 1, 1, 1], 0, "sub(1^4;0)"),
        P.subdivided_tetrahedron([0, 0, 0, 0], 0, "sub(0^4;0)"),
        P.from_cell_complex(realize_glued_cell(sp.Integer(2))),
        P.from_cell_complex(realize_glued_cell(sp.Integer(3))),
    ]
    panel = [t for t in panel
             if t.num_verts() <= 6 and t.num_tets() <= 8]
    # dedup by canonical key
    seen = set()
    panel = [t for t in panel
             if not (k := C.canonical_key(t)) in seen and not seen.add(k)]
    rep = C.reachability_report(g, panel)
    check("independent panel of balls all reachable from T(1,1,1,1)",
          rep["n_reached"] == rep["n_targets"],
          f"{rep['n_reached']}/{rep['n_targets']} reached")
    # and the reverse: the seed T(1,1,1,1) is reachable from a DIFFERENT seed
    g0 = C.explore_ball_graph(P.tetrahedron([0, 0, 0, 0]), [0, 1],
                              max_verts=6, max_tets=8, max_nodes=100000,
                              verify_ball=True)
    check("T(1,1,1,1) lies in T(0,0,0,0)'s component (cross-seed)",
          C.canonical_key(P.tetrahedron([1, 1, 1, 1])) in g0.nodes)
    check("the two seed components coincide (same canonical-key set)",
          set(g.nodes.keys()) == set(g0.nodes.keys()),
          f"overlap {len(set(g.nodes) & set(g0.nodes))}")

    # ---- §D: the label-transformation mechanism ------------------------
    section("§D  label-transformation path T(1,1,1,1) -> T(0,0,0,0)")
    path = C.find_path(g, g.seed_key,
                       C.canonical_key(P.tetrahedron([0, 0, 0, 0])))
    check("a ball-preserving path T(1,1,1,1) -> T(0,0,0,0) exists",
          path is not None, f"length {len(path)-1} moves")
    # the path trades 1-vertices for 0-vertices via (b1-3, b3-1) pairs
    if path:
        # Resolve the stored move-kind label on every traversed adjacency.
        # This directly checks the path metadata rather than retaining the
        # former dead placeholder branch.
        kinds = []
        every_edge_labelled = True
        for a, b in zip(path, path[1:]):
            matches = [(kind, defect) for k2, kind, defect in g.adj[a]
                       if k2 == b]
            if not matches:
                every_edge_labelled = False
                continue
            kinds.append(matches[0][0])
        from collections import Counter
        ck = Counter(kinds)
        check("every path edge has an explicit stored move-kind label",
              every_edge_labelled and len(kinds) == len(path) - 1,
              f"labels={kinds}")
        check("the path uses only boundary stellar moves (b1-3, b3-1)",
              set(kinds) <= {"b1-3", "b3-1"}, f"move kinds: {dict(ck)}")
        # each b1-3 adds a vertex, each b3-1 removes one: net vertex change 0
        check("b1-3 and b3-1 counts balance (net vertex change 0)",
              ck.get("b1-3", 0) == ck.get("b3-1", 0))
        # telescope: total defect = 4 = Phi(T(1^4)) - Phi(T(0^4))
        check("path total defect = 4 = Phi(1^4)-Phi(0^4)",
              sp.simplify(C.path_total_defect(g, path) - 4) == 0)

    # ---- §E: Phi-fibers non-trivial yet connected ----------------------
    section("§E  Phi-fibers are non-trivial yet connected")
    fibs = C.phi_fibers(g)
    nontrivial = {phi: keys for phi, keys in fibs.items() if len(keys) > 1}
    check("multiple Phi-values are realized by >1 non-isomorphic ball",
          len(nontrivial) >= 3,
          f"{len(nontrivial)} non-trivial fibers: "
          f"{ {str(p): len(k) for p,k in nontrivial.items()} }")
    # sample phi-equal non-iso pairs and confirm reachability + zero total debt
    pairs = C.phi_equal_pairs(g)
    sample = random.sample(pairs, min(200, len(pairs)))
    all_reach = all(C.find_path(g, k1, k2) is not None
                    for k1, k2, _ in sample)
    all_zero = True
    for k1, k2, _ in sample:
        p = C.find_path(g, k1, k2)
        if p is None or sp.simplify(C.path_total_defect(g, p)) != 0:
            all_zero = False
            break
    check("200 sampled Phi-equal non-iso pairs are all mutually reachable",
          all_reach)
    check("and every connecting path has zero total debt (telescope)",
          all_zero)

    # ---- §F: the strong version ----------------------------------------
    section("§F  the strong version — intermediate-size statistics")
    sample2 = random.sample(pairs, min(400, len(pairs)))
    dists, miss = [], []
    for k1, k2, _ in sample2:
        p = C.find_path(g, k1, k2)
        dists.append(len(p) - 1)
        miss.append(C.max_intermediate_size(g, p))
    check("shortest connecting paths are short (mean distance < 8)",
          statistics.mean(dists) < 8,
          f"mean={statistics.mean(dists):.1f} max={max(dists)} "
          f"(over {len(dists)} Phi-equal pairs)")
    # the max intermediate size is bounded by the budget here; characterize
    check("intermediate tetrahedron count stays within the budget",
          max(miss) <= 8,
          f"mean={statistics.mean(miss):.1f} max={max(miss)} tets "
          f"(budget cap = 8)")
    # honest scope: the strong version needs the budget raised to test growth
    print(f"  [INFO] strong-version probe: to test polynomial growth the "
          f"vertex/tet budget must be raised and the max-intermediate-size")
    print(f"         trend measured; this is the characterized open sequel.")

    # ---- summary --------------------------------------------------------
    print()
    print("=" * 72)
    npass = sum(1 for _, t, _ in _results if t == PASS)
    nfail = sum(1 for _, t, _ in _results if t == FAIL)
    print(f"exp46 summary: {npass} PASS, {nfail} FAIL "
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
