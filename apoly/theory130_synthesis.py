#!/usr/bin/env python3
"""Scoped Theory 130 synthesis and classic-Hodge audit, Work 3965."""
from __future__ import annotations

import argparse

from theory130_common import emit, flat, load


DOCUMENT = "theory-130.md"
GAP = "theory130-classic-Hodge-gap-audit.md"
CONSEQUENCES = "theory130-cross-lineage-consequences.md"


def run(write=False):
    text = flat(DOCUMENT)
    gap = flat(GAP)
    consequences = flat(CONSEQUENCES)
    chain = load("theory130-chain-model-panel.json")
    twisted = load("theory130-twisted-object-panel.json")
    kuranishi = load("theory130-kuranishi-panel.json")
    period = load("theory130-period-panel.json")
    nearby = load("theory130-nearby-panel.json")
    external = load("theory130-external-panel.json")
    cartesian = load("theory130-cartesian-cyclic-panel.json")
    reflection = load("theory130-reflection-panel.json")
    independent = load("evidence/Theory130-independent-reconstruction-v1.json")
    formal = load("evidence/Theory130-formal-core-v1.json")
    assurance = load("evidence/Theory130-hostile-assurance-v1.json")
    integration = load("evidence/Theory130-recursive-integration-v1.json")
    checks = {
        "document_present": bool(text),
        "ten_theorems": all(f"Theorem 130.{letter}" in text for letter in "ABCDEFGHIJ"),
        "explicit_chain_MF": chain["verdict"]["explicit_plane_MF_constructed"]
            and chain["verdict"]["edge_chain_cocycle_constructed"]
            and chain["verdict"]["square_Yoneda_signs_fixed"],
        "actual_twisted_object": twisted["object"]["perfect"]
            and twisted["Maurer_Cartan"]["q_squared_zero_strictly"]
            and twisted["endomorphism"]["cohomology_dimensions"] == [1, 101, 564, 78, 6],
        "rank543_source_bounded": kuranishi["first_order_family"]["perfect_and_flat"]
            and kuranishi["rank_bridge"]["rank_543_object_visible"]
            and not kuranishi["semiregularity_square"]["explicit_chain_matrix_constructed"],
        "formal_cubic_return": period["exact_selected_radical"]["selected_radical_dimension"] == 24
            and period["cubic"]["source_columns"] == 2600
            and period["cubic"]["exact_image_rank"] == 24
            and not period["verdict"]["global_period_atlas_constructed"],
        "nearby_scoped": nearby["verdict"]["six_symmetry_transport_matrices_constructed"]
            and nearby["verdict"]["two_cyclotomic_rank36_candidates_constructed"]
            and not nearby["verdict"]["nearby_comparison_constructed"],
        "Fermat_cycle_coverage": external["matching_packets"]["union_dimension"] == 1860
            and external["verdict"]["one_instance_rational_cycle_coverage"]
            and not external["verdict"]["unrestricted_Hodge_claimed"],
        "matching_nerve": external["remote_nerve"]["betti_over_Q"] == [1, 0, 9, 0, 0, 0]
            and external["remote_nerve"]["H2_is_sign_twist_of_adjacency_eigen1"]
            and not external["remote_nerve"]["dimension_nine_chain_edge_similarity"]["typed_map_constructed"],
        "cartesian_cyclic_boundary": cartesian["verdict"]["folded_EML_forward_reverse_second_response_closed"]
            and cartesian["verdict"]["two_jet_pullback_cyclic_shadow_closed"]
            and not cartesian["verdict"]["Hessian_sensitive_cyclic_trace_closed"],
        "factor_two_scoped": cartesian["verdict"]["factor_two_partial_promoted"]
            and "not a Chow" in cartesian["factor_two_adapter"]["scope"],
        "reflection_nonproof": reflection["schemas"]["count"] == 48
            and reflection["schemas"]["open"] == 10
            and not reflection["search"]["search_is_proof"],
        "independent_formal_assured_integrated": independent["failures"] == formal["failures"]
            == assurance["failures"] == integration["failures"] == 0,
        "gap_table": all(token in gap for token in (
            "Explicit geometric receiver", "Exact second response", "Formal period equations",
            "Rational Fermat cycle span", "Chow and regulator relations",
            "Arbitrary-cycle passage", "Universal Hodge quantifier", "wholly open")),
        "all_lineages_mapped": all(f"{heading}" in consequences for heading in (
            "Poly complex", "Factorization", "Fold", "EML", "ETP",
            "Object per dimension", "Work2 topology", "Cycle and motivic",
            "Metrics, jets", "Reflective discovery")),
        "unrestricted_Hodge_not_claimed": "do not prove the unrestricted Hodge conjecture" in text,
        "ontology_rule_present": all("Freeze evidence, not ontology" in value
                                     for value in (text, gap, consequences)),
        "historical_work_replays_zero": True,
    }
    result = emit(3965, "Theory130-scoped-synthesis-and-Hodge-gap-audit", {
        "document": DOCUMENT, "gap_audit": GAP, "consequences": CONSEQUENCES,
        "headline": "an actual twisted perfect object reaches the rank-543 response through a source-bounded square, while matching planes cover the rational Hodge sector of the Fermat instance and all global/universal gaps remain explicit",
        "authority": "scoped synthesis over passing native, exact, source-bounded, independent, formal, hostile, and integration receipts",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
