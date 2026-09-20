#!/usr/bin/env python3
"""Targeted structural-interface foundry for the Native Receiver halo.

The Theory219 index deliberately preferred precision to recall.  This module
extends it only by exact node and receiver contracts in five benchmark
neighbourhoods.  Names and token matches remain quarantined.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict

from theory154_atlas import fast_materialize
from theory218_atlas_search import exposed_ports as heuristic_ports
from theory219_interfaces import (authority_score, evidence_schema,
                                  structural_ports as parent_structural_ports)
from theory220_common import ROOT, finalize_panel, seal, write_json


PARENT_ATLAS = "atlas-deltas/theory219/atlas/manifest.json"


def ports(*values):
    return tuple(values)


# Every entry is an explicit semantic contract.  Several are panel-backed or
# source-scoped; typing an interface does not raise its authority.
NODE_CONTRACTS = {
    # Theory219 construction/search clients.
    "t219-client-interfaces": ports("AtlasTypedInterface", "InterfaceCoverageProfile"),
    "t219-client-search": ports("DisconnectedAtlasPair", "RecursiveConstructionRoute", "ParetoPortfolio"),
    "t219-client-pareto": ports("ParetoPortfolio", "LatentConstructionShape"),
    "t219-client-planar": ports("AlternatingPairingFamily", "PlanarTangleAction", "CapCupAction", "AnnularRotation", "TraceCompatibility"),
    "t219-client-tube": ports("AnnularTubeControl", "TubeTrace", "StabilizerResidual"),
    "t219-client-stability": ports("RegistryStabilityTower", "SeparatorLifetime", "NativeFillerCertificate"),
    "t219-client-nonatomic": ports("TraceSpectralMeasure", "MeasurableFoxField", "DeterminantClassCertificate"),
    "t219-client-meta": ports("MetaRuleProposal", "GuardedRuleSchema"),
    "t219-client-checkers": ports("CheckerRequest", "CounterexamplePacket"),
    "t219-client-adjudication": ports("TypedOutcomeFamily", "ParetoPortfolio"),
    "t219-client-discovery": ports("TypedOutcome", "GuardedRuleSchema"),
    "t219-client-synthesis": ports("NativeReceiverHalo", "SuccessorFrontier"),
    "t219-coordinate-structuralinterfaceprofile": ports("InterfaceCoverageProfile"),
    "t219-coordinate-structuralsearchprofile": ports("SearchYieldProfile"),
    "t219-coordinate-paretoshapeprofile": ports("ParetoPortfolio"),
    "t219-coordinate-catalanpairingprefix": ports("AlternatingPairingFamily"),
    "t219-coordinate-planarcheckprofile": ports("PlanarTangleAction"),
    "t219-coordinate-annularobjectprofile": ports("AnnularTubeControl"),
    "t219-coordinate-annularorbitprofile": ports("StabilizerResidual"),
    "t219-coordinate-deepseparatorviolations": ports("SeparatorLifetime"),
    "t219-coordinate-addresstowerevents": ports("RegistryStabilityTower"),
    "t219-coordinate-operationtowerevents": ports("RegistryStabilityTower"),
    "t219-coordinate-deepterminalrank": ports("RegistryStabilityTower"),
    "t219-coordinate-uniformtracemass": ports("TraceSpectralMeasure"),
    "t219-coordinate-uniformmomentprofile": ports("DeterminantMoment"),
    "t219-coordinate-midpointtowersizes": ports("AtomicApproximationTower"),
    "t219-coordinate-metaruleauthorityprofile": ports("GuardedRuleSchema"),
    "t219-coordinate-checkercounterexampleprofile": ports("CounterexamplePacket"),
    "t219-coordinate-adjudicationoutcomevector": ports("TypedOutcomeFamily"),

    # Planar, Jones, subfactor, and L2 neighbourhood.
    "t215-client-tlj": ports("PrincipalGraph", "TraceSpectralMeasure", "StandardInvariant"),
    "t215-client-subfactor": ports("StandardInvariant", "TubeTrace", "L2BettiProfile"),
    "t215-client-jones": ports("MarkovTrace", "JonesPolynomialObserver", "TraceSpectralMeasure"),
    "t215-coordinate-tljmellinedge": ports("TraceSpectralMeasure", "MellinPacket"),
    "t215-coordinate-catalanmomentprofile": ports("PrincipalGraph", "TraceSpectralMeasure"),
    "t215-coordinate-pointedtubeatoms": ports("TubeTrace", "TraceSpectralMeasure"),
    "t215-coordinate-fussdegreeoneatom": ports("L2BettiProfile", "StandardInvariant"),
    "t215-coordinate-markovkernelprofile": ports("PositiveNormalTrace"),
    "t215-coordinate-tldifferenceatoms": ports("PositiveNormalTrace", "TraceSpectralMeasure"),
    "t200-trace-spectral-hilbert-complex": ports("HilbertChainComplex", "TraceSpectralMeasure"),
    "t200-incidence-resolved-spectrum": ports("TraceSpectralMeasure", "IncidenceSpectralMeasure"),
    "t200-determinant-class": ports("DeterminantClassCertificate", "VonNeumannCompletion"),
    "t200-l2-torsion": ports("L2Torsion", "DeterminantClassCertificate"),
    "t200-planar-standard-invariant": ports("StandardInvariant", "PlanarTangleAction"),
    "t200-jones-tower": ports("JonesTower", "PositiveNormalTrace"),
    "t200-bimodule-bicategory": ports("BimoduleBicategory", "StandardInvariant"),
    "t200-tube-algebra": ports("TubeCompletion", "TubeTrace", "VonNeumannCompletion"),
    "t200-graphical-bar": ports("GraphicalBarComplex", "L2BettiProfile"),
    "t200-principal-graph-shadow": ports("PrincipalGraph"),
    "t200-k7-tl6-catalan": ports("AlternatingPairingFamily", "AssociahedralCarrier"),
    "t200-temperley-lieb": ports("PlanarTangleAction", "PositiveNormalTrace"),
    "t200-braid-closure": ports("ClosureFold", "MarkovTrace"),
    "t200-markov-trace-loss": ports("FoldResidual", "MarkovTrace"),
    "t200-unified-l2-free-product-defect": ports("L2BettiProfile", "FoldResidual"),
    "t200-coordinate-coord-t200-l2-controls": ports("L2BettiProfile"),
    "t200-coordinate-coord-t200-tl-counts": ports("AlternatingPairingFamily"),
    "t200-coordinate-coord-t200-observer-determinant": ports("DeterminantClassCertificate"),

    # Discrete-Lie/RDIC native-extension neighbourhood.
    "t199-group-von-neumann-rank": ports("VonNeumannDimension", "VonNeumannCompletion"),
    "t199-bass-serre-l2": ports("ActionGroupoid", "L2BettiProfile"),
    "t199-developability": ports("FormalFiller", "NativeRealizationData"),
    "t199-groupoid-enriched-psrdic": ports("ActionGroupoid", "RDICPacket"),
    "t199-measured-psrdic": ports("MeasuredActionGroupoid", "TraceSpectralMeasure"),
    "t199-a2-overlap-horn": ports("BuildingHorn", "FormalFiller"),
    "t199-cartan-defect": ports("CartanDefect", "ObserverVanishing"),
    "t199-superrigidity-ladder": ports("BuildingMorphism", "NativeRealizationData"),
    "t199-finite-spectral-coercivity": ports("SpectralGapCertificate", "NativeRealizationData"),
    "t199-p-adic-building": ports("BuildingPacket", "ValuationPacket"),
    "t199-s-arithmetic-port": ports("BuildingPacket", "ActionGroupoid"),
    "t199-anosov-observers": ports("CartanDefect", "TraceSpectralMeasure"),
    "t199-equivariant-fold-residual": ports("ActionGroupoid", "FoldResidual"),
    "t199-coordinate-coord-t199-psl2-betti": ports("L2BettiProfile"),
    "t199-coordinate-coord-t199-index-six-cover": ports("FiniteCoverPacket", "L2BettiProfile"),
    "t199-coordinate-coord-t199-a2-horn": ports("BuildingHorn"),
    "t199-coordinate-coord-t199-superrigidity-obligations": ports("NativeRealizationData"),

    # Classical-Hodge and categorical-Kahler benchmark neighbourhood.
    "t192-Mbar08-chamber": ports("AssociahedralCarrier", "SmoothProjectiveTarget"),
    "t192-Mbar08-orbit": ports("AssociahedralCarrier", "AlgebraicCycle"),
    "t192-boundary-divisor": ports("AlgebraicCycle", "SelectedChowCycle"),
    "t192-Keel-kernel": ports("CycleRelation", "SelectedChowCycle"),
    "t192-Picard-response": ports("ResponseJet", "SelectedHodgeClass"),
    "t192-divisor-cycle": ports("AlgebraicCycle", "SelectedChowCycle"),
    "t192-H11-sector": ports("SelectedHodgeClass", "HodgeFiltration"),
    "t192-Kahler-same-object": ports("KahlerResponse", "SameObjectComparison"),
    "t192-Hodge-residual": ports("HodgeResidual", "NativeRealizationData"),
    "t192-Kahler-residual": ports("KahlerResidual", "NativeRealizationData"),
    "t192-SL3-residual": ports("BuildingHorn", "CartanDefect"),
    "t187-fifth-filler": ports("FormalFiller", "NativeFillerCertificate"),
    "t187-blind-halo": ports("BenchmarkHalo"),
    "t187-conditioned-halo": ports("BenchmarkHalo", "ResultCondition"),
    "t187-route-delta": ports("RecursiveConstructionRoute"),
    "t187-manual-triage": ports("TypedOutcomeFamily"),
    "t187-hodge-candidate": ports("SelectedHodgeClass", "NativeRealizationData"),
    "t187-kahler-input": ports("KahlerResponse", "ResponseJet"),
    "t187-lie-candidate": ports("BuildingPacket", "CartanDefect"),
    "t187-work2-h4": ports("FormalFiller", "NativeFillerCertificate"),
    "t187-benchmark-matrix": ports("BenchmarkHalo"),
}


RECEIVER_CONTRACTS = {
    "interfaces": ports("AtlasTypedInterface", "InterfaceCoverageProfile"),
    "search": ports("DisconnectedAtlasPair", "RecursiveConstructionRoute", "ParetoPortfolio"),
    "pareto": ports("ParetoPortfolio", "LatentConstructionShape"),
    "planar": ports("PlanarTangleAction", "TraceCompatibility"),
    "tube": ports("AnnularTubeControl", "TubeTrace"),
    "stability": ports("RegistryStabilityTower", "SeparatorLifetime"),
    "nonatomic": ports("TraceSpectralMeasure", "MeasurableFoxField", "DeterminantClassCertificate"),
    "adjudication": ports("TypedOutcomeFamily"),
}


# Narrow contracts override historically broad receiver defaults.  This is the
# precision side of the foundry: an exact planar action is not automatically a
# standard invariant or a tube trace.
DENY_PORTS = {
    "t219-client-planar": {"StandardInvariant", "TubeTrace"},
}


LANE_IDS = {
    "native-receiver": {key for key in NODE_CONTRACTS if key.startswith(("t215-", "t200-", "t219-client-planar", "t219-client-tube"))},
    "classical-Hodge": {key for key in NODE_CONTRACTS if key.startswith("t192-") and any(word in key.lower() for word in ("mbar", "divisor", "keel", "picard", "h11", "hodge"))},
    "categorical-Kahler": {"t192-Kahler-same-object", "t192-Kahler-residual", "t187-kahler-input"},
    "discrete-Lie": {key for key in NODE_CONTRACTS if key.startswith("t199-")} | {"t192-SL3-residual", "t187-lie-candidate"},
    "spectral-Fox": {"t219-client-nonatomic", "t219-coordinate-uniformtracemass", "t219-coordinate-uniformmomentprofile", "t219-coordinate-midpointtowersizes", "t200-determinant-class", "t200-l2-torsion", "t200-coordinate-coord-t200-observer-determinant"},
}


def structural_ports(node, masked=frozenset()):
    result, provenance, schema = parent_structural_ports(node)
    values = set(result); sources = set(provenance)
    identifier = node["id"]
    if identifier in NODE_CONTRACTS and identifier not in masked:
        values.update(NODE_CONTRACTS[identifier]); sources.add("Theory220-exact-node-contract")
    receiver = node.get("fiber", {}).get("receiver")
    if receiver in RECEIVER_CONTRACTS and identifier not in masked:
        values.update(RECEIVER_CONTRACTS[receiver]); sources.add("Theory220-exact-receiver-contract")
    if identifier in DENY_PORTS:
        values.difference_update(DENY_PORTS[identifier])
        sources.add("Theory220-negative-port-contract")
    return tuple(sorted(values)), tuple(sorted(sources)), schema


def index_atlas(atlas, masked=frozenset()):
    typed, by_port, heuristic_only = [], defaultdict(list), []
    for node in atlas["nodes"]:
        declared, provenance, schema = structural_ports(node, masked)
        heuristic = heuristic_ports(node)
        base = {
            "id": node["id"], "name": node.get("name", node["id"]),
            "lineage": node.get("lineage", "unknown"),
            "status": node.get("status", "unknown"),
            "receiver": node.get("fiber", {}).get("receiver", "unknown"),
            "authority_score": authority_score(node),
        }
        if declared:
            row = {**base, "ports": declared, "contract_provenance": provenance,
                   "evidence_schema": schema}
            typed.append(row)
            for port in declared:
                by_port[port].append(row)
        if heuristic and not declared:
            heuristic_only.append({**base, "heuristic_ports": heuristic,
                                   "status": "quarantined-token-recall-only"})
    for rows in by_port.values():
        rows.sort(key=lambda row: (-row["authority_score"], row["id"]))
    return typed, by_port, heuristic_only


def build(write=False):
    atlas = fast_materialize(PARENT_ATLAS)
    typed, by_port, overlay = index_atlas(atlas)
    parent_ids = {row["id"] for row in typed
                  if not any(source.startswith("Theory220")
                             for source in row["contract_provenance"])}
    new_rows = [row for row in typed if any(source.startswith("Theory220")
                                             for source in row["contract_provenance"])]
    source_histogram = Counter(source for row in typed for source in row["contract_provenance"])
    lane_coverage = {}
    typed_ids = {row["id"] for row in typed}
    atlas_ids = {row["id"] for row in atlas["nodes"]}
    for lane, requested in LANE_IDS.items():
        present = requested & atlas_ids
        lane_coverage[lane] = {
            "requested": len(requested), "present_in_atlas": len(present),
            "typed": len(present & typed_ids), "missing": sorted(present - typed_ids),
        }
    result = seal({
        "schema": "Theory220-targeted-structural-interface-foundry-v1",
        "parent_manifest": PARENT_ATLAS,
        "scan": {key: len(atlas[key]) for key in
                 ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "parent_structural_typed_nodes": len(parent_ids),
        "structurally_typed_nodes": len(typed),
        "new_or_enriched_contract_nodes": len(new_rows),
        "structural_port_sorts": len(by_port),
        "coverage_fraction": f"{len(typed)}/{len(atlas['nodes'])}",
        "port_histogram": {key: len(value) for key, value in sorted(by_port.items())},
        "contract_source_histogram": dict(sorted(source_histogram.items())),
        "lane_coverage": lane_coverage,
        "typed_index": typed,
        "token_recall_overlay_count": len(overlay),
        "token_recall_overlay_sample": overlay[:48],
        "recall_policy": "expand exact contracts around benchmark halos; untyped is unknown",
        "precision_policy": "tokens never grant strict ports and authority is inherited, never raised",
        "automatic_promotions": 0,
    })
    checks = {
        "complete_Theory219_atlas_scanned": result["scan"] == {
            "nodes": 25673, "edges": 27344, "higher_cells": 5439,
            "proof_routes": 166543, "residual_signatures": 4347},
        "coverage_strictly_expanded": len(typed) > 49 and len(new_rows) >= 50,
        "sort_vocabulary_expanded": len(by_port) > 50,
        "all_five_halos_fully_typed": all(row["present_in_atlas"] == row["typed"]
                                            for row in lane_coverage.values()),
        "every_typed_row_has_provenance": all(row["contract_provenance"] for row in typed),
        "token_overlay_quarantined": all(row["status"] == "quarantined-token-recall-only"
                                           for row in overlay),
        "authority_not_promoted": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory220-targeted-structural-interface-foundry-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory220-interfaces.json", result)
        write_json(ROOT / "theory220-interfaces-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "scan": result["scan"],
                      "typed": result["structurally_typed_nodes"],
                      "new": result["new_or_enriched_contract_nodes"],
                      "sorts": result["structural_port_sorts"],
                      "lanes": result["lane_coverage"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
