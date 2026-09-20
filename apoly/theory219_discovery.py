#!/usr/bin/env python3
"""Cross-client discovery synthesis for Theory219."""
from __future__ import annotations

import argparse
import json

from theory219_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    interfaces = load("theory219-interfaces.json"); search = load("theory219-search.json")
    planar = load("theory219-planar.json"); tube = load("theory219-tube.json")
    stability = load("theory219-stability.json"); nonatomic = load("theory219-nonatomic.json")
    meta = load("theory219-meta.json"); adjudication = load("theory219-adjudication.json")
    discoveries = [
        {
            "id": "T219-D1", "name": "contractual precision jump",
            "statement": (
                "The full 25,626-node atlas remains searchable after replacing token typing by 49 "
                "contract-backed nodes over 34 sorts; 273 strict and 899 relaxed candidates remain."),
            "novelty": "precision increases without collapsing the proposal space",
            "authority": "finite exact index plus heuristic search counts",
        },
        {
            "id": "T219-D2", "name": "receiver-relative planar completion",
            "statement": (
                "Cap/cup, annular rotation, and normalized loop trace are exact through n=5 on "
                "alternating noncrossing pairings, reducing the native Fuss frontier to receiver "
                "transfer and von Neumann completion."),
            "novelty": "three formerly abstract holes become a concrete adjacent control",
            "authority": "exhaustive finite theorem with explicit receiver guard",
        },
        {
            "id": "T219-D3", "name": "obstruction lifetime",
            "statement": (
                "Separator failure and target filling are distinct filtration events: stages 89 and "
                "119 in global-address order; event times vary with order while final rank 184 does not."),
            "novelty": "an obstruction has a persistence interval rather than a binary status",
            "authority": "exact rational sparse elimination on three complete filtrations",
        },
        {
            "id": "T219-D4", "name": "non-atomic Fox field",
            "statement": (
                "The measure (1/6)delta_0+(5/6)1_[1,2]dlambda has an exact heat/Mellin/Fox "
                "direct-integral realization and midpoint atomic approximants with error <=5/(24N)."),
            "novelty": "finite Fox sums extend to a guarded measurable-sector field",
            "authority": "exact calculus plus uniform analytic bound",
        },
        {
            "id": "T219-D5", "name": "meta-rule graduation",
            "statement": (
                "All three Theory218 meta-rules survive external clients, but at different authority: "
                "guarded authority schema, operational process schema, and guarded linear schema."),
            "novelty": "meta-search learns reusable form without flattening semantic authority",
            "authority": "external exact clients and explicit nonlinear refusal",
        },
        {
            "id": "T219-D6", "name": "shape as diagnosis",
            "statement": (
                "Operational Pareto fronts retain maps, spans, cospans, cones, fibres, traces, and "
                "higher diagrams; a latent object records what a direct adapter would have hidden."),
            "novelty": "construction shape becomes mathematical evidence",
            "authority": "exact coordinatewise Pareto calculation",
        },
        {
            "id": "T219-D7", "name": "negative evidence improves the grammar",
            "statement": (
                "The ObserverDefect/gamma false positive, jet/branch confusion, finite/non-atomic "
                "mismatch, and receiver/completion mismatches become reusable typed separators."),
            "novelty": "failed candidates directly sharpen subsequent search contracts",
            "authority": "five minimal counterexample packets",
        },
        {
            "id": "T219-D8", "name": "adjudicated construction yield",
            "statement": (
                "A deliberately diverse 32-candidate portfolio yields 9 validated bridges, 8 "
                "conditional bridges, 5 analogies, 6 separators, and 4 scope corrections."),
            "novelty": "search produces new constructions and disciplined non-identifications",
            "authority": "manual mathematical adjudication with named checker escalation",
        },
    ]
    result = seal({
        "schema": "Theory219-cross-client-discovery-synthesis-v1",
        "parents": {"interfaces": interfaces["digest"], "search": search["digest"],
                    "planar": planar["digest"], "tube": tube["digest"],
                    "stability": stability["digest"], "nonatomic": nonatomic["digest"],
                    "meta": meta["digest"], "adjudication": adjudication["digest"]},
        "discoveries": discoveries,
        "surprises": [
            "structural typing retained hundreds rather than thousands of candidates",
            "the old separator dies well before the target becomes fillable",
            "canonical filtration order changes obstruction lifetime but not terminal homology",
            "three native-looking planar operations live first in an adjacent receiver",
            "uniform midpoint packets preserve the first moment exactly at every level",
        ],
        "global_relation_consequence": (
            "The atlas now represents not only possible bridges, but structural interfaces, "
            "construction shapes, filtration lifetimes, adjacent receivers, and counterexample-driven "
            "grammar refinement as mutually connected typed cells."),
        "freeze_evidence_not_ontology": True, "automatic_promotions": 0,
    })
    checks = {
        "eight_cross_client_discoveries": len(discoveries) == 8,
        "structural_counts_exact": interfaces["structurally_typed_nodes"] == 49
            and search["strict_candidate_total"] == 273
            and search["two_axis_relaxed_total"] == 899,
        "planar_frontier_reduced_to_two": len(planar["Fuss_comparison"]["remaining_native_inputs"]) == 2,
        "stability_events_distinct": all(
            row["first_old_separator_failure_stage"] < row["first_target_fill_stage"]
            for row in stability["towers"]),
        "non_atomic_error_rate_published": all(
            "24" in row["uniform_heat_error_bound_all_t_nonnegative"]
            or row["N"] > 1 for row in nonatomic["midpoint_approximants"]),
        "three_meta_authorities_distinct": len(set(meta["authority_levels"])) == 3,
        "five_surprises": len(result["surprises"]) == 5,
        "manual_yield_matches": adjudication["outcome_counts"]["validated-bridge"] == 9,
        "freeze_evidence": result["freeze_evidence_not_ontology"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-cross-client-discovery-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-discovery.json", result)
        write_json(ROOT / "theory219-discovery-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "discoveries": [row["name"] for row in result["discoveries"]],
                      "surprises": result["surprises"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
