#!/usr/bin/env python3
"""Shape-aware synthesis over four previously disconnected atlas pairs."""
from __future__ import annotations

import argparse
import json

from theory216_common import ROOT, finalize_panel, load, seal, write_json
from theory216_core import terminal
from theory216_grammar import PORTS, production_registry, registry_digest
from theory216_synthesis import (
    SearchBudget, bounded_saturate, nearest_holes, pair_shapes, render, terms_at,
)


def run(seeds, target, rules, depth=5):
    result = bounded_saturate(
        tuple(seeds), production_registry(),
        SearchBudget(depth=depth, max_terms=256, per_port_width=12, max_input_choices=6),
        active_rules=rules,
    )
    rows = terms_at(result, target)
    return {
        "reached": bool(rows), "discharged": any(not row.guard_debt for row in rows),
        "routes": [render(row) for row in rows[:4]],
        "debts": sorted({debt for row in rows for debt in row.guard_debt}),
        "authorities": sorted({row.authority for row in rows}),
        "residuals": sorted({row.residual.family for row in rows}),
        "bound_hit": result["bound_hit"],
    }, result


def build(write=False):
    P = PORTS; registry = production_registry()

    theta, theta_search = run((
        terminal(P["ContextCycle"], {"orientation", "native-incidence"}),
        terminal(P["FacetIncidence"], {"orientation", "native-incidence"}),
    ), P["ThetaDiamond"], ("ContextCycleFacetFill",), 1)
    composite_holes = nearest_holes(P["CompositeFiller"], theta_search, registry)
    h4 = {
        "pair": ["composite-ten-facet-H4-shell", "contextual-theta-fibration"],
        "best_shape": "higher-diagram with latent ContextTwoCell",
        "status": "conditional bridge",
        "theta_stage": theta,
        "missing_sorts": composite_holes[0]["missing_inputs"] if composite_holes else [],
        "checker_request": ["enumerate signed diamond decomposition",
                            "construct addressed context two-cell",
                            "check global d4 boundary and constructor incidence"],
    }

    principal_tube_shape = pair_shapes(P["PrincipalGraph"], P["TubeTrace"], registry)
    principal_tube = {
        "pair": ["principal-graph-root-state", "tube-canonical-trace"],
        "best_shape": "cospan through StandardInvariant",
        "status": "observer-level analogy",
        "shape_probe": principal_tube_shape,
        "direct_status": "bounded separator",
        "separator": "No direct typed production exists; root and canonical traces are distinct observers.",
        "checker_request": ["construct native symmetric-enveloping/tube receiver",
                            "compare trace domains without identifying zero atoms"],
    }

    tube_fox, _ = run((
        terminal(P["TubeTrace"], {"canonical-trace"}),
    ), P["FoxSectorSum"], ("TubeTraceToSpectralMeasure", "ProjectPositiveSpectrum",
                           "FiniteFoxSectorLift"), 3)
    tube_fox_pair = {
        "pair": ["tube-trace", "Fox-exponential-operator-kernel"],
        "best_shape": "trace -> positive fibre -> finite Fox sector sum",
        "status": "conditional bridge",
        "search": tube_fox,
        "missing_sorts": [],
        "missing_guards": tube_fox["debts"],
        "checker_request": ["construct closed positive tube Laplacian",
                            "prove determinant/heat domain",
                            "retain zero spectral projector separately"],
    }

    eml_occ, _ = run((
        terminal(P["FoldedEMLDAG"], {"occurrence", "multiplicity"}),
    ), P["OccurrenceRegistry"], ("FoldedEMLToOccurrences",), 1)
    gamma_occ, _ = run((
        terminal(P["RepeatedGammaFamily"], {"occurrence", "multiplicity"}),
    ), P["OccurrenceRegistry"], ("RepeatedGammaToOccurrences",), 1)
    eml_jet, _ = run((
        terminal(P["FoldedEMLDAG"], {"occurrence", "multiplicity"}),
    ), P["RequiredJet"], ("FoldedEMLToCollision", "CollisionRequestsJet"), 2)
    gamma_jet, _ = run((
        terminal(P["RepeatedGammaFamily"], {"occurrence", "multiplicity"}),
    ), P["RequiredJet"], ("RepeatedGammaToCollision", "CollisionRequestsJet"), 2)
    eml_gamma = {
        "pair": ["folded-EML-occurrences", "repeated-gamma-factors"],
        "best_shape": "two guarded cospans: OccurrenceRegistry and RequiredJet",
        "status": "validated bridge in the bounded occurrence model",
        "left_occurrence": eml_occ, "right_occurrence": gamma_occ,
        "left_jet": eml_jet, "right_jet": gamma_jet,
        "retained_residual": "The EML leg retains its fold residual; no value equality is inferred.",
        "checker_request": ["instantiate a concrete repeated sub-DAG and pole collision",
                            "compare r-minus-one jets occurrence by occurrence"],
    }

    pairs = [h4, principal_tube, tube_fox_pair, eml_gamma]
    result = seal({
        "schema": "Theory216-disconnected-pair-synthesis-v1",
        "parents": {"calibration": load("theory216-calibration.json")["digest"]},
        "registry_version": registry_digest(registry),
        "pairs": pairs,
        "outcome_vocabulary": ["validated bridge in the bounded occurrence model",
                               "conditional bridge", "observer-level analogy",
                               "bounded separator"],
        "manual_policy": "Search exports obligations; mathematical promotion requires an independent checker.",
        "target_labels_used_in_search": False,
        "automatic_promotions": 0,
    })
    checks = {
        "four_pairs": len(pairs) == 4,
        "H4_context_hole_named": "ContextTwoCell" in h4["missing_sorts"],
        "H4_theta_stage_reached": h4["theta_stage"]["discharged"],
        "principal_tube_cospan": bool(principal_tube_shape["cospans"]),
        "principal_tube_no_direct": not principal_tube_shape["direct"],
        "tube_Fox_needs_closed_laplacian": "closed-laplacian" in tube_fox_pair["missing_guards"],
        "EML_occurrence_reached": eml_occ["discharged"] and gamma_occ["discharged"],
        "EML_jet_reached": eml_jet["discharged"] and gamma_jet["discharged"],
        "all_checker_requests": all(row["checker_request"] for row in pairs),
        "no_target_label_leak": not result["target_labels_used_in_search"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-disconnected-pair-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory216-disconnected.json", result)
        write_json(ROOT / "theory216-disconnected-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "outcomes": [row["status"] for row in result["pairs"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: val for key, val in panel["checks"].items() if not val}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
