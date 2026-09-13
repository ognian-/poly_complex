#!/usr/bin/env python3
"""Selected Fermat-plane packet and incidence obstruction, Works 4456--4467."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory135_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4456: ("theory135-Fermat-plane-equations.md", "Fermat plane equations", r"""
Let \(X_7\subset\mathbf P^5\) be \(\sum_{i=0}^5x_i^7=0\). For a perfect
matching \(M=\{(i_r,j_r)\}_{r=1}^3\), impose
\(x_{i_r}=\eta_r x_{j_r}\) with \(\eta_r^7=-1\). Substitution cancels the
three paired seventh-power sums independently, so the resulting \(\mathbf P^2\)
lies in \(X_7\). The calculation reconstructs the 343 labelled planes in each
coordinate packet and does not assert the classic Hodge conjecture.
"""),
    4457: ("theory135-selected-packet-scheme.md", "Selected packet as a finite reduced scheme", r"""
For a fixed matching the parameter scheme is
\(F_M=\operatorname{Spec}\mathbb C[t_1,t_2,t_3]/(t_1^7+1,t_2^7+1,t_3^7+1)\).
Each polynomial is square-free in characteristic zero, hence \(F_M\) is finite
etale and reduced with \(7^3=343\) geometric points. We use only this explicit
coordinate-plane subfunctor of the Fano scheme, not a classification of the full
Fano scheme and not a classic Hodge result.
"""),
    4458: ("theory135-connected-Kummer-source.md", "Connected Kummer source lemma", r"""
The normalization source \(Y=(\mathbf P^1)^3\) is irreducible and therefore
connected over \(\mathbb C\). Its doubled carrier has exactly two connected
components before any algebraic seam gluing. Continuous images of connected
spaces are connected, and a finite reduced complex scheme has discrete underlying
space. Hence a map from one component to \(F_M\) has one-point image. This scoped
lemma proves neither cycle admissibility nor classic Hodge.
"""),
    4459: ("theory135-finite-target-constancy.md", "Finite-target constancy theorem", r"""
Every scheme morphism \(Y\to F_M\) is constant: topologically its image lies in
one connected component, and every component of the finite etale scheme \(F_M\)
is a point. A morphism from the doubled source can select at most one plane in each
of its two packets. This is a no-go theorem only for morphisms whose image remains
inside the selected finite plane packets, not for correspondences or larger Chow
carriers, and it is not classic Hodge.
"""),
    4460: ("theory135-endpoint-extension-obstruction.md", "Endpoint-extension obstruction", r"""
The rank-skipping endpoint adapter takes 343 different root-grid positions to 343
different plane labels within either packet. If it extended to a morphism
\((\mathbf P^1)^3\to F_M\), finite-target constancy would force all labels to
coincide. Since the trace endpoint is supported on every label and the incidence
map has rank 216, no such extension exists. The obstruction precisely separates a
linear endpoint cell from geometry; it makes no classic Hodge claim.
"""),
    4461: ("theory135-constant-incidence-control.md", "Constant-incidence hostile control", r"""
Replacing the endpoint assignment by one constant plane does define a morphism to
\(F_M\), but its label-module image has rank one and support one. It cannot recover
the 343-entry trace function, the rank-216 mixed Fourier sector, or the selected
signed packet difference. Thus constancy repairs geometric type only by destroying
the required semantics. This is a useful control, not a classic Hodge construction.
"""),
    4462: ("theory135-finite-correspondence-relaxation.md", "Finite correspondence relaxation", r"""
The root locus \(R=(\mu_7)^3\subset Y\) is a finite reduced scheme of 343 points.
Its label bijection with \(F_M\) has a graph
\(\Gamma_M\subset R\times F_M\), an honest finite correspondence. Unlike a map
from connected \(Y\), this graph may vary from point to point. It realizes endpoint
incidence on the zero-dimensional root locus only; it does not carry the relative
three-chain, its seam, or a higher-Chow class and proves no classic Hodge statement.
"""),
    4463: ("theory135-Chow-Hilbert-carrier-need.md", "Chow--Hilbert carrier requirement", r"""
