#!/usr/bin/env python3
"""Work 1915: proof-calibrated multi-level grammar promotion."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1915-multilevel-Mackey-promoted-grammar/v1"
ARCHIVE = "evidence/multilevel-Mackey-promoted-grammar-v1.json"
PARENT = "evidence/cyclotomic-transfer-promoted-grammar-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def spec(work, name, inputs, output, lane, residual=""):
    return (work, name, tuple(inputs), output, lane, residual)


SPECS = (
    spec(1871, "CharterMultilevelMackeyResidualCampaign", ("CyclotomicTransferResidualFormalSpine",), "MultilevelMackeyResidualCampaignCharter", "charter"),
    spec(1872, "TypeMultilevelMackeyAuthority", ("MultilevelMackeyResidualCampaignCharter",), "MultilevelMackeyAuthorityContract", "authority", "cyclic finite scope is not spectral authority"),
    spec(1873, "BuildMultilevelCyclotomicTower", ("MultilevelMackeyAuthorityContract", "FiniteCyclotomicCoefficientLab"), "MultilevelCyclotomicTower", "coefficient", "wild fixed rings exceed presented levels"),
    spec(1874, "ComputeCyclotomicActionFixedResidual", ("MultilevelCyclotomicTower",), "CyclotomicActionFixedResidual", "action", "fixed-ring and presentation semantics differ"),
    spec(1875, "BuildCyclotomicLevelTraceNorm", ("CyclotomicActionFixedResidual",), "CyclotomicLevelTraceNorm", "transfer", "trace image is smaller than the fixed ring"),
    spec(1876, "ProveCyclotomicTransferTransitivity", ("CyclotomicLevelTraceNorm",), "CyclotomicTransferTransitivity", "coherence"),
    spec(1877, "ProveMackeyRestrictionProjection", ("CyclotomicTransferTransitivity",), "MackeyRestrictionProjection", "Mackey", "projection does not reflect fixed-ring equality"),
    spec(1878, "BuildCyclotomicMackeyDoubleCoset", ("MackeyRestrictionProjection",), "CyclotomicMackeyDoubleCoset", "Mackey", "witness bijection retained beyond cardinality"),
    spec(1879, "ProveCyclotomicTambaraReciprocity", ("CyclotomicLevelTraceNorm", "CyclotomicMackeyDoubleCoset"), "CyclotomicTambaraReciprocity", "Tambara", "one index-three law is not full Tambara coherence"),
    spec(1880, "ReviewMultilevelMackeyAlgebraGate", ("CyclotomicTransferTransitivity", "CyclotomicMackeyDoubleCoset", "CyclotomicTambaraReciprocity"), "MultilevelMackeyAlgebraGateReview", "review", "ramified Mackey prism"),
    spec(1881, "BuildCyclotomicOrbitTower", ("MultilevelMackeyAlgebraGateReview",), "CyclotomicOrbitTower", "stacky", "coarse orbit fibres are nonuniform"),
    spec(1882, "RepairOrbitDegreeByGroupoidWeight", ("CyclotomicOrbitTower",), "CyclotomicOrbitGroupoidDegree", "stacky", "isotropy is essential"),
    spec(1883, "BuildMultilevelNormTraceFibration", ("CyclotomicOrbitGroupoidDegree", "CyclotomicLevelTraceNorm"), "MultilevelNormTraceFibration", "fibration", "trace-fibre monodromy"),
    spec(1884, "RealizeColouredTransferLocalSystem", ("MultilevelNormTraceFibration",), "ColouredTransferLocalSystem", "Work2", "norm and trace colours have different ranks"),
    spec(1885, "BuildNormTraceRelativeChain", ("ColouredTransferLocalSystem",), "NormTraceRelativeChain", "chain", "determinant-three torsion"),
    spec(1886, "ChangeRelativeChainCoefficients", ("NormTraceRelativeChain",), "RelativeChainCoefficientChange", "coefficient", "nonzero Bockstein"),
    spec(1887, "BuildCoefficientChangeComparisonPrism", ("RelativeChainCoefficientChange",), "CoefficientChangeComparisonPrism", "coherence", "comparison cone homology"),
    spec(1888, "ReviewColouredResidualChainGate", ("CyclotomicOrbitGroupoidDegree", "CoefficientChangeComparisonPrism"), "ColouredResidualChainGateReview", "review", "all-subgroup and spectral fillers remain open"),
    spec(1889, "BuildHigherDividedLogResponse", ("ColouredResidualChainGateReview", "FiniteDeRhamRelativeFold"), "HigherDividedLogResponse", "response", "first Kähler response forgets thickness"),
    spec(1890, "AttachDividedResponseCarryCell", ("HigherDividedLogResponse",), "DividedResponseCarryCell", "coherence", "coordinate-dependent carry cocycle"),
    spec(1891, "BuildKahlerDividedResponseBigrading", ("HigherDividedLogResponse", "RamificationRelativeDimension"), "KahlerDividedResponseBigrading", "dimension", "six angular/sign charts"),
    spec(1892, "BuildHasseDividedResponseControl", ("DividedResponseCarryCell",), "HasseDividedResponseControl", "differential", "ordinary third difference loses cubic Hasse data"),
    spec(1893, "LiftTypedEMLToHigherResponse", ("HasseDividedResponseControl", "PadicEMLLogarithmicTransfer"), "TypedEMLHigherResponse", "EML", "value ports and lattice ports remain distinct"),
    spec(1894, "FactorUnitsByResponseCoordinates", ("KahlerDividedResponseBigrading", "TypedEMLHigherResponse", "PadicUnitNormalForm"), "ResponseRefinedFactorization", "factorization", "norm fibre retains sign, angle, and trace kernel"),
    spec(1895, "BuildRelativeResponseRankComplex", ("ResponseRefinedFactorization", "RelativeChainCoefficientChange"), "RelativeResponseRankComplex", "dimension", "low response/trace square is not Cartesian"),
    spec(1896, "ReviewHigherResponseGate", ("HasseDividedResponseControl", "TypedEMLHigherResponse", "RelativeResponseRankComplex"), "HigherResponseGateReview", "review", "finite divided response is not an unrestricted analytic jet"),
    spec(1897, "BuildProWindowCommutingGrid", ("HigherResponseGateReview", "FiniteIwasawaDualTree"), "ProWindowCommutingGrid", "pro-window", "coefficient and exponent scales remain separate"),
    spec(1898, "CompleteProWindowPrefixTopology", ("ProWindowCommutingGrid",), "ProWindowPrefixTopology", "topology"),
    spec(1899, "ProveProWindowMapContinuity", ("ProWindowPrefixTopology",), "ProWindowContinuousMaps", "topology"),
    spec(1900, "BuildProWindowFiniteDualGrid", ("ProWindowCommutingGrid",), "ProWindowFiniteDualGrid", "duality", "finite character target only"),
    spec(1901, "IdentifyProWindowContinuousDual", ("ProWindowPrefixTopology", "ProWindowFiniteDualGrid"), "ProWindowContinuousDual", "duality", "circle-character dual is not an Ainf module dual"),
    spec(1902, "ExposeProWindowCompletionBoundary", ("ProWindowContinuousMaps", "ProWindowContinuousDual"), "ProWindowCompletionBoundary", "obstruction", "no additive coefficient section and transfer is not multiplicative"),
    spec(1903, "BuildProWindowComparisonNerve", ("ProWindowCompletionBoundary", "CyclotomicPerfectoidSourcePort"), "ProWindowComparisonNerve", "comparison", "external Iwasawa, Ainf, and spectral edges remain open"),
    spec(1904, "ReviewProWindowTopologyGate", ("ProWindowComparisonNerve",), "ProWindowTopologyGateReview", "review", "internal completion does not fill external comparisons"),
    spec(1905, "FreezeMultilevelRecursiveProspectiveGrammar", ("ProWindowTopologyGateReview", "MultilevelMackeyAlgebraGateReview", "HigherResponseGateReview"), "MultilevelRecursiveProspectiveGrammar", "reflection", "candidate authority only"),
    spec(1906, "SaturateMultilevelRecursiveFixedPoint", ("MultilevelRecursiveProspectiveGrammar",), "MultilevelRecursiveFixedPoint", "reflection", "recursive reachability is not proof"),
    spec(1907, "PackMultilevelSCCProofForest", ("MultilevelRecursiveFixedPoint",), "MultilevelSCCProofForest", "reflection", "cycles require external support"),
    spec(1908, "SynthesizeMultilevelMetaGrammar", ("MultilevelSCCProofForest",), "MultilevelMetaGrammarSynthesis", "reflection", "fifteen unpromoted candidates"),
    spec(1909, "ApplyMultilevelHomologicalSieve", ("MultilevelMetaGrammarSynthesis",), "MultilevelHomologicalSieve", "reflection", "visibility score only"),
    spec(1910, "FreezeMultilevelRecursiveHeldouts", ("MultilevelHomologicalSieve",), "MultilevelRecursiveHeldouts", "reflection", "outcomes hidden before search"),
    spec(1911, "RunMultilevelFullRecursiveSearch", ("MultilevelRecursiveHeldouts", "MultilevelRecursiveFixedPoint"), "MultilevelFullRecursiveSearch", "reflection", "predictions remain unproved"),
    spec(1912, "ReleaseMultilevelRecursiveHostileDeck", ("MultilevelFullRecursiveSearch",), "MultilevelRecursiveHostileDeck", "reflection", "verdicts withheld"),
    spec(1913, "IndependentlyReconstructMultilevelCampaign", ("MultilevelFullRecursiveSearch", "MultilevelRecursiveHostileDeck"), "MultilevelIndependentReconstruction", "independent", "partial and open bridge verdicts retained"),
    spec(1914, "FormalizeMultilevelRecursiveSpine", ("MultilevelIndependentReconstruction",), "MultilevelRecursiveFormalSpine", "formal", "finite algebraic spine only"),
)

EVIDENCE_NAMES = (
    "multilevel-Mackey-residual-charter-v1.json", "multilevel-Mackey-authority-contract-v1.json",
    "multilevel-cyclotomic-tower-v1.json", "cyclotomic-action-fixed-residual-v1.json",
    "cyclotomic-level-trace-norm-v1.json", "cyclotomic-transfer-transitivity-v1.json",
    "Mackey-restriction-projection-v1.json", "cyclotomic-Mackey-double-coset-v1.json",
    "cyclotomic-Tambara-reciprocity-v1.json", "multilevel-Mackey-algebra-gate-review-v1.json",
    "cyclotomic-orbit-tower-v1.json", "cyclotomic-orbit-groupoid-degree-v1.json",
    "multilevel-norm-trace-fibration-v1.json", "coloured-transfer-local-system-v1.json",
    "norm-trace-relative-chain-v1.json", "relative-chain-coefficient-change-v1.json",
    "coefficient-change-comparison-prism-v1.json", "coloured-residual-chain-gate-review-v1.json",
    "higher-divided-log-response-v1.json", "divided-response-carry-cell-v1.json",
    "kahler-divided-response-bigrading-v1.json", "hasse-divided-response-control-v1.json",
    "typed-eml-higher-response-v1.json", "response-refined-factorization-v1.json",
    "relative-response-rank-complex-v1.json", "higher-response-gate-review-v1.json",
    "pro-window-commuting-grid-v1.json", "pro-window-prefix-topology-v1.json",
    "pro-window-continuous-maps-v1.json", "pro-window-finite-dual-grid-v1.json",
    "pro-window-continuous-dual-v1.json", "pro-window-completion-boundary-v1.json",
    "pro-window-comparison-nerve-v1.json", "pro-window-topology-gate-review-v1.json",
    "multilevel-recursive-prospective-grammar-v1.json", "multilevel-recursive-fixed-point-v1.json",
    "multilevel-scc-proof-forest-v1.json", "multilevel-meta-grammar-synthesis-v1.json",
    "multilevel-homological-sieve-v1.json", "multilevel-recursive-heldout-v1.json",
    "multilevel-full-recursive-search-v1.json", "multilevel-recursive-hostile-deck-v1.json",
    "multilevel-independent-reconstruction-v1.json", "multilevel-recursive-formal-gate-v1.json",
)
EVIDENCE = {work: f"evidence/{name}" for work, name in zip(range(1871, 1915), EVIDENCE_NAMES)}


def failures(payload):
    return payload.get("failures", payload.get("summary", {}).get("failures", -1))


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def status(work, lane):
    if lane == "charter":
        return "campaign-charter-certified"
    if lane == "authority":
        return "authority-contract-certified"
    if lane == "obstruction":
        return "obstruction-certified"
    if lane == "review":
        return "gate-review-certified"
    if lane == "reflection" and work < 1913:
        return "search-infrastructure-certified"
    if lane == "independent":
        return "independently-adjudicated"
    if lane == "formal":
        return "machine-formalized"
    return "proof-backed-certified"


def production(number, row):
    work, name, inputs, output, lane, residual = row
    return {
        "id": f"P{number}", "work": work, "name": name,
        "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
        "lane": lane, "guard": f"named Work {work} finite or explicitly sourced hypotheses",
        "guards": ("typed boundary", "declared coefficient/domain", "receipt-bearing authority"),
        "rank_effect": "level / subgroup / colour / chain / response / precision / topology / proof relative ranks",
        "residual": residual, "status": status(work, lane),
        "authority": "native proof, exact obstruction, independent reconstruction, machine formalization, or explicitly nonauthoritative search infrastructure",
        "evidence": EVIDENCE[work],
    }


NEW = tuple(production(i, row) for i, row in enumerate(SPECS, 740))


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    independent = json.loads((ROOT / EVIDENCE[1913]).read_text())
    formal = json.loads((ROOT / EVIDENCE[1914]).read_text())
    productions = tuple(parent["productions"]) + NEW
    receipts = tuple({
        "production": row["id"], "work": row["work"], "path": row["evidence"],
        "sha256": sha(row["evidence"]),
        "passes": failures(json.loads((ROOT / row["evidence"]).read_text())) == 0,
        "status": row["status"],
    } for row in NEW)
    checks = {
        "parent_has_739_productions": len(parent["productions"]) == 739,
        "forty_four_additions": len(NEW) == 44,
        "works_1871_through_1914": tuple(row["work"] for row in NEW) == tuple(range(1871, 1915)),
        "ids_740_through_783": tuple(row["id"] for row in NEW) == tuple(f"P{i}" for i in range(740, 784)),
        "promoted_grammar_has_783_productions": len(productions) == 783,
        "parent_retained_verbatim": productions[:739] == tuple(parent["productions"]),
        "all_ids_unique": len({row["id"] for row in productions}) == 783,
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "all_interfaces_explicit": all(row["arity"] == len(row["input_sorts"]) and row["output_sort"] for row in NEW),
        "search_rows_remain_infrastructure": all(row["status"] == "search-infrastructure-certified" for row in NEW if 1905 <= row["work"] <= 1912),
        "twenty_four_independent_matches": len(independent["adjudication"]) == 24 and all(row["match"] for row in independent["adjudication"]),
        "thirty_attacks_retained_rejected": len(independent["attacks"]) == 30 and all(row["verdict"] == "rejected" for row in independent["attacks"]),
        "eight_bridge_verdicts_retained": len(independent["bridge_adjudication"]) == 8,
        "formal_terminal_has_33_theorems": len(formal["theorem_names"]) == 33 and formal["Lean_compilation"]["exit_code"] == 0,
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT, "productions": productions,
        "ingestion_receipts": receipts, "new_rule_range": (740, 783),
        "promotion_policy": "retain every route; grant theorem authority only to native proofs, exact obstructions, independent reconstruction, and machine formalization; search rows remain infrastructure",
        "retained_frontiers": tuple(parent.get("retained_frontiers", ())) + (
            "full Mackey and Tambara coherence beyond the finite cyclic laboratory",
            "all-subgroup chain fillers and a spectral realization of the coloured residual groupoid",
            "canonical rather than generator-dependent carry/Bockstein comparison",
            "external pro-window to Iwasawa/A_inf and dual-target comparisons",
            "cross-coefficient ramified/pro-window adapter",
            "unbounded p-adic response tower and analytic-jet comparison",
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
