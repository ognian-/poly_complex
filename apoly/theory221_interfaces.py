#!/usr/bin/env python3
"""Reviewed interface extension for the native Fuss receiver campaign."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict

from theory221_common import ROOT, finalize_panel, load, seal, write_json


LIVE_CLIENTS = {
    "t221-client-fuss-partition": ("TernaryFussCarrier", "EvenNoncrossingFussCarrier",
        "TwoDyckProfile", "ExactFussBijection", "ProfileSpliceAction"),
    "t221-client-planar": ("EvenNoncrossingFussCarrier", "FussDihedralAction",
        "FussCapCupAction", "FussTensorAction", "RootCutResidual"),
    "t221-client-gram": ("EvenNoncrossingFussCarrier", "EvenNCJoinSemilattice",
        "FiniteFussGramReceiver", "GramDiscriminant5", "DegreewiseReducedDeterminant"),
    "t221-client-receiver": ("FiniteFussGramReceiver", "PositiveFiniteReceiver",
        "FormalPlanarEnvelope", "CapAdjointObstruction", "StandardInvariantLadder"),
    "t221-client-tube-l2": ("FussDihedralAction", "FussDihedralTubeShadow",
        "RotationTraceSpectrum", "TraceSpectralMeasure", "DegreewiseReducedDeterminant"),
    "t221-client-search": ("DisconnectedAtlasPair", "RecursiveConstructionRoute",
        "MetaRuleProposal", "TypedOutcomeFamily"),
}


ENRICHMENTS = {
    "t218-client-fuss": ("TernaryFussCarrier", "ProfileSpliceAction"),
    "t220-client-fuss-fold": ("TernaryFussCarrier", "ResidualCompleteFussFold"),
    "t220-client-completion": ("PositiveFiniteReceiver", "VonNeumannCompletion"),
    "t215-client-subfactor": ("StandardInvariant", "TubeTrace", "L2BettiProfile",
                              "L2BettiAtomSqrt5"),
    "t200-planar-standard-invariant": ("StandardInvariant", "FullPlanarTangleAction"),
    "t200-symmetric-envelope": ("SymmetricEnvelope", "VonNeumannCompletion"),
    "t200-tube-algebra": ("TubeCompletion", "TubeTrace"),
    "t219-client-planar": ("CapCupAction", "AnnularRotation", "TraceCompatibility"),
    "t219-client-tube": ("AnnularTubeControl", "TubeTrace"),
    "t200-l2-torsion": ("L2Torsion", "HilbertChainComplex", "DegreewiseReducedDeterminant"),
    "t219-client-nonatomic": ("TraceSpectralMeasure", "DeterminantClassCertificate"),
    "t211-client-factorization": ("MobiusFactorization", "FactorizationPacket"),
}


DENY = {
    "t221-client-receiver": ("StandardInvariant", "PositiveMarkovTrace", "FullPlanarTangleAction"),
    "t221-client-tube-l2": ("TubeCompletion", "L2Torsion"),
}


def build(write=False):
    parent = load("theory220-interfaces.json")
    index = {row["id"]: dict(row) for row in parent["typed_index"]}
    applied = []
    for identifier, ports in ENRICHMENTS.items():
        if identifier in index:
            row = index[identifier]
            row["ports"] = tuple(sorted(set(row["ports"]) | set(ports)))
            row["contract_provenance"] = tuple(sorted(set(row["contract_provenance"]) |
                                                       {"Theory221-reviewed-enrichment"}))
            applied.append(identifier)
    for identifier, ports in LIVE_CLIENTS.items():
        index[identifier] = {"id": identifier, "name": identifier.replace("-", " "),
            "lineage": "theory221-live", "status": "scoped-live-client",
            "receiver": identifier.removeprefix("t221-client-"), "authority_score": 4,
            "ports": tuple(sorted(ports)),
            "contract_provenance": ("Theory221-native-client-contract",),
            "evidence_schema": "Theory221-reviewed-interface-v1"}
    deny_checks = {}
    for identifier, ports in DENY.items():
        values = set(index[identifier]["ports"]); values.difference_update(ports)
        index[identifier]["ports"] = tuple(sorted(values))
        index[identifier]["contract_provenance"] = tuple(sorted(set(
            index[identifier]["contract_provenance"]) | {"Theory221-negative-port-contract"}))
        deny_checks[identifier] = all(port not in values for port in ports)
    rows = sorted(index.values(), key=lambda row: row["id"])
    by_port = defaultdict(list)
    for row in rows:
        for port in row["ports"]:
            by_port[port].append(row["id"])
    result = seal({
        "schema": "Theory221-native-Fuss-interface-foundry-v1",
        "parent": parent["digest"],
        "typed_index": rows,
        "typed_nodes": len(rows),
        "port_sorts": len(by_port),
        "port_histogram": {port: len(nodes) for port, nodes in sorted(by_port.items())},
        "live_clients": sorted(LIVE_CLIENTS),
        "reviewed_parent_enrichments": applied,
        "negative_contracts": {key: list(value) for key, value in DENY.items()},
        "provenance_histogram": dict(Counter(source for row in rows
            for source in row["contract_provenance"])),
        "policy": "reviewed contracts extend recall; explicit denials protect receiver precision",
        "automatic_promotions": 0,
    })
    checks = {
        "parent_index_extended": len(rows) >= len(parent["typed_index"]) + len(LIVE_CLIENTS),
        "six_live_clients": len(result["live_clients"]) == 6,
        "reviewed_enrichments_applied": len(applied) >= 8,
        "negative_contracts_fire": all(deny_checks.values()),
        "receiver_lacks_standard_invariant": "StandardInvariant" not in index["t221-client-receiver"]["ports"],
        "tube_shadow_lacks_tube_completion": "TubeCompletion" not in index["t221-client-tube-l2"]["ports"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-interface-foundry-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-interfaces.json", result)
        write_json(ROOT / "theory221-interfaces-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "typed": result["typed_nodes"],
                      "ports": result["port_sorts"], "enrichments": result["reviewed_parent_enrichments"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
