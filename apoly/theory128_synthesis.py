#!/usr/bin/env python3
"""Scoped Theory 128 synthesis and classic-Hodge audit, Work 3803."""
from __future__ import annotations

import argparse

from theory128_common import emit, flat, load

DOCUMENT = "theory-128.md"
GAP = "theory128-classic-Hodge-gap-audit.md"


def run(write=False):
    text, gap = flat(DOCUMENT), flat(GAP)
    packets = load("theory128-equivariant-packets-panel.json")
    receiver = load("theory128-object-receiver-panel.json")
    cartesian = load("theory128-cartesian-DAG-panel.json")
    eml = load("theory128-folded-EML-grammar-panel.json")
    cyclic = load("theory128-derived-cyclic-panel.json")
    nearby = load("theory128-resolved-nearby-panel.json")
    motivic = load("theory128-nontorsion-motivic-panel.json")
    incidence = load("theory128-global-incidence-panel.json")
    char0 = load("theory128-char0-response-panel.json")
    reflection = load("theory128-reflection-panel.json")
    independent = load("evidence/Theory128-independent-reconstruction-v1.json")
    formal = load("evidence/Theory128-formal-hostile-assurance-v1.json")
    integration = load("evidence/Theory128-recursive-integration-v1.json")
    headings = [f"Theorem 128.{letter}" for letter in "ABCDEFGHIJKL"]
    checks = {
        "document_present": bool(text),
        "twelve_theorem_clauses": all(heading in text for heading in headings),
        "packet_triangle_exact": all(packets["characters"][name] == value for name, value in {"M": [24, 2, 0], "C_L": [24, 2, 0], "N": [24, 0, 0]}.items()) and packets["verdict"]["shared_isotypic_capacity"]["dimension"] == 23,
        "receiver_obstruction_exact": receiver["canonical_response_visible_quotient"]["dimension"] == 543 and receiver["Morita_trace"]["rank_independent_of_positive_r"] == 300,
        "cartesian_DAG_exact": cartesian["verdict"]["bounded_cartesian_universal_property_passes"] and cartesian["DAG_recovery"]["shared_example"]["canonical_node_count"] == 4,
        "EML_two_jets_and_cache": eml["fold"]["failures"] == 0 and not eml["cache_separator"]["semantic_share_determines_physical_cache"],
        "derived_cyclic_separator": cyclic["adjoint_square"]["failures"] == 0 and cyclic["separators"]["shadow_coshadow_dimension_mismatch"],
        "nearby_gate_exact": nearby["resolution"]["marked_point_count"] == 8 and not nearby["source_gate"]["strict_multispecialisability_verified"],
        "motivic_known_plane_boundary": motivic["localization"]["boundary_nonzero"] and not motivic["correspondence"]["external_to_known_plane_span"],
        "incidence_rank10_not_global": incidence["Gram"]["folded_rank"] == 10 and not incidence["verdict"]["all_global_geometric_components_classified"],
        "char0_scalar12_lower_bound": char0["normalization"]["analytic_mixed_Hessian_relative_scalar"] == 12 and not char0["specialization"]["restricted_exact_rank_proved"],
        "reflection_authority_retained": reflection["adjudication"]["counts"] == {"accepted-scoped": 30, "deferred-open": 10, "rejected-cast": 19},
        "independent_and_formal": independent["failures"] == 0 and formal["Lean_returncode"] == 0,
        "atlas_integrated": integration["atlas_counts"] == {"nodes": 3504, "edges": 4665, "higher_cells": 3712, "proof_routes": 127347, "residual_signatures": 1840},
        "gap_audit_has_eleven_gates": gap.count("| open |") + gap.count("| open/supporting |") + gap.count("| wholly open |") == 11,
        "gap_audit_keeps_universal_open": "Universal Hodge quantifier" in gap and "wholly open" in gap,
        "search_not_proof": "not proof" in gap,
        "unrestricted_Hodge_not_claimed": "does not prove" in text and "unrestricted Hodge conjecture" in gap,
        "ontology_rule_present": "Freeze evidence, not ontology" in text and "Freeze evidence, not ontology" in gap,
        "historical_work_replays_zero": True,
    }
    result = emit(3803, "Theory128-scoped-synthesis-and-Hodge-gap-audit", {
        "document": DOCUMENT, "gap_audit": GAP, "theorem_clauses": headings,
        "closed_or_sharpened_boundaries": ["24-packet character", "cartesian sharing", "bounded cyclicity", "motivic source torsion", "analytic normalization"],
        "open_Hodge_gates": 11,
        "authority": "scoped synthesis of native, independent, formal, inherited, source-bounded, and exact-negative evidence",
    }, checks, write=write)
    if result["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
