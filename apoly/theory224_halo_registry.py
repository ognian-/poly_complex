#!/usr/bin/env python3
"""Stable standing-client registry for the incremental benchmark halo."""
from __future__ import annotations

import argparse
import json

from theory224_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def obligation(identifier, expected_type, statement, discharge_test):
    return {"id": identifier, "expected_type": expected_type,
            "statement": statement, "discharge_test": discharge_test,
            "status": "open"}


TYPE_GUARDS = {
    "classical-hodge": {
        "coefficient": "Q-cycle and Q-Hodge class; no C-only coercion",
        "domain": "smooth projective complex variety named by the candidate",
        "branch": "not applicable unless an analytic adapter introduces one",
        "grading": "codimension p versus Hodge bidegree (p,p)",
        "variance": "cycle class is covariant for proper push and contravariant for flat pull",
        "receiver": "Chow-to-filtered-period comparison on the same object",
    },
    "categorical-kahler": {
        "coefficient": "receiver-declared real/complex coefficient object; no silent base change",
        "domain": "the same categorical Kahler carrier on both sides",
        "branch": "retain any logarithmic or analytic branch introduced by a response model",
        "grading": "response order, cohomological degree, and categorical rank kept separate",
        "variance": "naturality direction fixed by the named conjecture arrows",
        "receiver": "native geometric/categorical receiver, not a freely adjoined diagram",
    },
    "discrete-lie": {
        "coefficient": "declared integral/real/local-field module; localization is explicit",
        "domain": "named lattice action and building/boundary",
        "branch": "Cartan chamber and place are retained",
        "grading": "cell degree separate from trace rank and root length",
        "variance": "equivariant maps preserve action and augmentation",
        "receiver": "measurable/global building morphism with rigidity hypotheses",
    },
    "condensed-perfectoid": {
        "coefficient": "named condensed/solid coefficient ring with completed tensor explicit",
        "domain": "specified perfectoid tower and site",
        "branch": "untilt/place choices retained when present",
        "grading": "cohomological degree separate from tower filtration",
        "variance": "pullback, base change, limits, and tensor directions declared",
        "receiver": "solid/condensed category with effective descent",
    },
}


def client(identifier, stress_test, subproblem, target, interfaces, obligations,
           debts, forbidden, shapes, hostiles, parent, snapshot_pins):
    residuals = [{"obligation_id": row["id"], "ast": {
        "op": "missing-native-output", "expected_type": row["expected_type"],
        "test": row["discharge_test"]}} for row in obligations]
    return seal({
        "schema": "BenchmarkClientSpec-v2",
        "client_id": identifier,
        "spec_version": 2,
        "stress_test": stress_test,
        "current_subproblem": subproblem,
        "target_interface": target,
        "initial_interfaces": interfaces,
        "hard_obligations": obligations,
        "soft_adapter_debts": debts,
        "forbidden_relaxations": forbidden,
        "admissible_construction_shapes": shapes,
        "search_modes": ["exact", "guarded", "abductive", "multiscale", "spectral", "automata"],
        "hostile_controls": hostiles,
        "type_guards": TYPE_GUARDS[identifier],
        "authoritative_atlas_interfaces": [
            {"sort": sort, "state": "required; evidence and authority resolved per run"}
            for sort in interfaces],
        "normalized_residuals": residuals,
        "proof_forest": {
            "roots": [f"theory223-benchmark:{identifier}"]
                + [f"obligation:{row['id']}" for row in obligations],
            "retention": "all routes retained; shortest route is never the sole record",
        },
        "version_pins": snapshot_pins,
        "search_bounds": {
            "sentinel": "one blind and one conditioned bounded pass",
            "deep_lane": "only after an explicit trigger and within campaign budget",
            "promotion": "manual adjudication plus named discharge certificate",
        },
        "source_scope": "project results and pinned primary sources only",
        "previous_packet_digest": parent,
        "reopening_policy": "a new typed interface, strict residual reduction, exact obstruction, or matching source theorem",
        "authority": "standing-client specification; no benchmark claim",
        "automatic_promotions": 0,
    })


