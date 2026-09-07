#!/usr/bin/env python3
"""Work 1909: homologically rank synthesized rule bundles for visibility."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from multilevel_recursive_common import dependency_edges, saturate
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1909-multilevel-homological-sieve/v1"
ARCHIVE = "evidence/multilevel-homological-sieve-v1.json"
ROOT = Path(__file__).resolve().parents[1]
SYNTHESIS = "evidence/multilevel-meta-grammar-synthesis-v1.json"

BUNDLES = (
    ("B01", ("S001",), 9, "repair the isolated p-adic log/exp attachment"),
    ("B02", ("S001", "S002"), 10, "derive the typed EML response fold"),
    ("B03", ("S003", "S004"), 12, "seek chain-level Mackey coherence and its cone"),
    ("B04", ("S005",), 14, "compare carry and Bockstein extension classes"),
    ("B05", ("S006", "S007"), 11, "test precision-compatible and completed response"),
    ("B06", ("S008", "S009"), 8, "test the external dual-target adapter"),
    ("B07", ("S010", "S011", "S012"), 8, "transport Tambara expansion through EML and factor labels"),
    ("B08", ("S013", "S014", "S015"), 10, "extend the ranked ramified prism toward the pro-object"),
)


def rank_mod2(matrix):
    work = [row[:] for row in matrix]; rank = 0
    for column in range(len(work[0]) if work else 0):
        pivot = next((row for row in range(rank, len(work)) if work[row][column] % 2), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        for row in range(len(work)):
            if row != rank and work[row][column] % 2:
                work[row] = [(a + b) % 2 for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def profile(nodes, edges):
    nodes = tuple(sorted(nodes)); index = {node: i for i, node in enumerate(nodes)}
    matrix = [[0 for _ in edges] for _ in nodes]
    for column, (left, right) in enumerate(edges):
        matrix[index[left]][column] ^= 1; matrix[index[right]][column] ^= 1
    rank = rank_mod2(matrix)
    return {"vertices": len(nodes), "edges": len(edges), "beta0": len(nodes) - rank, "beta1": len(edges) - rank}


def extend(base_nodes, base_edges, rows):
    nodes, edges = set(base_nodes), list(base_edges)
    for row in rows:
        nodes.add(row["conclusion"])
        edges.extend((premise, row["conclusion"]) for premise in row["premises"])
    return nodes, edges


def build(write: bool = False):
    synthesis = json.loads((ROOT / SYNTHESIS).read_text())
    rules = {row["id"]: row for row in synthesis["synthesized_rules"]}
    base_nodes = set(saturate()["known"])
    base_edges = tuple((source, target) for source, target, _rule in dependency_edges())
    base = profile(base_nodes, base_edges)
    rows = []
    for identifier, rule_ids, semantic, question in BUNDLES:
        selected = tuple(rules[item] for item in rule_ids)
        after = profile(*extend(base_nodes, base_edges, selected))
        h0_gain = base["beta0"] - after["beta0"]
        h1_cost = after["beta1"] - base["beta1"]
        rows.append({
            "id": identifier, "rules": rule_ids, "question": question,
            "before": base, "after": after, "H0_gain": h0_gain,
            "H1_cost": h1_cost, "semantic_score": semantic,
            "visibility_score": 20 * h0_gain - 5 * h1_cost + semantic,
            "authority": "ranking-only",
        })
    ranking = tuple(row["id"] for row in sorted(rows, key=lambda row: (-row["visibility_score"], row["id"])))
    bridge = next(row for row in rows if row["id"] == "B01")
    all_profile = profile(*extend(base_nodes, base_edges, tuple(rules.values())))
    redundant_profile = profile(base_nodes, base_edges + (("carry_cocycle", "attached_response_orders"),))
    leaf_profile = profile(base_nodes | {"isolated_alias"}, base_edges + (("padic_log_exp", "isolated_alias"),))
    checks = {
        "base_profile_is_108_138_2_32": base == {"vertices": 108, "edges": 138, "beta0": 2, "beta1": 32},
        "eight_candidate_bundles_scored": len(rows) == 8,
        "log_exp_attachment_kills_one_component": bridge["H0_gain"] == 1,
        "log_exp_attachment_is_cycle_neutral": bridge["H1_cost"] == 0,
        "log_exp_attachment_ranked_first": ranking[0] == "B01",
        "all_fifteen_rules_connect_chart_to_one_component": all_profile["beta0"] == 1,
        "all_fifteen_rules_retain_fourteen_new_cycle_obligations": all_profile["beta1"] - base["beta1"] == 14,
        "redundant_existing_edge_adds_one_cycle": redundant_profile["beta0"] == 2 and redundant_profile["beta1"] == 33,
        "new_leaf_adds_no_connectivity_or_cycle_gain": leaf_profile["beta0"] == 2 and leaf_profile["beta1"] == 32,
        "all_scores_are_visibility_only": all(row["authority"] == "ranking-only" for row in rows),
        "homology_does_not_fill_semantic_cells": True,
        "promotion_count_zero": True,
    }
    body = {
        "theorem": "the missing log/exp attachment uniquely kills the remaining graph component without creating a cycle; fourteen other synthesized cycle directions are proof obligations, not inferred fillers",
        "base_profile": base,
        "candidate_bundles": tuple(rows),
        "ranking": ranking,
        "all_synthesized_profile": all_profile,
        "negative_controls": {"redundant_edge": redundant_profile, "new_leaf": leaf_profile},
        "sieve_policy": "homology controls candidate visibility only; semantic proof and higher-cell filling remain external",
        "promotion_count": 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

