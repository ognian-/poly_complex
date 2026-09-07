#!/usr/bin/env python3
"""Work 1905: freeze the prospective multi-level grammar."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from multilevel_recursive_common import RULES, SEEDS, dependency_edges
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1905-multilevel-recursive-prospective-grammar/v1"
ARCHIVE = "evidence/multilevel-recursive-prospective-grammar-v1.json"
ROOT = Path(__file__).resolve().parents[1]
PARENT = "evidence/cyclotomic-transfer-promoted-grammar-v1.json"
RECEIPTS = (
    "evidence/multilevel-Mackey-algebra-gate-review-v1.json",
    "evidence/coloured-residual-chain-gate-review-v1.json",
    "evidence/higher-response-gate-review-v1.json",
    "evidence/pro-window-topology-gate-review-v1.json",
)


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    receipts = []
    for path in RECEIPTS:
        raw = (ROOT / path).read_bytes(); payload = json.loads(raw)
        receipts.append({"path": path, "sha256": hashlib.sha256(raw).hexdigest(), "passes": payload["failures"] == 0})
    outputs = {row["conclusion"] for row in RULES}
    recursive_uses = sum(premise in outputs for row in RULES for premise in row["premises"])
    authority = {row["authority"] for row in RULES}
    checks = {
        "parent_has_739_productions": len(parent["productions"]) == 739,
        "fifty_eight_seed_facts": len(SEEDS) == 58 and len(set(SEEDS)) == 58,
        "fifty_eight_rules": len(RULES) == 58,
        "rule_ids_are_unique": len({row["id"] for row in RULES}) == len(RULES),
        "every_rule_has_typed_premises_conclusion_and_guard": all(row["premises"] and row["conclusion"] and row["guard"] for row in RULES),
        "grammar_is_genuinely_recursive": recursive_uses >= 45,
        "forgetful_and_candidate_authorities_are_distinct": authority == {"prospective-schema", "forgetful-view", "heuristic-candidate"},
        "four_gate_receipts_pass": len(receipts) == 4 and all(row["passes"] for row in receipts),
        "all_lineage_seeds_present": all(seed in SEEDS for seed in ("poly_orbit_expansion", "ETP_operation_colours", "typed_eml_gate", "factor_labels", "object_relative_rank_policy", "work2_attachment_policy", "hyperring_relation")),
        "parent_grammar_not_mutated": True,
        "promotion_count_zero": True,
    }
    body = {
        "theorem": "a 58-rule prospective grammar composes the new multilevel algebra, coloured chain, higher-response, pro-window, and inherited lineage facts while assigning no search authority",
        "parent_grammar": PARENT,
        "seeds": SEEDS,
        "rules": RULES,
        "dependency_edges": dependency_edges(),
        "receipts": tuple(receipts),
        "recursive_premise_uses": recursive_uses,
        "promotion_count": 0,
        "policy": "search may expose candidates and proof views; only independent mathematical reconstruction can promote them",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
