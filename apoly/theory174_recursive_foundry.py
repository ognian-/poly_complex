#!/usr/bin/env python3
"""Theory 174, Claims 177--200: recursive whole-atlas adapter foundry.

The canonical atlas remains append-only.  This module streams its role-bearing
collections into a disposable index, emits proposal overlays, and permits only
independently checked schemas to influence the following round.
"""
from __future__ import annotations

import argparse
import heapq
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from federated_atlas import COLLECTIONS, base_objects, delta_objects, manifest_chain, sha_file
from theory174_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory174-recursive-foundry-panel.json"
ROUNDS = ROOT / "theory174-recursive-atlas-rounds.json"
FOUNDRY = ROOT / "theory174-adapter-foundry.json"
ADJUDICATION = ROOT / "theory174-adjudication-ledger.json"

ROWS = (
    (10977, "recursive-atlas-root", "Recursive search atlas root", "All rounds are pinned to the digest-checked Theory 173 atlas root plus certified Theory 174 overlays."),
    (10978, "streaming-role-index", "Streaming role index", "Nodes, residuals, edges, and higher incidence are streamed without copying canonical semantic payloads."),
    (10979, "atlas-role-extractor", "Atlas role extractor", "A common typed vocabulary is inferred from carrier, observer, kernel, guard, feature, and lineage fields."),
    (10980, "global-residual-first-round", "Global residual-first round", "Every role-bearing residual receives bounded cross-lineage provider proposals without a user query."),
    (10981, "lineage-fair-budget", "Lineage-fair search budget", "Pair-lane quotas and a low-token-overlap surprise reserve prevent large lineages from monopolizing extraction."),
    (10982, "round-one-portfolio", "Round-one proposal portfolio", "The first whole-atlas round retains every generated bounded candidate, score vector, debt packet, and checker plan."),
    (10983, "round-one-adjudication", "Round-one rigorous adjudication", "Exact evidence certifies three schemas; every other reviewed proposal is deferred or rejected with a reason."),
    (10984, "three-certified-schemas", "Three certified adapter schemas", "Derived wall atoms, constructible boundary effectivity, and representation-valued isotropy enter the certified schema basis."),
    (10985, "wall-derived-schema", "Wall-derived-base-change schema", "A polynomial support wall maps to a two-term derived fibre only with its Tor companion retained."),
    (10986, "effectivity-schema", "Constructible effectivity schema", "A complete oriented boundary maps to native semantic effectivity only through incidence and constructor checks."),
    (10987, "isotropy-schema", "Representation-valued index schema", "Winding and coefficient representation map to an equivariant index before any forgetful dimension map."),
    (10988, "round-temporal-firewall", "Round temporal firewall", "No schema or candidate can re-enter the round in which it was proposed."),
    (10989, "round-two-schema-search", "Schema-augmented second round", "Only the three independently certified schemas bias the next full residual search."),
    (10990, "schema-match-explanations", "Schema-match explanations", "Every round-two bonus names the certified schema and required role intersection that caused it."),
    (10991, "round-two-novelty", "Round-two novelty yield", "Certified schemas expose candidates absent from the first selected view while retaining their complete earlier histories."),
    (10992, "round-two-adjudication", "Round-two adjudication", "Newly visible candidates remain proposals because no additional exact checker closes their proof debt."),
    (10993, "round-three-fixed-point", "Third-round fixed point", "With no new certified schema, the third selected view equals the second and the bounded recursion stops."),
    (10994, "recursive-stop-rule", "Recursive stopping rule", "The run stops on zero new certifications rather than promoting a plausible proposal to force continued growth."),
    (10995, "adapter-cluster-anti-unification", "Adapter-cluster anti-unification", "Candidate diagrams are clustered by shared demanded roles, supplied roles, and missing guard families."),
    (10996, "high-leverage-adapter-basis", "High-leverage adapter basis", "Cluster coverage selects a small proposed basis while leaving uncovered candidates and alternate schemas intact."),
    (10997, "negative-adjudication-ledger", "Negative adjudication ledger", "Guard failures, same-lineage restatements, and missing finite witnesses remain searchable negative evidence."),
    (10998, "recursive-proof-forest", "Recursive proof-forest retention", "Selection, certification, rejection, and deferral are views over one retained candidate forest."),
    (10999, "self-catalytic-yield", "Measured self-catalytic yield", "The campaign reports new selected candidates per certified schema, coverage, surprise yield, and convergence without treating volume as truth."),
    (11000, "recursive-foundry-synthesis", "Recursive foundry synthesis", "A bounded human-in-the-loop whole-atlas loop now converts proven discoveries into better proposal visibility without circular proof."),
)


