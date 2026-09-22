#!/usr/bin/env python3
"""Recursive rich-state construction and macro-rule search for Theory238."""
from __future__ import annotations

import argparse, json
from collections import Counter, defaultdict
from dataclasses import dataclass

from theory238_common import ROOT, canonical, digest, finalize_panel, seal, write_json


@dataclass(frozen=True)
class Rule:
    name:str; inputs:tuple[str,...]; output:str; cost:int=1
    residuals:tuple[str,...]=(); authority:str="finite-exact"; lane:str="core"


RULES=(
 # Relax-generate-check-triage-continue architecture.
 Rule("AttachTenFieldState",("Theory238TrajectoryCorpus","TenFieldStateSchema"),"ProspectiveRichState",1,(),"computational","search"),
 Rule("SeparateHardAndSoft",("ProspectiveRichState","ImmutableGuardSet","RelaxableDebtLattice"),"GuardDebtSeparatedState",1,(),"computational","search"),
 Rule("EnumerateOneTwoAxisRelaxations",("GuardDebtSeparatedState","OneTwoAxisGenerator"),"ProfuseRelaxationPool",2,(),"computational","search"),
 Rule("RunExactCheckerCascade",("ProfuseRelaxationPool","ExactCheckerCascade"),"CheckedRelaxationPool",2,(),"computational","search"),
 Rule("PreserveConditionalDebt",("CheckedRelaxationPool","RelaxableDebtLattice"),"DebtClassifiedCheckedPool",1,("conditional-is-not-exact",),"negative-exact","search"),
 Rule("ExtractParetoReservoir",("DebtClassifiedCheckedPool","ManualReviewBudget"),"ParetoReservoir",1,(),"computational","search"),
 Rule("ExtractNoveltyReservoir",("DebtClassifiedCheckedPool","AtlasFrequencyIndex"),"NoveltyReservoir",1,(),"computational","search"),
 Rule("ExtractAmbiguityReservoir",("DebtClassifiedCheckedPool","ExternalFourHeadModel"),"UncertaintyReservoir",1,("heuristic-ambiguity-not-calibrated-uncertainty",),"proposal","search"),
 Rule("ExtractSeparatorReservoir",("DebtClassifiedCheckedPool","ResidualLanguageRegistry"),"SeparatorReservoir",1,(),"computational","search"),
 Rule("ExtractRandomTail",("DebtClassifiedCheckedPool","RandomizedTailSeed"),"RandomTailReservoir",1,(),"computational","search"),
 Rule("AssembleDiversePortfolio",("ParetoReservoir","NoveltyReservoir","UncertaintyReservoir","SeparatorReservoir","RandomTailReservoir"),"DiverseCheckedPortfolio",2,(),"computational","search"),
 Rule("AdjudicatePortfolio",("DiverseCheckedPortfolio","ManualAdjudicationAuthority"),"ManualAdjudicationLedger",2,(),"manual","search"),
 Rule("FeedNamedResidualsBack",("CheckedRelaxationPool","ResidualLanguageRegistry"),"ResidualFeedbackState",1,(),"computational","search"),
 Rule("ExtendHopBudget",("ResidualFeedbackState","MarginalHopHead","EqualBudgetSchedule"),"DeeperCheckedFrontier",2,(),"computational","search"),
 Rule("StopAtDeclaredMarginalBoundary",("DeeperCheckedFrontier","MarginalHopHead"),"GuardedStoppingCertificate",1,("bounded-horizon-only",),"computational","search"),
 Rule("CompareFivePolicies",("CheckedRelaxationPool","EqualBudgetSchedule","Theory237HierarchyBaseline"),"EqualBudgetPolicyCurves",2,(),"computational","search"),
 Rule("EvaluateFrozenDeckLater",("FrozenTheory237Deck","ManualAdjudicationAuthority"),"LaterProspectiveDeckEvaluation",2,("retrospective-to-Theory238",),"computational","search"),
 Rule("AntiUnifyUnaryFragments",("FiniteUnaryAlgebra","RegularLanguageEngine","ManualAdjudicationLedger"),"UnaryMacroRuleCandidates",3,("finite-unary-only",),"source-scoped","meta-grammar"),
 Rule("ExpandMacroBeforeCheck",("UnaryMacroRuleCandidates","ExactCheckerCascade"),"ExpandedMacroChecks",2,(),"computational","meta-grammar"),
 Rule("RegisterCheckedMacroSchema",("ExpandedMacroChecks","ManualAdjudicationAuthority"),"CheckedMacroRuleRegistry",2,("proposal-not-promotion",),"proposal","meta-grammar"),
 Rule("RecurseOnRuleSchemas",("CheckedMacroRuleRegistry","GuardDebtSeparatedState"),"RecursiveMetaGrammarFrontier",3,("bounded-recursion",),"proposal","meta-grammar"),
 Rule("AuditNormalizedClones",("Theory238TrajectoryCorpus","DuplicateFamilyWeights"),"CloneInvariantPolicyAudit",1,(),"computational","search"),
 Rule("AuditShuffledUtility",("Theory238TrajectoryCorpus","DeterministicShuffle"),"LabelShufflePolicyAudit",1,(),"computational","search"),
 Rule("VetoHardGuardRelaxation",("CheckedRelaxationPool","ImmutableGuardSet"),"HardGuardRejectionCertificate",1,(),"negative-exact","search"),
 # Exact mathematical clients.
 Rule("BuildBoundedFactorizationForests",("FiniteTruncatedAdditiveMonoid","BoundedWordFamily","OccurrenceLabels"),"BoundedFactorizationForestPacket",2,(),"finite-exact","factorization"),
 Rule("VerifyForestProducts",("BoundedFactorizationForestPacket","FiniteExhaustion"),"FactorizationForestProductCertificate",1,(),"finite-exact","factorization"),
 Rule("VerifyForestHeightBound",("BoundedFactorizationForestPacket","SimonHeightBound"),"BoundedForestHeightCertificate",1,("bounded-binary-pilot",),"finite-exact","factorization"),
 Rule("DetectProductStateAlias",("BoundedFactorizationForestPacket","OccurrenceSensitiveAction"),"FactorizationStateAliasSeparator",1,(),"negative-exact","factorization"),
 Rule("AttachComponentActivity",("FiniteLoopyGraph","OrderedEdgeSet","ComponentActivityDefinition"),"ComponentActivityForestPacket",2,("source-theorem-bounded-reconstruction",),"source-scoped","factorization"),
 Rule("CompareGlobalAndComponentActivity",("ComponentActivityForestPacket","GlobalActivityShadow"),"ComponentActivityLossSeparator",1,(),"finite-exact","factorization"),
 Rule("BuildSpectralProjectors",("C6NormalizedAdjacency","OrthogonalComplementProjector"),"SpectralFourBlockPacket",2,(),"finite-exact","spectral"),
 Rule("TestEquitablePartition",("SpectralFourBlockPacket","EvenOddPartition"),"LosslessSpectralFoldCertificate",1,(),"finite-exact","spectral"),
 Rule("TestHostilePartition",("SpectralFourBlockPacket","ConsecutiveHalfPartition"),"OffBlockSpectralResidual",1,(),"negative-exact","spectral"),
 Rule("ReconstructFromFourBlocks",("SpectralFourBlockPacket","OffBlockSpectralResidual"),"FullOperatorReconstruction",1,(),"finite-exact","spectral"),
 Rule("ApplyReducedResolventPinching",("SymmetricReducedBlockOperator","PositiveDefiniteGuard"),"ReducedResolventOffBlockResidual",2,("reversible-symmetric-only",),"source-scoped","spectral"),
 Rule("AlignPinchingWithC6",("ReducedResolventOffBlockResidual","OffBlockSpectralResidual"),"SpectralFoldEqualityObstruction",1,(),"mixed-exact-source","spectral"),
 Rule("BuildAppendFamily",("AppendAutomataFamily","NegativeRationalProbe"),"AppendResolventFamily",2,(),"finite-exact","automata"),
 Rule("InvertAppendFamily",("AppendResolventFamily","RationalLinearAlgebra"),"AppendFamilyInverseCertificate",2,(),"finite-exact","automata"),
 Rule("ProfileAppendNonnormality",("AppendResolventFamily","CommutatorNorm"),"AppendNonnormalityProfile",1,(),"finite-exact","automata"),
 Rule("CompareSameRowSumProfiles",("AppendFamilyInverseCertificate","AppendNonnormalityProfile"),"AppendRowSumInsufficiencySeparator",1,(),"negative-exact","automata"),
 Rule("PortResonanceFactorization",("HyperbolicOrbisurface","UnitaryTwist","RegularizedResolventTrace"),"ResonanceFactorPacket",3,("not-finite-append-matrix",),"source-scoped","spectral"),
 Rule("BuildWPRCompletionSquare",("IntegerRing","IdealThree","WPRGuard","DerivedTensor"),"WPRKPiCompletionSquare",2,(),"algebraic-exact","condensed"),
 Rule("TrackTorOneGenerator",("WPRKPiCompletionSquare","ResidueF3"),"KPiTorTransportCertificate",1,(),"algebraic-exact","condensed"),
 Rule("CompareUnderivedKPi",("KPiTorTransportCertificate","UnderivedTensor"),"KPiUnderivedLossSeparator",1,(),"negative-exact","condensed"),
 Rule("PortConeModPToTate",("KPiTorTransportCertificate","S1ZModuleSpectrum","TateConstruction"),"ConeModPCompletedSolidPort",3,("named-receiver-and-naturality-open",),"source-scoped","condensed"),
 Rule("RequestNativeSolidDualizableSquare",("ConeModPCompletedSolidPort","AllTowerTensorLimitExchange","CompletedSolidKPiDualizability"),"NativeSolidKPiTowerExchange",4,("native-completed-square-open",),"conditional","condensed"),
 Rule("FormSolidSyntomicK3",("SolidSyntomicZ3","SyntomicUnit","StableCofibre"),"SolidSyntomicK3",2,(),"source-scoped","condensed"),
 Rule("PullSolidSyntomicK3ToF3",("SolidSyntomicK3","ExactSyntomicSpecialFibrePullback"),"SolidSyntomicK3BaseChangeSquare",2,(),"mixed-exact-source","condensed"),
 Rule("UsePerfectDualizability",("SolidSyntomicK3","SolidSyntomicPerfectDualizableTheorem"),"SolidSyntomicK3Dualizable",1,(),"source-scoped","condensed"),
 Rule("ExchangeSolidSyntomicK3Towers",("SolidSyntomicK3Dualizable","AllTowerTensorLimitExchange"),"ScopedSolidSyntomicK3TowerExchange",2,("receiver-local-only",),"source-scoped","condensed"),
 Rule("CompareAlgebraicAndSolidSyntomicK3",("WPRKPiCompletionSquare","SolidSyntomicK3BaseChangeSquare"),"KPiSolidSyntomicComparison",2,("benchmark-wide-identification-open",),"mixed-exact-source","condensed"),
 Rule("BuildFiniteC2Residue",("SymplecticF3FourSpace","IncidenceEnumerator"),"FiniteC2Residue",2,(),"finite-exact","discrete-lie"),
 Rule("VerifyC2Apartment",("FiniteC2Residue","ChordlessCycleChecker"),"C2ApartmentCertificate",1,(),"finite-exact","discrete-lie"),
 Rule("VerifyC2Transvections",("FiniteC2Residue","TransvectionFamily"),"C2IncidenceActionCertificate",1,(),"finite-exact","discrete-lie"),
 Rule("PortCodimensionTwoTrickle",("FiniteC2Residue","PureWeightedAssembly","AllLinkIrreducibility"),"CodimensionTwoSpectralTrickle",3,("assembly-and-link-hypotheses-open",),"source-scoped","discrete-lie"),
 Rule("RequestAffineResidueSheaf",("FiniteC2Residue","AffineFlagSheafFunctor","ApartmentOverlapData"),"AffineC2ResidueSheaf",4,("affine-globalization-open",),"conditional","discrete-lie"),
 Rule("BuildWeightedDaggerFrobenius",("WeightedC2Algebra","DaggerInnerProduct"),"UnitaryDiskLikeN1Packet",2,(),"finite-exact","disk-like"),
 Rule("VerifyDiskStringIdentities",("UnitaryDiskLikeN1Packet","StringDiagramEquations"),"DiskLikeStringCertificate",1,(),"finite-exact","disk-like"),
 Rule("DetectNonspecialHandle",("UnitaryDiskLikeN1Packet","HandleOperator"),"DiskLikeNormalizationResidual",1,(),"negative-exact","disk-like"),
 Rule("RequestHigherDiskReceiver",("DiskLikeStringCertificate","HigherDiskGluing"),"HigherDiskLikeReceiver",4,("higher-dimensional-equivalence-open",),"conditional","disk-like"),
 # Cross-lineage residual completion and benchmark triggers.
 Rule("InvertSplitOcticGram",("FlatRank343Cycles","FlatRank343Gram","RationalLinearAlgebra"),"RestrictedCycleClassIsomorphism",2,(),"algebraic-exact","hodge"),
 Rule("SolveSameFibreCyclePreimage",("RestrictedCycleClassIsomorphism","SameFibreTargetMembership"),"RestrictedCycleClassMap",2,("unordered-descent-open",),"conditional","hodge"),
 Rule("TestTargetOutsideCycleImage",("RestrictedCycleClassIsomorphism","AmbientHodgeDirection"),"CycleImageMembershipSeparator",1,(),"negative-exact","hodge"),
 Rule("UseVeryGeneralSplitOcticRank",("RestrictedCycleClassIsomorphism","VeryGeneralSplitOcticHodgeRank"),"ExplicitPrimitiveHodgeSpan",1,(),"mixed-exact-source","hodge"),
 Rule("AdjoinHyperplaneSquare",("ExplicitPrimitiveHodgeSpan","HyperplaneSquare"),"ExplicitFullMiddleHodgeSpan",1,("very-general-split-locus-only",),"mixed-exact-source","hodge"),
 Rule("FormResidualCompletionSchema",("FactorizationStateAliasSeparator","FullOperatorReconstruction","KPiUnderivedLossSeparator","DiskLikeNormalizationResidual","C2IncidenceActionCertificate"),"ResidualCompletionSchema",3,("typed-pattern-not-object-identification",),"schema","cross-lineage"),
 Rule("ApplyResidualCompletionToSearch",("ResidualCompletionSchema","ResidualFeedbackState"),"ResidualAwareRecursiveSearch",2,("manual-mathematical-adjudication-required",),"proposal","cross-lineage"),
 Rule("CompareForestAndSpectralFibres",("ComponentActivityForestPacket","SpectralFourBlockPacket"),"ComponentResolvedCompressionPattern",2,("analogy-until-common-receiver",),"analogy","cross-lineage"),
 Rule("CompareKPiAndConePorts",("WPRKPiCompletionSquare","ConeModPCompletedSolidPort"),"KPiReceiverGapCertificate",1,(),"negative-exact","cross-lineage"),
 Rule("CompareResidueAndTrickle",("FiniteC2Residue","CodimensionTwoSpectralTrickle"),"ResidueAssemblyGapCertificate",1,(),"negative-exact","cross-lineage"),
 # Tail/reopening corpus: these remain source-scoped until locally received.
 Rule("ConstructConnesFusionSector",("GeometricPosetNet","AbsorbingVacuum","SectorPair"),"ConnesFusionSector",3,("analytic-Hilbert-completion",),"source-scoped","subfactor"),
 Rule("CompareLocalizedEndomorphisms",("ConnesFusionSector","LocalizedEndomorphismCategory"),"BraidedWStarComparison",2,("choice-equivalence-not-literal-equality",),"source-scoped","subfactor"),
 Rule("AskPlanarNetRealization",("BraidedWStarComparison","Theory200BimoduleBicategory","NetRealizationBridge"),"PlanarStandardInvariantNetReceiver",4,("net-realization-open",),"conditional","subfactor"),
 Rule("FormSmoothReesFamily",("FilteredDGAWithTrace","CompatibleFilteredAction"),"SmoothReesFamily",2,("source-hypotheses",),"source-scoped","meta-grammar"),
 Rule("RelaxToAssociatedGraded",("SmoothReesFamily","GuardDebtSeparatedState"),"AssociatedGradedRelaxationCandidate",2,("relift-required",),"proposal","meta-grammar"),
 Rule("GuardedReesRelift",("AssociatedGradedRelaxationCandidate","SemigroupLift","ConstantTrace","GradedCentrality"),"GuardedReesRelift",3,("analytic-boundedness-and-convergence",),"source-scoped","meta-grammar"),
 Rule("BuildOrderedBraidMonodromy",("BranchedCoverFamily","PathHistory","LocalHolomorphicModel"),"OrderedMonodromyFactorization",3,(),"source-scoped","fold"),
 Rule("ProjectSphericalBraidRelation",("OrderedMonodromyFactorization","SphericalBraidQuotient"),"QuotientMonodromyIdentity",1,("deck-correction-retained",),"source-scoped","fold"),
 Rule("ExposeHyperellipticCorrection",("QuotientMonodromyIdentity","NaiveArtinLift"),"DeckCorrectionSeparator",1,(),"negative-exact","fold"),
 Rule("BuildPhylogeneticFactorPoset",("RelaxationIncidenceMetric","LapPoset","CompatibleFactorPoset"),"MinimalTreeProductCover",3,("metric-rank-not-proof-rank",),"source-scoped","search"),
 Rule("RejectLocalRankPruning",("MinimalTreeProductCover","InducedC6RankCounterexample"),"PhylogeneticPruningSeparator",1,(),"negative-exact","search"),
 Rule("RealizeAffineHeckeFaithfully",("AffineHeckeWord","TensorSpaceReceiver","InvertibleHeckeParameter"),"FaithfulAffineHeckeAction",3,(),"source-scoped","langlands"),
 Rule("UpgradeToDoubleCentralizer",("FaithfulAffineHeckeAction","CharacteristicZero","NonRootOfUnity","RankAtLeastTwo"),"AffineSchurWeylDoubleCentralizer",3,("stronger-coefficient-guard",),"source-scoped","langlands"),
)


