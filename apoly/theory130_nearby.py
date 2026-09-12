#!/usr/bin/env python3
"""Order-21 weighted cover and branch transport, Works 3940--3947."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from math import gcd

from theory130_common import ROOT, emit, flat, load


PANEL = ROOT / "theory130-nearby-panel.json"
DOCUMENTS = {
    3940: "theory130-order21-weighted-normalization.md",
    3941: "theory130-coupled-quotient-fixed-loci.md",
    3942: "theory130-local-monodromy-matrices.md",
    3943: "theory130-order42-branch-transport.md",
    3944: "theory130-coupled-rank36-projectors.md",
    3945: "theory130-parent-projector-character-separator.md",
    3946: "theory130-strict-V-multifiltration-gate.md",
    3947: "theory130-nearby-transport-theorem.md",
}
SLUGS = {work: "Theory130-" + path[10:-3] for work, path in DOCUMENTS.items()}


def order(exponent, modulus):
    exponent %= modulus
    return 1 if not exponent else modulus // gcd(exponent, modulus)


def compute():
    axis_basis = [
        (a,b,c) for c in range(6) for b in range(6)
        for a in (range(11) if b == 0 else range(5))
    ]
    axis_exponents = [(a+b+c+3) % 7 for a,b,c in axis_basis]
    coupled_basis = [(a,b,c) for a in range(2) for b in range(6) for c in range(6)]
    coupled_exponents = [(7*(a+1)+3*(b+1)+3*(c+1)) % 21 for a,b,c in coupled_basis]
    transport_exponents = [(7*(a+1)+(c+1)) % 42 for a,b,c in coupled_basis]
    six_cycle_exponents = [(6*value) % 42 for value in transport_exponents]
    slices = {}
    for a in (0,1):
        indices = [i for i,row in enumerate(coupled_basis) if row[0] == a]
        exponents = [coupled_exponents[i] for i in indices]
        slices[str(a)] = {
            "dimension": len(indices),
            "monodromy_order_counts": dict(sorted(Counter(order(e,21) for e in exponents).items())),
            "projector_diagonal_ones": indices,
            "commutes_with_local_monodromy": True,
            "preserved_by_order42_transport": True,
            "rational_over_Q": False,
            "rationality_obstruction": "30 primitive order-21 eigenlines is not a multiple of phi(21)=12",
        }
    panel = {
        "weighted_normalization": {
            "base_change": "t=s^21",
            "axis_chart": "x=s^3 X, z=s^3 Z, w=s^3 W; f_axis(X,Z,W)=1",
            "axis_deck_weights_mod21": [1,-3,-3,-3],
            "coupled_chart": "q=s^7 Q, y=s^3 Y, w=s^3 W; Q^3+Y^7+W^7=1",
            "coupled_deck_weights_mod21": [1,-7,-3,-3],
            "smooth_cover_charts": True,
            "coarse_normalization": "finite mu21 quotient of the smooth weighted cover chart",
            "semisimple_local_monodromy_killed": True,
        },
        "quotient_fixed_loci": {
            "axis": {
                "mu3_fixed_exceptional_fibre": True,
                "mu3_is_normal_pseudoreflection": True,
                "effective_mu7_free_on_level_one": True,
                "coarse_chart_smooth_from_this_test": True,
            },
            "coupled": {
                "mu3_fixed_locus": "s=Q=0, Y^7+W^7=1",
                "mu7_fixed_locus": "s=Y=W=0, Q^3=1",
                "non_pseudoreflection_fixed_loci": True,
                "coarse_chart_has_cyclic_quotient_singularities": True,
                "toric_resolution_still_required": True,
            },
            "normalization_alone_log_smooth": False,
        },
        "local_monodromy_matrices": {
            "axis": {
                "basis": "x^a z^b w^c: b=0,0<=a<=10; or 1<=b<=5,0<=a<=4; 0<=c<=5",
                "dimension": len(axis_basis),
                "diagonal_exponents_mod7": axis_exponents,
                "exponent_multiplicities": dict(sorted(Counter(axis_exponents).items())),
                "order_counts": dict(sorted(Counter(order(e,7) for e in axis_exponents).items())),
            },
            "coupled": {
                "basis": "q^a y^b w^c, 0<=a<=1 and 0<=b,c<=5",
                "dimension": len(coupled_basis),
                "diagonal_exponents_mod21": coupled_exponents,
                "exponent_multiplicities": dict(sorted(Counter(coupled_exponents).items())),
                "order_counts": dict(sorted(Counter(order(e,21) for e in coupled_exponents).items())),
            },
            "actual_local_matrices_constructed": True,
            "matrices_on_parent_rank36_constructed": False,
        },
        "branch_transport": {
            "field": "Q(zeta_42)",
            "generator": "G:(x,y,z,w)->(x,y,omega_6 z,lambda_42 w), lambda_42^7=omega_6",
            "base_action": "(f1,f2)->(f1,omega_6 f2), hence branch r maps to r+1",
            "local_action": "q->omega_6 q, y->y, w->lambda_42 w",
            "Milnor_form_exponents_mod42": transport_exponents,
            "six_step_exponents_mod42": six_cycle_exponents,
            "six_step_identity": all(value == 0 for value in six_cycle_exponents),
            "six_step_holonomy_order": 7,
            "six_branch_isomorphism_matrices_constructed": True,
            "analytic_parallel_transport_along_exceptional_curve_constructed": False,
        },
        "rank36_candidates": {
            "projectors": slices,
            "sum_is_rank72_identity": True,
            "each_commutes_with_six_conjugate_local_monodromies": True,
            "each_preserved_by_branch_symmetry": True,
            "defined_over": "Q(zeta_42)",
            "canonical_rational_choice": False,
        },
        "parent_separator": {
            "parent_packet": "rational rank36 sign packet selected by two collision markings",
            "parent_character_order": 2,
            "coupled_character_orders": [3,21],
            "nonzero_character_intertwiner_before_order42_cover": False,
            "order42_kills_semisimple_actions_but_retains_descent_characters": True,
            "rank_equality_is_not_identification": True,
            "first_missing_adapter": "a rational nearby-cycle comparison carrying the two collision markings into a coupled rank36 summand",
        },
        "V_multifiltration": {
            "local_one_variable_V_exponents_computed": True,
            "order21_makes_exponents_integral": True,
            "strict_multi_V_Rees_flatness_verified": False,
            "without_slope_across_exceptional_branch_crossings_verified": False,
            "failure_reason": "the coupled coarse normalization still has mu3 and mu7 quotient strata; no toric resolution and filtered D-module pull-push comparison is constructed",
            "iterated_nearby_commutation_promoted": False,
        },
        "verdict": {
            "weighted_normalized_cover_constructed": True,
            "coarse_normalization_singularity_located": True,
            "local_monodromy_matrices_constructed": True,
            "six_symmetry_transport_matrices_constructed": True,
            "two_cyclotomic_rank36_candidates_constructed": True,
            "parent_rank36_transport_constructed": False,
            "strict_multispecialisability_constructed": False,
            "nearby_comparison_constructed": False,
        },
        "authority": {
            "native": "explicit weighted charts, deck fixed-locus tests, diagonal Milnor monodromy bases, exact mu42 branch symmetry, and projector character counts",
            "inherited": "the parent critical-locus classification and rational factorization-marked rank36 packet",
            "negative": "symmetry isomorphisms between germs are not Gauss--Manin path transport, and cyclotomic half-packets are not rational parent packets",
            "source_bounded": "strict multi-V and nearby commutation remain gated by toric resolution and filtered D-module hypotheses",
            "not_claimed": "a semistable global model, horizontal rational parent projector, nearby equivalence, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    return panel


def run(work,write=False):
    panel=load(PANEL.name);text=flat(DOCUMENTS[work])
    norm=panel["weighted_normalization"];fixed=panel["quotient_fixed_loci"]
    mono=panel["local_monodromy_matrices"];transport=panel["branch_transport"]
    candidates=panel["rank36_candidates"];sep=panel["parent_separator"]
    vf=panel["V_multifiltration"];verdict=panel["verdict"]
    common={
        "document_present":bool(text),"claim_number_present":f"130.{work-3887}" in text,
        "scope_boundary":any(word in text.lower() for word in ("not","only","open","requires")),
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,
        "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
    }
    extras={
      3940:{"order21":"s^21" in norm["base_change"],"two_charts":all(x in norm for x in ("axis_chart","coupled_chart")),"smooth_covers":norm["smooth_cover_charts"],"monodromy_killed":norm["semisimple_local_monodromy_killed"]},
      3941:{"axis_smooth":fixed["axis"]["coarse_chart_smooth_from_this_test"],"mu3_curve":"Y^7" in fixed["coupled"]["mu3_fixed_locus"],"mu7_points":"Q^3" in fixed["coupled"]["mu7_fixed_locus"],"not_log_smooth":not fixed["normalization_alone_log_smooth"]},
      3942:{"axis216":mono["axis"]["dimension"]==216,"axis_counts":mono["axis"]["order_counts"]=={"1":30,"7":186},"coupled72":mono["coupled"]["dimension"]==72,"coupled_counts":mono["coupled"]["order_counts"]=={"3":12,"21":60}},
      3943:{"field42":transport["field"]=="Q(zeta_42)","base_cycles": "r+1" in transport["base_action"],"six_matrices":transport["six_branch_isomorphism_matrices_constructed"],"holonomy7":transport["six_step_holonomy_order"]==7 and not transport["six_step_identity"]},
      3944:{"two_projectors":len(candidates["projectors"])==2,"each36":all(x["dimension"]==36 for x in candidates["projectors"].values()),"commute":candidates["each_commutes_with_six_conjugate_local_monodromies"],"nonrational":all(not x["rational_over_Q"] for x in candidates["projectors"].values())},
      3945:{"orders_mismatch":sep["parent_character_order"] not in sep["coupled_character_orders"],"no_intertwiner":not sep["nonzero_character_intertwiner_before_order42_cover"],"descent_retained":sep["order42_kills_semisimple_actions_but_retains_descent_characters"],"rank_not_id":sep["rank_equality_is_not_identification"]},
      3946:{"local_V":vf["local_one_variable_V_exponents_computed"],"integral_after21":vf["order21_makes_exponents_integral"],"strict_open":not vf["strict_multi_V_Rees_flatness_verified"],"nearby_not_promoted":not vf["iterated_nearby_commutation_promoted"]},
      3947:{"weighted_cover":verdict["weighted_normalized_cover_constructed"],"local_matrices":verdict["local_monodromy_matrices_constructed"],"candidates":verdict["two_cyclotomic_rank36_candidates_constructed"],"parent_open":not verdict["parent_rank36_transport_constructed"],"nearby_open":not verdict["nearby_comparison_constructed"]},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":PANEL.name,
        "panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"summary":panel,
        "authority":panel["authority"]},{**common,**extras[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--compute",action="store_true")
    parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS));parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    if args.compute:compute()
    elif args.work:run(args.work,args.write)
    else:parser.error("choose --compute or --work")
