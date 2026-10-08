"""Frozen prospective source-card portfolio experiment, no constructors.

The registry-to-TextIndex projection is the source-role arm of
theory260_search.ConfiguredQuestionSearch. We deliberately do not instantiate
its metadata index, lowerer, planner, executor, or later live bindings.
"""
from __future__ import annotations

import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
from time import perf_counter

from theory258_search import TextIndex
from theory258_lowering import NORMAL, STOP, tokens


ROOT = Path(__file__).resolve().parents[1]
QUESTION_FREEZE = "theory266-retrieval-freeze.json"
IMPLEMENTATION = "apoly/theory266_retrieval.py"
POLICY = {
    "version": "preserve-top2-two-strict-novelty-slots-v1",
    "source_family_surrogate": (
        "First case-sensitive theory([0-9]+) in source.path gives theory-release-N; "
        "otherwise use the source path's parent directory (root when empty). "
        "This is a publication-origin surrogate, not a mathematical lineage."
    ),
    "role_surrogate": "Exact relation_role string already present in the frozen registry; no semantic reclassification.",
    "baseline": "First four of the same TextIndex(concepts=True) top64 candidates.",
    "intervention": (
        "Keep the first two candidates in order. For each remaining slot, scan "
        "the same top64 in baseline order and take the first unselected candidate "
        "whose source-family surrogate AND role are both absent from the selected "
        "portfolio. If none qualifies, fill from the first unselected candidate "
        "in baseline order. Stop at four or pool exhaustion. No changed scores."
    ),
    "candidate_pool_cap": 64,
    "review_cap_per_arm": 4,
    "preserved_baseline_prefix": 2,
    "maximum_novelty_slots": 2,
    "manual_outcomes_do_not_affect_ranking": True,
    "automatic_promotions": 0,
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def file_sha(relative):
    return sha256((ROOT / relative).read_bytes()).hexdigest()


def source_family(card):
    path = card["source"]["path"]
    match = re.search(r"theory([0-9]+)", path)
    if match:
        return "theory-release-" + str(int(match.group(1)))
    return "source-directory-" + (str(Path(path).parent) or ".")


def portfolio(pool):
    if type(pool) is not list or len(pool) > 64:
        raise ValueError("one literal pool of at most 64 candidates required")
    if len({card["id"] for card in pool}) != len(pool):
        raise ValueError("duplicate candidate ID")
    selected = list(pool[:2])
    trace = [{"slot": i + 1, "selected_id": card["id"], "reason": "preserved baseline prefix"}
             for i, card in enumerate(selected)]
    while len(selected) < min(4, len(pool)):
        ids = {card["id"] for card in selected}
        families = {source_family(card) for card in selected}
        roles = {card["relation_role"] for card in selected}
        inspected = []
        chosen = None
        for rank, card in enumerate(pool, start=1):
            reasons = []
            if card["id"] in ids:
                reasons.append("already selected")
            if source_family(card) in families:
                reasons.append("source-family surrogate represented")
            if card["relation_role"] in roles:
                reasons.append("role surrogate represented")
            inspected.append({"candidate_id": card["id"], "baseline_rank": rank,
                              "ineligible_reasons": reasons})
            if not reasons:
                chosen = card
                break
        fallback = chosen is None
        if fallback:
            chosen = next(card for card in pool if card["id"] not in ids)
        trace.append({"slot": len(selected) + 1, "selected_id": chosen["id"],
                      "reason": "baseline-order fallback; strict novelty unavailable" if fallback else "new source-family AND new role",
                      "source_family_surrogate": source_family(chosen),
                      "role_surrogate": chosen["relation_role"], "inspected": inspected})
        selected.append(chosen)
    return selected, trace


def synthetic_checks():
    def card(i, family, role):
        return {"id": str(i), "source": {"path": "atlas-deltas/theory" + str(family) + "/nodes.jsonl"},
                "relation_role": role}
    pool = [card(1, 1, "a"), card(2, 1, "a"), card(3, 1, "b"),
            card(4, 2, "a"), card(5, 2, "b"), card(6, 3, "c")]
    selected, _ = portfolio(pool)
    if [x["id"] for x in selected] != ["1", "2", "5", "6"]:
        raise AssertionError("strict novelty rule changed")
    selected, trace = portfolio(pool[:4])
    if [x["id"] for x in selected] != ["1", "2", "3", "4"]:
        raise AssertionError("baseline fallback rule changed")
    if not all("fallback" in x["reason"] for x in trace[2:]):
        raise AssertionError("fallback not disclosed")
    if portfolio([]) != ([], []):
        raise AssertionError("empty pool must abstain")
    return {"strict_dual_novelty": True, "preserved_top2": True,
            "fallback_disclosed": True, "empty_pool_abstains": True,
            "actual_frozen_questions_executed": False}


def make_freeze():
    questions = json.loads((ROOT / QUESTION_FREEZE).read_text())
    if questions["candidate_pool_cap"] != 64 or questions["review_cap_per_arm"] != 4:
        raise ValueError("prospective question budget changed")
    sources = list(questions["snapshot"].values())
    dependencies = [IMPLEMENTATION, "apoly/theory258_search.py", "apoly/theory258_lowering.py",
                    "apoly/theory260_search.py", QUESTION_FREEZE, *sources]
    return {"schema": "Theory266ProspectiveRetrievalImplementationFreeze-v1",
            "question_freeze": QUESTION_FREEZE,
            "question_freeze_sha256": file_sha(QUESTION_FREEZE),
            "implementation_sha256": file_sha(IMPLEMENTATION),
            "policy": POLICY, "policy_sha256": digest(POLICY),
            "snapshot": questions["snapshot"],
            "pins": {path: file_sha(path) for path in dependencies},
            "tokenizer": {"STOP": sorted(STOP), "NORMAL": NORMAL,
                          "state_sha256": digest({"STOP": sorted(STOP), "NORMAL": NORMAL})},
            "index_projection": "Exact reviewed source-role fields used by ConfiguredQuestionSearch; TextIndex concepts=True; metadata and construction channels not instantiated.",
            "synthetic_rule_checks": synthetic_checks(),
            "frozen_before_actual_questions": True,
            "implementation_exposure": "Author read prospective questions and registry schema/aggregate role counts; no actual question query or portfolio had run before this freeze.",
            "automatic_promotions": 0}


def verify_freeze(frozen):
    if frozen["policy"] != POLICY or frozen["policy_sha256"] != digest(POLICY):
        raise ValueError("portfolio policy changed since freeze")
    for path, pinned in frozen["pins"].items():
        if file_sha(path) != pinned:
            raise ValueError("frozen dependency changed: " + path)
    if frozen["tokenizer"]["state_sha256"] != digest({"STOP": sorted(STOP), "NORMAL": NORMAL}):
        raise ValueError("tokenizer state changed since freeze")


def role_rows(registry):
    with gzip.open(ROOT / registry, "rt") as stream:
        for line in stream:
            row = json.loads(line)
            yield {"id": row["id"], "collection": row["collection"],
                   "text": row["operative_claim"], "source": row["source_ref"],
                   "relation_role": row["relation_role"], "retained_debt": row["retained_debt"],
                   "authority": row["authority"]}


def run(freeze_path):
    frozen = json.loads((ROOT / freeze_path).read_text())
    verify_freeze(frozen)
    questions = json.loads((ROOT / QUESTION_FREEZE).read_text())
    started = perf_counter()
    index = TextIndex(role_rows(frozen["snapshot"]["registry"]), concepts=True)
    initialization = perf_counter() - started
    outputs = []
    source_digests = {}
    for request in questions["questions"]:
        query_start = perf_counter()
        raw = index.search(request["question"], limit=64)
        pool = raw["portfolio"]
        for rank, card in enumerate(pool, start=1):
            card["baseline_rank"] = rank
            card["source_family_surrogate"] = source_family(card)
            source_path = card["source"]["path"]
            if source_path not in source_digests:
                source_digests[source_path] = file_sha(source_path)
            card["source_digest_matches_registry"] = source_digests[source_path] == card["source"]["sha256"]
        baseline = pool[:4]
        intervention, trace = portfolio(pool)
        if [x["id"] for x in baseline[:2]] != [x["id"] for x in intervention[:2]]:
            raise AssertionError("preserved-prefix invariant failed")
        def arm(cards):
            return {"selected_ids": [x["id"] for x in cards],
                    "selected_baseline_ranks": [x["baseline_rank"] for x in cards],
                    "source_family_surrogates": [source_family(x) for x in cards],
                    "role_surrogates": [x["relation_role"] for x in cards],
                    "displayed_cards": len(cards), "review_cap": 4,
                    "abstained": not cards, "automatic_promotions": 0}
        outputs.append({"id": request["id"], "question": request["question"],
                        "hostile": request.get("hostile", False),
                        "query_terms": sorted(tokens(request["question"], concepts=True)),
                        "same_candidate_pool": pool, "candidate_pool_sha256": digest(pool),
                        "retrieval_before_pool_cap": raw["before_cap"],
                        "lost_to_candidate_pool_cap": raw["lost_to_cap"],
                        "baseline": arm(baseline), "intervention": arm(intervention),
                        "intervention_selection_trace": trace,
                        "source_cards_are_executable": False,
                        "elapsed_seconds": perf_counter() - query_start})
    verify_freeze(frozen)
    total_cards = {arm: sum(len(row[arm]["selected_ids"]) for row in outputs)
                   for arm in ("baseline", "intervention")}
    return {"schema": "Theory266ProspectiveRetrievalRun-v1",
            "implementation_freeze": freeze_path, "implementation_freeze_sha256": file_sha(freeze_path),
            "question_freeze_sha256": file_sha(QUESTION_FREEZE),
            "implementation_sha256": file_sha(IMPLEMENTATION), "policy_sha256": digest(POLICY),
            "pins": frozen["pins"], "indexed_records": len(index.rows),
            "initialization_seconds": initialization, "questions": outputs,
            "source_file_digest_checks": source_digests,
            "all_pool_source_digests_match": all(card["source_digest_matches_registry"]
                                                for row in outputs for card in row["same_candidate_pool"]),
            "counts": {"questions": len(outputs), "candidate_pool_cap_per_question": 64,
                       "review_cap_per_arm_per_question": 4, "displayed_cards": total_cards,
                       "retained_candidate_cards": sum(len(row["same_candidate_pool"]) for row in outputs),
                       "changed_portfolios": sum(row["baseline"]["selected_ids"] != row["intervention"]["selected_ids"] for row in outputs),
                       "manual_outcomes": "not assigned by ranking code"},
            "no_constructor_invocations": True, "automatic_promotions": 0,
            "source_files_are_mathematical_lineages": False,
            "effective_independent_mathematical_families_inferred": False,
            "authority": "prospective equal-card-cap source retrieval only; manual source-card usefulness review separate"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--freeze", action="store_true")
    group.add_argument("--run", metavar="IMPLEMENTATION_FREEZE_JSON")
    args = parser.parse_args()
    result = make_freeze() if args.freeze else run(args.run)
    print(json.dumps(result, indent=2, sort_keys=True))