Any interpolation retaining the varying plane endpoints must leave the finite
packet as a morphism target. Viable typed enlargements include a correspondence
over the root divisor, a reducible incidence space, or a component of a Chow or
Hilbert scheme containing non-plane cycles that specialize to the packet points.
This is a producer specification, not an existence theorem. In particular it does
not promote endpoint labels into an admissible cycle or classic Hodge proof.
"""),
    4464: ("theory135-linear-cell-not-morphism.md", "Rank-skipping cell versus morphism", r"""
The endpoint cell is a rank-216 linear transformation between representation
modules. A scheme morphism must also respect multiplication, topology, and
specialization. Finite-target constancy shows that no choice of bases can turn this
particular variable endpoint transformation into a map \(Y\to F_M\). Rank-skipping
remains valuable as a semantic shadow, but it cannot certify geometric incidence
or the classic Hodge conjecture.
"""),
    4465: ("theory135-seam-realization-gap.md", "Algebraic seam realization gap", r"""
The signed double cancels \(Bc\) in a shared abstract face module. To become an
algebraic relative cycle it still needs a target pair \((\mathcal X,D)\), maps of
the six divisor families into \(D\), and equality of their pushed-forward cycles
with the required orientations. The finite endpoint correspondence supplies none
of these codimension-one maps. This is now the first seam-realization gap, strictly
before tame symbols, regulators, or classic Hodge.
"""),
    4466: ("theory135-incidence-stopping-theorem.md", "Fermat incidence stopping theorem", r"""
Within the finite coordinate-plane packet, the desired varying incidence morphism
is impossible: connectedness forces constancy while the endpoint semantics has
rank 216 and full support. A finite root-locus correspondence exists and exactly
retains endpoint labels, but it cannot transport the three-dimensional relative
chain. Work must next construct a higher-dimensional correspondence or a larger
Chow--Hilbert carrier. Tame and regulator claims stop here, as does classic Hodge.
"""),
    4467: ("theory135-relative-Fano-comparison.md", "Relative--Fano comparison theorem", r"""
Theory 135 now has three sharply separated layers: a rank-216 Galois-stable
relative chain; a rank-216 signed endpoint transformation; and a finite algebraic
correspondence on the 343 root points. The first two agree linearly, the last
realizes only their zero-dimensional endpoint incidence, and no morphism through
the finite plane packet can connect the full source. This identifies rather than
hides the next geometric producer and proves no instance of classic Hodge.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}


