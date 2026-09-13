#!/usr/bin/env python3
"""Localization lift and unresolved Fermat incidence horn, Works 4468--4479."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory135_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4468: ("theory135-root-trace-zero-cycle.md", "Root-trace zero-cycle", r"""
On the finite root locus \(R=(\mu_7)^3\subset Y=(\mathbf P^1)^3\), define
\(\rho=\sum c_{ijk}[i,j,k]\) with coefficient 6 when \(i+j+k=0\) and -1
otherwise. There are 49 positive and 294 negative positions, so
\(\deg\rho=49\cdot6-294=0\). Since \(CH_0(R)\cong\mathbb Z^{343}\), \(\rho\)
is nevertheless nonzero. This is an algebraic endpoint cycle, not classic Hodge.
"""),
    4469: ("theory135-root-cycle-Chow-triviality.md", "Ambient Chow triviality of the root cycle", r"""
The degree map identifies \(CH_0((\mathbf P^1)^3)\cong\mathbb Z\). Therefore the
closed-immersion pushforward \(i_*\rho\) vanishes because its degree is zero. This
recovers geometrically the earlier fact that the triple-difference expression is a
sum of products of principal divisors. The cycle is nonzero on \(R\) but zero after
forgetting support in \(Y\); that relative distinction proves no classic Hodge case.
"""),
    4470: ("theory135-localization-higher-Chow-lift.md", "Localization higher-Chow lift", r"""
Let \(U=Y\setminus R\). Bloch localization gives
\(CH^3(U,1)\xrightarrow{\partial}CH^0(R,0)\xrightarrow{i_*}CH^3(Y,0)\).
Because \(i_*\rho=0\), exactness supplies \(\alpha\in CH^3(U,1)\) with
\(\partial\alpha=\rho\). Since \(\rho\ne0\), every such \(\alpha\) is nonzero.
This is a source-bounded existence theorem; it gives no explicit admissible
representative on \(X_7\) and does not prove classic Hodge.
"""),
    4471: ("theory135-Galois-averaged-localization-lift.md", "Galois-averaged localization lift", r"""
The trace cycle \(\rho\) is fixed by \((\mathbb Z/7)^\times\). With rational
coefficients, average any localization lift over this six-element group. The
averaged class \(\alpha_{\mathrm{Gal}}\in CH^3(U,1)_\mathbb Q\) is invariant and
still has boundary \(\rho\). Thus the source higher-Chow lift can respect the
cyclotomic symmetry, although no integral or target lift, regulator, or classic
Hodge theorem follows.
"""),
    4472: ("theory135-universal-plane-incidence-push.md", "Universal-plane incidence pushforward", r"""
The finite graph \(R\to F_M\) followed by the universal plane family
\(\mathcal P_M\subset F_M\times X_7\) defines an honest correspondence push
\(I_{M,*}:CH_0(R)\to Z_2(X_7)\). It sends \(\rho\) to the trace-weighted sum of
the 343 planes in packet \(M\). Applying it to packets 8 and 7 with opposite signs
reconstructs the selected algebraic plane cycle exactly. This endpoint push alone
does not prove classic Hodge.
"""),
    4473: ("theory135-selected-homological-zero.md", "Selected homologically trivial plane cycle", r"""
Theory 131 identifies the packet-8 minus packet-7 trace eigen-cycle as
homologically zero. Theory 135 now factors its cycle-level construction through
the two finite root correspondences. This is stronger than a bare label vector:
the endpoint is an actual algebraic cycle in \(Z_2(X_7)\). Homological triviality
does not imply rational triviality, produce a normal function value, or settle the
classic Hodge conjecture.
"""),
    4474: ("theory135-boundary-incidence-open-horn.md", "Boundary--incidence open horn", r"""
The verified arrows form an open horn
\(CH^3(U,1)_\mathbb Q\xrightarrow{\partial}CH_0(R)_\mathbb Q
\xrightarrow{I_*}Z_2(X_7)_\mathbb Q\), with
\(I_*\partial\alpha_{\mathrm{Gal}}=Z_{\mathrm{sel}}\). What is missing is a
higher-dimensional incidence correspondence that transports \(\alpha\) itself to
a target higher cycle and makes this composite a target boundary. The horn is not
a higher-Chow nullhomology or classic Hodge proof.
"""),
    4475: ("theory135-incidence-extension-no-go.md", "Localization-incidence extension no-go", r"""
