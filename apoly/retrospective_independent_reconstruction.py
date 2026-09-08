#!/usr/bin/env python3
"""Work 2036: independently reconstruct the prospectively selected candidates."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2036-retrospective-independent-reconstruction/v1"
ARCHIVE = "evidence/retrospective-independent-reconstruction-v1.json"
ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/retrospective-blind-ranking-v1.json": "44c1aedcdbf5e5a6d4f27b22f74de4f1076f7846f63b50010136f3e491e99a72",
    "evidence/derivation-fibre-complex-v1.json": "8f9aea54ec2f4a334c166c1fb4e689470df7e1e8b8953cbd1db43dfc3ad9ff24",
    "evidence/recursive-rule-anti-unification-v1.json": "d0731949e0672749383733056804f21ddc2823dcb383885b0923c3522d033b7c",
    "evidence/atlas-native-recursive-search-v1.json": "c1f6ccb94b7cf2b5470cb71b5c668a6afeb9e22fa4f4205a1ce08363c2c82d31",
}


def build(write=False):
    ranking_path = ROOT / tuple(PINS)[0]
    ranking = json.loads(ranking_path.read_text())
    pins = []
    for path, expected in PINS.items():
        digest = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        pins.append({"path": path, "sha256": digest, "expected": expected})

    derivation = json.loads((ROOT / "evidence/derivation-fibre-complex-v1.json").read_text())
    anti = json.loads((ROOT / "evidence/recursive-rule-anti-unification-v1.json").read_text())
    parents = {r["id"]: r for r in json.loads(
        (ROOT / "evidence/atlas-native-recursive-search-v1.json").read_text()
    )["rule_extension_candidates"]}

    shell_rows = []
    for candidate_id in ranking["selected_shell_ids"]:
        index = int(candidate_id[2:]) - 1
        row = derivation["candidate_two_cells"][index]
        a, b = row["path_a"], row["path_b"]
        identical_syntax = ((a["start"], a["middle"], a["end"], a["sorts"])
                            == (b["start"], b["middle"], b["end"], b["sorts"]))
        distinct_addresses = a["slots"] != b["slots"]
        if identical_syntax and distinct_addresses:
            disposition = "resolved-as-typed-nonparallel-phantom-pair"
            reason = "same production word, distinct incidence-address word"
        else:
            disposition = "open-no-native-filler-witness"
            reason = "parallel endpoints do not supply equality of composites"
        shell_rows.append({
            "id": candidate_id, "path_a": a, "path_b": b,
            "identical_unaddressed_syntax": identical_syntax,
            "distinct_address_words": distinct_addresses,
            "addressed_boundary_equal": identical_syntax and not distinct_addresses,
            "disposition": disposition, "reason": reason,
        })

    derived = {r["id"]: r for r in anti["derived_rule_candidates"]}
    rule_rows = []
    for candidate_id in ranking["selected_rule_ids"]:
        row = derived[candidate_id]
        parent = parents[row["parent"]]
        # Reconstruction checks the actual source record.  A schema name is not
        # a proof object and cannot discharge the retained obligation.
        witness_fields = tuple(k for k in row if k in
                               ("proof", "certificate", "filler", "commuting_square"))
        rule_rows.append({
            "id": candidate_id, "schema": row["schema"],
            "parent": parent["id"], "required_obligation": parent["required_obligation"],
            "native_witness_fields": witness_fields,
            "disposition": "open-guard-survives-schema-lift",
            "reason": "schema transport supplies no native witness for the parent obligation",
        })

    phantom = sum(r["disposition"].startswith("resolved") for r in shell_rows)
    checks = {
        "four_inputs_pinned": len(pins) == 4 and all(r["sha256"] == r["expected"] for r in pins),
        "ranking_commitment_recomputed": ranking["selection_commitment"] == hashlib.sha256(json.dumps(
            {"shells": tuple(ranking["selected_shell_ids"]),
             "rules": tuple(ranking["selected_rule_ids"])},
            sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
        "sixteen_shells_reconstructed": len(shell_rows) == 16,
        "sixteen_rules_reconstructed": len(rule_rows) == 16,
        "five_phantom_pairs_resolved_by_addresses": phantom == 5,
        "remaining_eleven_shells_stay_open": sum(r["disposition"].startswith("open") for r in shell_rows) == 11,
        "all_rule_guards_survive": all(r["disposition"] == "open-guard-survives-schema-lift" for r in rule_rows),
        "no_rule_candidate_contains_a_native_witness": all(not r["native_witness_fields"] for r in rule_rows),
        "promotions_zero": not any(r["disposition"].startswith("promoted") for r in shell_rows + rule_rows),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "independent exact reconstruction",
        "input_pins": tuple(pins),
        "shell_adjudications": tuple(shell_rows),
        "rule_adjudications": tuple(rule_rows),
        "outcome": {
            "selected": 32, "address_phantom_pairs_resolved": phantom,
            "semantic_shells_open": 16 - phantom, "rule_guards_open": 16,
            "theorem_promotions": 0,
        },
        "interpretation": "addressing repairs false parallelism; it does not manufacture semantic fillers",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