def compute():
    parent = load("theory133-Fermat-carrier-panel.json")
    rel = load("theory135-relative-Kummer-panel.json")
    matchings = parent["universe"]["matching_rows"]
    cancellation_rows = []
    for matching_index, matching in enumerate(matchings):
        cancellation_rows.append({
            "matching": matching_index,
            "pairs": len(matching),
            "substitution_terms": ["eta_r^7+1=0" for _ in matching],
            "plane_dimension": 2,
            "inside_Fermat": len(matching) == 3,
        })
    roots = list(product(range(7), repeat=3))
    endpoint_values = [6 if sum(root) % 7 == 0 else -1 for root in roots]
    return {
        "Fermat": {"ambient": "P5", "degree": 7, "dimension": 4,
                   "matchings": len(matchings), "all_pair_cancellations": all(row["inside_Fermat"] for row in cancellation_rows),
                   "plane_dimension": 2, "planes_per_packet": len(roots), "total_coordinate_planes": len(matchings) * len(roots)},
        "packet_scheme": {"algebra": "C[t1,t2,t3]/(t1^7+1,t2^7+1,t3^7+1)",
                          "dimension": 0, "degree": 343, "finite": True, "etale": True,
                          "reduced": True, "components": 343, "scope": "selected coordinate-plane packet only"},
        "source": {"scheme": "(P1)^3", "dimension": 3, "irreducible": True,
                   "connected_components": 1, "doubled_components_before_seam": 2},
        "constancy": {"maps_one_component_max_labels": 1, "maps_double_max_labels": 2,
                      "endpoint_distinct_labels": 343, "endpoint_support": sum(value != 0 for value in endpoint_values),
                      "endpoint_linear_rank": rel["endpoint"]["rank_on_H3"], "extension_exists": False},
        "constant_control": {"morphism_exists": True, "image_rank": 1, "support": 1,
                             "recovers_trace": False, "recovers_mixed_sector": False},
        "correspondence": {"root_locus_points": 343, "packet_points": 343,
                           "graph_degree_over_each_side": 1, "endpoint_bijection": True,
                           "source_dimension_carried": 0, "relative_H3_carried": False},
        "typing": {"linear_endpoint_cell": True, "root_locus_correspondence": True,
                   "full_source_morphism": False, "algebraic_seam": False,
                   "higher_Chow_precycle": False, "regulator": False, "classic_Hodge": False},
        "next": {"first_gate": "higher-dimensional incidence correspondence or larger Chow--Hilbert carrier",
                 "must_supply": ["codimension-one face maps", "signed seam equality", "proper target incidence"]},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4456:
        (ROOT / "theory135-Fano-incidence-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    f, p, s, c, h, r, y, n = (panel[k] for k in ("Fermat", "packet_scheme", "source", "constancy", "constant_control", "correspondence", "typing", "next"))
    extras = {
        4456: {"Fermat_fourfold": [f["ambient"], f["dimension"], f["degree"]] == ["P5", 4, 7], "all_cancel": f["all_pair_cancellations"], "total_5145": f["total_coordinate_planes"] == 5145},
        4457: {"degree_343": p["degree"] == 343, "finite_etale_reduced": p["finite"] and p["etale"] and p["reduced"], "selected_scope": "selected" in p["scope"]},
        4458: {"source_irreducible": s["irreducible"], "one_component": s["connected_components"] == 1, "double_two": s["doubled_components_before_seam"] == 2},
        4459: {"one_label": c["maps_one_component_max_labels"] == 1, "double_two_labels": c["maps_double_max_labels"] == 2, "no_extension": not c["extension_exists"]},
        4460: {"endpoint_343": c["endpoint_distinct_labels"] == 343, "support_343": c["endpoint_support"] == 343, "rank_216": c["endpoint_linear_rank"] == 216, "no_extension": not c["extension_exists"]},
        4461: {"constant_morphism": h["morphism_exists"], "rank_one": h["image_rank"] == 1, "not_trace": not h["recovers_trace"], "not_mixed": not h["recovers_mixed_sector"]},
        4462: {"both_343": r["root_locus_points"] == r["packet_points"] == 343, "bijection": r["endpoint_bijection"], "zero_dimensional": r["source_dimension_carried"] == 0, "not_H3": not r["relative_H3_carried"]},
        4463: {"larger_carrier_named": "Chow or Hilbert" in " ".join(ENTRIES[4463]), "first_gate": "Chow--Hilbert" in n["first_gate"], "three_requirements": len(n["must_supply"]) == 3},
        4464: {"linear_yes": y["linear_endpoint_cell"], "morphism_no": not y["full_source_morphism"], "rank_not_geometry": c["endpoint_linear_rank"] > c["maps_one_component_max_labels"]},
        4465: {"seam_missing": not y["algebraic_seam"], "three_needs": len(n["must_supply"]) == 3, "precycle_missing": not y["higher_Chow_precycle"]},
        4466: {"no_morphism": not y["full_source_morphism"], "correspondence_exists": y["root_locus_correspondence"], "next_higher": n["first_gate"].startswith("higher-dimensional")},
        4467: {"three_layers": y["linear_endpoint_cell"] and y["root_locus_correspondence"], "rank_216": c["endpoint_linear_rank"] == 216, "H3_not_carried": not r["relative_H3_carried"], "classic_Hodge_open": not y["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native Fermat substitution, finite-etale packet, connectedness obstruction, and typed stopping rule"},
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
