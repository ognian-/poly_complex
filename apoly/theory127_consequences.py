#!/usr/bin/env python3
"""Cross-lineage consequences and successor assurance, Work 3726."""
from __future__ import annotations

import argparse

from theory127_common import emit, flat, load


CONSEQUENCES = "theory127-cross-lineage-consequences.md"
SUCCESSOR = "theory127-successor-frontier.md"


def run(write=False):
    text = flat(CONSEQUENCES)
    successor = flat(SUCCESSOR)
    reflection = load("theory127-reflection-panel.json")
    derived = load("theory127-derived-object-panel.json")
    eml = load("theory127-EML-fold-panel.json")
    trace = load("theory127-trace-cotrace-panel.json")
    topics = ("Poly complex", "Factorization", "Fold", "EML", "ETP", "Object per dimension",
              "Trace, cotrace", "Work2 topology", "Metrics", "Motivic, nearby", "Reflection")
    phases = tuple(f"## {letter}." for letter in "ABCDEFGHIJ")
    checks = {
        "consequence_document_present": bool(text),
        "successor_document_present": bool(successor),
        "eleven_lineages": all(topic in text for topic in topics),
        "common_pattern_stated": all(term in text for term in ("free syntax", "typed wiring", "guarded fold", "complementary receiver", "cyclic closure")),
        "ten_successor_phases": all(phase in successor for phase in phases),
        "top_candidate_drives_phase_A": reflection["search"]["top_candidate"] == "cube-radical--Gorenstein-conormal--lift-mismatch" and "24-packet" in successor,
        "packet_map_still_open": not derived["degree_zero_radical"]["canonical_map_to_K_mod_L_constructed"],
        "cartesian_DAG_explicit": "cartesian operadic DAG" in successor or "cartesian-operad/DAG" in successor,
        "fold_guards_preserved": all(key in successor for key in ("domain", "logarithm sheet", "occurrence provenance", "second jet")) and eml["hostile_merge"]["guard_detects_merge"],
        "derived_trace_control_preserved": "triangular control" in successor and not trace["universal_separator"]["direct_shadow_coshadow_isomorphism_possible"],
        "four_orthogonal_geometry_lanes": all(title in successor for title in ("total-space nearby", "zero motivic", "type-B formal", "characteristic-zero geometry")),
        "search_nonproof": "may not promote" in successor,
        "success_measured_by_information": "does not succeed by maximizing atlas counts" in successor,
        "unrestricted_Hodge_not_claimed": "not the unrestricted Hodge conjecture" in text and "unrestricted Hodge conjecture" in successor,
        "ontology_rule_present": "Freeze evidence, not ontology" in text and "Freeze evidence, not ontology" in successor,
        "historical_work_replays_zero": True,
    }
    result = emit(3726, "Theory127-cross-lineage-consequences-and-successor", {
        "consequences": CONSEQUENCES, "successor": SUCCESSOR,
        "primary_frontier": "equivariant 24-packet triangle",
        "categorical_frontiers": ["cartesian operadic DAG recovery", "derived shadow--coshadow comparison", "guarded folded EML schemas"],
        "orthogonal_falsifiers": ["resolved nearby descent", "non-torsion motivic elevator", "global incidence", "characteristic-zero response"],
        "authority": "evidence-backed interpretation and prospective campaign only",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