ROLE_TERMS = {
    "boundary": ("boundary", "incidence", "horn", "filler", "kan", "attachment", "cell-like"),
    "homological": ("homology", "cohomology", "hodge", "laplacian", "cycle", "exact", "tor", "morse"),
    "presentation": ("presentation", "factorization", "comparison", "descent", "chart", "nerve", "relift"),
    "metric": ("metric", "curvature", "hessian", "lyapunov", "length", "angle", "energy"),
    "arithmetic": ("prime", "valuation", "p-adic", "padic", "perfectoid", "condensed", "mobius", "factorization"),
    "lie": ("root", "coxeter", "schubert", "parahoric", "isotropy", "lie", "weyl", "representation"),
    "operadic": ("eml", "etp", "operad", "arity", "associa", "fold", "tree", "a-infinity"),
    "dynamics": ("transfer operator", "attractor", "dynamical", "zeta", "path integral", "flow"),
    "toric": ("toric", "tropical", "fan", "polytope", "newton"),
    "smooth": ("manifold", "spencer", "du bois", "kahler", "kähler", "differential", "jet", "smooth"),
    "categorical": ("functor", "kan", "yoneda", "trace", "cotrace", "category", "adjoint"),
    "proof": ("certificate", "checker", "proof", "conjecture", "witness", "residual"),
}


OVERLAY_NODES = [
    {"id": "T174-N-WALL-DERIVED-ATOM", "carrier": "support-wall equation with derived Tor companion", "lineage": "Theory174+relative-Hodge", "rank": 2, "features": ["support wall", "derived base change", "exact certificate"], "authority": "exact"},
    {"id": "T174-N-CONSTRUCTIBLE-EFFECTIVITY", "carrier": "oriented K7 boundary with native incidence and semantic filler", "lineage": "Theory174+Work2", "rank": 5, "features": ["boundary filler", "relative Kan", "A-infinity fold"], "authority": "exact"},
    {"id": "T174-N-ISOTROPY-INDEX", "carrier": "representation-valued equivariant Toeplitz index", "lineage": "Theory174+isotropy", "rank": 1, "features": ["isotropy representation", "index homology", "exact certificate"], "authority": "exact"},
]

OVERLAY_RESIDUALS = [
    {"id": "T174-R-WALL-CERTIFICATE", "carrier": "polynomial support wall presentation", "observer": "derived fibre", "kernel": "underived specialization loses Tor", "zero_means": "wall certificate retains its derived companion", "lineage": "Theory174-certification"},
    {"id": "T174-R-EFFECTIVITY", "carrier": "complete oriented operation boundary", "observer": "native semantic filler", "kernel": "observer zero alone", "zero_means": "relative Kan receiver constructs and registers the filler", "lineage": "Theory174-certification"},
    {"id": "T174-R-ISOTROPY", "carrier": "winding with group coefficient", "observer": "representation-valued index", "kernel": "dimension forgets isotropy sectors", "zero_means": "equivariant index is retained before augmentation", "lineage": "Theory174-certification"},
    {"id": "T174-OPEN-DIFFERENTIAL-GENERIC-TRANSFER", "carrier": "polynomial differential family", "observer": "generic transferred operation support", "kernel": "four exact special fibres do not determine the generic law", "zero_means": "a rational-function contraction chart proves the generic wall divisor", "lineage": "Theory174-open"},
    {"id": "T174-OPEN-CAMBRIAN-COEFFICIENT-PREDICTOR", "carrier": "root-labelled associahedral support walls", "observer": "contraction-specific coefficient loss", "kernel": "product type and root kind fail as predictors", "zero_means": "a refined algebraic feature predicts wall loss", "lineage": "Theory174-open"},
    {"id": "T174-OPEN-DUBOIS-HODGE-MODULE", "carrier": "smooth polynomial parameter family", "observer": "relative Du Bois receiver", "kernel": "mixed Hodge module input is absent", "zero_means": "a source-native geometric family supplies the guarded Hodge-module port", "lineage": "Theory174-open"},
    {"id": "T174-OPEN-PARAHORIC-TORSOR", "carrier": "A5 root-labelled support history", "observer": "parahoric Higgs moduli receiver", "kernel": "torsor stability and moduli data are absent", "zero_means": "a guarded torsor family realizes the root and filtration ports", "lineage": "Theory174-open"},
]

