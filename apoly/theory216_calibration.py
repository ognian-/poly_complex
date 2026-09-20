#!/usr/bin/env python3
"""Masked recovery and hostile-ablation calibration for construction search."""
from __future__ import annotations

import argparse
import json

from theory216_common import ROOT, finalize_panel, load, seal, write_json
from theory216_core import terminal
from theory216_grammar import PORTS, production_registry, registry_digest
from theory216_synthesis import SearchBudget, bounded_saturate, render, terms_at


def search_route(name, seeds, rules, target, depth=6):
    result = bounded_saturate(
        tuple(seeds), production_registry(),
        SearchBudget(depth=depth, max_terms=384, per_port_width=16, max_input_choices=8),
        active_rules=rules,
    )
    discharged = terms_at(result, target, discharged=True)
    all_targets = terms_at(result, target)
    return {
        "name": name, "active_rules": list(rules), "target": target.sort,
        "recovered": bool(discharged),
        "best": render(discharged[0]) if discharged else None,
        "best_complexity": discharged[0].complexity if discharged else None,
        "debts": sorted({debt for term in all_targets for debt in term.guard_debt}),
        "term_count": len(result["terms"]), "bound_hit": result["bound_hit"],
    }


def known_routes():
    P = PORTS
    return [
        search_route("EML-Fox-integrand", (
            terminal(P["EMLTerm"], {"branch"}), terminal(P["BranchChoice"], {"branch"}),
            terminal(P["GammaFactorPacket"], {"multiplicity", "occurrence"}),
        ), ("ChooseEMLBranch", "GammaFactorsToRatio", "AttachFoxIntegrand"),
           P["FoxIntegrand"], 3),
        search_route("heat-Mellin-gamma", (
            terminal(P["TraceSpectralMeasure"], {"positive-trace", "mellin-domain"}),
        ), ("SpectralMeasureToHeat", "HeatToMellin", "MellinToGammaRatio"),
           P["GammaRatioPacket"], 3),
        search_route("contour-residue-transfer", (
            terminal(P["EMLTerm"], {"branch"}), terminal(P["BranchChoice"], {"branch"}),
            terminal(P["GammaFactorPacket"], {"multiplicity", "occurrence"}),
            terminal(P["ContourChamber"], {"contour", "orientation"}, name="L"),
            terminal(P["ContourChamber"], {"contour", "orientation"}, name="L-prime"),
        ), ("ChooseEMLBranch", "GammaFactorsToRatio", "GammaRatioToPoles",
            "AttachFoxIntegrand", "EnumerateCrossedPoles", "EvaluateCrossedResidues",
            "ResiduesCorrectContour"), P["ContourCorrection"], 6),
        search_route("multiplicity-jet", (
            terminal(P["RepeatedGammaFamily"], {"multiplicity", "occurrence"}),
        ), ("RepeatedGammaToCollision", "CollisionRequestsJet"), P["RequiredJet"], 2),
        search_route("contextual-theta-filler", (
            terminal(P["ContextCycle"], {"orientation", "native-incidence"}),
            terminal(P["FacetIncidence"], {"orientation", "native-incidence"}),
        ), ("ContextCycleFacetFill",), P["ThetaDiamond"], 1),
        search_route("finite-operator-Mellin", (
            terminal(P["FiniteLaplacian"], {"positive-trace"}),
        ), ("FiniteLaplacianToSpectrum", "ProjectPositiveSpectrum",
            "PositiveSpectrumMellin"), P["OperatorMellinPacket"], 3),
    ]


def hostile_case(name, target, rules, seeds, expected):
    row = search_route(name, seeds, rules, target, 7)
    row["expected_missing"] = expected
    row["fires"] = not row["recovered"] and expected in row["debts"]
    return row


