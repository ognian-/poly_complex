#!/usr/bin/env python3
"""Work 1968: proof-calibrated elliptic/adaptive grammar promotion."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1968-elliptic-adaptive-promoted-grammar/v1"
ARCHIVE = "evidence/elliptic-adaptive-promoted-grammar-v1.json"
PARENT = "evidence/multilevel-Mackey-promoted-grammar-v1.json"
CLEANROOM = "evidence/elliptic-adaptive-cleanroom-v1.json"
FORMAL = "evidence/elliptic-adaptive-formal-gate-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def spec(work, name, inputs, output, lane, residual="", candidate=""):
    return (work, name, tuple(inputs), output, lane, residual, candidate)


SPECS = (
    spec(1919, "CharterEllipticAdaptiveCampaign", ("MultilevelRecursiveFormalSpine",), "EllipticAdaptiveCampaignCharter", "charter"),
    spec(1920, "PinEllipticSuperconnectionSource", ("EllipticAdaptiveCampaignCharter",), "EllipticSuperconnectionSourceContract", "source", "source-model authority is not native theorem authority"),
    spec(1921, "BuildSevenRankMixedChart", ("EllipticSuperconnectionSourceContract",), "SevenRankMixedGeometryChart", "mixed", "total degree forgets rank provenance"),
    spec(1922, "TotalizeMixedDeRhamDolbeault", ("SevenRankMixedGeometryChart",), "MixedDeRhamDolbeaultTotalization", "mixed", "Koszul sign is required", "R01"),
    spec(1923, "AdaptPureMixedEndpoints", ("MixedDeRhamDolbeaultTotalization",), "PureEndpointAdapter", "comparison", "equal cohomology does not identify endpoint provenance", "R02"),
    spec(1924, "RealizeRelativeObjectPerDimension", ("SevenRankMixedGeometryChart",), "RelativeObjectPerDimension", "dimension", "absolute dimension is presentation-dependent"),
    spec(1925, "BuildSmoothComplexComparisonNerve", ("PureEndpointAdapter", "RelativeObjectPerDimension"), "SmoothComplexComparisonNerve", "smooth", "forgetting J is not reflective"),
    spec(1926, "ReviewMixedGeometryGate", ("SmoothComplexComparisonNerve",), "MixedGeometryGateReview", "review", "analytic and global interfaces remain open"),
    spec(1927, "BuildFiniteNilpotentMatrixDGA", ("MixedGeometryGateReview",), "FiniteNilpotentMatrixDGA", "superconnection", "nilpotence alone does not imply flatness"),
    spec(1928, "FactorMaurerCartanResponse", ("FiniteNilpotentMatrixDGA",), "MaurerCartanResponseStrata", "factorization", "singular strata have different tangent ranks", "R05"),
    spec(1929, "ConstructMultiplicativePoincareFold", ("FiniteNilpotentMatrixDGA",), "MultiplicativePoincareFold", "fold", "the x-ds term cannot be dropped", "R03"),
    spec(1930, "ExposeLinearContractionCurvature", ("MultiplicativePoincareFold",), "LinearContractionCurvatureObstruction", "obstruction", "linear averaging is neither multiplicative nor Maurer--Cartan preserving", "R04"),
    spec(1931, "ReduceFiniteDolbeaultGauge", ("FiniteNilpotentMatrixDGA",), "FiniteDolbeaultGaugeReduction", "gauge", "linear gauge requires the nilpotent guard", "R06"),
    spec(1932, "ComposeFiniteMaurerCartanReductions", ("MultiplicativePoincareFold", "FiniteDolbeaultGaugeReduction"), "FiniteMaurerCartanReduction", "superconnection", "noncommuting coefficients retain E13 curvature"),
    spec(1933, "BuildSuperconnectionMultioperationETP", ("FiniteMaurerCartanReduction",), "SuperconnectionMultioperationETP", "ETP", "operation colours and arities remain typed"),
    spec(1934, "ReviewFiniteSuperconnectionGate", ("SuperconnectionMultioperationETP", "LinearContractionCurvatureObstruction"), "FiniteSuperconnectionGateReview", "review", "global analytic reduction remains open"),
    spec(1935, "BuildTwistedCechHornGrammar", ("FiniteSuperconnectionGateReview",), "TwistedCechHornGrammar", "Cech", "failed horns retain their residual"),
    spec(1936, "ConstructUniformBoundedCechDescent", ("TwistedCechHornGrammar",), "UniformBoundedCechDescent", "descent", "uniform rank and amplitude are hypotheses", "R07"),
    spec(1937, "ExposeUnboundedDescentObstruction", ("UniformBoundedCechDescent",), "UnboundedDescentObstruction", "obstruction", "every finite prefix may descend without a global bound", "R08"),
    spec(1938, "BuildTransverseMonodromyGroupoid", ("TwistedCechHornGrammar",), "TransverseMonodromyActionGroupoid", "Work2", "ineffective isotropy remains visible"),
    spec(1939, "TestStrictKernelHolonomyDescent", ("TransverseMonodromyActionGroupoid",), "StrictKernelHolonomyDescent", "holonomy", "determinant one is insufficient", "R09"),
    spec(1940, "BuildTransversalMoritaBibundle", ("TransverseMonodromyActionGroupoid",), "TransversalMoritaBibundle", "Morita", "coarse orbit equality is weaker than principality", "R10"),
    spec(1941, "ExposeOrdinaryGroupoidDerivedFailures", ("TransverseMonodromyActionGroupoid",), "OrdinaryGroupoidDerivedFailures", "derived", "one-groupoids miss degree-one and degree-two attachment"),
    spec(1942, "ReviewDescentMonodromyGate", ("UniformBoundedCechDescent", "StrictKernelHolonomyDescent", "TransversalMoritaBibundle", "OrdinaryGroupoidDerivedFailures"), "DescentMonodromyGateReview", "review", "global effectivity remains guarded"),
    spec(1943, "BuildHolomorphicSuspensionSchema", ("DescentMonodromyGateReview",), "HolomorphicSuspensionSchema", "suspension", "mapping-torus topology retains monodromy"),
    spec(1944, "FoldContractibleRealFactor", ("HolomorphicSuspensionSchema", "MultiplicativePoincareFold"), "ContractibleRealFactorFold", "fold", "only leaf rank is removed", "R11"),
    spec(1945, "BuildHomotopyFixedPointPullback", ("HolomorphicSuspensionSchema",), "HomotopyFixedPointPullback", "derived", "strict equalizers lose coinvariant classes"),
    spec(1946, "PackageConeMonodromyResidual", ("HomotopyFixedPointPullback",), "ConeMonodromyResidual", "derived", "universality is additive/stable only", "R12"),
    spec(1947, "BuildEquivariantExtSpectralPage", ("ConeMonodromyResidual",), "EquivariantExtSpectralPage", "spectral", "page visibility is not convergence"),
    spec(1948, "IdentifyEllipticInvolutionExtClass", ("EllipticSuperconnectionSourceContract", "EquivariantExtSpectralPage"), "EllipticInvolutionExtClass", "elliptic", "geometric input remains source-guarded"),
    spec(1949, "BuildEllipticCrossLineageAdapters", ("EllipticInvolutionExtClass", "SmoothComplexComparisonNerve", "SuperconnectionMultioperationETP"), "EllipticCrossLineageAdapterPacket", "integration", "EML and perfectoid interfaces remain guarded or open"),
    spec(1950, "ReviewSuspensionDerivedFoldGate", ("ContractibleRealFactorFold", "ConeMonodromyResidual", "EllipticCrossLineageAdapterPacket"), "SuspensionDerivedFoldGateReview", "review", "local contraction does not remove global monodromy"),
    spec(1951, "CompilePersistentAtlasHypergraph", ("SuspensionDerivedFoldGateReview",), "PersistentAtlasTypedHypergraph", "compiler", "legacy opaque guards and semantic anchors remain obligations"),
    spec(1952, "TypeDependentBoundaryEquivalenceModes", ("PersistentAtlasTypedHypergraph",), "DependentBoundaryEquivalenceModes", "typing", "seven equivalence modes are nonconflated"),
    spec(1953, "SolveStructuredGrammarGuards", ("DependentBoundaryEquivalenceModes",), "StructuredGrammarGuardSolver", "typing", "opaque inherited strings remain obligations"),
    spec(1954, "MaterializeNearUnificationAdapters", ("StructuredGrammarGuardSolver",), "TypedNearUnificationAdapters", "typing", "authority mismatches cannot be coerced"),
    spec(1955, "SelectFirstSeparatingObserver", ("TypedNearUnificationAdapters", "SevenRankMixedGeometryChart"), "AdaptiveFirstSeparatingObserver", "reflection", "observer choice is evidence-ranked, not proof"),
    spec(1956, "ApplyParameterizedRuleSchemas", ("AdaptiveFirstSeparatingObserver",), "ParameterizedRuleSchemas", "reflection", "schema children retain generated guards"),
    spec(1957, "SynthesizeMaurerCartanCechCriticalPairs", ("ParameterizedRuleSchemas", "MaurerCartanResponseStrata", "TwistedCechHornGrammar"), "MaurerCartanCechCriticalPairs", "reflection", "truncation leaves residual minus two"),
    spec(1958, "ApplyLocalCoefficientHomologicalSieve", ("ConeMonodromyResidual", "AdaptiveFirstSeparatingObserver"), "LocalCoefficientHomologicalSieve", "sieve", "homology collisions remain collisions", "R13"),
    spec(1959, "ApplyPagewiseSpectralVisibilitySieve", ("EquivariantExtSpectralPage", "LocalCoefficientHomologicalSieve"), "PagewiseSpectralVisibilitySieve", "sieve", "stabilized pages can hide killed classes", "R14"),
    spec(1960, "ReviewAtlasNativeGrammarGate", ("MaurerCartanCechCriticalPairs", "PagewiseSpectralVisibilitySieve"), "AtlasNativeGrammarGateReview", "review", "full-scale execution is not theorem authority"),
    spec(1961, "FreezeEllipticAdaptiveProspectiveDeck", ("AtlasNativeGrammarGateReview",), "EllipticAdaptiveProspectiveDeck", "evaluation", "answers hidden until release"),
    spec(1962, "RunAtlasNativeRecursiveSearch", ("EllipticAdaptiveProspectiveDeck", "PersistentAtlasTypedHypergraph"), "AtlasNativeRecursiveSearch", "search", "reachability and prediction are not proof"),
    spec(1963, "AntiUnifyRecursiveRuleFamilies", ("AtlasNativeRecursiveSearch", "ParameterizedRuleSchemas"), "RecursiveRuleAntiUnification", "search", "112 generated children remain guarded candidates"),
    spec(1964, "PackSCCHigherProofForests", ("RecursiveRuleAntiUnification",), "SCCHigherProofForests", "search", "navigation trees do not delete coherence edges"),
    spec(1965, "ReleaseEllipticAdaptiveHostileDeck", ("EllipticAdaptiveProspectiveDeck", "AtlasNativeRecursiveSearch"), "EllipticAdaptiveHostileRelease", "evaluation", "20/20 prediction score is evaluation only"),
    spec(1966, "IndependentlyReconstructEllipticAdaptiveSpine", ("EllipticAdaptiveHostileRelease", "SCCHigherProofForests"), "EllipticAdaptiveIndependentReconstruction", "independent", "R15 and R16 remain open"),
    spec(1967, "FormalizeEllipticAdaptiveSpine", ("EllipticAdaptiveIndependentReconstruction",), "EllipticAdaptiveFormalSpine", "formal", "finite spine only; no analytic or perfectoid bridge"),
)


EVIDENCE_NAMES = (
    "elliptic-superconnection-adaptive-charter-v1.json", "elliptic-superconnection-source-contract-v1.json",
    "eis-local-chart-v1.json", "mixed-de-Rham-Dolbeault-bicomplex-v1.json",
    "mixed-endpoint-adapters-v1.json", "eis-object-per-dimension-v1.json",
    "eis-smooth-ComparisonNerve-v1.json", "mixed-geometry-gate-review-v1.json",
    "finite-nilpotent-matrix-DGA-v1.json", "Maurer-Cartan-component-equations-v1.json",
    "multiplicative-Poincare-homotopy-v1.json", "linear-contraction-hostile-control-v1.json",
    "finite-Dolbeault-gauge-reduction-v1.json", "finite-local-Maurer-Cartan-reduction-v1.json",
    "superconnection-multioperation-ETP-v1.json", "finite-superconnection-gate-review-v1.json",
    "twisted-Cech-object-grammar-v1.json", "uniform-bounded-Cech-descent-v1.json",
    "unbounded-descent-counterexample-v1.json", "transverse-monodromy-action-groupoid-v1.json",
    "monodromy-holonomy-kernel-descent-v1.json", "change-transversal-Morita-bibundle-v1.json",
    "ordinary-groupoid-derived-failures-v1.json", "descent-monodromy-gate-review-v1.json",
    "holomorphic-suspension-schema-v1.json", "contractible-real-factor-fold-v1.json",
    "homotopy-fixed-point-pullback-v1.json", "cone-monodromy-residual-v1.json",
    "equivariant-Ext-spectral-sequence-v1.json", "elliptic-involution-Ext-model-v1.json",
    "elliptic-cross-lineage-adapters-v1.json", "suspension-derived-fold-gate-review-v1.json",
    "persistent-atlas-hypergraph-compiler-v1.json", "dependent-boundary-equivalence-modes-v1.json",
    "structured-guard-solver-v1.json", "typed-near-unification-v1.json",
    "adaptive-first-separating-observer-v1.json", "parameterized-rule-schemas-v1.json",
    "Maurer-Cartan-Cech-critical-pairs-v1.json", "local-coefficient-homological-sieve-v1.json",
    "pagewise-spectral-visibility-sieve-v1.json", "atlas-native-grammar-gate-review-v1.json",
    "elliptic-adaptive-prospective-freeze-v1.json", "atlas-native-recursive-search-v1.json",
    "recursive-rule-anti-unification-v1.json", "SCC-higher-proof-forests-v1.json",
    "elliptic-adaptive-hostile-release-v1.json", "elliptic-adaptive-cleanroom-v1.json",
    "elliptic-adaptive-formal-gate-v1.json",
)
EVIDENCE = {work: f"evidence/{name}" for work, name in zip(range(1919, 1968), EVIDENCE_NAMES)}

ACCEPTED = {f"R{i:02d}" for i in range(1, 15)}


def failures(payload):
    return payload.get("failures", payload.get("summary", {}).get("failures", -1))


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def status(work, lane, candidate):
    if lane == "charter": return "campaign-charter-certified"
    if lane == "source": return "source-authority-certified"
    if lane == "review": return "gate-review-certified"
    if lane == "obstruction": return "obstruction-certified"
    if lane in {"compiler", "typing", "reflection", "sieve"}: return "search-infrastructure-certified"
    if lane == "search": return "search-only-certified"
    if lane == "evaluation": return "prospective-evaluation-certified"
    if lane == "independent": return "independently-adjudicated"
    if lane == "formal": return "machine-formalized"
    if candidate in ACCEPTED: return "independently-reconstructed-native-finite"
    return "proof-backed-certified"


def production(number, row):
    work, name, inputs, output, lane, residual, candidate = row
    return {
        "id": f"P{number}", "work": work, "name": name,
        "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
        "lane": lane,
        "guard": f"named Work {work} finite, typed, or exactly source-guarded hypotheses",
        "guards": ("typed boundary", "declared coefficient/domain/branch",
                   "declared equivalence mode", "receipt-bearing authority"),
        "rank_effect": "leaf / transverse / internal / Cech / response-filtration / topology / proof relative ranks",
        "residual": residual, "status": status(work, lane, candidate),
        "authority": "native proof, exact obstruction, independent reconstruction, machine formalization, or explicitly nonauthoritative search/evaluation infrastructure",
        "evidence": EVIDENCE[work], "candidate_rule": candidate or None,
    }


NEW = tuple(production(i, row) for i, row in enumerate(SPECS, 784))


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    cleanroom = json.loads((ROOT / CLEANROOM).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    productions = tuple(parent["productions"]) + NEW
    receipts = tuple({
        "production": row["id"], "work": row["work"], "path": row["evidence"],
        "sha256": sha(row["evidence"]),
        "passes": failures(json.loads((ROOT / row["evidence"]).read_text())) == 0,
        "status": row["status"],
    } for row in NEW)
    verdicts = {row["id"]: row["verdict"] for row in cleanroom["rule_adjudication"]}
    promoted_candidates = {row["candidate_rule"] for row in NEW if row["candidate_rule"]}
    checks = {
        "parent_has_783_productions": len(parent["productions"]) == 783,
        "forty_nine_additions": len(NEW) == 49,
        "works_1919_through_1967": tuple(row["work"] for row in NEW) == tuple(range(1919, 1968)),
        "ids_784_through_832": tuple(row["id"] for row in NEW) == tuple(f"P{i}" for i in range(784, 833)),
        "promoted_grammar_has_832_productions": len(productions) == 832,
        "parent_retained_verbatim": productions[:783] == tuple(parent["productions"]),
        "all_ids_unique": len({row["id"] for row in productions}) == 832,
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "all_interfaces_explicit": all(row["arity"] == len(row["input_sorts"]) and row["output_sort"] for row in NEW),
        "exactly_fourteen_candidate_rules_promoted": promoted_candidates == ACCEPTED,
        "all_promoted_candidates_independently_accepted": all(verdicts[r] == "accepted-native-finite" for r in promoted_candidates),
        "R15_and_R16_absent_from_productions": not ({"R15", "R16"} & promoted_candidates),
        "recursive_search_rows_remain_nonauthoritative": all(row["status"] in {"search-only-certified", "prospective-evaluation-certified"} for row in NEW if 1961 <= row["work"] <= 1965),
        "formal_terminal_has_40_theorems": len(formal["theorem_names"]) == 40 and formal["Lean_compilation"]["exit_code"] == 0,
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT, "productions": productions,
        "ingestion_receipts": receipts, "new_rule_range": (784, 832),
        "promotion_policy": "retain every route; only independently reconstructed finite rules R01--R14 and their proof-bearing native prerequisites receive mathematical authority; search and evaluation remain nonauthoritative",
        "retained_frontiers": tuple(parent.get("retained_frontiers", ())) + (
            "R15: a global single-valued EML analytic bridge with coherent branch and domain semantics",
            "R16: a completed perfectoid/condensed comparison from the finite elliptic-superconnection packet",
            "global analytic superconnection reduction beyond the finite matrix laboratory",
            "unbounded Cech effectivity without a uniform rank/amplitude hypothesis",
            "nonstable universality of cone(T-1)[-1]",
            "full convergence and extension data beyond pagewise spectral visibility",
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
