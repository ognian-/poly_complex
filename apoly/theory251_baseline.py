#!/usr/bin/env python3
"""Execute sealed Theory251 search arms without automatic claim promotion.

The preprobe phase writes actual service outputs before the mathematical
review. Feedback is separate: its ProbeOutcome must cite the preprobe card.
"""
from __future__ import annotations

from copy import deepcopy
from pathlib import Path
import json

from mechanism_discovery import digest, validate_library, validate_state
from mechanism_evaluation import blind_review_card, verify_freeze
from mechanism_runtime import contract_adapter, run_round
from mechanism_services import (
    atlas_v3_adapter, meta_grammar_adapter, sketch_adapter,
    spectral_finite_adapter,
)
from theory241_common import ROOT, file_digest, seal, write_json


def load(path):
    return json.loads((ROOT / path).read_text())


def bounded_sketch_receiver(state):
    """Ask the existing V3 grammar whether it even has the requested sort.

    An unrelated Hodge rule is never applied by matching merely a word in a
    question. An absent port is a typed no-path for this grammar version.
    """
    from theory245_sketch_v3 import RULES, sort_of
    supplied = {obj["sort"] for obj in state["objects"].values()}
    outputs = {sort_of(rule.output) for rule in RULES}
    visible = sorted(supplied & outputs)
    if not visible:
        return {"candidates": [], "partials": [],
                "rejections": [{"reason": "no-requested-output-sort-in-bounded-v3-grammar",
                                "supplied_sorts": sorted(supplied),
                                "grammar_output_sorts": sorted(outputs)}],
                "spent": {"rules_inspected": len(RULES), "checker_calls": 0},
                "visibility": {"output_sort_overlap": 0}}
    return {"candidates": [],
            "partials": [{"reason": "sort-overlap-only; guarded seed/receiver binding not supplied",
                          "overlap": visible}],
            "rejections": [],
            "spent": {"rules_inspected": len(RULES), "checker_calls": 0},
            "visibility": {"output_sort_overlap": len(visible)}}


def compact_round(result):
    return {"round_id": result["round_id"], "portfolio": result["portfolio"],
            "candidate_count": result["candidate_count"],
            "candidate_families": result["candidate_families"],
            "reports": result["reports"], "services": result["services"],
            "derivations": result["derivations"],
            "state_digest": digest(result["state"]),
            "automatic_promotions": result["automatic_promotions"]}


def preprobe(write=False):
    frozen = load("theory251-freeze.json")
    verify_freeze(ROOT, frozen)
    questions = load("theory251-frozen-questions.json")
    plan = load("theory251-search-plan.json")
    library = load("theory251-techniques.json")
    contracts = library["contracts"]
    assert validate_library(contracts, ROOT)["digest"] == library["audit"]["digest"]
    assert set(plan["retrieval_queries"]) == {case["id"] for case in questions["cases"]}
    cases = []
    for case in questions["cases"]:
        state = deepcopy(case["state"])
        validate_state(state)
        cap = plan["first_pass_family_review_limit"]
        retrieval = atlas_v3_adapter(ROOT, frozen["atlas_manifest"],
                                     plan["retrieval_queries"][case["id"]])
        a = run_round(state, [retrieval], round_id=f"{case['id']}:A",
                      portfolio_limit=cap)
        b = run_round(state, [contract_adapter(contracts, limit=cap)],
                      round_id=f"{case['id']}:B", portfolio_limit=cap,
                      protected_lineages=plan["protected_review_lineages"])
        c = run_round(state, [
            contract_adapter(contracts, abductive=True, limit=cap),
            sketch_adapter(file_digest("apoly/theory245_sketch_v3.py"),
                           bounded_sketch_receiver),
            spectral_finite_adapter(file_digest("apoly/mechanism_services.py")),
            meta_grammar_adapter(file_digest("apoly/theory250_library.py")),
        ], round_id=f"{case['id']}:C", portfolio_limit=cap,
            protected_lineages=plan["protected_review_lineages"])
        arm_rounds = {"A-memory-reading": a, "B-reviewed-mechanisms": b,
                      "C-abductive-partials": c}
        cards = [blind_review_card(case, candidate)
                 for arm, result in arm_rounds.items()
                 for candidate in result["portfolio"]]
        cases.append({"case_id": case["id"],
                      "arms": {arm: compact_round(result)
                               for arm, result in arm_rounds.items()},
                      "blinded_cards": cards,
                      "card_crosswalk_sealed_for_review": [
                          {"card_id": blind_review_card(case, candidate)["card_id"],
                           "arm": arm, "candidate_id": candidate["id"]}
                          for arm, result in arm_rounds.items()
                          for candidate in result["portfolio"]]})
    result = seal({
        "schema": "Theory251-three-arm-preprobe-v1",
        "baseline_freeze_digest": frozen["digest"],
        "question_sha256": file_digest("theory251-frozen-questions.json"),
        "search_plan_sha256": file_digest("theory251-search-plan.json"),
        "runner_sha256": file_digest("apoly/theory251_baseline.py"),
        "library_digest": library["audit"]["digest"],
        "cases": cases,
        "chronology": "all A/B/C proposals sealed before receiver-local adjudication or D feedback",
        "authority": "retrieval/proposal/typed no-path only",
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory251-preprobe.json", result)
    return result


if __name__ == "__main__":
    receipt = preprobe(write=True)
    print({"digest": receipt["digest"],
           "cases": [{"id": row["case_id"],
                      "counts": {arm: data["candidate_count"]
                                 for arm, data in row["arms"].items()}}
                     for row in receipt["cases"]]})
