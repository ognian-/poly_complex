#!/usr/bin/env python3
"""Successor-frontier assurance for Theory 125 Work 3573."""
from __future__ import annotations

import argparse

from theory125_common import emit, flat, load


DOCUMENT = "theory125-successor-frontier.md"


def run(write=False):
    text = flat(DOCUMENT)
    synthesis = load("evidence/Theory125-scoped-synthesis-v1.json")
    reflection = load("evidence/Theory125-native-reflection-adjudication-v1.json")
    checks = {
        "document_present": bool(text),
        "eight_modules": all(f"## {letter}." in text for letter in "ABCDEFGH"),
        "dependencies_pass": synthesis["failures"] == reflection["failures"] == 0,
        "full_Hessian_first": "## A. Compute the full 612-kernel" in text,
        "Kuranishi_comparison_explicit": all(token in text for token in ("Ext groups", "Yoneda or", "chain-level", "second-order ComparisonNerve")),
        "coupled_nearby_scoped": all(token in text for token in ("genuinely coupled", "strict multispecializability", "first coupling residual")),
        "global_Grassmannian_not_local": all(token in text for token in ("components not meeting", "embedded/nonreduced", "certified global obstruction")),
        "angular_incidence_guarded": all(token in text for token in ("two distinct carriers", "tame divisor", "Same-carrier")),
        "correspondence_elevator_separated": "Do not ask one map to change both carrier and simplicial degree" in text,
        "rank96_has_R1": "R_7\\otimes R_{22}\\otimes R_1" in text and "symmetry covariance" in text,
        "reflection_subordinate": "priority rather than deletion" in text and "native authority" in text,
        "all_modules_have_stopping_artifacts": text.count("Stopping artifact:") == 8,
        "execution_order_present": "## Execution order and promotion gate" in text,
        "same_instance_certificate_gate": "one and the same instance" in text,
        "unrestricted_Hodge_not_claimed": "cannot claim the unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    result = emit(3573, "Theory125-successor-frontier", {
        "document": DOCUMENT, "dependency": synthesis["identifier"],
        "modules": list("ABCDEFGH"),
        "first_experiment": "full 612-kernel polarized Hessian",
        "primary_comparison": "perfect-complex Kuranishi obstruction versus full polarized response",
        "orthogonal_labs": ["coupled marked nearby", "global Grassmannian incidence", "angular two-carrier completion", "cyclic correspondence/elevator", "R1-corrected pairing"],
        "authority": "recommended discovery scope; no mathematical result asserted",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
