#!/usr/bin/env python3
"""Bounded common-state adapter for existing proposal services.

This post-probe adapter does not rerun a prospective search or change the
frozen pre-probe. It proves only that unlike service outputs can be retained
under one typed investigation state without importing their authority.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json

from mechanism_discovery import append_service_report
from theory245_sketch_v3 import Constructor
from theory248_search import CHARTS, RULES, SEEDS
from theory218_spectral import build as spectral_build
from theory241_common import ROOT, file_digest, load, seal, valid_digest, write_json


def _report(identifier, service, source_digest, scope, candidates=(), partials=(),
            rejections=(), spent=None, authority="proposal-only"):
    return {"id": identifier, "service": service,
            "source_digest": source_digest, "scope": scope,
            "candidates": list(candidates), "partials": list(partials),
            "rejections": list(rejections), "spent": spent or {},
            "authority": authority}


def build(write=False):
    frozen = load("theory250-frozen-questions.json")
    preprobe = load("theory250-preprobe.json")
    assert valid_digest(preprobe)
    states = {row["id"]: row for row in frozen["problems"]}
    proposal_rows = {row["problem_id"]: row for row in preprobe["results"]}
    evidence = []

    # Retrieval is the frozen V3 memory arm; unlike addresses are observations,
    # not constructions. It covered two of the five pre-probe questions.
    for result, sid in zip(preprobe["current_retrieval_arm"],
                           ("T250-HODGE-NEW-ORBIT", "T250-LIE-FOLD-TRANSFER")):
        identifiers = [list(x) for x in result["strict_ids"] + result["multi_input_ids"]]
        identifiers += [[x] for x in result["horn_ids"]]
        report = _report("memory-"+sid, "atlas-retrieval", result["driver_digest"],
                         "frozen V3 atlas addresses for "+sid, identifiers,
                         rejections=[{"kind": "slice-cap", "count": result["coarse_selection"]["omitted_matching_rows_across_slices"],
                                      "not_unique_records": True}],
                         spent={"queries": 1, "slices": len(result["coarse_selection"]["slices"]),
                                "truncated_slices": result["coarse_selection"]["truncated_slices"]},
                         authority="retrieval-only")
        states[sid] = append_service_report(states[sid], report)
        evidence.append({"state_id": sid, "service": "atlas-retrieval", "report_id": report["id"]})

    # The older Theory248 blind relative construction is an explicit historical
    # control, not an answer to the new-orbit Hodge question.
    constructor = Constructor([SEEDS["fixed-residual"]], RULES,
                              CHARTS[0].certified_guards)
    routes = constructor.solve(CHARTS[0].target)
    if routes or constructor.overflow_pruned_count != 1:
        raise AssertionError("Theory248 overflow control changed")
    sid = "T250-HODGE-NEW-ORBIT"
    sketch = _report("sketch-relative-control", "construction-sketch",
                     file_digest("apoly/theory248_search.py"),
                     "historical selected-class relative chart; different from new-orbit question",
                     candidates=[], partials=constructor.overflow_partials,
                     rejections=constructor.rejections,
                     spent={"constructor_calls": constructor.calls,
                            "overflow_pruned": constructor.overflow_pruned_count},
                     authority="proposal-only")
    states[sid] = append_service_report(states[sid], sketch)
    evidence.append({"state_id": sid, "service": "construction-sketch", "report_id": sketch["id"]})

    # Contract and abductive arms share the frozen state, but retain their
    # distinct proposal IDs and missing-role debt.
    for sid, row in proposal_rows.items():
        strict = row["strict"]
        contract_report = _report("contracts-"+sid, "contract-proposal",
                                  preprobe["library_digest"], "frozen reviewed-contract arm",
                                  candidates=[x["id"] for x in strict["portfolio"]],
                                  rejections=strict["rejections"],
                                  spent={"reviewed_contracts": strict["visibility"]["reviewed_contracts"],
                                         "bounded_checker_calls": sum("local_check" in x for x in strict["portfolio"]),
                                         "portfolio_slots": row["budget"]["portfolio"]})
        states[sid] = append_service_report(states[sid], contract_report)
        evidence.append({"state_id": sid, "service": "contract-proposal", "report_id": contract_report["id"]})
        extra = [x for x in row["abductive"]["portfolio"]
                 if x["id"] not in {y["id"] for y in strict["portfolio"]}]
        abductive = _report("abduction-"+sid, "abductive-question",
                            preprobe["library_digest"], "proposal-only missing-role/missing-relation arm",
                            candidates=[{"id": x["id"], "missing_roles": x["missing_roles"],
                                         "type_debt": x["type_debt"]} for x in extra],
                            rejections=row["abductive"]["rejections"],
                            spent={"reviewed_contracts": row["abductive"]["visibility"]["reviewed_contracts"],
                                   "extra_questions": len(extra)})
        states[sid] = append_service_report(states[sid], abductive)
        evidence.append({"state_id": sid, "service": "abductive-question", "report_id": abductive["id"]})

    # Existing spectral receiver independently reconstructs the finite A/B
    # observer separation; it must not be promoted to an infinite spectrum.
    panel, spectrum = spectral_build(False)
    if panel["failures"] or not spectrum["hostile_pair"]["different_first_moment"]:
        raise AssertionError("finite spectral control changed")
    sid = "T250-SPECTRAL-COLLISION-CONTROL"
    spectral = _report("spectral-finite-refinement", "spectral-refinement",
                       spectrum["digest"], "existing Theory218 finite atomic A/B receiver",
                       candidates=[{"observer": "first-positive-moment",
                                    "values": [packet["power_moments"]["1"] for packet in spectrum["packets"]]}],
                       rejections=[{"scope": "native infinite-cover spectrum not constructed"}],
                       spent={"finite_receiver_checks": panel["check_count"]},
                       authority="bounded-finite-check")
    states[sid] = append_service_report(states[sid], spectral)
    evidence.append({"state_id": sid, "service": "spectral-refinement", "report_id": spectral["id"]})

    counts = Counter(item["service"] for item in evidence)
    result = seal({
        "schema": "Theory250-common-state-service-bridge-v1",
        "preprobe_digest": preprobe["digest"],
        "frozen_question_sha256": file_digest("theory250-frozen-questions.json"),
        "sketch_source_sha256": file_digest("apoly/theory248_search.py"),
        "spectral_source_sha256": file_digest("apoly/theory218_spectral.py"),
        "states": list(states.values()), "reports": evidence,
        "service_counts": dict(counts),
        "checks": {
            "five_states_preserved": len(states) == 5,
            "historical_sketch_is_diagnostic_only": len(sketch["partials"]) == 1 and
                sketch["authority"] == "proposal-only",
            "finite_spectral_independent": spectral["candidates"][0]["values"] == ["7/3", "5/3"],
            "all_services_nonpromoting": all(report["authority"] in
                {"proposal-only", "retrieval-only", "bounded-finite-check"}
                for state in states.values() for report in state["service_reports"]),
            "no_state_fact_mutated_by_service": all(state["events"] == [] and state["branches"] == []
                for state in states.values()),
        },
        "authority": "common typed research-state retention only; no theorem authority transport",
        "automatic_promotions": 0,
    })
    if not all(result["checks"].values()):
        raise AssertionError([key for key, value in result["checks"].items() if not value])
    if write:
        write_json(ROOT / "theory250-service-bridge.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print(json.dumps({"digest": row["digest"], "states": len(row["states"]),
                      "reports": len(row["reports"]), "checks": row["checks"]}, indent=2))
