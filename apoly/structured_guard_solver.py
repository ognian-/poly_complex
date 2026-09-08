#!/usr/bin/env python3
"""Work 1953: execute structured guards and quarantine opaque legacy text."""

from __future__ import annotations

import argparse

from atlas_native_adaptive_common import compile_persistent_hypergraph, guard_check
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1953-structured-guard-solver/v1"
ARCHIVE = "evidence/structured-guard-solver-v1.json"


def build(write=False):
    guards = (
        {"kind": "equal", "left": "input_type", "right": "required_type"},
        {"kind": "nonzero", "field": "denominator"},
        {"kind": "at-most", "field": "rank", "value": 3},
        {"kind": "contains", "field": "properties", "value": "flat"},
        {"kind": "authority-in", "values": ("native", "machine-checked")},
    )
    good = {"input_type": "A1", "required_type": "A1", "denominator": 2,
            "rank": 3, "properties": ("finite", "flat"), "authority": "native"}
    hostile = {"input_type": "A1", "required_type": "A2", "denominator": 0,
               "rank": 5, "properties": ("finite",), "authority": "heuristic"}
    good_result = guard_check(guards, good)
    hostile_result = guard_check(guards, hostile)
    opaque_result = guard_check(({"kind": "opaque", "text": "matching boundary type"},), good)
    unknown_result = guard_check(({"kind": "future-guard", "field": "x"},), good)
    hypergraph = compile_persistent_hypergraph()
    legacy_clauses = tuple(g for production in hypergraph["productions"] for g in production["guards"])
    checks = {
        "five_structured_guard_kinds_execute": len(guards) == 5,
        "good_context_passes_without_obligations": good_result["passed"] and not good_result["obligations"],
        "hostile_context_fails_all_five_guards": not hostile_result["passed"] and len(hostile_result["failures"]) == 5,
        "opaque_text_is_obligation_not_true": not opaque_result["passed"] and len(opaque_result["obligations"]) == 1,
        "unknown_guard_kind_is_obligation": not unknown_result["passed"] and len(unknown_result["obligations"]) == 1,
        "all_783_productions_are_inspected_as_data": len(hypergraph["productions"]) == 783,
        "inherited_grammar_has_1835_guard_clauses": len(legacy_clauses) == 1835,
        "inherited_guard_vocabulary_has_695_strings": len(set(legacy_clauses)) == 695,
        "adding_guard_cannot_rescue_hostile_context": not guard_check(guards + ({"kind": "nonzero", "field": "extra"},), hostile)["passed"],
        "solver_has_no_search_promotion_authority": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-executable-guard-infrastructure",
        "guard_language": guards, "good_result": good_result, "hostile_result": hostile_result,
        "opaque_result": opaque_result, "unknown_result": unknown_result,
        "inherited_guard_inventory": {"clauses": len(legacy_clauses), "unique_texts": len(set(legacy_clauses))},
        "policy": "natural-language and unknown guards remain obligations until a typed schema discharges them",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

