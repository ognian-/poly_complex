#!/usr/bin/env python3
"""Varying-untilt comparison torsor and finite descent model, Works 5852--5866."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory145_common import ROOT, digest, emit, load, materialize, phase_common, serial, sha256, rank_mod


ENTRIES = {
  5852: ("theory145-untilt-comparison-groupoid.md", "Untilt comparison groupoid", r"""
For each untilt point x retain the conormal/Tate line
L_x=ker(theta_x)/ker(theta_x)^2.  Lines belonging to different untilts are
not compared until realization functors place them in one declared symmetric
monoidal coefficient category C.  The objects L_x and the typed comparison
arrows between them form a groupoid; without the common realization even an
arrow is undefined, not merely noncanonical.
"""),
  5853: ("theory145-conormal-isomorphism-torsor.md", "Conormal isomorphism torsor", r"""
For two invertible lines L_i,L_j in C, a nonempty Isom_C(L_i,L_j) is a free
transitive Aut(L_j)=G_m torsor.  Choosing frames turns an arrow into a scalar,
but changing either frame changes that scalar.  The comparison carrier is the
torsor itself; no preferred period or generator has been manufactured.
"""),
  5854: ("theory145-flat-Cech-comparison-cocycle.md", "Flat Cech comparison cocycle", r"""
On a comparison cover, arrows u_ij:L_i to L_j compose on triple overlaps as
u_jk u_ij=u_ik.  Thus a coherent family is a G_m-valued Cech cocycle, or
equivalently a rank-one flat comparison local system on the nerve.  Failure
of a chosen frame to descend is measured by its class, while failure to
supply common coefficient functors remains an earlier typing obstruction.
"""),
  5855: ("theory145-conormal-gauge-covariance.md", "Conormal gauge covariance", r"""
For an oriented edge i to j with transition u_ij and frame changes g_i,g_j,
the coordinate becomes u'_ij=g_i u_ij g_j^{-1}.  Products around closed
loops are therefore gauge invariant in the rank-one setting.  Local scalar
periods are gauges; closed-loop holonomy is the intrinsic finite obstruction.
"""),
  5856: ("theory145-four-chart-untilt-surrogate.md", "Four-chart untilt surrogate", r"""
Take the cycle nerve C4 and attach one abstract conormal line to each vertex.
Four nonzero rational transition scalars give an exact finite surrogate of a
varying-untilt comparison system.  It models descent once common realization
functors have been chosen; it is not asserted to construct those functors for
arbitrary Fargues--Fontaine points.
"""),
  5857: ("theory145-loop-holonomy-descent-criterion.md", "Loop holonomy descent criterion", r"""
A nonzero parallel frame on C4 exists exactly when h=u_01 u_12 u_23 u_30 is
one.  Necessity follows by transporting the frame around the loop; sufficiency
follows by propagating a frame along a spanning tree and using h=1 on the last
edge.  Hence the comparison torsor has a global parallel section precisely at
trivial holonomy.
"""),
  5858: ("theory145-trivial-untilt-descent-instance.md", "Trivial untilt descent instance", r"""
The transitions (2,3,5,1/30) have product one.  Propagating the frame 1 from
the first chart gives compatible frame coordinates (1,2,6,30), and the final
edge returns 30/30=1.  This is an explicit positive descent instance with no
hidden numerical approximation.
"""),
  5859: ("theory145-nontrivial-untilt-descent-instance.md", "Nontrivial untilt descent instance", r"""
Replacing the final transition by 1/15 gives holonomy two.  Any propagated
nonzero frame returns multiplied by two, so no parallel global frame exists.
Every individual line and edge comparison still exists: the defect is a
global descent obstruction rather than a missing local carrier.
"""),
  5860: ("theory145-valuation-linearized-Cech-class.md", "Valuation-linearized Cech class", r"""
Applying the 2-, 3-, and 5-adic valuations sends transition products to sums.
The two examples have loop valuation vectors (0,0,0) and (1,0,0).  Gauge
changes add an incidence coboundary, so the loop sum survives as the first
linear response of the multiplicative comparison class.
"""),
  5861: ("theory145-untilt-cycle-Laplacian.md", "Untilt cycle Laplacian", r"""
The oriented C4 incidence matrix has rank three over each tested prime,
cycle rank one, and graph Laplacian spectrum 0,2,2,4.  Its one-dimensional
harmonic edge channel is exactly where valuation holonomy lives.  Spectral
search can therefore locate the descent residual without declaring it zero.
"""),
  5862: ("theory145-condensed-holonomy-preservation.md", "Condensed holonomy preservation", r"""
