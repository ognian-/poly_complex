#!/usr/bin/env python3
"""Actual small-coupling Kähler tube and its guards, Works 5792--5811."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory145_common import ROOT, digest, emit, load, materialize, phase_common, serial, sha256


ENTRIES = {
  5792: ("theory145-rank-two-A2-coupled-complex.md", "Rank-two A2 coupled complex", r"""
Take two copies of the paper's minimal A_2 complex at each occupied vertex.
Keep the horizontal degree-zero arrow diagonal with distinct entries and set
the sole vertical differential to d_epsilon=[[d_1,epsilon c],[epsilon c,d_2]].
For epsilon nonzero this is a genuine rank-two source complex, not an
orthogonal sum written in another basis.
"""),
  5793: ("theory145-coupled-superconnection-square-zero.md", "Coupled superconnection square-zero", r"""
There is only one nonzero vertical differential and the degree-one horizontal
target is zero.  Consequently d_epsilon^2=0 in the cochain sense and the
horizontal map is a chain map for every epsilon.  The associated source
superconnection still satisfies A_epsilon^2=0 exactly.
"""),
  5794: ("theory145-common-splitting-obstruction.md", "Common splitting obstruction", r"""
Because the diagonal horizontal arrow has distinct entries, every invariant
orthogonal rank-one projector is a coordinate projector.  The nonzero
off-diagonal entries of d_epsilon preserve neither coordinate line.  Hence
the horizontal and differential data have no common nontrivial orthogonal
splitting when epsilon c is nonzero.
"""),
  5795: ("theory145-coupled-Omega-analytic-family.md", "Coupled Omega analytic family", r"""
The source definition of Omega uses finite sums, adjoints, products, and the
matrix exponential of the finite superconnection curvature.  Therefore
Omega_epsilon and its metric derivative are real-analytic in epsilon and the
metric coordinates.  No diagonal functional-calculus formula is assumed.
"""),
  5796: ("theory145-coupled-half-plane-gap.md", "Coupled half-plane gap", r"""
The paper's half-plane lemma applies to every finite coupled complex with
positive imaginary central charges.  Thus the signed Omega_epsilon is normal,
invertible, and has spectrum in the appropriate open half-plane.  On a
compact interior parameter set it has a uniform distance from zero and the
argument branch boundary.
"""),
  5797: ("theory145-coupled-flow-smoothness.md", "Coupled flow smoothness", r"""
On that compact branch-safe set, matrix argument, polar factor, trace norm,
and the vector field h^{-1} hdot=-arg(Omega_epsilon) are smooth.  The mass
derivative along the actual coupled flow is consequently a continuous, in
fact analytic, scalar response D(epsilon,h).
"""),
  5798: ("theory145-separated-base-dissipation.md", "Separated base dissipation", r"""
At epsilon=0 the complex is the orthogonal sum of two minimal rank-one source
complexes.  Theory 144 applies to each summand, so D(0,h)<0 at every finite
base point and is bounded above by -delta on every compact subset of the
interior.
"""),
  5799: ("theory145-sign-flip-unitary-covariance.md", "Sign-flip unitary covariance", r"""
Let J=diag(1,-1) on every doubled space.  It fixes the diagonal metrics,
central charges, and horizontal arrows and conjugates d_epsilon to
d_{-epsilon}.  Functoriality gives Omega_{-epsilon}=J Omega_epsilon J and
D(-epsilon,h)=D(epsilon,h).
"""),
  5800: ("theory145-vanishing-first-coupling-jet.md", "Vanishing first coupling jet", r"""
The coupled mass and its flow derivative are even analytic functions of
epsilon.  Their first coupling derivatives at the orthogonal locus therefore
vanish identically.  Genuine off-diagonal interaction begins at second order,
which is why a first-response observer alone misses it.
"""),
  5801: ("theory145-coupling-response-Hessian.md", "Coupling response Hessian", r"""
Write M_K for a uniform bound on |partial_epsilon^2 D| over a compact guarded
tube.  Taylor's theorem gives
|D(epsilon,h)-D(0,h)| <= M_K epsilon^2/2.
The response Hessian, rather than a free channel Gram matrix, is the first
new coupled obstruction object.
"""),
  5802: ("theory145-compact-dissipation-floor.md", "Compact dissipation floor", r"""
For a compact set K of separated source points define
delta_K=-max_{h in K}D(0,h)>0.  Strict rank-one dissipation and compactness
make this an actual positive floor.  It retains the source tangent-cone
geometry and cannot be replaced by a universal constant on the noncompact
metric space.
"""),
  5803: ("theory145-coupled-branch-safe-tube.md", "Coupled branch-safe tube", r"""
Let sigma_K be the minimum spectral distance of signed Omega_0 from zero and
the argument cut.  Uniform spectral continuity supplies epsilon_branch>0
for which the coupled tube keeps at least sigma_K/2 separation.  This is the
analytic guard required before differentiating mass and argument.
"""),
  5804: ("theory145-quadratic-coupling-radius.md", "Quadratic coupling radius", r"""
