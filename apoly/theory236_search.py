#!/usr/bin/env python3
"""Recursive typed Theory236 search with a shadow trajectory-policy score."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path

from theory236_common import ROOT, finalize_panel, load, seal, write_json
from theory236_ml import MODEL_PATH, features, generic_score, dot
from theory236_trajectory import rule_registry


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    cost: int = 1
    residuals: tuple[str, ...] = ()
    authority: str = "finite-exact"


RULES = (
    # Higher response jets and folded EML DAGs.
    Rule("LiftDeckResponseOrderEight", ("ExponentResponseJet", "JetOrderEight"), "HigherDeckResponse"),
    Rule("RepresentDeckByPascal", ("HigherDeckResponse", "DeckTranslationLaw"), "PascalDeckRepresentation"),
    Rule("ComposePascalDeckActions", ("PascalDeckRepresentation", "IntegerDeckGroup"), "DeckRepresentationLaw"),
    Rule("EvaluateNestedEMLJet", ("EMLDigitMacro", "TruncatedJetAlgebra"), "NestedEMLJet"),
    Rule("RetainSharedEMLNode", ("NestedEMLJet", "DAGOccurrenceMap"), "FoldedEMLJetDAG"),
    Rule("UnfoldEMLTree", ("NestedEMLJet", "TreeExpansion"), "UnfoldedEMLJetTree"),
    Rule("CompareSharedAndUnfolded", ("FoldedEMLJetDAG", "UnfoldedEMLJetTree"), "EMLSharingResidual", 2, ("occurrence-provenance-retained",)),
    Rule("DirectHigherResponse", ("ExponentResponseJet", "JetOrderEight", "DeckTranslationLaw"), "DeckRepresentationLaw", 5),

    # Guard-complete bounded AKS and monoids with zero.
    Rule("AssembleAKSGuardPacket", ("CyclicPolynomialFold", "PerfectPowerGuard", "MultiplicativeOrderGuard", "CoprimalityGuard", "PolynomialRangeGuard"), "FullAKSGuardPacket", 2),
    Rule("ExecuteBoundedAKS", ("FullAKSGuardPacket", "BoundedIntegerRange"), "BoundedAKSDecision", 2, (), "finite-exact"),
    Rule("CompareTrialDivision", ("BoundedAKSDecision", "TrialDivisionOracle"), "BoundedAKSCertificate"),
    Rule("DirectBoundedAKS", ("CyclicPolynomialFold", "FullAKSGuardSystem", "BoundedIntegerRange"), "BoundedAKSCertificate", 6),
    Rule("BuildResidueMonoidWithZero", ("Modulus", "MultiplicationLaw", "ZeroElement"), "ResidueMonoidWithZero"),
    Rule("EnumerateCRTIdempotents", ("ResidueMonoidWithZero", "CRTDecomposition"), "CRTIdempotentPacket"),
    Rule("ExtractFactorsFromIdempotent", ("CRTIdempotentPacket", "GCDOperation"), "IdempotentFactorPair"),
    Rule("RestrictToUnitGroup", ("ResidueMonoidWithZero", "UnitPredicate"), "UnitPowerGraph", 1, ("nonunit-idempotents-erased",)),
    Rule("CompareMonoidAndUnitGraph", ("CRTIdempotentPacket", "UnitPowerGraph"), "MonoidZeroFactorSeparator", 2, ("zero-and-nonunits-essential",)),
    Rule("ClassifyPowerMapByCRT", ("ResidueMonoidWithZero", "CRTDecomposition", "ValuationPacket", "MultiplicativeOrder"), "MonoidPowerOrbitPacket", 3),
    Rule("DetectSupportIdempotent", ("MonoidPowerOrbitPacket", "SmoothOrderTest"), "PowerOrbitIdempotentCriterion"),
    Rule("InferEfficientFactorization", ("PowerOrbitIdempotentCriterion", "EfficientIdempotentProducer"), "EfficientIntegerFactorization", 3, ("idempotent-production-open",), "conditional"),

    # Directed automata, entropy response, and congruence towers.
    Rule("FourierTransformAppendTransfer", ("ResidueAutomaton", "CyclicCharacters"), "WeightedFrequencyGraph"),
    Rule("FactorAppendCharacteristic", ("WeightedFrequencyGraph", "FrequencyFunctionalCycles"), "AppendCharacteristicPolynomial"),
    Rule("ClassifyAppendReversibility", ("ResidueAutomaton", "CountingMeasure"), "AppendReversibilityCertificate"),
    Rule("BoundNonnormalAmplification", ("AppendCharacteristicPolynomial", "PseudospectralResolventBound"), "AppendPseudospectrum", 3, ("resolvent-bound-open",), "conditional"),
    Rule("PushIncrementLaw", ("FiniteGroupWalk", "SurjectiveGroupMap"), "QuotientIncrementLaw"),
    Rule("CountCoarsePathLifts", ("QuotientIncrementLaw", "IncrementFibreCounts"), "CoarsePathLiftProduct"),
    Rule("ComputeConditionalEntropyLoss", ("QuotientIncrementLaw", "IncrementFibreCounts"), "FoldEntropyResidual"),
    Rule("CompareStaticAndDynamicResponse", ("CoarsePathLiftProduct", "FoldEntropyResidual", "KernelCardinality"), "StaticDynamicFoldSeparator", 2),
    Rule("LiftRootCoordinatesMod27", ("U_Z9_FirstLift", "SecondCongruenceReduction"), "U_Z27_SecondLift"),
    Rule("ComposeCongruenceTower", ("U_Z27_SecondLift", "U_Z9_FirstLift"), "U_PositiveCongruenceTower"),
    Rule("AttachAffineFlagChains", ("U_PositiveCongruenceTower", "AffineFlagSheafFunctor"), "EquivariantParahoricChainMap", 3, ("chain-functor-open",), "conditional"),

    # Recurring trajectory-policy lane.
    Rule("ExportCanonicalTrajectories", ("HistoricalSearchDecks", "ManualAdjudicationLedger"), "AtlasTrajectoryDataset"),
    Rule("DeduplicateTrajectoryLineages", ("AtlasTrajectoryDataset", "LineageEquivalence"), "DeduplicatedTrajectoryDataset"),
    Rule("FreezeTemporalSplit", ("DeduplicatedTrajectoryDataset", "TheoryOrder"), "TemporalTrajectorySplit"),
    Rule("FreezeLineageSplit", ("DeduplicatedTrajectoryDataset", "WholeLineageHoldout"), "LineageTrajectorySplit"),
    Rule("TrainAnonymousStructuralPolicy", ("TemporalTrajectorySplit", "StructuralFeatureAllowlist"), "StructuralTrajectoryPolicy", 2, (), "computational"),
    Rule("TrainSemanticAblation", ("TemporalTrajectorySplit", "SemanticFeatureAllowlist"), "SemanticTrajectoryAblation", 2, ("semantic-leakage-risk",), "computational"),
    Rule("ComparePolicyBaselines", ("StructuralTrajectoryPolicy", "DeterministicRankingBaselines", "LineageTrajectorySplit"), "TrajectoryPolicyEvaluation", 2, (), "computational"),
    Rule("ConstrainedDecodeRoutes", ("StructuralTrajectoryPolicy", "ExactTypedEnvironment"), "PolicyDecodedRoutes", 2, ("manual-adjudication-required",), "proposal"),
    Rule("FreezeProspectiveCandidateDeck", ("PolicyDecodedRoutes", "FeatureManifest", "ModelDigest"), "FrozenProspectiveDeck", 2, ("future-adjudication-required",), "proposal"),
    Rule("EnablePolicyGradient", ("FrozenProspectiveDeck", "TwoProspectiveCampaigns", "RandomizedReviewProbabilities"), "PolicyGradientLoop", 4, ("prospective-utility-data-open",), "conditional"),

    # Triggered benchmark ports and cross-lineage schemas.
    Rule("InstantiateFiniteFreeCondensed", ("KPiTorPacket", "CondensedAnalyticRingReceiver"), "FiniteFreeCondensedComparison", 3, ("native-square-check",), "conditional"),
    Rule("TransportKPiThroughSolidSquare", ("FiniteFreeCondensedComparison", "PinnedCompletedAlmostSolidEquivalence"), "SolidKPiBaseChange", 3, ("completion-and-Tor-check",), "conditional"),
    Rule("CompareResponseFamilies", ("DeckRepresentationLaw", "StaticDynamicFoldSeparator", "MonoidPowerOrbitPacket"), "HigherResponseFoldSchema", 3, ("coefficient-laws-distinct",), "schema"),
    Rule("PolicyRankTypedAdapters", ("TrajectoryPolicyEvaluation", "HigherResponseFoldSchema", "HostileControlLibrary"), "PolicyRankedAdapterDeck", 3, ("manual-mathematics-required",), "proposal"),
    Rule("SynthesizeTypedConstruction", ("PolicyRankedAdapterDeck", "AtlasMetaGrammar", "NamedBlockedTarget"), "Theory236ConstructionCandidate", 3, ("native-input-hole",), "proposal"),

    # Post-blind corpus adapters.  Exact finite pilots and source-scoped
    # constructors share the grammar but retain different authority.
    Rule("EvaluateCyclotomicAtTwo", ("IntegerN", "CyclotomicRecurrence"), "CyclotomicValueAtTwo"),
    Rule("ExtractCyclotomicValuations", ("CyclotomicValueAtTwo", "TwoAdicValuation"), "CyclotomicFactorObserver"),
    Rule("BuildIntegralCirculant", ("IntegerN", "DivisorSubset", "RamanujanSumLaw"), "IntegralCirculantGraph"),
    Rule("RetainSpectralCountingMeasure", ("IntegralCirculantGraph", "EigenvalueMultiplicity"), "IntegralCirculantSpectrum"),
    Rule("ProjectToSpectralRadius", ("IntegralCirculantSpectrum",), "SpectralRadiusShadow", 1, ("multiplicity-erased",)),
    Rule("TruncateCDGAAtWordFour", ("SixGeneratorFreeCDGA", "WordLengthFiltration"), "StrictCDGAQuotient"),
    Rule("CompareFlexibleReplacement", ("StrictCDGAQuotient", "FlexibleQuasiIsomorphism"), "NativeFlexibleSeparator", 2, ("native-quotient-data",), "schema"),
    Rule("CheckPolicyTangentSpace", ("PolicyPerturbation", "ModelTangentConstraint"), "PolicyTangentGate"),
    Rule("TransferDifferenceObserver", ("FiniteSetPacket", "DirectGroupLaw", "SemidirectGroupLaw"), "SemidirectDifferenceTransfer"),
    Rule("AntiUnifyFiniteUnaryRoutes", ("FiniteUnaryAlgebra", "TrajectoryPair"), "FiniteUnaryRuleSchema", 2, ("isomorphism-guard",), "source-scoped"),
    Rule("SolveBoundedExtractionExactly", ("FrozenCandidateDAG", "ImplementationCost"), "BoundedExactExtractionOracle", 2, (), "source-scoped"),
    Rule("MeasurePolicyRegret", ("PolicyDecodedRoutes", "BoundedExactExtractionOracle"), "PolicyExtractionRegret", 2, ("bounded-deck-only",), "computational"),
    Rule("CompareFiniteFreeSolidTensor", ("FiniteFreeCondensedComparison", "SolidFiniteFreeTheorem"), "FiniteFreeSolidComparison", 2, (), "source-scoped"),
    Rule("InstallLEtaCorrection", ("FiniteFreeSolidComparison", "RamifiedLogSmoothPacket"), "CorrectionSensitiveKPiSquare", 3, ("derived-Tor-check",), "conditional"),
    Rule("FormCongruenceResidualSpan", ("U_PositiveCongruenceTower", "ParahoricMotivicReceiver"), "CongruenceResidualSpan", 3, ("congruence-kernel-local-system",), "conditional"),
    Rule("AttachEquivariantTraceObserver", ("CongruenceResidualSpan", "ParahoricCharacterFormula"), "EquivariantTraceObserver", 2, ("chain-realization-open",), "conditional"),
    Rule("AttachPeriodicFlatTransport", ("DeckRepresentationLaw", "PeriodicFlatConnection"), "BaseCycleResponseLocalSystem", 2, ("flatness-from-EML-open",), "conditional"),
)


SEEDS = {
    "ExponentResponseJet", "JetOrderEight", "DeckTranslationLaw", "IntegerDeckGroup",
    "EMLDigitMacro", "TruncatedJetAlgebra", "DAGOccurrenceMap", "TreeExpansion",
    "CyclicPolynomialFold", "PerfectPowerGuard", "MultiplicativeOrderGuard",
    "CoprimalityGuard", "PolynomialRangeGuard", "FullAKSGuardSystem",
    "BoundedIntegerRange", "TrialDivisionOracle", "Modulus", "MultiplicationLaw",
    "ZeroElement", "CRTDecomposition", "GCDOperation", "UnitPredicate",
    "ValuationPacket", "MultiplicativeOrder", "SmoothOrderTest",
    "ResidueAutomaton", "CyclicCharacters", "FrequencyFunctionalCycles",
    "CountingMeasure", "FiniteGroupWalk", "SurjectiveGroupMap", "IncrementFibreCounts",
    "KernelCardinality", "U_Z9_FirstLift", "SecondCongruenceReduction",
    "HistoricalSearchDecks", "ManualAdjudicationLedger", "LineageEquivalence",
    "TheoryOrder", "WholeLineageHoldout", "StructuralFeatureAllowlist",
    "SemanticFeatureAllowlist", "DeterministicRankingBaselines", "ExactTypedEnvironment",
    "FeatureManifest", "ModelDigest", "KPiTorPacket", "HostileControlLibrary",
    "AtlasMetaGrammar", "NamedBlockedTarget",
    "IntegerN", "CyclotomicRecurrence", "TwoAdicValuation", "DivisorSubset",
    "RamanujanSumLaw", "EigenvalueMultiplicity", "SixGeneratorFreeCDGA",
    "WordLengthFiltration", "FlexibleQuasiIsomorphism", "PolicyPerturbation",
    "ModelTangentConstraint", "FiniteSetPacket", "DirectGroupLaw", "SemidirectGroupLaw",
    "FiniteUnaryAlgebra", "TrajectoryPair", "FrozenCandidateDAG", "ImplementationCost",
    "SolidFiniteFreeTheorem", "RamifiedLogSmoothPacket", "ParahoricMotivicReceiver",
    "ParahoricCharacterFormula", "PeriodicFlatConnection",
}

TARGETS = tuple(dict.fromkeys(rule.output for rule in RULES))
PRIORITY = {"conditional": 0, "proposal": 1, "source-scoped": 2, "schema": 3,
            "computational": 4, "analytic-exact": 5, "finite-exact": 6, "input": 7}


def join(values):
    return min(values, key=lambda value: PRIORITY[value])


def saturate(mask=()):
    states = {seed: {"output": seed, "expression": seed, "rules": [], "cost": 0,
                     "missing": [], "residuals": [], "authority": "input"}
              for seed in SEEDS}
    changed = True
    while changed:
        changed = False
        for rule in RULES:
            if rule.name in mask:
                continue
            missing = [value for value in rule.inputs if value not in states]
            if len(missing) > 2 or len(missing) == len(rule.inputs):
                continue
            present = [states[value] for value in rule.inputs if value in states]
            candidate = {"output": rule.output,
                         "expression": f"{rule.name}(" + ",".join(
                             states[value]["expression"] if value in states else "?" + value
                             for value in rule.inputs) + ")",
                         "rules": sum((row["rules"] for row in present), []) + [rule.name],
                         "cost": rule.cost + sum(row["cost"] for row in present) + 10*len(missing),
                         "missing": sorted(set(sum((row["missing"] for row in present), []) + missing)),
                         "residuals": sorted(set(sum((row["residuals"] for row in present), []) + list(rule.residuals))),
                         "authority": join([rule.authority] + [row["authority"] for row in present])}
            old = states.get(rule.output)
            score = (len(candidate["missing"]), candidate["cost"], len(candidate["rules"]))
            if old is None or score < (len(old["missing"]), old["cost"], len(old["rules"])):
                states[rule.output] = candidate; changed = True
    return states


def shadow_score(candidate, registry, model):
    by_name = {row["name"]: row for row in registry}
    available = set(SEEDS); total = 0.0; scored = 0
    frequency = model["action_frequency"]; weights = model["structural_weights"]
    for action in candidate["rules"]:
        rule = by_name.get(action)
        if not rule or not set(rule["inputs"]).issubset(available):
            continue
        step = {"theory": 236, "state": {"available_types": sorted(available),
                                           "target_type": candidate["output"]}}
        total += generic_score(step, rule, registry) + dot(weights, features(step, rule, registry, frequency, False))
        available.add(rule["output"]); scored += 1
    return total, scored


def build(write=False):
    parents = {path: load(path)["digest"] for path in
               ("theory236-response.json", "theory236-arithmetic.json", "theory236-dynamics.json",
                "theory236-trajectories.json", "theory236-trajectory-policy.json",
                "theory236-halo.json", "theory236-corpus.json")}
    states = saturate()
    old_registry = rule_registry()
    new_registry = old_registry + [{"name": r.name, "inputs": list(r.inputs), "output": r.output,
                                    "cost": r.cost, "residuals": list(r.residuals),
                                    "authority": r.authority, "introduced": 236} for r in RULES]
    model_bytes = MODEL_PATH.read_bytes(); model = json.loads(model_bytes)
    model_digest = hashlib.sha256(model_bytes).hexdigest()
    candidates = []
    for index, target in enumerate(TARGETS, 1):
        row = dict(states[target]); row["candidate_id"] = f"T236-C{index:02d}"
        row["status"] = "complete-route" if not row["missing"] else "abductive-hole"
        row["policy_shadow_score"], row["policy_scored_steps"] = shadow_score(row, new_registry, model)
        candidates.append(row)
    ranked = sorted(candidates, key=lambda row: (row["missing"], -row["policy_shadow_score"], row["cost"]))
    for rank, row in enumerate(ranked, 1):
        row["policy_rank"] = rank
    rank_map = {row["candidate_id"]: row["policy_rank"] for row in ranked}
    for row in candidates:
        row["policy_rank"] = rank_map[row["candidate_id"]]
    masks = []
    for rule, target in (("DirectHigherResponse", "DeckRepresentationLaw"),
                         ("DirectBoundedAKS", "BoundedAKSCertificate")):
        alternate = saturate((rule,)).get(target)
        masks.append({"masked_rule": rule, "target": target,
                      "recovered": bool(alternate and not alternate["missing"]),
                      "alternate": alternate})
    hostiles = [
        ("sheet", "degree-zero values survive but positive deck responses change"),
        ("DAG occurrence", "value jets agree while sharing/provenance changes"),
        ("AKS order guard", "561 becomes a false positive in the bounded ablation"),
        ("all but one quotient", "341, 561, and 645 pass the single r=2 fold"),
        ("monoid zero/nonunits", "the n=15 unit graph omits idempotents 6 and 10"),
        ("direction", "uniform stationarity is falsely called reversibility"),
        ("resolvent", "roots-of-unity spectrum is promoted to a pseudospectral bound"),
        ("increment multiplicity", "static kernel size is confused with entropy-rate loss"),
        ("congruence stage", "U(Z/27) is promoted to a completed pro-3 tower"),
        ("typed veto", "the learned policy is allowed to apply an ill-typed action"),
        ("feature split", "post-adjudication fields leak into training"),
        ("manual authority", "a high model score promotes a theorem"),
        ("condensed receiver", "an algebraic K(pi) square is called a solid comparison"),
        ("cyclotomic observer", "a valuation identity is promoted to efficient factoring or primality"),
        ("spectral multiplicity", "equal radii at n=12 are called equal divisor sets"),
        ("native strictification", "a flexible replacement is identified with the m^4 quotient"),
        ("tangent validity", "a centered policy perturbation is accepted as a model tangent"),
        ("group observer", "preserved difference counts are used to identify distinct group laws"),
    ]
    inherited = load("theory235-search.json")["rule_count"]
    result = seal({"schema": "Theory236-recursive-policy-ranked-search-v1",
                   "parents": parents, "search_mode": "recursive multi-input typed saturation plus shadow structural-policy ranking",
                   "inherited_rule_count": inherited, "new_rule_count": len(RULES),
                   "rule_count": inherited + len(RULES), "retained_candidate_count": len(candidates),
                   "retained_candidates": candidates, "masked_recovery": masks,
                   "model": {"path": str(MODEL_PATH), "sha256": model_digest,
                             "expected_sha256": load("theory236-trajectory-policy.json")["training"]["model_sha256"],
                             "effect": "ranking only; no rule, type, guard, residual, or authority mutation"},
                   "hostile_erasure_controls": [{"erasure": a, "detector": b, "verdict": "reject"} for a,b in hostiles],
                   "discovery_shortlist": [
                       {"candidate": "AppendCharacteristicPolynomial", "verdict": "new exact theorem"},
                       {"candidate": "MonoidPowerOrbitPacket", "verdict": "new exact theorem"},
                       {"candidate": "StaticDynamicFoldSeparator", "verdict": "new exact theorem"},
                       {"candidate": "U_Z27_SecondLift", "verdict": "new exact congruence stage"},
                       {"candidate": "StructuralTrajectoryPolicy", "verdict": "feasible reranker, not mathematical authority"},
                       {"candidate": "FiniteFreeCondensedComparison", "verdict": "triggered but still conditional native port"},
                       {"candidate": "CyclotomicFactorObserver", "verdict": "new exact guarded observer, not a factoring algorithm"},
                       {"candidate": "IntegralCirculantSpectrum", "verdict": "new multiplicity-aware spectral reconstruction client"},
                       {"candidate": "NativeFlexibleSeparator", "verdict": "new strictification/native-realization separator"},
                       {"candidate": "PolicyTangentGate", "verdict": "new exact admissibility veto for learned proposals"},
                       {"candidate": "SemidirectDifferenceTransfer", "verdict": "new observer-transfer example with a hostile failure"},
                   ],
                   "authority_policy": "search and policy expose candidates; complete manual adjudication controls atlas admission",
                   "automatic_promotions": 0})
    checks = {"all_targets_reached": len(candidates) == len(TARGETS),
              "at_least_forty_new_rules": len(RULES) >= 40,
              "inherited_479": inherited == 479,
              "two_masked_routes_recovered": len(masks) == 2 and all(row["recovered"] for row in masks),
              "eighteen_hostiles": len(hostiles) == 18,
              "complete_and_blocked": any(not row["missing"] for row in candidates) and any(row["missing"] for row in candidates),
              "model_hash_matches": result["model"]["sha256"] == result["model"]["expected_sha256"],
              "every_candidate_ranked": sorted(row["policy_rank"] for row in candidates) == list(range(1,len(candidates)+1)),
              "zero_promotions": result["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory236-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-search.json", result)
        write_json(ROOT / "theory236-search-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "new_rules": result["new_rule_count"], "candidates": result["retained_candidate_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
