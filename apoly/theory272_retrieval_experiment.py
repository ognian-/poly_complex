"""Frozen six-question, equal-display-budget reading comparison; no writes."""
import ast
import json
from pathlib import Path
import resource
import sys
import time

from theory257_adjudication import ROOT, file_sha
from theory271_live_search_current import AtlasObjectBoundSearch, CURRENT
from theory272_retrieval import LIBRARY, ReceiverPortfolio, shared_global_pool, validate_selected_sources

FREEZE = "theory272-retrieval-freeze.json"
QUESTIONS = "theory272-independent-questions.json"
SCOPES = ["solid-module-comparison", "higher-chow-localization", "mellin-residue-contour",
          "ordinary-AC-ordered-relators", "finite-equivariant-graph-chains", "counterfactual-response-observer"]


def code_pins():
    pending = [Path(__file__).resolve(), ROOT / "apoly/theory272_retrieval.py", ROOT / "apoly/test_theory272_retrieval.py"]
    seen = {}
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        seen[path] = file_sha(path)
        for node in ast.walk(ast.parse(path.read_bytes())):
            names = ([node.module] if isinstance(node, ast.ImportFrom) and node.module else
                     [a.name for a in node.names] if isinstance(node, ast.Import) else [])
            for name in names:
                candidate = ROOT / "apoly" / (name.split(".")[0] + ".py")
                if candidate.is_file():
                    pending.append(candidate)
    return {str(p.relative_to(ROOT)): h for p, h in seen.items()}


def freeze():
    library = ReceiverPortfolio()
    questions = json.loads((ROOT / QUESTIONS).read_text())["questions"]
    if len(questions) != 6:
        raise ValueError("exactly six independently authored questions required")
    rows = []
    for q, scope in zip(questions, SCOPES):
        adjacent = scope in {"finite-equivariant-graph-chains", "counterfactual-response-observer"}
        rows.append({**q, "reading_scope": scope,
                     "scope_relation": "adjacent source-reading family; native receiver adapter still missing" if adjacent else "named source-reading family, not a native sort"})
    pins = {**code_pins(), **library.pins,
            **{p: file_sha(ROOT / p) for p in [*CURRENT.values(), QUESTIONS, "theory272-reading-library.md"]}}
    return {
        "schema": "Theory272RetrievalFreeze-v1", "baseline_commit": "a436032b688980c514780ae6f0e5e21968ab7c75",
        "questions": rows, "config": CURRENT, "pins": pins, "budget_per_arm": 8,
        "global_pool_policy": "one existing metadata64 plus reviewed-role64 pool, shared verbatim by both arms per question",
        "baseline": "unchanged Theory271 ReceiverPortfolio,63cards; selected source files checked as in current facade",
        "candidate": "Theory272 ReceiverPortfolio,75cards and30reviewed result-family aliases",
        "instance_policy": "one current Theory271 backend and one global index pair; no second huge index or parallel index build",
        "question_author_exposure": "independent author froze questions before seeing new implementation/results",
        "curator_exposure": "questions and mathematical frontier known during12card/alias curation; no experiment results yet",
        "not_a_blind_holdout": True, "not_equal_human_curation_budget": True,
        "same_parent_global_data": True, "automatic_promotions": 0,
        "native_bindings": 0, "native_checker_calls": 0, "usefulness_labels": "not assigned by runner",
    }


def verify_frozen(packet):
    if packet["config"] != CURRENT or packet["budget_per_arm"] != 8 or packet["automatic_promotions"] != 0:
        raise ValueError("frozen receiver or budget changed")
    for path, expected in packet["pins"].items():
        if file_sha(ROOT / path) != expected:
            raise ValueError("frozen dependency changed: " + path)


def run():
    frozen = json.loads((ROOT / FREEZE).read_text())
    verify_frozen(frozen)
    began = time.perf_counter()
    backend = AtlasObjectBoundSearch(config=frozen["config"], use_catalogue=False)
    new = ReceiverPortfolio()
    rows = []
    try:
        source = backend.source  # exactly one global materialization
        global_initialized_seconds = time.perf_counter() - began
        for q in frozen["questions"]:
            backend.verify(); new.verify()
            started = time.perf_counter()
            pool, counts = shared_global_pool(source, q["question"])
            pool_seconds = time.perf_counter() - started
            started = time.perf_counter()
            old_result = backend.reading.select(q["question"], q["reading_scope"], pool, 8)
            old_result["selected_source_pins"] = validate_selected_sources(old_result)
            old_result["selected_sources_checked_at_issuance"] = True
            old_seconds = time.perf_counter() - started
            started = time.perf_counter()
            new_result = new.select(q["question"], q["reading_scope"], pool, 8)
            new_seconds = time.perf_counter() - started
            rows.append({"id": q["question_id"], "question": q["question"], "reading_scope": q["reading_scope"],
                         "scope_relation": q["scope_relation"], "global_pool_counts": counts,
                         "shared_global_pool": pool, "baseline": old_result, "candidate": new_result,
                         "timing_seconds": {"shared_pool": pool_seconds, "baseline_selection": old_seconds, "candidate_selection": new_seconds}})
        verify_frozen(frozen)
        return {"schema": "Theory272RetrievalRun-v1", "freeze_sha256": file_sha(ROOT / FREEZE),
                "rows": rows, "config": frozen["config"], "global_index_instances": 1,
                "global_initialization_seconds": global_initialized_seconds,
                "elapsed_seconds": time.perf_counter() - began,
                "maxrss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                "displayed_cards": {"baseline": sum(len(r["baseline"]["portfolio"]) for r in rows),
                                    "candidate": sum(len(r["candidate"]["portfolio"]) for r in rows)},
                "automatic_promotions": 0, "native_bindings": 0, "native_checker_calls": 0,
                "authoritative_usefulness_labels": False, "independent_source_adjudication_pending": True,
                "scope": "one prospective curated-library comparison; not blind generalization or equal curation cost"}
    finally:
        backend.close()


if __name__ == "__main__":
    if sys.argv[1:] == ["freeze"]:
        result = freeze()
    elif not sys.argv[1:]:
        result = run()
    else:
        raise SystemExit("usage: theory272_retrieval_experiment.py [freeze]")
    print(json.dumps(result, indent=2, sort_keys=True))
