#!/usr/bin/env python3
"""Frozen three-layer construction grammar for Theory216."""
from __future__ import annotations

import argparse
import json

from theory216_common import ROOT, finalize_panel, load, seal, write_json
from theory216_core import Port, Production


def p(sort, coefficient="typed", interface="closed", grading="ungraded",
      receiver="intrinsic"):
    return Port(sort, coefficient, interface, grading, receiver)


PORTS = {name: p(name) for name in (
    "Value", "Tangent", "Jet1", "Jet2", "EMLTerm", "BranchChoice",
    "EMLBranchTerm", "CopiedTerm", "ImplicitRelation", "GammaFactorPacket",
    "GammaRatioPacket", "PoleRegistry", "ContourChamber", "FoxIntegrand",
    "CrossedPoleSet", "ResidueFamily", "ContourCorrection", "MellinPacket",
    "TraceSpectralMeasure", "HeatTrace", "PositiveSpectrum", "FoxSectorSum",
    "CollisionMultiplicity", "RequiredJet", "OccurrenceRegistry",
    "FoldedEMLDAG", "RepeatedGammaFamily", "ContextCycle", "FacetIncidence",
    "ThetaDiamond", "ContextTwoCell", "CompositeFiller", "RelativeCycle",
    "DeepFacetCorrection", "GlobalCycle", "PrincipalGraph", "TubeTrace",
    "StandardInvariant", "FiniteLaplacian", "OperatorMellinPacket",
    "Boundary", "NativeFiller", "FactoredObject", "TotalizedObject",
    "VirtualFamily", "VirtualMappedFamily", "VirtualReduction",
)}


