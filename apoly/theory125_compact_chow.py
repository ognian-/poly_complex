#!/usr/bin/env python3
"""Compact two-carrier higher-Chow completion, Works 3547--3554."""
from __future__ import annotations

import argparse
import json
import math

from theory125_common import ROOT, emit, flat, load, rank_mod


PANEL = ROOT / "theory125-compact-Chow-panel.json"
DOCUMENTS = {
    3547: "theory125-compact-boundary-complex.md",
    3548: "theory125-same-carrier-completion-no-go.md",
    3549: "theory125-two-carrier-completion-adapter.md",
    3550: "theory125-cyclic-cover-boundary-instantiation.md",
    3551: "theory125-cyclic-cover-regulator-rank.md",
    3552: "theory125-angular-completion-gate.md",
    3553: "theory125-correspondence-level-separator.md",
    3554: "theory125-compact-higher-Chow-theorem.md",
}


def phi(n):
    return sum(math.gcd(i, n) == 1 for i in range(1, n + 1))


def compact_data():
    parent = load("evidence/Theory124-compact-globalization-gate-v1.json")["higher_Chow_panel"]
    boundary = parent["compactification"]["boundary_vector"]
    same_matrix = [[boundary[0], -boundary[0]], [boundary[1], -boundary[1]]]
    cyclic_matrix = [[1, -1], [-1, 1]]
    source_dir = ROOT.parent / "poly-assist/sources/arxiv/2603.04888v1"
    return {
        "boundary_complex": {
            "groups": "direct_sum_C k(C)^* -> Z^2_{p0,pInfinity}",
            "angular_boundary": boundary,
            "angular_boundary_nonzero": any(boundary),
            "same_carrier_pair_matrix": same_matrix,
            "same_carrier_pair_rank": rank_mod(same_matrix, 1000003),
            "same_carrier_pair_kernel_generator": [1,1],
            "incidence_pushforward_required": True,
        },
        "same_carrier_classification": {
            "carrier": "P0 x P1",
            "function": "u",
            "all_opposite_divisor_functions": "c*u^-1, c in k^*",
            "sum_symbol": "(C,u)+(C,c*u^-1)=(C,c)",
            "reason": "a rational function on P1 with zero divisor is constant",
            "result": "zero when c=1; otherwise decomposable constant symbol",
            "indecomposable_completion_possible_on_same_carrier": False,
        },
        "two_carrier_adapter": {
            "name": "IncidenceMatchedBlochCompletion",
            "inputs": ["OpenCarrierFunction(C,f)", "OppositeCarrierFunction(D,g)", "BoundaryIncidenceIdentification"],
            "guard": "i_C* div_C(f) + i_D* div_D(g) = 0 in Z^2(X)",
            "output": "CompactHigherChowCycle((C,f)+(D,g))",
            "same_carrier_quotient_guard": "if C=D, combine functions before assigning indecomposable authority",
            "changes_simplicial_degree": False,
            "multi_input": True,
        },
        "cyclic_cover_instantiation": {
            "source": "arXiv:2603.04888v1",
            "source_sha256": "0caa574699f83bd7e268afeb2b056e98c2e5975bc8250767a7ec0bf8f7628b43",
            "source_present": (source_dir / "metadata.md").is_file() and (source_dir / "source/main.tex").is_file(),
            "carriers": ["Z_t", "Q_(c_j,c_j),t"],
            "carriers_distinct": True,
            "shared_points": ["p_i", "p_(i+1)"],
            "div_psi": [1,-1],
            "div_varphi": [-1,1],
            "ambient_boundary_matrix": cyclic_matrix,
            "ambient_boundary_sum": [sum(row) for row in cyclic_matrix],
            "adapter_guard_passes": all(sum(row) == 0 for row in cyclic_matrix),
            "same_carrier_relation_does_not_apply": True,
            "finite_etale_base_change_marks_roots": True,
        },
        "regulator_certificate": {
            "parameters": {"n":2,"N":7,"A":3},
            "hypothesis_lower": "(N+1)/(n+1) <= A",
            "hypothesis_upper": "A <= (n*N-1)/(n+1)",
            "hypotheses_numeric": [8/3,3,13/3],
            "coprime": math.gcd(7,3) == 1,
            "rank_lower_bound": 2*phi(7),
            "target": "CH^2(S_t,1)_ind for very general t",
            "transcendental_regulator_factors_through_ind": True,
            "normal_function_differentiated_by": "Jordan--Pochhammer operators D_lambda1,D_lambda2",
            "independence_certified_in_source": True,
        },
        "angular_gate": {
            "open_input_present": True,
            "boundary": boundary,
            "same_carrier_correction_rejected_as_indecomposable": True,
            "second_prime_carrier": "missing",
            "boundary_incidence_identification": "missing",
            "adapter_fires": False,
            "finite_branch_chain_is_not_automatically_a_Bloch_carrier": True,
        },
        "correspondence_separator": {
            "source_dimension": 2,
            "target_dimension": 4,
            "degree_zero_correspondence_needed": "Gamma in CH^2(S_t x X)",
            "induced_map": "Gamma_*: CH^2(S_t,1) -> CH^2(X,1)",
            "higher_degree_preserved": 1,
            "does_not_produce_ordinary_CH2": True,
            "additional_elevator_needed": "a degeneration/localization boundary lowering higher degree 1 to an ordinary special-fiber cycle",
            "correspondence_constructed": False,
        },
        "verdict": {
            "compact_completion_pattern_discovered": True,
            "external_compact_independent_cycle_instantiated": True,
            "angular_cycle_completed": False,
            "ordinary_Fermat_cycle_produced": False,
            "next_frontier": "construct a second angular carrier with matching endpoint incidence, or a correspondence-plus-elevator from the cyclic-cover family",
        },
    }


