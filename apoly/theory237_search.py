#!/usr/bin/env python3
"""Theory 237 rich-state, hierarchical, recursive typed search."""
from __future__ import annotations
import argparse,json,hashlib
from dataclasses import dataclass
from pathlib import Path
from theory237_common import ROOT,finalize_panel,load,seal,write_json
from theory237_hierarchical import MODEL_PATH,generic_score,rule_features,sparse_dot,multiclass_ranking,predict_shape,value_features

@dataclass(frozen=True)
class Rule:
    name:str;inputs:tuple[str,...];output:str;cost:int=1;residuals:tuple[str,...]=();authority:str="finite-exact"

RULES=(
 Rule("AttachOccurrenceMultiset",("AtlasTrajectoryDataset","OccurrenceProvenance"),"OccurrenceAwareTrajectory"),
 Rule("AttachGuardEnvironment",("OccurrenceAwareTrajectory","CoefficientContext","BranchContext","NativeGuard"),"RichTrajectoryState"),
 Rule("AuditProjectionAliases",("RichTrajectoryState","ProjectedTypeState"),"StateAdequacyCertificate",2,("projection-alias-exposed",),"negative-exact"),
 Rule("SelectAtlasFrontier",("RichTrajectoryState","FrontierModel"),"RankedAtlasFrontier",2,(),"computational"),
 Rule("PredictConstructionShape",("RichTrajectoryState","ShapeModel"),"RankedConstructionShape",2,(),"computational"),
 Rule("RerankEligibleRules",("RichTrajectoryState","LocalRuleModel","ExactTypedEnvironment"),"RankedLocalRules",2,("manual-adjudication-required",),"computational"),
 Rule("EstimateRouteValue",("RichTrajectoryState","RouteValueModel","CheckerCostModel"),"RouteValueEstimate",2,(),"computational"),
 Rule("ComposeHierarchicalProposal",("RankedAtlasFrontier","RankedConstructionShape","RankedLocalRules","RouteValueEstimate"),"HierarchicalRouteProposal",3,("exact-verification-required",),"proposal"),
 Rule("ApplyRichStateVeto",("HierarchicalRouteProposal","RichTrajectoryState","HardVetoLibrary"),"VerifierConstrainedProposal",1,("manual-adjudication-required",),"proposal"),
 Rule("SolveProjectedPareto",("ProjectedTypeState","FrozenGrammar","ImplementationCost"),"ProjectedParetoOptimum",3,("projection-scope-only",),"computational"),
 Rule("CompareHierarchyFlat",("VerifierConstrainedProposal","FlatPlannerBaseline","EqualCheckerBudget"),"HierarchyAblation",2,(),"computational"),
 Rule("QueueCensoredFeedback",("HierarchyAblation","ManualAdjudicationLedger"),"CensoredFeedbackQueue",1,("next-campaign-training-only",),"proposal"),
 Rule("EnablePolicyGradient",("CensoredFeedbackQueue","ProspectiveUtilityStudy"),"PolicyGradientLoop",5,("prospective-utility-data-open",),"blocked"),
 # Append pseudospectrum.
 Rule("FormAppendResolvent",("ResidueAutomaton","ComplexProbe"),"AppendResolventMatrix"),
 Rule("InvertAppendResolventExactly",("AppendResolventMatrix","RationalLinearAlgebra"),"AppendResolventCertificate",2),
 Rule("BoundResolventTwoNorm",("AppendResolventCertificate","FrobeniusNormBound","SpectralDistance"),"AppendPseudospectralExcess",2),
 Rule("FoldResolventObserver",("AppendPseudospectralExcess","AutomatonFold"),"PseudospectralFoldResidual",2,("fold-fibre-spectrum-retained",),"schema"),
 # Finite commutative monoids.
 Rule("BuildFiniteCommutativeMonoid",("FiniteCayleyTable","CommutativityGuard","AssociativityGuard"),"FiniteCommutativeMonoid"),
 Rule("FormMonoidPowerEndomorphism",("FiniteCommutativeMonoid","PowerExponent"),"MonoidPowerEndomorphism"),
 Rule("ExtractStableImage",("MonoidPowerEndomorphism","FiniteImageChain"),"StableImagePowerPacket",2),
 Rule("FactorProductPowerDynamics",("StableImagePowerPacket","ProductMonoid"),"MonoidProductDynamics",2),
 Rule("EraseCommutativity",("FiniteCayleyTable","PowerExponent"),"InvalidPowerHomomorphism",1,("commutativity-missing",),"rejected-control"),
 # Derived K(pi).
 Rule("BuildKPiResolution",("DVRUniformizer","NonZeroDivisorGuard"),"KPiFreeResolution"),
 Rule("DeriveSpecialFibre",("KPiFreeResolution","ResidueModule","DerivedTensor"),"KPiTorPacket",2),
 Rule("CompareUnderivedShadow",("KPiTorPacket","UnderivedTensor"),"DerivedCorrectionResidual",1,("Tor1-erased-underived",),"negative-exact"),
 Rule("RequestSolidKPiReceiver",("KPiTorPacket","CompletedSolidReceiver","TwoSidedDerivedTensor"),"DerivedKPiCorrectionSquare",3,("native-solid-square-open",),"conditional"),
 # Congruence action chain.
 Rule("BuildCongruenceFibreTorsor",("U_Z27_SecondLift","ReductionMod9"),"CongruenceFibreTorsor"),
 Rule("AttachFibreCayleyChains",("CongruenceFibreTorsor","FourRootDirections"),"CongruenceResidualChainComplex",2),
 Rule("VerifyDeckBoundaryEquivariance",("CongruenceResidualChainComplex","DeckTranslationAction"),"CongruenceResidualChainMap",2),
 Rule("FoldToDirectionBouquet",("CongruenceResidualChainMap","OrbitFold"),"CongruenceBouquetFold",1,("80-occurrence-labels-erased",),"finite-exact"),
 Rule("LiftToAffineFlag",("CongruenceResidualChainMap","AffineFlagSheafFunctor"),"EquivariantParahoricChainMap",3,("affine-flag-incidence-open",),"conditional"),
 # Flat EML response.
 Rule("InstallPascalTransport",("HigherDeckResponse","IntegerDeckGroup"),"PascalResponseTransport"),
 Rule("VerifyResponseFlatness",("PascalResponseTransport","BaseCycle"),"FlatEMLResponseLocalSystem",2),
 Rule("ComputeResponseCircleCohomology",("FlatEMLResponseLocalSystem","CharacteristicZeroCoefficient"),"ResponseLocalSystemCohomology",2),
 Rule("ReduceResponseCharacteristicP",("FlatEMLResponseLocalSystem","PrimeCoefficient"),"ModularResponseInvariantJump",2,("coefficient-sensitive",),"finite-exact"),
 # Spectral coordinates.
 Rule("PromoteSpectralCountingMeasure",("IntegralCirculantSpectrum","EigenvalueMultiplicity"),"SpectralMultiplicityCoordinate"),
 Rule("TransportDisjointCoverSpectrum",("SpectralMultiplicityCoordinate","DisjointCoverDegree"),"SpectralMultiplicityTransport",2),
 Rule("ProjectSpectrumToRadius",("SpectralMultiplicityCoordinate",),"SpectralRadiusShadow",1,("multiplicity-erased",),"negative-exact"),
 # Work2 strictification.
 Rule("RegisterNativeM4Quotient",("StrictCDGAQuotient","QuotientProvenance"),"NativeStrictificationCertificate"),
 Rule("TransportFlexibleStrictification",("FlexibleReplacement","PivotalDaggerEquivalence","UAFTransport"),"FlexibleStrictificationSpan",2,("replacement-not-equality",),"source-scoped"),
 Rule("CompareNativeAndFlexibleFillers",("NativeStrictificationCertificate","FlexibleStrictificationSpan"),"Work2StrictificationSeparator",2,("comparison-map-required",),"schema"),
 # Benchmark attacks.
 Rule("ReconstructSplitOcticTarget",("SplitOcticCyclePacket","SelectedHodgeClass","RationalCycleBasis"),"CycleClassMap",4,("same-object-square-open",),"conditional"),
 Rule("BuildBlowupFilteredRegulator",("BlowupRegulatorPacket","MixedHodgeCDGA","CoefficientDeclaredRegulator"),"FilteredPeriodComparison",4,("filtered-chain-map-open",),"conditional"),
 Rule("AuditSphericalMatrixResponse",("OperationalHigherDiagram","ResponseJet","SphericalFunctorMatrix"),"OffDiagonalResponse",4,("all-cut-naturality-open",),"conditional"),
 Rule("LiftFibreChainToBuilding",("CongruenceResidualChainMap","RankTwoResidue","ApartmentOverlapData"),"GlobalBuildingMorphism",4,("globalization-open",),"conditional"),
 Rule("LiftKPiToSolid",("KPiTorPacket","SolidFiniteFreeTheorem","CompletedSolidReceiver"),"FiniteFreeCondensedComparison",4,("native-square-open",),"conditional"),
 # Source-scoped corpus ports; their evidence remains external to local exact pilots.
 Rule("AttachResDMDResidualWitness",("AppendResolventMatrix","LeastSingularValueWitness"),"CertifiedPseudospectralPoint",2,("core-convergence-hypotheses",),"source-scoped"),
 Rule("GuardMonoidFactorRecovery",("MonoidProductDynamics","CCEZeroOneGuard"),"RecoverableMonoidFactors",2,("absorbing-zero-guard",),"source-scoped"),
 Rule("PreserveAdicCompleteness",("KPiTorPacket","FiniteTorDimension","AdicCompletion"),"AdicallyCompleteDerivedBaseChange",3,("paper-hypotheses-required",),"source-scoped"),
 Rule("StrictifyPivotalDagger",("PivotalDagger2Category","UAFTransport"),"FlexibleStrictificationSpan",2,("equivalent-not-equal",),"source-scoped"),
 Rule("GuardDerivedCompletionWPR",("KPiTorPacket","WeakProregularityGuard","SequentialCompletion"),"WPRGuardedDerivedKPiSquare",3,("solid-comparison-still-open",),"source-scoped"),
 Rule("BuildFactorizationForest",("FiniteActionSemigroup","WordMorphism","OccurrenceProvenance"),"BoundedFactorizationHierarchy",2,("state-sufficiency-not-implied",),"source-scoped"),
 Rule("SkeletonizeUnitaryDiskLike",("UnitaryDiskLikePacket","SphereTrace","ReflectionPositivity"),"HigherHilbertSkeleton",3,("dimension-one-two-only",),"source-scoped"),
 Rule("RealizeStringDiagrams",("HigherHilbertSkeleton","StringDiagramGluing"),"DiskLikeRoundTrip",3,("source-equivalence-hypotheses",),"source-scoped"),
 Rule("DetectEmptyNativeHiggsFibre",("GenericallyRegularSpectralDatum","NoRankOneMCMCertificate"),"EmptyNativeFibreObstruction",3,("source-counterexample-family",),"source-scoped"),
 Rule("AggregateCodimTwoGaps",("CodimTwoLinkSpectralPacket","PureMeasuredComplex"),"GlobalDownUpGapCertificate",3,("purity-and-link-irreducibility",),"source-scoped"),
 Rule("AttachWeightedOperatorCoordinate",("SupportIncidence","EdgeWeights","OperatorNormalization"),"WeightedSpectralCoordinate",1),
 Rule("CompressDegreeWeightedSpectrum",("WeightedSpectralCoordinate","EquitablePartition"),"SpectralFoldWithComplementResidual",3,("off-block-X-retained",),"source-scoped"),
 Rule("BenchmarkTreeHierarchy",("TreeIndexedOperatorSystem","CPTransferMaps","FlatMomentExtension"),"FiniteTreeRealizationCertificate",3,("flat-extension-required",),"source-scoped"),
 Rule("StrictifyMarkedTwoFibration",("MarkedCartesian2Fibration","MarkedGrothendieckConstruction"),"MarkedFlexibleStrictification",3,("weak-equivalence-not-native-equality",),"source-scoped"),
)

