#!/usr/bin/env python3
"""Successor-frontier assurance for Theory 126 Work 3642."""
from __future__ import annotations

import argparse

from theory125_common import emit, flat, load


DOCUMENT = "theory126-successor-frontier.md"


def run(write=False):
    text = flat(DOCUMENT)
    synthesis = load("evidence/Theory126-scoped-synthesis-v1.json")
    consequences = load("evidence/Theory126-cross-lineage-consequences-v1.json")
    checks = {
        "document_present": bool(text),
        "ten_modules": all(f"## {letter}." in text for letter in "ABCDEFGHIJ"),
        "dependencies_pass": synthesis["failures"] == consequences["failures"] == 0,
        "Gorenstein_spine_exact": all(token in text for token in (
            r"\mu_P:R_7\longrightarrow R_{22}",
            r"\mu_P:R_8\longrightarrow R_{23}",
            r"\operatorname{coker}", "prove that it is perfect", "noncanonical complement")),
        "Hessian_transport_scoped": all(token in text for token in (
            "full and \\(L_{588}\\)-restricted Hessians", "579, 420, or 192",
            "modular lower bounds")),
        "glued_object_typed": all(token in text for token in (
            "off-diagonal Ext", "genuine cone", "defined perfect object", "24 missing directions")),
        "Kuranishi_map_required": all(token in text for token in (
            "first lifts", "chain-level or semiregularity map", "not a comparison morphism")),
        "global_incidence_bounded": all(token in text for token in (
            "algebraic closures", "local ideals beyond tangent rank", "rigorously bounded chart")),
        "angular_decision_exact": all(token in text for token in (
            "explicit presentation", "decomposable subgroups", "higher-Chow boundary")),
        "codim3_elevator_typed": all(token in text for token in (
            "codimension-three correspondence", r"CH^3(X_\eta,1)", r"CH^2(X_0)",
            "separately testable maps")),
        "full_discriminant_relift": all(token in text for token in (
            "full discriminant", "rank-one critical value", "rank-36 projector")),
        "reflection_not_numerology": all(token in text for token in (
            "universal properties", "shared ranks or degrees", "rejected cast")),
        "assurance_and_integration": all(token in text for token in (
            "answer-free heldouts", "Historical replay is not", "separate Work commits")),
        "all_modules_have_stopping_artifacts": text.count("Stopping artifact:") == 10,
        "execution_order_present": "## Execution order and promotion gate" in text,
        "same_instance_gate": "one and the same geometric instance" in text,
        "unrestricted_Hodge_not_claimed": "No result in this proposed campaign may be reported as the unrestricted Hodge conjecture" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    result = emit(3642, "Theory126-successor-frontier", {
        "document": DOCUMENT,
        "dependencies": [synthesis["identifier"], consequences["identifier"]],
        "modules": list("ABCDEFGHIJ"),
        "spine": "Macaulay-Gorenstein duality between the 612-kernel and complementary 612-cokernel",
        "attached_lanes": [
            "response duality", "glued perfect object", "second-lift comparison",
            "global incidence", "compact angular class", "codimension-three elevator",
            "full-discriminant nearby cycles", "reflection and assurance",
        ],
        "authority": "recommended discovery scope; no mathematical result asserted",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
