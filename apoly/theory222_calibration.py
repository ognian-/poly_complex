#!/usr/bin/env python3
"""Masked recovery, temporal holdout, hostile controls, and unseeded pilots."""
from __future__ import annotations

import argparse
import json

from theory222_common import ROOT, finalize_panel, load, seal, write_json
from theory222_hypergraph import RULES, synthesize


def masked(name, hidden, seeds, target, expected=True):
    rules = tuple(rule for rule in RULES if rule.name not in hidden)
    rows = synthesize(target, frozenset(seeds), rules=rules, depth=6, latent_budget=0)
    return {"name": name, "hidden_rules": sorted(hidden), "seeds": seeds, "target": target,
            "recovered": bool(rows), "expected": expected,
            "best": rows[0] if rows else None, "passed": bool(rows) == expected}


def build(write=False):
    search = load("theory222-hypergraph.json"); old = load("theory221-search.json")
    recoveries = [
        masked("hide-direct-Gram-adjoint", {"ConstructGramAdjoint"},
               ("PositiveFiniteReceiver", "FussCapCupAction"), "NonlocalAdjointCap"),
        masked("hide-direct-Gram-factor", {"FactorJoinGram"},
               ("EvenNCJoinSemilattice", "FiniteFussGramReceiver"), "AllDegreeGramFactorization"),
        masked("hide-free-envelope", {"FreeOneBoundaryEnvelope"},
               ("PositiveFiniteReceiver", "FussCapCupAction", "FussDihedralAction"), "FormalPlanarEnvelope"),
        masked("remove-only-pole-extractor", {"ExtractPoleIncidence"},
               ("TraceSpectralMeasure", "BranchChoice", "FoxParameterPacket"), "PoleIncidence", False),
    ]
    old_outputs = {row.get("output") for row in old["strict_portfolio"] + old["relaxed_portfolio"]}
    temporal = [{"target": target, "present_in_Theory221_portfolio": target in old_outputs,
                 "present_in_Theory222_grammar": any(rule.output == target for rule in RULES)}
                for target in ("GramDiscriminant7", "NonlocalAdjointCap", "SquareZeroBarComplex",
                               "StagedMetaRule")]
    hostiles = [
        {"name": "positive-is-standard", "input": "PositiveFiniteReceiver", "target": "StandardInvariant",
         "rejected": not synthesize("StandardInvariant", frozenset({"PositiveFiniteReceiver"}), latent_budget=0)},
        {"name": "formal-is-native", "input": "FormalPlanarEnvelope", "target": "StandardInvariant",
         "rejected": not synthesize("StandardInvariant", frozenset({"FormalPlanarEnvelope"}), latent_budget=0)},
        {"name": "wall-is-Hodge", "input": "GramDiscriminant7", "target": "HodgeBenchmark",
         "rejected": not synthesize("HodgeBenchmark", frozenset({"GramDiscriminant7"}), latent_budget=0)},
        {"name": "bar-is-torsion", "input": "SquareZeroBarComplex", "target": "L2Torsion",
         "rejected": not synthesize("L2Torsion", frozenset({"SquareZeroBarComplex"}), latent_budget=0)},
        {"name": "nonlocal-is-native", "input": "NonlocalAdjointCap", "target": "PositiveMarkovTrace",
         "rejected": not synthesize("PositiveMarkovTrace", frozenset({"NonlocalAdjointCap"}), latent_budget=0)},
        {"name": "orbit-is-building", "input": "FussDihedralTubeShadow", "target": "BuildingMorphism",
         "rejected": not synthesize("BuildingMorphism", frozenset({"FussDihedralTubeShadow"}), latent_budget=0)},
        {"name": "Mellin-is-contour", "input": "MellinPacket", "target": "AsymptoticExpansion",
         "rejected": not synthesize("AsymptoticExpansion", frozenset({"MellinPacket"}), latent_budget=0)},
        {"name": "provisional-is-reviewed", "input": "ProvisionalInterface", "target": "TechniqueSignature",
         "rejected": not synthesize("TechniqueSignature", frozenset({"ProvisionalInterface"}), latent_budget=0)},
    ]
    unseeded = []
    for row in search["strict_pair_portfolio"]:
        prefixes = {source.split("-")[0] + "-" + source.split("-")[1] if "-" in source else source
                    for source in row["sources"]}
        if len(prefixes) > 1 or len(set(row["sources"])) > 1:
            unseeded.append({**row, "admission": "shape-compatible disconnected-pair proposal",
                             "authority": "proposal-only"})
        if len(unseeded) == 24: break
    result = seal({
        "schema": "Theory222-synthesizer-calibration-v1",
        "parent": search["digest"], "masked_recovery": recoveries,
        "temporal_holdout": temporal, "hostile_controls": hostiles,
        "unseeded_disconnected_portfolio": unseeded,
        "interpretation": "recovery tests mechanism; only adjudicated unseeded seams test discovery",
        "automatic_promotions": 0,
    })
    checks = {
        "three_masked_intermediates_recovered": all(row["passed"] for row in recoveries),
        "masked_routes_are_composite": all(len(row["best"]["rules"]) >= 2 for row in recoveries[:3]),
        "negative_mask_not_hallucinated": recoveries[-1]["best"] is None,
        "temporal_targets_are_new": all(not row["present_in_Theory221_portfolio"] for row in temporal),
        "temporal_targets_now_exposed": all(row["present_in_Theory222_grammar"] for row in temporal),
        "eight_hostiles_rejected": len(hostiles) == 8 and all(row["rejected"] for row in hostiles),
        "unseeded_portfolio_nonempty": len(unseeded) >= 12,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-synthesizer-calibration-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-calibration.json", result)
        write_json(ROOT / "theory222-calibration-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "masked": [(x["name"], x["recovered"]) for x in result["masked_recovery"]],
                      "hostiles": sum(x["rejected"] for x in result["hostile_controls"]),
                      "unseeded": len(result["unseeded_disconnected_portfolio"])}, indent=2))
    if panel["failures"]: print({k:v for k,v in panel["checks"].items() if not v})
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
