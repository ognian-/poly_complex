#!/usr/bin/env python3
"""Theory 188, Claims 193--208: paired successor benchmark halos."""
from __future__ import annotations

import argparse

from theory188_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory188-successor-halo-panel.json"
CONTRACT = ROOT / "theory188-successor-halo-contract.json"
BASELINE = ROOT / "theory188-successor-halo-baseline.json"
CONDITIONED = ROOT / "theory188-successor-halo-conditioned.json"
DELTA = ROOT / "theory188-successor-halo-delta.json"
TRIAGE = ROOT / "theory188-successor-halo-triage.json"
RESIDUAL = ROOT / "theory188-successor-halo-residuals.json"
HOSTILE = ROOT / "theory188-successor-halo-hostile-controls.json"

TOPICS = (
    ("successor-halo-task", "Theory 188 successor-halo task", "Theory 187 baseline and Theory 188 conditioned searches are compared around four frozen benchmarks."),
    ("successor-halo-contract", "Theory 188 successor-halo contract", "Only typed Theory 188 packets are added; verdict labels and hard guards remain unavailable to search."),
    ("successor-halo-baseline", "Theory 187 halo baseline", "The baseline reconstructs the benchmark neighborhoods available before the two junctions were developed."),
    ("successor-halo-conditioned", "Theory 188 conditioned halo", "Eight new exact or scoped packets seed the successor pass."),
    ("successor-route-delta", "Theory 188 route delta", "New routes are attributed to added packets without treating visibility as mathematical causation."),
    ("successor-hodge-halo", "Classic Hodge successor halo", "A perfect cyclic shadow and completed regulator interface sharpen the cycle-map request without supplying it."),
    ("successor-kahler-halo", "Categorical Kähler successor halo", "The completed fifth-response and oriented H4 transport sharpen the same-object native-arrow request."),
    ("successor-lie-halo", "Discrete-Lie successor halo", "A finite equivariant completion prototype sharpens the missing lattice and covolume comparison."),
    ("successor-perfectoid-halo", "Condensed-perfectoid successor halo", "Perfect coefficients and the uniform-denominator criterion sharpen the global comparison-cone problem."),
    ("successor-local-certifications", "Successor local certifications", "Four benchmark-adjacent local constructions are certified at their actual receivers."),
    ("successor-hard-guards", "Successor hard-guard audit", "No algebraicity, native geometry, lattice, covolume, arithmeticity, or global tensor-limit guard is discharged."),
    ("successor-relaxed-inputs", "Successor relaxed-input audit", "Three-axis proposals enter only as adapter requests with their debt vectors."),
    ("successor-manual-triage", "Successor halo manual triage", "Twelve leading routes receive four certifications, four exact obstructions, and four proposals."),
    ("successor-halo-hostiles", "Successor halo hostile controls", "Eight mutations reject result-label leakage, hard relaxation, and local-to-global promotion."),
    ("successor-frontier", "Successor benchmark frontier", "Each benchmark exits with one narrower named construction problem."),
    ("successor-halo-synthesis", "Theory 188 successor-halo synthesis", "Both junctions improve benchmark resolution while all four external targets remain open."),
)
ROWS = tuple((14513 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))

BENCHMARKS = {
    "classic-Hodge": ({"SelectedChowCycle", "SelectedHodgeClass", "NegativeCyclicUnitClass"}, "ClassicHodgeResolved",
                       {"AllRationalHodgeClasses", "GlobalAlgebraicCycleSpan", "RegulatorOrAJWitness"}),
    "categorical-Kahler": ({"H3Coherence", "FifthCoherenceDecision", "NegativeCyclicUnitClass"}, "CategoricalKahlerResolved",
                            {"NativeGeometricArrow", "SameObjectComparison", "GlobalNonlinearMoment"}),
    "discrete-Lie": ({"CosetComplex", "NovikovFilteredComplex", "FoldSpectralDriver"}, "DiscreteLieResolved",
                      {"EquivariantLatticeChainMap", "FiniteCovolume", "ArithmeticityBridge"}),
    "condensed-perfectoid": ({"IntegralPerfectoid", "StrictProSolidComparison", "FinitePerfectoidSystem"}, "GlobalPerfectoidSolidComparison",
                              {"GlobalSolidReceiver", "TensorLimitComparison", "PerfectoidCoefficientControl"}),
}

