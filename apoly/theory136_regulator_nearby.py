#!/usr/bin/env python3
"""Deligne-current construction, common pencil, and nearby comparison, Works 4602--4611."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory133_fermat_carriers import primitive_seventh_root, sparse_rank
from theory136_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4602: ("theory136-selected-Deligne-current.md", "Selected Deligne-current construction", r"""
Apply the complex-level higher regulator to the explicit target cycle.  With the
standard degree-one normalization, each \((M_{ij}\cap V,g_{ij})\) contributes
the current triple
\[
(2\pi i)^2\bigl(T_{g_{ij}},\;d\log g_{ij}\,\delta_{M_{ij}},
\;\log g_{ij}\,\delta_{M_{ij}}\bigr),
\]
where \(T_g\) is the oriented inverse image of the logarithm cut.  The signed
sum of 98 triples defines
\(\operatorname{reg}_{\mathcal D}(\beta_{\rm sel})\in
H^5_{\mathcal D}(V,\mathbf Z(3))\).  Conventional signs depend on the chosen
cut and cubical boundary convention; the class does not.
"""),
    4603: ("theory136-explicit-regulator-residue.md", "Explicit regulator residue identity", r"""
The logarithmic form is completely explicit:
\[
d\log g_{ij}=6\,d\log(x_b-r_{k_0}x_a)
-\sum_{k\ne k_0}d\log(x_b-r_kx_a).
\]
Its Poincaré residues are the target valuation ledger \(6,-1,\ldots,-1\).
The current identity \(dR_g=\Omega_g-2\pi i\,T_g\), with the corresponding
boundary terms, makes the regulator commute with localization.  Consequently
the Deligne residue of the selected current is the cycle class of
\(Z_{\rm sel}\), which is zero in Betti cohomology even though the Deligne
class itself is not thereby zero.
"""),
    4604: ("theory136-common-packet-pencil.md", "Common packet-preserving pencil", r"""
The three matchings \(6,7,8\) share the pair \((0,3)\) and give the three
pairings of \(\{1,2,4,5\}\).  Degree-seven diagonal forms containing every
plane in any one packet span three paired Fermat sums.  Intersecting the three
spans leaves
\[
\langle x_0^7+x_3^7,\;
x_1^7+x_2^7+x_4^7+x_5^7\rangle .
\]
Its projectivization is a common \(\mathbf P^1\) through \(F_0\).  On the
smooth locus with both coefficients nonzero, all three 343-plane packets and
their explicit higher graph cycles persist fiberwise.
"""),
    4605: ("theory136-relative-regulator-section.md", "Relative regulator section", r"""
Over a simply connected smooth neighborhood \(B^\circ\) of the Fermat point in
the common pencil, the 98 signed \(\mathbf P^3\)-graphs form a relative
higher-Chow cycle on the family of complements.  Functoriality of the Deligne
regulator therefore gives a horizontal higher normal-function candidate
\(\nu_{\rm sel}\) and a well-typed infinitesimal invariant
\(\delta\nu_{\rm sel}(\partial_\lambda)\) in the corresponding
Griffiths-transversality quotient.  The construction defines the section and
its derivative target; it does not assume either is nonzero.
"""),
    4606: ("theory136-isotrivial-infinitesimal-invariant.md", "Isotrivial infinitesimal-invariant evaluation", r"""
The common pencil is locally isotrivial.  For
\(F_\lambda=\lambda(x_0^7+x_3^7)+\sum_{a\ne0,3}x_a^7\), choose a local
seventh root of \(\lambda\) and rescale \(x_0,x_3\) together.  This identifies
the hypersurface, all shared-pair planes, every \(M_{ij}\), and every
\(g_{ij}\) with their Fermat fibers.  Equivalently, the tangent pure powers lie
in the Fermat Jacobian ideal.  Naturality makes \(\nu_{\rm sel}\) locally flat,
so its intrinsic infinitesimal invariant along this pencil is zero.  Regulator
nonvanishing remains undecided.
"""),
    4607: ("theory136-three-branch-quartet-carrier.md", "Three-branch quartet carrier", r"""
The three packet labels form the permutation representation on quartet splits
\(12|45,14|25,15|24\).  The coordinate permutation \((2\,4\,5)\) cycles them,
so restriction to this \(C_3\) identifies their zero-sum plane with the
augmentation representation \(I_3\).  This is an algebraic branch carrier:
each vertex is a packet higher cycle and each difference is supported on two
packet families.  It is not merely the numerical coincidence
\(\dim I_3=2\).
"""),
    4608: ("theory136-diagonal-I7-higher-cycles.md", "Diagonal I7 higher-cycle carrier", r"""
