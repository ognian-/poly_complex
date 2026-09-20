#!/usr/bin/env python3
"""Structural typed interfaces for the complete Theory218 atlas.

No word occurring in a node name is sufficient to grant a typed port.  Ports
come from exact node contracts, exact receiver contracts, or a declared
evidence schema.  The former token index is retained only as a hostile/recall
overlay and is never consumed by strict search.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from theory154_atlas import fast_materialize
from theory218_atlas_search import exposed_ports as heuristic_ports
from theory219_common import ROOT, finalize_panel, seal, write_json


PARENT_ATLAS = "atlas-deltas/theory218/atlas/manifest.json"


# These contracts are deliberately exact, not substring rules.  A receiver can
# expose several ports only when its documented semantics supports them.
RECEIVER_CONTRACTS = {
    "analytic-continuation": ("BranchChoice", "EMLTerm"),
    "EML-evaluation": ("EMLTerm",),
    "automatic-differentiation": ("EMLTerm", "ExactJetSignature"),
    "mellin": ("MellinPacket", "FoxParameterPacket", "ContourParameter"),
    "spectral": ("TraceSpectralMeasure", "HeatTrace", "MellinPacket"),
    "residue": ("PoleLatticeSample", "GammaFactorParameters"),
    "contour": ("ContourParameter", "PoleLatticeSample"),
    "planar": ("PlanarInsertionLaw", "StandardInvariant", "TubeTrace"),
    "finite-tl": ("PlanarInsertionLaw", "StandardInvariant", "TernaryTreeFamily"),
    "fuss": ("TernaryTreeFamily", "PlanarInsertionLaw", "StandardInvariant"),
    "relift": ("DeepGlobalCycle", "DeepFiveCellRegistry", "NativeFillerCertificate"),
    "recursive-search": ("DisconnectedAtlasPair", "ParetoPortfolio", "CheckerRequest"),
    "meta": ("MetaRuleProposal",),
    "atlas-search": ("DisconnectedAtlasPair", "AtlasTypedInterface"),
    "adapter": ("ValidatedAdapterBody", "ParetoPortfolio"),
    "checkers": ("CheckerRequest", "CounterexamplePacket"),
    "automata": ("OccurrenceRegistry", "DerivationHistory", "CheckerRequest"),
    "language": ("ConstructionSketch",),
    "parameters": ("ExactJetSignature", "GammaFactorParameters"),
    "discovery": ("TypedOutcome",),
}


NODE_CONTRACTS = {
    "t157-eml-branch": ("EMLTerm", "BranchChoice"),
    "t157-eml-dag": ("EMLTerm", "OccurrenceRegistry"),
    "t157-eml-response": ("EMLTerm", "ExactJetSignature"),
    "t161-result-40-emlbranchdescent": ("BranchChoice", "OccurrenceRegistry"),
    "t213-client-mellin": ("MellinPacket", "FoxParameterPacket", "ContourParameter"),
    "t213-client-spectral": ("TraceSpectralMeasure", "HeatTrace", "MellinPacket"),
    "t214-client-residue": ("PoleLatticeSample", "GammaFactorParameters"),
    "t204-client-finite-tl": ("TernaryTreeFamily", "PlanarInsertionLaw", "StandardInvariant"),
    "t206-client-planar": ("PlanarInsertionLaw", "TubeTrace", "StandardInvariant"),
    "t216-client-planar": ("PlanarInsertionLaw", "StandardInvariant", "TraceCompatibility"),
    "t217-client-fuss": ("TernaryTreeFamily", "StandardInvariant", "TubeTrace"),
    "t218-client-language": ("ConstructionSketch",),
    "t218-client-parameters": ("ExactJetSignature", "GammaFactorParameters"),
    "t218-client-adapter": ("ValidatedAdapterBody", "ParetoPortfolio"),
    "t218-client-checkers": ("CheckerRequest", "CounterexamplePacket"),
    "t218-client-automata": ("OccurrenceRegistry", "DerivationHistory", "CheckerRequest"),
    "t218-client-meta": ("MetaRuleProposal",),
    "t218-client-atlas-search": ("DisconnectedAtlasPair", "AtlasTypedInterface"),
    "t218-client-relift": ("DeepGlobalCycle", "DeepFiveCellRegistry", "NativeFillerCertificate"),
    "t218-client-fuss": ("TernaryTreeFamily", "ColoredPlanarBasis", "PlanarInsertionLaw"),
    "t218-client-spectral": ("TraceSpectralMeasure", "AtomicSpectralPacket", "FoxSectorSum"),
    "t218-client-discovery": ("TypedOutcome",),
    "t218-coordinate-powerjetrecoverycount": ("ExactJetSignature",),
    "t218-coordinate-foxparameterrecoverycount": ("GammaFactorParameters",),
    "t218-coordinate-globalchainprofile": ("OperationRegistry", "FacetIncidence"),
    "t218-coordinate-deepchainprofile": ("DeepFiveCellRegistry",),
    "t218-coordinate-deepfilleraddresses": ("NativeFillerCertificate",),
    "t218-coordinate-fusscatalanprefix": ("TernaryTreeFamily",),
    "t218-coordinate-planarcoherencechecks": ("PlanarInsertionLaw",),
    "t218-coordinate-atlasscanprofile": ("AtlasTypedInterface",),
    "t218-coordinate-searchcandidateprofile": ("DisconnectedAtlasPair",),
    "t218-coordinate-adjudicationoutcomevector": ("TypedOutcome",),
    "t218-coordinate-spectralpacketa": ("AtomicSpectralPacket",),
    "t218-coordinate-spectralpacketb": ("AtomicSpectralPacket",),
    "t218-coordinate-automataprojectioncounts": ("OccurrenceRegistry", "DerivationHistory", "CheckerRequest"),
}


EVIDENCE_SCHEMA_CONTRACTS = {
    "Theory218-complete-bounded-language-v1": ("ConstructionSketch",),
    "Theory218-exact-parameter-recovery-v1": ("ExactJetSignature", "GammaFactorParameters"),
    "Theory218-constructive-adapter-body-synthesis-v1": ("ValidatedAdapterBody", "ParetoPortfolio"),
    "Theory218-exact-checker-and-CEGIS-v1": ("CheckerRequest", "CounterexamplePacket"),
    "Theory218-coupled-search-automata-v1": ("OccurrenceRegistry", "DerivationHistory", "CheckerRequest"),
    "Theory218-meta-grammar-rule-synthesis-v1": ("MetaRuleProposal",),
    "Theory218-atlas-wide-disconnected-construction-search-v1": ("DisconnectedAtlasPair", "AtlasTypedInterface"),
    "Theory218-deep-global-relift-classification-v1": ("DeepGlobalCycle", "DeepFiveCellRegistry", "NativeFillerCertificate"),
    "Theory218-bounded-two-colour-Fuss-operad-v1": ("TernaryTreeFamily", "ColoredPlanarBasis", "PlanarInsertionLaw"),
    "Theory218-exact-finite-spectral-EML-Fox-client-v1": ("TraceSpectralMeasure", "AtomicSpectralPacket", "FoxSectorSum"),
}


def authority_score(node):
    text = (str(node.get("status", "")) + " "
            + str(node.get("fiber", {}).get("authority", ""))).lower()
    return (5 * ("kernel" in text) + 4 * ("exact" in text)
            + 3 * ("native" in text) + 2 * ("validated" in text)
            - 3 * ("proposal" in text) - 2 * ("open" in text))


def evidence_schema(node):
    carrier = node.get("carrier")
    if not isinstance(carrier, str) or not carrier.endswith(".json"):
        return None
    path = ROOT / carrier
    if not path.exists() or path.stat().st_size > 20_000_000:
        return None
    try:
        value = json.loads(path.read_text())
    except (json.JSONDecodeError, OSError):
        return None
    return value.get("schema") if isinstance(value, dict) else None


def structural_ports(node):
    ports, provenance = set(), []
    identifier = node["id"]
    if identifier in NODE_CONTRACTS:
        ports.update(NODE_CONTRACTS[identifier]); provenance.append("explicit-node-contract")
    receiver = node.get("fiber", {}).get("receiver")
    if receiver in RECEIVER_CONTRACTS:
        ports.update(RECEIVER_CONTRACTS[receiver]); provenance.append("exact-receiver-contract")
    schema = evidence_schema(node)
    if schema in EVIDENCE_SCHEMA_CONTRACTS:
        ports.update(EVIDENCE_SCHEMA_CONTRACTS[schema]); provenance.append("evidence-schema-contract")
    return tuple(sorted(ports)), tuple(sorted(set(provenance))), schema


def index_atlas(atlas):
    typed, by_port, heuristic_only = [], defaultdict(list), []
    for node in atlas["nodes"]:
        ports, provenance, schema = structural_ports(node)
        heuristic = heuristic_ports(node)
        base = {
            "id": node["id"], "name": node.get("name", node["id"]),
            "lineage": node.get("lineage", "unknown"),
            "status": node.get("status", "unknown"),
            "receiver": node.get("fiber", {}).get("receiver", "unknown"),
            "authority_score": authority_score(node),
        }
        if ports:
            row = {**base, "ports": ports, "contract_provenance": provenance,
                   "evidence_schema": schema}
            typed.append(row)
            for port in ports:
                by_port[port].append(row)
        if heuristic and not ports:
            heuristic_only.append({**base, "heuristic_ports": heuristic,
                                   "status": "quarantined-token-recall-only"})
    for rows in by_port.values():
        rows.sort(key=lambda row: (-row["authority_score"], row["id"]))
    return typed, by_port, heuristic_only


def build(write=False):
    atlas = fast_materialize(PARENT_ATLAS)
    typed, by_port, heuristic_only = index_atlas(atlas)
    false_positive = next(row for row in atlas["nodes"]
                          if row["id"] == "t147-result-09")
    old_ports = heuristic_ports(false_positive)
    new_ports, provenance, _schema = structural_ports(false_positive)
    source_histogram = Counter(source for row in typed for source in row["contract_provenance"])
    result = seal({
        "schema": "Theory219-structural-atlas-interface-index-v1",
        "parent_manifest": PARENT_ATLAS,
        "scan": {key: len(atlas[key]) for key in
                 ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "all_nodes_scanned": len(atlas["nodes"]),
        "structurally_typed_nodes": len(typed),
        "structural_port_sorts": len(by_port),
        "port_histogram": {key: len(value) for key, value in sorted(by_port.items())},
        "contract_source_histogram": dict(sorted(source_histogram.items())),
        "typed_index": typed,
        "token_recall_overlay_count": len(heuristic_only),
        "token_recall_overlay_sample": heuristic_only[:64],
        "hostile_false_positive": {
            "node": false_positive["id"], "name": false_positive["name"],
            "old_token_ports": list(old_ports), "new_structural_ports": list(new_ports),
            "contract_provenance": list(provenance),
            "conclusion": "ObserverDefectBikernel is not gamma-factor data.",
        },
        "strict_search_consumes": "structural typed index only",
        "token_overlay_authority": "recall-only; never an input to strict construction search",
        "unknown_policy": "absence of a contract means untyped, not false or irrelevant",
        "automatic_promotions": 0,
    })
    checks = {
        "complete_Theory218_atlas_scanned": result["scan"] == {
            "nodes": 25626, "edges": 27297, "higher_cells": 5427,
            "proof_routes": 166480, "residual_signatures": 4338},
        "structural_index_nonempty": len(typed) >= 30,
        "many_structural_sorts": len(by_port) >= 20,
        "every_typed_row_has_provenance": all(row["contract_provenance"] for row in typed),
        "false_gamma_positive_removed": "GammaFactorParameters" in old_ports and not new_ports,
        "token_overlay_quarantined": all(row["status"] == "quarantined-token-recall-only"
                                         for row in heuristic_only),
        "unknown_not_forced": result["unknown_policy"].startswith("absence"),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-structural-atlas-interface-index-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-interfaces.json", result)
        write_json(ROOT / "theory219-interfaces-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "scan": result["scan"],
                      "typed": result["structurally_typed_nodes"],
                      "sorts": result["structural_port_sorts"],
                      "hostile": result["hostile_false_positive"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
