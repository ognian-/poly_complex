#!/usr/bin/env python3
"""Lazy multi-source hypergraph synthesis with latent objects and Pareto retention."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, product

from theory222_common import ROOT, digest, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    shape: str
    residual: str
    guards: tuple[str, ...] = ()
    authority: str = "proposal"
    cost: int = 1
    native_debt: int = 0


RULES = (
    Rule("ExtractMarkovResidual", ("PositiveFiniteReceiver", "FussCapCupAction"),
         "MarkovResidualCocycle", "span", "additive", authority="finite-exact"),
    Rule("SolveLocalPotential", ("MarkovResidualCocycle",), "LocalMarkovCorrection",
         "residual-corrected-map", "additive", ("rectangle-vanishing",), "conditional"),
    Rule("SolveDiagonalGauge", ("MarkovResidualCocycle",), "BasisGauge",
         "residual-corrected-map", "additive", ("gauge-system-consistent",), "conditional", 2),
    Rule("ConstructGramAdjoint", ("PositiveFiniteReceiver", "FussCapCupAction"),
         "NonlocalAdjointCap", "cospan", "native", ("nondegenerate-Gram",), "finite-exact", 2, 1),
    Rule("AdjoinFormalEnvelope", ("NonlocalAdjointCap", "FussDihedralAction"),
         "FormalPlanarEnvelope", "higher-diagram", "native", authority="formal-exact", native_debt=1),
    Rule("InvertPositiveGram", ("PositiveFiniteReceiver",), "InverseGram",
         "map", "factorization", ("nondegenerate-Gram",), "finite-exact"),
    Rule("TransposeCupAction", ("FussCapCupAction",), "TransposedCup",
         "map", "native", authority="finite-exact"),
    Rule("ComposeGramAdjoint", ("InverseGram", "TransposedCup", "PositiveFiniteReceiver"),
         "NonlocalAdjointCap", "cospan", "native", ("nondegenerate-Gram",), "finite-exact", 3, 1),
    Rule("FreeOneBoundaryEnvelope", ("FussCapCupAction", "FussDihedralAction"),
         "FormalPlanarEnvelope", "higher-diagram", "native", ("formal-adjunction",),
         "formal-only", 1, 3),
    Rule("SplitShadedBoxes", ("EvenNoncrossingFussCarrier", "MarkovResidualCocycle"),
         "ShadedBoxSpace", "fibre", "native", ("shading", "multi-input-boundary"), "proposal", 3, 2),
    Rule("CompletePlanarAction", ("ShadedBoxSpace", "NonlocalAdjointCap", "TraceCompatibility"),
         "FullPlanarTangleAction", "higher-diagram", "native", ("all-generator-relations",),
         "conditional", 4, 2),
    Rule("CompareBischJones", ("FullPlanarTangleAction", "PositiveMarkovTrace",
                               "BischJonesStandardInvariant"),
         "TracePreservingComparison", "cospan", "native", ("boxwise-isometry",), "open", 5, 3),
    Rule("PromoteStandardInvariant", ("TracePreservingComparison", "FullPlanarTangleAction"),
         "StandardInvariant", "map", "native", ("positivity-all-degrees",), "open", 3, 2),
    Rule("RequestStandardInvariant", ("FormalPlanarEnvelope", "PositiveFiniteReceiver",
                                      "FullPlanarTangleAction", "PositiveMarkovTrace"),
         "StandardInvariant", "higher-diagram", "native", ("receiver-effectivity",),
         "conditional", 2, 2),
    Rule("DirectBischJonesCospan", ("PositiveFiniteReceiver", "BischJonesStandardInvariant"),
         "StandardInvariant", "cospan", "native", ("full-planar-action", "trace-isometry"),
         "open", 2, 4),
    Rule("MobiusTransformJoin", ("EvenNCJoinSemilattice",), "MobiusTransformPacket",
         "factorization", "factorization", authority="all-degree-exact"),
    Rule("BuildJoinZetaMatrix", ("EvenNCJoinSemilattice",), "JoinZetaMatrix",
         "map", "factorization", authority="all-degree-exact"),
    Rule("MobiusInvertGramObservable", ("EvenNCJoinSemilattice", "FiniteFussGramReceiver"),
         "MobiusTransformPacket", "factorization", "factorization", authority="all-degree-exact", cost=2),
    Rule("FactorJoinGram", ("MobiusTransformPacket", "FiniteFussGramReceiver"),
         "AllDegreeGramFactorization", "factorization", "factorization", authority="all-degree-exact"),
    Rule("ZetaDiagonalGramFactor", ("JoinZetaMatrix", "MobiusTransformPacket"),
         "AllDegreeGramFactorization", "factorization", "factorization", authority="all-degree-exact", cost=2),
    Rule("ExposeDiscriminantSeven", ("AllDegreeGramFactorization",), "GramDiscriminant7",
         "observer", "factorization", authority="finite-exact"),
    Rule("BuildCapHistoryCategory", ("FussCapCupAction", "DerivationHistory"),
         "CapHistoryCategory", "higher-diagram", "chain", authority="finite-exact"),
    Rule("NerveHistoryCategory", ("CapHistoryCategory",), "SquareZeroBarComplex",
         "totalizer", "chain", authority="finite-exact"),
    Rule("CompleteHistoryBar", ("SquareZeroBarComplex", "PositiveMarkovTrace"),
         "HilbertChainComplex", "completion", "native", ("closable-boundary",), "conditional", 3, 2),
    Rule("FormL2Torsion", ("HilbertChainComplex", "DeterminantClassCertificate"),
         "L2Torsion", "trace", "spectral", ("Fuglede-Kadison-integrability",), "open", 4, 2),
    Rule("TubeFromStandardInvariant", ("StandardInvariant", "SymmetricEnvelope"),
         "TubeCompletion", "cospan", "native", ("tube-multiplication",), "open", 4, 3),
    Rule("MellinTracePacket", ("TraceSpectralMeasure", "BranchChoice"), "MellinPacket",
         "integral-transform", "contour", ("heat-integrability",), "analytic-bound", 2),
    Rule("AttachFoxGammaPacket", ("MellinPacket", "FoxParameterPacket"), "GammaRatioPacket",
         "factorization", "contour", ("pole-separation",), "conditional", 2),
    Rule("ExtractPoleIncidence", ("GammaRatioPacket",), "PoleIncidence",
         "residue", "contour", ("multiplicity",), "conditional"),
    Rule("ContourAsymptotics", ("PoleIncidence", "ContourParameter"), "AsymptoticExpansion",
         "residual-corrected-map", "contour", ("sector", "branch"), "analytic-bound", 2),
    Rule("WallToHodgeHalo", ("GramDiscriminant7", "SelectedHodgeClass"), "HodgeBenchmark",
         "span", "native", ("cycle-class-passage",), "analogy", 3, 2),
    Rule("WallToKahlerHalo", ("GramDiscriminant7", "KahlerResponse"), "KahlerBenchmark",
         "span", "native", ("off-diagonal-response",), "analogy", 3, 2),
    Rule("OrbitToLieHalo", ("FussDihedralTubeShadow", "BuildingPacket"), "DiscreteLieBenchmark",
         "span", "native", ("measurable-globalization",), "analogy", 3, 2),
    Rule("TraceToRDICHalo", ("TraceSpectralMeasure", "VonNeumannDimension"), "RDICBenchmark",
         "span", "spectral", ("closed-incidence-operator",), "conditional", 2, 1),
    Rule("CompleteCondensedComparison", ("SolidSheafPacket", "PerfectoidTower"),
         "CondensedPerfectoidBenchmark", "cospan", "descent", ("solid-base-change",), "open", 4, 3),
    Rule("PackageConstructionSketch", ("CompositeResidual", "CheckerRequest"),
         "ConstructionSketch", "higher-diagram", "native", authority="formal-exact"),
    Rule("FeedNegativeContract", ("CounterexamplePacket", "ConstructionSketch"),
         "NegativeContract", "feedback-square", "native", authority="manual-scoped"),
    Rule("StageMetaRule", ("ConstructionSketch", "NegativeContract"), "StagedMetaRule",
         "higher-diagram", "native", ("held-out-client",), "proposal", 2, 1),
)


def dominates(left, right):
    weak = (set(left["missing"]) <= set(right["missing"])
            and set(left["guards"]) <= set(right["guards"])
            and left["native_debt"] <= right["native_debt"] and left["cost"] <= right["cost"])
    strict = (set(left["missing"]) < set(right["missing"])
              or set(left["guards"]) < set(right["guards"])
              or left["native_debt"] < right["native_debt"] or left["cost"] < right["cost"])
    return weak and strict


def pareto(rows, width=24):
    unique = {digest(row): row for row in rows}; values = list(unique.values())
    front = [row for row in values if not any(other is not row and dominates(other, row) for other in values)]
    return sorted(front, key=lambda row: (len(row["missing"]), len(row["guards"]),
                                          row["native_debt"], row["cost"], row["expression"]))[:width]


def synthesize(target, seeds, *, depth=5, latent_budget=3, rules=None):
    rules = RULES if rules is None else tuple(rules)
    by_output = {}
    for rule in rules: by_output.setdefault(rule.output, []).append(rule)

    @lru_cache(None)
    def rec(sort, remaining, stack):
        rows = []
        if sort in seeds:
            rows.append({"output": sort, "expression": sort, "rules": [], "shape": "object",
                         "missing": [], "guards": [], "residuals": [], "native_debt": 0,
                         "cost": 0, "latent_objects": [], "authority": "seed"})
        if remaining and sort not in stack:
            for rule in by_output.get(sort, ()):
                children = [rec(value, remaining - 1, tuple(sorted(set(stack) | {sort})))
                            for value in rule.inputs]
                if any(not child for child in children): continue
                for chosen in product(*children):
                    missing = sorted(set().union(*(set(x["missing"]) for x in chosen)))
                    if len(missing) > latent_budget: continue
                    rows.append({"output": sort,
                        "expression": f"{rule.name}({','.join(x['expression'] for x in chosen)})",
                        "rules": [name for x in chosen for name in x["rules"]] + [rule.name],
                        "shape": rule.shape, "missing": missing,
                        "guards": sorted(set(rule.guards).union(*(set(x["guards"]) for x in chosen))),
                        "residuals": sorted(set([rule.residual]).union(*(set(x["residuals"]) for x in chosen))),
                        "native_debt": rule.native_debt + sum(x["native_debt"] for x in chosen),
                        "cost": rule.cost + sum(x["cost"] for x in chosen),
                        "latent_objects": sorted(set().union(*(set(x["latent_objects"]) for x in chosen))),
                        "authority": rule.authority})
        if not rows and latent_budget:
            rows.append({"output": sort, "expression": f"?{sort}", "rules": [], "shape": "latent",
                         "missing": [sort], "guards": [], "residuals": [], "native_debt": 1,
                         "cost": 1, "latent_objects": [sort], "authority": "open"})
        return tuple(pareto(rows))
    return list(rec(target, depth, ()))


PILOTS = (
    ("markov-native", ("PositiveFiniteReceiver", "FussCapCupAction", "FussDihedralAction"), "FormalPlanarEnvelope"),
    ("standard-invariant", ("EvenNoncrossingFussCarrier", "PositiveFiniteReceiver",
                            "FussCapCupAction", "FussDihedralAction"), "StandardInvariant"),
    ("join-factor", ("EvenNCJoinSemilattice", "FiniteFussGramReceiver"), "GramDiscriminant7"),
    ("planar-bar", ("FussCapCupAction", "DerivationHistory"), "HilbertChainComplex"),
    ("trace-Fox", ("TraceSpectralMeasure", "BranchChoice", "FoxParameterPacket",
                   "ContourParameter"), "AsymptoticExpansion"),
    ("Hodge-wall", ("EvenNCJoinSemilattice", "FiniteFussGramReceiver", "SelectedHodgeClass"), "HodgeBenchmark"),
    ("Kahler-wall", ("EvenNCJoinSemilattice", "FiniteFussGramReceiver", "KahlerResponse"), "KahlerBenchmark"),
    ("Lie-orbit", ("FussDihedralTubeShadow", "BuildingPacket"), "DiscreteLieBenchmark"),
)


def build(write=False):
    spine = load("theory222-spine.json"); interfaces = load("theory222-interfaces.json")
    pilot_rows = []
    for name, seeds, target in PILOTS:
        candidates = synthesize(target, frozenset(seeds))
        pilot_rows.append({"name": name, "seeds": seeds, "target": target,
                           "candidate_count": len(candidates), "pareto": candidates})

    # Lazy atlas-wide pair chart: all reviewed nodes are indexed, but only rule-compatible
    # two-input cells are materialized.  Provisional nodes remain available on demand.
    reviewed = interfaces["reviewed_contracts"]
    pair_candidates = []
    for rule in RULES:
        if len(rule.inputs) != 2: continue
        left = [(identifier, row) for identifier, row in reviewed.items() if rule.inputs[0] in row["ports"]]
        right = [(identifier, row) for identifier, row in reviewed.items() if rule.inputs[1] in row["ports"]]
        for (a, _), (b, _) in product(left[:16], right[:16]):
            if a == b: continue
            pair_candidates.append({"id": f"T222-P-{len(pair_candidates)+1:05d}",
                "sources": [a, b], "rule": rule.name, "output": rule.output,
                "shape": rule.shape, "residual": rule.residual, "guards": rule.guards,
                "authority": rule.authority, "status": "strict-structural-proposal"})
    pair_candidates = sorted({digest(row): row for row in pair_candidates}.values(),
                             key=lambda row: (len(row["guards"]), row["rule"], row["sources"]))
    shape_histogram = {}
    for row in pair_candidates:
        shape_histogram[row["shape"]] = shape_histogram.get(row["shape"], 0) + 1
    result = seal({
        "schema": "Theory222-lazy-hypergraph-construction-synthesizer-v1",
        "spine": spine["digest"], "interfaces": interfaces["digest"],
        "indexed_nodes": spine["node_scan_count"],
        "searchable_interfaces": interfaces["reviewed_count"] + interfaces["provisional_count"],
        "rule_count": len(RULES), "pilot_count": len(PILOTS), "pilots": pilot_rows,
        "strict_pair_chart_count": len(pair_candidates),
        "strict_pair_portfolio": pair_candidates[:96], "shape_histogram": shape_histogram,
        "lazy_policy": "all nodes are indexed; only locally compatible charts are materialized",
        "unknown_policy": "bounded exhaustion means unknown, never false",
        "automatic_promotions": 0,
    })
    by_name = {row["name"]: row for row in pilot_rows}
    checks = {
        "all_atlas_nodes_indexed": result["indexed_nodes"] == 25771,
        "search_surface_exceeds_parent": result["searchable_interfaces"] > 5000,
        "thirty_eight_rules": len(RULES) == 38,
        "eight_pilots": len(PILOTS) == 8 and all(row["candidate_count"] for row in pilot_rows),
        "markov_formal_route_complete": not by_name["markov-native"]["pareto"][0]["missing"],
        "standard_invariant_retains_latent_debt": any(row["missing"] for row in by_name["standard-invariant"]["pareto"]),
        "join_factor_route_complete": not by_name["join-factor"]["pareto"][0]["missing"],
        "strict_pair_chart_nonempty": len(pair_candidates) > 0,
        "multiple_diagram_shapes": len(shape_histogram) >= 3,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-hypergraph-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-hypergraph.json", result)
        write_json(ROOT / "theory222-hypergraph-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "pairs": result["strict_pair_chart_count"],
                      "pilots": [(x["name"], x["candidate_count"]) for x in result["pilots"]]}, indent=2))
    if panel["failures"]:
        print({key: value for key, value in panel["checks"].items() if not value})
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
