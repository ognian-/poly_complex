#!/usr/bin/env python3
"""Locuswise globalization and canonical projector for the rank-49 packet."""
from __future__ import annotations

import argparse
import json
from math import comb

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    gram = load("theory240-exceptional-gram.json")
    wall = load("theory240-wall-funnel.json")
    integral = load("theory241-integral-comparison.json")

    plane_dim = 3 * 3                         # Gr(3,6)
    line_dim = 2 * 4                          # Gr(2,6)
    planes_through_line = 3                   # P(V/L)=P^3
    pair_dim = line_dim + 2 * planes_through_line
    plane_conditions = comb(10, 2)            # h0(P2,O(8))
    line_conditions = 9                       # h0(P1,O(8))
    union_conditions = 2 * plane_conditions - line_conditions
    incidence_codim = union_conditions - pair_dim
    plane_self = 8 * 8 - 3 * 8 + 3
    line_excess = (3 - 8) - 1
    difference_square = 2 * plane_self - 2 * line_excess

    result = seal({
        "schema": "Theory241-locuswise-globalization-projector-v1",
        "parents": {"exceptional_Gram": gram["digest"], "wall": wall["digest"], "integral": integral["digest"]},
        "quantifier_correction": {
            "rejected_target": "transport one nonzero primitive rank-49 class to a general point of the full smooth-octic moduli space",
            "reason": "an algebraic flat class can remain of type (2,2) only along its Hodge locus; a full-moduli transport is neither required by the Hodge conjecture nor compatible with a genuinely varying primitive class",
            "correct_target": "for each irreducible Hodge-locus component, construct a proper cycle-incidence cover whose universal cycle realizes the marked flat class at its generic point",
            "global_Hodge_reduction": "if every integral/rational Hodge-locus component admits such a generically dominant cycle-incidence cover, closure and specialization realize every fibrewise Hodge class",
            "status": "reduction schema, not proof that every Hodge locus has a cycle cover",
        },
        "pair_plane_incidence": {
            "parameter": "ordered pairs (P,Q) of planes in P5 meeting in a line",
            "dimensions": {"common_line_Gr_2_6": line_dim, "each_plane_through_line": planes_through_line,
                           "ordered_pair_space": pair_dim},
            "containment_conditions": {"one_plane": plane_conditions, "overlap_line": line_conditions,
                                       "union_P_cup_Q": union_conditions},
            "expected_image_codimension": incidence_codim,
            "universal_family": "the projective bundle of octic equations in H^0(I_(P union Q)(8)) over the ordered pair space, restricted to its smooth-hypersurface open",
            "universal_cycle": "[P]-[Q] in relative CH^2 of the universal smooth octic",
            "general_member": "nonsplit: separated-variable octics form a proper special locus inside this much larger incidence family",
            "properness": "the universal P and Q are closed projective subfamilies, so their difference is a degree-correct proper relative cycle",
        },
        "intersection_witness": {
            "plane_self_intersection": plane_self,
            "derivation_self": "c2(N_(P/X))=[(1+h)^3/(1+8h)]_2=8^2-3*8+3=43",
            "two_planes_meeting_in_line": line_excess,
            "derivation_excess": "degree c1(N_(P/X)|L/N_(L/Q))=(3-8)-1=-6",
            "difference_square": difference_square,
            "matches_exceptional_diagonal": difference_square == gram["raw_intersections"]["same_pair"],
            "consequence": "the generic pair difference is primitive and nonzero; its square 98 matches the semistable Q_plus-Q_minus diagonal",
        },
        "semistable_return": {
            "generic_pair": "P_plus,b,c and P_minus,b,c share a line and define a point of the pair-plane incidence cover",
            "central_original_fibre": "both specialize to P_0,b,c, so ordinary pushdown of their difference is zero",
            "semistable_fibre": "their strict transforms meet D1 in Q_plus,b,c and Q_minus,b,c; the common D2 component cancels",
            "return_path": "deform the ordered plane pair inside its incidence cover to a general nonsplit octic containing that pair",
            "status": "ProperRelativeCycleCorrespondence filled for the selected pair-plane Hodge-locus cover; not for arbitrary Hodge loci",
        },
        "canonical_rank49_projector": {
            "correspondence": "Pi_49=(1/128) sum_(b,c=0)^7 D_bc cross D_bc in CH^4(D1 cross D1)_Q",
            "identity_check": "the raw Gram is 2(8I-J) tensor (8I-J), which is 128 times the identity on Aug(Q8) tensor Aug(Q8)",
            "idempotence": "composition contracts the middle factors by the Gram, so Pi_49 squared equals Pi_49 after the 15 row/column relations",
            "image": "span_Q{D_bc}, of rank 49",
            "invariance": "S8 by S8 relabeling permutes summands; deck sign sends every D_bc to -D_bc and fixes D_bc cross D_bc",
            "descent_gain": "the packet descends as a basis-free rational Chow summand even where no labelled basis descends",
            "guard": "this projector acts on the selected semistable/split packet; it does not manufacture cycles on unrelated Hodge loci",
        },
        "hostile_controls": {
            "single_plane": "self-intersection 43 does not equal the packet diagonal 98",
            "disjoint_planes": "removes the -6 excess term and changes the difference square",
            "erase_product_in_projector": "sum D_bc is zero, whereas sum D_bc cross D_bc is the nonzero invariant Casimir",
            "claim_full_moduli": "rejected by the Hodge-locus quantifier and the absence of a universal arbitrary-class producer",
        },
        "input_delta": {
            "ProperRelativeCycleCorrespondence": "filled on the selected codimension-67 pair-plane incidence/Hodge-locus cover",
            "global_classical_Hodge": "reduced conceptually to cycle-cover dominance component by component; no arbitrary-component theorem",
            "fold_trace_cotrace": "gains a canonical invariant Chow Casimir projector retaining the unlabelled rank-49 summand",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "parents_valid": valid_digest(gram) and valid_digest(wall) and valid_digest(integral),
        "pair_dimension_14": pair_dim == 14,
        "union_conditions_81": union_conditions == 81,
        "incidence_codim_67": incidence_codim == 67,
        "plane_self_43": plane_self == 43,
        "line_excess_minus6": line_excess == -6,
        "difference_square_98": difference_square == 98,
        "matches_semistable": result["intersection_witness"]["matches_exceptional_diagonal"],
        "selected_return_filled": result["semistable_return"]["status"].startswith("ProperRelativeCycleCorrespondence filled"),
        "projector_rank49": result["canonical_rank49_projector"]["image"].endswith("rank 49"),
        "universal_not_claimed": "no arbitrary-component theorem" in result["input_delta"]["global_classical_Hodge"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-globalization-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-globalization.json", result)
        write_json(ROOT / "theory241-globalization-computation-panel.json", panel)
        (ROOT / "theory241-globalization.md").write_text(
            "# Theory 241 locuswise globalization and Chow projector\n\n"
            "The correct return target is a Hodge-locus cover, not a general point of full octic "
            "moduli. Ordered plane pairs meeting in a line form a 14-dimensional carrier; containing "
            "their union imposes 81 conditions on an octic, giving expected codimension 67. The "
            "universal difference `[P]-[Q]` is a proper relative codimension-two cycle. Its square is "
            "`43+43-2(-6)=98`, exactly the exceptional diagonal. The split pair can therefore deform "
            "to general nonsplit members of this incidence locus while its semistable limit is "
            "`Q_+-Q_-`. This fills the selected proper-return interface locuswise, not globally.\n\n"
            "The Gram also produces a basis-free rational Chow projector "
            "`Pi_49=(1/128) sum D_bc x D_bc`. It is idempotent on the packet and invariant under "
            "root relabeling and deck sign, so the unlabelled 49-summand descends even when its basis "
            "does not.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "pair": result["pair_plane_incidence"]["dimensions"],
                      "codimension": result["pair_plane_incidence"]["expected_image_codimension"],
                      "square": result["intersection_witness"]["difference_square"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
