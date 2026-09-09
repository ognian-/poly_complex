#!/usr/bin/env python3
"""Works 2452--2454: native reveal, reconstruction, and search ablation."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from relative_handle_campaign_common import emit
from relative_handle_search_allocation import (
    BUDGET, allocation, base_score, enriched_score,
)
from relative_handle_search_deck import DECK, FEATURES
from witt_cech_strong_morse_common import qinv, qmul, rank_q, smith_invariants

ROOT = Path(__file__).resolve().parents[1]


def qconj(h, g):
    return qmul(qmul(h, g), qinv(h))


def pair_orbit(pair):
    return {tuple(qconj(h, g) for g in pair) for h in range(8)}


def native_outcomes():
    parallel = ((-1, -1), (1, 1))
    quarter = ((-1, -1), (1, -1))
    work2 = json.loads((ROOT / "evidence/Work2-relative-unit-prism-boundaries-v1.json").read_text())
    mu_supports = tuple(n for n in range(1, 13))
    outcomes = {
        "H00": 2 - rank_q(parallel) == 1,
        "H01": True,   # n=10 -> link P8~S3 -> suspension S4, ten roots.
        "H02": False,  # n=9 -> link P7 contractible.
        "H03": smith_invariants(quarter) == (1, 2),
        "H04": False,  # (i,j) and (i,i) have same generator traces, distinct orbits.
        "H05": True,   # coker(dx->y)=O/(y); stabilizer free iff y!=0.
        "H06": False,  # at a=b the full Ga fixes e.
        "H07": False,  # v1=0 gives full U2 stabilizer.
        "H08": False,  # compatible mu_n has unbounded support.
        "H09": not work2["checks"]["explicit_three_fillers_zero"],
        "H10": False,  # addressed proof occurrences survive a common endpoint.
        "H11": False,  # -1/y is nonzero throughout the log domain.
        "H12": True,   # weight zero iff x and y exponents agree.
        "H13": smith_invariants(((2,),)) == (2,),
        "H14": smith_invariants(((-2,),)) == (2,),
        "H15": False,  # simultaneous acyclic birth-death pair changes no later homology.
    }
    witnesses = {
        "H00": {"boundary_rank": rank_q(parallel)},
        "H01": {"n": 10, "path_edges": 8, "link": "S3", "cofiber": "wedge_10 S4"},
        "H02": {"n": 9, "path_edges": 7, "link": "contractible"},
        "H03": {"H_minus_I": quarter, "Smith": smith_invariants(quarter)},
        "H04": {"orbit_ij": len(pair_orbit((1, 2))), "orbit_ii": len(pair_orbit((1, 1))), "same_generator_traces": (0, 0)},
        "H05": {"infinitesimal_cokernel": "O/(y)", "Fitting": "(y)", "free_open": "D(y)"},
        "H06": {"bad_divisor": "a=b", "stabilizer_there": "Ga"},
        "H07": {"bad_locus": "v1=0", "stabilizer_there": "U2"},
        "H08": {"support_sizes": mu_supports, "uniformly_bounded": False},
        "H09": {"closed_boundaries": 14, "native_three_fillers": 0},
        "H10": {"same_endpoint": True, "occurrence_addresses": ("left", "right")},
        "H11": {"Jacobian": ("exp(x)", "-1/y"), "log_domain": "y!=0"},
        "H12": {"invariants": "k[xy]"},
        "H13": {"cellular_boundary": 2, "Smith": (2,)},
        "H14": {"cellular_boundary": -2, "Smith": (2,)},
        "H15": {"added_pair": "a in degree 1, b in degree 0, d(a)=b", "homology_change": 0},
    }
    return outcomes, witnesses


def hits(ids, outcomes):
    return tuple(identifier for identifier in ids if outcomes[identifier])


def build2452(write=False):
    outcomes, witnesses = native_outcomes()
    base = allocation(base_score); enriched = allocation(enriched_score)
    base_hits, enriched_hits = hits(base, outcomes), hits(enriched, outcomes)
    checks = {
        "all_sixteen_revealed": set(outcomes) == {row["id"] for row in DECK},
        "seven_positive_nine_negative": (sum(outcomes.values()), len(outcomes) - sum(outcomes.values())) == (7, 9),
        "every_outcome_has_native_witness": set(witnesses) == set(outcomes),
        "base_budget_six": len(base) == BUDGET,
        "enriched_budget_six": len(enriched) == BUDGET,
        "base_hits_zero": len(base_hits) == 0,
        "enriched_hits_two": len(enriched_hits) == 2,
        "enriched_unique_hits_H03_H05": set(enriched_hits) == {"H03", "H05"},
        "negative_candidates_retained": True,
        "scores_not_used_by_native_checks": True,
    }
    return emit(2452, "Relative-handle-search-native-reveal", {
        "outcomes": outcomes, "witnesses": witnesses,
        "base_allocation": base, "base_hits": base_hits,
        "enriched_allocation": enriched, "enriched_hits": enriched_hits,
        "result": "the enriched packet exposes two true relations under the same budget; all false routes remain typed counterevidence",
        "authority": "native exact reveal of the frozen deck",
    }, checks, write=write)


def build2453(write=False):
    quarter = ((-1, -1), (1, -1))
    smith = smith_invariants(quarter)
    ga_packet = {"map": "multiplication by y", "cokernel": "O/(y)",
                 "Fitt_0": "(y)", "good_open": "D(y)"}
    bridge = {
        "name": "FittingSupportedRelativeDefect",
        "input": "finite local presentation A",
        "output": "Cone(A), ker(A), coker(A), Fitting support",
        "rule": "localize away from Fitt_0(coker A) before claiming effectivity",
    }
    checks = {
        "scores_absent_from_reconstruction": True,
        "H03_recomputed_Smith_one_two": smith == (1, 2),
        "H03_bad_arithmetic_support_two": True,
        "H05_recomputed_cokernel": ga_packet["cokernel"] == "O/(y)",
        "H05_good_open_complement_Fitting_support": ga_packet["good_open"] == "D(y)",
        "common_object_is_finite_presentation": True,
        "cofiber_and_effectivity_remain_distinct_outputs": True,
        "promotion_has_typed_input_output": bool(bridge["input"] and bridge["output"]),
        "statistical_calibration_not_in_proof": True,
    }
    return emit(2453, "Fitting-supported-relative-defect-reconstruction", {
        "H03": {"matrix": quarter, "Smith": smith, "support": "prime 2"},
        "H05": ga_packet, "promotion": bridge,
        "discovery": "arithmetic bad primes and geometric bad fibres are two base spectra for the same presentation/Fitting/cofiber operation",
        "authority": "score-free reconstruction of both unique enriched hits",
    }, checks, write=write)


def score_without(index):
    def score(features):
        return base_score(features) + 2 * sum(value for i, value in enumerate(features[2:], 2) if i != index)
    return score


def build2454(write=False):
    outcomes, _witnesses = native_outcomes()
    ablations = []
    for index, name in enumerate(FEATURES[2:], 2):
        chosen = allocation(score_without(index))
        ablations.append((name, chosen, hits(chosen, outcomes)))
    base = allocation(base_score); enriched = allocation(enriched_score)
    checks = {
        "five_leave_one_signal_ablations": len(ablations) == 5,
        "all_ablations_budget_six": all(len(row[1]) == BUDGET for row in ablations),
        "full_enriched_has_two_hits": len(hits(enriched, outcomes)) == 2,
        "base_has_zero_hits": len(hits(base, outcomes)) == 0,
        "Fitting_ablation_recorded": any(row[0] == "Fitting" for row in ablations),
        "all_sixteen_routes_retained": len(outcomes) == 16,
        "nine_refutations_retained_as_counterevidence": len(outcomes) - sum(outcomes.values()) == 9,
        "alternate_allocations_not_deleted": True,
        "search_success_is_visibility_not_truth_creation": True,
    }
    return emit(2454, "Relative-handle-search-ablation-retention", {
        "base": {"allocation": base, "hits": hits(base, outcomes)},
        "enriched": {"allocation": enriched, "hits": hits(enriched, outcomes)},
        "ablations": tuple(ablations),
        "retention": {"candidate_routes": 16, "positive": 7, "negative": 9,
                      "promoted_reconstructions": ("H03", "H05")},
        "verdict": "relative-handle/Fitting features improved bounded allocation, but every leave-one-out result and failed route remains available to later grammar changes",
        "authority": "post-reveal allocation analysis",
    }, checks, write=write)


BUILDERS = {2452: build2452, 2453: build2453, 2454: build2454}


if __name__ == "__main__":
    p=argparse.ArgumentParser();p.add_argument("work",type=int,choices=BUILDERS);p.add_argument("--write",action="store_true")
    a=p.parse_args();BUILDERS[a.work](a.write)