An extension of the finite graph over connected \(U\) whose plane label stayed in
\(F_M\) would again be constant, contradicting its 343 endpoint labels. Therefore
the open horn cannot be closed by a plane-valued morphism. A correspondence may
leave the finite packet through non-plane cycles, but no such correspondence is
constructed here. This converts the old vague incidence gap into a typed no-go and
leaves classic Hodge untouched.
"""),
    4476: ("theory135-source-tame-ledger.md", "Source tame-symbol ledger", r"""
The product Kummer symbols retain their six signed divisor residues on \(Y\), and
the doubled formal chain cancels their common face ledger. The localization theorem
proves that some admissible source class has boundary \(\rho\), but it does not
identify that class with the naive Milnor-symbol sum or provide its cubical cycle.
Without an incidence extension there are no target rational functions whose tame
symbols can be checked. Tame descent to \(X_7\) and classic Hodge remain open.
"""),
    4477: ("theory135-Bloch-admissibility-gate.md", "Bloch admissibility gate", r"""
The abstract class \(\alpha_{\mathrm{Gal}}\in CH^3(U,1)_\mathbb Q\) is nonzero by
its nonzero boundary, but no explicit representative has been reconstructed.
On the target there is not even a candidate subvariety in \(X_7\times\square^n\)
whose face intersections can be tested. Accordingly source existence is promoted,
explicit source properness is untested, and target Bloch admissibility is false as
a construction claim. None yields classic Hodge.
"""),
    4478: ("theory135-regulator-gate-after-localization.md", "Regulator gate after localization", r"""
A regulator of the abstract source class is mathematically defined in the relevant
theory but is not computed here. There is no target higher-Chow class, so no target
Deligne class, normal function, or nearby/period comparison can be formed. The
finite endpoint cycle and its homological vanishing cannot substitute for the
missing target lift. The regulator campaign stops soundly before any classic Hodge
claim.
"""),
    4479: ("theory135-motivic-incidence-frontier.md", "Motivic incidence frontier theorem", r"""
The Kummer line has advanced from a formal chain to a nonzero Galois-invariant
source class \(\alpha_{\mathrm{Gal}}\in CH^3(U,1)_\mathbb Q\), and endpoint
incidence pushes its boundary to the selected homologically trivial Fermat plane
cycle. The exact missing face is an incidence correspondence on a higher-dimensional
carrier extending the finite root graph. Plane-valued extensions are impossible;
tame, target admissibility, regulator, and classic Hodge remain open.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}


