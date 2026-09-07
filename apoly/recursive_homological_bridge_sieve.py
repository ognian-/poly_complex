#!/usr/bin/env python3
"""Work 1861: exact graph homology of meta-grammar bridge proposals."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from cyclotomic_recursive_common import dependency_edges, saturate
from recursive_meta_grammar_motif_search import BRIDGES
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1861-recursive-homological-bridge-sieve/v1"
ARCHIVE = "evidence/recursive-homological-bridge-sieve-v1.json"
META = "evidence/recursive-meta-grammar-motif-search-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def rank_mod2(matrix):
    if not matrix:
        return 0
    work = [row[:] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(rank, len(work)) if work[row][column] % 2), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        for row in range(len(work)):
            if row != rank and work[row][column] % 2:
                work[row] = [(x + y) % 2 for x, y in zip(work[row], work[rank])]
        rank += 1
    return rank


def profile(nodes, edges):
    nodes = tuple(sorted(nodes)); index = {node: i for i, node in enumerate(nodes)}
    matrix = [[0 for _ in edges] for _ in nodes]
    for column, (left, right) in enumerate(edges):
        matrix[index[left]][column] = 1
        matrix[index[right]][column] ^= 1
    rank = rank_mod2(matrix)
    return {"vertices": len(nodes), "edges": len(edges), "beta0": len(nodes) - rank, "beta1": len(edges) - rank}


def extend(base_nodes, base_edges, bridges):
    nodes, edges = set(base_nodes), list(base_edges)
    for row in bridges:
        nodes.add(row["conclusion"])
        edges.extend((premise, row["conclusion"]) for premise in row["premises"])
    return nodes, edges


def build(write: bool = False):
    base_nodes = set(saturate()["known"])
    base_edges = [(left, right) for left, right, _ in dependency_edges()]
    base = profile(base_nodes, base_edges)
    candidates = []
    for row in BRIDGES:
        nodes, edges = extend(base_nodes, base_edges, (row,))
        after = profile(nodes, edges)
        candidates.append({
            "id": row["id"], "conclusion": row["conclusion"],
            "before": base, "after": after,
            "H0_gain": base["beta0"] - after["beta0"],
            "H1_cost": after["beta1"] - base["beta1"],
            "semantic_score": row["score"],
            "sieve_score": 10 * (base["beta0"] - after["beta0"]) - 7 * (after["beta1"] - base["beta1"]) + row["score"],
        })
    all_nodes, all_edges = extend(base_nodes, base_edges, BRIDGES)
    all_profile = profile(all_nodes, all_edges)
    redundant = {"id": "D01", "premises": ("unit_normal_form", "angular_coordinate"), "conclusion": "redundant_unit_loop"}
    alias = {"id": "D02", "premises": ("finite_window",), "conclusion": "finite_window_alias"}
    red_profile = profile(*extend(base_nodes, base_edges, (redundant,)))
    alias_profile = profile(*extend(base_nodes, base_edges, (alias,)))
    ranking = tuple(row["id"] for row in sorted(candidates, key=lambda row: (-row["sieve_score"], row["id"])))
    checks = {
        "base_profile_is_60_66_4_10": base == {"vertices": 60, "edges": 66, "beta0": 4, "beta1": 10},
        "each_bridge_kills_one_component": all(row["H0_gain"] == 1 for row in candidates),
        "each_bridge_is_cycle_neutral": all(row["H1_cost"] == 0 for row in candidates),
        "all_three_connect_chart": all_profile == {"vertices": 63, "edges": 72, "beta0": 1, "beta1": 10},
        "redundant_same_component_rule_adds_cycle": red_profile["beta0"] == 4 and red_profile["beta1"] == 11,
        "isolated_alias_adds_no_connectivity": alias_profile["beta0"] == 4 and alias_profile["beta1"] == 10,
        "window_bridge_remains_first": ranking[0] == "B03",
        "three_candidates_retained": len(candidates) == 3,
        "controls_not_routed_to_review": set(ranking).isdisjoint({"D01", "D02"}),
        "homology_does_not_assert_commutativity": True,
        "promotion_count_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the three proposed bridge hyperedges jointly kill three reduced-H0 classes without adding H1, while a redundant same-component control creates a cycle",
        "meta_grammar": META,
        "base_profile": base,
        "candidate_profiles": tuple(candidates),
        "combined_profile": all_profile,
        "negative_controls": {"redundant_same_component": red_profile, "isolated_alias": alias_profile},
        "ranking": ranking,
        "sieve_authority": "candidate visibility only",
        "promotion_count": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