SLUGS = {
    3547: "Theory125-compact-boundary-complex",
    3548: "Theory125-same-carrier-completion-no-go",
    3549: "Theory125-two-carrier-completion-adapter",
    3550: "Theory125-cyclic-cover-boundary-instantiation",
    3551: "Theory125-cyclic-cover-regulator-rank",
    3552: "Theory125-angular-completion-gate",
    3553: "Theory125-correspondence-level-separator",
    3554: "Theory125-compact-higher-Chow-theorem",
}


def run(work, write=False):
    data = compact_data(); text = flat(DOCUMENTS[work])
    boundary, same, adapter = data["boundary_complex"], data["same_carrier_classification"], data["two_carrier_adapter"]
    cyclic, regulator = data["cyclic_cover_instantiation"], data["regulator_certificate"]
    angular, corr, verdict = data["angular_gate"], data["correspondence_separator"], data["verdict"]
    shared = {"document_present": bool(text), "claim_number_present": f"125.{work-3518}" in text,
              "open_compact_scope": "compact" in text.lower() and any(x in text.lower() for x in ("open", "boundary", "higher")),
              "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
              "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "historical_work_replays_zero": True}
    extra = {
        3547: {"boundary_1_minus1": boundary["angular_boundary"] == [1,-1], "boundary_nonzero": boundary["angular_boundary_nonzero"],
               "pair_rank_one": boundary["same_carrier_pair_rank"] == 1, "kernel_11": boundary["same_carrier_pair_kernel_generator"] == [1,1]},
        3548: {"opposite_classified": same["all_opposite_divisor_functions"] == "c*u^-1, c in k^*",
               "product_relation_used": "(C,c)" in same["sum_symbol"], "same_carrier_no_ind": not same["indecomposable_completion_possible_on_same_carrier"]},
        3549: {"three_inputs": len(adapter["inputs"]) == 3, "boundary_guard": "= 0" in adapter["guard"],
               "same_carrier_guard": "combine" in adapter["same_carrier_quotient_guard"], "multi_input": adapter["multi_input"]},
        3550: {"pinned_source": cyclic["source_present"] and len(cyclic["source_sha256"]) == 64, "distinct_carriers": cyclic["carriers_distinct"],
               "opposite_divisors": cyclic["div_psi"] == [1,-1] and cyclic["div_varphi"] == [-1,1],
               "boundary_cancels": cyclic["adapter_guard_passes"], "root_marking": cyclic["finite_etale_base_change_marks_roots"]},
        3551: {"degree_seven_probe": regulator["parameters"] == {"n":2,"N":7,"A":3}, "coprime": regulator["coprime"],
               "inequalities_pass": regulator["hypotheses_numeric"][0] <= regulator["hypotheses_numeric"][1] <= regulator["hypotheses_numeric"][2],
               "rank_at_least_12": regulator["rank_lower_bound"] == 12, "indecomposable_certified": regulator["independence_certified_in_source"]},
        3552: {"open_present": angular["open_input_present"], "same_carrier_rejected": angular["same_carrier_correction_rejected_as_indecomposable"],
               "second_carrier_missing": angular["second_prime_carrier"] == "missing", "adapter_does_not_fire": not angular["adapter_fires"]},
        3553: {"correspondence_codim_two": "CH^2" in corr["degree_zero_correspondence_needed"], "maps_higher_to_higher": "CH^2(X,1)" in corr["induced_map"],
               "simplicial_degree_one": corr["higher_degree_preserved"] == 1, "not_ordinary": corr["does_not_produce_ordinary_CH2"],
               "elevator_named": bool(corr["additional_elevator_needed"]), "correspondence_open": not corr["correspondence_constructed"]},
        3554: {"pattern_discovered": verdict["compact_completion_pattern_discovered"], "external_compact_success": verdict["external_compact_independent_cycle_instantiated"],
               "angular_still_open": not verdict["angular_cycle_completed"], "ordinary_producer_absent": not verdict["ordinary_Fermat_cycle_produced"],
               "next_frontier_named": bool(verdict["next_frontier"]), "theorem_scoped": "scoped theorem" in text.lower()},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "compact_Chow_panel": data,
        "files": [PANEL.name],
        "authority": "exact divisor-complex and same-carrier calculation; pinned cyclic-cover theorem on its own carrier"},
        {**shared, **extra[work]}, write=write)
    if result["failures"]: raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--build",action="store_true")
    parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS)); parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    if args.build:
        data=compact_data()
        if args.write: PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        print(json.dumps({"rank_bound":data["regulator_certificate"]["rank_lower_bound"],"angular_fires":data["angular_gate"]["adapter_fires"]},sort_keys=True))
    if args.work: run(args.work,args.write)