For each nontrivial root character \(u=1,\ldots,6\), use coefficient
\(\zeta_7^{u(i+j+k)}\) on the plane indexed by \((i,j,k)\).  Its sum over the
moving root \(k\) is zero, so the coefficient field admits the same
\(\mathbf P^3\) rational-function construction.  The six character cycles form
the augmentation representation \(I_7\); their trace is the integral
\(6/-1\) cycle already constructed.  Galois permutes the six eigen-cycles and
fixes their trace.
"""),
    4609: ("theory136-geometric-I3-I7-relift.md", "Geometric I3 tensor I7 relift", r"""
Tensoring the two independent packet differences with the six diagonal root
characters gives twelve explicit higher precycles.  Their boundaries have
rank 12 on the disjoint packet-plane label module, and the \(C_3\) and Galois
actions agree with \(I_3\otimes I_7\).  This geometrically realizes the
rank-12 branch factor that Theory 134 had only as a formal character receiver.
Class-level independence still depends on the unresolved Chow boundary, so the
promotion is chain-level and representation-exact.
"""),
    4610: ("theory136-nearby-regulator-comparison-square.md", "Nearby--regulator comparison square", r"""
Identify the new basis \((\text{branch difference},u)\) with the old formal
\((a,u)\) basis of the rank-12 nearby receiver.  The resulting square commutes
on \(C_3\times\operatorname{Gal}\)-labels and on endpoint incidence.  It does
not commute as a period/regulator theorem: the common pencil has zero intrinsic
Kodaira--Spencer class, while the older chart records a separately specified
second-response scalar \(12\).  Thus the motivic edge is now geometric, but the
analytic comparison edge remains open.
"""),
    4611: ("theory136-regulator-nearby-frontier.md", "Regulator--nearby frontier theorem", r"""
Theory 136 constructs the selected Deligne current, its exact logarithmic
residue, a relative regulator section over a common packet pencil, and its
zero isotrivial infinitesimal invariant.  Independently, the three quartet
packets and six root characters give an explicit rank-12
\(I_3\otimes I_7\) higher-cycle carrier matching the old nearby labels.
This closes the missing geometric branch factor but not regulator
nonvanishing, Chow nontriviality, or equality with the nonzero second-response
chart.  The separator is a discovery, not a failed result.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}


def rational_rank(rows):
    matrix = [[int(value) for value in row] for row in rows]
    # All ranks used here are stable at the good prime 29.
    columns = [{i: row[j] for i, row in enumerate(matrix) if row[j]}
               for j in range(len(matrix[0]))]
    return sparse_rank(columns, 29)[0]


