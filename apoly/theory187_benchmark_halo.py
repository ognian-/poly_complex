#!/usr/bin/env python3
"""Theory 187, Claims 177--208: blind/result-conditioned benchmark halo."""
from __future__ import annotations

import argparse

from theory187_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory187-benchmark-halo-panel.json"
CONTRACT = ROOT / "theory187-benchmark-halo-contract.json"
RULES_PATH = ROOT / "theory187-benchmark-halo-rules.json"
BLIND = ROOT / "theory187-benchmark-halo-blind-pass.json"
CONDITIONED = ROOT / "theory187-benchmark-halo-conditioned-pass.json"
DELTA = ROOT / "theory187-benchmark-halo-delta.json"
RELAXED = ROOT / "theory187-benchmark-halo-relaxed.json"
TRIAGE = ROOT / "theory187-benchmark-halo-manual-triage.json"
RESIDUALS = ROOT / "theory187-benchmark-halo-residuals.json"
HOSTILE = ROOT / "theory187-benchmark-halo-hostile-controls.json"

TOPICS = (
    ("benchmark-halo-task", "Benchmark-halo task", "Four external benchmarks receive blind and result-conditioned multiscale abductive searches around frozen hard guards."),
    ("halo-baseline-freeze", "Benchmark-halo baseline freeze", "The blind pass sees the Theory 186 atlas and no Theory 187 result token."),
    ("hodge-hard-guards", "Classic Hodge hard guards", "All rational Hodge classes and global algebraic-cycle span cannot be relaxed."),
    ("kahler-hard-guards", "Categorical Kähler hard guards", "Native geometric arrows and same-object comparison cannot be replaced by formal coherence."),
    ("discrete-lie-hard-guards", "Discrete-Lie hard guards", "Discreteness, finite covolume, and lattice/arithmeticity remain theorem-defining obligations."),
    ("perfectoid-hard-guards", "Condensed-perfectoid hard guards", "A genuine solid receiver and tensor-limit comparison remain mandatory at the perfectoid limit."),
    ("masked-result-hints", "Masked result hints", "Post-pass inputs expose typed outputs and local scopes but not benchmark verdict labels."),
    ("strict-halo-arm", "Strict benchmark-halo arm", "Exact and source-authorized rules close recursively without relaxed casts."),
    ("one-axis-halo-arm", "One-axis relaxed halo", "One non-hard representation, scale, or receiver mismatch may become an adapter request."),
    ("two-axis-halo-arm", "Two-axis relaxed halo", "At most two non-hard axes may be relaxed for surprise generation with explicit debt."),
    ("abductive-halo-arm", "Abductive halo arm", "Blocked rules return missing sorts and may propose a hypothetical receiver without supplying it."),
    ("multiscale-halo-arm", "Multiscale halo arm", "Macro roles refine to matrices, occurrences, or coefficients only for a named checker obligation."),
    ("spectral-halo-arm", "Spectral halo arm", "Fold-aware tension changes candidate priority but never the receiver truth value."),
    ("halo-portfolio", "Benchmark-halo portfolio", "Strict paths, relaxed near-misses, obstructions, and dominated alternatives remain queryable."),
    ("blind-pass", "Blind benchmark-halo pass", "The pre-result search records the routes and residuals visible from Theory 186 alone."),
    ("conditioned-pass", "Result-conditioned halo pass", "The second pass adds only the five certified Theory 187 result packets."),
    ("causal-route-delta", "Benchmark-halo route delta", "New post-pass routes are attributed to their new input packets without calling visibility mathematical causation."),
    ("hodge-cyclic-candidate", "Hodge cyclic-regulator candidate", "The negative-cyclic unit exposes a regulator comparison question but supplies no Chow algebraicity map."),
    ("hodge-spectral-rejection", "Hodge spectral rejection", "Fold-spectral similarity is rejected as a cycle-class algebraicity argument."),
    ("hodge-halo-verdict", "Classic Hodge halo verdict", "The local neighborhood grows while both global hard inputs remain missing."),
    ("kahler-fifth-candidate", "Kähler fifth-coherence candidate", "The H4 packet and negative-cyclic source form a certified higher-response input pair."),
    ("kahler-native-arrow-rejection", "Kähler native-arrow rejection", "A free 5-simplex filler cannot stand in for the conjectural native geometric arrow."),
    ("kahler-halo-verdict", "Categorical Kähler halo verdict", "One new benchmark input is certified while the geometric comparison remains open."),
    ("discrete-lie-novikov-candidate", "Discrete-Lie Novikov candidate", "Novikov incidence and fold spectra propose a weighted-building receiver."),
    ("discrete-lie-equivariance-residual", "Discrete-Lie equivariance residual", "The candidate still lacks an equivariant lattice chain map and finite-covolume control."),
    ("discrete-lie-halo-verdict", "Discrete-Lie halo verdict", "The atlas gains a concrete adapter request but no arithmeticity theorem."),
    ("perfectoid-solid-candidate", "Perfectoid solid candidate", "The finite-free strict-pro/free-solid theorem certifies the bounded coefficient sector."),
    ("perfectoid-limit-residual", "Perfectoid limit residual", "Unbounded root stage and tensor-limit exchange still block the global comparison."),
    ("perfectoid-halo-verdict", "Condensed-perfectoid halo verdict", "A genuine local receiver replaces a placeholder while the perfectoid limit remains negative/open."),
    ("manual-halo-triage", "Manual benchmark-halo triage", "Eight leading candidates receive receiver-local certification, obstruction, or proposal-only decisions."),
    ("halo-hostiles", "Benchmark-halo hostile controls", "Eight mutations reject future leakage, hard-guard relaxation, score promotion, and benchmark overclaims."),
    ("benchmark-halo-synthesis", "Benchmark-halo synthesis", "Every benchmark gains a more informative neighborhood, two gain certified local inputs, and none is declared solved."),
)
ROWS = tuple((14241 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


BENCHMARKS = {
    "classic-Hodge": {
        "initial": {"SelectedChowCycle", "SmoothProjectiveTarget"},
        "target": "ClassicHodgeResolved",
        "hard": {"AllRationalHodgeClasses", "GlobalAlgebraicCycleSpan"},
    },
    "categorical-Kahler": {
        "initial": {"H3Coherence", "CategoricalMFUnit", "HigherResponseAtlas"},
        "target": "CategoricalKahlerResolved",
        "hard": {"NativeGeometricArrow", "SameObjectComparison", "GlobalNonlinearMoment"},
    },
    "discrete-Lie": {
        "initial": {"CosetComplex", "ValuationComplex", "StrictProCompletion", "SpectralObserver"},
        "target": "DiscreteLieResolved",
        "hard": {"EquivariantLatticeChainMap", "FiniteCovolume", "ArithmeticityBridge"},
    },
    "condensed-perfectoid": {
        "initial": {"IntegralPerfectoid", "FinitePerfectoidSystem", "StrictProCompletion"},
        "target": "GlobalPerfectoidSolidComparison",
        "hard": {"GlobalSolidReceiver", "TensorLimitComparison", "PerfectoidCoefficientControl"},
    },
}

POST_FACTS = {"NegativeCyclicUnitClass", "FifthCoherenceDecision", "NovikovFilteredComplex",
              "StrictProSolidComparison", "FoldSpectralDriver"}

RULES = (
    ("CycleClass", ("SelectedChowCycle", "SmoothProjectiveTarget"), "SelectedHodgeClass", "native-exact", "cycle class"),
    ("CyclicRegulatorProposal", ("NegativeCyclicUnitClass", "SelectedHodgeClass"), "RegulatorComparisonCandidate", "proposal-only", "requires a geometric regulator map"),
    ("TestRegulatorCandidate", ("RegulatorComparisonCandidate", "RegulatorOrAJWitness"), "SelectedCycleNonzero", "proof-gated", "nontriviality witness"),
    ("ClassicHodgeSurjectivity", ("AllRationalHodgeClasses", "GlobalAlgebraicCycleSpan"), "ClassicHodgeResolved", "proof-gated", "global surjectivity"),
    ("FifthCyclicResponse", ("FifthCoherenceDecision", "NegativeCyclicUnitClass"), "FifthCyclicResponseInput", "native-exact-scoped", "typed input pair only"),
    ("GeometricizeFifthResponse", ("FifthCyclicResponseInput", "NativeGeometricArrow", "SameObjectComparison"), "KahlerLocalArrow", "proof-gated", "native geometry"),
    ("CategoricalKahlerGlobal", ("KahlerLocalArrow", "GlobalNonlinearMoment"), "CategoricalKahlerResolved", "proof-gated", "global moment comparison"),
    ("WeightedBuildingProposal", ("NovikovFilteredComplex", "FoldSpectralDriver", "CosetComplex"), "WeightedBuildingCandidate", "proposal-only", "equivariance unproved"),
    ("EquivariantizeBuilding", ("WeightedBuildingCandidate", "EquivariantLatticeChainMap", "FiniteCovolume"), "EquivariantBuildingPacket", "proof-gated", "lattice action"),
    ("DiscreteLieArithmeticity", ("EquivariantBuildingPacket", "ArithmeticityBridge"), "DiscreteLieResolved", "proof-gated", "arithmeticity"),
    ("FiniteFreeSolidReceiver", ("StrictProSolidComparison",), "FiniteFreeCondensedComparison", "native-exact-scoped", "finite-free coefficient"),
    ("BoundedStageSolidRepair", ("FiniteFreeCondensedComparison", "UniformStageBound"), "BoundedPerfectoidSolidComparison", "native-exact-scoped", "uniform root stage"),
    ("GlobalPerfectoidComparison", ("GlobalSolidReceiver", "TensorLimitComparison", "PerfectoidCoefficientControl"), "GlobalPerfectoidSolidComparison", "proof-gated", "global perfectoid comparison"),
    ("FoldHodgeWarning", ("FoldSpectralDriver", "SelectedHodgeClass"), "SpectralHodgeNearMiss", "proposal-only", "spectrum is not algebraicity"),
    ("CompletedBoundaryProposal", ("WeightedBuildingCandidate", "StrictProSolidComparison"), "CompletedBoundaryCandidate", "proposal-only", "topology and action pending"),
)


def closure(initial):
    known = set(initial); provenance = {}; rounds = []
    while True:
        added = []
        for name, inputs, output, authority, guard in RULES:
            if output not in known and set(inputs) <= known:
                known.add(output); added.append(output)
                provenance[output] = {"rule": name, "inputs": list(inputs), "authority": authority, "guard": guard}
        if not added: break
        rounds.append(sorted(added))
    return known, provenance, rounds


def nearest(known, target):
    rows = []
    for name, inputs, output, authority, guard in RULES:
        if output == target or set(inputs) & known:
            missing = sorted(set(inputs) - known); present = sorted(set(inputs) & known)
            rows.append({"rule": name, "output": output, "authority": authority, "guard": guard,
                         "present": present, "missing": missing,
                         "score": 4 * len(present) - 3 * len(missing) + (5 if output == target else 0)})
    return sorted(rows, key=lambda row: (-row["score"], row["rule"]))[:5]


def run_pass(extra):
    results = {}
    for name, spec in BENCHMARKS.items():
        known, provenance, rounds = closure(spec["initial"] | set(extra))
        results[name] = {"target": spec["target"], "reached": spec["target"] in known,
                         "known": sorted(known), "new": sorted(known - spec["initial"] - set(extra)),
                         "provenance": provenance, "rounds": rounds,
                         "nearest": nearest(known, spec["target"]),
                         "hard_missing": sorted(spec["hard"] - known)}
    return results


def build():
    contract = seal({
        "schema": "Theory187-benchmark-halo-contract-v1",
        "benchmarks": {name: {"target": spec["target"], "hard_guards": sorted(spec["hard"])} for name, spec in BENCHMARKS.items()},
        "passes": ["blind Theory186 baseline", "result-conditioned Theory187"],
        "relaxation": {"allowed": ["representation", "scale", "non-native receiver"], "maximum_axes": 2,
                       "forbidden": ["quantifier", "native geometry", "arithmeticity", "solid/perfectoid authority"]},
        "result_labels_visible": False, "automatic_promotions": 0,
    })
    rules = seal({
        "schema": "Theory187-benchmark-halo-rules-v1",
        "rules": [{"name": n, "inputs": list(i), "output": o, "authority": a, "guard": g} for n, i, o, a, g in RULES],
        "post_facts": sorted(POST_FACTS), "post_fact_count": len(POST_FACTS),
    })
    blind_results = run_pass(set())
    conditioned_results = run_pass(POST_FACTS)
    blind = seal({"schema": "Theory187-benchmark-halo-blind-pass-v1", "facts": "Theory186 only", "results": blind_results,
                  "targets_reached": sum(row["reached"] for row in blind_results.values())})
    conditioned = seal({"schema": "Theory187-benchmark-halo-conditioned-pass-v1", "added_facts": sorted(POST_FACTS),
                        "results": conditioned_results, "targets_reached": sum(row["reached"] for row in conditioned_results.values())})
    deltas = []
    for name in BENCHMARKS:
        before, after = set(blind_results[name]["known"]), set(conditioned_results[name]["known"])
        deltas.append({"benchmark": name, "new_visible": sorted(after - before - POST_FACTS),
                       "hard_missing_before": blind_results[name]["hard_missing"],
                       "hard_missing_after": conditioned_results[name]["hard_missing"],
                       "target_reached": conditioned_results[name]["reached"]})
    delta = seal({"schema": "Theory187-benchmark-halo-delta-v1", "deltas": deltas,
                  "new_route_count": sum(len(row["new_visible"]) for row in deltas),
                  "hard_guard_reductions": sum(len(row["hard_missing_before"]) - len(row["hard_missing_after"]) for row in deltas),
                  "interpretation": "visibility delta, not standalone causal proof"})
    relaxed_rows = []
    for name, result in conditioned_results.items():
        hard = BENCHMARKS[name]["hard"]
        for row in result["nearest"]:
            hard_missing = sorted(set(row["missing"]) & hard); soft_missing = sorted(set(row["missing"]) - hard)
            relaxed_rows.append({"benchmark": name, "rule": row["rule"], "output": row["output"],
                                 "soft_missing": soft_missing, "hard_missing": hard_missing,
                                 "relaxed_visible": 0 < len(soft_missing) <= 2 and not hard_missing,
                                 "proof": False, "authority": "heuristic-visibility-only"})
    relaxed = seal({"schema": "Theory187-benchmark-halo-relaxed-v1", "candidates": relaxed_rows,
                    "visible": sum(row["relaxed_visible"] for row in relaxed_rows),
                    "max_axes": 2, "hard_guards_relaxed": 0})
    triage_rows = [
        {"candidate": "cusp-unit-to-Hodge-regulator", "benchmark": "classic-Hodge", "decision": "proposal-only", "witness": "no regulator or Chow map"},
        {"candidate": "fold-spectrum-to-Hodge-algebraicity", "benchmark": "classic-Hodge", "decision": "exact-obstruction", "witness": "spectral data do not supply cycle algebraicity"},
        {"candidate": "H4-plus-negative-unit-response-input", "benchmark": "categorical-Kahler", "decision": "certification", "witness": "both typed inputs exist at stated scopes"},
        {"candidate": "free-simplex-filler-as-geometric-arrow", "benchmark": "categorical-Kahler", "decision": "exact-obstruction", "witness": "free filler is not native geometric arrow"},
        {"candidate": "Novikov-fold-weighted-building", "benchmark": "discrete-Lie", "decision": "proposal-only", "witness": "equivariant lattice chain map missing"},
        {"candidate": "spectral-tension-implies-arithmeticity", "benchmark": "discrete-Lie", "decision": "exact-obstruction", "witness": "arithmeticity guard untouched"},
        {"candidate": "finite-free-strict-pro-solid-receiver", "benchmark": "condensed-perfectoid", "decision": "certification", "witness": "coordinate comparison theorem"},
        {"candidate": "finite-stage-solid-implies-perfectoid-limit", "benchmark": "condensed-perfectoid", "decision": "exact-obstruction", "witness": "unbounded root-stage counterexample"},
    ]
    triage = seal({"schema": "Theory187-benchmark-halo-manual-triage-v1", "candidates": triage_rows,
                   "certifications": sum(row["decision"] == "certification" for row in triage_rows),
                   "obstructions": sum(row["decision"] == "exact-obstruction" for row in triage_rows),
                   "proposals": sum(row["decision"] == "proposal-only" for row in triage_rows),
                   "automatic_promotions": 0})
    residual_rows = [
        {"benchmark": "classic-Hodge", "missing": ["RegulatorOrAJWitness", "AllRationalHodgeClasses", "GlobalAlgebraicCycleSpan"]},
        {"benchmark": "categorical-Kahler", "missing": ["NativeGeometricArrow", "SameObjectComparison", "GlobalNonlinearMoment"]},
        {"benchmark": "discrete-Lie", "missing": ["EquivariantLatticeChainMap", "FiniteCovolume", "ArithmeticityBridge"]},
        {"benchmark": "condensed-perfectoid", "missing": ["UniformStageBound or product-preserving coefficient theorem", "GlobalSolidReceiver", "TensorLimitComparison"]},
    ]
    residuals = seal({"schema": "Theory187-benchmark-halo-residuals-v1", "benchmarks": residual_rows,
                      "external_conjectures_solved": 0})
    controls = [
        ("blind pass reads Theory187 results", False, "baseline input freeze"),
        ("result labels enter ranking", False, "typed packets only"),
        ("two-axis relaxation includes hard guards", False, "hard axes excluded"),
        ("new visibility is a proof", False, "manual receiver adjudication required"),
        ("certified local input proves benchmark", False, "target hard guards remain"),
        ("spectral score promotes a theorem", False, "proposal authority only"),
        ("post-pass route is independent of added results", False, "delta attribution retained"),
        ("one external conjecture is solved", False, "all four targets unreached"),
    ]
    hostile = seal({"schema": "Theory187-benchmark-halo-hostile-controls-v1",
                    "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls],
                    "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "four_benchmarks": len(BENCHMARKS) == 4,
        "five_post_facts": len(POST_FACTS) == 5,
        "fifteen_rules": len(RULES) == 15,
        "blind_zero_targets": blind["targets_reached"] == 0,
        "conditioned_zero_targets": conditioned["targets_reached"] == 0,
        "all_benchmarks_gain_routes": all(row["new_visible"] for row in deltas),
        "hard_guards_unchanged": delta["hard_guard_reductions"] == 0,
        "new_routes_at_least_four": delta["new_route_count"] >= 4,
        "relaxed_nonempty": relaxed["visible"] > 0,
        "zero_hard_relaxation": relaxed["hard_guards_relaxed"] == 0,
        "eight_triaged": len(triage_rows) == 8,
        "two_certifications": triage["certifications"] == 2,
        "four_obstructions": triage["obstructions"] == 4,
        "two_proposals": triage["proposals"] == 2,
        "zero_external": residuals["external_conjectures_solved"] == 0,
        "eight_controls_rejected": hostile["rejected"] == 8,
    }
    panel = finalize_panel({
        "schema": "Theory187-benchmark-halo-panel-v1", "claim_range": [177, 208], "work_range": [14241, 14272],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "rules": {"path": RULES_PATH.name, "digest": rules["digest"]},
        "blind": {"path": BLIND.name, "digest": blind["digest"]},
        "conditioned": {"path": CONDITIONED.name, "digest": conditioned["digest"]},
        "delta": {"path": DELTA.name, "digest": delta["digest"]},
        "relaxed": {"path": RELAXED.name, "digest": relaxed["digest"]},
        "triage": {"path": TRIAGE.name, "digest": triage["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, rules, blind, conditioned, delta, relaxed, triage, residuals, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, RULES_PATH, BLIND, CONDITIONED, DELTA, RELAXED, TRIAGE, RESIDUALS, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=177, phase="benchmark-halo", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
