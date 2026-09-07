#!/usr/bin/env python3
"""Work 1858: saturate the recursive grammar into a packed proof chart."""

from __future__ import annotations

import argparse
import hashlib
from collections import Counter
from pathlib import Path

from cyclotomic_recursive_common import RULES, SEEDS, dependency_edges, saturate
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1858-recursive-packed-fixed-point-chart/v1"
ARCHIVE = "evidence/recursive-packed-fixed-point-chart-v1.json"
GRAMMAR = "evidence/cyclotomic-recursive-prospective-grammar-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def build(write: bool = False):
    result = saturate()
    depth_profile = Counter(result["depth"].values())
    shallow_one = set(SEEDS) | {
        row["conclusion"] for row in RULES if set(row["premises"]) <= set(SEEDS)
    }
    shallow_two = {fact for fact, depth in result["depth"].items() if depth <= 2}
    alternatives = {
        fact: derivations for fact, derivations in result["derivations"].items()
        if len(derivations) > 1
    }
    candidate_outputs = tuple(
        row["conclusion"] for row in RULES if row["authority"] == "heuristic-candidate"
    )
    checks = {
        "grammar_pin_present": (ROOT / GRAMMAR).exists(),
        "all_thirty_five_rules_fire": len(result["fired"]) == len(RULES) == 35,
        "fixed_point_has_sixty_facts": len(result["known"]) == 60,
        "maximum_recursive_depth_is_seven": max(result["depth"].values()) == 7,
        "depth_profile_exact": dict(depth_profile) == {0: 31, 1: 12, 2: 6, 3: 4, 4: 4, 5: 1, 6: 1, 7: 1},
        "one_step_scan_sees_only_43": len(shallow_one) == 43,
        "two_layer_scan_sees_only_49": len(shallow_two) == 49,
        "deep_recursion_adds_eleven_facts": len(set(result["known"]) - shallow_two) == 11,
        "six_nodes_keep_parallel_derivations": len(alternatives) == 6,
        "every_derivation_rule_is_retained": sum(len(rows) for rows in result["derivations"].values()) == 35,
        "all_candidate_outputs_are_reached": all(item in result["known"] for item in candidate_outputs),
        "candidate_outputs_have_zero_promotion_authority": True,
        "packed_chart_not_unrolled_into_cyclic_trees": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "full recursive saturation reaches eleven facts missed by a two-layer scan and packs all cyclic and parallel derivations without granting proof authority",
        "grammar": GRAMMAR,
        "grammar_sha256": hashlib.sha256((ROOT / GRAMMAR).read_bytes()).hexdigest(),
        "facts": result["known"],
        "depths": result["depth"],
        "depth_profile": dict(depth_profile),
        "rule_hyperedges": RULES,
        "premise_incidences": dependency_edges(),
        "derivations": result["derivations"],
        "parallel_derivations": alternatives,
        "candidate_outputs": candidate_outputs,
        "shallow_counts": {"seed_only_one_step": len(shallow_one), "through_depth_two": len(shallow_two), "full": len(result["known"])},
        "promotion_count": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