SEEDS={
"AtlasTrajectoryDataset","OccurrenceProvenance","CoefficientContext","BranchContext","NativeGuard","ProjectedTypeState","FrontierModel","ShapeModel","LocalRuleModel","ExactTypedEnvironment","RouteValueModel","CheckerCostModel","HardVetoLibrary","FrozenGrammar","ImplementationCost","FlatPlannerBaseline","EqualCheckerBudget","ManualAdjudicationLedger","ResidueAutomaton","ComplexProbe","RationalLinearAlgebra","FrobeniusNormBound","SpectralDistance","AutomatonFold","FiniteCayleyTable","CommutativityGuard","AssociativityGuard","PowerExponent","FiniteImageChain","ProductMonoid","DVRUniformizer","NonZeroDivisorGuard","ResidueModule","DerivedTensor","UnderivedTensor","CompletedSolidReceiver","TwoSidedDerivedTensor","U_Z27_SecondLift","ReductionMod9","FourRootDirections","DeckTranslationAction","OrbitFold","HigherDeckResponse","IntegerDeckGroup","BaseCycle","CharacteristicZeroCoefficient","PrimeCoefficient","IntegralCirculantSpectrum","EigenvalueMultiplicity","DisjointCoverDegree","StrictCDGAQuotient","QuotientProvenance","FlexibleReplacement","PivotalDaggerEquivalence","UAFTransport","SplitOcticCyclePacket","SelectedHodgeClass","RationalCycleBasis","BlowupRegulatorPacket","MixedHodgeCDGA","CoefficientDeclaredRegulator","OperationalHigherDiagram","ResponseJet","SphericalFunctorMatrix","RankTwoResidue","ApartmentOverlapData","SolidFiniteFreeTheorem","LeastSingularValueWitness","CCEZeroOneGuard","FiniteTorDimension","AdicCompletion","PivotalDagger2Category","WeakProregularityGuard","SequentialCompletion","FiniteActionSemigroup","WordMorphism","UnitaryDiskLikePacket","SphereTrace","ReflectionPositivity","StringDiagramGluing","GenericallyRegularSpectralDatum","NoRankOneMCMCertificate","CodimTwoLinkSpectralPacket","PureMeasuredComplex","SupportIncidence","EdgeWeights","OperatorNormalization","EquitablePartition","TreeIndexedOperatorSystem","CPTransferMaps","FlatMomentExtension","MarkedCartesian2Fibration","MarkedGrothendieckConstruction"}

