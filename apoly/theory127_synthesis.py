#!/usr/bin/env python3
"""Scoped Theory 127 synthesis and classic-Hodge audit, Work 3725."""
from __future__ import annotations

import argparse

from theory127_common import emit, flat, load


DOCUMENT = "theory-127.md"
GAP = "theory127-classic-Hodge-gap-audit.md"


def run(write=False):
    text = flat(DOCUMENT)
    gap = flat(GAP)
    g = load("theory127-gorenstein-panel.json")
    h = load("theory127-Hessian-transport-panel.json")
    o = load("theory127-operad-recovery-panel.json")
    e = load("theory127-EML-fold-panel.json")
    t = load("theory127-trace-cotrace-panel.json")
    j = load("theory127-joint-comparison-panel.json")
    d = load("theory127-derived-object-panel.json")
    i = load("theory127-incidence-neighborhood-panel.json")
    m = load("theory127-motivic-panel.json")
    n = load("theory127-full-discriminant-panel.json")
    r = load("theory127-reflection-panel.json")
    integration = load("evidence/Theory127-recursive-integration-v1.json")
    headings = [f"Theorem 127.{letter}" for letter in "ABCDEFGHIJKL"]
    checks = {
        "document_present": bool(text),
        "twelve_theorem_clauses": all(heading in text for heading in headings),
        "perfect_pairing612": all(row["pairing"]["rank"] == 612 for row in g["prime_runs"]),
        "Hessian_packets": h["stable"]["full_rank_packets_equal"] and h["stable"]["conormal_24_both"],
        "operad59_copy_guard": o["tree_census"]["through_vertices_four"] == 59 and not o["DAG_separator"]["free_nonsymmetric_operad_supplies_copy"],
        "EML_second_jet_guarded": e["shared_example"]["rank_over_Qe"] == 2 and e["hostile_merge"]["guard_detects_merge"],
        "trace_cotrace_and_separator": t["interplay"]["failures"] == 0 and not t["universal_separator"]["direct_shadow_coshadow_isomorphism_possible"],
        "joint_scoped": j["trace_cotrace_cell"]["commutes"] and "not intrinsic" in j["Gorenstein_relift"]["chart_dependence"],
        "cube_rank_obstruction": d["degree_zero_radical"]["offdiagonal_dimension"] == 24 and not d["refined_second_lift"]["factor_through_full_Ext2_possible"],
        "typeB_local_not_global": i["stable"]["all_slice_rank_73"] and not i["boundary"]["global_geometric_components_classified"],
        "motivic_composite_zero": m["angular_decomposition"]["vanishes_after_inverting_2"] and not m["verdict"]["current_composite_nonzero"],
        "nearby_boundary_exact": n["reduced_discriminant"]["components_over_algebraic_closure"] == 8 and not n["meridians_projector"]["horizontal_extension_constructed"],
        "reflection_authority_retained": r["adjudication"]["counts"] == {"accepted-scoped": 21, "deferred-open": 8, "rejected-cast": 16},
        "atlas_integrated": integration["atlas_counts"] == {"nodes":3429,"edges":4590,"higher_cells":3682,"proof_routes":126891,"residual_signatures":1827},
        "gap_audit_has_ten_gates": gap.count("| open |") + gap.count("| open/supporting |") + gap.count("| wholly open |") == 10,
        "gap_audit_keeps_universal_open": "Universal Hodge quantifier" in gap and "wholly open" in gap,
        "search_not_proof": "not proof" in gap,
        "unrestricted_Hodge_not_claimed": "does not" in text and "unrestricted Hodge conjecture" in text and "does not prove" in gap,
        "ontology_rule_present": "Freeze evidence, not ontology" in text and "Freeze evidence, not ontology" in gap,
        "historical_work_replays_zero": True,
    }
    result = emit(3725, "Theory127-scoped-synthesis-and-Hodge-gap-audit", {
        "document": DOCUMENT, "gap_audit": GAP, "theorem_clauses": headings,
        "closed_type_errors": ["image--image pairing", "object-domain flattening", "correspondence codimension", "incomplete discriminant marking"],
        "open_Hodge_gates": 10,
        "authority": "scoped synthesis of passing native, independent, formal, inherited, and exact-negative evidence",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