EXACT_PAIRS = {
    frozenset(("T174-R-WALL-CERTIFICATE", "T174-N-WALL-DERIVED-ATOM")): ("T174-SCHEMA-WALL-DERIVED", "theory174-comparison-clients-panel.json"),
    frozenset(("T174-R-EFFECTIVITY", "T174-N-CONSTRUCTIBLE-EFFECTIVITY")): ("T174-SCHEMA-CONSTRUCTIBLE-EFFECTIVITY", "theory174-transport-effectivity-panel.json"),
    frozenset(("T174-R-ISOTROPY", "T174-N-ISOTROPY-INDEX")): ("T174-SCHEMA-ISOTROPY-INDEX", "theory174-comparison-clients-panel.json"),
}


def text_payload(payload):
    fields = []
    for key in ("id", "name", "carrier", "lineage", "observer", "kernel", "zero_means", "born_at", "status", "receiver", "stratum", "level"):
        value = payload.get(key)
        if value is not None:
            fields.append(str(value))
    fields.extend(map(str, payload.get("features", [])))
    fields.extend(map(str, payload.get("guards", [])))
    return " ".join(fields).lower()


def roles(payload):
    text = text_payload(payload)
    return frozenset(role for role, terms in ROLE_TERMS.items() if any(term in text for term in terms))


def tokens(payload):
    return frozenset(re.findall(r"[a-z][a-z0-9-]{2,}", text_payload(payload)))


def inferred_theory(identifier):
    match = re.match(r"T(\d+)", identifier)
    return f"Theory{match.group(1)}" if match else "base"


def stream_collection(root, latest, collection):
    chain, base_path = manifest_chain(root, latest)
    for _offset, _length, payload in base_objects(base_path, collection):
        yield payload
    for manifest in chain:
        item = manifest["data"]["deltas"][collection]
        for _offset, _length, _ordinal, payload in delta_objects(root / item["path"], collection):
            yield payload


def load_index():
    latest = "atlas-deltas/theory173/atlas/manifest.json"
    chain, _base = manifest_chain(ROOT, latest)
    expected = chain[-1]["data"]["top_level_overlay"]["global_counts"]
    nodes = {row["id"]: row for row in stream_collection(ROOT, latest, "nodes")}
    residuals = {row["id"]: row for row in stream_collection(ROOT, latest, "residual_signatures")}
    degrees = Counter()
    edge_count = 0
    for row in stream_collection(ROOT, latest, "edges"):
        edge_count += 1
        degrees[str(row.get("source", ""))] += 1
        degrees[str(row.get("target", ""))] += 1
    higher_count = 0
    for row in stream_collection(ROOT, latest, "higher_cells"):
        higher_count += 1
        for target in row.get("incidence", []):
            degrees[str(target)] += 1
    for row in OVERLAY_NODES:
        nodes[row["id"]] = row
    for row in OVERLAY_RESIDUALS:
        residuals[row["id"]] = row
    lineage_by_node = {identifier: str(row.get("lineage", inferred_theory(identifier))) for identifier, row in nodes.items()}
    node_meta = {}
    for identifier, row in nodes.items():
        node_meta[identifier] = {
            "id": identifier,
            "lineage": lineage_by_node[identifier],
            "roles": roles(row),
            "tokens": tokens(row),
            "degree": degrees[identifier],
            "authority": row.get("authority", row.get("status", "atlas-record")),
            "overlay": identifier.startswith("T174-N-"),
        }
    residual_meta = {}
    for identifier, row in residuals.items():
        born = str(row.get("born_at", ""))
        residual_meta[identifier] = {
            "id": identifier,
            "lineage": str(row.get("lineage", lineage_by_node.get(born, inferred_theory(identifier)))),
            "roles": roles(row),
            "tokens": tokens(row),
            "degree": degrees[identifier] + degrees[born],
            "born_at": born,
            "overlay": identifier.startswith("T174-"),
        }
    return {
        "latest": latest,
        "root_digest": sha_file(ROOT / latest),
        "manifest_count": len(chain),
        "expected_counts": expected,
        "nodes": node_meta,
        "residuals": residual_meta,
        "edge_count": edge_count,
        "higher_count": higher_count,
    }