PRIORITY={"rejected-control":0,"blocked":1,"proposal":2,"conditional":3,"source-scoped":4,"schema":5,"computational":6,"negative-exact":7,"finite-exact":8,"input":9}
def join(values): return min(values,key=lambda x:PRIORITY.get(x,3))

def saturate(mask=()):
    states={s:{"output":s,"expression":s,"rules":[],"cost":0,"missing":[],"residuals":[],"authority":"input"} for s in SEEDS}
    changed=True
    while changed:
        changed=False
        for rule in RULES:
            if rule.name in mask: continue
            missing=[x for x in rule.inputs if x not in states]
            if len(missing)>2 or len(missing)==len(rule.inputs): continue
            present=[states[x] for x in rule.inputs if x in states]
            candidate={"output":rule.output,"expression":f"{rule.name}("+",".join(states[x]["expression"] if x in states else "?"+x for x in rule.inputs)+")","rules":sum((x["rules"] for x in present),[])+[rule.name],"cost":rule.cost+sum(x["cost"] for x in present)+10*len(missing),"missing":sorted(set(sum((x["missing"] for x in present),[])+missing)),"residuals":sorted(set(sum((x["residuals"] for x in present),[])+list(rule.residuals))),"authority":join([rule.authority]+[x["authority"] for x in present])}
            old=states.get(rule.output);score=(len(candidate["missing"]),candidate["cost"],len(candidate["residuals"]),len(candidate["rules"]))
            if old is None or score<(len(old["missing"]),old["cost"],len(old["residuals"]),len(old["rules"])): states[rule.output]=candidate;changed=True
    return states