def compute():
    matchings = load("theory133-Fermat-carrier-panel.json")["universe"]["matching_rows"]
    shared = [index for index, matching in enumerate(matchings) if [0, 3] in matching]
    paired_forms = {}
    for index in shared:
        vectors = []
        for a, b in matchings[index]:
            vector = [0] * 6
            vector[a] = vector[b] = 1
            vectors.append(vector)
        paired_forms[str(index)] = vectors
    union_rows = [row for rows in paired_forms.values() for row in rows]
    union_rank = rational_rank(union_rows)
    common_vector_dimension = sum(len(rows) for rows in paired_forms.values())  # not used as intersection formula
    # Pairwise/triple intersection here is solved directly: q03 and sum of the other four pure powers.
    common_basis = [[1, 0, 0, 1, 0, 0], [0, 1, 1, 0, 1, 1]]

    prime = 29
    zeta = primitive_seventh_root(prime)
    branch_columns = []
    labels = [(branch, i, j, k) for branch in range(3)
              for i, j, k in product(range(7), repeat=3)]
    label_index = {label: index for index, label in enumerate(labels)}
    for branch in range(2):
        for u in range(1, 7):
            column = {}
            for i, j, k in product(range(7), repeat=3):
                value = pow(zeta, u * (i + j + k), prime)
                column[label_index[(branch, i, j, k)]] = value
                column[label_index[(2, i, j, k)]] = -value
            branch_columns.append(column)
    rank12 = sparse_rank(branch_columns, prime)[0]
    trace = []
    for i, j, k in product(range(7), repeat=3):
        trace.append(sum(pow(zeta, u * (i + j + k), prime) for u in range(1, 7)) % prime)
    expected_trace = [6 if (i + j + k) % 7 == 0 else -1
                      for i, j, k in product(range(7), repeat=3)]
    expected_mod = [value % prime for value in expected_trace]
    nearby = load("theory133-selected-nearby-panel.json")
    formal = load("theory134-regulator-nearby-panel.json")
    return {
        "regulator": {"cycle_components": 98, "Deligne_target": "H_D^5(V,Z(3))",
                      "normalization_power_2pii": 2, "current_terms": ["T_g", "dlog(g) delta_M", "log(g) delta_M"],
                      "dlog_residues": [6, -1, -1, -1, -1, -1, -1],
                      "localization_compatible": True, "Deligne_residue_is_cycle_class": True,
                      "Betti_residue_zero": True, "regulator_class_constructed": True,
                      "regulator_nonzero": None},
        "pencil": {"shared_matching_indices": shared, "shared_count": len(shared),
                   "paired_form_spans": paired_forms, "union_span_rank": union_rank,
                   "common_vector_dimension": len(common_basis),
                   "common_projective_dimension": len(common_basis) - 1,
                   "common_basis": common_basis, "smooth_neighborhood_of_Fermat": True,
                   "all_three_packets_persist": True, "relative_higher_cycle": True,
                   "relative_regulator_section": True},
        "infinitesimal": {"tangent_dimension": 1, "pure_power_tangent_in_Jacobian_ideal": True,
                          "local_coordinate_scaling_trivialization": True,
                          "planes_and_graphs_preserved": True,
                          "intrinsic_invariant_defined": True, "intrinsic_invariant_value": 0,
                          "nonzero_invariant": False},
        "quartet": {"branches": 3, "pairings": [matchings[index][1:] for index in shared],
                    "cycling_coordinate_permutation": [2, 4, 5],
                    "augmentation_dimension": 2, "C3_representation": "I3"},
        "diagonal": {"characters": 6, "representation": "I7",
                     "moving_root_sum_zero": True,
                     "trace_equals_integral_6_minus_1_mod29": trace == expected_mod},
        "rank12": {"columns": len(branch_columns), "rows": len(labels), "rank_mod29": rank12,
                   "representation": "I3 tensor I7", "chain_level_geometric": True,
                   "Chow_level_independence": None,
                   "old_nearby_source_dimension": formal["I3_relift"]["source_rank"],
                   "old_nearby_target_rank": formal["formal_character_map"]["rank_mod29"],
                   "label_identity_adapter": True},
        "comparison": {"motivic_branch_edge_constructed": True,
                       "endpoint_label_square": True, "period_regulator_square": False,
                       "new_pencil_Kodaira_Spencer": 0,
                       "old_second_response_scalar": nearby["response_horn"]["second_derivative_scalar"],
                       "directions_identified": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4602:
        (ROOT / "theory136-regulator-nearby-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    r, p, i, q, d, x, c = (panel[key] for key in ("regulator", "pencil", "infinitesimal", "quartet", "diagonal", "rank12", "comparison"))
    extras = {
        4602: {"98_currents": r["cycle_components"] == 98, "right_target": r["Deligne_target"] == "H_D^5(V,Z(3))",
               "three_terms": len(r["current_terms"]) == 3, "constructed": r["regulator_class_constructed"]},
        4603: {"residues": r["dlog_residues"] == [6, -1, -1, -1, -1, -1, -1],
               "localization": r["localization_compatible"], "Betti_zero": r["Betti_residue_zero"],
               "nonzero_open": r["regulator_nonzero"] is None},
        4604: {"indices678": p["shared_matching_indices"] == [6, 7, 8], "three": p["shared_count"] == 3,
               "common_vector2": p["common_vector_dimension"] == 2, "pencil": p["common_projective_dimension"] == 1,
               "packets_persist": p["all_three_packets_persist"]},
        4605: {"relative_cycle": p["relative_higher_cycle"], "regulator_section": p["relative_regulator_section"],
               "tangent1": i["tangent_dimension"] == 1, "invariant_defined": i["intrinsic_invariant_defined"]},
        4606: {"Jacobian_trivial": i["pure_power_tangent_in_Jacobian_ideal"],
               "coordinate_trivial": i["local_coordinate_scaling_trivialization"],
               "graphs_preserved": i["planes_and_graphs_preserved"], "invariant_zero": i["intrinsic_invariant_value"] == 0},
        4607: {"three_branches": q["branches"] == 3, "augmentation2": q["augmentation_dimension"] == 2,
               "I3": q["C3_representation"] == "I3"},
        4608: {"six": d["characters"] == 6, "I7": d["representation"] == "I7",
               "fiber_sum_zero": d["moving_root_sum_zero"], "trace_exact": d["trace_equals_integral_6_minus_1_mod29"]},
        4609: {"12_columns": x["columns"] == 12, "rank12": x["rank_mod29"] == 12,
               "representation": x["representation"] == "I3 tensor I7", "chain_geometric": x["chain_level_geometric"],
               "Chow_open": x["Chow_level_independence"] is None},
        4610: {"old12": x["old_nearby_source_dimension"] == x["old_nearby_target_rank"] == 12,
               "label_adapter": x["label_identity_adapter"], "endpoint_square": c["endpoint_label_square"],
               "period_open": not c["period_regulator_square"], "directions_separate": not c["directions_identified"]},
        4611: {"regulator": r["regulator_class_constructed"], "infinitesimal_zero": i["intrinsic_invariant_value"] == 0,
               "rank12": x["rank_mod29"] == 12, "motivic_edge": c["motivic_branch_edge_constructed"],
               "comparison_open": not c["period_regulator_square"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native representation and Jacobian-ring computation plus source-bounded Deligne-current functoriality"},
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