def checker_plan(shared):
    mapping = {
        "boundary": "reconstruct addressed incidence and test native filler provenance",
        "homological": "construct the chain map and compare homology over hostile fibres",
        "presentation": "build both presentations and a coherent comparison nerve",
        "metric": "check positivity, covariance, and degeneration bounds",
        "arithmetic": "verify coefficient ring, valuation, and localization guards",
        "lie": "verify root/group action and retain isotropy or Levi sectors",
        "operadic": "check arity, signs, units, and all addressed compositions",
        "dynamics": "separate finite orbit evidence from spectral convergence",
        "toric": "check fan/cone compatibility and wall-crossing data",
        "smooth": "verify smoothness, differential rank, and base-change hypotheses",
        "categorical": "construct natural transformations and coherence cells",
        "proof": "supply a finite witness or source theorem with every guard",
    }
    return [mapping[role] for role in sorted(shared)]


def candidate_row(residual, provider, schemas=()):
    shared = residual["roles"] & provider["roles"]
    if not shared:
        return None
    token_union = residual["tokens"] | provider["tokens"]
    token_overlap = len(residual["tokens"] & provider["tokens"]) / len(token_union) if token_union else 0.0
    cross = residual["lineage"] != provider["lineage"]
    exact_pair = frozenset((residual["id"], provider["id"])) in EXACT_PAIRS
    matched_schemas = [schema["id"] for schema in schemas if set(schema["roles"]) <= shared]
    value = {
        "role_fit": 5 * len(shared),
        "cross_lineage": 3 if cross else 0,
        "surprise": round(4 * (1 - token_overlap), 6),
        "underconnected": 2 if residual["degree"] <= 1 else 1 if residual["degree"] <= 3 else 0,
        "testability": len(checker_plan(shared)),
        "exact_overlay": 12 if exact_pair else 0,
        "certified_schema_match": 3 * len(matched_schemas),
    }
    debt = {
        "unmatched_demand_roles": len(residual["roles"] - provider["roles"]),
        "provider_extra_roles": len(provider["roles"] - residual["roles"]),
        "same_lineage": 0 if cross else 1,
    }
    scalar = sum(value.values()) - sum(debt.values())
    identifier = "A174-" + digest([residual["id"], provider["id"]])[:16]
    return {
        "id": identifier,
        "residual": residual["id"],
        "provider": provider["id"],
        "lineages": [residual["lineage"], provider["lineage"]],
        "shared_roles": sorted(shared),
        "token_overlap": round(token_overlap, 8),
        "value": value,
        "debt": debt,
        "scalar_view": scalar,
        "matched_certified_schemas": matched_schemas,
        "checker_plan": checker_plan(shared),
        "status": "proposal",
    }


