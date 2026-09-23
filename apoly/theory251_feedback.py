#!/usr/bin/env python3
"""One source/math-adjudicated feedback round per frozen Theory251 case."""
from __future__ import annotations

from copy import deepcopy
import json

from mechanism_discovery import append_service_report, digest, validate_state
from mechanism_runtime import contract_adapter, feedback_round
from mechanism_services import (
    atlas_v3_adapter, meta_grammar_adapter, sketch_adapter,
    spectral_finite_adapter,
)
from theory241_common import ROOT, file_digest, seal, write_json
from theory251_baseline import bounded_sketch_receiver


def load(path):
    return json.loads((ROOT / path).read_text())


def build(write=False):
    frozen = load("theory251-freeze.json")
    plan = load("theory251-search-plan.json")
    questions = load("theory251-frozen-questions.json")
    preprobe = load("theory251-preprobe.json")
    packet = load("theory251-probe-events.json")
    library = load("theory251-techniques.json")["contracts"]
    assert packet["preprobe_digest"] == preprobe["digest"]
    cases = {case["id"]: case for case in questions["cases"]}
    previous = {case["case_id"]: case for case in preprobe["cases"]}
    rows = []
    for event in packet["events"]:
        case = cases[next(cid for cid, item in cases.items()
                          if item["state"]["id"] == event["state_id"])]
        prior = previous[case["id"]]["arms"]["C-abductive-partials"]
        state = deepcopy(case["state"])
        for report in prior["reports"]:
            state = append_service_report(state, report)
        assert digest(state) == prior["state_digest"]
        first = {"state": state, "portfolio": prior["portfolio"],
                 "round_id": prior["round_id"]}
        cap = plan["first_pass_family_review_limit"]
        adapters = [
            atlas_v3_adapter(ROOT, frozen["atlas_manifest"],
                             plan["retrieval_queries"][case["id"]]),
            contract_adapter(library, limit=cap),
            contract_adapter(library, abductive=True, limit=cap),
            sketch_adapter(file_digest("apoly/theory245_sketch_v3.py"),
                           bounded_sketch_receiver),
            spectral_finite_adapter(file_digest("apoly/mechanism_services.py")),
            meta_grammar_adapter(file_digest("apoly/theory250_library.py")),
        ]
        result = feedback_round(first, event, adapters,
                                round_id=f"{case['id']}:D", portfolio_limit=cap,
                                protected_lineages=plan["protected_review_lineages"])
        validate_state(result["state"])
        rows.append({"case_id": case["id"], "event_id": event["id"],
                     "changed_fields": result["changed_fields"],
                     "skipped_services": result["skipped_services"],
                     "reports": result["reports"],
                     "portfolio": result["portfolio"],
                     "candidate_count": result["candidate_count"],
                     "state_digest": digest(result["state"]),
                     "new_maps": result["state"].get("maps", {}),
                     "guards": result["state"]["guards"]})
    receipt = seal({"schema": "Theory251-one-feedback-round-v1",
                    "preprobe_digest": preprobe["digest"],
                    "events_sha256": file_digest("theory251-probe-events.json"),
                    "cases": rows,
                    "origin_guard": "only the W33 finite packet is a new exact local result; it was manually constructed, not attributed to generic cospan search",
                    "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory251-feedback.json", receipt)
    return receipt


if __name__ == "__main__":
    result = build(True)
    print({"digest": result["digest"],
           "cases": [(x["case_id"], x["candidate_count"], x["changed_fields"])
                     for x in result["cases"]]})
