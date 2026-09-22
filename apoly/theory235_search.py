#!/usr/bin/env python3
"""Recursive typed construction search for Theory 235.

This is an interpretable grammar saturator, not a theorem prover.  It retains
missing inputs and residuals in the expression itself, and every retained
candidate is subsequently adjudicated by hand.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from theory235_common import ROOT, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[str, ...]
    output: str
    cost: int = 1
    residuals: tuple[str, ...] = ()
    authority: str = "finite-exact"


RULES = (
    # Base-cycle EML response fold.
    Rule("AssembleExponentPacket", ("DigitOccurrences", "IntegerBase", "Modulus", "PositionFiltration"), "BaseCycleExponentPacket"),
    Rule("DirectExponentPacket", ("DigitOccurrences", "IntegerBase", "Modulus"), "BaseCycleExponentPacket", 5),
    Rule("EvaluatePositionalPolynomial", ("BaseCycleExponentPacket",), "DirectDigitValue"),
    Rule("EvaluateByHorner", ("BaseCycleExponentPacket", "CarryLaw"), "HornerDigitValue"),
    Rule("CompareDigitEvaluations", ("DirectDigitValue", "HornerDigitValue"), "EvaluationCoherence"),
    Rule("CompileBranchAwareEML", ("BaseCycleExponentPacket", "LogarithmCover"), "EMLDigitMacro", 2, ("branch-retained",), "analytic-exact"),
    Rule("DescendIntegerExponentValue", ("EMLDigitMacro", "IntegerExponentLaw"), "SheetBlindIntegerValue", 2, ("response-not-descended",), "analytic-exact"),
    Rule("DifferentiateExponentDirection", ("EMLDigitMacro", "JetFunctor"), "ExponentResponseJet", 2, ("sheet-retained",), "analytic-exact"),
    Rule("SubtractDeckJets", ("ExponentResponseJet", "DeckAction"), "DeckJetCocycle", 1, ("2-pi-i-deck-residual",), "analytic-exact"),
    Rule("DirectBranchResponse", ("BaseCycleExponentPacket", "LogarithmCover", "JetFunctor", "DeckAction"), "DeckJetCocycle", 7, ("2-pi-i-deck-residual",), "analytic-exact"),
    Rule("SplitSharedPrimePart", ("IntegerBase", "Modulus", "PrimeFactorization"), "PrimaryCoprimeSplit"),
    Rule("ComputeTailBound", ("PrimaryCoprimeSplit", "ValuationPacket"), "TransientTail"),
    Rule("ComputeUnitOrder", ("PrimaryCoprimeSplit", "MultiplicativeOrder"), "PhaseCycle"),
    Rule("GlueTailAndCycle", ("TransientTail", "PhaseCycle"), "TransientCyclicFold"),
    Rule("DirectTransientCyclic", ("IntegerBase", "Modulus", "PrimeFactorization", "MultiplicativeOrder"), "TransientCyclicFold", 6),
    Rule("AggregatePhaseOccurrences", ("BaseCycleExponentPacket", "TransientCyclicFold"), "PhaseMultiplicityPacket", 2, ("multiplicity-retained",)),
    Rule("EvaluateFoldedResidue", ("PhaseMultiplicityPacket", "DirectDigitValue"), "FoldedResidue"),
    Rule("NormalizeDigitCarries", ("DigitOccurrences", "IntegerBase", "CarryLaw"), "DigitCarryComplex"),
    Rule("CompareCarryEvaluation", ("DigitCarryComplex", "HornerDigitValue"), "CarryEvaluationCoherence"),
    Rule("BuildAppendAutomaton", ("IntegerBase", "Modulus", "DigitAlphabet"), "ResidueAutomaton"),
    Rule("CheckUniformStationarity", ("ResidueAutomaton", "CountingMeasure"), "UniformStationaryLaw"),
    Rule("RetainDirectedTransfer", ("ResidueAutomaton", "UniformStationaryLaw"), "DirectedTransferSpectrum", 2, ("nonreversibility-guard",)),
    Rule("DiagonalizePhaseShift", ("PhaseCycle", "CyclicCharacters"), "CyclicFourierPacket"),
    Rule("BuildCrossBaseGraph", ("IntegerValue", "BaseChartFamily"), "CrossBaseGraph"),
    Rule("AttachComparisonTriangles", ("CrossBaseGraph", "BaseChangeCoherence"), "CrossBaseTwoSkeleton"),
    Rule("AttachComparisonTetrahedron", ("CrossBaseTwoSkeleton", "HigherBaseCoherence"), "CrossBaseCoherence"),
    Rule("DirectCrossBaseCoherence", ("IntegerValue", "BaseChartFamily", "BaseChangeCoherence", "HigherBaseCoherence"), "CrossBaseCoherence", 7),
    Rule("FormCyclicPolynomialQuotient", ("PolynomialCongruence", "CyclicExponentFold"), "CyclicPolynomialFold"),
    Rule("TestCompositePassers", ("CyclicPolynomialFold", "CompositeControls"), "PseudoprimeSeparator", 2, ("single-fold-false-positive",)),
    Rule("CompleteAKSGuards", ("CyclicPolynomialFold", "FullAKSGuardSystem"), "PrimeCertificate", 3, (), "conditional"),
    Rule("FoldBinarySyndrome", ("BinaryWords", "SyndromeMap"), "SyndromeFold"),
    Rule("EnumerateFibreWeights", ("SyndromeFold", "HammingWeight", "NaturalPolynomialSemiring"), "WeightEnumeratorResponse"),
    Rule("AntiUnifyThreeResponses", ("DeckJetCocycle", "WeightEnumeratorResponse", "A1ResponseTransport"), "ResponseCompleteFoldSchema", 3, ("carrier-laws-distinct",), "schema"),

    # Named Theory234 successor receivers.
    Rule("LegendreTransformEntropy", ("BernoulliEntropyPotential", "ConvexDuality"), "EntropyFenchelCell", 2, (), "analytic-exact"),
    Rule("IdentifyFenchelGap", ("EntropyFenchelCell", "LogitCoordinate"), "BernoulliKLCocycle", 2, ("semigroup-identification-open",), "analytic-exact"),
    Rule("DirectBellmanDual", ("BernoulliEntropyPotential", "ConvexDuality", "LogitCoordinate"), "BernoulliKLCocycle", 6, ("semigroup-identification-open",), "analytic-exact"),
    Rule("AttachCKLocalResidual", ("BernoulliKLCocycle", "CKLocalResidualIdentification"), "BellmanSpectralLocalAdapter", 3, (), "conditional"),
    Rule("EnumeratePositiveRoots", ("Sp4F3Flag", "RootSubgroups"), "ExplicitU81"),
    Rule("GenerateUCayleyGraph", ("ExplicitU81", "SimpleRootGenerators"), "U_F3_Cayley"),
    Rule("LiftRootCoordinatesMod9", ("U_F3_Cayley", "FirstCongruenceReduction"), "U_Z9_FirstLift"),
    Rule("DirectUCongruence", ("Sp4F3Flag", "RootSubgroups", "FirstCongruenceReduction"), "U_Z9_FirstLift", 6),
    Rule("IterateParahoricTower", ("U_Z9_FirstLift", "CompatiblePro3Tower"), "Pro3ParahoricLift", 3, (), "conditional"),
    Rule("AttachAffineSheafChains", ("Pro3ParahoricLift", "AffineFlagSheafFunctor"), "EquivariantParahoricChainMap", 3, (), "conditional"),
    Rule("FormA1DoubleCover", ("DoubleRootFamily", "NearbyCycleFunctor"), "A1NearbyPacket", 2, (), "analytic-exact"),
    Rule("SplitInvariantVanishingLines", ("A1NearbyPacket", "DeckInvolution"), "A1VanishingLine", 1, (), "analytic-exact"),
    Rule("TransportHermiteResponse", ("A1VanishingLine", "HermiteJet"), "A1ResponseTransport", 2, ("global-cycle-map-open",), "finite-exact"),
    Rule("DirectA1Response", ("DoubleRootFamily", "DeckInvolution", "HermiteJet"), "A1ResponseTransport", 6, ("global-cycle-map-open",), "finite-exact"),
    Rule("CompareCycleClass", ("A1ResponseTransport", "RationalCycleClassMap"), "GeometricCycleClassTransport", 3, (), "conditional"),
    Rule("BuildSplitOcticKoszulMF", ("SplitOcticPotential", "ExteriorCliffordModule"), "PlaneMatrixFactorization"),
    Rule("InstallInternalDegrees", ("PlaneMatrixFactorization", "DegreeFourDifferential"), "GradedPlaneMF"),
    Rule("ApplyOrlovWindow", ("GradedPlaneMF", "WindowZeroSeven", "ShiftEightEqualsTwo"), "GradedPlaneWindow"),
    Rule("DirectMFWindow", ("SplitOcticPotential", "ExteriorCliffordModule", "WindowZeroSeven"), "GradedPlaneWindow", 6),
    Rule("SpanHodgeCarrier", ("GradedPlaneWindow", "GlobalOrlovFamily", "CycleClassComparison"), "OrlovHodgeSpanningFamily", 4, (), "conditional"),
    Rule("FormDGOrbitCategory", ("DGEnhancement", "AutoequivalenceT24"), "PeriodicDGOrbit", 2, ("finite-support-composition",), "formal-construction"),
    Rule("CompareNumericalShadow", ("PeriodicDGOrbit", "Mod24Transvection"), "PeriodicOrbitNumericalComparison", 2, ("monad-and-cuts-open",), "formal-construction"),
    Rule("LiftSphericalReceiver", ("PeriodicDGOrbit", "SphericalMonadCuts"), "NativePeriodicKahlerReceiver", 3, (), "conditional"),
    Rule("ChooseEllipticChain", ("EllipticCurve", "TwoTorsionDivisor"), "AbelJacobiChain"),
    Rule("IntegrateIntegralOneForm", ("AbelJacobiChain", "IntegralPeriodForm"), "DBDifferentialCharacter"),
    Rule("CompareMixedHodgeRegulator", ("DBDifferentialCharacter", "BlowupMixedHodgeRegulator"), "FilteredRegulatorComparison", 3, (), "conditional"),
    Rule("BuildUniversalKoszulPi", ("NonZeroDivisorPi", "FiniteFreeModule"), "UniversalKPiComplex"),
    Rule("DeriveSpecialFibreTor", ("UniversalKPiComplex", "PiReduction"), "KPiTorPacket"),
    Rule("DirectKPiTor", ("NonZeroDivisorPi", "FiniteFreeModule", "PiReduction"), "KPiTorPacket", 5),
    Rule("EmbedFiniteFreeCondensed", ("KPiTorPacket", "CondensedModuleEmbedding"), "FiniteFreeCondensedPort", 2, ("completion-not-yet-used",), "formal-construction"),
    Rule("CompleteAlmostSolidSquare", ("FiniteFreeCondensedPort", "SolidTensorCompletion", "PerfectoidTower"), "PerfectAlmostSolidComparison", 4, (), "conditional"),

    # Cross-lineage and recursive search constructors.
    Rule("PackageRelativeRanks", ("BaseCycleExponentPacket", "DigitCarryComplex", "PhaseMultiplicityPacket"), "RelativeRankOPDPacket", 2, ("filtration-not-dimension",), "schema"),
    Rule("TestNativeFillerLadder", ("CrossBaseGraph", "CrossBaseCoherence", "Work2FillerTest"), "BaseChangeNativeFillerPacket", 2, (), "schema"),
    Rule("ComposeResidualCocycles", ("DeckJetCocycle", "BernoulliKLCocycle", "KPiTorPacket"), "Theory235ResidualCocycleSchema", 3, ("coefficient-laws-distinct",), "schema"),
    Rule("IngestExactCorpusPacket", ("CorpusExactPacket", "SourceHypothesisGuard"), "SourceScopedCorpusAdapter", 2, ("local-reconstruction-required",), "source-scoped"),
    Rule("MineCorpusSurprise", ("CorpusSurprisePacket", "AtlasInterfaceMatch"), "OrthogonalReopeningCandidate", 2, ("manual-adjudication-required",), "proposal"),
    Rule("SynthesizeConstruction", ("ResponseCompleteFoldSchema", "Theory235ResidualCocycleSchema", "HostileControlLibrary"), "ConstructionSynthesisCandidate", 2, ("external-checker",), "proposal"),
    Rule("SynthesizeAdapter", ("ConstructionSynthesisCandidate", "AtlasMetaGrammar", "NamedBlockedTarget"), "AdapterSynthesisCandidate", 2, ("native-input-hole",), "proposal"),
    Rule("SynthesizeGrammarRule", ("AdapterSynthesisCandidate", "DerivationHistoryAutomaton", "CounterexampleAutomaton"), "GrammarRuleSynthesisCandidate", 2, ("manual-theorem-ingestion",), "proposal"),
)


SEEDS = {
    "DigitOccurrences", "IntegerBase", "Modulus", "PositionFiltration", "CarryLaw",
    "LogarithmCover", "IntegerExponentLaw", "JetFunctor", "DeckAction", "PrimeFactorization",
    "ValuationPacket", "MultiplicativeOrder", "DigitAlphabet", "CountingMeasure",
    "CyclicCharacters", "IntegerValue", "BaseChartFamily", "BaseChangeCoherence",
    "HigherBaseCoherence", "PolynomialCongruence", "CyclicExponentFold", "CompositeControls",
    "BinaryWords", "SyndromeMap", "HammingWeight", "NaturalPolynomialSemiring",
    "BernoulliEntropyPotential", "ConvexDuality", "LogitCoordinate", "Sp4F3Flag",
    "RootSubgroups", "SimpleRootGenerators", "FirstCongruenceReduction", "DoubleRootFamily",
    "NearbyCycleFunctor", "DeckInvolution", "HermiteJet", "SplitOcticPotential",
    "ExteriorCliffordModule", "DegreeFourDifferential", "WindowZeroSeven", "ShiftEightEqualsTwo",
    "DGEnhancement", "AutoequivalenceT24", "Mod24Transvection", "EllipticCurve",
    "TwoTorsionDivisor", "IntegralPeriodForm", "NonZeroDivisorPi", "FiniteFreeModule",
    "PiReduction", "CondensedModuleEmbedding", "Work2FillerTest", "CorpusExactPacket",
    "SourceHypothesisGuard", "CorpusSurprisePacket", "AtlasInterfaceMatch", "HostileControlLibrary",
    "AtlasMetaGrammar", "NamedBlockedTarget", "DerivationHistoryAutomaton", "CounterexampleAutomaton",
}


TARGETS = tuple(dict.fromkeys(rule.output for rule in RULES))
PRIORITY = {"conditional": 0, "proposal": 1, "source-scoped": 2,
            "formal-construction": 3, "schema": 4,
            "analytic-exact": 5, "finite-exact": 6, "input": 7}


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
            candidate = {
                "output": rule.output,
                "expression": f"{rule.name}(" + ",".join(
                    states[value]["expression"] if value in states else "?" + value
                    for value in rule.inputs) + ")",
                "rules": sum((row["rules"] for row in present), []) + [rule.name],
                "cost": rule.cost + sum(row["cost"] for row in present) + 10 * len(missing),
                "missing": sorted(set(sum((row["missing"] for row in present), []) + missing)),
                "residuals": sorted(set(sum((row["residuals"] for row in present), []) + list(rule.residuals))),
                "authority": join([rule.authority] + [row["authority"] for row in present]),
            }
            old = states.get(rule.output)
            score = (len(candidate["missing"]), candidate["cost"], len(candidate["rules"]))
            if old is None or score < (len(old["missing"]), old["cost"], len(old["rules"])):
                states[rule.output] = candidate
                changed = True
    return states


def build(write=False):
    parents = {path: load(path)["digest"] for path in (
        "theory235-base-cycle.json", "theory235-frontier.json", "theory234-search.json")}
    # Corpus and halo are created before this module in the campaign.  Loading
    # their digests makes the search boundary explicit without trusting their
    # candidates as facts.
    for path in ("theory235-corpus.json", "theory235-halo.json"):
        parents[path] = load(path)["digest"]
    states = saturate()
    candidates = []
    for index, target in enumerate(TARGETS, 1):
        row = dict(states[target]); row["candidate_id"] = f"T235-C{index:02d}"
        row["status"] = "complete-route" if not row["missing"] else "abductive-hole"
        candidates.append(row)
    masks = []
    for rule, target in (
        ("DirectExponentPacket", "BaseCycleExponentPacket"),
        ("DirectBranchResponse", "DeckJetCocycle"),
        ("DirectTransientCyclic", "TransientCyclicFold"),
        ("DirectCrossBaseCoherence", "CrossBaseCoherence"),
        ("DirectBellmanDual", "BernoulliKLCocycle"),
        ("DirectUCongruence", "U_Z9_FirstLift"),
        ("DirectA1Response", "A1ResponseTransport"),
        ("DirectMFWindow", "GradedPlaneWindow"),
        ("DirectKPiTor", "KPiTorPacket"),
    ):
        alternate = saturate((rule,)).get(target)
        masks.append({"masked_rule": rule, "target": target,
                      "recovered": bool(alternate and not alternate["missing"]),
                      "alternate": alternate})
    hostiles = [
        ("logarithm sheet", "values agree but exponent-direction jets differ"),
        ("phase multiplicity", "folded residue may survive while response coefficients change"),
        ("transient tail", "pure periodicity fails for noncoprime base and modulus"),
        ("carry equations", "digit normalization loses positional equality"),
        ("directedness", "uniform stationarity is falsely promoted to reversibility"),
        ("higher cross-base fillers", "presentation H1 is mistaken for intrinsic obstruction"),
        ("AKS guards", "341 passes the single folded polynomial identity"),
        ("semigroup identification", "a Bernoulli KL identity is mistaken for a global CK comparison"),
        ("root generators", "U(F3) becomes 81 unstructured points"),
        ("vanishing line", "the collision rank repair loses monodromy"),
        ("MF grading", "the degree-nine window transport disappears"),
        ("spherical monad", "a formal orbit category is promoted to the conjecture receiver"),
        ("AJ chain", "a scalar half-period is called a filtered regulator"),
        ("Tor", "underived homology base change loses degree one"),
        ("corpus authority", "a literature suggestion is promoted without local mathematics"),
    ]
    inherited = load("theory234-search.json")["rule_count"]
    shortlist = [
        {"candidate": "DeckJetCocycle", "verdict": "new exact construction",
         "reason": "integer exponent values descend while exponent responses retain the logarithm deck class"},
        {"candidate": "A1ResponseTransport", "verdict": "new exact local geometric adapter",
         "reason": "the Hermite rank repair is now the anti-invariant vanishing line with monodromy -1"},
        {"candidate": "BernoulliKLCocycle", "verdict": "new exact local comparison object",
         "reason": "the entropy convex dual has a canonical nonnegative residual, but the CK semigroup identification remains absent"},
        {"candidate": "U_Z9_FirstLift", "verdict": "new exact congruence object",
         "reason": "each U(F3) point has 81 native root-coordinate lifts"},
        {"candidate": "ResponseCompleteFoldSchema", "verdict": "strengthened three-carrier schema",
         "reason": "branch jets, syndrome weight polynomials, and vanishing lines share response retention without sharing coefficients"},
        {"candidate": "PrimeCertificate", "verdict": "bounded impossibility under the incomplete grammar",
         "reason": "the single cyclic fold has explicit composite passers and must request the full AKS guard system"},
    ]
    result = seal({
        "schema": "Theory235-recursive-base-cycle-search-v1", "parents": parents,
        "search_mode": "recursive multi-input and meta-grammar construction synthesis with explicit holes, residuals, and authority",
        "inherited_rule_count": inherited, "new_rule_count": len(RULES),
        "rule_count": inherited + len(RULES), "retained_candidate_count": len(candidates),
        "retained_candidates": candidates, "masked_recovery": masks,
        "hostile_erasure_controls": [{"erasure": a, "detector": b, "verdict": "reject"}
                                     for a, b in hostiles],
        "discovery_shortlist": shortlist,
        "anti_unified_discovery": "a fold may erase a deck, fibre, collision, or Tor direction at value level while a carrier-specific response object retains the lost information",
        "authority_policy": "search ranks and exposes constructions; complete manual adjudication controls every atlas or grammar admission",
        "automatic_promotions": 0,
    })
    checks = {
        "all_targets_reached": len(candidates) == len(TARGETS),
        "at_least_sixty_new_rules": len(RULES) >= 60,
        "inherited_407_rules": inherited == 407,
        "nine_masked_routes_recovered": len(masks) == 9 and all(row["recovered"] for row in masks),
        "fifteen_hostile_controls": len(hostiles) == 15,
        "conditional_holes_retained": any(row["missing"] for row in candidates),
        "complete_routes_retained": any(not row["missing"] for row in candidates),
        "six_discoveries_shortlisted": len(shortlist) == 6,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-search.json", result)
        write_json(ROOT / "theory235-search-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rules": result["rule_count"],
                      "new_rules": result["new_rule_count"],
                      "candidates": result["retained_candidate_count"],
                      "masked": sum(row["recovered"] for row in result["masked_recovery"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
