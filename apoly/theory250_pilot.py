#!/usr/bin/env python3
"""Frozen-question mechanism pilot with an explicit pre-probe chronology."""
from __future__ import annotations

import argparse

from mechanism_discovery import (
    append_probe, propose, source_and_atlas_receipt, validate_library,
)
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from persistent_federated_atlas import PersistentFederatedAtlas
from theory241_common import ROOT, file_digest, load, seal, valid_digest, write_json
from theory250_library import build as library_build


ATLAS = "atlas-deltas/theory249/atlas/manifest.json"


def _retrieval_baseline():
    """Existing atlas memory arm, before contract proposal or manual probes."""
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, ATLAS)
    queries = (
        {"name": "hodge-new-orbit-blind-memory",
         "channels": [["t249-client-hodge"], ["t247-client-explicit"]],
         "required_tokens": ["Hodge", "nonsplit"],
         "optional_tokens": ["orbit", "flat", "cycle"],
         "hops": 1, "beam_width": 8, "top_per_channel": 2,
         "max_inputs": 2, "mask_labels": True, "horn_first": True,
         "external_checker": "manual-receiver-local"},
        {"name": "lie-fold-blind-memory",
         "channels": [["t199-bass-serre-l2"], ["t199-equivariant-fold-residual"]],
         "required_tokens": ["fold", "stabilizer"],
         "optional_tokens": ["trace", "Euler", "residual"],
         "hops": 1, "beam_width": 8, "top_per_channel": 2,
         "max_inputs": 2, "mask_labels": True, "horn_first": True,
         "external_checker": "manual-receiver-local"},
    )
    output = []
    for spec in queries:
        result = driver.run(AtlasSearchQueryV3.from_dict(spec))
        output.append({
            "query": spec, "driver_digest": result["digest"],
            "strict_ids": [row["ids"] for row in result["strict"]],
            "multi_input_ids": [row["ids"] for row in result["multi_input"]],
            "horn_ids": [row["id"] for row in result["horns"]],
            "coarse_selection": result["stages"]["coarse_selection"],
            "authority": "retrieval and incidence only; no construction inferred",
        })
    driver.close()
    return output


def preprobe(write=False):
    frozen = load("theory250-frozen-questions.json")
    lib = library_build()
    rows = lib["contracts"]
    assert validate_library(rows, ROOT)["digest"] == lib["audit"]["digest"]
    atlas = PersistentFederatedAtlas(ROOT, ATLAS)
    addresses = source_and_atlas_receipt(rows, ROOT, atlas)
    results = []
    for state in frozen["problems"]:
        cap = state["budgets"]["portfolio"]
        strict = propose(state, rows, allow_missing=False, portfolio_limit=cap)
        abductive = propose(state, rows, allow_missing=True, portfolio_limit=cap)
        results.append({"problem_id": state["id"], "strict": strict,
                        "abductive": abductive, "budget": state["budgets"]})
    result = seal({
        "schema": "Theory250-pre-probe-mechanism-pilot-v1",
        "question_source": "theory250-frozen-questions.json",
        "question_sha256": file_digest("theory250-frozen-questions.json"),
        "library_digest": lib["digest"],
        "engine_sha256": file_digest("apoly/mechanism_discovery.py"),
        "library_source_sha256": file_digest("apoly/theory250_library.py"),
        "construction_sketch_sha256": file_digest("apoly/theory245_sketch_v3.py"),
        "atlas_retrieval_sha256": file_digest("apoly/atlas_search_driver_v2.py"),
        "atlas_manifest": ATLAS,
        "address_receipt": addresses,
        "current_retrieval_arm": _retrieval_baseline(),
        "results": results,
        "chronology": "frozen question and reviewed contracts precede the Hodge orbit-kernel calculation",
        "authority": "proposal-only except explicitly bounded finite local checks",
        "automatic_promotions": 0,
    })
    atlas.connection.close()
    if write:
        write_json(ROOT / "theory250-preprobe.json", result)
    return result


def feedback(write=False):
    first = load("theory250-preprobe.json")
    assert valid_digest(first)
    frozen = load("theory250-frozen-questions.json")
    library = library_build()
    rows = library["contracts"]
    packet = load("theory250-probe-events.json")
    assert packet["preprobe_digest"] == first["digest"]
    events = packet["events"]
    states = {row["id"]: row for row in frozen["problems"]}
    visible_candidates = {
        row["problem_id"]: {
            item["id"] for arm in ("strict", "abductive")
            for item in row[arm]["portfolio"]
        } for row in first["results"]
    }
    evidence_digests = {}
    returned = []
    for event in events:
        if event["state_id"] not in states or event["candidate_id"] not in visible_candidates[event["state_id"]]:
            raise ValueError("probe does not name a pre-probe candidate")
        for path in event["evidence"]:
            if not (ROOT / path).is_file():
                raise ValueError(f"probe evidence missing: {path}")
            evidence_digests[path] = file_digest(path)
        state = states[event["state_id"]]
        states[event["state_id"]] = append_probe(state, event)
    for state in states.values():
        returned.append({"state_id": state["id"],
                         "state": state,
                         "events": state["events"],
                         "portfolio": propose(state, rows, allow_missing=True,
                                               portfolio_limit=state["budgets"]["portfolio"]),
                         "prior_state_preserved": True})
    result = seal({
        "schema": "Theory250-feedback-round-v1",
        "preprobe_digest": first["digest"],
        "preprobe_library_digest": first["library_digest"],
        "feedback_library_digest": library["digest"],
        "feedback_library_has_new_higher_response_contract": any(
            row["id"] == "hodge.first-jet-to-relative-test.v1" for row in rows),
        "events_source": "theory250-probe-events.json",
        "events_source_sha256": file_digest("theory250-probe-events.json"),
        "evidence_sha256": evidence_digests,
        "results": returned,
        "authority": "typed investigation update; no automatic theorem promotion",
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory250-feedback.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("preprobe", "feedback"))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = preprobe(args.write) if args.phase == "preprobe" else feedback(args.write)
    print({"schema": result["schema"], "digest": result["digest"],
           "cases": len(result["results"])})
