#!/usr/bin/env python3
"""Frozen Theory253 whole-atlas preprobe and guarded feedback coordinator.

Search actions propose questions.  Exact ProbeOutcome events must be supplied
after external receiver-local adjudication; no service promotes a claim.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from time import perf_counter_ns

from mechanism_discovery import digest, validate_state
from mechanism_runtime import (
    callback_adapter, contract_adapter, feedback_round, run_round,
)
from mechanism_services import meta_grammar_adapter, spectral_finite_adapter
from theory253_global_index import GlobalMechanismIndex


ROOT = Path(__file__).resolve().parents[1]
ATLAS = "atlas-deltas/theory252/atlas/manifest.json"
GRAMMAR = "atlas-deltas/theory252/grammar-manifest.json"
COORDS = "theory252-coordinate-delta.json"
LIBRARY = "theory251-techniques-v2.json"
FREEZE = "theory253-prospective-freeze.json"


def frozen():
    packet = json.loads((ROOT / FREEZE).read_text())
    if not packet["frozen_before_probe"] or packet["automatic_promotions"]:
        raise ValueError("prospective freeze not valid")
    return packet


def research_state(question: dict, packet: dict) -> dict:
    guards = {item: "unknown" for item in question["required_guards"]}
    state = {
        "id": question["id"], "question": question["question"],
        "objects": {
            "source": {"sort": question["source_sort"], "category": "supplied-source",
                       "axes": {"receiver": question["receiver"]}},
            "target": {"sort": question["target_sort"], "category": "desired-target",
                       "axes": {"receiver": question["receiver"]}},
        },
        "relations": [["requests_bridge", "source", "target"]],
        "guards": guards,
        "events": [], "branches": [],
        "budgets": deepcopy(packet["limits_per_question_per_initial_arm"]),
        "source_versions": {"atlas": packet["atlas_target_digest"],
                            "grammar": packet["grammar_target_digest"]},
    }
    validate_state(state)
    return state


def global_adapters(index: GlobalMechanismIndex):
    pins = index.coverage()["pins"]

    def retrieval(state):
        a = state["objects"]["source"]["sort"]
        b = state["objects"]["target"]["sort"]
        result = index.retrieve(source_sort=a, target_sort=b, limit=4)
        candidates = [{
            "family": row.get("family") or row["id"],
            "lineage": "global-grammar-retrieval",
            "production_id": row["id"],
            "move": "inspect typed production and source before any application",
            "cheapest_test": "hydrate the indexed grammar source and verify target carrier",
            "guard_debt": ["source-native-applicability-unchecked"],
            "authority": "retrieval-only",
        } for row in result["grammar_hits"]]
        return {"candidates": candidates,
                "partials": result["type_alias_questions"],
                "rejections": [],
                "spent": {"index_queries": 1, "exact_checker_calls": 0},
                "visibility": result["funnel"], "authority": "retrieval-only"}

    def construction(state):
        a = state["objects"]["source"]["sort"]
        b = state["objects"]["target"]["sort"]
        result = index.bidirectional_questions(source_sort=a, target_sort=b,
                                               limit=4, alias_budget=2)
        candidates = [{
            "id": row["id"], "family": row["families"][-1],
            "lineage": "bidirectional-grammar-question",
            "production_path": row["production_path"],
            "source_addresses": row["source_addresses"],
            "move": "test typed intermediate or missing producer",
            "missing_roles": row["missing_input_sorts"],
            "type_debt": row["type_alias_debt"],
            "guard_debt": row["guard_debt"],
            "comparison_obligation": row["comparison_obligation"],
            "cheapest_test": "check one missing port or reject one alias on a named receiver",
            "authority": "proposal-only",
        } for row in result["cards"]]
        return {"candidates": candidates,
                "partials": ([{"reason": "no-typed-path-in-two-hop-bounded-grammar",
                               "reopen": "register reviewed producer or compare one proposed sort alias"}]
                             if not candidates else []),
                "rejections": [],
                "spent": {"grammar_cards": len(candidates), "exact_checker_calls": 0},
                "visibility": result["funnel"], "authority": "proposal-only"}

    def abduction(state):
        a = state["objects"]["source"]["sort"]
        b = state["objects"]["target"]["sort"]
        strict = index.bidirectional_questions(source_sort=a, target_sort=b,
                                               limit=1, alias_budget=0)
        if strict["cards"]:
            missing = strict["cards"][0]["missing_input_sorts"]
            move = "seek a native producer for the exact missing input port"
            test = f"construct or refute one named receiver for {missing[:1]}"
        else:
            missing = [b]
            move = "ask for a typed intermediate receiver or source-native producer"
            test = f"locate one source-anchored native {b} producer; reject wrong carrier"
        return {"candidates": [{
                    "family": "generic-missing-producer-question",
                    "lineage": "abductive-global",
                    "move": move, "missing_roles": missing,
                    "guard_debt": ["native-realization-unprovided"],
                    "cheapest_test": test,
                    "authority": "manually authored generic template; proposal-only",
                }],
                "partials": [], "rejections": [],
                "spent": {"template_applications": 1, "exact_checker_calls": 0},
                "visibility": {"strict_paths": strict["funnel"]["typed_paths_before_cap"]},
                "authority": "proposal-only"}

    return [
        callback_adapter("whole-atlas-retrieval", "atlas-retrieval",
                         pins["atlas_manifest_sha256"],
                         {"question", "objects", "relations", "source_versions"}, retrieval),
        callback_adapter("bidirectional-grammar", "construction-sketch",
                         pins["grammar_manifest_sha256"],
                         {"question", "objects", "maps", "guards"}, construction),
        contract_adapter(index.contracts, limit=4, index_limit=32),
        callback_adapter("missing-producer-abduction", "abductive-question",
                         pins["reviewed_library_sha256"],
                         {"question", "objects", "relations", "guards", "maps"}, abduction),
        spectral_finite_adapter(pins["coordinate_meta_sha256"]),
        meta_grammar_adapter(pins["grammar_manifest_sha256"]),
    ]


def preprobe() -> dict:
    packet = frozen()
    started = perf_counter_ns()
    index = GlobalMechanismIndex(ROOT, atlas_manifest=ATLAS,
                                 grammar_manifest=GRAMMAR,
                                 coordinate_meta=COORDS,
                                 reviewed_library=LIBRARY)
    open_ms = (perf_counter_ns() - started) / 1_000_000
    adapters = global_adapters(index)
    questions = []
    for question in packet["questions"]:
        state = research_state(question, packet)
        result = run_round(state, adapters, round_id=question["id"] + ":preprobe",
                           portfolio_limit=4, protected_slots=0)
        assert result["automatic_promotions"] == 0
        questions.append({
            "id": question["id"],
            "state_digest": digest(result["state"]),
            "portfolio": result["portfolio"],
            "derivations": result["derivations"],
            "reports": result["reports"],
            "services": result["services"],
            "candidate_count": result["candidate_count"],
            "candidate_families": result["candidate_families"],
            "source_sort": question["source_sort"],
            "target_sort": question["target_sort"],
        })
    coverage = index.coverage()
    index.atlas.connection.close()
    return {"schema": "Theory253-global-search-preprobe-v1",
            "freeze_sha256": __import__("hashlib").sha256((ROOT / FREEZE).read_bytes()).hexdigest(),
            "code_sha256": __import__("hashlib").sha256(Path(__file__).read_bytes()).hexdigest(),
            "index_open_wall_ms": round(open_ms, 3),
            "coverage": coverage,
            "questions": questions,
            "first_origin_status": "unadjudicated preprobe; no automatic credit",
            "automatic_promotions": 0}


if __name__ == "__main__":
    result = preprobe()
    path = ROOT / "theory253-global-search-preprobe.json"
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"path": path.name,
                      "counts": {row["id"]: row["candidate_count"]
                                 for row in result["questions"]},
                      "open_ms": result["index_open_wall_ms"]}, sort_keys=True))
