#!/usr/bin/env python3
"""Engine v2 recursive expression, adapter, and meta-rule synthesis."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, product

from theory223_common import ROOT, digest, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    shape: str
    residual: str
    guards: tuple[str, ...] = ()
    status: str = "proposal"
    cost: int = 1
    native_debt: int = 0
    level: str = "expression"


RULES = (
    Rule("ComputeGramAdjoint", ("PositiveJoinGram", "CupAction"), "GramAdjoint", "cospan", "native", ("Gram-nondegenerate",), "exact"),
    Rule("SubtractNativeCap", ("GramAdjoint", "NativeCap"), "MarkovCorrection", "residual-map", "additive", status="exact"),
    Rule("FactorLowRankCorrection", ("MarkovCorrection",), "BoundaryMemory", "factorization", "factorization", ("rank-certified",), "exact"),
    Rule("DirectBoundaryMemory", ("PositiveJoinGram", "CupAction", "NativeCap"), "BoundaryMemory", "factorization", "factorization", ("rank-certified",), "exact", 1),
    Rule("CompareAdjacentMemory", ("BoundaryMemory", "NextDegreeBoundaryMemory"), "DegreeIndexedBoundaryState", "span", "native", ("transition-map-open",), "staged", 2, 1, "adapter"),
    Rule("KrewerasInterval", ("EvenNCJoin",), "KrewerasFactorPacket", "factorization", "factorization", status="all-n-exact"),
    Rule("CutPointedComplementBlock", ("KrewerasFactorPacket", "TernaryTreeSpecies"), "PointedForestPacket", "higher-diagram", "factorization", status="all-n-exact"),
    Rule("LagrangeInvertForest", ("PointedForestPacket",), "AllNMultiplicity", "map", "factorization", status="all-n-exact"),
    Rule("DirectAllNMultiplicity", ("EvenNCJoin", "TernaryTreeSpecies"), "AllNMultiplicity", "map", "factorization", status="all-n-exact"),
    Rule("CongruencePositivity", ("KrewerasFactorPacket", "AllNMultiplicity"), "GramPositivityChamber", "higher-diagram", "factorization", ("real-parameter",), "all-n-exact"),
    Rule("AddUpwardHistories", ("DirectedCapHistory", "CupAction"), "BidirectionalHistory", "higher-diagram", "chain", status="finite-exact"),
    Rule("AttachCupCapTwoCells", ("BidirectionalHistory", "OccurrenceAddress"), "ShadedHistory2Complex", "higher-diagram", "chain", ("length-filtration",), "finite-exact"),
    Rule("DirectHistory2Complex", ("DirectedCapHistory", "CupAction", "OccurrenceAddress"), "ShadedHistory2Complex", "higher-diagram", "chain", ("length-filtration",), "finite-exact"),
    Rule("DaggerCompleteHistory", ("ShadedHistory2Complex", "PositiveJoinGram", "BoundaryMemory"), "FiniteDaggerFragment", "completion", "native", ("finite-degree",), "finite-exact", 2, 1),
    Rule("RequestTubeCompletion", ("FiniteDaggerFragment", "PlanarRelations", "PositiveMarkovTrace"), "TubeAlgebra", "completion", "native", ("inductive-limit",), "open", 4, 3),
    Rule("TraceSpectralMeasure", ("TubeAlgebra", "SemifiniteTrace"), "L2Spectrum", "trace", "spectral", ("closed-Laplacian",), "open", 4, 2),
    Rule("MellinTransformSpectrum", ("TraceSpectrum", "BranchChoice"), "MellinPacket", "integral-transform", "contour", ("heat-integrability",), "conditional"),
    Rule("AttachGammaFactors", ("MellinPacket", "FoxParameters"), "GammaFactorPacket", "factorization", "contour", ("pole-separation",), "conditional"),
    Rule("ExtractContourDivisor", ("GammaFactorPacket",), "ContourResidueDivisor", "residue", "contour", ("multiplicity",), "conditional"),
    Rule("NormalizeTypedResidual", ("ResidualAST",), "ResidualNormalForm", "map", "native", status="strict-engine", level="adapter"),
    Rule("JointInferInterface", ("IncidentConstraints",), "PrincipalLatentInterface", "pullback-square", "native", ("occurs-check",), "strict-engine", level="adapter"),
    Rule("MaterializeOperationalDiagram", ("PrincipalLatentInterface", "ConstructionPaths"), "OperationalHigherDiagram", "higher-diagram", "chain", ("parallel-boundaries",), "strict-engine", level="adapter"),
    Rule("CounterexampleEnrichResidual", ("CheckerCounterexample", "ConstructionSketch"), "ResidualCorrectedSketch", "feedback-square", "heterogeneous", status="strict-meta", level="meta"),
    Rule("AntiUnifySuccessfulTraces", ("CheckedTraceFamily", "HeldoutClient"), "StagedMetaRule", "higher-diagram", "native", ("manual-promotion",), "staged", 2, 1, "meta"),
    Rule("IncrementalResynthesize", ("DependencyEvent", "PersistentSynthesisState"), "AffectedPortfolio", "map", "native", ("digest-parity",), "strict-engine", level="meta"),
    Rule("WallToHodgeProposal", ("GramPositivityChamber", "SelectedHodgeClass"), "HodgeWallCandidate", "span", "native", ("cycle-class-pass",), "analogy", 3, 2),
    Rule("MultiplicityToContourProposal", ("AllNMultiplicity", "ContourResidueDivisor"), "MultiplicityTransferCandidate", "span", "heterogeneous", ("observer-only",), "proposal", 3, 2),
    Rule("BoundaryStateToAnnulus", ("DegreeIndexedBoundaryState", "ShadedHistory2Complex"), "AnnularStateTransitionCandidate", "cospan", "native", ("all-planar-relations",), "proposal", 3, 2),
)


def dominates(a, b):
    weak = (set(a["missing"]) <= set(b["missing"]) and set(a["guards"]) <= set(b["guards"])
            and a["cost"] <= b["cost"] and a["native_debt"] <= b["native_debt"])
    strict = (set(a["missing"]) < set(b["missing"]) or set(a["guards"]) < set(b["guards"])
              or a["cost"] < b["cost"] or a["native_debt"] < b["native_debt"])
    return weak and strict


def pareto(rows, width=32):
    rows = list({digest(row): row for row in rows}.values())
    front = [row for row in rows if not any(other is not row and dominates(other, row) for other in rows)]
    return sorted(front, key=lambda row: (len(row["missing"]), len(row["guards"]),
                                          row["native_debt"], row["cost"], row["expression"]))[:width]


def synthesize(target, seeds, rules=RULES, depth=6, latent_budget=3):
    by_output = {}
    for rule in rules: by_output.setdefault(rule.output, []).append(rule)

    @lru_cache(None)
    def rec(sort, remaining, stack):
        rows = []
        if sort in seeds:
            rows.append({"output": sort, "expression": sort, "rules": [], "shapes": ["object"],
                         "missing": [], "guards": [], "residuals": [], "native_debt": 0,
                         "cost": 0, "levels": [], "authority": "seed"})
        if remaining and sort not in stack:
            for rule in by_output.get(sort, ()):
                children = [rec(item, remaining - 1, tuple(sorted(set(stack) | {sort})))
                            for item in rule.inputs]
                if any(not rows0 for rows0 in children): continue
                for selected in product(*children):
                    missing = sorted(set().union(*(set(row["missing"]) for row in selected)))
                    if len(missing) > latent_budget: continue
                    rows.append({"output": sort,
                        "expression": f"{rule.name}({','.join(row['expression'] for row in selected)})",
                        "rules": [name for row in selected for name in row["rules"]] + [rule.name],
                        "shapes": sorted(set([rule.shape] + [shape for row in selected for shape in row["shapes"]])),
                        "missing": missing,
                        "guards": sorted(set(rule.guards).union(*(set(row["guards"]) for row in selected))),
                        "residuals": sorted(set([rule.residual]).union(*(set(row["residuals"]) for row in selected))),
                        "native_debt": rule.native_debt + sum(row["native_debt"] for row in selected),
                        "cost": rule.cost + sum(row["cost"] for row in selected),
                        "levels": sorted(set([rule.level] + [level for row in selected for level in row["levels"]])),
                        "authority": rule.status})
        if not rows and latent_budget:
            rows.append({"output": sort, "expression": f"?{sort}", "rules": [], "shapes": ["latent"],
                         "missing": [sort], "guards": [], "residuals": [], "native_debt": 1,
                         "cost": 1, "levels": [], "authority": "open"})
        return tuple(pareto(rows))
    return list(rec(target, depth, ()))


PILOTS = (
    ("boundary-memory", ("PositiveJoinGram", "CupAction", "NativeCap"), "BoundaryMemory"),
    ("indexed-memory", ("PositiveJoinGram", "CupAction", "NativeCap", "NextDegreeBoundaryMemory"), "DegreeIndexedBoundaryState"),
    ("all-n-Mobius", ("EvenNCJoin", "TernaryTreeSpecies"), "AllNMultiplicity"),
    ("positivity", ("EvenNCJoin", "TernaryTreeSpecies"), "GramPositivityChamber"),
    ("annular-history", ("DirectedCapHistory", "CupAction", "OccurrenceAddress"), "ShadedHistory2Complex"),
    ("finite-dagger", ("DirectedCapHistory", "CupAction", "OccurrenceAddress", "PositiveJoinGram", "NativeCap"), "FiniteDaggerFragment"),
    ("tube-open", ("DirectedCapHistory", "CupAction", "OccurrenceAddress", "PositiveJoinGram", "NativeCap"), "TubeAlgebra"),
    ("Fox-residue", ("TraceSpectrum", "BranchChoice", "FoxParameters"), "ContourResidueDivisor"),
    ("Hodge-wall", ("EvenNCJoin", "TernaryTreeSpecies", "SelectedHodgeClass"), "HodgeWallCandidate"),
    ("cross-multiplicity", ("EvenNCJoin", "TernaryTreeSpecies", "ContourResidueDivisor"), "MultiplicityTransferCandidate"),
    ("operational-diagram", ("IncidentConstraints", "ConstructionPaths"), "OperationalHigherDiagram"),
    ("meta-rule", ("CheckedTraceFamily", "HeldoutClient"), "StagedMetaRule"),
)


BLIND_OBJECTS = (
    ("boundary-memory", "Markov", {"multiplicity", "rank-profile", "degree", "adjoint"}),
    ("Mobius-factors", "factorization", {"multiplicity", "rank-profile", "wall", "positivity"}),
    ("annular-history", "Work2", {"occurrence", "degree", "spectrum", "relations"}),
    ("Fox-residues", "FoxH", {"multiplicity", "wall", "branch", "spectrum"}),
    ("Hodge-packet", "Hodge", {"grading", "wall", "positivity", "filtration"}),
    ("building-packet", "discrete-Lie", {"incidence", "spectrum", "filtration", "rank-profile"}),
    ("trace-rank-packet", "RDIC", {"rank-profile", "spectrum", "filtration", "trace"}),
    ("solid-comparison", "condensed", {"completion", "descent", "filtration", "trace"}),
)


def blind_portfolio():
    rows = []
    for selected in combinations(BLIND_OBJECTS, 3):
        shared = set.intersection(*(row[2] for row in selected))
        pair_score = sum(len(a[2] & b[2]) for a, b in combinations(selected, 2))
        if pair_score < 3: continue
        rows.append({"id": f"T223-BLIND-{len(rows)+1:03d}",
                     "objects": [row[0] for row in selected], "lineages": [row[1] for row in selected],
                     "shape": "three-source-latent-span", "shared_all_ports": sorted(shared),
                     "pairwise_port_score": pair_score,
                     "missing": ["joint-latent-interface", "receiver-specific-checker"],
                     "status": "blind-structural-proposal", "authority": "proposal-only"})
    rows.sort(key=lambda row: (-row["pairwise_port_score"], row["objects"]))
    return rows[:24]


def build(write=False):
    diagrams = load("theory223-diagrams.json"); meta = load("theory223-meta.json")
    pilots = []
    for name, seeds, target in PILOTS:
        portfolio = synthesize(target, frozenset(seeds))
        pilots.append({"name": name, "seeds": seeds, "target": target,
                       "candidate_count": len(portfolio), "pareto": portfolio})
    masks = []
    for name, direct, target, seeds in (
        ("boundary-memory", "DirectBoundaryMemory", "BoundaryMemory",
         frozenset(("PositiveJoinGram", "CupAction", "NativeCap"))),
        ("all-n-Mobius", "DirectAllNMultiplicity", "AllNMultiplicity",
         frozenset(("EvenNCJoin", "TernaryTreeSpecies"))),
        ("annular-history", "DirectHistory2Complex", "ShadedHistory2Complex",
         frozenset(("DirectedCapHistory", "CupAction", "OccurrenceAddress"))),
    ):
        portfolio = synthesize(target, seeds, tuple(rule for rule in RULES if rule.name != direct))
        masks.append({"name": name, "masked_rule": direct, "recovered": bool(portfolio)
                      and all(direct not in row["rules"] for row in portfolio),
                      "best": portfolio[0] if portfolio else None})
    blind = blind_portfolio()
    result = seal({
        "schema": "Theory223-multilevel-construction-search-v2",
        "parents": {"diagrams": diagrams["digest"], "meta": meta["digest"]},
        "rule_count": len(RULES),
        "rule_level_histogram": {level: sum(rule.level == level for rule in RULES)
                                  for level in sorted({rule.level for rule in RULES})},
        "pilots": pilots,
        "masked_intermediate_recovery": masks,
        "blind_three_lineage_portfolio": blind,
        "search_levels": ["expression synthesis", "adapter synthesis", "grammar-rule synthesis"],
        "capabilities": ["recursive multi-hop", "multi-input hyperedges", "joint latent requests",
                         "operational higher diagrams", "typed residual normal forms",
                         "strict/staged/proposal meta-rules", "Pareto retention"],
        "policy": "candidate visibility only; exact checker and manual adjudication remain authoritative",
        "automatic_promotions": 0,
    })
    by_name = {row["name"]: row for row in pilots}
    checks = {
        "twenty_eight_rules": len(RULES) == 28,
        "three_search_levels": set(result["rule_level_histogram"]) == {"expression", "adapter", "meta"},
        "twelve_nonempty_pilots": len(pilots) == 12 and all(row["candidate_count"] for row in pilots),
        "three_masked_routes_recovered": len(masks) == 3 and all(row["recovered"] for row in masks),
        "indexed_memory_retains_transition_debt": any("transition-map-open" in row["guards"]
            for row in by_name["indexed-memory"]["pareto"]),
        "tube_retains_missing_native_inputs": any(row["missing"] for row in by_name["tube-open"]["pareto"]),
        "blind_portfolio_substantial": len(blind) >= 8,
        "blind_candidates_are_three_lineage": all(len(set(row["lineages"])) == 3 for row in blind),
        "no_blind_promotion": all(row["authority"] == "proposal-only" for row in blind),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-search-v2-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-search.json", result)
        write_json(ROOT / "theory223-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "pilots": [(row["name"], row["candidate_count"]) for row in result["pilots"]],
                      "masks": [(row["name"], row["recovered"]) for row in result["masked_intermediate_recovery"]],
                      "blind": len(result["blind_three_lineage_portfolio"])}, indent=2))
    if panel["failures"]: print({k: v for k, v in panel["checks"].items() if not v})
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