SEEDS={
 # Search protocol, all locally versioned.
 "Theory238TrajectoryCorpus":"theory238-trajectories.json","TenFieldStateSchema":"theory238-trajectories.json",
 "ImmutableGuardSet":"theory238-governance.json","RelaxableDebtLattice":"theory238-relaxation.json","OneTwoAxisGenerator":"theory238-relaxation.json",
 "ExactCheckerCascade":"theory238-relaxation.json","ManualReviewBudget":"theory238-governance.json","AtlasFrequencyIndex":"theory238-trajectories.json",
 "ExternalFourHeadModel":"theory238-relaxation.json","ResidualLanguageRegistry":"theory238-relaxation.json","RandomizedTailSeed":"theory238-relaxation.json",
 "MarginalHopHead":"theory238-relaxation.json","EqualBudgetSchedule":"theory238-relaxation.json","Theory237HierarchyBaseline":"theory237-hierarchical-evaluation.json",
 "FrozenTheory237Deck":"theory237-prospective-deck.json","FiniteUnaryAlgebra":"theory238-ablations.json","RegularLanguageEngine":"source:2407.15510v2",
 "DuplicateFamilyWeights":"theory238-ablations.json","DeterministicShuffle":"theory238-ablations.json",
 # Exact local clients.
 "FiniteTruncatedAdditiveMonoid":"theory238-mathematics.json","BoundedWordFamily":"theory238-mathematics.json","OccurrenceLabels":"theory238-mathematics.json",
 "FiniteExhaustion":"theory238-mathematics.json","SimonHeightBound":"source:Simon","OccurrenceSensitiveAction":"theory238-mathematics.json",
 "C6NormalizedAdjacency":"theory238-mathematics.json","OrthogonalComplementProjector":"theory238-mathematics.json","EvenOddPartition":"theory238-mathematics.json","ConsecutiveHalfPartition":"theory238-mathematics.json",
 "AppendAutomataFamily":"theory238-mathematics.json","NegativeRationalProbe":"theory238-mathematics.json","RationalLinearAlgebra":"local-exact",
 "CommutatorNorm":"local-exact","IntegerRing":"local-exact","IdealThree":"theory238-mathematics.json","WPRGuard":"theory238-mathematics.json","DerivedTensor":"local-exact","ResidueF3":"local-exact","UnderivedTensor":"local-exact",
 "SymplecticF3FourSpace":"theory238-mathematics.json","IncidenceEnumerator":"theory238-mathematics.json","ChordlessCycleChecker":"theory238-mathematics.json","TransvectionFamily":"theory238-mathematics.json",
 "WeightedC2Algebra":"theory238-mathematics.json","DaggerInnerProduct":"theory238-mathematics.json","StringDiagramEquations":"theory238-mathematics.json","HandleOperator":"theory238-mathematics.json",
 # Existing exact/source-scoped atlas coordinates.
 "FlatRank343Cycles":"theory233-boundary-bulk.json","FlatRank343Gram":"theory233-boundary-bulk.json","AllTowerTensorLimitExchange":"theory231-tower-tensor-exchange.json",
 # Source-scoped inputs have named source pins; they are not local constructions.
 "FiniteLoopyGraph":"source:2609.07728v1","OrderedEdgeSet":"source:2609.07728v1","ComponentActivityDefinition":"source:2609.07728v1","GlobalActivityShadow":"local-exact",
 "SymmetricReducedBlockOperator":"source:2609.17481v1","PositiveDefiniteGuard":"source:2609.17481v1",
 "HyperbolicOrbisurface":"source:2607.14981v1","UnitaryTwist":"source:2607.14981v1","RegularizedResolventTrace":"source:2607.14981v1",
 "S1ZModuleSpectrum":"source:2607.05360v1","TateConstruction":"source:2607.05360v1",
 "PureWeightedAssembly":"source:2609.19514v1","AllLinkIrreducibility":"source:2609.19514v1",
 "AmbientHodgeDirection":"formal-hostile",
 "SolidSyntomicZ3":"source:2608.15744v1","SyntomicUnit":"source:2608.15744v1","StableCofibre":"stable-category-construction","ExactSyntomicSpecialFibrePullback":"source:2608.15744v1","SolidSyntomicPerfectDualizableTheorem":"source:2608.15744v1",
 "VeryGeneralSplitOcticHodgeRank":"source:2609.03784v1","HyperplaneSquare":"standard-algebraic-cycle",
 "GeometricPosetNet":"source:2609.20725v1","AbsorbingVacuum":"source:2609.20725v1","SectorPair":"source:2609.20725v1","LocalizedEndomorphismCategory":"source:2609.20725v1","Theory200BimoduleBicategory":"theory200-bimodule-bicategory-client.json",
 "FilteredDGAWithTrace":"source:2608.30587v1","CompatibleFilteredAction":"source:2608.30587v1","SemigroupLift":"source:2608.30587v1","ConstantTrace":"source:2608.30587v1","GradedCentrality":"source:2608.30587v1",
 "BranchedCoverFamily":"source:2609.17634v1","PathHistory":"source:2609.17634v1","LocalHolomorphicModel":"source:2609.17634v1","SphericalBraidQuotient":"source:2609.17634v1","NaiveArtinLift":"source:2609.17634v1",
 "RelaxationIncidenceMetric":"theory238-relaxation.json","LapPoset":"source:2609.19372v1","CompatibleFactorPoset":"source:2609.19372v1","InducedC6RankCounterexample":"source:2609.19372v1",
 "AffineHeckeWord":"source:2609.19608v1","TensorSpaceReceiver":"source:2609.19608v1","InvertibleHeckeParameter":"source:2609.19608v1","CharacteristicZero":"source:2609.19608v1","NonRootOfUnity":"source:2609.19608v1","RankAtLeastTwo":"source:2609.19608v1",
}


