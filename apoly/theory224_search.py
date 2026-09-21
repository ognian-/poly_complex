#!/usr/bin/env python3
"""Theory224 incremental construction search over the new guarded frontier."""
from __future__ import annotations

import argparse
import json

from theory223_search import RULES, Rule, synthesize
from theory224_common import ROOT, finalize_panel, load, seal, write_json


NEW_RULES = (
    Rule("MeasureBoundaryTransitionResidual",
         ("DegreeIndexedBoundaryState", "PlanarAction"), "RelativeBoundaryQuiver",
         "relative-quiver", "quotient-class", ("slot-and-shade-addressed",),
         "finite-exact", 1, 0, "adapter"),
    Rule("DirectRelativeBoundaryQuiver",
         ("BoundaryMemory", "NextDegreeBoundaryMemory", "PlanarAction"),
         "RelativeBoundaryQuiver", "relative-quiver", "quotient-class",
         ("slot-and-shade-addressed",), "finite-exact", 1, 0, "expression"),
    Rule("SaturateBoundaryTransitions", ("RelativeBoundaryQuiver", "PlanarAction"),
         "BoundarySaturationPacket", "completion", "quotient-class",
         ("bounded-degree",), "finite-exact", 1, 0, "adapter"),
    Rule("ClassifyBoundaryFunctor", ("BoundarySaturationPacket",),
         "BoundaryFunctorVerdict", "relative-quotient-cone", "native",
         ("nonzero-residual-visible",), "finite-exact", 1, 0, "adapter"),
    Rule("AttachBoundedPlanarRelations",
         ("ShadedHistory2Complex", "PlanarRelationLedger"), "BoundedPlanarReceiver",
         "higher-diagram", "chain", ("degree-and-length-bounds",),
         "finite-exact", 1, 0, "expression"),
    Rule("CompleteBoundedActionKernel",
         ("ShadedHistory2Complex", "OccurrenceAddress", "PlanarAction"),
         "BoundedPlanarReceiver", "completion", "chain",
         ("receiver-action-equality", "degree-and-length-bounds"),
         "finite-exact", 2, 0, "adapter"),
    Rule("AttachFiniteCornerTrace", ("BoundedPlanarReceiver", "PositiveJoinGram"),
         "FiniteCornerTrace", "nonunital-corner", "trace",
         ("finite-positive-Gram",), "finite-exact", 1, 0, "expression"),
    Rule("TestAnalyticLimit", ("FiniteCornerTrace", "AllDegreePositivityObstruction"),
         "AnalyticLimitVerdict", "obstruction-ladder", "spectral",
         ("fixed-parameter",), "finite-exact-negative", 1, 0, "adapter"),
    Rule("BuildCoxeterNCClient", ("FiniteCoxeterGroup", "ReflectionLength"),
         "CoxeterNCClient", "absolute-order-poset", "factorization",
         ("join-closure-verified",), "finite-exact", 1, 0, "expression"),
    Rule("FactorCoxeterZetaGram", ("CoxeterNCClient", "ParabolicType"),
         "CoxeterFactorPacket", "factorization", "factorization",
         ("left-right-complements-retained",), "finite-exact", 1, 0, "adapter"),
    Rule("DirectCoxeterFactorPacket",
         ("FiniteCoxeterGroup", "ReflectionLength", "ParabolicType"),
         "CoxeterFactorPacket", "factorization", "factorization",
         ("join-closure-verified", "left-right-complements-retained"),
         "finite-exact", 1, 0, "expression"),
    Rule("RelativeBoundaryToResponseProposal",
         ("RelativeBoundaryQuiver", "DiagonalResponse"), "RelativeResponseCandidate",
         "relative-higher-diagram", "native",
         ("same-object-geometric-arrow", "off-diagonal-response"),
         "proposal", 3, 2, "expression"),
    Rule("CoxeterIncidenceToBuildingProposal",
         ("CoxeterNCClient", "BuildingIncidence"), "LieResidueCandidate",
         "typed-span", "native",
         ("equivariant-chain-map", "apartment-globalization", "measurable-boundary-map"),
         "proposal", 3, 3, "expression"),
    Rule("FiniteCornerToSolidProposal", ("FiniteCornerTrace", "FiniteFreeCarrier"),
         "SolidComparisonCandidate", "base-change-square", "trace",
         ("solid-base-change", "tensor-limit-exchange", "perfectoid-realization"),
         "proposal", 3, 3, "expression"),
    Rule("RunIncrementalHalo", ("StableClientSpec", "FrontierDelta"),
         "HaloSentinel", "difference-packet", "native",
         ("fresh-agent", "manual-adjudication"), "strict-engine", 1, 0, "meta"),
    Rule("SynthesizeCrossClientResidual",
         ("HodgeSentinel", "KahlerSentinel", "LieSentinel", "CondensedSentinel"),
         "CrossClientResidualPattern", "four-source-span", "heterogeneous",
         ("client-specific-hard-gates-retained",), "proposal", 2, 1, "meta"),
)