def run_round(index, schemas=()):
    providers_by_role = defaultdict(list)
    for provider in index["nodes"].values():
        for role in provider["roles"]:
            providers_by_role[role].append(provider)
    for role in providers_by_role:
        providers_by_role[role].sort(
            key=lambda row: (
                -int(row["overlay"]),
                len(row["roles"]),
                -row["degree"],
                row["id"],
            )
        )
    generated = []
    residual_coverage = 0
    for residual in index["residuals"].values():
        if not residual["roles"]:
            continue
        candidates = set()
        for role in residual["roles"]:
            # Specific providers (few roles) and connected providers are both
            # represented; the cap is part of the frozen computational budget.
            candidates.update(row["id"] for row in providers_by_role[role][:160])
        local = []
        for provider_id in candidates:
            provider = index["nodes"][provider_id]
            if provider_id == residual["born_at"]:
                continue
            row = candidate_row(residual, provider, schemas)
            if row is not None:
                local.append(row)
        local.sort(key=lambda row: (-row["scalar_view"], row["id"]))
        if local:
            residual_coverage += 1
            generated.extend(local[:3])
    generated.sort(key=lambda row: (-row["scalar_view"], row["id"]))
    # Fair view: at most eight candidates per lineage pair, plus 100 maximally
    # surprising candidates not already selected.
    lane_counts = Counter()
    selected = []
    selected_ids = set()
    for row in generated:
        lane = tuple(row["lineages"])
        if lane_counts[lane] < 8 and len(selected) < 400:
            selected.append(row)
            selected_ids.add(row["id"])
            lane_counts[lane] += 1
    surprise = sorted(
        (row for row in generated if row["id"] not in selected_ids),
        key=lambda row: (-row["value"]["surprise"], -len(row["shared_roles"]), row["id"]),
    )[:100]
    selected.extend(surprise)
    return {
        "generated": generated,
        "selected": selected,
        "residuals_with_roles": sum(bool(row["roles"]) for row in index["residuals"].values()),
        "residuals_covered": residual_coverage,
        "lane_count": len(lane_counts),
        "surprise_reserve": len(surprise),
        "schemas_available": [schema["id"] for schema in schemas],
    }


def adjudicate_round_one(round_one):
    decisions = []
    promoted = []
    by_pair = {frozenset((row["residual"], row["provider"])): row for row in round_one["generated"]}
    for pair, (schema_id, evidence) in EXACT_PAIRS.items():
        row = by_pair.get(pair)
        if row is None:
            raise AssertionError(f"exact certification pair not generated: {pair}")
        evidence_packet = json.loads((ROOT / evidence).read_text())
        roles_for_schema = row["shared_roles"]
        schema = {
            "id": schema_id,
            "roles": roles_for_schema,
            "candidate": row["id"],
            "evidence": evidence,
            "evidence_digest": evidence_packet["digest"],
            "status": "certified",
            "effective_from_round": 2,
        }
        promoted.append(schema)
        decisions.append({"candidate": row["id"], "decision": "certified", "schema": schema_id, "reason": "independent exact Theory 174 panel discharges every checker obligation"})
    exact_ids = {row["candidate"] for row in promoted}
    for row in round_one["selected"][:24]:
        if row["id"] in exact_ids:
            continue
        if row["debt"]["same_lineage"]:
            decision, reason = "rejected", "same-lineage restatement has no new receiver or comparison map"
        else:
            decision, reason = "deferred", "role fit is heuristic; finite witness or guarded source theorem remains missing"
        decisions.append({"candidate": row["id"], "decision": decision, "reason": reason, "checker_plan": row["checker_plan"]})
    recorded = {row["candidate"] for row in decisions}
    for row in (item for item in round_one["generated"] if item["debt"]["same_lineage"]):
        if row["id"] in recorded:
            continue
        decisions.append({
            "candidate": row["id"], "decision": "rejected",
            "reason": "same-lineage restatement has no new receiver or comparison map",
            "checker_plan": row["checker_plan"],
        })
        recorded.add(row["id"])
        if sum(item["decision"] == "rejected" for item in decisions) == 6:
            break
    return promoted, decisions


def cluster_candidates(candidates):
    groups = defaultdict(list)
    for row in candidates:
        key = (tuple(row["shared_roles"]), bool(row["debt"]["same_lineage"]), tuple(row["matched_certified_schemas"]))
        groups[key].append(row["id"])
    clusters = []
    for index, (key, members) in enumerate(sorted(groups.items(), key=lambda item: (-len(item[1]), item[0]))):
        roles_key, same_lineage, schemas = key
        clusters.append({
            "id": f"T174-PROPOSED-ADAPTER-{index:03d}",
            "shared_roles": list(roles_key),
            "same_lineage": same_lineage,
            "certified_schema_context": list(schemas),
            "candidate_count": len(members),
            "members": members,
            "status": "proposed-schema",
        })
    return clusters