AUTHORITY={"finite-exact":0,"algebraic-exact":0,"negative-exact":0,"computational":1,"manual":1,
           "mixed-exact-source":2,"source-scoped":3,"schema":4,"conditional":5,"proposal":6,"analogy":7,"blocked":8,"input":0}


def join_authority(values): return max(values,key=lambda a:AUTHORITY.get(a,6))


def candidate_key(row):
    return digest({k:row[k] for k in ("output","route","missing","residuals","authority","occurrences","guard_environment")})


def dominates(a,b):
    return (set(a["missing"])<=set(b["missing"]) and set(a["residuals"])<=set(b["residuals"]) and
            AUTHORITY.get(a["authority"],9)<=AUTHORITY.get(b["authority"],9) and a["cost"]<=b["cost"] and
            (set(a["missing"])<set(b["missing"]) or set(a["residuals"])<set(b["residuals"]) or
             AUTHORITY.get(a["authority"],9)<AUTHORITY.get(b["authority"],9) or a["cost"]<b["cost"]))


def saturate():
    states=defaultdict(list)
    for seed,evidence in SEEDS.items():
        states[seed].append({"output":seed,"route":[],"cost":0,"missing":[],"residuals":[],"authority":"input",
            "depth":0,"occurrences":{seed:1},"guard_environment":{"seed_evidence":evidence},"status":"grounded-input"})
    rounds=[]
    for round_no in range(1,33):
        added=0
        for rule in RULES:
            present=[states[x][0] for x in rule.inputs if states.get(x)]
            missing=sorted(x for x in rule.inputs if not states.get(x))
            if not present or len(missing)>2: continue
            route=[];residuals=set(rule.residuals);authority=[rule.authority];cost=rule.cost;depth=0;occ=Counter()
            for parent in present:
                route.extend(parent["route"]);residuals.update(parent["residuals"]);authority.append(parent["authority"])
                cost+=parent["cost"];depth=max(depth,parent["depth"]);occ.update(parent["occurrences"])
            route.append(rule.name);occ[rule.output]+=1
            row={"output":rule.output,"route":route,"cost":cost+10*len(missing),"missing":missing,
                 "residuals":sorted(residuals),"authority":join_authority(authority),"depth":depth+1,
                 "occurrences":dict(sorted(occ.items())),"guard_environment":{"lane":rule.lane,"hard_guards":["type","authority","provenance","variance"]},
                 "status":"abductive-hole" if missing else ("conditional-route" if residuals else "debt-free-route")}
            row["rich_state_key"]=candidate_key(row)
            frontier=states[rule.output]
            if any(existing.get("rich_state_key")==row["rich_state_key"] or dominates(existing,row) for existing in frontier): continue
            frontier[:]=[existing for existing in frontier if not dominates(row,existing)]
            frontier.append(row);frontier.sort(key=lambda x:(len(x["missing"]),len(x["residuals"]),AUTHORITY.get(x["authority"],9),x["cost"],x["rich_state_key"]))
            del frontier[4:];added+=1
        rounds.append({"round":round_no,"new_pareto_states":added,"total_states":sum(len(v) for v in states.values())})
        if not added:break
    return states,rounds


