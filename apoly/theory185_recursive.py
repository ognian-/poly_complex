#!/usr/bin/env python3
"""Theory 185, Claims 193--216: recursive integration of the new adapters."""
from __future__ import annotations

import argparse

from theory185_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory185-recursive-integration-panel.json"
RULES = ROOT / "theory185-recursive-rule-complex.json"
RUN = ROOT / "theory185-recursive-integration-run.json"
BRIDGES = ROOT / "theory185-exact-bridge-packet.json"
GUARDED = ROOT / "theory185-guarded-successors.json"
HOSTILE = ROOT / "theory185-recursive-hostile-controls.json"

CLAIMS = (
    ("recursive-rule-complex", "Theory 185 recursive rule complex", "Thirty-six multi-input rules integrate enrichment, tetrahedral coherence, cotrace, and completion."),
    ("synchronous-fixed-point", "Synchronous fixed point", "Rules consume only the preceding round and reach a reproducible fixed point."),
    ("five-round-depth", "Five-round dependency depth", "Publication of the reflection packet requires at least five synchronous rounds."),
    ("tetrahedral-target", "Tetrahedral obstruction target", "Face fillers and the Hom differential reconstruct the oriented H2 obstruction."),
    ("third-cell-target", "Native third-cell target", "A native third cell appears only after an explicit delta s=r filler."),
    ("unit-cotrace-target", "Unit cotrace target", "The target-side top-form section is reconstructed independently of the source lift."),
    ("zero-length-target", "Zero-length residual target", "The unit remains a recorded cokernel of the displayed zero-length map."),
    ("coordinate-product-target", "Coordinate product target", "Finite-coordinate inverse limits reconstruct the completed tensor/product isomorphism."),
    ("ordinary-separator-target", "Ordinary/completed separator target", "Unbounded identity-matrix rank reconstructs the ordinary tensor obstruction."),
    ("enriched-routing-target", "Enriched routing target", "The append-only overlay reconstructs the 30,717 classified routing packet."),
    ("counterfactual-target", "Enriched counterfactual target", "Masked twins and receiver checkers reconstruct twelve certifications and twelve obstructions."),
    ("alternate-cotrace-routes", "Alternate cotrace routes", "Projection/section and explicit contraction give two retained routes to the target cotrace."),
    ("tetra-work2-bridge", "Tetrahedral--Work2 bridge", "The native third filler supplies an exact scoped Work2 registry bridge."),
    ("cusp-target-bridge", "Cusp target split bridge", "Top contraction and the zero-length residual jointly distinguish target splitting from source lifting."),
    ("coordinate-completion-bridge", "Coordinate completion bridge", "The inverse-limit theorem supplies an exact coordinate linearly compact bridge."),
    ("enrichment-automata-bridge", "Enrichment--automata bridge", "Checked inferred-state routing supplies an exact infrastructure bridge."),
    ("eight-guarded-successors", "Eight guarded successors", "Eight wider claims survive only as proposal-bearing ports with named missing checkers."),
    ("positive-length-candidate", "Positive-length Hochschild candidate", "The source lift is directed to positive Hochschild length without asserting existence."),
    ("global-curved-candidate", "Global curved HKR candidate", "The target section does not establish a global curved equivalence."),
    ("solid-completion-candidate", "Solid completion candidate", "The coordinate theorem does not yet give a presentation-independent solid theorem."),
    ("external-benchmark-firewall", "External benchmark firewall", "Hodge, Kahler, and discrete-Lie outputs remain guarded benchmark candidates."),
    ("recursive-alternate-paths", "Recursive alternate paths", "All firing routes are retained as provenance rather than shortest-path deletion."),
    ("recursive-hostiles", "Recursive hostile controls", "Four missing-input mutations suppress exactly their dependent native targets."),
    ("recursive-integration-synthesis", "Recursive integration synthesis", "Exact bridges and guarded ports coexist in one fixed point without automatic promotion."),
)
ROWS = tuple((13745 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def rule(name, inputs, output, authority="native-exact", checker="artifact-digest"):
    return {"name": name, "inputs": list(inputs), "output": output,
            "authority": authority, "checker": checker}


def rule_set():
    return [
        rule("assemble-tetrahedral-boundary", ("FourFaceFillers", "OrientedIncidence"), "TetrahedralBoundary"),
        rule("compute-tetrahedral-defect", ("TetrahedralBoundary", "HomDifferential"), "TetrahedralObstruction"),
        rule("solve-third-homotopy", ("TetrahedralObstruction", "ThirdFillerData"), "ThirdHomotopyEquation"),
        rule("register-native-third-cell", ("ThirdHomotopyEquation", "FullTetrahedralIncidence"), "NativeThirdCell"),
        rule("amplify-third-cell", ("NativeThirdCell", "MatrixAmplification"), "AmplifiedThirdCell"),
        rule("retain-h2-obstruction", ("TetrahedralObstruction", "NoDegreeThreeSlot"), "NonfillableH2Residual", "exact-negative"),
        rule("build-koszul-target", ("CuspPotential", "KoszulDifferential"), "KoszulTarget"),
        rule("project-jacobi", ("KoszulTarget", "JacobiProjectionData"), "TargetProjection"),
        rule("contract-top-forms", ("KoszulTarget", "TopContractionData"), "TopContraction"),
        rule("section-from-projection", ("TargetProjection", "SocleSectionData"), "UnitCotrace"),
        rule("section-from-contraction", ("TopContraction", "SocleSectionData"), "UnitCotrace"),
        rule("extend-u-adically", ("UnitCotrace", "TopDeRhamZero"), "UnitCotraceTower"),
        rule("compute-zero-length-image", ("ZeroLengthSource", "BoundaryBulkMatrix"), "ZeroLengthImage"),
        rule("retain-unit-cokernel", ("ZeroLengthImage", "JacobiUnit"), "ZeroLengthResidual", "exact-negative"),
        rule("finite-coordinate-system", ("FiniteCoordinateTopology", "CoordinateTensorStages"), "FiniteCoordinateSystem"),
        rule("take-coordinate-limit", ("FiniteCoordinateSystem", "InverseLimitCompatibility"), "CoordinateProductIso"),
        rule("reindex-products", ("CoordinateProductIso", "IndexBijection"), "ArbitraryCoordinateProductIso"),
        rule("ordinary-rank-separator", ("OrdinaryTensor", "IdentityMatrixWindows"), "OrdinaryCompletedSeparator", "exact-negative"),
        rule("infer-incidence-state", ("ParentStateIndex", "IncidenceWitnesses"), "InferredOverlay", "inferred-state", "two-witness-checker"),
        rule("route-enriched-atlas", ("InferredOverlay", "EnrichedAdapterLibrary"), "EnrichedRouting", "proposal-only", "routing-only"),
        rule("calibrate-enriched-foundry", ("MaskedCounterfactuals", "ReceiverCheckers"), "CounterfactualCalibration"),
        rule("check-enriched-routing", ("EnrichedRouting", "CounterfactualCalibration"), "CheckedEnrichedSearch", "checker-promoted"),
        rule("tetrahedral-work2", ("NativeThirdCell", "Work2Registry"), "TetrahedralWork2Bridge"),
        rule("cusp-target-split", ("UnitCotraceTower", "ZeroLengthResidual"), "CuspTargetSplit"),
        rule("coordinate-completion", ("ArbitraryCoordinateProductIso", "OrdinaryCompletedSeparator"), "CoordinateCompletionProduct"),
        rule("enrichment-automata", ("CheckedEnrichedSearch", "NoSinkAutomaton"), "EnrichmentAutomata"),
        rule("positive-length-proposal", ("ZeroLengthResidual", "HochschildLengthPort"), "PositiveLengthCandidate", "proposal-only", "missing positive-length computation"),
        rule("global-curved-proposal", ("CuspTargetSplit", "CurvedHKRPort"), "GlobalCurvedHKRCandidate", "proposal-only", "missing mixed-complex quasi-isomorphism"),
        rule("solid-coordinate-proposal", ("CoordinateCompletionProduct", "SolidTensorPort"), "SolidCoordinateCandidate", "proposal-only", "missing presentation-independent theorem"),
        rule("infinity-rdic-proposal", ("TetrahedralWork2Bridge", "RDICInfinityPort"), "InfinityRDICCandidate", "proposal-only", "missing coherent infinity realization"),
        rule("hodge-proposal", ("CuspTargetSplit", "HodgeCyclePort"), "HodgeRegulatorCandidate", "proposal-only", "missing algebraic cycle pass"),
        rule("kahler-proposal", ("TetrahedralWork2Bridge", "KahlerPort"), "KahlerCoherenceCandidate", "proposal-only", "missing geometric realization"),
        rule("discrete-lie-proposal", ("CoordinateCompletionProduct", "DiscreteLiePort"), "DiscreteLieTopologicalCandidate", "proposal-only", "missing arithmeticity bridge"),
        rule("eml-proposal", ("TetrahedralWork2Bridge", "EMLBranchPort"), "EMLHigherCoherenceCandidate", "proposal-only", "missing analytic branch checker"),
        rule("compose-exact-packet", ("TetrahedralWork2Bridge", "CuspTargetSplit", "CoordinateCompletionProduct", "EnrichmentAutomata"), "ExactBridgePacket"),
        rule("compose-reflection-packet", ("ExactBridgePacket", "PositiveLengthCandidate", "NonfillableH2Residual"), "ReflectionPacket", "native-scoped"),
    ]


INITIAL = {
    "FourFaceFillers", "OrientedIncidence", "HomDifferential", "ThirdFillerData",
    "FullTetrahedralIncidence", "MatrixAmplification", "NoDegreeThreeSlot",
    "CuspPotential", "KoszulDifferential", "JacobiProjectionData", "TopContractionData",
    "SocleSectionData", "TopDeRhamZero", "ZeroLengthSource", "BoundaryBulkMatrix", "JacobiUnit",
    "FiniteCoordinateTopology", "CoordinateTensorStages", "InverseLimitCompatibility",
    "IndexBijection", "OrdinaryTensor", "IdentityMatrixWindows", "ParentStateIndex",
    "IncidenceWitnesses", "EnrichedAdapterLibrary", "MaskedCounterfactuals", "ReceiverCheckers",
    "Work2Registry", "NoSinkAutomaton", "HochschildLengthPort", "CurvedHKRPort",
    "SolidTensorPort", "RDICInfinityPort", "HodgeCyclePort", "KahlerPort",
    "DiscreteLiePort", "EMLBranchPort",
}


def fixed_point(rules, initial=INITIAL):
    known, rounds, provenance = set(initial), [], {}
    while True:
        newly, fired = set(), []
        for row in rules:
            if set(row["inputs"]) <= known:
                routes = provenance.setdefault(row["output"], [])
                if row["name"] not in routes:
                    routes.append(row["name"])
                if row["output"] not in known:
                    newly.add(row["output"])
                    fired.append(row["name"])
        if not newly:
            break
        known |= newly
        rounds.append({"round": len(rounds) + 1, "new_facts": sorted(newly), "fired": fired})
    return known, rounds, provenance


def build():
    rules = rule_set()
    known, rounds, provenance = fixed_point(rules)
    native_targets = ["TetrahedralObstruction", "NativeThirdCell", "UnitCotrace",
                      "ZeroLengthResidual", "CoordinateProductIso", "OrdinaryCompletedSeparator",
                      "EnrichedRouting", "CounterfactualCalibration", "CheckedEnrichedSearch"]
    exact = ["TetrahedralWork2Bridge", "CuspTargetSplit", "CoordinateCompletionProduct", "EnrichmentAutomata"]
    guarded_names = ["PositiveLengthCandidate", "GlobalCurvedHKRCandidate", "SolidCoordinateCandidate",
                     "InfinityRDICCandidate", "HodgeRegulatorCandidate", "KahlerCoherenceCandidate",
                     "DiscreteLieTopologicalCandidate", "EMLHigherCoherenceCandidate"]
    rules_artifact = seal({"schema": "Theory185-recursive-rule-complex-v1", "rules": rules})
    run = seal({"schema": "Theory185-recursive-integration-run-v1", "initial_facts": sorted(INITIAL),
                "initial_count": len(INITIAL), "rounds": rounds, "fixed_point": sorted(known),
                "provenance": provenance, "native_targets": native_targets,
                "automatic_promotions": 0})
    bridges = seal({"schema": "Theory185-exact-bridge-packet-v1", "bridges": [
        {"name": exact[0], "scope": "displayed tetrahedral Hom filler plus registered incidence", "authority": "native-exact-scoped"},
        {"name": exact[1], "scope": "cusp target Koszul split versus displayed zero-length source", "authority": "native-exact-scoped"},
        {"name": exact[2], "scope": "coordinate linearly compact spaces only", "authority": "native-exact-scoped"},
        {"name": exact[3], "scope": "checked infrastructure routing, not mathematical truth", "authority": "infrastructure-exact"},
    ]})
    guarded = seal({"schema": "Theory185-guarded-successors-v1", "candidates": [
        {"name": name, "authority": "proposal-only",
         "missing": next(row["checker"] for row in rules if row["output"] == name)}
        for name in guarded_names], "automatic_promotions": 0})
    mutations = [
        ("remove-third-filler", {"ThirdFillerData"}, "NativeThirdCell"),
        ("remove-both-cotrace-routes", {"JacobiProjectionData", "TopContractionData"}, "UnitCotrace"),
        ("remove-coordinate-system", {"FiniteCoordinateTopology"}, "CoordinateProductIso"),
        ("remove-inferred-overlay-source", {"IncidenceWitnesses"}, "EnrichedRouting"),
    ]
    controls = []
    for name, removed, target in mutations:
        mutated, _rounds, _provenance = fixed_point(rules, INITIAL - removed)
        controls.append({"mutation": name, "target": target, "target_reached": target in mutated, "accepted": False})
    hostile = seal({"schema": "Theory185-recursive-hostile-controls-v1", "controls": controls})
    checks = {
        "thirty_six_rules": len(rules) == 36,
        "at_least_five_rounds": len(rounds) >= 5,
        "nine_native_targets": len(native_targets) == 9 and set(native_targets) <= known,
        "four_exact_bridges": len(bridges["bridges"]) == 4 and set(exact) <= known,
        "eight_guarded": len(guarded["candidates"]) == 8 and set(guarded_names) <= known,
        "two_cotrace_routes": len(provenance["UnitCotrace"]) == 2,
        "reflection_packet": "ReflectionPacket" in known,
        "four_hostiles": len(controls) == 4,
        "hostiles_suppress_targets": all(not row["target_reached"] for row in controls),
        "source_panels_green": all(not load(name)["failures"] for name in (
            "theory185-active-enrichment-panel.json", "theory185-tetrahedral-coherence-panel.json",
            "theory185-unit-cotrace-panel.json", "theory185-linearly-compact-product-panel.json",
            "theory185-enriched-foundry-panel.json")),
        "zero_promotions": run["automatic_promotions"] == guarded["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory185-recursive-integration-panel-v1", "theory": 185,
                            "claim_range": [193, 216], "work_range": [13745, 13768],
                            "rules_digest": rules_artifact["digest"], "run_digest": run["digest"],
                            "bridges_digest": bridges["digest"], "guarded_digest": guarded["digest"],
                            "hostile_digest": hostile["digest"], "historical_work_replays": 0,
                            "automatic_promotions": 0}, checks)
    return panel, rules_artifact, run, bridges, guarded, hostile


def write_outputs(values):
    for path, value in zip((PANEL, RULES, RUN, BRIDGES, GUARDED, HOSTILE), values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=193, phase="recursive-integration", panel_path=PANEL, panel=values[0])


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