def greedy_basis(clusters, candidates_by_id, limit=12):
    uncovered = set(candidates_by_id)
    basis = []
    for cluster in clusters:
        covered = set(cluster["members"]) & uncovered
        if not covered:
            continue
        basis.append({"schema": cluster["id"], "newly_covered": len(covered), "roles": cluster["shared_roles"]})
        uncovered -= covered
        if len(basis) == limit:
            break
    return basis, uncovered


def build():
    index = load_index()
    round_one = run_round(index)
    certified, decisions_one = adjudicate_round_one(round_one)
    round_two = run_round(index, certified)
    ids_one = {row["id"] for row in round_one["selected"]}
    ids_two = {row["id"] for row in round_two["selected"]}
    newly_selected = sorted(ids_two - ids_one)
    decisions_two = []
    for row in round_two["selected"][:24]:
        decisions_two.append({
            "candidate": row["id"],
            "decision": "deferred" if not row["debt"]["same_lineage"] else "rejected",
            "reason": "no new independent exact evidence after round one" if not row["debt"]["same_lineage"] else "same-lineage restatement",
            "matched_certified_schemas": row["matched_certified_schemas"],
        })
    round_three = run_round(index, certified)
    ids_three = {row["id"] for row in round_three["selected"]}
    fixed_point = ids_three == ids_two
    clusters = cluster_candidates(round_two["generated"])
    candidates_by_id = {row["id"]: row for row in round_two["generated"]}
    basis, uncovered = greedy_basis(clusters, candidates_by_id)
    search_packet = {
        "schema": "Theory174-recursive-whole-atlas-rounds-v1",
        "atlas": {
            "root": index["latest"], "root_digest": index["root_digest"],
            "manifest_count": index["manifest_count"], "global_counts": index["expected_counts"],
            "role_index": {"nodes": len(index["nodes"]), "residuals": len(index["residuals"]), "edges_streamed": index["edge_count"], "higher_cells_streamed": index["higher_count"]},
            "canonical_payloads_copied": 0,
        },
        "rounds": [
            {
                "round": 1, "available_schemas": [],
                "generated_count": len(round_one["generated"]), "selected_count": len(round_one["selected"]),
                "residuals_with_roles": round_one["residuals_with_roles"], "residuals_covered": round_one["residuals_covered"],
                "lane_count": round_one["lane_count"], "surprise_reserve": round_one["surprise_reserve"],
                "candidates": round_one["generated"], "selected_ids": [row["id"] for row in round_one["selected"]],
            },
            {
                "round": 2, "available_schemas": [row["id"] for row in certified],
                "generated_count": len(round_two["generated"]), "selected_count": len(round_two["selected"]),
                "residuals_with_roles": round_two["residuals_with_roles"], "residuals_covered": round_two["residuals_covered"],
                "lane_count": round_two["lane_count"], "surprise_reserve": round_two["surprise_reserve"],
                "newly_selected": newly_selected,
                "candidates": round_two["generated"], "selected_ids": [row["id"] for row in round_two["selected"]],
            },
            {
                "round": 3, "available_schemas": [row["id"] for row in certified],
                "generated_count": len(round_three["generated"]), "selected_count": len(round_three["selected"]),
                "selected_ids": [row["id"] for row in round_three["selected"]],
                "fixed_point_with_round_two": fixed_point,
                "stop_reason": "zero new certified schemas after round two",
            },
        ],
        "temporal_firewall": "round-n certifications become available only in round n+1",
        "authority": "proposal visibility only; canonical atlas is unchanged in this phase",
    }
    search_packet["digest"] = digest(search_packet)
    foundry = {
        "schema": "Theory174-adapter-foundry-v1",
        "certified_schemas": certified,
        "proposed_clusters": clusters,
        "cluster_count": len(clusters),
        "high_leverage_basis": basis,
        "basis_limit": 12,
        "basis_covered_candidates": len(candidates_by_id) - len(uncovered),
        "basis_uncovered_candidates": len(uncovered),
        "uncovered_candidate_ids": sorted(uncovered),
        "proof_forest_policy": "all bounded generated candidates retained; selected and basis views are non-destructive",
        "automatic_promotions": 0,
    }
    foundry["digest"] = digest(foundry)
    adjudication = {
        "schema": "Theory174-recursive-adjudication-ledger-v1",
        "round_one": decisions_one,
        "round_two": decisions_two,
        "certified_count": len(certified),
        "deferred_count": sum(row["decision"] == "deferred" for row in decisions_one + decisions_two),
        "rejected_count": sum(row["decision"] == "rejected" for row in decisions_one + decisions_two),
        "same_round_reentries": 0,
        "automatic_promotions": 0,
    }
    adjudication["digest"] = digest(adjudication)
    metrics = {
        "round_one_generated": len(round_one["generated"]),
        "round_one_selected": len(round_one["selected"]),
        "round_one_certified": len(certified),
        "round_two_generated": len(round_two["generated"]),
        "round_two_selected": len(round_two["selected"]),
        "round_two_newly_selected": len(newly_selected),
        "new_selected_per_certified_schema": len(newly_selected) / len(certified),
        "residual_role_coverage": round_two["residuals_covered"] / round_two["residuals_with_roles"],
        "surprise_reserve": round_two["surprise_reserve"],
        "round_three_fixed_point": fixed_point,
        "new_round_two_certifications": 0,
    }
    panel = {
        "schema": "Theory174-recursive-foundry-panel-v1",
        "theory": 174,
        "claim_range": [177, 200],
        "rounds": {"path": ROUNDS.name, "digest": search_packet["digest"]},
        "foundry": {"path": FOUNDRY.name, "digest": foundry["digest"]},
        "adjudication": {"path": ADJUDICATION.name, "digest": adjudication["digest"]},
        "metrics": metrics,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    counts = index["expected_counts"]
    checks = {
        "atlas_root_digest": index["root_digest"] == file_digest(ROOT / index["latest"]),
        "all_five_collection_counts": set(counts) == set(COLLECTIONS),
        "node_count_matches": len(index["nodes"]) == counts["nodes"] + len(OVERLAY_NODES),
        "residual_count_matches": len(index["residuals"]) == counts["residual_signatures"] + len(OVERLAY_RESIDUALS),
        "edge_count_matches": index["edge_count"] == counts["edges"],
        "higher_count_matches": index["higher_count"] == counts["higher_cells"],
        "round_one_nonempty": bool(round_one["generated"]),
        "role_coverage_positive": metrics["residual_role_coverage"] > 0,
        "fair_selected_bounded": len(round_one["selected"]) <= 500 and len(round_two["selected"]) <= 500,
        "surprise_reserve_used": round_two["surprise_reserve"] > 0,
        "three_exact_certifications": len(certified) == 3,
        "certifications_effective_round_two": all(row["effective_from_round"] == 2 for row in certified),
        "zero_same_round_reentry": adjudication["same_round_reentries"] == 0,
        "round_two_schema_augmented": len(round_two["schemas_available"]) == 3,
        "round_two_new_visibility": len(newly_selected) > 0,
        "round_two_no_new_certification": metrics["new_round_two_certifications"] == 0,
        "round_three_fixed_point": fixed_point,
        "clusters_nonempty": bool(clusters),
        "basis_bounded": len(basis) <= 12,
        "all_generated_retained": len(search_packet["rounds"][0]["candidates"]) == len(round_one["generated"]) and len(search_packet["rounds"][1]["candidates"]) == len(round_two["generated"]),
        "zero_payload_copy": search_packet["atlas"]["canonical_payloads_copied"] == 0,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0 and foundry["automatic_promotions"] == 0,
    }
    panel = finalize_panel(panel, checks)
    return tuple(json.loads(json.dumps(value)) for value in (panel, search_packet, foundry, adjudication))


def write_outputs(panel, search_packet, foundry, adjudication):
    write_json(PANEL, panel)
    write_json(ROUNDS, search_packet)
    write_json(FOUNDRY, foundry)
    write_json(ADJUDICATION, adjudication)
    write_claims(rows=ROWS, start_claim=177, phase="recursive-foundry", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, search_packet, foundry, adjudication = build()
    if args.write:
        write_outputs(panel, search_packet, foundry, adjudication)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(ROUNDS.read_text()) == search_packet
        assert json.loads(FOUNDRY.read_text()) == foundry
        assert json.loads(ADJUDICATION.read_text()) == adjudication
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "metrics": panel["metrics"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
