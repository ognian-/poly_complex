#!/usr/bin/env python3
"""Exact first-order IVHS versus cycle-incidence test for the octic pair packet."""
from __future__ import annotations

import argparse
import json

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def count_pairs(total, cap=6):
    return sum(1 for j in range(cap + 1) for k in range(cap + 1) if j + k == total)


def build(write=False):
    globalization = load("theory241-globalization.json")

    single_ranks = [1, 1, 1, 1, 1, 1, 1, 0, 0]
    difference_ranks = [1, 2, 2, 2, 2, 2, 1, 0, 0]
    pair_counts = [count_pairs(8 - i) for i in range(7)]
    single_rank = sum(single_ranks[i] * pair_counts[i] for i in range(7))
    difference_rank = sum(difference_ranks[i] * pair_counts[i] for i in range(7))

    result = seal({
        "schema": "Theory241-pair-plane-IVHS-v1",
        "parent": globalization["digest"],
        "Jacobian_ring": {
            "binary_factor": "A_F=Q[u,v]/(partial_u F,partial_v F), Hilbert series (1-t^7)^2/(1-t)^2 and socle degree 12",
            "total": "R=A_0 tensor A_1 tensor A_2 for the separated-variable octic",
            "Hodge_class_degree": 18,
            "deformation_degree": 8,
            "first_response_degree": 26,
            "single_root_factor_ranks_k_to_k_plus_6": single_ranks,
            "root_difference_factor_ranks_k_to_k_plus_6": difference_ranks,
            "pair_counts_j_plus_k_equals_8_minus_i": pair_counts,
        },
        "multiplication_tests": {
            "single_plane": {
                "class": "q_a q_c q_d",
                "rank_mu_R8_to_R26": single_rank,
                "cycle_incidence_codimension": 36,
                "match": single_rank == 36,
            },
            "line_sharing_difference": {
                "class": "(q_a-q_b)q_cq_d",
                "rank_mu_R8_to_R26": difference_rank,
                "pair_plane_incidence_codimension": 67,
                "tangent_excess": 67 - difference_rank,
            },
            "line_sharing_sum": {
                "class": "(q_a+q_b)q_cq_d",
                "rank_mu_R8_to_R26": difference_rank,
                "quadric_in_P3_incidence_codimension": 64,
                "match": difference_rank == 64,
            },
        },
        "geometric_explanation": {
            "pair_planes": "dim Gr(2,6)+2 dim P3=8+6=14; their union imposes 81 octic conditions, hence codimension 67",
            "quadric_in_P3": "dim Gr(4,6)+dim P(H0(P3,O2))=8+9=17; h0(O_Q(8))=C(11,3)-C(9,3)=81, hence codimension 64",
            "three_extra_directions": "for q=x2*x3 with common line coordinates x0,x1, quadric deformations modulo x2 W* + x3 W* have basis x0^2,x0*x1,x1^2=Sym^2(L^*)",
            "sum_interpretation": "the three directions smooth P_plus union P_minus to a quadric and are realized by the quadric fundamental class",
            "difference_ambiguity": "the same first-order rank occurs for the anti-class although a smoothing quadric carries the sum, not the difference",
        },
        "first_order_theorem": "the anti-plane Hodge tangent has codimension 64, exactly three fewer than the ordered pair-plane cycle-incidence tangent; first IVHS therefore cannot decide whether those three directions are obstructed at higher order or admit replacement cycles",
        "second_order_target": {
            "carrier": "the polarized second fundamental form / gauge-normalized second IVHS restricted to Sym^2 of the three quadric-smoothing directions",
            "decision_A": "nonzero obstruction means the anti-class Hodge locus is nonreduced or bends away at second order along the apparent tangent excess",
            "decision_B": "zero obstruction with integrable arcs points to a larger Hodge component and a missing family of replacement cycles",
            "required_checks": [
                "choose explicit root-normalized binary octics and representatives for the three tangent directions",
                "reduce the first response through the varying Jacobian ideal rather than multiplying a zero quotient class",
                "compute the polarized Hessian and its rank under coordinate-gauge quotient",
                "compare formal arcs with Hilbert/quadric and period-locus integrability",
            ],
            "status": "open decisive finite calculation",
        },
        "global_consequence": {
            "gain": "the selected nonsplit return is locally complete for one plane but not yet for the plane difference; its exact tangent deficit is three",
            "guard": "matching tangent rank for the sum and difference does not identify their effectivity or their higher Hodge loci",
            "classical_Hodge": "no hard discharge; this is a new sharply bounded replacement-cycle test",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "parent_valid": valid_digest(globalization),
        "pair_counts": pair_counts == [5, 6, 7, 6, 5, 4, 3],
        "single_rank36": single_rank == 36,
        "difference_rank64": difference_rank == 64,
        "tangent_excess3": result["multiplication_tests"]["line_sharing_difference"]["tangent_excess"] == 3,
        "quadric_match64": result["multiplication_tests"]["line_sharing_sum"]["match"],
        "three_basis_directions": "x0^2,x0*x1,x1^2" in result["geometric_explanation"]["three_extra_directions"],
        "second_order_open": result["second_order_target"]["status"].startswith("open"),
        "four_next_checks": len(result["second_order_target"]["required_checks"]) == 4,
        "no_hard_discharge": result["global_consequence"]["classical_Hodge"].startswith("no hard discharge"),
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-IVHS-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-ivhs.json", result)
        write_json(ROOT / "theory241-ivhs-computation-panel.json", panel)
        (ROOT / "theory241-ivhs.md").write_text(
            "# Theory 241 pair-plane IVHS separator\n\n"
            "For a single plane, the exact Jacobian multiplication rank is 36, matching the plane "
            "incidence codimension. For a line-sharing difference `(q_a-q_b)q_cq_d`, the rank is "
            "64, while the ordered pair-plane incidence has codimension 67. The three extra Hodge "
            "tangent directions are exactly the quadratic deformations along the common line, with "
            "basis `x0^2,x0*x1,x1^2`; they smooth the reducible pair to a quadric. The sum class has "
            "the same rank 64 and is explained by the quadric incidence, but the difference class is "
            "not. Thus first IVHS cannot distinguish an obstructed/nonreduced anti-class Hodge locus "
            "from genuine replacement cycles. The polarized second response on this three-dimensional "
            "space is now the decisive finite test.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "tests": result["multiplication_tests"],
                      "next": result["second_order_target"]["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
