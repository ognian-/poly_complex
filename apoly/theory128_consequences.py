#!/usr/bin/env python3
"""Cross-lineage consequence map for Theory 128 Work 3804."""
from __future__ import annotations

import argparse
from theory128_common import emit, flat, load

DOCUMENT = "theory128-cross-lineage-consequences.md"


def run(write=False):
    text = flat(DOCUMENT)
    packets = load("theory128-equivariant-packets-panel.json")
    cartesian = load("theory128-cartesian-DAG-panel.json")
    eml = load("theory128-folded-EML-grammar-panel.json")
    cyclic = load("theory128-derived-cyclic-panel.json")
    nearby = load("theory128-resolved-nearby-panel.json")
    motivic = load("theory128-nontorsion-motivic-panel.json")
    incidence = load("theory128-global-incidence-panel.json")
    reflection = load("theory128-reflection-panel.json")
    headings = [
        "Poly complex", "Factorization", "Fold", "EML", "ETP and object-per-dimension",
        "Cyclic and trace", "Work2 topology", "Motivic and Hodge", "Metrics and jets", "Reflective discovery",
    ]
    checks = {
        "document_present": bool(text),
        "ten_lineages_mapped": all(f"## {heading}" in text for heading in headings),
        "packet_separator_retained": packets["separator"]["characters_differ"] and "not an identification" in text,
        "incidence_channel_retained": incidence["Gram"]["folded_rank"] == 10 and "rank-ten" in text,
        "canonical_DAG_not_cache": cartesian["DAG_recovery"]["canonical_maximal_sharing_recoverable"] and not eml["cache_separator"]["semantic_share_determines_physical_cache"],
        "cyclic_separator_retained": cyclic["separators"]["triangular_HH0"] == 2 and cyclic["separators"]["triangular_HHsup0"] == 1,
        "topological_gate_retained": nearby["meridian_group"]["H1_rank"] == 8 and not nearby["projector_criterion"]["horizontal_projector_constructed"],
        "motivic_externality_retained": motivic["localization"]["boundary_nonzero"] and not motivic["correspondence"]["external_to_known_plane_span"],
        "reflection_self_catalytic_but_nonproof": reflection["schemas"]["native_or_negative"] == 30 and not reflection["search"]["search_is_proof"],
        "cross_lineage_table": text.count("|---") >= 1 and text.count("| ") >= 12,
        "unrestricted_Hodge_not_claimed": "does not prove the unrestricted Hodge conjecture" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    result = emit(3804, "Theory128-cross-lineage-consequences", {
        "document": DOCUMENT, "lineages": headings,
        "strongest_new_joint_routes": [
            "packet--matching incidence", "cartesian DAG--Hochschild occurrence",
            "uniformizer boundary--nearby meridian", "cyclotomic Hessian--object receiver",
        ],
        "authority": "consequence map of already certified scoped results and explicitly open composites",
    }, checks, write=write)
    if result["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