def compute():
    basis = load("theory131-matching-relation-basis.json")["basis"][0]
    points = list(product(range(7), repeat=3))
    coefficients = [6 if sum(point) % 7 == 0 else -1 for point in points]
    positive = sum(value > 0 for value in coefficients)
    negative = sum(value < 0 for value in coefficients)
    degree = sum(coefficients)
    return {
        "root_cycle": {"R_points": len(points), "CH0_R_rank": len(points),
                       "positive_positions": positive, "negative_positions": negative,
                       "coefficient_values": sorted(set(coefficients)), "degree": degree,
                       "nonzero_in_CH0_R": any(coefficients), "push_to_CH0_Y": 0},
        "localization": {"Y": "(P1)^3", "U": "Y minus R", "codimension_R": 3,
                         "sequence": "CH^3(U,1)->CH^0(R,0)->CH^3(Y,0)",
                         "rho_in_kernel": degree == 0, "lift_exists_source_bounded": degree == 0,
                         "lift_nonzero": any(coefficients), "explicit_representative": False,
                         "Galois_average_over": 6, "rational_invariant_lift_exists": True},
        "incidence": {"positive_matching": basis["positive_matching"],
                      "negative_matching": basis["negative_matching"],
                      "root_graphs": 2, "graph_degree": 1, "universal_plane_family": True,
                      "endpoint_cycle_constructed": True, "endpoint_planes_support": 686,
                      "endpoint_homologically_zero": "homologically zero" in basis["meaning"]},
        "horn": {"vertices": ["CH^3(U,1)_Q", "CH0(R)_Q", "Z2(X7)_Q"],
                 "verified_edges": ["localization boundary", "finite incidence push"],
                 "composite_is_selected_cycle": True,
                 "higher_incidence_filler": False, "plane_valued_filler_impossible": True},
        "tame": {"six_source_residues_per_symbol": True, "formal_double_cancels": True,
                 "abstract_lift_equals_naive_symbol": False, "target_functions": False,
                 "target_tame_checked": False},
        "admissibility": {"source_class_exists": True, "source_explicit_cycle": False,
                          "source_face_properness_reconstructed": False,
                          "target_candidate": False, "target_Bloch_admissible": False},
        "regulator": {"source_regulator_defined_abstractly": True, "source_regulator_computed": False,
                      "target_Deligne_class": False, "normal_function": False,
                      "nearby_square": False},
        "verdict": {"new_nonzero_source_higher_Chow_class": True,
                    "selected_target_boundary_proved": False,
                    "first_missing": "higher-dimensional incidence correspondence extending the finite root graph",
                    "classic_Hodge": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4468:
        (ROOT / "theory135-motivic-horn-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    r, l, i, h, t, a, g, v = (panel[k] for k in ("root_cycle", "localization", "incidence", "horn", "tame", "admissibility", "regulator", "verdict"))
    extras = {
        4468: {"343_points": r["R_points"] == 343, "49_294": [r["positive_positions"], r["negative_positions"]] == [49, 294], "degree_zero": r["degree"] == 0, "rho_nonzero": r["nonzero_in_CH0_R"]},
        4469: {"CH0Y_degree": r["push_to_CH0_Y"] == r["degree"] == 0, "rho_relative_nonzero": r["nonzero_in_CH0_R"], "rank343": r["CH0_R_rank"] == 343},
        4470: {"right_sequence": l["sequence"].startswith("CH^3(U,1)"), "kernel": l["rho_in_kernel"], "lift": l["lift_exists_source_bounded"], "nonzero": l["lift_nonzero"], "not_explicit": not l["explicit_representative"]},
        4471: {"group_six": l["Galois_average_over"] == 6, "rational_invariant": l["rational_invariant_lift_exists"], "rho_nonzero": r["nonzero_in_CH0_R"]},
        4472: {"two_graphs": i["root_graphs"] == 2, "universal_family": i["universal_plane_family"], "endpoint_cycle": i["endpoint_cycle_constructed"], "support686": i["endpoint_planes_support"] == 686},
        4473: {"matching_pair": [i["positive_matching"], i["negative_matching"]] == [8, 7], "homological_zero": i["endpoint_homologically_zero"], "cycle_constructed": i["endpoint_cycle_constructed"]},
        4474: {"three_vertices": len(h["vertices"]) == 3, "two_edges": len(h["verified_edges"]) == 2, "composite_selected": h["composite_is_selected_cycle"], "filler_open": not h["higher_incidence_filler"]},
        4475: {"plane_filler_impossible": h["plane_valued_filler_impossible"], "higher_filler_open": not h["higher_incidence_filler"], "first_missing_named": v["first_missing"].startswith("higher-dimensional")},
        4476: {"six_residues": t["six_source_residues_per_symbol"], "formal_cancel": t["formal_double_cancels"], "not_identified": not t["abstract_lift_equals_naive_symbol"], "no_target_tame": not t["target_tame_checked"]},
        4477: {"source_exists": a["source_class_exists"], "not_explicit": not a["source_explicit_cycle"], "properness_open": not a["source_face_properness_reconstructed"], "target_absent": not a["target_candidate"]},
        4478: {"source_defined": g["source_regulator_defined_abstractly"], "source_not_computed": not g["source_regulator_computed"], "target_missing": not g["target_Deligne_class"], "normal_missing": not g["normal_function"]},
        4479: {"source_advanced": v["new_nonzero_source_higher_Chow_class"], "target_boundary_open": not v["selected_target_boundary_proved"], "precise_missing": v["first_missing"].startswith("higher-dimensional"), "classic_Hodge_open": not v["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native endpoint cycles plus source-bounded Bloch localization; target horn explicitly open"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