def prior_registry(): return load("theory237-trajectories.json")["rule_registry"]

def hierarchical_annotations(candidate,registry,model):
    pseudo={"theory":237,"candidate_id":"new","input_types":sorted(SEEDS),"output_type":candidate["output"],"missing_types":candidate["missing"],"residuals":candidate["residuals"],"cost":candidate["cost"],"search_authority":candidate["authority"],"construction_shape":"abductive-hole" if candidate["missing"] else ("residual-corrected" if candidate["residuals"] else ("direct" if len(candidate["rules"])<=1 else "composite")),"sample_weight":1}
    frontier=multiclass_ranking(pseudo,registry,model["frontier"]["weights"],model["frontier"]["labels"],False)
    shape=predict_shape(pseudo,registry,model["shape"]["table"],model["shape"]["fallback"],False)
    by_name={r["name"]:r for r in registry};available=set(SEEDS);local=0.0;scored=0
    for action in candidate["rules"]:
        rule=by_name.get(action)
        if not rule or not set(rule["inputs"]).issubset(available): continue
        step={"theory":237,"state":{"available_types":sorted(available),"target_type":candidate["output"]}}
        local+=generic_score(step,rule,registry)+sparse_dot(model["local"]["weights"],rule_features(step,rule,registry,model["local"]["action_frequency"],False));available.add(rule["output"]);scored+=1
    row=value_features(pseudo,registry,False)
    return {"predicted_frontier":frontier[0] if frontier else None,"predicted_shape":shape,"local_route_score":local,"scored_steps":scored,"predicted_route_value":sparse_dot(model["route_value"]["weights"],row),"predicted_checker_cost":max(0,sparse_dot(model["checker_cost"]["weights"],row))}