def specs(prior_specs, snapshot_pins):
    shared_shapes = ["map", "span", "cospan", "cone", "fibre", "completion",
                     "relative quotient", "higher commuting diagram"]
    return [
        client(
            "classical-hodge",
            "turn analytic/topological/cohomological witnesses into global algebraic cycles",
            "separate all-n positivity and period evidence from algebraicity and effectivity",
            "GlobalAlgebraicCycleRealization",
            ["SelectedHodgeClass", "FilteredPeriodPacket", "ChowCarrier", "PositivityWall"],
            [
                obligation("HODGE-CYCLE-CLASS-PASSAGE", "CycleClassMap",
                    "construct a coefficient-correct Chow-to-Hodge passage", "an executable cycle-class map commutes with comparison"),
                obligation("HODGE-GLOBAL-CYCLE-SPAN", "AlgebraicCycleFamily",
                    "produce algebraic cycles spanning every targeted rational Hodge class", "a guarded family covers the full target class space"),
                obligation("HODGE-FILTERED-PERIOD", "FilteredPeriodComparison",
                    "transport the cycle through the filtered period comparison", "the comparison square commutes with filtration and coefficients"),
            ],
            ["higher-Chow boundary", "algebraicity/effectivity certificate", "global family transport"],
            ["positivity implies algebraicity", "observer equality implies a native cycle", "complex coefficients replace rationality"],
            shared_shapes,
            ["transcendental Hodge class control", "coefficient mismatch", "local period match without global cycle"],
            prior_specs["classical-hodge"]["digest"], snapshot_pins),
        client(
            "categorical-kahler",
            "test higher coherence, response jets, and native categorical reconstruction",
            "construct an off-diagonal response with a conjecture-specific geometric receiver",
            "NativeCategoricalKahlerComparison",
            ["ResponseJet", "OperationalHigherDiagram", "HarmonicCarrier", "MomentPacket"],
            [
                obligation("KAHLER-OFF-DIAGONAL-RESPONSE", "OffDiagonalResponse",
                    "construct the missing off-diagonal response component", "the full response matrix satisfies the named identity"),
                obligation("KAHLER-NATIVE-GEOMETRIC-ARROW", "GeometricMorphism",
                    "realize the formal response by a native geometric arrow", "the arrow exists in the conjecture receiver, not only freely"),
                obligation("KAHLER-SAME-OBJECT-COMPARISON", "SameObjectComparison",
                    "identify both constructions on the same carrier", "a typed comparison preserves all object data"),
                obligation("KAHLER-NONLINEAR-MOMENT", "NonlinearMomentCorrespondence",
                    "upgrade infinitesimal response to the nonlinear moment relation", "the nonlinear correspondence is natural and receiver-valid"),
            ],
            ["indexed response-state transition", "dagger-compatible functor", "higher coherence filler"],
            ["diagonal data determines off-diagonal data", "formal filler is native", "finite jet proves nonlinear identity"],
            shared_shapes,
            ["same dimensions but different carrier", "failed naturality square", "positive local response without global reconstruction"],
            prior_specs["categorical-kahler"]["digest"], snapshot_pins),
        client(
            "discrete-lie",
            "test equivariant actions, buildings, rigidity, and measurable globalization",
            "pass from typed rank-two/apartment data to a genuine equivariant global object",
            "EquivariantGlobalization",
            ["ActionGroupoid", "BuildingApartment", "CartanDefect", "TraceRankPacket"],
            [
                obligation("LIE-EQUIVARIANT-CHAIN-MAP", "EquivariantChainMap",
                    "construct an action-compatible chain comparison", "the map commutes with incidence and every registered action"),
                obligation("LIE-MEASURABLE-BOUNDARY-MAP", "MeasurableBoundaryMap",
                    "realize the candidate on the measurable boundary", "measurability and equivariance hold almost everywhere"),
                obligation("LIE-APARTMENT-GLOBALIZATION", "GlobalBuildingMorphism",
                    "glue rank-two apartment maps across panels", "all overlap and opposition coherences vanish natively"),
                obligation("LIE-COVOLUME-ARITHMETICITY", "RigidityRealization",
                    "recover the ambient algebraic/rigidity conclusion", "the resulting map satisfies the theorem's lattice and field hypotheses"),
            ],
            ["equivariant solidification", "rank-two residue coherence", "Cartan/Jordan compatibility"],
            ["finite apartment implies globalization", "spectral gap alone implies rigidity", "bare quotient forgets stabilizers"],
            shared_shapes,
            ["one-apartment false positive", "stabilizer erasure", "bounded Cartan defect without algebraic extension"],
            prior_specs["discrete-lie"]["digest"], snapshot_pins),
        client(
            "condensed-perfectoid",
            "test descent, completion, infinite limits, and coefficient transport",
            "construct a finite-free comparison that survives solid base change and perfectoid limits",
            "PerfectoidComparisonNerve",
            ["CondensedObject", "FiniteFreeComparison", "SolidBaseChange", "PerfectoidTower"],
            [
                obligation("COND-FINITE-FREE-COMPARISON", "FiniteFreeCondensedComparison",
                    "prove the comparison on the finite-free generating class", "the natural comparison is an isomorphism with source hypotheses"),
                obligation("COND-SOLID-BASE-CHANGE", "SolidBaseChange",
                    "transport the comparison through solid coefficients", "base change preserves the comparison and its topology"),
                obligation("COND-TENSOR-LIMIT-EXCHANGE", "TensorLimitExchange",
                    "justify tensor/limit exchange in the chosen category", "the exchange morphism is an equivalence under named completeness guards"),
                obligation("COND-PERFECTOID-REALIZATION", "PerfectoidRealization",
                    "realize the comparison on the perfectoid tower", "descent and limit coherences produce the target global section"),
            ],
            ["trace-preserving base change", "ComparisonNerve descent", "completed coefficient transport"],
            ["ordinary tensor equals completed tensor", "finite-free result extends without continuity", "local sections automatically descend"],
            shared_shapes,
            ["infinite-rank tensor/product failure", "nonuniform finite-stage family", "descent cocycle without effective gluing"],
            prior_specs["condensed-perfectoid"]["digest"], snapshot_pins),
    ]