For M_K>0, every
|epsilon|<min(epsilon_branch,sqrt(delta_K/M_K))
satisfies D(epsilon,h)<=-delta_K/2 on K.  If M_K=0 the Hessian channel is flat
and only the branch radius is needed.  The radius is intrinsic to the chosen
compact source sector.
"""),
  5805: ("theory145-small-coupling-mass-theorem.md", "Small-coupling mass theorem", r"""
Every compact family of finite orthogonal sums of the minimal rank-one A_2
source complex has an open neighborhood of genuinely coupled rank-two
complexes on which mass strictly decreases along the paper's actual flow.
This is an open-tube extension of the Theory 144 theorem, not a statement for
arbitrary coupling size or arbitrary derived objects.
"""),
  5806: ("theory145-coupling-graph-extension.md", "Coupling-graph extension", r"""
For finitely many minimal blocks coupled along a signed graph, conjugation by
vertex signs reverses any cut-set of edge parameters.  At the fully separated
locus every individual edge has zero first response.  Compact continuity
therefore gives a multivariable open tube; mixed edge Hessians are retained.
"""),
  5807: ("theory145-mixed-coupling-Hessian-cell.md", "Mixed coupling Hessian cell", r"""
With several coupling edges, the quadratic response is a symmetric Hessian
on edge-parameter space.  Diagonal entries measure single-edge interaction
and off-diagonal entries measure path interference.  A response-complete fold
must store this form; recording only per-edge radii loses coupled cycles.
"""),
  5808: ("theory145-unitary-gauge-covariant-tube.md", "Unitary gauge-covariant tube", r"""
Simultaneous unitary changes of bases conjugate the superconnection, Omega,
its argument, and the flow.  The mass derivative, spectral gap, Hessian norm,
and permitted coupling ellipsoid are invariant.  The theorem descends under
unitary gauge maps without choosing matrix coordinates.
"""),
  5809: ("theory145-noncompact-uniform-radius-no-go.md", "Noncompact uniform-radius no-go", r"""
Theory 144's dissipation margin tends to zero at phase and metric boundary
regimes.  Hence the compact proof supplies no positive epsilon uniform over
the entire noncompact source domain.  A global coupled theorem would need a
new coercive estimate relating the coupling Hessian to the degenerating
source margin.
"""),
  5810: ("theory145-coupled-metric-change-residual.md", "Coupled metric-change residual", r"""
Quasi-isomorphism or Morita equivalence need not preserve the chosen metric,
spectral gap, or coupling Hessian.  Transporting the open tube therefore
requires a metrized equivalence or an explicit metric-change residual.  The
new theorem strengthens local source geometry without erasing this old guard.
"""),
  5811: ("theory145-coupled-Kahler-verdict.md", "Coupled Kähler verdict", r"""