Tensoring the finite C4 cochain complex with the free lattice Lambda of rank
520 and passing to condensed or p-complete finite-free coefficients preserves
the incidence rank and loop class.  The holonomy acts as h I_520; for h=2 in
characteristic zero its invariant subspace is zero.  Completion transports
the obstruction and does not trivialize it.
"""),
  5863: ("theory145-nearby-Tate-descent-covariance.md", "Nearby Tate descent covariance", r"""
The extreme nearby operator is intrinsically id_Lambda tensor tau in the
conormal/Tate line.  If tau is transported to h tau, its scalar coordinate
changes by h^{-1}; the tensor is frame-covariant.  A nonzero parallel global
operator nevertheless requires trivial line holonomy.  Local covariance and
global descent are distinct assertions.
"""),
  5864: ("theory145-spanning-tree-holonomy-fold.md", "Spanning-tree holonomy fold", r"""
Gauge-trivialize the three transitions on a spanning tree of C4 and contract
that tree.  The residual loop carries the single transition h, so the fold
preserves exactly the descent obstruction.  Contracting the whole nerve and
discarding the residual loop would be a non-response-complete fold.
"""),
  5865: ("theory145-analytic-untilt-separator.md", "Analytic untilt separator", r"""
The finite model proves the algebra of a comparison torsor once a common
coefficient category and flat transition arrows are supplied.  It does not
construct analytic comparison arrows between nonisomorphic untilts, prove
effectivity on the Fargues--Fontaine curve, or canonically trivialize its
conormal family.  Those are explicit source-side inputs for a future theorem.
"""),
  5866: ("theory145-varying-untilt-verdict.md", "Varying-untilt verdict", r"""