RULES224 = RULES + NEW_RULES

PILOTS = (
    ("relative-boundary",
     ("PositiveJoinGram", "CupAction", "NativeCap", "NextDegreeBoundaryMemory", "PlanarAction"),
     "RelativeBoundaryQuiver"),
    ("boundary-saturation",
     ("PositiveJoinGram", "CupAction", "NativeCap", "NextDegreeBoundaryMemory", "PlanarAction"),
     "BoundaryFunctorVerdict"),
    ("bounded-planar",
     ("DirectedCapHistory", "CupAction", "OccurrenceAddress", "PlanarRelationLedger", "PlanarAction"),
     "BoundedPlanarReceiver"),
    ("finite-corner-trace",
     ("DirectedCapHistory", "CupAction", "OccurrenceAddress", "PlanarRelationLedger",
      "PositiveJoinGram"), "FiniteCornerTrace"),
    ("analytic-limit",
     ("DirectedCapHistory", "CupAction", "OccurrenceAddress", "PlanarRelationLedger",
      "PositiveJoinGram", "AllDegreePositivityObstruction"), "AnalyticLimitVerdict"),
    ("coxeter-factor",
     ("FiniteCoxeterGroup", "ReflectionLength", "ParabolicType"), "CoxeterFactorPacket"),
    ("kahler-relative",
     ("PositiveJoinGram", "CupAction", "NativeCap", "NextDegreeBoundaryMemory",
      "PlanarAction", "DiagonalResponse"), "RelativeResponseCandidate"),
    ("lie-coxeter",
     ("FiniteCoxeterGroup", "ReflectionLength", "BuildingIncidence"), "LieResidueCandidate"),
    ("condensed-corner",
     ("DirectedCapHistory", "CupAction", "OccurrenceAddress", "PlanarRelationLedger",
      "PositiveJoinGram", "FiniteFreeCarrier"), "SolidComparisonCandidate"),
    ("halo-sentinel", ("StableClientSpec", "FrontierDelta"), "HaloSentinel"),
    ("cross-client-residual",
     ("HodgeSentinel", "KahlerSentinel", "LieSentinel", "CondensedSentinel"),
     "CrossClientResidualPattern"),
)


def masked(name, removed, seeds, target):
    rules = tuple(rule for rule in RULES224 if rule.name != removed)
    rows = synthesize(target, frozenset(seeds), rules, depth=8, latent_budget=3)
    exact = [row for row in rows if row["rules"] and not row["missing"]
             and removed not in row["rules"]]
    return {"name": name, "masked_rule": removed, "recovered": bool(exact),
            "best": exact[0] if exact else None}