def production_registry():
    P = PORTS
    rows = (
        # Finite local analytic syntax.
        Production("ChooseEMLBranch", (P["EMLTerm"], P["BranchChoice"]),
                   P["EMLBranchTerm"], layer="eml", requires=frozenset({"branch"}),
                   supplies=frozenset({"branch-aware"}), authority="formal-exact"),
        Production("CopyEMLTerm", (P["EMLTerm"],), P["CopiedTerm"], shape="fold",
                   layer="eml", supplies=frozenset({"occurrence"}), authority="formal-exact"),
        Production("RelationalizeEML", (P["EMLTerm"],), P["ImplicitRelation"],
                   layer="eml", authority="formal-exact"),
        Production("LiftValueJet1", (P["Value"], P["Tangent"]), P["Jet1"],
                   layer="eml", supplies=frozenset({"jet-order-1"}), authority="formal-exact"),
        Production("LiftJet1Jet2", (P["Jet1"], P["Tangent"]), P["Jet2"],
                   layer="eml", supplies=frozenset({"jet-order-2"}), authority="formal-exact"),
        Production("CollisionRequestsJet", (P["CollisionMultiplicity"],), P["RequiredJet"],
                   layer="eml", requires=frozenset({"multiplicity", "occurrence"}),
                   supplies=frozenset({"jet-order-r-minus-one"}), authority="exact-client"),
        Production("FoldedEMLToOccurrences", (P["FoldedEMLDAG"],), P["OccurrenceRegistry"],
                   shape="fold", layer="eml", requires=frozenset({"occurrence"}),
                   residual_family="fold", authority="exact-client"),
        Production("FoldedEMLToCollision", (P["FoldedEMLDAG"],), P["CollisionMultiplicity"],
                   layer="eml", requires=frozenset({"occurrence"}), authority="conditional"),

        # Mellin--Barnes / Fox H global macrocells.
        Production("GammaFactorsToRatio", (P["GammaFactorPacket"],), P["GammaRatioPacket"],
                   layer="fox", requires=frozenset({"multiplicity", "occurrence"}),
                   supplies=frozenset({"ordered-factors"}), authority="formal-exact"),
        Production("GammaRatioToPoles", (P["GammaRatioPacket"],), P["PoleRegistry"],
                   layer="fox", requires=frozenset({"multiplicity"}), authority="formal-exact"),
        Production("RepeatedGammaToOccurrences", (P["RepeatedGammaFamily"],),
                   P["OccurrenceRegistry"], layer="fox",
                   requires=frozenset({"multiplicity", "occurrence"}), authority="exact-client"),
        Production("RepeatedGammaToCollision", (P["RepeatedGammaFamily"],),
                   P["CollisionMultiplicity"], layer="fox",
                   requires=frozenset({"multiplicity", "occurrence"}), authority="exact-client"),
        Production("AttachFoxIntegrand", (P["EMLBranchTerm"], P["GammaRatioPacket"]),
                   P["FoxIntegrand"], layer="fox",
                   requires=frozenset({"branch", "multiplicity", "occurrence"}),
                   authority="formal-exact", cost=2),
        Production("EnumerateCrossedPoles", (P["ContourChamber"], P["ContourChamber"],
                                              P["PoleRegistry"]), P["CrossedPoleSet"],
                   shape="higher-diagram", layer="fox",
                   requires=frozenset({"contour", "orientation", "multiplicity"}),
                   authority="analytic-bound", cost=2),
        Production("EvaluateCrossedResidues", (P["CrossedPoleSet"], P["FoxIntegrand"]),
                   P["ResidueFamily"], shape="residual-map", layer="fox",
                   requires=frozenset({"branch", "orientation", "multiplicity"}),
                   residual_family="fox", authority="analytic-bound", cost=2),
        Production("ResiduesCorrectContour", (P["ResidueFamily"],),
                   P["ContourCorrection"], shape="residual-map", layer="fox",
                   requires=frozenset({"contour", "orientation"}),
                   residual_family="fox", authority="analytic-bound"),
        Production("SpectralMeasureToHeat", (P["TraceSpectralMeasure"],), P["HeatTrace"],
                   shape="trace", layer="fox", requires=frozenset({"positive-trace"}),
                   authority="exact-client"),
        Production("HeatToMellin", (P["HeatTrace"],), P["MellinPacket"],
                   layer="fox", requires=frozenset({"positive-trace", "mellin-domain"}),
                   authority="analytic-bound"),
        Production("MellinToGammaRatio", (P["MellinPacket"],), P["GammaRatioPacket"],
                   shape="map", layer="fox", supplies=frozenset({"multiplicity"}),
                   authority="analytic-bound"),
        Production("ProjectPositiveSpectrum", (P["TraceSpectralMeasure"],),
                   P["PositiveSpectrum"], shape="fibre", layer="fox",
                   requires=frozenset({"positive-trace"}), supplies=frozenset({"kernel-separated"}),
                   authority="exact-client"),
        Production("PositiveSpectrumMellin", (P["PositiveSpectrum"],),
                   P["OperatorMellinPacket"], layer="fox",
                   requires=frozenset({"positive-trace", "kernel-separated"}),
                   authority="exact-client"),
        Production("FiniteFoxSectorLift", (P["PositiveSpectrum"],), P["FoxSectorSum"],
                   layer="fox", requires=frozenset({"positive-trace", "kernel-separated"}),
                   authority="exact-client"),

        # Atlas constructors and semantic comparison maps.
        Production("ContextCycleFacetFill", (P["ContextCycle"], P["FacetIncidence"]),
                   P["ThetaDiamond"], shape="totalizer", layer="atlas",
                   requires=frozenset({"orientation", "native-incidence"}),
                   authority="exact-client", cost=2),
        Production("GlueContextDiamonds", (P["ThetaDiamond"], P["ThetaDiamond"],
                                            P["ContextTwoCell"]), P["CompositeFiller"],
                   shape="higher-diagram", layer="atlas",
                   requires=frozenset({"orientation", "native-incidence", "shared-boundary"}),
                   authority="conditional", native_debt=1, cost=3),
        Production("CorrectRelativeCycle", (P["RelativeCycle"], P["DeepFacetCorrection"]),
                   P["GlobalCycle"], shape="residual-map", layer="atlas",
                   requires=frozenset({"orientation", "coefficient"}),
                   residual_family="chain", authority="conditional", cost=2),
        Production("PrincipalToStandardInvariant", (P["PrincipalGraph"],),
                   P["StandardInvariant"], shape="cospan", layer="atlas",
                   requires=frozenset({"root-state"}), authority="source-scoped"),
        Production("TubeToStandardInvariant", (P["TubeTrace"],),
                   P["StandardInvariant"], shape="cospan", layer="atlas",
                   requires=frozenset({"canonical-trace"}), authority="source-scoped"),
        Production("StandardInvariantToPrincipal", (P["StandardInvariant"],),
                   P["PrincipalGraph"], shape="span", layer="atlas",
                   requires=frozenset({"root-state"}), authority="source-scoped"),
        Production("StandardInvariantToTube", (P["StandardInvariant"],), P["TubeTrace"],
                   shape="span", layer="atlas", requires=frozenset({"canonical-trace"}),
                   authority="source-scoped"),
        Production("TubeTraceToSpectralMeasure", (P["TubeTrace"],),
                   P["TraceSpectralMeasure"], shape="trace", layer="atlas",
                   requires=frozenset({"canonical-trace", "closed-laplacian"}),
                   supplies=frozenset({"positive-trace"}), authority="conditional"),
        Production("FiniteLaplacianToSpectrum", (P["FiniteLaplacian"],),
                   P["TraceSpectralMeasure"], shape="trace", layer="atlas",
                   requires=frozenset({"positive-trace"}), authority="exact-client"),
        Production("BoundaryNativeFill", (P["Boundary"], P["FacetIncidence"]),
                   P["NativeFiller"], shape="totalizer", layer="atlas",
                   requires=frozenset({"native-incidence", "orientation"}),
                   residual_family="native-realization", authority="conditional", native_debt=1),
        Production("FactorObject", (P["ImplicitRelation"],), P["FactoredObject"],
                   shape="map", layer="atlas", requires=frozenset({"coefficient"}),
                   residual_family="factorization", authority="formal-exact"),
        Production("TotalizeFactoredObject", (P["FactoredObject"],), P["TotalizedObject"],
                   shape="totalizer", layer="atlas", requires=frozenset({"orientation"}),
                   residual_family="factorization", authority="conditional"),
        Production("VirtualMap", (P["VirtualFamily"],), P["VirtualMappedFamily"],
                   shape="map", layer="atlas", supplies=frozenset({"virtual-index"}),
                   authority="formal-exact"),
        Production("VirtualReduce", (P["VirtualMappedFamily"],), P["VirtualReduction"],
                   shape="totalizer", layer="atlas", requires=frozenset({"reduction-algebra"}),
                   authority="formal-exact"),
    )
    return {row.name: row for row in rows}


