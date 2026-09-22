#!/usr/bin/env python3
"""A guarded higher comparison cell for the two Courtade--Kumar proof routes."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory234_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    bellman = load("theory234-bellman.json")
    markov = load("theory234-markov.json")
    extremal = load("theory234-extremal-fold.json")

    bellman_route = [
        "BooleanFunction", "CoordinateSection", "FourMomentPacket",
        "InfimalCostEnvelope", "BellmanSubsolution", "CubeInduction",
        "EntropySemigroupIntegral", "CourtadeKumarBound",
    ]
    spectral_route = [
        "BooleanFunction", "MonotoneCompression", "ConditionalExpectation",
        "ResponseComplement", "DirichletCharge", "SquareCompletion",
        "EntropyProductionIntegral", "CourtadeKumarBound",
    ]
    common_boundary = [
        "Boolean noise semigroup", "coordinate sections", "entropy deficit",
        "edge/Dirichlet energy", "dictator extremizing section",
    ]
    clients = bellman["independent_finite_clients"]
    margins = [Fraction(row["certified_margin_lower"]) for row in clients]

    result = seal({
        "schema": "Theory234-Bellman-spectral-comparison-cell-v1",
        "routes": {"four_moment_Bellman": bellman_route,
                   "response_complete_spectral": spectral_route},
        "common_boundary": common_boundary,
        "comparison_cell": {
            "status": "guarded higher cell with a common source and endpoint; not a proof equivalence",
            "shared_mechanism": "both integrate a local entropy-production inequality along the same Boolean noise semigroup",
            "different_middle_objects": {
                "Bellman": "unrestricted coupling fibres, four moments, and an infimal cost envelope",
                "spectral": "conditional expectation, Fourier complement energy, and square completion",
            },
            "candidate_bridge": "convex duality between the four-moment infimum and a response-complete spectral lower certificate",
            "missing_native_input": "an explicit dual optimizer or natural transformation matching the two local residual ledgers",
            "noncommutativity_residual": "agreement of endpoints does not identify zeta-R_B with the outside-mode spectral charge",
        },
        "exact_shared_clients": {
            "dimensions_and_crossovers": [[row["dimension"], row["crossover"]] for row in clients],
            "all_dictators_equal": all(row["all_dictators_same_interval"] for row in clients),
            "all_nondictators_strict": all(row["all_nondictators_strict"] for row in clients),
            "minimum_certified_margin": str(min(margins)),
            "linear_projection_exact": markov["BooleanCube"]["linear_offblock_zero"],
            "nonlinear_projection_residual_positive": markov["BooleanCube"]["majority_response"]["certified_nonlinear_entropy_residual"][0] > 0,
        },
        "fold_dictionary": {
            "four_moment_map": "order-enriched fold; q_! is native even when the raw cost does not descend",
            "conditional_expectation": "response-complete fold; retain P_K h and (I-P_K)h",
            "noise_semigroup": "stochastic nested fold; entropy production is its additive cocycle",
            "cube_induction": "nested coordinate fold; the Bellman increment telescopes",
            "Schur_elimination": extremal["quadratic_client"]["consequence"],
        },
        "new_search_schema": {
            "name": "ExtremalResponseComparison",
            "inputs": ["CostFibrePacket", "ResponseCompleteProjection", "SharedSemigroup"],
            "output": "GuardedComparisonCell",
            "guards": ["same endpoint observer", "same semigroup normalization",
                       "infimum direction retained", "response complement retained"],
            "success_condition": "construct a dual certificate identifying or bounding both residual ledgers",
            "failure_output": "typed comparison residual, never an inferred equality",
        },
        "hostile_controls": {
            "endpoint_only": "two proofs of one theorem need not have equivalent intermediate objects",
            "four_moments_as_exact_cost": "refuted by the aligned/crossed coupling client",
            "projection_without_complement": "misses the certified majority entropy residual",
            "spectrum_without_semigroup": "does not provide the entropy-production integral",
            "numerical_margin_as_general_proof": "the n=2,3 clients do not establish all dimensions",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "routes_share_endpoints": bellman_route[0] == spectral_route[0] and bellman_route[-1] == spectral_route[-1],
        "routes_have_distinct_interiors": set(bellman_route[1:-1]) != set(spectral_route[1:-1]),
        "five_common_boundary_objects": len(common_boundary) == 5,
        "four_exact_clients": len(clients) == 4,
        "finite_margins_positive": min(margins) > 0,
        "linear_and_nonlinear_distinguished": result["exact_shared_clients"]["linear_projection_exact"] and result["exact_shared_clients"]["nonlinear_projection_residual_positive"],
        "candidate_bridge_not_promoted": "missing_native_input" in result["comparison_cell"] and "not a proof equivalence" in result["comparison_cell"]["status"],
        "five_hostile_controls": len(result["hostile_controls"]) == 5,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-comparison-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-comparison.json", result)
        write_json(ROOT / "theory234-comparison-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "comparison": result["comparison_cell"],
                      "schema": result["new_search_schema"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