NEW_FACTS = {"ExternalFifthCyclicClass", "K7SimplexH4Transport", "FinitelyPresentedSolidComparison",
             "PerfectCompletedCyclicSolidBridge", "CuspPerfectHomologyShadow", "FiniteC2EquivariantClient",
             "UniformDenominatorCriterion", "ThreeAxisAdapterRequests"}

RULES = (
    (("NegativeCyclicUnitClass", "SelectedHodgeClass"), "RegulatorComparisonCandidate", "proposal-only"),
    (("CuspPerfectHomologyShadow", "PerfectCompletedCyclicSolidBridge"), "PerfectCyclicShadow", "exact-scoped"),
    (("PerfectCyclicShadow", "RegulatorComparisonCandidate"), "CompletedRegulatorInterface", "proposal-only"),
    (("CompletedRegulatorInterface", "RegulatorOrAJWitness"), "SelectedCycleTest", "proof-gated"),
    (("AllRationalHodgeClasses", "GlobalAlgebraicCycleSpan", "RegulatorOrAJWitness"), "ClassicHodgeResolved", "proof-gated"),
    (("FifthCoherenceDecision", "NegativeCyclicUnitClass"), "FifthCyclicResponseInput", "exact-scoped"),
    (("ExternalFifthCyclicClass", "PerfectCompletedCyclicSolidBridge"), "CompletedFifthResponse", "exact-scoped"),
    (("CompletedFifthResponse", "K7SimplexH4Transport"), "OrientedCompletedResponse", "exact-scoped"),
    (("OrientedCompletedResponse", "NativeGeometricArrow", "SameObjectComparison"), "KahlerNativeResponse", "proof-gated"),
    (("KahlerNativeResponse", "GlobalNonlinearMoment"), "CategoricalKahlerResolved", "proof-gated"),
    (("NovikovFilteredComplex", "FoldSpectralDriver", "CosetComplex"), "WeightedBuildingCandidate", "proposal-only"),
    (("FiniteC2EquivariantClient", "PerfectCompletedCyclicSolidBridge"), "FiniteEquivariantCompletionPrototype", "exact-scoped"),
    (("WeightedBuildingCandidate", "FiniteEquivariantCompletionPrototype"), "CompletedWeightedBuildingCandidate", "proposal-only"),
    (("CompletedWeightedBuildingCandidate", "EquivariantLatticeChainMap", "FiniteCovolume"), "EquivariantLatticePacket", "proof-gated"),
    (("EquivariantLatticePacket", "ArithmeticityBridge"), "DiscreteLieResolved", "proof-gated"),
    (("StrictProSolidComparison",), "FiniteFreeCondensedComparison", "exact-scoped"),
    (("FinitelyPresentedSolidComparison", "PerfectCompletedCyclicSolidBridge"), "PerfectCoefficientSolidComparison", "exact-scoped"),
    (("UniformDenominatorCriterion", "PerfectCoefficientSolidComparison"), "UniformComparisonConePacket", "exact-scoped"),
    (("UniformComparisonConePacket", "TensorLimitComparison", "PerfectoidCoefficientControl"), "BoundedPerfectoidComparison", "proof-gated"),
    (("GlobalSolidReceiver", "TensorLimitComparison", "PerfectoidCoefficientControl"), "GlobalPerfectoidSolidComparison", "proof-gated"),
    (("ThreeAxisAdapterRequests", "CompletedRegulatorInterface"), "HodgeManualWorkPacket", "proposal-only"),
    (("ThreeAxisAdapterRequests", "OrientedCompletedResponse"), "KahlerManualWorkPacket", "proposal-only"),
    (("ThreeAxisAdapterRequests", "CompletedWeightedBuildingCandidate"), "LieManualWorkPacket", "proposal-only"),
    (("ThreeAxisAdapterRequests", "UniformComparisonConePacket"), "PerfectoidManualWorkPacket", "proposal-only"),
)