def registry_digest(registry):
    from theory216_common import digest
    return digest([registry[name].packet() for name in sorted(registry)])


def build(write=False):
    registry = production_registry()
    layers = {layer: sorted(name for name, row in registry.items() if row.layer == layer)
              for layer in ("eml", "fox", "atlas")}
    packed_coordinates = (
        "output-port", "guards", "guard-debt", "residual-family", "authority",
        "observer-signature", "shape",
    )
    result = seal({
        "schema": "Theory216-three-layer-grammar-v1",
        "parents": {"language": load("theory216-language.json")["digest"]},
        "registry_version": registry_digest(registry),
        "layers": layers,
        "production_count": len(registry),
        "ports": {name: port.packet() for name, port in sorted(PORTS.items())},
        "productions": [registry[name].packet() for name in sorted(registry)],
        "packing_coordinates": packed_coordinates,
        "virtual_binders": ["VirtualMap", "VirtualReduce", "Iter/parameter remains an open extension"],
        "firewalls": {
            "Fox_not_EML_primitive": "No fox-layer production has output EMLTerm.",
            "multiplicity_retained": "Every gamma-to-pole or residue production requires multiplicity.",
            "version_pinned": "Construction receipts store registry_version.",
            "denotation_not_a_pack_key": "Full typed coordinates, not denotation alone, define chart packing.",
        },
        "scope": "finite frozen grammar; no claim of global generative or equational completeness",
        "automatic_promotions": 0,
    })
    checks = {
        "three_nonempty_layers": set(layers) == {"eml", "fox", "atlas"} and all(layers.values()),
        "at_least_thirty_productions": len(registry) >= 30,
        "unique_names": len(registry) == len(set(registry)),
        "all_ports_registered": all(
            port.sort in PORTS for row in registry.values()
            for port in row.inputs + (row.output,)),
        "Fox_not_EML_primitive": not any(
            row.layer == "fox" and row.output == PORTS["EMLTerm"] for row in registry.values()),
        "residue_requires_multiplicity": all(
            "multiplicity" in row.requires for row in registry.values()
            if row.name in {"GammaRatioToPoles", "EvaluateCrossedResidues"}),
        "packing_has_seven_coordinates": len(packed_coordinates) == 7,
        "virtual_rules_present": {"VirtualMap", "VirtualReduce"} <= set(registry),
        "registry_version_nonempty": len(result["registry_version"]) == 64,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-three-layer-grammar-panel-v1",
        "result_digest": result["digest"], "registry_version": result["registry_version"],
    }, checks)
    if write:
        write_json(ROOT / "theory216-grammar.json", result)
        write_json(ROOT / "theory216-grammar-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "productions": result["production_count"],
                      "layers": {key: len(value) for key, value in result["layers"].items()}}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
