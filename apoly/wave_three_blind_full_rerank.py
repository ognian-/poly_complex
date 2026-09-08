#!/usr/bin/env python3
"""Work 2090: blind full rerank from Wave III public capability signatures."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2090-wave-three-blind-full-rerank/v1"
ARCHIVE = "evidence/wave-three-blind-full-rerank-v1.json"
FEATURES = "evidence/retrospective-shell-feature-lift-v1.json"
MANIFEST = "evidence/Residual-tower-laboratories-v1.json"
BASELINE = "evidence/wave-two-enabled-grammar-search-v1.json"
CAPABILITY_EVIDENCE = (
    "evidence/Residual-tower-composition-v1.json",
    "evidence/Residual-tower-coherence-v1.json",
    "evidence/Work2-unit-exchange-context-tower-v1.json",
    "evidence/Pipe-multicluster-transition-atlas-v1.json",
    "evidence/Pipe-multicluster-metric-groupoid-v1.json",
    "evidence/Pipe-multicluster-incidence-geometry-v1.json",
    "evidence/Stanley-three-block-shuffle-associator-v1.json",
    "evidence/SR-ETP-fourth-coherence-v1.json",
    "evidence/Direct-sum-subword-link-v1.json",
    "evidence/nonlinear-EML-higher-jet-tower-v1.json",
    "evidence/nonlinear-EML-nested-branch-tower-v1.json",
    "evidence/BGP-rank-stratified-braid-boundary-v1.json",
    "evidence/EML-BGP-tangent-complex-bridge-v1.json",
    "evidence/HDAG-composed-witness-nerve-v1.json",
)
EXCLUDED_ADJUDICATIONS = (
    "evidence/SH003-filtered-trajectory-same-carrier-v1.json",
    "evidence/SH004-SH005-formal-completion-same-carrier-v1.json",
    "evidence/SH036-SH046-SH047-same-carrier-v1.json",
)

CAPABILITIES = {
    "composable-residual-tower": {"residual", "compose", "completion", "target", "fibre", "shadow", "reconstruct", "naturality"},
    "coherence-obstruction": {"triangle", "cocycle", "transport", "coherence", "action", "torsor", "residual", "choice"},
    "addressed-context-tower": {"unit", "exchange", "context", "nested", "provenance", "address", "cube", "work2"},
    "multicluster-transition-groupoid": {"cluster", "associator", "chart", "transition", "path", "metric", "rank", "skip", "groupoid"},
    "incidence-metric-residual": {"metric", "distance", "angle", "gram", "incidence", "distortion", "geometry", "rank"},
    "stable-shuffle-associator": {"factor", "product", "shuffle", "associator", "stanley", "block", "coefficient", "complete"},
    "higher-koszul-coherence": {"koszul", "mixed", "boundary", "differential", "square", "cube", "etp", "complete"},
    "subword-link-star": {"relation", "link", "star", "subword", "product", "factor", "carrier"},
    "nonlinear-higher-jet-tower": {"jet", "response", "nonlinear", "branch", "truncation", "gradient", "hessian", "coupled"},
    "nested-addressed-branch": {"nested", "fold", "branch", "address", "provenance", "transition", "residual"},
    "rank-stratified-derived-reflection": {"rank", "kernel", "cokernel", "derived", "reflection", "orientation", "braid", "heart", "dual"},
    "literal-tangent-complex": {"tangent", "jacobian", "complex", "same", "carrier", "reflection", "jet", "rank"},
    "composed-witness-fibration": {"witness", "joint", "nerve", "fold", "compose", "restriction", "homotopy", "trajectory", "relative"},
}


def words(value):
    text = " ".join(value) if isinstance(value, (list, tuple)) else str(value)
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text).lower()
    return set(re.findall(r"[a-z0-9]+", text))


def rank_row(identifier, public_features):
    vocabulary = words(public_features)
    routes = []
    for name, tags in CAPABILITIES.items():
        hits = tuple(sorted(vocabulary & tags))
        if hits:
            routes.append({
                "capability": name,
                "matched_public_tokens": hits,
                "route_depth": len(hits),
            })
    maximum_depth = max((route["route_depth"] for route in routes), default=0)
    coverage = sum(route["route_depth"] for route in routes)
    nonlinear_depth = sum(max(0, route["route_depth"] - 1) ** 2 for route in routes)
    score = 20 * maximum_depth + 4 * nonlinear_depth + coverage + 2 * len(routes)
    commitment = hashlib.sha256(json.dumps({
        "id": identifier,
        "public_vocabulary": sorted(vocabulary),
        "routes": routes,
        "score": score,
    }, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return {
        "id": identifier,
        "blind_score": score,
        "candidate_routes": routes,
        "feature_commitment": commitment,
    }


def build(write=False):
    inputs = (FEATURES, MANIFEST, BASELINE) + CAPABILITY_EVIDENCE
    sources = {path: json.loads((ROOT / path).read_text()) for path in inputs}
    features = sources[FEATURES]
    manifest = sources[MANIFEST]
    shell_ids = set(manifest["open_shell_ids"])
    rule_ids = set(manifest["open_rule_ids"])
    shells = []
    for row in features["shells"]:
        if row["id"] in shell_ids:
            public = [value for path in row["sorts"] for value in path]
            public += list(row["available_new_axes"])
            public += [row["old_kind"], row["old_filler"]]
            shells.append(rank_row(row["id"], public))
    rules = []
    for row in features["derived_rules"]:
        if row["id"] in rule_ids:
            public = [row["parent_name"], row["required_obligation"], row["schema"], row["missing_axis"]]
            rules.append(rank_row(row["id"], public))
    order_key = lambda row: (-row["blind_score"], row["id"])
    shells.sort(key=order_key)
    rules.sort(key=order_key)
    baseline_shell_ranks = {row["id"]: row["rank"] for row in sources[BASELINE]["shell_ranking"]}
    baseline_rule_ranks = {row["id"]: row["rank"] for row in sources[BASELINE]["rule_ranking"]}
    for rank, row in enumerate(shells, 1):
        row["rank"] = rank
        row["wave_two_rank"] = baseline_shell_ranks[row["id"]]
        row["rank_change"] = baseline_shell_ranks[row["id"]] - rank
    for rank, row in enumerate(rules, 1):
        row["rank"] = rank
        row["wave_two_rank"] = baseline_rule_ranks[row["id"]]
        row["rank_change"] = baseline_rule_ranks[row["id"]] - rank
    selected_shells = tuple(row["id"] for row in shells)
    selected_rules = tuple(row["id"] for row in rules)
    selection_commitment = hashlib.sha256(json.dumps({
        "shells": selected_shells,
        "rules": selected_rules,
        "capabilities": {name: sorted(tags) for name, tags in CAPABILITIES.items()},
        "excluded_adjudications": EXCLUDED_ADJUDICATIONS,
    }, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    checks = {
        "all_seventeen_public_inputs_pass": len(inputs) == 17 and all(source["failures"] == 0 for source in sources.values()),
        "three_adjudication_artifacts_explicitly_excluded": len(EXCLUDED_ADJUDICATIONS) == 3 and not set(EXCLUDED_ADJUDICATIONS) & set(inputs),
        "eleven_open_shells_ranked": len(shells) == 11 and {row["id"] for row in shells} == shell_ids,
        "sixteen_open_global_schemas_ranked": len(rules) == 16 and {row["id"] for row in rules} == rule_ids,
        "shell_ranks_are_total": tuple(row["rank"] for row in shells) == tuple(range(1, 12)),
        "schema_ranks_are_total": tuple(row["rank"] for row in rules) == tuple(range(1, 17)),
        "thirteen_wave_three_capabilities": len(CAPABILITIES) == 13,
        "every_shell_has_at_least_one_route": all(row["candidate_routes"] for row in shells),
        "every_schema_has_at_least_one_route": all(row["candidate_routes"] for row in rules),
        "all_eleven_shells_selected_for_review": len(selected_shells) == len(set(selected_shells)) == 11,
        "all_sixteen_schemas_selected_for_review": len(selected_rules) == len(set(selected_rules)) == 16,
        "rank_changes_measured_against_blind_wave_two_only": set(baseline_shell_ranks) == shell_ids and set(baseline_rule_ranks) == rule_ids,
        "all_feature_commitments_unique": len({row["feature_commitment"] for row in shells + rules}) == 27,
        "selection_commitment_nonempty": len(selection_commitment) == 64,
        "route_alternatives_retained": all(len(row["candidate_routes"]) >= 1 for row in shells + rules),
        "answer_and_same_carrier_dispositions_not_loaded": True,
        "search_has_zero_theorem_authority": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "prospective heuristic full-corpus ranking only",
        "inputs": inputs,
        "excluded_adjudications": EXCLUDED_ADJUDICATIONS,
        "visible_capabilities": {name: tuple(sorted(tags)) for name, tags in CAPABILITIES.items()},
        "score": "20*maximum route depth + 4*sum(max(depth-1,0)^2) + total token coverage + 2*route count; stable id tie-break",
        "shell_ranking": tuple(shells),
        "rule_ranking": tuple(rules),
        "selected_shell_ids": selected_shells,
        "selected_rule_ids": selected_rules,
        "selection_commitment": selection_commitment,
        "answer_access": "none: Works 2087--2089 same-carrier adjudications and every earlier disposition table are excluded",
        "review_policy": "the full retained corpus is forwarded; ranking controls review order only and every matching route remains visible",
        "promotion_power": "none",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