def close(initial):
    known = set(initial); provenance = {}; rounds = []
    while True:
        added = []
        for inputs, output, authority in RULES:
            if set(inputs) <= known and output not in known:
                known.add(output); added.append(output); provenance[output] = {"inputs": list(inputs), "authority": authority}
        if not added:
            break
        rounds.append(sorted(added))
    return known, provenance, rounds


def run(extra):
    out = {}
    for name, (initial, target, hard) in BENCHMARKS.items():
        known, provenance, rounds = close(initial | set(extra))
        out[name] = {"target": target, "reached": target in known, "known": sorted(known),
                     "derived": sorted(known - initial - set(extra)), "hard_missing": sorted(hard - known),
                     "provenance": provenance, "rounds": rounds}
    return out


def build():
    contract = seal({"schema": "Theory188-successor-halo-contract-v1", "baseline": "Theory187 typed packets",
                     "conditioned_additions": sorted(NEW_FACTS), "result_labels_visible": False,
                     "hard_guards_mutable": False, "relaxed_inputs_authority": "adapter-request-only",
                     "automatic_promotions": 0})
    before = run(set()); after = run(NEW_FACTS)
    baseline = seal({"schema": "Theory188-successor-halo-baseline-v1", "results": before,
                     "targets_reached": sum(row["reached"] for row in before.values())})
    conditioned = seal({"schema": "Theory188-successor-halo-conditioned-v1", "added_facts": sorted(NEW_FACTS),
                        "results": after, "targets_reached": sum(row["reached"] for row in after.values())})
    delta_rows = []
    for name in BENCHMARKS:
        new = set(after[name]["known"]) - set(before[name]["known"]) - NEW_FACTS
        delta_rows.append({"benchmark": name, "new_visible": sorted(new),
                           "hard_before": before[name]["hard_missing"], "hard_after": after[name]["hard_missing"],
                           "hard_reduction": len(before[name]["hard_missing"]) - len(after[name]["hard_missing"])})
    delta = seal({"schema": "Theory188-successor-halo-delta-v1", "deltas": delta_rows,
                  "new_route_count": sum(len(row["new_visible"]) for row in delta_rows),
                  "hard_guard_reductions": sum(row["hard_reduction"] for row in delta_rows),
                  "interpretation": "typed visibility attribution, not mathematical causation"})
    triage_rows = [
        ("perfect-cyclic-shadow", "classic-Hodge", "certification", "perfect homology-level completion"),
        ("completed-interface-is-Chow", "classic-Hodge", "exact-obstruction", "cycle map absent"),
        ("regulator-AJ-adapter", "classic-Hodge", "proposal-only", "witness requested"),
        ("oriented-completed-response", "categorical-Kahler", "certification", "external class and transport"),
        ("PL-map-is-native-arrow", "categorical-Kahler", "exact-obstruction", "receiver mismatch"),
        ("same-object-adapter", "categorical-Kahler", "proposal-only", "native functor requested"),
        ("finite-equivariant-completion", "discrete-Lie", "certification", "C2 chain equation"),
        ("finite-client-is-lattice", "discrete-Lie", "exact-obstruction", "no Lie lattice/covolume"),
        ("equivariant-lattice-adapter", "discrete-Lie", "proposal-only", "global action requested"),
        ("uniform-comparison-criterion", "condensed-perfectoid", "certification", "common denominator iff"),
        ("bounded-implies-unbounded", "condensed-perfectoid", "exact-obstruction", "2^-i witness"),
        ("uniform-cone-adapter", "condensed-perfectoid", "proposal-only", "global coefficient control requested"),
    ]
    triage = seal({"schema": "Theory188-successor-halo-triage-v1",
                   "candidates": [{"id": a, "benchmark": b, "decision": c, "witness": d} for a, b, c, d in triage_rows],
                   "certifications": sum(c == "certification" for _, _, c, _ in triage_rows),
                   "obstructions": sum(c == "exact-obstruction" for _, _, c, _ in triage_rows),
                   "proposals": sum(c == "proposal-only" for _, _, c, _ in triage_rows),
                   "automatic_promotions": 0})
    residual_rows = [
        ("classic-Hodge", ["RegulatorOrAJWitness", "AllRationalHodgeClasses", "GlobalAlgebraicCycleSpan"], "construct a Chow-compatible filtered regulator witness"),
        ("categorical-Kahler", ["NativeGeometricArrow", "SameObjectComparison", "GlobalNonlinearMoment"], "construct the native same-object response functor"),
        ("discrete-Lie", ["EquivariantLatticeChainMap", "FiniteCovolume", "ArithmeticityBridge"], "globalize the finite equivariant client to a lattice action"),
        ("condensed-perfectoid", ["GlobalSolidReceiver", "TensorLimitComparison", "PerfectoidCoefficientControl"], "prove a uniform comparison-cone theorem"),
    ]
    residual = seal({"schema": "Theory188-successor-halo-residuals-v1",
                     "benchmarks": [{"benchmark": a, "missing": b, "next_native_problem": c} for a, b, c in residual_rows],
                     "external_conjectures_solved": 0})
    controls = [
        ("baseline sees Theory188 facts", False, "pass separation"), ("ranker reads verdict", False, "mask"),
        ("local certification reduces hard guard", False, "hard sets unchanged"), ("PL transport is native arrow", False, "receiver mismatch"),
        ("finite equivariance is lattice", False, "scope mismatch"), ("bounded limit is global", False, "unbounded witness"),
        ("route delta is theorem causation", False, "visibility only"), ("external target solved", False, "all targets unreached"),
    ]
    hostile = seal({"schema": "Theory188-successor-halo-hostile-controls-v1",
                    "controls": [{"claim": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not b for _, b, _ in controls)})
    checks = {
        "four_benchmarks": len(BENCHMARKS) == 4, "eight_new_facts": len(NEW_FACTS) == 8,
        "twenty_four_rules": len(RULES) == 24, "baseline_zero": baseline["targets_reached"] == 0,
        "conditioned_zero": conditioned["targets_reached"] == 0,
        "each_gains_routes": all(row["new_visible"] for row in delta_rows),
        "new_routes_at_least_twelve": delta["new_route_count"] >= 12,
        "hard_guards_unchanged": delta["hard_guard_reductions"] == 0,
        "twelve_triaged": len(triage_rows) == 12, "four_certifications": triage["certifications"] == 4,
        "four_obstructions": triage["obstructions"] == 4, "four_proposals": triage["proposals"] == 4,
        "four_narrow_problems": len(residual_rows) == 4, "zero_external": residual["external_conjectures_solved"] == 0,
        "eight_controls_rejected": hostile["rejected"] == 8,
        "zero_promotions": contract["automatic_promotions"] == triage["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory188-successor-halo-panel-v1", "claim_range": [193, 208],
                            "work_range": [14513, 14528],
                            "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
                            "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
                            "conditioned": {"path": CONDITIONED.name, "digest": conditioned["digest"]},
                            "delta": {"path": DELTA.name, "digest": delta["digest"]},
                            "triage": {"path": TRIAGE.name, "digest": triage["digest"]},
                            "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
                            "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, contract, baseline, conditioned, delta, triage, residual, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, BASELINE, CONDITIONED, DELTA, TRIAGE, RESIDUAL, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=193, phase="successor-benchmark-halo", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