def build(write=False):
    parents = {name: load(f"theory224-{name}.json") for name in
               ("boundary", "planar", "coxeter", "analytic", "halo-backtest",
                "etp-regression", "literature")}
    pilots = []
    for name, seeds, target in PILOTS:
        rows = synthesize(target, frozenset(seeds), RULES224, depth=9, latent_budget=3)
        pilots.append({"name": name, "seeds": list(seeds), "target": target,
                       "candidate_count": len(rows), "pareto": rows})
    masks = [
        masked("relative-boundary", "DirectRelativeBoundaryQuiver",
               PILOTS[0][1], PILOTS[0][2]),
        masked("bounded-planar", "AttachBoundedPlanarRelations",
               PILOTS[2][1], PILOTS[2][2]),
        masked("coxeter-factor", "DirectCoxeterFactorPacket",
               PILOTS[5][1], PILOTS[5][2]),
    ]
    multi_client = {
        "relative-quotient-cone": ["boundary-state", "categorical-Kahler proposal"],
        "finite-corner-trace": ["bounded planar receiver", "condensed proposal"],
        "Coxeter-incidence": ["finite factorization", "discrete-Lie proposal"],
        "incremental-halo": ["four-arm temporal backtest", "four stable client specs"],
    }
    result = seal({
        "schema": "Theory224-incremental-construction-search-v3",
        "parents": {name: row["digest"] for name, row in parents.items()},
        "inherited_rule_count": len(RULES), "new_rule_count": len(NEW_RULES),
        "rule_count": len(RULES224),
        "pilots": pilots,
        "masked_recovery": masks,
        "multi_client_capability_gate": multi_client,
        "literature_method_probes": [{
            "id": card["id"], "status": card["intake_status"],
            "consumed_by_search": card["consumed_by_search"],
            "candidate_application": card["proposal"],
        } for card in parents["literature"]["cards"]],
        "new_capabilities": [
            "relative and quotient/cone output shapes",
            "negative saturation verdicts as first-class search outputs",
            "nonunital finite corner traces",
            "Coxeter absolute-order and parabolic-type guards",
            "stable-client incremental halo packets",
            "cross-client residual patterns without hard-gate erasure",
        ],
        "ETP_policy": "bounded micro-atlas regression remains lazy; no blanket ETP rule import",
        "authority_policy": (
            "Exact rules reconstruct only sealed finite artifacts. Benchmark-facing and "
            "cross-client rules remain proposals until manual mathematical adjudication."),
        "automatic_promotions": 0,
    })
    by_name = {row["name"]: row for row in pilots}
    checks = {
        "sixteen_new_rules": len(NEW_RULES) == 16,
        "eleven_nonempty_pilots": len(pilots) == 11 and all(row["candidate_count"] for row in pilots),
        "three_masked_alternatives": len(masks) == 3 and all(row["recovered"] for row in masks),
        "relative_route_retains_address_guard": any(
            "slot-and-shade-addressed" in row["guards"]
            for row in by_name["relative-boundary"]["pareto"]),
        "kahler_route_retains_two_hard_guards": any(
            {"same-object-geometric-arrow", "off-diagonal-response"} <= set(row["guards"])
            for row in by_name["kahler-relative"]["pareto"]),
        "lie_route_retains_globalization": any(
            "apartment-globalization" in row["guards"]
            for row in by_name["lie-coxeter"]["pareto"]),
        "condensed_route_retains_limit_exchange": any(
            "tensor-limit-exchange" in row["guards"]
            for row in by_name["condensed-corner"]["pareto"]),
        "cross_client_is_proposal": all(row["authority"] == "proposal"
            for row in by_name["cross-client-residual"]["pareto"]),
        "multi_client_gate_has_four_capabilities": len(multi_client) == 4
            and all(len(clients) >= 2 for clients in multi_client.values()),
        "ETP_stays_lazy": "no blanket" in result["ETP_policy"],
        "literature_is_explicitly_unconsumed": all(
            not row["consumed_by_search"] for row in result["literature_method_probes"]),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-search-v3-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-search.json", result)
        write_json(ROOT / "theory224-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "pilots": [(row["name"], row["candidate_count"])
                                  for row in result["pilots"]],
                      "masks": [(row["name"], row["recovered"])
                                for row in result["masked_recovery"]]}, indent=2))
    if panel["failures"]:
        print({key: value for key, value in panel["checks"].items() if not value})
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
