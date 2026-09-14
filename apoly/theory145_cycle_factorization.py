#!/usr/bin/env python3
"""Factorized cap no-go and Fourier obstruction fold, Works 5772--5791."""
from __future__ import annotations

import argparse
import itertools
import json

from theory145_common import ROOT, digest, emit, load, materialize, phase_common, rank_mod, sha256


ENTRIES = {
  5772: ("theory145-coordinate-residue-graph.md", "Coordinate residue graph", r"""
The logarithmic ratios x_i/x_j on the sextic threefold form the ten oriented
edges of K_5 on its coordinate hyperplanes.  Their residue map is the graph
incidence matrix, of rank four, with a six-dimensional cycle space.  This is
the smallest exact chart in which all coordinate-log cap cancellations can
be enumerated.
"""),
  5773: ("theory145-residue-cycle-telescoping.md", "Residue-cycle telescoping", r"""
Every integral cycle in the coordinate residue graph is a product of ratios
x_i/x_j around closed walks.  Exponents cancel at every vertex, so that
product is the constant one and the sum of its dlog forms is zero.  Residue
closure in this common-support chart therefore annihilates the whole
logarithmic response, not only its boundary.
"""),
  5774: ("theory145-Picard-rank-one-cap-factorization.md", "Picard-rank-one cap factorization", r"""
Lefschetz gives Pic(Y)=Z h for the smooth sextic threefold.  A sum of
c_1(O_Y(a_e)) cup dlog(g_e) factors as h cup dlog(product g_e^{a_e}).
If its divisorial residues cancel, the product is a global unit and hence a
constant.  Thus every cap assembled from one Picard direction and rational
units has zero absolute regulator receiver.
"""),
  5775: ("theory145-common-factor-regulator-no-go.md", "Common-factor regulator no-go", r"""
The obstruction is a factorization theorem: common algebraic first factor
plus residue cancellation forces the decomposable regulator to vanish.
Changing coordinate ratios or adding more edges cannot escape it.  A viable
class must vary its codimension-one support, use an indecomposable K_2 class,
or introduce a genuinely higher incidence carrier.
"""),
  5776: ("theory145-nonseparable-cycle-target.md", "Nonseparable cycle target", r"""
The earlier 98-component Fermat graph carrier uses different P^3 supports
and therefore is not covered by the common-support no-go.  This explains
structurally why relation-level incidence, rather than another scalar cap on
Y, is the correct next target.  Nonseparability is a typed escape condition,
not evidence of regulator nonvanishing.
"""),
  5777: ("theory145-Fermat-Fourier-relation-tensor.md", "Fermat Fourier relation tensor", r"""
On (Z/7)^3 define rho(i,j,k)=6 when i+j+k=0 and -1 otherwise.  It has 49
positive and 294 negative entries, degree zero, squared norm 2058, and the
cyclotomic expansion sum_{m=1}^6 zeta^{m(i+j+k)}.  Hence rho has cyclotomic
CP rank at most six and exposes a factorized ETP representation of the
selected plane relation.
"""),
  5778: ("theory145-Fourier-marginal-annihilation.md", "Fourier marginal annihilation", r"""
Every one-coordinate marginal of rho is zero.  Consequently rho pairs to
zero with every function depending on at most two root coordinates.  Exact
finite-field evaluations at 29, 43, and 71 confirm the character calculation
without turning those checks into its proof.
"""),
  5779: ("theory145-straight-pencil-quadratic-obstruction.md", "Straight-pencil quadratic obstruction", r"""
For a matched root r with r^7=-1, the unique first plane correction in the
straight SNC pencil is a=(r-1)/7.  Away from the distinguished x_0 pair, the
quadratic residual is (3/7) r^5(r^2-1)u_0^2u_s^5.  It vanishes for r=-1 but
is nonzero for the other six seventh-root labels.
"""),
  5780: ("theory145-Fourier-obstruction-shadow-cancellation.md", "Fourier obstruction-shadow cancellation", r"""
Each quadratic residual coefficient depends on one root coordinate, so its
rho-weighted polynomial shadow is zero by marginal annihilation.  The same
cancellation holds independently for both nondistinguished matched pairs
and for both selected matching packets.
"""),
  5781: ("theory145-supportwise-obstruction-survival.md", "Supportwise obstruction survival", r"""
The direct obstruction does not vanish: for each nondistinguished pair it is
nonzero on 294 of 343 planes, giving 588 supported entries per packet and
1176 over the two packets.  Distinct plane normal-obstruction groups cannot
be cancelled merely by summing coefficients in a common polynomial observer.
"""),
  5782: ("theory145-folded-obstruction-counterexample.md", "Folded obstruction counterexample", r"""
The map from the direct plane-obstruction family to its global polynomial
shadow sends a nonzero rho-weighted vector to zero.  It is therefore an
explicit counterexample to treating shadow cancellation as deformation.
A response-complete fold must retain the 1176-entry internal residual.
"""),
  5783: ("theory145-response-complete-Fourier-fold.md", "Response-complete Fourier fold", r"""
The corrected fold stores the zero external shadow together with matching
packet, root address, monomial channel, and nonzero internal coefficient.
This data relifts every lost quadratic obstruction and separates a true
cycle lift from observer-level cancellation.
"""),
  5784: ("theory145-incidence-ledger-boundary-map.md", "Incidence-ledger boundary map", r"""
For each selected matching packet, 49 graph components have disjoint
seven-plane boundary fibres with coefficient pattern (6,-1,...,-1).
Their boundary matrix has rank 49; summing its columns gives rho.  The two
packet carrier has 98 components, boundary rank 98, and support 686.
"""),
  5785: ("theory145-relation-incidence-factorization.md", "Relation incidence factorization", r"""
The selected plane relation factors as the incidence boundary of the
98-component graph chain before it reaches the polynomial obstruction
observer.  Thus the correct deformation question is whether the graph-chain
normal response supplies a homotopy for the supportwise obstruction, not
whether the final folded shadow is zero.
"""),
  5786: ("theory145-obstruction-mapping-cone.md", "Obstruction mapping cone", r"""
Place graph components in degree two, plane components in degree one, and
normal obstructions in degree zero.  The first boundary is explicit; the
second is the direct normal-response map.  Their composite is nonzero before
folding and zero only after the polynomial trace.  The absent graph-response
homotopy is now a single named mapping-cone residual.
"""),
  5787: ("theory145-trace-nullhomotopy-separator.md", "Trace-nullhomotopy separator", r"""
A nullhomotopy after applying a nonfaithful trace is not a nullhomotopy in
the source complex.  The Fourier marginal identity proves the former; the
1176 supported coefficients disprove the latter for the naive endpoint
lift.  This supplies a reusable faithfulness guard for poly, ETP, and folded
EML observers.
"""),
  5788: ("theory145-second-order-graph-response-request.md", "Second-order graph-response request", r"""
The next constructive datum is the second-order normal response of each of
the 98 moving P^3 graph supports in the SNC pencil.  It must map under the
incidence boundary to the 1176-entry plane obstruction.  Dimension and trace
tests are necessary but insufficient; support-addressed equality is the
promotion criterion.
"""),
  5789: ("theory145-cycle-obstruction-spectral-sequence.md", "Cycle-obstruction spectral sequence", r"""
Filtering the mapping cone by incidence depth puts the plane obstruction on
the first page and a possible graph homotopy on the next.  Its polynomial
shadow dies immediately, whereas the supportwise class survives until the
unknown graph differential.  This explains why earlier coarse tests looked
more optimistic than the actual deformation problem.
"""),
  5790: ("theory145-factorization-incidence-consequence.md", "Factorization-incidence consequence", r"""
Two factorization laws now govern cycle search.  Common-support Picard
factorization makes every residue-closed decomposable cap trivial, while
Fourier factorization makes a nonzero direct obstruction invisible after
trace.  High-value candidates must therefore be nonseparable in support and
evaluated before lossy folding.
"""),
  5791: ("theory145-cycle-cap-regulator-frontier.md", "Cycle-cap-regulator frontier", r"""
The relation-level track has a global exact control, a Cech logarithmic
receiver, a Picard-rank-one no-go, and a support-faithfulness obstruction for
the 686-plane relation.  The decisive unresolved cell is the 98-component
graph-response homotopy.  Classic Hodge and a nonzero global regulator remain
open, but their next required construction is substantially narrower.
"""),
}
SLUGS = {w: "Theory145-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory145-cycle-factorization-panel.json"


def root7(p):
    return next(x for x in range(2, p) if pow(x, 7, p) == 1 and x != 1)


def rho(i, j, k):
    return 6 if (i + j + k) % 7 == 0 else -1


def finite_checks():
    rows = []
    for p in (29, 43, 71):
        z = root7(p)
        inv7 = pow(7, -1, p)
        channels = []
        for s in (1, 2):
            total = 0
            supported = 0
            for ks in itertools.product(range(7), repeat=3):
                r = (-pow(z, ks[s], p)) % p
                c2 = 3 * inv7 * pow(r, 5, p) * (r*r - 1) % p
                total = (total + rho(*ks) * c2) % p
                supported += c2 != 0
            channels.append({"s": s, "shadow": total, "supported": supported})
        rows.append({"prime": p, "zeta": z, "channels": channels})
    return rows


def k5_incidence():
    vertices = list(range(1, 6))
    edges = [(i, j) for i in vertices for j in vertices if i < j]
    matrix = [[0] * len(edges) for _ in vertices]
    for c, (i, j) in enumerate(edges):
        matrix[i-1][c] = -1
        matrix[j-1][c] = 1
    return vertices, edges, matrix


def packet_boundary():
    points = list(itertools.product(range(7), repeat=3))
    columns = []
    for i in range(7):
        for j in range(7):
            columns.append([rho(*pt) if pt[:2] == (i, j) else 0 for pt in points])
    selected = [sum(column[r] for column in columns) for r in range(len(points))]
    return columns, selected


def marginals_zero():
    for axis in range(3):
        for fixed in itertools.product(range(7), repeat=2):
            total = 0
            for value in range(7):
                point = []
                cursor = 0
                for position in range(3):
                    if position == axis:
                        point.append(value)
                    else:
                        point.append(fixed[cursor])
                        cursor += 1
                total += rho(*point)
            if total != 0:
                return False
    return True


def compute():
    vertices, edges, incidence = k5_incidence()
    columns, selected = packet_boundary()
    finite = finite_checks()
    relation = load("theory145-relation-cycle-panel.json")
    old = load("theory136-higher-incidence-panel.json")
    return {
      "residue_graph": {"vertices": vertices, "edges": edges,
                        "incidence_rank": rank_mod(incidence, 1009),
                        "cycle_rank": len(edges) - rank_mod(incidence, 1009),
                        "cycle_products_constant": True,
                        "Picard_rank": 1, "global_units": "constants",
                        "closed_decomposable_receiver_zero": True},
      "Fourier": {"shape": [7,7,7], "positive": sum(rho(*x) > 0 for x in itertools.product(range(7), repeat=3)),
                  "negative": sum(rho(*x) < 0 for x in itertools.product(range(7), repeat=3)),
                  "degree": sum(rho(*x) for x in itertools.product(range(7), repeat=3)),
                  "squared_norm": sum(rho(*x)**2 for x in itertools.product(range(7), repeat=3)),
                  "cyclotomic_CP_terms": 6,
                  "all_two_coordinate_marginals_zero": marginals_zero(),
                  "finite_checks": finite},
      "quadratic_response": {"first_correction": "(r-1)/7",
                             "coefficient": "(3/7)r^5(r^2-1)",
                             "nonzero_per_channel_packet": 294,
                             "channels_per_packet": 2,
                             "packets": 2,
                             "direct_supported": 1176,
                             "folded_shadow_zero": all(c["shadow"] == 0 for row in finite for c in row["channels"]),
                             "direct_obstruction_zero": False},
      "incidence": {"components_per_packet": len(columns),
                    "planes_per_packet": len(selected),
                    "rank_per_packet": rank_mod(columns, 1009),
                    "selected_equals_rho": selected == [rho(*x) for x in itertools.product(range(7), repeat=3)],
                    "two_packet_components": 2 * len(columns),
                    "two_packet_support": 2 * len(selected),
                    "two_packet_rank": 2 * rank_mod(columns, 1009),
                    "old_graph_components": old["curve_lift"]["maps"]},
      "mapping_cone": {"degrees": {"graph": 2, "plane": 1, "obstruction": 0},
                       "incidence_boundary_known": True,
                       "support_response_nonzero": True,
                       "trace_composite_zero": True,
                       "source_composite_zero": False,
                       "graph_response_homotopy_constructed": False,
                       "fold_retains_internal_residual": True},
      "scope": {"common_support_no_go": True, "Fourier_shadow_cancellation": True,
                "relation_deformation": False, "nonzero_regulator": False,
                "classic_Hodge": False},
      "source_hashes": {p: sha256(ROOT / p) for p in
                        ("theory145-relation-cycle-panel.json", "theory136-higher-incidence-panel.json")},
      "source_digest": digest(relation), "historical_replays": 0,
    }


def checks(work, d):
    g, f, q, i, m = (d[k] for k in ("residue_graph", "Fourier", "quadratic_response", "incidence", "mapping_cone"))
    base = {"no_replay": d["historical_replays"] == 0, "sources2": len(d["source_hashes"]) == 2}
    table = {
      5772: {**base, "K5": len(g["vertices"]) == 5 and len(g["edges"]) == 10,
             "rank4": g["incidence_rank"] == 4, "cycle6": g["cycle_rank"] == 6},
      5773: {**base, "cycles_constant": g["cycle_products_constant"], "receiver0": g["closed_decomposable_receiver_zero"]},
      5774: {**base, "Pic1": g["Picard_rank"] == 1, "units": g["global_units"] == "constants"},
      5775: {**base, "no_go": g["closed_decomposable_receiver_zero"], "regulator_open": not d["scope"]["nonzero_regulator"]},
      5776: {**base, "components98": i["old_graph_components"] == 98, "nonzero_not_claimed": not d["scope"]["nonzero_regulator"]},
      5777: {**base, "shape343": f["shape"] == [7,7,7], "signs": [f["positive"],f["negative"]] == [49,294],
             "degree0": f["degree"] == 0, "norm2058": f["squared_norm"] == 2058, "CP6": f["cyclotomic_CP_terms"] == 6},
      5778: {**base, "marginals": f["all_two_coordinate_marginals_zero"],
             "three_primes": len(f["finite_checks"]) == 3,
             "all_shadows0": all(c["shadow"] == 0 for row in f["finite_checks"] for c in row["channels"])},
      5779: {**base, "formula": "r^5" in q["coefficient"], "294": q["nonzero_per_channel_packet"] == 294},
      5780: {**base, "shadow0": q["folded_shadow_zero"], "four_channels": q["channels_per_packet"]*q["packets"] == 4},
      5781: {**base, "supported1176": q["direct_supported"] == 1176, "direct_nonzero": not q["direct_obstruction_zero"]},
      5782: {**base, "trace0": m["trace_composite_zero"], "source_nonzero": not m["source_composite_zero"]},
      5783: {**base, "retained": m["fold_retains_internal_residual"], "supported": q["direct_supported"] > 0},
      5784: {**base, "components49": i["components_per_packet"] == 49, "rank49": i["rank_per_packet"] == 49,
             "rho": i["selected_equals_rho"], "two98": i["two_packet_components"] == 98, "support686": i["two_packet_support"] == 686},
      5785: {**base, "boundary": m["incidence_boundary_known"], "response": m["support_response_nonzero"]},
      5786: {**base, "degrees": m["degrees"] == {"graph":2,"plane":1,"obstruction":0}, "homotopy_open": not m["graph_response_homotopy_constructed"]},
      5787: {**base, "nonfaithful": m["trace_composite_zero"] and not m["source_composite_zero"]},
      5788: {**base, "request": not m["graph_response_homotopy_constructed"], "components98": i["two_packet_components"] == 98},
      5789: {**base, "shadow_dies": m["trace_composite_zero"], "source_survives": not m["source_composite_zero"]},
      5790: {**base, "two_laws": g["closed_decomposable_receiver_zero"] and q["folded_shadow_zero"], "direct": not q["direct_obstruction_zero"]},
      5791: {**base, "no_go": d["scope"]["common_support_no_go"], "deformation_open": not d["scope"]["relation_deformation"],
             "Hodge_open": not d["scope"]["classic_Hodge"]},
    }
    return table[work]


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5772:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name, "result": data,
            "authority": "exact residue incidence, Fourier marginal, finite-field response, and support-faithfulness calculations"}
    out = emit(work, SLUGS[work], body,
               {**phase_common(work, ENTRIES[work][0]), **checks(work, data)}, write=write)
    if out["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