def build(write=False):
    previous = load("theory223-benchmarks.json")
    prior_specs = {name: load(f"benchmark-clients/{name}-v1.json") for name in TYPE_GUARDS}
    snapshot_pins = {
        "project_commit": "f70f5005f1fb327b637f2aeb6c7bff7b2aed29b3",
        "atlas_semantic_digest": "039947e2c430d2e7e778744470a8a73532d6a9fd645859e51693ecc49336e284",
        "grammar_digest": "2bed813e7bee3b3cd469d54f58f17bcd845f65febb0cc5012c4105a3a38585a7",
        "source_policy": "primary-source versions pinned by each evidence packet",
    }
    clients = specs(prior_specs, snapshot_pins)
    entries = [{"client_id": row["client_id"],
                "path": f"benchmark-clients/{row['client_id']}-v2.json",
                "digest": row["digest"], "spec_version": row["spec_version"]}
               for row in clients]
    manifest_v1 = load("benchmark-clients/manifest-v1.json") if (
        ROOT / "benchmark-clients/manifest-v1.json").exists() else load("benchmark-clients/manifest.json")
    manifest = seal({"schema": "BenchmarkClientManifest-v2", "registry_version": 2,
        "parent_benchmark_digest": previous["digest"], "clients": entries,
        "previous_manifest_digest": manifest_v1["digest"],
        "policy": "stable identities, append-only specification versions, fresh agents",
        "automatic_promotions": 0})
    result = seal({"schema": "Theory224-standing-benchmark-registry-v2",
        "manifest": manifest["digest"], "client_count": len(clients),
        "hard_obligation_count": sum(len(row["hard_obligations"]) for row in clients),
        "client_ids": [row["client_id"] for row in clients],
        "authority": "protocol infrastructure, not progress on the four benchmarks",
        "automatic_promotions": 0})
    obligation_ids = [item["id"] for row in clients for item in row["hard_obligations"]]
    checks = {
        "four_standing_clients": len(clients) == 4,
        "stable_unique_client_ids": len(set(result["client_ids"])) == 4,
        "unique_obligation_ids": len(obligation_ids) == len(set(obligation_ids)) == 15,
        "every_spec_digest_valid": all(valid_digest(row) for row in clients),
        "every_obligation_has_discharge_test": all(item["discharge_test"]
            for row in clients for item in row["hard_obligations"]),
        "every_spec_has_six_type_guards": all(len(row["type_guards"]) == 6 for row in clients),
        "every_spec_has_normalized_residuals": all(
            len(row["normalized_residuals"]) == len(row["hard_obligations"]) for row in clients),
        "every_spec_has_proof_forest_and_versions": all(
            row["proof_forest"]["roots"] and row["version_pins"] for row in clients),
        "every_client_has_hostiles": all(row["hostile_controls"] for row in clients),
        "manifest_digest_valid": valid_digest(manifest),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-halo-registry-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "benchmark-clients/manifest-v1.json", manifest_v1)
        for row, entry in zip(clients, entries):
            write_json(ROOT / entry["path"], row)
        write_json(ROOT / "benchmark-clients/manifest.json", manifest)
        write_json(ROOT / "theory224-halo-registry.json", result)
        write_json(ROOT / "theory224-halo-registry-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "clients": result["client_ids"],
                      "hard_obligations": result["hard_obligation_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
