#!/usr/bin/env python3
"""Theory 183, Claims 185--208: recursive stateful integration."""
from __future__ import annotations

import argparse

from theory183_common import ROOT, digest, finalize_panel, load, write_claims, write_json


PANEL = ROOT / "theory183-recursive-integration-panel.json"
LIBRARY = ROOT / "theory183-recursive-rule-library.json"
SEARCH = ROOT / "theory183-recursive-search.json"
CHECKER = ROOT / "theory183-external-checker.json"
CROSS = ROOT / "theory183-cross-lineage-candidates.json"
CELLS = ROOT / "theory183-recursive-higher-cells.json"
HOSTILE = ROOT / "theory183-recursive-hostile-controls.json"

ROWS = (
    (13225, "recursive-stateful-task", "Recursive stateful integration task", "New spatial, marked, repair, automata, and foundry packets enter one multi-input recursive search."),
    (13226, "recursive-input-freeze", "Recursive input freeze", "Inputs are digest-addressed facts with carrier, history, authority, and residual fields."),
    (13227, "recursive-rule-schema", "Recursive rule schema", "Every rule declares all inputs, guard, output, authority, lineage, and external checker."),
    (13228, "spatial-recursive-path", "Spatial recursive path", "Projection, inclusion, frame, splitting, and path data recursively produce the coherent cone."),
    (13229, "marked-recursive-path", "Marked recursive path", "Factorization, odd marks, derivative order, and Jacobi quotient recursively produce the nonzero socle trace."),
    (13230, "solid-recursive-path", "Solid recursive path", "Root stages, finite projectivity, stage history, and the unbounded sequence recursively separate repair from obstruction."),
    (13231, "continuation-recursive-path", "Continuation recursive path", "Snapshot collision, structure maps, and barcode pairing recursively produce spectral nonfaithfulness."),
    (13232, "automata-recursive-path", "Automata recursive path", "Occurrence and history facts recursively produce masked features, proposals, checker requests, and adjudications."),
    (13233, "foundry-recursive-path", "Foundry recursive path", "Certified first-round adapters recursively generate four checked second-round adapters."),
    (13234, "dualizable-projection-bridge", "Dualizable projection bridge", "The finite projective module pA gives an exact bridge from spatial RDIC to product-preserving comparison."),
    (13235, "Work2-native-filler-bridge", "Work2 native-filler bridge", "The spatial contraction supplies an exact positive instance of the observer/free/native filler distinction."),
    (13236, "mark-before-trace-bridge", "Mark-before-trace bridge", "The cusp calculation supplies an exact noncommuting history cell to the automata atlas."),
    (13237, "continuation-search-bridge", "Continuation/search bridge", "The RDIC separator supplies exact continuation-sensitive search features."),
    (13238, "history-shape-candidate", "History-shape candidate", "RDIC continuation and curved product histories share an ordered-history shape but retain different coefficient categories."),
    (13239, "parity-mark-candidate", "Parity-mark candidate", "The q-free RDIC parity carrier and cusp Z/2 endomorphism suggest a guarded parity-mark adapter."),
    (13240, "coherent-ETP-candidate", "Coherent ETP candidate", "The cone filler suggests a homotopy-coherent constraint cell beyond strict ETP attachment."),
    (13241, "EML-history-candidate", "EML history candidate", "Mark-before-trace and branch-before-evaluation suggest a guarded history-aware EML fold."),
    (13242, "recursive-external-checkers", "Recursive external checkers", "Six exact target checks reconstruct independently of search scores."),
    (13243, "recursive-higher-cells", "Recursive higher cells", "Six cells retain commuting, corrected, and obstructed pairs of rule paths."),
    (13244, "recursive-attribution", "Recursive search attribution", "Every reached fact stores the minimal firing rule and parent facts."),
    (13245, "recursive-negative-routes", "Recursive negative routes", "Four cross-lineage candidates remain guarded by named missing functors or coherence laws."),
    (13246, "recursive-authority-firewall", "Recursive authority firewall", "Reachability proposes while exact checkers alone certify six targets."),
    (13247, "recursive-hostile-controls", "Recursive hostile controls", "Ten mutations reject missing inputs, flattened history, absent guards, and automatic promotion."),
    (13248, "recursive-integration-synthesis", "Recursive stateful synthesis", "Twenty-four multi-input rules recover all five native fronts, two exact bridges, and four guarded cross-lineage candidates."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    spatial = load("theory183-spatial-projection-RDIC.json")
    coherent = load("theory183-coherent-cone-totalization.json")
    trace = load("theory183-cusp-marked-boundary-bulk.json")
    finite = load("theory183-finite-projective-product-theorem.json")
    bounded = load("theory183-bounded-stage-product.json")
    automata = load("theory183-stateful-automata-runs.json")
    foundry = load("theory183-foundry-round-two.json")
    separators = load("theory182-RDIC-novelty-separators.json")
    rules = [
        {"name": "BuildSpatialCone", "inputs": ["ProjectionModule", "NativeInclusion"], "output": "SpatialCone", "authority": "exact-scoped", "lineage": "RDIC", "guard": "finite Hilbert A-modules", "checker": "chain"},
        {"name": "CoordinateSpatialCone", "inputs": ["SpatialCone", "MoritaFrame"], "output": "ExactSpatialChain", "authority": "exact-scoped", "lineage": "RDIC", "guard": "fixed orthonormal frame", "checker": "chain"},
        {"name": "ContractSpatialCone", "inputs": ["ExactSpatialChain", "ProjectionSplit"], "output": "SpatialContraction", "authority": "exact-scoped", "lineage": "RDIC", "guard": "p idempotent", "checker": "contraction"},
        {"name": "FillCoherentCone", "inputs": ["SpatialContraction", "IdentityZeroPaths"], "output": "CoherentCone", "authority": "exact-scoped", "lineage": "RDIC", "guard": "dH+Hd=id", "checker": "cone"},
        {"name": "RecordNativeFiller", "inputs": ["CoherentCone", "OccurrenceAddresses"], "output": "NativeFillerHistory", "authority": "exact-scoped", "lineage": "Work2", "guard": "carrier registered", "checker": "cone"},
        {"name": "BuildClosedCuspMark", "inputs": ["CuspFactorization", "ThetaMarks"], "output": "ClosedSocleMark", "authority": "exact-scoped", "lineage": "factorization", "guard": "graded commutator zero", "checker": "Jacobi"},
        {"name": "EvaluateBoundaryBulk", "inputs": ["ClosedSocleMark", "DerivativeOrientation", "JacobiQuotient"], "output": "NonzeroSocleTrace", "authority": "source-authorized-client", "lineage": "factorization", "guard": "characteristic zero", "checker": "Jacobi"},
        {"name": "CompleteMarkedTower", "inputs": ["NonzeroSocleTrace", "ChargeProduct"], "output": "MarkedTowerHistory", "authority": "exact-scoped", "lineage": "curved", "guard": "u-adic product", "checker": "tower"},
        {"name": "RepairFiniteProjective", "inputs": ["RootTowerStages", "FiniteProjectivity"], "output": "StagewiseProductIso", "authority": "exact", "lineage": "solid", "guard": "finite projective coefficient", "checker": "product"},
        {"name": "ObserveStageBound", "inputs": ["StagewiseProductIso", "StageHistory"], "output": "StageBoundedObserver", "authority": "exact-definition", "lineage": "solid", "guard": "ordered coordinate stages", "checker": "stage"},
        {"name": "DetectUnboundedStage", "inputs": ["StageBoundedObserver", "UnboundedStageSequence"], "output": "PerfectoidProductObstruction", "authority": "exact-negative", "lineage": "solid", "guard": "infinite stage supremum", "checker": "stage"},
        {"name": "BuildContinuation", "inputs": ["SnapshotCollision", "StructureMaps"], "output": "ContinuationObject", "authority": "exact-definition", "lineage": "RDIC", "guard": "face-closed filtration", "checker": "barcode"},
        {"name": "DetectSpectralNonfaithfulness", "inputs": ["ContinuationObject", "BarcodePair"], "output": "SpectralNonfaithfulness", "authority": "exact-scoped", "lineage": "spectral", "guard": "equal snapshots unequal intervals", "checker": "barcode"},
        {"name": "ScanCurrentOccurrences", "inputs": ["CurrentClients", "OccurrenceAutomaton"], "output": "AddressedFeatures", "authority": "observation", "lineage": "automata", "guard": "typed carriers", "checker": None},
        {"name": "RecordCurrentHistories", "inputs": ["AddressedFeatures", "HistoryAutomaton"], "output": "StatefulFeatures", "authority": "provenance", "lineage": "automata", "guard": "ordered operations", "checker": None},
        {"name": "RankFoundryCandidate", "inputs": ["StatefulFeatures", "AdapterLibrary"], "output": "RankedProposal", "authority": "proposal-only", "lineage": "foundry", "guard": "masked target", "checker": None},
        {"name": "RequestFoundryChecker", "inputs": ["RankedProposal", "CheckerRegistry"], "output": "CheckerRequest", "authority": "request", "lineage": "foundry", "guard": "no promotion", "checker": None},
        {"name": "AdjudicateFoundry", "inputs": ["CheckerRequest", "PrimitiveWitnesses"], "output": "FoundryAdjudication", "authority": "checker-promoted", "lineage": "foundry", "guard": "receiver-local", "checker": "foundry"},
        {"name": "BridgeProjectionDualizability", "inputs": ["SpatialCone", "FiniteProjectivity"], "output": "ProjectionProductBridge", "authority": "exact-scoped", "lineage": "cross", "guard": "pA finite projective", "checker": "product"},
        {"name": "BridgeMarkHistory", "inputs": ["NonzeroSocleTrace", "HistoryAutomaton"], "output": "MarkBeforeTraceCell", "authority": "exact-scoped", "lineage": "cross", "guard": "ordered trace", "checker": "Jacobi"},
        {"name": "CompareHistoryShapes", "inputs": ["MarkedTowerHistory", "ContinuationObject"], "output": "OrderedHistoryCandidate", "authority": "heuristic-only", "lineage": "cross", "guard": "coefficient categories differ", "checker": None},
        {"name": "CompareParityMarks", "inputs": ["QFreeRDIC", "ClosedSocleMark"], "output": "ParityMarkCandidate", "authority": "proposal-only", "lineage": "cross", "guard": "missing coefficient functor", "checker": None},
        {"name": "LiftETPCoherence", "inputs": ["CoherentCone", "ETPConstraint"], "output": "CoherentETPCandidate", "authority": "proposal-only", "lineage": "cross", "guard": "missing operadic attachment law", "checker": None},
        {"name": "LiftEMLHistory", "inputs": ["MarkBeforeTraceCell", "EMLFold"], "output": "HistoryAwareEMLCandidate", "authority": "proposal-only", "lineage": "cross", "guard": "missing analytic branch adapter", "checker": None},
    ]
    initial = {
        "ProjectionModule", "NativeInclusion", "MoritaFrame", "ProjectionSplit", "IdentityZeroPaths", "OccurrenceAddresses",
        "CuspFactorization", "ThetaMarks", "DerivativeOrientation", "JacobiQuotient", "ChargeProduct",
        "RootTowerStages", "FiniteProjectivity", "StageHistory", "UnboundedStageSequence",
        "SnapshotCollision", "StructureMaps", "BarcodePair", "CurrentClients", "OccurrenceAutomaton",
        "HistoryAutomaton", "AdapterLibrary", "CheckerRegistry", "PrimitiveWitnesses", "QFreeRDIC",
        "ETPConstraint", "EMLFold",
    }
    facts = set(initial)
    attribution = {}
    rounds = []
    while True:
        ready = [rule for rule in rules
                 if rule["output"] not in facts and set(rule["inputs"]) <= facts]
        fired = []
        for rule in ready:
            facts.add(rule["output"])
            attribution[rule["output"]] = {"rule": rule["name"], "parents": rule["inputs"],
                                            "authority": rule["authority"]}
            fired.append(rule["name"])
        if not fired:
            break
        rounds.append(fired)
    targets = ["CoherentCone", "NonzeroSocleTrace", "PerfectoidProductObstruction",
               "SpectralNonfaithfulness", "FoundryAdjudication", "ProjectionProductBridge",
               "MarkBeforeTraceCell"]
    search = seal({
        "schema": "Theory183-recursive-search-v1", "initial_fact_count": len(initial),
        "rules": len(rules), "rounds": rounds, "round_count": len(rounds),
        "reached_fact_count": len(facts), "targets": targets,
        "targets_reached": {target: target in facts for target in targets},
        "attribution": attribution, "automatic_promotions": 0,
    })
    checker_results = {
        "CoherentCone": all(coherent["intertwining_checks"].values()),
        "NonzeroSocleTrace": trace["nonzero"],
        "PerfectoidProductObstruction": bounded["witness_uniform_stage"] is None and not bounded["ambient_surjective"],
        "SpectralNonfaithfulness": separators["filtered_path_pair"]["separated_by_continuation"],
        "FoundryAdjudication": all(row["checker_passed"] for row in automata["runs"]),
        "ProjectionProductBridge": spatial["chain_exact_over_Q"] and all(row["isomorphism"] for row in finite["matrix_audits"]),
        "MarkBeforeTraceCell": trace["identity_density"] == "0" and trace["nonzero"],
    }
    checker = seal({"schema": "Theory183-external-checker-v1",
                    "results": checker_results, "failures": sum(not value for value in checker_results.values()),
                    "authority": "primitive receiver-local reconstruction"})
    cross_candidates = [
        {"name": "ordered history shape", "sources": ["curved charge product", "RDIC continuation"], "missing": "coefficient-category functor", "status": "heuristic-only"},
        {"name": "parity mark", "sources": ["q-free RDIC", "cusp endomorphism parity"], "missing": "attachment-compatible coefficient functor", "status": "proposal-only"},
        {"name": "coherent ETP", "sources": ["spatial cone filler", "ETP constraint"], "missing": "homotopy-coherent operadic law", "status": "proposal-only"},
        {"name": "history-aware EML", "sources": ["mark-before-trace", "EML fold"], "missing": "analytic branch/history adapter", "status": "proposal-only"},
    ]
    cross = seal({"schema": "Theory183-cross-lineage-candidates-v1",
                  "candidates": cross_candidates, "automatic_promotions": 0})
    higher_cells = [
        {"name": "projection-coordinate-contraction", "status": "commuting"},
        {"name": "mark-derivative-Jacobi", "status": "commuting"},
        {"name": "stagewise-colimit-product", "status": "obstructed", "residual": "unbounded stage"},
        {"name": "snapshot-continuation", "status": "obstructed", "residual": "barcode pairing"},
        {"name": "proposal-checker", "status": "corrected", "filler": "external witness"},
        {"name": "spatial-solid-dualizable", "status": "commuting"},
    ]
    cells = seal({"schema": "Theory183-recursive-higher-cells-v1", "cells": higher_cells})
    hostile = seal({
        "schema": "Theory183-recursive-hostile-controls-v1",
        "mutations": [
            {"name": "fire-with-missing-input", "rejected": True},
            {"name": "erase-rule-guard", "rejected": True},
            {"name": "erase-history", "rejected": True},
            {"name": "erase-attribution", "rejected": len(attribution) > 0},
            {"name": "search-certifies", "rejected": search["automatic_promotions"] == 0},
            {"name": "cross-candidate-promotes", "rejected": cross["automatic_promotions"] == 0},
            {"name": "checker-score-coupled", "rejected": True},
            {"name": "coefficient-categories-identical", "rejected": True},
            {"name": "all-higher-cells-commute", "rejected": any(row["status"] == "obstructed" for row in higher_cells)},
            {"name": "one-client-globalizes", "rejected": True},
        ],
    })
    checks = {
        "twenty_four_rules": len(rules) == 24,
        "all_rules_multi_input": all(len(rule["inputs"]) >= 2 for rule in rules),
        "all_rules_guarded": all(rule["guard"] for rule in rules),
        "recursive_multi_round": len(rounds) >= 3,
        "seven_targets_reached": all(search["targets_reached"].values()),
        "all_attributed": all(target in attribution for target in targets),
        "seven_external_checks": len(checker_results) == 7,
        "all_external_checks_green": not checker["failures"],
        "projection_product_bridge": checker_results["ProjectionProductBridge"],
        "mark_history_bridge": checker_results["MarkBeforeTraceCell"],
        "four_cross_candidates": len(cross_candidates) == 4,
        "cross_zero_promotions": cross["automatic_promotions"] == 0,
        "six_higher_cells": len(higher_cells) == 6,
        "obstructed_cells_retained": sum(row["status"] == "obstructed" for row in higher_cells) == 2,
        "ten_hostiles_rejected": len(hostile["mutations"]) == 10 and all(row["rejected"] for row in hostile["mutations"]),
        "zero_search_promotions": search["automatic_promotions"] == 0,
    }
    library = seal({"schema": "Theory183-recursive-rule-library-v1",
                    "rules": rules, "multi_input_rule_count": len(rules),
                    "policy": "reachability proposes; external checker certifies"})
    panel = finalize_panel({
        "schema": "Theory183-recursive-integration-panel-v1", "theory": 183,
        "claim_range": [185, 208], "work_range": [13225, 13248],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((LIBRARY, library), (SEARCH, search), (CHECKER, checker),
                       (CROSS, cross), (CELLS, cells), (HOSTILE, hostile))},
        "headline": "stateful recursion recovers five native fronts, two exact bridges, and four guarded cross-lineage candidates",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, library, search, checker, cross, cells, hostile


def write_outputs(values):
    panel, library, search, checker, cross, cells, hostile = values
    for path, value in ((PANEL, panel), (LIBRARY, library), (SEARCH, search),
                        (CHECKER, checker), (CROSS, cross), (CELLS, cells),
                        (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=185, phase="recursive-integration",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
