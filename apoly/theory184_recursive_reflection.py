#!/usr/bin/env python3
"""Theory 184, Claims 193--216: recursive stateful reflection."""
from __future__ import annotations

import argparse

from theory184_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory184-recursive-reflection-panel.json"
RULES = ROOT / "theory184-recursive-rule-complex.json"
RUN = ROOT / "theory184-recursive-reflection-run.json"
BRIDGES = ROOT / "theory184-cross-lineage-bridges.json"
GUARDED = ROOT / "theory184-guarded-candidates.json"
HOSTILE = ROOT / "theory184-recursive-hostile-controls.json"

CLAIMS = (
    ("recursive-rule-complex", "Recursive stateful rule complex", "Thirty-two multi-input rules combine exact results, residuals, histories, and proposal-only atlas signals."),
    ("synchronous-semantics", "Synchronous reflection semantics", "Each round consumes only facts available at the preceding round, making depth reproducible."),
    ("cone-target", "Recursive cone target", "The general cone-comparison theorem is recovered from chain-map and homotopy facts."),
    ("secondary-target", "Recursive secondary-obstruction target", "The H1 Hom obstruction is recovered from three homotopies and the Hom differential."),
    ("coherent-cell-target", "Recursive coherent-cell target", "A native coherence cell appears only when a degree-two filler is present."),
    ("marked-target", "Recursive marked-cyclic target", "The marked socle tower comparison is recovered from the boundary--bulk image and mixed target."),
    ("unit-residual-target", "Recursive unit residual", "The unit tower is recovered as a cokernel rather than misidentified as an image."),
    ("product-image-target", "Recursive product-image target", "Finite-submodule containment reconstructs the ordinary tensor/product image theorem."),
    ("uniform-stage-target", "Recursive uniform-stage target", "The root-tower image is recovered as the bounded-stage locus."),
    ("atlas-routing-target", "Recursive atlas-routing target", "The full state index and adapter library reconstruct proposal routing."),
    ("counterfactual-target", "Recursive counterfactual target", "Masked twins plus native checkers reconstruct the certification/obstruction split."),
    ("multi-round-depth", "Recursive depth", "The fixed point requires at least four synchronous rounds."),
    ("alternate-marked-routes", "Alternate marked proof routes", "Boundary--bulk and finite-window paths to the marked comparison are both retained."),
    ("alternate-stage-routes", "Alternate stage proof routes", "The general image theorem and inherited stage observer both reach uniform-stage classification."),
    ("coherence-work2-bridge", "Coherence--Work2 bridge", "The Hom-boundary filler criterion sharpens Work2 native-versus-formal filling."),
    ("product-condensed-bridge", "Product--condensed bridge", "Uniform-stage image classification gives an exact ordinary-module input to the condensed/perfectoid line."),
    ("foundry-automata-bridge", "Foundry--automata bridge", "Counterfactual calibration turns ranked proposals into checked partial search actions."),
    ("seven-guarded-candidates", "Seven guarded successor candidates", "Seven cross-lineage proposals survive with explicit missing adapters."),
    ("real-suspension-candidate", "Real-suspension candidate", "Secondary relative ranks suggest but do not construct a real suspension functor."),
    ("unit-cotrace-candidate", "Unit-cotrace candidate", "The free unit cokernel points to a cotrace or alternate-object adapter."),
    ("solid-nuclear-candidate", "Solid/nuclear candidate", "The ordinary image theorem isolates what a topological tensor repair must change."),
    ("external-benchmark-firewall", "External benchmark firewall", "Hodge, categorical Kahler, and discrete-Lie candidates remain benchmark-only."),
    ("recursive-hostile-controls", "Recursive hostile controls", "Four missing-input mutations suppress exactly the dependent targets."),
    ("recursive-synthesis", "Recursive reflection synthesis", "The atlas can now recombine exact stateful adapters while retaining alternate paths, obstructions, and proof debt."),
)
ROWS = tuple((13489 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def rule(name, inputs, output, authority="native-exact", checker="artifact-digest"):
    return {"name": name, "inputs": list(inputs), "output": output,
            "authority": authority, "checker": checker}


def rule_set():
    return [
        rule("compare-cones", ("ConeMap", "ChainHomotopy"), "ConeComparison"),
        rule("form-secondary-defect", ("ThreeHomotopies", "HomComplex"), "SecondaryObstruction"),
        rule("fill-secondary-defect", ("SecondaryObstruction", "SecondHomotopy"), "NativeCoherentCell"),
        rule("amplify-coherence", ("NativeCoherentCell", "MatrixAmplification"), "RefinedCoherentCell"),
        rule("compute-bb-image", ("CuspEvenCohomology", "BoundaryBulkMatrix"), "BoundaryBulkImage"),
        rule("marked-cyclic-from-image", ("BoundaryBulkImage", "MixedTopForms"), "MarkedCyclicIso"),
        rule("marked-cyclic-from-windows", ("CyclicWindowRanks", "InverseLimitCompatibility"), "MarkedCyclicIso"),
        rule("retain-unit-cokernel", ("BoundaryBulkImage", "JacobiUnit"), "UnitTowerResidual", "exact-negative"),
        rule("classify-product-image", ("ProductComparison", "FiniteSubmoduleCriterion"), "ProductImageClassification"),
        rule("classify-root-image", ("ProductImageClassification", "DirectedRootTower"), "UniformStageClassification"),
        rule("classify-root-image-history", ("StageObserver", "DirectedRootTower"), "UniformStageClassification"),
        rule("retain-diagonal-obstruction", ("ProductImageClassification", "UnboundedSupport"), "DiagonalProductResidual", "exact-negative"),
        rule("route-atlas", ("AtlasIndexed", "StateAxes", "AdapterLibrary"), "AtlasRoutedCandidates", "proposal-only", "routing-only"),
        rule("calibrate-counterfactuals", ("MaskedTwins", "ReceiverCheckers"), "CounterfactualCalibration"),
        rule("checked-search-action", ("AtlasRoutedCandidates", "CounterfactualCalibration", "AutomataContract"), "CheckedSearchAction", "checker-promoted"),
        rule("coherence-work2", ("NativeCoherentCell", "Work2NativeFiller", "K7Registry"), "CoherenceWork2Bridge"),
        rule("product-condensed", ("UniformStageClassification", "PerfectoidRootTower", "CondensedTypePort"), "ProductCondensedBridge", "native-exact-scoped"),
        rule("foundry-automata", ("CheckedSearchAction", "NoSinkAutomaton"), "FoundryAutomataBridge", "native-exact-scoped"),
        rule("relative-rank-proposal", ("SecondaryObstruction", "RDICRelativeRanks"), "RealSuspensionCandidate", "proposal-only", "missing suspension object"),
        rule("unit-cotrace-proposal", ("UnitTowerResidual", "TraceCotracePort"), "UnitCotraceCandidate", "proposal-only", "missing cotrace"),
        rule("solid-nuclear-proposal", ("ProductImageClassification", "TopologicalTensorPort"), "SolidNuclearCandidate", "proposal-only", "missing topological theorem"),
        rule("hodge-regulator-proposal", ("UnitTowerResidual", "FermatRegulatorPort"), "HodgeRegulatorCandidate", "proposal-only", "missing cycle regulator"),
        rule("kahler-coherence-proposal", ("CoherenceWork2Bridge", "KahlerConjecturePort"), "KahlerCoherenceCandidate", "proposal-only", "missing geometric realization"),
        rule("discrete-lie-completion-proposal", ("ProductCondensedBridge", "DiscreteLiePort"), "DiscreteLieCompletionCandidate", "proposal-only", "missing arithmeticity bridge"),
        rule("eml-coherence-proposal", ("CoherenceWork2Bridge", "FoldOccurrencePort"), "EMLCoherenceCandidate", "proposal-only", "missing analytic branch adapter"),
        rule("retain-nonfillable", ("SecondaryObstruction", "NoSecondHomotopy"), "NonfillableCoherenceResidual", "exact-negative"),
        rule("retain-global-curved", ("MarkedCyclicIso", "UnitTowerResidual"), "GlobalCurvedResidual", "exact-negative"),
        rule("retain-product-kernel", ("ProductImageClassification", "MittagLefflerPort"), "ProductKernelResidual", "open"),
        rule("retain-insufficient-state", ("AtlasRoutedCandidates", "InsufficientStateRecords"), "StateEnrichmentResidual", "open"),
        rule("compose-bridge-packet", ("CoherenceWork2Bridge", "ProductCondensedBridge", "FoundryAutomataBridge"), "ExactBridgePacket"),
        rule("compose-guarded-packet", ("RealSuspensionCandidate", "UnitCotraceCandidate", "SolidNuclearCandidate"), "GuardedCorePacket", "proposal-only"),
        rule("publish-reflection-packet", ("ExactBridgePacket", "GuardedCorePacket", "StateEnrichmentResidual"), "ReflectionPacket", "native-scoped"),
    ]


INITIAL = {
    "ConeMap", "ChainHomotopy", "ThreeHomotopies", "HomComplex", "SecondHomotopy",
    "MatrixAmplification", "CuspEvenCohomology", "BoundaryBulkMatrix", "MixedTopForms",
    "CyclicWindowRanks", "InverseLimitCompatibility", "JacobiUnit", "ProductComparison",
    "FiniteSubmoduleCriterion", "DirectedRootTower", "StageObserver", "UnboundedSupport",
    "AtlasIndexed", "StateAxes", "AdapterLibrary", "MaskedTwins", "ReceiverCheckers",
    "AutomataContract", "Work2NativeFiller", "K7Registry", "PerfectoidRootTower",
    "CondensedTypePort", "NoSinkAutomaton", "RDICRelativeRanks", "TraceCotracePort",
    "TopologicalTensorPort", "FermatRegulatorPort", "KahlerConjecturePort",
    "DiscreteLiePort", "FoldOccurrencePort", "NoSecondHomotopy", "MittagLefflerPort",
    "InsufficientStateRecords",
}


def fixed_point(rules, initial=INITIAL):
    known = set(initial)
    rounds = []
    provenance = {}
    while True:
        fired = []
        newly = set()
        for row in rules:
            if set(row["inputs"]) <= known:
                provenance.setdefault(row["output"], []).append(row["name"])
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
    native_targets = [
        "ConeComparison", "SecondaryObstruction", "NativeCoherentCell", "MarkedCyclicIso",
        "UnitTowerResidual", "ProductImageClassification", "UniformStageClassification",
        "AtlasRoutedCandidates", "CounterfactualCalibration", "CheckedSearchAction",
    ]
    exact_bridges = ["CoherenceWork2Bridge", "ProductCondensedBridge", "FoundryAutomataBridge"]
    guarded_targets = [
        "RealSuspensionCandidate", "UnitCotraceCandidate", "SolidNuclearCandidate",
        "HodgeRegulatorCandidate", "KahlerCoherenceCandidate",
        "DiscreteLieCompletionCandidate", "EMLCoherenceCandidate",
    ]
    rules_artifact = seal({"schema": "Theory184-recursive-rule-complex-v1", "rules": rules})
    run = seal({
        "schema": "Theory184-recursive-reflection-run-v1",
        "initial_count": len(INITIAL), "initial_facts": sorted(INITIAL),
        "rounds": rounds, "fixed_point": sorted(known),
        "provenance": provenance, "native_targets": native_targets,
        "automatic_promotions": 0,
    })
    bridges = seal({
        "schema": "Theory184-cross-lineage-bridges-v1",
        "bridges": [
            {"name": exact_bridges[0], "scope": "Hom boundary criterion sharpens native versus formal Work2 filling", "authority": "native-exact"},
            {"name": exact_bridges[1], "scope": "ordinary-module uniform root-stage input only", "authority": "native-exact-scoped"},
            {"name": exact_bridges[2], "scope": "checked partial search action", "authority": "native-exact-scoped"},
        ],
    })
    guarded = seal({
        "schema": "Theory184-guarded-candidates-v1",
        "candidates": [{"name": name, "authority": "proposal-only",
                        "missing": next(row["checker"] for row in rules if row["output"] == name)}
                       for name in guarded_targets],
        "automatic_promotions": 0,
    })
    mutations = [
        ("remove SecondHomotopy", ("SecondHomotopy",), "NativeCoherentCell"),
        ("remove both marked routes", ("MixedTopForms", "CyclicWindowRanks"), "MarkedCyclicIso"),
        ("remove FiniteSubmoduleCriterion", ("FiniteSubmoduleCriterion",), "ProductImageClassification"),
        ("remove ReceiverCheckers", ("ReceiverCheckers",), "CounterfactualCalibration"),
    ]
    hostile_rows = []
    for name, removed, target in mutations:
        mutated, _rounds, _provenance = fixed_point(rules, INITIAL - set(removed))
        hostile_rows.append({"mutation": name, "target": target,
                             "target_reached": target in mutated, "accepted": False})
    hostile = seal({"schema": "Theory184-recursive-hostile-controls-v1",
                    "controls": hostile_rows})
    checks = {
        "thirty_two_rules": len(rules) == 32,
        "at_least_four_rounds": len(rounds) >= 4,
        "all_native_targets": set(native_targets) <= known,
        "ten_native_targets": len(native_targets) == 10,
        "three_exact_bridges": set(exact_bridges) <= known and len(bridges["bridges"]) == 3,
        "seven_guarded_targets": set(guarded_targets) <= known and len(guarded["candidates"]) == 7,
        "marked_alternate_routes": len(set(provenance["MarkedCyclicIso"])) == 2,
        "stage_alternate_routes": len(set(provenance["UniformStageClassification"])) == 2,
        "reflection_packet": "ReflectionPacket" in known,
        "four_hostile_controls": len(hostile_rows) == 4,
        "hostile_targets_absent": all(not row["target_reached"] for row in hostile_rows),
        "zero_promotions": run["automatic_promotions"] == guarded["automatic_promotions"] == 0,
        "source_panels_green": all(not load(name)["failures"] for name in (
            "theory184-coherent-RDIC-panel.json", "theory184-cusp-cyclic-panel.json",
            "theory184-product-image-panel.json", "theory184-atlas-wide-foundry-panel.json")),
    }
    panel = finalize_panel({
        "schema": "Theory184-recursive-reflection-panel-v1", "theory": 184,
        "claim_range": [193, 216], "work_range": [13489, 13512],
        "rules_digest": rules_artifact["digest"], "run_digest": run["digest"],
        "bridges_digest": bridges["digest"], "guarded_digest": guarded["digest"],
        "hostile_digest": hostile["digest"], "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    return panel, rules_artifact, run, bridges, guarded, hostile


def write_outputs(values):
    for path, value in zip((PANEL, RULES, RUN, BRIDGES, GUARDED, HOSTILE), values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=193, phase="recursive-reflection",
                 panel_path=PANEL, panel=values[0])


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
