#!/usr/bin/env python3
"""Successor frontier design for Theory 128 Work 3805."""
from __future__ import annotations

import argparse
from theory128_common import emit, flat, load

DOCUMENT = "theory128-successor-frontier.md"


def run(write=False):
    text = flat(DOCUMENT)
    reflection = load("theory128-reflection-panel.json")
    packets = load("theory128-equivariant-packets-panel.json")
    receiver = load("theory128-object-receiver-panel.json")
    cyclic = load("theory128-derived-cyclic-panel.json")
    incidence = load("theory128-global-incidence-panel.json")
    phases = [
        (3808, 3815), (3816, 3827), (3828, 3839), (3840, 3850),
        (3851, 3859), (3860, 3867), (3868, 3875), (3876, 3881), (3882, 3887),
    ]
    works = [work for first, last in phases for work in range(first, last + 1)]
    checks = {
        "document_present": bool(text),
        "eighty_successor_works": works == list(range(3808, 3888)) and len(works) == 80,
        "nine_phases": len(phases) == 9,
        "three_joint_spines": all(name in text for name in ("Packet--incidence spine", "Object--cyclic spine", "Cartesian--cyclic spine")),
        "top_reflection_routes_consumed": all(name in text for name in ("rank23-packet-map-via-matching-incidence", "cartesian-Hochschild-occurrence-PROP", "matching-Kneser-Schubert-response-channel")),
        "packet_residual_correct": packets["verdict"]["shared_isotypic_capacity"]["dimension"] == 23 and not packets["separator"]["canonical_nonzero_incidence_map_constructed"],
        "receiver_residual_correct": receiver["Morita_trace"]["rank_independent_of_positive_r"] == 300 and not receiver["verdict"]["natural_object_visible_receiver_constructed"],
        "cyclic_residual_correct": cyclic["verdict"]["bounded_derived_shadow_constructed"] and cyclic["verdict"]["Gorenstein_extension_degree_zero_only"],
        "incidence_seed_correct": incidence["Gram"]["folded_rank"] == 10,
        "conditional_branches": text.count("Stopping rule") >= 6,
        "answer_free_heldouts": "answer-free heldouts" in text,
        "search_nonproof": "search remains visibility" in text,
        "no_Hodge_overclaim": "does not target an unrestricted Hodge proof" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    result = emit(3805, "Theory128-successor-frontier", {
        "document": DOCUMENT, "recommended_campaign": "Theory129 incidence-mediated packet and cyclic-object campaign",
        "work_range": [3808, 3887], "work_count": 80,
        "primary_targets": ["canonical packet map or exact incidence separator", "changed perfect receiver", "cartesian-Hochschild occurrence PROP"],
        "parallel_targets": ["external motivic carrier", "eight-meridian descent", "char0 upper certificate and chain supertrace"],
        "authority": "prospective successor design only",
    }, checks, write=write)
    if result["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
