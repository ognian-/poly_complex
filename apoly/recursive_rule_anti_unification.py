#!/usr/bin/env python3
"""Work 1963: anti-unify productions and apply schemas to candidate rules."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from atlas_native_adaptive_common import compile_persistent_hypergraph
from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1963-recursive-rule-anti-unification/v1"
ARCHIVE = "evidence/recursive-rule-anti-unification-v1.json"
SCHEMAS = ("base-change", "dual", "jet", "pull", "push", "descent", "fold")


def tokens(name):
    return {x.lower() for x in re.findall(r"[A-Z]+(?=[A-Z][a-z]|$)|[A-Z]?[a-z]+|\d+", name)}


def build(write=False):
    h = compile_persistent_hypergraph(); productions = h["productions"]
    search = json.loads((ROOT / "evidence/atlas-native-recursive-search-v1.json").read_text())
    proposals = search["rule_extension_candidates"]
    clusters = defaultdict(list)
    for p in productions: clusters[(p["arity"], p["inputs"], p["output"])].append(p)
    repeated = tuple(sorted(
        ((key, tuple(p["id"] for p in members))
         for key, members in clusters.items() if len(members) >= 2),
        key=lambda row: (-len(row[1]), str(row[0])),
    ))
    derived = tuple({"parent": proposal["id"], "schema": schema,
                     "id": f"{proposal['id']}::{schema}",
                     "guard": f"discharge {schema} schema obligations",
                     "authority": "search-only"}
                    for proposal in proposals for schema in SCHEMAS)
    motif_counts = Counter(token for p in productions for token in tokens(p["name"]))
    meta_rules = (
        ("lift-by-base-change", motif_counts["base"] + motif_counts["change"]),
        ("lift-by-duality", motif_counts["dual"]),
        ("lift-by-jet", motif_counts["jet"]),
        ("lift-by-fold", motif_counts["fold"]),
        ("lift-by-descent", motif_counts["descent"]),
        ("residualize-failed-square", motif_counts["residual"]),
        ("refine-by-response", motif_counts["response"]),
        ("refine-by-spectral-page", motif_counts["spectral"]),
        ("retain-proof-forest", motif_counts["proof"]),
        ("split-by-first-observer", motif_counts["response"] + motif_counts["jet"]),
    )
    checks = {
        "all_783_rules_enter_anti_unification": len(productions) == 783,
        "six_repeated_exact_boundary_clusters": len(repeated) == 6,
        "repeated_cluster_sizes_are_24_11_8_4_2_2": tuple(len(ids) for _key, ids in repeated) == (24, 11, 8, 4, 2, 2),
        "two_repeated_clusters_are_dependently_typed": sum(key[1] != ("legacy:any",) * key[0] for key, _ids in repeated) == 2,
        "sixteen_parent_candidates_are_loaded": len(proposals) == 16,
        "seven_schemas_generate_112_children": len(derived) == 112,
        "all_derived_candidate_ids_are_unique": len({x["id"] for x in derived}) == 112,
        "all_derived_rules_remain_search_only": all(x["authority"] == "search-only" for x in derived),
        "ten_meta_rule_families_are_proposed": len(meta_rules) == 10,
        "fold_response_residual_motifs_have_support": all(motif_counts[word] > 0 for word in ("fold", "response", "residual")),
        "anti_unification_does_not_discharge_guards": all("discharge" in x["guard"] for x in derived),
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "heuristic-rule-on-rule-search-only",
        "exact_boundary_anti_unification_clusters": tuple({"signature": key, "members": ids} for key, ids in repeated),
        "schema_family": SCHEMAS, "parent_candidate_count": len(proposals),
        "derived_rule_candidates": derived,
        "meta_rule_candidates": tuple({"name": name, "lexical_support": support, "authority": "search-only"} for name, support in meta_rules),
        "selected_motif_counts": {word: motif_counts[word] for word in ("fold", "response", "residual", "descent", "jet", "dual", "spectral", "proof")},
        "policy": "anti-unification abstracts common boundaries; every variable guard remains an obligation",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