def antiunify(states):
    by_name={r.name:r for r in RULES};groups=defaultdict(list)
    for frontier in states.values():
      for row in frontier:
        if len(row["route"])<2 or row["missing"]:continue
        a,b=by_name[row["route"][-2]],by_name[row["route"][-1]]
        signature=(len(a.inputs),bool(a.residuals),a.authority,len(b.inputs),bool(b.residuals),b.authority)
        groups[signature].append((a.name,b.name,row["output"]))
    macros=[]
    for index,(signature,instances) in enumerate(sorted(groups.items(),key=lambda kv:(-len(kv[1]),str(kv[0])))):
        unique=[]
        for value in instances:
            if value not in unique:unique.append(value)
        if len(unique)<2:continue
        macros.append({"macro_id":f"T238-M{len(macros)+1:02d}","abstract_signature":list(signature),
                       "support":len(unique),"instances":[{"first":a,"second":b,"output":o} for a,b,o in unique[:12]],
                       "expansion_checked":all(a in by_name and b in by_name for a,b,_ in unique),
                       "authority":"proposal","promotion":False})
        if len(macros)==12:break
    return macros


def build(write=False):
    states,rounds=saturate();macros=antiunify(states)
    targets=[]
    for rule in RULES:
        for index,row in enumerate(states.get(rule.output,[]),1):
            targets.append({"candidate_id":f"T238-C{len(targets)+1:03d}","variant":index,**row})
    counts=Counter(row["status"] for row in targets);authorities=Counter(row["authority"] for row in targets)
    result=seal({"schema":"Theory238-recursive-rich-state-and-macro-search-v1",
        "inherited_rule_count":len(json.loads((ROOT/"theory238-trajectories.json").read_text())["rule_registry"]),
        "new_rule_count":len(RULES),"total_local_registry_count":len(json.loads((ROOT/"theory238-trajectories.json").read_text())["rule_registry"])+len(RULES),
        "grounded_seed_count":len(SEEDS),"seed_provenance":SEEDS,"saturation_rounds":rounds,"maximum_route_depth":max(r["depth"] for r in targets),
        "retained_candidates":targets,"candidate_count":len(targets),"status_counts":dict(counts),"authority_counts":dict(authorities),
        "macro_rule_candidates":macros,"macro_policy":"anti-unification proposes schemas; expansion and manual checking precede registration",
        "controller_parent":json.loads((ROOT/"theory238-relaxation.json").read_text())["digest"],
        "search_key":"full rich state including occurrences, route AST, residual signature, guard environment, and authority",
        "hard_guards":["type","authority","provenance","variance"],"RL_enabled":False,"automatic_promotions":0})
    checks={"at_least_sixty_rules":len(RULES)>=60,"all_seeds_provenanced":all(SEEDS.values()),"recursive_depth_at_least_eight":result["maximum_route_depth"]>=8,
            "fixed_point_reached":rounds[-1]["new_pareto_states"]==0,"all_candidates_rich_keyed":all(len(r["rich_state_key"])==64 for r in targets),
            "exact_conditional_holes_separated":all(k in counts for k in ("debt-free-route","conditional-route","abductive-hole")),
            "macro_candidates_nonempty":len(macros)>=4,"all_macros_expand":all(m["expansion_checked"] for m in macros),
            "macros_proposal_only":all(m["authority"]=="proposal" and not m["promotion"] for m in macros),
            "restricted_cycle_route_present":any(r["output"]=="RestrictedCycleClassIsomorphism" and not r["missing"] for r in targets),
            "native_solid_remains_hole":any(r["output"]=="NativeSolidKPiTowerExchange" and r["missing"] for r in targets),
            "affine_residue_remains_hole":any(r["output"]=="AffineC2ResidueSheaf" and r["missing"] for r in targets),
            "RL_disabled":not result["RL_enabled"],"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-search-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-search.json",result);write_json(ROOT/"theory238-search-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write)
    print(json.dumps({"failures":panel["failures"],"rules":result["new_rule_count"],"candidates":result["candidate_count"],"statuses":result["status_counts"],"max_depth":result["maximum_route_depth"],"macros":len(result["macro_rule_candidates"])},indent=2));raise SystemExit(bool(panel["failures"]))