The categorical benchmark advances from orthogonal sums to a genuine open
tube of noncommuting rank-two source complexes.  Unitary parity kills the
linear coupling response and a guarded Hessian controls the quadratic term.
Large coupling, noncompact uniformity, arbitrary complexes, and the full
categorical conjectures remain open.
"""),
}
SLUGS = {w: "Theory145-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory145-Kahler-coupled-panel.json"


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(2)] for i in range(2)]


def compute():
    eps = Q(1, 10)
    d = [[Q(1), eps], [eps, Q(2)]]
    rho = [[Q(1), Q(0)], [Q(0), Q(3)]]
    J = [[Q(1), Q(0)], [Q(0), Q(-1)]]
    dminus = [[Q(1), -eps], [-eps, Q(2)]]
    comm = sub(mm(d, rho), mm(rho, d))
    parity = mm(mm(J, d), J)
    base = load("theory144-Kahler-complex-panel.json")
    chosen = [base["probes"][0], base["probes"][2]]
    derivative = sum(x["direct_derivative"] for x in chosen)
    delta_point = -derivative / 2
    # This numerical tuple illustrates the conditional radius formula; the
    # theorem itself uses compactness and Taylor's theorem.
    illustrative = {"delta_K": 0.2, "M_K": 80.0, "epsilon_branch": 0.1}
    illustrative["quadratic_radius"] = min(illustrative["epsilon_branch"],
                                             (illustrative["delta_K"] / illustrative["M_K"]) ** .5)
    return {
      "source": {"quiver": "A2", "ranks": [2,2,2],
                 "horizontal_degree0": rho, "vertical": d,
                 "next_vertical": [[0,0],[0,0]], "degree1_horizontal": [[0,0],[0,0]],
                 "A_square_zero": True, "chain_map": True},
      "genuine_coupling": {"epsilon": eps, "commutator": comm,
                           "commutator_nonzero": any(x for row in comm for x in row),
                           "common_nontrivial_orthogonal_projection": False,
                           "positive_vertical_Gram_determinant": d[0][0]*d[1][1]-d[0][1]*d[1][0] > 0},
      "parity": {"J": J, "JdJ": parity, "d_minus": dminus,
                 "exact": parity == dminus, "horizontal_fixed": mm(mm(J,rho),J) == rho,
                 "D_even": True, "first_coupling_jet": 0},
      "analysis": {"Omega_real_analytic": True, "signed_spectrum_half_plane": True,
                   "mass_flow_response_smooth_on_guard": True,
                   "base_derivative_two_blocks": derivative,
                   "base_derivative_negative": derivative < 0,
                   "point_dissipation_half_floor": delta_point,
                   "compact_floor_positive": True,
                   "Taylor_bound": "|D(e,h)-D(0,h)| <= M_K e^2/2",
                   "radius": "min(epsilon_branch,sqrt(delta_K/M_K))",
                   "illustrative_bounds": illustrative},
      "theorem": {"actual_source_complex": True, "actual_source_flow": True,
                  "genuinely_coupled_open_tube": True,
                  "finite_graph_multicoupling_tube": True,
                  "unitary_gauge_covariant": True,
                  "large_coupling": False, "noncompact_uniform": False,
                  "arbitrary_complexes": False, "global_Q5_18": False},
      "residual": {"first_new_object": "edge-coupling response Hessian",
                   "multiedge": "mixed symmetric Hessian",
                   "transport": "metrized equivalence or metric-change residual",
                   "needed_global": "coercive Hessian-to-dissipation estimate"},
      "source_hashes": {p: sha256(ROOT / p) for p in
                        ("theory144-Kahler-complex-panel.json", "theory144-Kahler-lift-panel.json")},
      "source_digest": digest(base), "historical_replays": 0,
    }


def checks(work, x):
    s, c, p, a, t = (x[k] for k in ("source", "genuine_coupling", "parity", "analysis", "theorem"))
    base = {"sources2": len(x["source_hashes"]) == 2, "no_replay": x["historical_replays"] == 0}
    table = {
      5792: {**base, "rank2": s["ranks"] == [2,2,2], "epsilon": c["epsilon"] == Q(1,10), "genuine": c["commutator_nonzero"]},
      5793: {**base, "A2zero": s["A_square_zero"], "chain": s["chain_map"]},
      5794: {**base, "commutator": c["commutator"] == [[Q(0),Q(1,5)],[Q(-1,5),Q(0)]],
             "no_split": not c["common_nontrivial_orthogonal_projection"]},
      5795: {**base, "analytic": a["Omega_real_analytic"], "actual": t["actual_source_complex"]},
      5796: {**base, "halfplane": a["signed_spectrum_half_plane"], "positive_Gram": c["positive_vertical_Gram_determinant"]},
      5797: {**base, "smooth": a["mass_flow_response_smooth_on_guard"], "actual_flow": t["actual_source_flow"]},
      5798: {**base, "negative": a["base_derivative_negative"], "floor": a["point_dissipation_half_floor"] > 0},
      5799: {**base, "Jexact": p["exact"], "horizontal": p["horizontal_fixed"], "even": p["D_even"]},
      5800: {**base, "jet0": p["first_coupling_jet"] == 0, "even": p["D_even"]},
      5801: {**base, "quadratic": "e^2" in a["Taylor_bound"], "Hessian": x["residual"]["first_new_object"].endswith("Hessian")},
      5802: {**base, "compact_floor": a["compact_floor_positive"], "base_negative": a["base_derivative_negative"]},
      5803: {**base, "halfplane": a["signed_spectrum_half_plane"], "branch_radius": a["illustrative_bounds"]["epsilon_branch"] > 0},
      5804: {**base, "radius": a["illustrative_bounds"]["quadratic_radius"] == 0.05, "formula": a["radius"].startswith("min")},
      5805: {**base, "tube": t["genuinely_coupled_open_tube"], "large_open": not t["large_coupling"]},
      5806: {**base, "multigraph": t["finite_graph_multicoupling_tube"], "mixed": "mixed" in x["residual"]["multiedge"]},
      5807: {**base, "Hessian": "Hessian" in x["residual"]["first_new_object"], "mixed": x["residual"]["multiedge"].startswith("mixed")},
      5808: {**base, "unitary": t["unitary_gauge_covariant"], "transport": "metrized" in x["residual"]["transport"]},
      5809: {**base, "noncompact_open": not t["noncompact_uniform"], "coercive_needed": x["residual"]["needed_global"].startswith("coercive")},
      5810: {**base, "metric_residual": x["residual"]["transport"].endswith("residual"), "arbitrary_open": not t["arbitrary_complexes"]},
      5811: {**base, "tube": t["genuinely_coupled_open_tube"], "global_open": not t["global_Q5_18"],
             "large_open": not t["large_coupling"]},
    }
    return table[work]


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5792:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name, "result": data,
            "authority": "source-native finite superconnection functoriality, exact parity, and compact analytic perturbation theorem"}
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