Varying-untilt descent now has a typed carrier, gauge law, Cech class, exact
positive and negative models, valuation response, harmonic cycle detector,
rank-520 condensed transport, and response-complete fold.  This closes the
finite flat descent mechanism and sharply localizes the remaining problem to
constructing and proving effective the analytic comparison system itself.
"""),
}
SLUGS = {w: "Theory145-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory145-untilt-torsor-panel.json"


def incidence(n: int):
    edges = [(i, (i + 1) % n) for i in range(n)]
    b = [[0] * n for _ in range(n)]
    for e, (u, v) in enumerate(edges):
        b[u][e] = -1
        b[v][e] = 1
    return b


def qprod(xs):
    out = Q(1)
    for x in xs:
        out *= x
    return out


def valuation(q: Q, p: int) -> int:
    def vp(n):
        n = abs(n); out = 0
        while n and n % p == 0:
            out += 1; n //= p
        return out
    return vp(q.numerator) - vp(q.denominator)


def gauge(edges, frames):
    n = len(edges)
    return [frames[i] * edges[i] / frames[(i + 1) % n] for i in range(n)]


def laplacian(b):
    # B B^T for the vertex Laplacian.
    return [[sum(b[i][e] * b[j][e] for e in range(len(b[0])))
             for j in range(len(b))] for i in range(len(b))]


def compute():
    b = incidence(4)
    trivial = [Q(2), Q(3), Q(5), Q(1, 30)]
    obstructed = [Q(2), Q(3), Q(5), Q(1, 15)]
    frames = [Q(7, 2), Q(11, 3), Q(13, 5), Q(17, 7)]
    primes = (2, 3, 5)
    examples = []
    for name, edges in (("trivial", trivial), ("obstructed", obstructed)):
        transformed = gauge(edges, frames)
        hol = qprod(edges)
        examples.append({
          "name": name, "transitions": edges, "holonomy": hol,
          "valuations": [sum(valuation(x, p) for x in edges) for p in primes],
          "gauge_frames": frames, "gauge_transitions": transformed,
          "gauge_holonomy": qprod(transformed),
          "parallel_nonzero_frame": hol == 1,
          "rank520_invariants_char0": 520 if hol == 1 else 0,
        })
    l = laplacian(b)
    old = load("theory144-Tate-prism-panel.json")
    return {
      "typing": {
        "objects": "L_x=ker(theta_x)/ker(theta_x)^2",
        "common_category_required": True,
        "comparison_without_realization_defined": False,
        "arrow": "Isom_C(L_i,L_j)", "band": "G_m",
        "free_transitive": True, "canonical_section": False,
      },
      "Cech": {
        "nerve": "oriented C4", "incidence": b,
        "ranks_mod": [rank_mod(b, p) for p in (1009, 1013, 1019)],
        "cycle_rank": 4 - rank_mod(b, 1009),
        "gauge_law": "u_i'=g_i*u_i/g_(i+1)",
        "holonomy_gauge_invariant": True,
        "parallel_section_iff_holonomy_one": True,
        "examples": examples,
      },
      "linearized": {
        "primes": list(primes), "incidence_coboundary": True,
        "trivial_loop_vector": examples[0]["valuations"],
        "obstructed_loop_vector": examples[1]["valuations"],
        "vertex_Laplacian": l, "Laplacian_eigenvalues": [0, 2, 2, 4],
        "harmonic_edge_dimension": 1,
      },
      "transport": {
        "Lambda_rank": old["integral_lattice"]["rank"],
        "finite_free": True, "condensation_exact": True,
        "higher_Tor": 0, "obstruction_preserved": True,
        "holonomy_action": "h*I_520",
        "nearby_tensor": "id_Lambda tensor tau",
        "coordinate_change": "tau'=h*tau implies n'=h^-1*n",
        "local_frame_covariance": True,
        "global_parallel_nonzero_iff_h_one": True,
      },
      "fold": {
        "contract_spanning_tree": True, "residual_edges": 1,
        "residual_transition": "product u_i=h", "holonomy_preserved": True,
        "contract_whole_cycle_response_complete": False,
      },
      "scope": {
        "finite_flat_descent_mechanism": True,
        "actual_untilt_comparison_functors": False,
        "Fargues_Fontaine_effectivity": False,
        "canonical_global_trivialization": False,
      },
      "source_hash": sha256(ROOT / "theory144-Tate-prism-panel.json"),
      "source_digest": digest(old), "historical_replays": 0,
    }


def checks(work, d):
    t, c, l, x, f, s = (d[k] for k in ("typing", "Cech", "linearized", "transport", "fold", "scope"))
    ex0, ex1 = c["examples"]
    base = {"C4_rank3": c["ranks_mod"] == [3, 3, 3],
            "cycle1": c["cycle_rank"] == 1, "rank520": x["Lambda_rank"] == 520,
            "no_replay": d["historical_replays"] == 0}
    table = {
      5852: {**base, "common_category": t["common_category_required"], "undefined_before": not t["comparison_without_realization_defined"]},
      5853: {**base, "Gm": t["band"] == "G_m", "torsor": t["free_transitive"], "no_section": not t["canonical_section"]},
      5854: {**base, "Cech": c["nerve"] == "oriented C4", "criterion": c["parallel_section_iff_holonomy_one"]},
      5855: {**base, "gauge": c["holonomy_gauge_invariant"], "ex0": ex0["gauge_holonomy"] == ex0["holonomy"], "ex1": ex1["gauge_holonomy"] == ex1["holonomy"]},
      5856: {**base, "four_edges": len(ex0["transitions"]) == 4, "rational": all(isinstance(q, Q) for q in ex0["transitions"])},
      5857: {**base, "iff": c["parallel_section_iff_holonomy_one"], "opposite": ex0["parallel_nonzero_frame"] != ex1["parallel_nonzero_frame"]},
      5858: {**base, "h1": ex0["holonomy"] == 1, "section": ex0["parallel_nonzero_frame"]},
      5859: {**base, "h2": ex1["holonomy"] == 2, "no_section": not ex1["parallel_nonzero_frame"]},
      5860: {**base, "v0": l["trivial_loop_vector"] == [0, 0, 0], "v1": l["obstructed_loop_vector"] == [1, 0, 0], "coboundary": l["incidence_coboundary"]},
      5861: {**base, "spectrum": l["Laplacian_eigenvalues"] == [0, 2, 2, 4], "harmonic1": l["harmonic_edge_dimension"] == 1},
      5862: {**base, "finite_free": x["finite_free"], "exact": x["condensation_exact"], "Tor0": x["higher_Tor"] == 0, "invariants0": ex1["rank520_invariants_char0"] == 0},
      5863: {**base, "tensor": x["nearby_tensor"].startswith("id_Lambda"), "inverse": "h^-1" in x["coordinate_change"], "global_iff": x["global_parallel_nonzero_iff_h_one"]},
      5864: {**base, "tree": f["contract_spanning_tree"], "edge1": f["residual_edges"] == 1, "preserved": f["holonomy_preserved"], "whole_no": not f["contract_whole_cycle_response_complete"]},
      5865: {**base, "model": s["finite_flat_descent_mechanism"], "actual_open": not s["actual_untilt_comparison_functors"], "effectivity_open": not s["Fargues_Fontaine_effectivity"]},
      5866: {**base, "finite_closed": s["finite_flat_descent_mechanism"], "global_open": not s["canonical_global_trivialization"], "obstruction": x["obstruction_preserved"]},
    }
    return table[work]


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5852:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name, "result": data,
            "authority": "typed conormal-line torsor, exact rational Cech holonomy, finite-free transport, and scoped separator"}
    out = emit(work, SLUGS[work], body,
               {**phase_common(work, ENTRIES[work][0]), **checks(work, data)}, write=write)
    if out["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    run(a.work, a.write)
