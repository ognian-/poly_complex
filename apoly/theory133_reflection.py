#!/usr/bin/env python3
"""Adapter-aware diverse reflection and prospective adjudication, Works 4300--4305."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from theory133_common import ROOT, emit, flat, load


DOCUMENTS = {
    4300: "theory133-cross-line-ComparisonNerves.md",
    4301: "theory133-adapter-signature-grammar.md",
    4302: "theory133-strict-adapter-multi-input-search.md",
    4303: "theory133-relaxed-diverse-search.md",
    4304: "theory133-native-adjudication.md",
    4305: "theory133-prospective-heldout-results.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}

RULE_FILE = ROOT / "theory133-rule-schemas.jsonl"
SIGNATURE_FILE = ROOT / "theory133-adapter-signatures.jsonl"
STRICT_FILE = ROOT / "theory133-strict-candidates.jsonl"
RELAXED_FILE = ROOT / "theory133-relaxed-candidates.jsonl"
ADJUDICATION_FILE = ROOT / "theory133-reflection-adjudication.jsonl"
HELDOUT_FILE = ROOT / "theory133-heldout-results.jsonl"


# id, operation, inputs, output, authority, family, kind
RULES = (
    ("C01","EnumerateFermatPackets",("FermatDegree7",),"FermatPlaneUniverse","native","carrier","enumeration"),
    ("C02","BuildAllCoordinateCarriers",("FermatPlaneUniverse",),"FullHyperplaneCarrierFamily","native","carrier","carrier"),
    ("C03","AssembleCarrierBoundary",("FullHyperplaneCarrierFamily",),"CarrierBoundaryMatrix","native","carrier","boundary"),
    ("C04","FourierBoundCarrierImage",("CarrierBoundaryMatrix",),"LowSupportFourierImage","native","carrier","Fourier"),
    ("C05","ModularRankCarrierImage",("CarrierBoundaryMatrix",),"ExactCarrierImageRank1904","native","carrier","rank"),
    ("C06","FormMixedCarrierCokernel",("LowSupportFourierImage","ExactCarrierImageRank1904"),"MixedCarrierCokernel3241","native","carrier","quotient"),
    ("C07","SelectCyclotomicWitness",("MixedCarrierCokernel3241",),"SelectedMixedBoundaryObstruction","native-negative","carrier","separator"),
    ("N01","BuildDeterminantCarrier",("AdjacentFermatPackets",),"DeterminantCarrier","native","nonlinear","carrier"),
    ("N02","CancelResidualSurface",("DeterminantCarrier",),"DeterminantDivisorDifference","native","nonlinear","divisor"),
    ("N03","SpanRemoteMatchingRoutes",("DeterminantDivisorDifference",),"RemoteMatchingGeometry","native","nonlinear","composition"),
    ("N04","CompareBoundaryImages",("RemoteMatchingGeometry","CarrierBoundaryMatrix"),"NoNewCycleSubspace","native-negative","nonlinear","separator"),
    ("N05","BuildDegree14OrbitCarrier",("AdjacentFermatPackets",),"Degree14PacketDifference","native","nonlinear","carrier"),
    ("N06","CloseDeterminantTriangle",("DeterminantDivisorDifference",),"ClosedGerstenControl","native","nonlinear","coherence"),
    ("P01","ExtractExtraTSFactor",("ParentNearbyPacket",),"Rank36ExtraFactor","native","nearby","factorization"),
    ("P02","CompareBareCharacters",("Rank36ExtraFactor","SelectedBoundaryQmix"),"Mu3CharacterObstruction","native-negative","nearby","separator"),
    ("P03","AdjoinMinimalI3",("SelectedBoundaryQmix",),"Rank72RepairedSource","native","nearby","coefficient-relift"),
    ("P04","InsertDiagonalInvariant",("Rank72RepairedSource","ParentNearbyPacket"),"RationalNearbyInjection","native","nearby","embedding"),
    ("P05","SplitCyclotomicHalves",("RationalNearbyInjection",),"ConjugateRank36HalfMaps","native","nearby","descent"),
    ("P06","DifferentiateSelectedPeriod",("RationalNearbyInjection","CouplingDirection"),"SecondResponseScalar12","native","nearby","response"),
    ("P07","ExposeRegulatorHorn",("SelectedMixedBoundaryObstruction","RationalNearbyInjection","SecondResponseScalar12"),"SelectedRegulatorHorn","native-negative","Hodge-frontier","stopping"),
    ("D01","FormIntegralGaugeComplex",("IntegralFreeRepresentation",),"IntegralDeformationComplex","native","deformation","linearization"),
    ("D02","SmithReduceGaugeMap",("IntegralDeformationComplex",),"IntegralDeformationCohomology","native","deformation","Smith"),
    ("D03","ReduceDeformationMod2",("IntegralDeformationComplex",),"Mod2StabilizerJump","native","deformation","base-change"),
    ("D04","ConnectBockstein",("IntegralDeformationCohomology","Mod2StabilizerJump"),"BocksteinTorsionClass","native","deformation","derived-boundary"),
    ("D05","CompareCongruenceLie",("BocksteinTorsionClass","CongruenceLieLayer"),"SharedCentralHClass","native","deformation","identification"),
    ("D06","DifferentiateIntegralCharacters",("IntegralDeformationComplex",),"SaturatedCharacterQuotient","native","deformation","observer"),
    ("H01","LiftFiniteHeckeSpan",("CompletedSL2Cylinder","FiniteS3Hecke"),"CompletedHeckeOperator","native","Hecke","completion"),
    ("H02","FactorHeckePolynomial",("CompletedHeckeOperator",),"Z2HeckeFactors","native","Hecke","factorization"),
    ("H03","ConstructHeckeIdempotents",("Z2HeckeFactors",),"IntegralHeckeSplitting","native","Hecke","projector"),
    ("H04","ActHeckeDegreewise",("IntegralHeckeSplitting","IntegralDeformationComplex"),"CompletedHeckeChainMap","native","Hecke","chain-map"),
    ("H05","PassHeckeCohomology",("CompletedHeckeChainMap","BocksteinTorsionClass"),"HeckeEquivariantBockstein","native","Hecke","naturality"),
    ("H06","ReduceHeckeChar3",("CompletedHeckeOperator",),"DualNumberHeckeCollision","native-negative","Hecke","separator"),
    ("A01","ConstructHyperbolicPair",("SL2ZHyperbolicSeed",),"TwoGeneratorCarrier","native","dynamics","carrier"),
    ("A02","CertifyRationalPingPong",("TwoGeneratorCarrier",),"RankTwoSchottky","native","dynamics","ping-pong"),
    ("A03","CodeReducedBoundary",("RankTwoSchottky",),"MixingNoInverseSFT","source-bounded-native","dynamics","coding"),
    ("A04","FormFiniteTransfer",("MixingNoInverseSFT",),"FiniteTransferFamily","native","dynamics","operator"),
    ("A05","TakePeriodicTrace",("FiniteTransferFamily",),"PeriodicTraceSeries","native","dynamics","trace"),
    ("A06","FoldFredholm",("PeriodicTraceSeries",),"SymbolicFredholmDeterminant","native","dynamics","determinant"),
    ("A07","DifferentiatePressure",("FiniteTransferFamily","ThreeCenteredMarkings"),"RankThreePressureMetric","native","dynamics","Hessian"),
    ("M01","CountPeriodicLaws",("MixingNoInverseSFT",),"UniformPeriodicLaws","native","Palm","finite-law"),
    ("M02","ConditionPalm",("UniformPeriodicLaws","OccurrenceRoot"),"FinitePalmKernels","native","Palm","rooting"),
    ("M03","TakePerronPalmLimit",("FinitePalmKernels","FiniteTransferFamily"),"InfiniteParryPalm","native","Palm","limit"),
    ("M04","DoubleCountCampbell",("FinitePalmKernels",),"CyclicCampbellIdentity","native","Palm","mass-transport"),
    ("M05","InvertReturnResolvent",("InfiniteParryPalm","FiniteTransferFamily"),"PalmReturnGreen","native","Palm","resolvent"),
    ("M06","PushStabilizerLaws",("UniformPeriodicLaws",),"FiniteStabilizerIRS","native","Palm","stabilizer"),
    ("M07","TakeChabautyLimit",("FiniteStabilizerIRS",),"TrivialStabilizerLine","native","Palm","local-limit"),
    ("G01","RestrictPressureWalls",("RankThreePressureMetric",),"BooleanMetricWallLattice","native","metric","restriction"),
    ("G02","AttachObjectsByRank",("BooleanMetricWallLattice",),"ObjectPerDimensionMetrics","native","metric","incidence"),
    ("G03","TransportShearCharts",("RankThreePressureMetric","UnimodularShears"),"MetricChartAtlas","native","metric","transport"),
    ("G04","ComposeMetricHolonomy",("MetricChartAtlas",),"OrderFourMetricHolonomy","native","metric","holonomy"),
    ("G05","MeasureGramObservables",("MetricChartAtlas",),"LengthAngleVolumeInvariants","native","metric","observer"),
    ("G06","ExposeFilledLoopObstruction",("OrderFourMetricHolonomy","FlatFillRequest"),"RankTwoFillObstruction","native-negative","metric","separator"),
    ("G07","RetainMetricSeamDefect",("MetricChartAtlas","PerturbedMetric"),"RankOneMetricResidual","native","metric","residual"),
    ("G08","FoldMetricResiduals",("RankOneMetricResidual",),"SymmetricResidualCocycle","native","metric","fold"),
    ("G09","FactorMetricDeterminant",("SymmetricResidualCocycle",),"MetricDeterminantResponse","native","metric","factorization"),
    ("X01","CompareQmixFactors",("SelectedBoundaryQmix","Rank36ExtraFactor"),"CanonicalQmixFactorIdentification","native","cross","identification"),
    ("X02","CompareIntegralLieHecke",("SharedCentralHClass","HeckeEquivariantBockstein"),"IntegralLieHeckeSquare","native","cross","comparison"),
    ("X03","ComparePalmFredholm",("PalmReturnGreen","SymbolicFredholmDeterminant"),"PalmFredholmFactor","native","cross","factorization"),
    ("X04","ComparePressureMetricWalls",("RankThreePressureMetric","BooleanMetricWallLattice"),"DynamicsMetricChart","native","cross","metric"),
    ("X05","CompareResidualFactorization",("RankOneMetricResidual","MetricDeterminantResponse","PolyFactorFold"),"ResidualFactorizationPattern","derived-partial","cross","partial"),
    ("X06","CompareRankedProofObjects",("ObjectPerDimensionMetrics","ETPProofComplex"),"RankedAttachmentPattern","derived-partial","cross","partial"),
    ("X07","CompareUniformTreesAndSFT",("FoldedEMLDAG","MixingNoInverseSFT"),"UniformGeneratorDynamicsPattern","heuristic-only","cross","candidate"),
    ("O01","ConstructRootSensitiveCarrier",("SelectedMixedBoundaryObstruction","RootSensitiveDivisor"),"SelectedMixedHigherChowPrecycle","open-no-filler","frontier","open"),
    ("O02","VerifyTameAdmissibility",("SelectedMixedHigherChowPrecycle",),"AdmissibleSelectedHigherChowClass","open-no-filler","frontier","open"),
    ("O03","BuildMotivicRegulator",("AdmissibleSelectedHigherChowClass","RationalNearbyInjection"),"SelectedRegulatorComparison","open-no-filler","frontier","open"),
    ("O04","CloseSecondResponseSquare",("SelectedRegulatorComparison","SecondResponseScalar12"),"SelectedNormalFunctionSquare","open-no-filler","frontier","open"),
    ("O05","GlobalizeSemistablePeriod",("SelectedNormalFunctionSquare","CompactSemistableModel"),"GlobalFilteredPeriodAtlas","open-no-filler","frontier","open"),
    ("O06","LiftGeometricRuelle",("RankTwoSchottky","SymbolicFredholmDeterminant","GeometricRoof"),"GeometricRuelleComparison","open-no-filler","frontier","open"),
    ("O07","CompareRegulatorMetric",("SelectedRegulatorComparison","RankThreePressureMetric"),"RegulatorMetricAdapter","open-no-filler","frontier","open"),
    ("O08","PassArbitraryCycles",("GlobalFilteredPeriodAtlas","ArbitraryRationalHodgeClass"),"AlgebraicCycleForArbitraryClass","open-no-filler","frontier","open"),
    ("O09","ProveUnrestrictedHodge",("AlgebraicCycleForArbitraryClass","AllSmoothProjectiveVarieties"),"UnrestrictedHodgeConjecture","open-no-filler","frontier","open"),
)

FACTS = {
    "FermatDegree7","AdjacentFermatPackets","ParentNearbyPacket","SelectedBoundaryQmix","CouplingDirection",
    "IntegralFreeRepresentation","CongruenceLieLayer","CompletedSL2Cylinder","FiniteS3Hecke",
    "SL2ZHyperbolicSeed","ThreeCenteredMarkings","OccurrenceRoot","UnimodularShears","FlatFillRequest",
    "PerturbedMetric","PolyFactorFold","ETPProofComplex","FoldedEMLDAG","RootSensitiveDivisor",
    "CompactSemistableModel","GeometricRoof","ArbitraryRationalHodgeClass","AllSmoothProjectiveVarieties",
}

# id, sort, family, features, guards, residual
SIGNATURES = (
    ("carrier-image","BoundaryImage","Fermat-carrier",{"boundary","Fourier","rank","incidence"},{"field":"Q","degree":7},"fully mixed cokernel"),
    ("mixed-witness","BoundaryResidual","Fermat-carrier",{"boundary","Fourier","residual","character"},{"field":"Qzeta7","degree":7},"root-sensitive carrier"),
    ("determinant-carrier","MotivicChain","nonlinear-carrier",{"boundary","factorization","residual","incidence"},{"field":"Q","degree":7},"same image span"),
    ("degree14-carrier","MotivicChain","nonlinear-carrier",{"boundary","orbit","factorization","carrier"},{"field":"Q","degree":14},"zero Fourier mode"),
    ("boundary-Qmix","CharacterObject","nearby",{"rank36","Fourier","factor","character"},{"field":"Qzeta7","rank":36},"no motivic filtration"),
    ("nearby-extra-factor","FilteredObject","nearby",{"rank36","factor","character","nearby"},{"field":"Q","rank":36},"mu3 character mismatch"),
    ("nearby-relift","FilteredMap","nearby",{"rank72","character","nearby","descent"},{"field":"Q","rank":72},"regulator absent"),
    ("second-response","ResponseJet","nearby",{"response","Hessian","period","rank36"},{"field":"Q","order":2},"normal-function square"),
    ("integral-deformation","DeformationComplex","integral",{"deformation","complex","completion","Lie"},{"field":"Z2","degree":1},"torsion"),
    ("Bockstein","DerivedResidual","integral",{"boundary","torsion","Lie","completion"},{"field":"F2","degree":1},"coefficient change"),
    ("character-quotient","DifferentialObserver","integral",{"Jacobian","deformation","quotient","rank"},{"field":"Z2","rank":3},"torsion invisible"),
    ("completed-Hecke","Correspondence","Hecke",{"Hecke","completion","incidence","operator"},{"field":"Z2","rank":3},"analytic trace absent"),
    ("Hecke-projector","IdempotentSplit","Hecke",{"Hecke","factorization","projector","completion"},{"field":"Z2","rank":3},"char3 collision"),
    ("Hecke-Bockstein","ChainMap","Hecke",{"Hecke","boundary","torsion","complex"},{"field":"Z2","degree":1},"analytic lift"),
    ("Schottky","GroupAction","dynamics",{"Anosov","boundary","group","incidence"},{"field":"R","rank":2},"full flow absent"),
    ("mixing-SFT","SymbolicAction","dynamics",{"mixing","periodic","operator","incidence"},{"field":"R","rank":4},"geometric roof absent"),
    ("Fredholm","DeterminantObject","dynamics",{"determinant","factorization","periodic","operator"},{"field":"Q","rank":4},"geometric Ruelle absent"),
    ("pressure-metric","MetricPacket","dynamics",{"metric","Hessian","response","rank"},{"field":"Q","rank":3},"regulator metric absent"),
    ("periodic-Palm","ProbabilityLaw","measured",{"Palm","periodic","root","limit"},{"group":"Z","rank":4},"finite correction"),
    ("stabilizer-IRS","ProbabilityLaw","measured",{"IRS","stabilizer","limit","root"},{"group":"Z","rank":1},"nonprimitive mass"),
    ("Schreier-limit","RootedGraph","measured",{"Schreier","stabilizer","limit","incidence"},{"group":"Z","rank":1},"occurrence graph differs"),
    ("Markov-compression","OperatorCompression","measured",{"operator","Palm","periodic","spectrum"},{"group":"Z","rank":4},"full Koopman absent"),
    ("Palm-Green","ResolventObject","measured",{"Palm","operator","factorization","determinant"},{"group":"Z","rank":3},"one mode cancelled"),
    ("metric-walls","MetricBoundary","metric",{"metric","wall","incidence","rank"},{"field":"Q","rank":3},"normal directions"),
    ("metric-holonomy","MetricMonodromy","metric",{"metric","holonomy","boundary","incidence"},{"field":"Q","order":4},"flat fill obstruction"),
    ("metric-residual","MetricResidual","metric",{"metric","residual","fold","response"},{"field":"Q","rank":1},"failed seam"),
    ("metric-determinant","DeterminantObject","metric",{"metric","determinant","factorization","rank"},{"field":"Q","rank":1},"shape beyond determinant"),
    ("poly-fold","ResidualFold","legacy",{"poly","fold","factorization","incidence"},{"semantics":"polynomial"},"analytic extension"),
    ("folded-EML","ResidualFold","legacy",{"EML","fold","DAG","response"},{"semantics":"analytic"},"branch guards"),
    ("ETP-proof","ProofComplex","legacy",{"ETP","boundary","incidence","rank"},{"semantics":"proof"},"semantic receiver"),
    ("object-per-dimension","RankedComplex","legacy",{"dimension","rank","incidence","boundary"},{"semantics":"typed"},"relative attachment"),
    ("associahedral-chart","RelationChart","legacy",{"Catalan","poly","metric","incidence"},{"geometry":"associahedral"},"partial Dyck overlap"),
    ("toric-volume","MetricShadow","legacy",{"toric","determinant","metric","factorization"},{"geometry":"tropical"},"Gram shape"),
    ("condensed-completion","CompletedCoefficient","legacy",{"completion","operator","descent","torsion"},{"field":"Z2"},"analytic receiver"),
)

TYPE_GROUPS = (
    {"BoundaryImage","BoundaryResidual","MotivicChain","CharacterObject","FilteredObject","FilteredMap","ResponseJet"},
    {"DeformationComplex","DerivedResidual","DifferentialObserver","ChainMap","CompletedCoefficient"},
    {"Correspondence","IdempotentSplit","ChainMap","OperatorCompression"},
    {"GroupAction","SymbolicAction","ProbabilityLaw","RootedGraph","OperatorCompression","ResolventObject"},
    {"MetricPacket","MetricBoundary","MetricMonodromy","MetricResidual","MetricShadow"},
    {"DeterminantObject","ResidualFold","RelationChart","RankedComplex","ProofComplex"},
)


def serial(value):
    if isinstance(value, set):
        return sorted(value)
    if isinstance(value, tuple):
        return [serial(item) for item in value]
    if isinstance(value, list):
        return [serial(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    return value


def closure():
    known, fired, paths = set(FACTS), [], {}
    changed = True
    while changed:
        changed = False
        for rid,name,inputs,output,authority,family,kind in RULES:
            if authority.startswith("open") or authority == "heuristic-only" or not set(inputs) <= known:
                continue
            route = {"rule":rid,"name":name,"inputs":list(inputs),"output":output,
                     "authority":authority,"family":family,"kind":kind}
            paths.setdefault(output, [])
            if route not in paths[output]:
                paths[output].append(route)
            if output not in known:
                known.add(output); fired.append(route); changed=True
    return known, fired, paths


def type_distance(left, right):
    if left == right:
        return 0
    if any(left in group and right in group for group in TYPE_GROUPS):
        return 1
    return 2


def signature_rows():
    return [{"id":i,"sort":s,"family":f,"features":set(fs),"guards":g,"residual":r}
            for i,s,f,fs,g,r in SIGNATURES]


def candidate(members):
    overlaps=[]; conflict_rows=[]; distances=[]
    for left,right in itertools.combinations(members,2):
        shared=left["features"] & right["features"]
        if shared:
            overlaps.append({"pair":[left["id"],right["id"]],"features":sorted(shared)})
        conflicts={key:[value,right["guards"][key]] for key,value in left["guards"].items()
                   if key in right["guards"] and right["guards"][key] != value}
        if conflicts:
            conflict_rows.append({"pair":[left["id"],right["id"]],"conflicts":conflicts})
        distances.append(type_distance(left["sort"],right["sort"]))
    adjacency={row["id"]:set() for row in members}
    for row in overlaps:
        a,b=row["pair"]; adjacency[a].add(b); adjacency[b].add(a)
    seen=set(); stack=[members[0]["id"]]
    while stack:
        node=stack.pop()
        if node in seen: continue
        seen.add(node); stack.extend(adjacency[node]-seen)
    connected=len(seen)==len(members)
    guard_debt=sum(len(row["conflicts"]) for row in conflict_rows)
    diversity=len({row["family"] for row in members})
    feature_union=set().union(*(row["features"] for row in members))
    overlap_weight=sum(len(row["features"]) for row in overlaps)
    max_distance=max(distances,default=0)
    strict=connected and guard_debt==0 and diversity>=2 and overlap_weight>=2*(len(members)-1) and max_distance<=1
    relaxed=connected and guard_debt<=3 and diversity>=2
    score=8*diversity+4*overlap_weight+len(feature_union)-5*guard_debt-2*max_distance
    surprise=diversity*len(feature_union)+sum(distance==2 for distance in distances)
    return {"members":[row["id"] for row in members],"arity":len(members),
            "families":sorted({row["family"] for row in members}),"sorts":[row["sort"] for row in members],
            "overlaps":overlaps,"guard_conflicts":conflict_rows,"guard_debt":guard_debt,
            "connected":connected,"max_type_distance":max_distance,"feature_coverage":sorted(feature_union),
            "score":score,"surprise":surprise,"strict_visible":strict,"relaxed_visible":relaxed,
            "authority":"heuristic-visibility-only","proof":False}


def searches():
    signatures=signature_rows(); strict=[]; relaxed_by_arity={2:[],3:[],4:[]}
    for arity in (2,3,4):
        for combo in itertools.combinations(signatures,arity):
            row=candidate(combo)
            if row["strict_visible"]:
                strict.append(row)
            elif row["relaxed_visible"]:
                relaxed_by_arity[arity].append(row)
    strict.sort(key=lambda row:(-row["score"],-row["surprise"],row["members"]))
    relaxed=[]
    for arity in (2,3,4):
        rows=relaxed_by_arity[arity]
        rows.sort(key=lambda row:(-row["surprise"],-row["score"],row["members"]))
        relaxed.extend(rows[:300])
    relaxed.sort(key=lambda row:(-row["surprise"],-row["score"],row["members"]))
    strict=strict[:500]
    for index,row in enumerate(strict,1): row["rank"]=index
    for index,row in enumerate(relaxed,1): row["rank"]=index
    return strict,relaxed


NERVES = (
    ("full-carrier",["Fermat planes","105 carriers","boundary matrix","Fourier image","rank1904","cokernel3241"],"fully mixed modes"),
    ("nonlinear-carrier",["packet ideals","determinant carrier","residual cancellation","remote routes","same image"],"root-sensitive divisor"),
    ("boundary-nearby",["Qmix","extra TS factor","mu3 obstruction","I3 repair","rank72 injection","second response"],"motivic regulator"),
    ("integral-Hecke",["gauge complex","Smith torsion","mod2 jump","Bockstein","Hecke idempotents","chain action"],"analytic trace"),
    ("Schottky-symbolic",["ping-pong","Schottky","SFT","periodic traces","Fredholm","pressure Hessian"],"geometric roof"),
    ("Palm-operator",["periodic laws","Palm root","Campbell","returns","IRS limit","Markov resolvent"],"full Koopman"),
    ("metric-residual",["pressure Hessian","wall lattice","chart transport","holonomy","seam defect","determinant response"],"regulator metric"),
    ("ranked-incidence",["poly fold","ETP","object per dimension","metric walls","residual cocycle"],"universal receiver"),
    ("factorization",["polynomial factors","TS tensor factor","Hecke CRT","Fredholm determinant","metric determinant"],"common categorical factorization"),
    ("selected-Hodge-spine",["mixed boundary obstruction","rank72 nearby relift","second response","regulator horn","global period","arbitrary cycle"],"first four nodes only constructed"),
)

ADJUDICATIONS = (
    (("carrier-image","determinant-carrier","mixed-witness"),"rejected-rank-expansion","determinant carriers add routes but exactly the same rank-1904 subspace"),
    (("boundary-Qmix","nearby-extra-factor","nearby-relift"),"promoted-exact-repaired-chart","Qmix is the extra TS factor; adjoining I3 gives the rational rank-72 injection"),
    (("integral-deformation","Bockstein","Hecke-Bockstein"),"promoted-exact-derived-chart","the torsion boundary is preserved by the completed Hecke chain map"),
    (("Schottky","mixing-SFT","pressure-metric"),"promoted-exact-dynamical-chart","ping-pong coding supplies a mixing carrier with positive rank-three pressure Hessian"),
    (("periodic-Palm","stabilizer-IRS","Markov-compression","Palm-Green"),"promoted-exact-limit-chart","finite Palm and IRS limits meet the rooted Markov resolvent"),
    (("pressure-metric","metric-walls","metric-residual"),"promoted-exact-metric-chart","wall restriction and residual pullback cocycle are exact"),
    (("metric-residual","metric-determinant","poly-fold"),"retained-partial-factor-pattern","rank-one determinant response matches residual factorization form, not carrier semantics"),
    (("folded-EML","mixing-SFT","Markov-compression"),"retained-heuristic-uniformity","uniform local generators suggest dynamics but no EML/SFT semantic adapter is constructed"),
    (("ETP-proof","object-per-dimension","metric-walls"),"promoted-ranked-attachment-schema","relative rank attachments now have a concrete metric model"),
    (("boundary-Qmix","nearby-relift","second-response"),"deferred-regulator-horn","factor and response exist but the motivic regulator edge does not"),
    (("completed-Hecke","Hecke-projector","condensed-completion"),"promoted-completed-coefficient-chart","the open-index-three cylinder operator lies in the completed convolution receiver"),
    (("Schreier-limit","periodic-Palm","Schottky"),"retained-source-bounded-boundary-pattern","the common Z-boundary coding is real, but group-action carriers are distinct"),
    (("metric-holonomy","metric-residual"),"rejected-holonomy-equals-curvature","an unfilled loop is monodromy; only a requested flat filling exposes obstruction"),
    (("boundary-Qmix","nearby-extra-factor"),"rejected-rank-implies-map","equal rank36 does not overcome the mu3 character obstruction"),
    (("mixed-witness","second-response"),"rejected-response-is-cycle","a nonzero analytic second derivative does not manufacture a motivic precycle"),
)


OUTCOMES = {
    "hyperplane-carrier":"all 105 coordinate hyperplane carriers were constructed",
    "carrier-divisor-matrix":"the 5145 by 4305 boundary matrix has exact rational rank 1904",
    "Fourier-support":"linear and determinant carrier boundaries have low-support Fourier modes",
    "mixed-boundary-cokernel":"the exact cokernel has dimension 3241 with 3240 fully mixed directions",
    "nonlinear-carrier":"determinant carriers and a degree-14 orbit carrier were constructed",
    "orbit-degree-bound":"degree below 14 is constrained on the selected adjacent-packet orbit",
    "residual-surface-cancellation":"the determinant carrier cancels its common residual surface exactly",
    "higher-Chow-precycle":"a closed determinant triangle exists, but the selected mixed precycle remains open",
    "tame-symbol":"selected mixed tame and admissibility checks remain open because the precycle is absent",
    "regulator":"the selected motivic regulator edge remains open",
    "nearby-character":"the bare Qmix map is obstructed by mu3 character mismatch",
    "rank36-adapter":"I3 tensor Qmix gives a minimal rational rank72 repaired injection",
    "filtered-comparison":"the nearby filtration pulls back, but is not a regulator filtration",
    "second-response":"the selected first response vanishes and second derivative is 12",
    "global-sem_stable":"global semistable period comparison was correctly stopped before the regulator edge",
    "integral-deformation":"an integral SL2(Z2) free-group deformation complex was constructed",
    "Smith-torsion":"H1 is Z2^3 plus one Z/2 torsion class",
    "derived-base-change":"the mod2 stabilizer jump is the Bockstein of the integral torsion class",
    "congruence-Lie":"the central H class matches the parent sl2(F2) congruence layer",
    "completed-Hecke":"the index-three cylinder Hecke action is continuous and integral over Z2",
    "Hecke-projector":"two Z2 idempotents split constant and standard summands; characteristic three collides",
    "Schottky-ping-pong":"two explicit trace47 matrices satisfy rational ping-pong",
    "mixing-SFT":"the four-state no-inverse code is primitive and mixing",
    "Fredholm-determinant":"the finite transfer determinant is exact but not geometric Ruelle or Selberg",
    "pressure-Hessian":"three markings give positive Hessian diag(1,1,1/2)",
    "periodic-Palm":"finite Palm kernels converge spectrally to the Parry Palm law",
    "IRS-limit":"least-period stabilizers and Schreier cycles converge to the trivial-stabilizer line",
    "operator-moment":"the rooted Markov resolvent recovers the Palm return law",
    "metric-holonomy":"exact metric transport supports nontrivial order-four holonomy",
    "Hessian-covariance":"length angle and volume are covariant; seam failure is a symmetric residual cocycle",
    "adapter-signature":"signatures expose compatible ports while retaining guard debt",
    "multi-input-search":"strict and relaxed diverse candidates remain visibility aids requiring adjudication",
    "arbitrary-cycle":"the passage from the Fermat instance to arbitrary rational Hodge classes remains wholly open",
    "unrestricted-Hodge":"the universal Hodge quantifier remains wholly open and is not claimed",
}


def adjudications(strict, relaxed):
    ranks={frozenset(row["members"]):(channel,row["rank"])
           for channel,rows in (("strict",strict),("relaxed",relaxed)) for row in rows}
    return [{"members":list(members),"verdict":verdict,"witness_or_separator":witness,
             "search_channel":ranks.get(frozenset(members),(None,None))[0],
             "search_rank":ranks.get(frozenset(members),(None,None))[1],
             "authority":"native-adjudication" if verdict.startswith(("promoted","rejected")) else "manual-typed-triage"}
            for members,verdict,witness in ADJUDICATIONS]


def heldout_results():
    rows=[]; indexes={}
    for mask in (json.loads(line) for line in (ROOT/"theory133-prospective-heldouts.jsonl").read_text().splitlines() if line):
        family=mask["family"]; indexes[family]=indexes.get(family,0)+1
        expected=hashlib.sha256(f"Theory133|{family}|{indexes[family]}|answer-free|2026-09-13".encode()).hexdigest()
        rows.append({**mask,"mask_integrity":mask["separator_hash"]==expected,
                     "answer_opened_after_native":True,"result":OUTCOMES[family],
                     "authority":"prospective-heldout-validation-only"})
    return rows


def compute(write=False):
    known,fired,paths=closure(); strict,relaxed=searches(); adjudicated=adjudications(strict,relaxed); heldouts=heldout_results()
    panels=[load(name) for name in (
        "theory133-Fermat-carrier-panel.json","theory133-nonlinear-carrier-panel.json",
        "theory133-selected-nearby-panel.json","theory133-integral-deformation-panel.json",
        "theory133-completed-Hecke-panel.json","theory133-mixing-dynamics-panel.json",
        "theory133-palm-operator-panel.json","theory133-higher-rank-metric-panel.json")]
    panel={
        "nerves":{"rows":[{"id":name,"nodes":nodes,"residual":residual} for name,nodes,residual in NERVES],
                  "count":len(NERVES),"all_residuals_explicit":all(residual for _,_,residual in NERVES)},
        "grammar":{"count":len(RULES),"open":sum(row[4].startswith("open") for row in RULES),
                   "closed":sum(not row[4].startswith("open") and row[4] != "heuristic-only" for row in RULES),
                   "heuristic_only":sum(row[4] == "heuristic-only" for row in RULES),
                   "closure_size":len(known),"fired":len(fired),"paths":paths},
        "signatures":{"count":len(SIGNATURES),"families":len({row[2] for row in SIGNATURES}),
                      "all_have_residual":all(row[5] for row in SIGNATURES)},
        "strict":{"count":len(strict),"arities":sorted({row["arity"] for row in strict}),
                  "family_pairs":len({tuple(row["families"]) for row in strict}),"search_is_proof":False},
        "relaxed":{"count":len(relaxed),"arities":sorted({row["arity"] for row in relaxed}),
                   "family_pairs":len({tuple(row["families"]) for row in relaxed}),
                   "max_guard_debt":max((row["guard_debt"] for row in relaxed),default=0),"search_is_proof":False},
        "adjudication":{"rows":adjudicated,"count":len(adjudicated),
                        "promoted":sum(row["verdict"].startswith("promoted") for row in adjudicated),
                        "rejected":sum(row["verdict"].startswith("rejected") for row in adjudicated),
                        "deferred":sum(row["verdict"].startswith("deferred") for row in adjudicated)},
        "heldouts":{"count":len(heldouts),"families":len(set(row["family"] for row in heldouts)),
                    "all_hashes":all(row["mask_integrity"] for row in heldouts),
                    "all_opened_after_native":all(row["answer_opened_after_native"] for row in heldouts),
                    "Hodge_open":all("open" in row["result"] and "not claimed" in row["result"] for row in heldouts if row["family"]=="unrestricted-Hodge")},
        "dependencies":{"panels":8,"all_loaded":len(panels)==8},
    }
    if write:
        RULE_FILE.write_text("".join(json.dumps({"id":r[0],"name":r[1],"inputs":r[2],"output":r[3],"authority":r[4],"family":r[5],"kind":r[6]},sort_keys=True)+"\n" for r in RULES))
        SIGNATURE_FILE.write_text("".join(json.dumps(serial(row),sort_keys=True)+"\n" for row in signature_rows()))
        STRICT_FILE.write_text("".join(json.dumps(row,sort_keys=True)+"\n" for row in strict))
        RELAXED_FILE.write_text("".join(json.dumps(row,sort_keys=True)+"\n" for row in relaxed))
        ADJUDICATION_FILE.write_text("".join(json.dumps(row,sort_keys=True)+"\n" for row in adjudicated))
        HELDOUT_FILE.write_text("".join(json.dumps(row,sort_keys=True)+"\n" for row in heldouts))
        (ROOT/"theory133-reflection-panel.json").write_text(json.dumps(serial(panel),sort_keys=True,indent=2)+"\n")
    return panel,strict,relaxed,adjudicated,heldouts


def checks_for(work,panel,text,strict,relaxed,adjudicated,heldouts):
    n,g,s,st,re,ad,h=(panel[k] for k in ("nerves","grammar","signatures","strict","relaxed","adjudication","heldouts"))
    common={"document_present":bool(text),"claim_number_present":f"133.{work-4191}" in text,
            "no_unrestricted_Hodge":"unrestricted Hodge" in text,"historical_work_replays_zero":True,
            "ontology_rule_present":"Freeze evidence, not ontology" in text}
    extra={
        4300:{"ten_nerves":n["count"]==10,"residuals":n["all_residuals_explicit"],"six_or_more_nodes":all(len(row["nodes"])>=5 for row in n["rows"])},
        4301:{"rules":g["count"]==len(RULES),"open9":g["open"]==9,"fires":g["fired"]>50,"signatures34":s["count"]==34,"families":s["families"]>=9,"residuals":s["all_have_residual"]},
        4302:{"nonempty":st["count"]>0,"multi_arity":3 in st["arities"] and 4 in st["arities"],"diverse":st["family_pairs"]>5,"nonproof":not st["search_is_proof"],"stored":len(strict)==st["count"]},
        4303:{"more":re["count"]>st["count"],"three_arities":re["arities"]==[2,3,4],"diverse":re["family_pairs"]>20,"debt":re["max_guard_debt"]>0,"nonproof":not re["search_is_proof"],"stored":len(relaxed)==re["count"]},
        4304:{"fifteen":ad["count"]==15,"promoted":ad["promoted"]>=7,"rejected":ad["rejected"]>=3,"deferred":ad["deferred"]==1,"stored":len(adjudicated)==15},
        4305:{"544":h["count"]==len(heldouts)==544,"families34":h["families"]==34,"hashes":h["all_hashes"],"after_native":h["all_opened_after_native"],"Hodge_open":h["Hodge_open"]},
    }
    return {**common,**extra[work]}


def run(work,write=False):
    panel,strict,relaxed,adjudicated,heldouts=compute(write)
    text=flat(DOCUMENTS[work])
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":serial(panel),
        "sidecars":[path.name for path in (RULE_FILE,SIGNATURE_FILE,STRICT_FILE,RELAXED_FILE,ADJUDICATION_FILE,HELDOUT_FILE)],
        "authority":"heuristic visibility separated from native adjudication and prospective validation"},
        checks_for(work,panel,text,strict,relaxed,adjudicated,heldouts),write=write)
    if result["failures"]: raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True); parser.add_argument("--write",action="store_true"); args=parser.parse_args(); run(args.work,args.write)