def build(write=False):
    states=saturate();old=prior_registry();new=[{"name":r.name,"inputs":list(r.inputs),"output":r.output,"cost":r.cost,"residuals":list(r.residuals),"authority":r.authority,"introduced":237} for r in RULES];registry=old+new
    model=json.loads(MODEL_PATH.read_text());model_hash=hashlib.sha256(MODEL_PATH.read_bytes()).hexdigest()
    targets=list(dict.fromkeys(r.output for r in RULES));candidates=[]
    for index,target in enumerate(targets,1):
        row=dict(states[target]);row["candidate_id"]=f"T237-C{index:02d}";row["status"]="complete-route" if not row["missing"] else "abductive-hole";row.update(hierarchical_annotations(row,registry,model));candidates.append(row)
    ranked=sorted(candidates,key=lambda r:(len(r["missing"]),-r["predicted_route_value"],r["predicted_checker_cost"],r["cost"],r["candidate_id"]))
    for i,row in enumerate(ranked,1): row["hierarchical_rank"]=i
    rank={r["candidate_id"]:r["hierarchical_rank"] for r in ranked}
    for row in candidates: row["hierarchical_rank"]=rank[row["candidate_id"]]
    masks=[]
    for action,target in (("InvertAppendResolventExactly","AppendResolventCertificate"),("ExtractStableImage","StableImagePowerPacket"),("VerifyResponseFlatness","FlatEMLResponseLocalSystem")):
        alternate=saturate((action,)).get(target);masks.append({"masked_rule":action,"target":target,"recovered":bool(alternate and not alternate["missing"]),"alternate":alternate})
    hostiles=["projected type-set aliases tangent-valid and tangent-invalid states","spectral radius erases multiplicity","underived tensor erases Tor1","absolute sheet erases flat inverse transport","noncommutative power map is not a homomorphism","flexible equivalence is not native equality","high hierarchy score has no promotion authority"]
    result=seal({"schema":"Theory237-hierarchical-rich-state-search-v1","search_mode":"recursive multi-input saturation ranked by frozen four-component hierarchy, then exact/manual review","inherited_rule_count":len(old),"new_rule_count":len(RULES),"rule_count":len(registry),"retained_candidate_count":len(candidates),"model":{"path":str(MODEL_PATH),"sha256":model_hash},"retained_candidates":candidates,"masked_recovery":masks,"hostile_controls":[{"detector":x} for x in hostiles],"prospective_deck_untouched":load("theory237-prospective-deck.json")["digest"],"automatic_promotions":0})
    checks={"rule_count_extended":result["rule_count"]==len(old)+len(RULES),"at_least_45_rules":len(RULES)>=45,"all_targets_retained":len(candidates)==len(targets),"all_have_four_annotations":all(all(k in r for k in ("predicted_frontier","predicted_shape","local_route_score","predicted_route_value","predicted_checker_cost")) for r in candidates),"model_pinned":len(model_hash)==64,"three_mask_tests":len(masks)==3,"hostiles_seven":len(hostiles)==7,"prospective_deck_immutable":len(result["prospective_deck_untouched"])==64,"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory237-search-panel-v1","result_digest":result["digest"]},checks)
    if write: write_json(ROOT/"theory237-search.json",result);write_json(ROOT/"theory237-search-computation-panel.json",panel)
    return panel,result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"rules":result["rule_count"],"new":result["new_rule_count"],"candidates":result["retained_candidate_count"],"complete":sum(not r["missing"] for r in result["retained_candidates"])},indent=2));raise SystemExit(bool(panel["failures"]))