def hostile_routes():
    P = PORTS
    fox_rules = ("ChooseEMLBranch", "GammaFactorsToRatio", "AttachFoxIntegrand")
    contour_rules = ("ChooseEMLBranch", "GammaFactorsToRatio", "GammaRatioToPoles",
                     "AttachFoxIntegrand", "EnumerateCrossedPoles",
                     "EvaluateCrossedResidues", "ResiduesCorrectContour")
    return [
        hostile_case("erase-branch", P["FoxIntegrand"], fox_rules, (
            terminal(P["EMLTerm"]), terminal(P["BranchChoice"]),
            terminal(P["GammaFactorPacket"], {"multiplicity", "occurrence"}),
        ), "branch"),
        hostile_case("erase-multiplicity", P["FoxIntegrand"], fox_rules, (
            terminal(P["EMLTerm"], {"branch"}), terminal(P["BranchChoice"], {"branch"}),
            terminal(P["GammaFactorPacket"], {"occurrence"}),
        ), "multiplicity"),
        hostile_case("erase-contour", P["ContourCorrection"], contour_rules, (
            terminal(P["EMLTerm"], {"branch"}), terminal(P["BranchChoice"], {"branch"}),
            terminal(P["GammaFactorPacket"], {"multiplicity", "occurrence"}),
            terminal(P["ContourChamber"], {"orientation"}, name="L"),
            terminal(P["ContourChamber"], {"orientation"}, name="L-prime"),
        ), "contour"),
        hostile_case("erase-orientation", P["ThetaDiamond"], ("ContextCycleFacetFill",), (
            terminal(P["ContextCycle"], {"native-incidence"}),
            terminal(P["FacetIncidence"], {"native-incidence"}),
        ), "orientation"),
        hostile_case("erase-coefficient", P["GlobalCycle"], ("CorrectRelativeCycle",), (
            terminal(P["RelativeCycle"], {"orientation"}),
            terminal(P["DeepFacetCorrection"], {"orientation"}),
        ), "coefficient"),
        hostile_case("erase-trace", P["HeatTrace"], ("SpectralMeasureToHeat",), (
            terminal(P["TraceSpectralMeasure"]),
        ), "positive-trace"),
        hostile_case("erase-occurrence", P["RequiredJet"],
                     ("RepeatedGammaToCollision", "CollisionRequestsJet"), (
            terminal(P["RepeatedGammaFamily"], {"multiplicity"}),
        ), "occurrence"),
        hostile_case("erase-native-incidence", P["ThetaDiamond"],
                     ("ContextCycleFacetFill",), (
            terminal(P["ContextCycle"], {"orientation"}),
            terminal(P["FacetIncidence"], {"orientation"}),
        ), "native-incidence"),
    ]


def build(write=False):
    recovered = known_routes(); hostile = hostile_routes()
    result = seal({
        "schema": "Theory216-masked-calibration-v1",
        "parents": {
            "synthesis": load("theory216-synthesis.json")["digest"],
            "Fox_authority": load("theory215-fox-analytic.json")["digest"],
            "H4_authority": load("theory215-contextual-theta-H4.json")["digest"],
        },
        "registry_version": registry_digest(production_registry()),
        "blinded_routes": recovered, "hostile_ablations": hostile,
        "label_firewall": "Only ports, guards, and frozen productions enter ranking; route names are attached after search.",
        "authority_firewall": "Recovery tests visibility. Pinned independent evidence remains mathematical authority.",
        "automatic_promotions": 0,
    })
    checks = {
        "six_routes": len(recovered) == 6,
        "all_routes_recovered": all(row["recovered"] for row in recovered),
        "no_recovery_bound_hit": not any(row["bound_hit"] for row in recovered),
        "eight_ablations": len(hostile) == 8,
        "all_hostiles_fire": all(row["fires"] for row in hostile),
        "all_missing_inputs_named": all(row["debts"] for row in hostile),
        "branch_negative": next(row for row in hostile if row["name"] == "erase-branch")["fires"],
        "multiplicity_negative": next(row for row in hostile if row["name"] == "erase-multiplicity")["fires"],
        "contour_negative": next(row for row in hostile if row["name"] == "erase-contour")["fires"],
        "native_negative": next(row for row in hostile if row["name"] == "erase-native-incidence")["fires"],
        "authority_pinned": len(result["parents"]) == 3,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-masked-calibration-panel-v1", "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory216-calibration.json", result)
        write_json(ROOT / "theory216-calibration-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "recovered": sum(row["recovered"] for row in result["blinded_routes"]),
                      "hostiles": sum(row["fires"] for row in result["hostile_ablations"])}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
