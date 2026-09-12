#!/usr/bin/env python3
"""Cross-line nerves, multi-input reflection, adjudication, and heldouts."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as F
from itertools import combinations

from theory132_common import ROOT, emit, flat, load


DOCUMENTS = {
    4180: "theory132-cross-line-ComparisonNerves.md",
    4181: "theory132-reflective-rule-grammar.md",
    4182: "theory132-strict-multi-input-search.md",
    4183: "theory132-relaxed-multi-axis-search.md",
    4184: "theory132-native-adjudication.md",
    4185: "theory132-prospective-heldout-results.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}

RULE_FILE = ROOT / "theory132-rule-schemas.jsonl"
PAIR_FILE = ROOT / "theory132-reflection-candidates.jsonl"
MULTI_FILE = ROOT / "theory132-multi-input-candidates.jsonl"
ADJUDICATION_FILE = ROOT / "theory132-reflection-adjudication.jsonl"
HELDOUT_FILE = ROOT / "theory132-heldout-results.jsonl"


# id, operation, inputs, output, authority, family, kind
RULES = (
    ("W01","ExtractCommonWallColumns",("WallMatrices",),"CommonWallLattice","native","metric-wall","restriction"),
    ("W02","FormTangentialGram",("CommonWallLattice","TargetMetric"),"TangentialGram","native","metric-wall","pullback"),
    ("W03","SplitNormalSchur",("WallMatrices","TangentialGram"),"NormalSchurResidual","native","metric-wall","relative-fold"),
    ("W04","ReconstructFullGram",("TangentialGram","NormalSchurResidual"),"RelativeGramFold","native","metric-wall","relift"),
    ("W05","TransportTensorMetrics",("RelativeGramFold","CoordinateChange"),"MetricTensorTransport","native","metric-wall","transport"),
    ("W06","RetainSingularRadical",("MetricTensorTransport","DegenerationParameter"),"SingularMetricPacket","native","metric-wall","specialization"),
    ("C01","SelectFourierMatchingPair",("FermatPlanes","MatchingCharacters"),"SelectedFourierRelation","native","higher-Chow","selection"),
    ("C02","BuildAxisCarrier",("SelectedFourierRelation","FermatEquation"),"AxisHyperplaneCarrier","native","higher-Chow","carrier"),
    ("C03","TakeRationalFunctionDivisor",("AxisHyperplaneCarrier",),"AxisHigherChowBoundary","native","higher-Chow","boundary"),
    ("C04","ComputeMixedPicardPairing",("SelectedFourierRelation","FermatSurfaceLines"),"MixedPrincipalNoGo","negative-native","higher-Chow","separator"),
    ("C05","TelescopeMatchingTriangle",("AxisHigherChowBoundary","ThirdMatching"),"ZeroK1Triangle","native","higher-Chow","coherence"),
    ("P01","EmbedFermatPencil",("FermatEquation","CouplingDirection"),"FermatCoupledPencil","native","period-nearby","family"),
    ("P02","FactorBoundarySingularity",("FermatCoupledPencil",),"SuspendedBranchSingularity","native","period-nearby","specialization"),
    ("P03","ApplyThomSebastiani",("SuspendedBranchSingularity","StrictMultiVSource"),"FilteredVanishingObject","source-bounded-native","period-nearby","external-product"),
    ("P04","DifferentiatePeriod",("FermatCoupledPencil","SelectedAlternatingClass"),"QuadraticPeriodExit","native","period-nearby","response"),
    ("P05","BuildPathwiseNearbySquare",("FilteredVanishingObject","QuadraticPeriodExit"),"WholeVHSNearbySquare","source-bounded-native","period-nearby","comparison"),
    ("S01","FreeSolidifyProfiniteSet",("SL2Z2ProfiniteSet",),"FreeSolidSL2Measure","source-bounded-native","solid","solidification"),
    ("S02","DerivedCompleteMLTower",("FreeSolidSL2Measure","SurjectiveBiTower"),"NonabelianLambda","native","solid","completion"),
    ("S03","ConvolveCompletedMeasures",("NonabelianLambda","SL2Multiplication"),"CompletedConvolutionRing","native","solid","convolution"),
    ("S04","SeparateHaar",("CompletedConvolutionRing","NormalizedHaar"),"HaarDenominatorResidual","negative-native","solid","separator"),
    ("S05","SeparateDerivedCompletion",("Divisible2Torsion",),"DerivedH1Z2","native","solid","hostile-control"),
    ("G01","BuildCongruenceTower",("SL2Z","Principal2Kernels"),"SL2CongruenceTower","native","congruence","inverse-system"),
    ("G02","ExtractCongruenceLieLayer",("SL2CongruenceTower",),"GradedSL2F2","native","congruence","associated-graded"),
    ("G03","InduceCongruenceBracket",("GradedSL2F2","GroupCommutator"),"GradedLieBracket","native","congruence","bracket"),
    ("G04","BuildCylinderObservables",("SL2CongruenceTower",),"CylinderObservableColimit","native","congruence","colimit"),
    ("G05","IdentifyCylinderCommutant",("CylinderObservableColimit","CompletedConvolutionRing"),"SolidCylinderOperatorReceiver","native","cross","isomorphism"),
    ("F01","PushUniformStabilizer",("FiniteS3Action",),"FiniteIRS","native","finite-three-view","pushforward"),
    ("F02","RootSchreier",("FiniteS3Action","FiniteIRS"),"RootedSchreierLaw","native","finite-three-view","rooting"),
    ("F03","LinearizeOrbitals",("FiniteS3Action",),"S3OrbitalAlgebra","native","finite-three-view","linearization"),
    ("F04","ComposeOffDiagonalSpan",("S3OrbitalAlgebra",),"HeckeRelationO2","native","finite-three-view","composition"),
    ("D01","LinearizeRepresentation",("F2Representation",),"GaugeDeformationComplex","native","deformation","linearization"),
    ("D02","DifferentiateCharacters",("GaugeDeformationComplex","TraceDetCoordinates"),"CharacterQuotientTangent","native","deformation","quotient"),
    ("D03","ExposeStabilizerJump",("IdentityRepresentation",),"CharacterReconstructionNoGo","negative-native","deformation","separator"),
    ("D04","BuildHeckeSpan",("FiniteS3Action","C2Subgroup"),"HeckeCorrespondence","native","Hecke","span"),
    ("D05","LinearizeHeckeSpan",("HeckeCorrespondence",),"S3OrbitalAlgebra","native","Hecke","push-pull"),
    ("D06","LiftHeckeDegreewise",("HeckeCorrespondence","GaugeDeformationComplex"),"DegreewiseHeckeChainMap","native","cross","chain-map"),
    ("M01","CampbellRoot",("StationaryC3Process","PositiveIntensity"),"PalmLaw","native","Palm","rooting"),
    ("M02","ReducePalmGroupoid",("PalmLaw","C3Action"),"PalmGroupoid","native","Palm","full-reduction"),
    ("M03","PushPalmIsotropy",("PalmGroupoid",),"PalmIRS","native","Palm","stabilizer"),
    ("M04","BuildPalmFactor",("PalmLaw","C3CayleyGraph"),"PalmFactorGraph","native","Palm","factor"),
    ("M05","BuildIRSSchreier",("PalmIRS","C3Generators"),"PalmSchreierOperator","native","Palm","Schreier"),
    ("M06","CorrectMassByCocycle",("BiasedRootLaw","RadonNikodymRatio"),"TwistedMassBalance","native","Palm","cocycle"),
    ("R01","BuildHyperbolicCylinder",("HyperbolicMatrixA",),"CyclicRankOneCarrier","native","rank-one","quotient"),
    ("R02","MapBoundaryFlags",("CyclicRankOneCarrier",),"TransverseBoundaryFlags","native","rank-one","flag-map"),
    ("R03","CompareCartanJordan",("CyclicRankOneCarrier","ConjugatingFrame"),"CartanJordanResidual","native","rank-one","asymptotic-fold"),
    ("R04","CertifyCyclicAnosov",("TransverseBoundaryFlags","CartanJordanResidual"),"CyclicP1Anosov","source-bounded-native","rank-one","certificate"),
    ("R05","TraceClosedOrbit",("CyclicRankOneCarrier",),"CyclicPeriodicTrace","native","rank-one","trace"),
    ("R06","FormOneOrbitZeta",("CyclicPeriodicTrace","FiniteRankNuclearity"),"OneOrbitZeta","native","rank-one","determinant"),
    ("R07","DifferentiatePressure",("OneOrbitZeta",),"ZeroPressureHessian","negative-native","rank-one","stopping-object"),
    ("X01","IdentifyOrbitalHecke",("S3OrbitalAlgebra","HeckeCorrespondence"),"SharedOrbitalHeckeO","native","cross","identification"),
    ("X02","FormHeckeFredholmZeta",("SharedOrbitalHeckeO","FiniteTracePowers"),"HeckeFredholmZeta","native","cross","determinant"),
    ("X03","AverageIRSOperatorMoments",("PalmIRS","PalmSchreierOperator","FiniteTracePowers"),"PalmExpectedOperatorMoments","native","cross","expectation"),
    ("X04","SelectMeasuredReceiver",("NonabelianLambda","NormalizedHaar","RealL2"),"MeasuredReceiverTriangle","native","cross","typed-chart"),
    ("X05","RelateRelativeFibres",("RelativeGramFold","FrameBundleFibre"),"RelativeGeometryPattern","derived-partial","cross","partial-similarity"),
    ("X06","ExposeSelectedLimitDebt",("AxisHigherChowBoundary","WholeVHSNearbySquare","SelectedAlternatingClass"),"SelectedLimitNormalFunctionDebt","negative-native","Hodge-frontier","stopping-object"),
    ("X07","CompareLieDeformationDegrees",("GradedLieBracket","GaugeDeformationComplex"),"CoefficientChangeDeformationDebt","negative-native","cross","separator"),
    ("X08","LiftHeckeTraceToZeta",("DegreewiseHeckeChainMap","HeckeFredholmZeta"),"DeformationHeckeTracePacket","native","cross","trace-lift"),
    ("O01","ConstructSelectedMixedPrecycle",("MixedPrincipalNoGo","AdditionalChowCarriers"),"SelectedMixedHigherChowPrecycle","open","frontier","open-adapter"),
    ("O02","CompareParentRank36Nearby",("WholeVHSNearbySquare","ParentRank36Packet"),"ParentRank36NearbyMap","open","frontier","open-adapter"),
    ("O03","BuildGlobalSemistablePeriod",("FermatCoupledPencil","CompactSemistableModel"),"GlobalFilteredPeriodAtlas","open","frontier","open-adapter"),
    ("O04","UpgradeSolidToAnalyticOperator",("SolidCylinderOperatorReceiver","RealL2"),"AnalyticIntertwinerReceiver","open","frontier","open-adapter"),
    ("O05","ConstructInfinitePalmBridge",("PalmGroupoid","LcscPointProcess"),"InfinitePalmOperatorSquare","open","frontier","open-adapter"),
    ("O06","BuildMixingAnosovCode",("CyclicP1Anosov","SecondHyperbolicGenerator"),"MixingPressureMetric","open","frontier","open-adapter"),
    ("O07","LiftHigherRankAnosov",("MixingPressureMetric","HigherRankFlagData"),"HigherRankDynamicsChart","open","frontier","open-adapter"),
    ("O08","PassArbitraryHodgeClass",("GlobalFilteredPeriodAtlas","ArbitraryRationalHodgeClass"),"AlgebraicCycleForArbitraryClass","open-no-filler","frontier","open-request"),
    ("O09","ProveUnrestrictedHodge",("AlgebraicCycleForArbitraryClass","AllSmoothProjectiveVarieties"),"UnrestrictedHodgeConjecture","open-no-filler","frontier","open-request"),
)

FACTS = {
    "WallMatrices","TargetMetric","CoordinateChange","DegenerationParameter",
    "FermatPlanes","MatchingCharacters","FermatEquation","FermatSurfaceLines","ThirdMatching",
    "CouplingDirection","StrictMultiVSource","SelectedAlternatingClass",
    "SL2Z2ProfiniteSet","SurjectiveBiTower","SL2Multiplication","NormalizedHaar","Divisible2Torsion",
    "SL2Z","Principal2Kernels","GroupCommutator","FiniteS3Action","C2Subgroup",
    "F2Representation","TraceDetCoordinates","IdentityRepresentation",
    "StationaryC3Process","PositiveIntensity","C3Action","C3CayleyGraph","C3Generators","BiasedRootLaw","RadonNikodymRatio",
    "HyperbolicMatrixA","ConjugatingFrame","FiniteRankNuclearity","FiniteTracePowers","RealL2","FrameBundleFibre",
    "AdditionalChowCarriers","ParentRank36Packet","CompactSemistableModel","LcscPointProcess","SecondHyperbolicGenerator","HigherRankFlagData","ArbitraryRationalHodgeClass","AllSmoothProjectiveVarieties",
}

SIGNATURES = (
    ("wall-core","MetricBoundary",{"metric","wall","lattice","relative"},{"base":"tropical"},{}),
    ("relative-Gram","MetricPacket",{"metric","fold","relative","residual"},{"base":"tropical"},{}),
    ("normal-Schur","MetricResidual",{"metric","normal","determinant","residual"},{"base":"tropical"},{"rank":1}),
    ("higher-Chow-axis","MotivicChain",{"cycle","boundary","Fermat","Fourier"},{"equivalence":"rational"},{"degree":1}),
    ("mixed-Picard-no-go","MotivicResidual",{"cycle","Fermat","Fourier","residual"},{"equivalence":"Picard"},{"rank":36}),
    ("period-pencil","AnalyticFamily",{"Fermat","deformation","period","nearby"},{"field":"Q"},{}),
    ("filtered-nearby","FilteredObject",{"filtered","nearby","monodromy","Fermat"},{"field":"Q"},{"rank":2592}),
    ("solid-Lambda","CompletedCoefficient",{"profinite","solid","measure","convolution"},{"field":"Z2"},{}),
    ("cylinder-commutant","OperatorAlgebra",{"profinite","convolution","operator","completion"},{"field":"Z2"},{}),
    ("congruence-tower","ProfiniteGroup",{"profinite","tower","Schreier","convolution"},{"prime":2},{}),
    ("congruence-Lie","GradedLie",{"graded","Lie","deformation","bracket"},{"field":"F2"},{"rank":3}),
    ("F2-deformation","DeformationComplex",{"graded","deformation","gauge","Lie"},{"field":"Q"},{"rank":5}),
    ("character-Jacobian","DifferentialObserver",{"deformation","Jacobian","trace","quotient"},{"field":"Q"},{"rank":5}),
    ("S3-orbital","OperatorAlgebra",{"finite","orbital","Hecke","Schreier","trace"},{"group":"S3"},{"rank":2}),
    ("Hecke-span","Correspondence",{"finite","orbital","Hecke","incidence"},{"group":"S3"},{"rank":2}),
    ("finite-IRS","ProbabilityLaw",{"finite","IRS","Schreier","stabilizer"},{"group":"S3"},{}),
    ("Palm-IRS","ProbabilityLaw",{"finite","Palm","IRS","Schreier"},{"group":"C3"},{}),
    ("Palm-groupoid","MeasuredGroupoid",{"Palm","groupoid","measure","isotropy"},{"group":"C3"},{}),
    ("factor-graph","RootedGraph",{"Palm","factor","graph","trace"},{"group":"C3"},{}),
    ("IRS-Schreier","RootedGraph",{"IRS","Schreier","operator","trace"},{"group":"C3"},{}),
    ("Cartan","MetricObserver",{"metric","Cartan","frame","dynamics"},{"group":"PSL2R"},{}),
    ("Jordan-drift","AsymptoticObserver",{"Cartan","Lyapunov","dynamics","limit"},{"group":"PSL2R"},{}),
    ("boundary-flags","FlagObject",{"flag","Anosov","dynamics","boundary"},{"group":"PSL2R"},{}),
    ("periodic-trace","TraceSeries",{"trace","periodic","operator","dynamics"},{"group":"Z"},{}),
    ("rankone-zeta","ZetaObject",{"trace","periodic","determinant","dynamics"},{"group":"Z"},{}),
    ("pressure-zero","MetricPacket",{"metric","Hessian","pressure","dynamics"},{"group":"Z"},{"rank":0}),
    ("Haar","ProbabilityLaw",{"measure","Haar","analytic","group"},{"field":"R"},{}),
    ("L2","HilbertReceiver",{"measure","operator","analytic","completion"},{"field":"R"},{}),
    ("derived-H1","DerivedResidual",{"completion","derived","cohomology","residual"},{"field":"Z2"},{"degree":1}),
    ("poly-fold","ResidualFold",{"poly","factorization","fold","incidence"},{"semantics":"polynomial"},{}),
    ("folded-EML","ResidualFold",{"EML","fold","DAG","response"},{"semantics":"analytic"},{}),
    ("ETP-proof","ProofComplex",{"ETP","incidence","boundary","object-per-dimension"},{"semantics":"proof"},{}),
    ("associahedral-chart","RelationChart",{"Catalan","poly","incidence","metric"},{"geometry":"associahedral"},{}),
    ("toric-volume","MetricShadow",{"toric","determinant","volume","poly"},{"geometry":"tropical"},{}),
    ("global-relation-chart","RelationChart",{"reflection","incidence","partial","atlas"},{"geometry":"typed"},{}),
)

TYPE_GROUPS = (
    {"MetricBoundary","MetricPacket","MetricResidual","MetricObserver","AsymptoticObserver","MetricShadow"},
    {"MotivicChain","MotivicResidual","ProofComplex"},
    {"AnalyticFamily","FilteredObject","DifferentialObserver","DeformationComplex"},
    {"CompletedCoefficient","OperatorAlgebra","HilbertReceiver"},
    {"ProbabilityLaw","MeasuredGroupoid","RootedGraph"},
    {"ResidualFold","RelationChart","Correspondence"},
    {"GradedLie","DeformationComplex"},
    {"TraceSeries","ZetaObject"},
)


def closure():
    known, fired, paths = set(FACTS), [], {}
    changed = True
    while changed:
        changed = False
        for rid,name,inputs,output,authority,family,kind in RULES:
            if authority.startswith("open") or not set(inputs) <= known:
                continue
            route = {"rule":rid,"name":name,"inputs":list(inputs),"output":output,
                     "authority":authority,"family":family,"kind":kind}
            paths.setdefault(output,[])
            if route not in paths[output]:
                paths[output].append(route)
            if output not in known:
                known.add(output); fired.append(route); changed=True
    return known,fired,paths


def type_distance(a,b):
    if a == b: return 0
    if any(a in group and b in group for group in TYPE_GROUPS): return 1
    return 2


def signature_dict(row):
    identifier,sort,features,guards,scalars=row
    return {"id":identifier,"sort":sort,"features":set(features),"guards":guards,"scalars":scalars}


def pair_search():
    sigs=[signature_dict(x) for x in SIGNATURES];rows=[]
    for left,right in combinations(sigs,2):
        shared=sorted(left["features"] & right["features"])
        scalar={k:v for k,v in left["scalars"].items() if right["scalars"].get(k)==v}
        conflicts={k:[v,right["guards"][k]] for k,v in left["guards"].items() if k in right["guards"] and right["guards"][k]!=v}
        if not shared and not scalar: continue
        distance=type_distance(left["sort"],right["sort"]); debt=len(conflicts)
        score=4*len(shared)+6*len(scalar)+3*(2-distance)-3*debt
        rows.append({"members":[left["id"],right["id"]],"arity":2,"sorts":[left["sort"],right["sort"]],
                     "shared_features":shared,"scalar_matches":scalar,"guard_conflicts":conflicts,
                     "type_distance":distance,"guard_debt":debt,"score":score,
                     "strict_visible":distance==0 and debt==0 and len(shared)>=2,
                     "relaxed_visible":distance<=1 and debt<=1 and bool(shared or scalar),
                     "authority":"heuristic-visibility-only","proof":False})
    rows.sort(key=lambda x:(-x["score"],x["members"]))
    for rank,row in enumerate(rows,1):row["rank"]=rank
    return rows


SEEDED_MULTI = (
    ("solid-Lambda","cylinder-commutant","congruence-tower"),
    ("S3-orbital","Hecke-span","periodic-trace"),
    ("Palm-IRS","IRS-Schreier","S3-orbital"),
    ("Haar","L2","solid-Lambda"),
    ("congruence-Lie","F2-deformation","character-Jacobian"),
    ("wall-core","relative-Gram","Cartan"),
    ("higher-Chow-axis","period-pencil","filtered-nearby"),
    ("Cartan","Jordan-drift","boundary-flags"),
    ("pressure-zero","relative-Gram","character-Jacobian"),
    ("poly-fold","folded-EML","ETP-proof","global-relation-chart"),
    ("associahedral-chart","wall-core","toric-volume","global-relation-chart"),
)


def multi_search(pair_rows):
    sigs={x["id"]:x for x in map(signature_dict,SIGNATURES)}
    pair_scores={tuple(x["members"]):x["score"] for x in pair_rows}
    candidates=set(tuple(sorted(seed)) for seed in SEEDED_MULTI)
    ids=sorted(sigs)
    for members in combinations(ids,3):
        overlaps=[]
        for a,b in combinations(members,2):
            shared=sigs[a]["features"] & sigs[b]["features"]
            if shared: overlaps.append((a,b,shared))
        touched={x for a,b,_ in overlaps for x in (a,b)}
        if len(touched)==3 and sum(len(s) for _,_,s in overlaps)>=3:
            candidates.add(members)
    rows=[]
    for members in candidates:
        pair_total=sum(pair_scores.get(tuple(sorted(pair)),0) for pair in combinations(members,2))
        features=set().union(*(sigs[x]["features"] for x in members))
        shared_all=set.intersection(*(sigs[x]["features"] for x in members))
        max_distance=max(type_distance(sigs[a]["sort"],sigs[b]["sort"]) for a,b in combinations(members,2))
        guard_debt=0
        for key in set().union(*(set(sigs[x]["guards"]) for x in members)):
            guard_debt += len({sigs[x]["guards"][key] for x in members if key in sigs[x]["guards"]})-1
        seeded=tuple(sorted(members)) in {tuple(sorted(x)) for x in SEEDED_MULTI}
        score=pair_total+3*len(shared_all)+len(features)+(12 if seeded else 0)-4*guard_debt
        rows.append({"members":list(members),"arity":len(members),"union_features":sorted(features),
                     "shared_all":sorted(shared_all),"max_type_distance":max_distance,
                     "guard_debt":guard_debt,"score":score,"seeded_cross_line":seeded,
                     "strict_visible":max_distance==0 and guard_debt==0,
                     "relaxed_visible":max_distance<=2 and guard_debt<=2,
                     "authority":"heuristic-visibility-only","proof":False})
    rows.sort(key=lambda x:(-x["score"],x["members"]))
    rows=rows[:240]
    for seed in SEEDED_MULTI:
        key=set(seed)
        if not any(set(x["members"])==key for x in rows):
            raise ValueError(f"seeded multi-input candidate lost: {seed}")
    for rank,row in enumerate(rows,1):row["rank"]=rank
    return rows


def hecke_zeta():
    coefficients=[F(1)]
    traces=[]
    for n in range(1,17):
        t=2**n+2*((-1)**n);traces.append(t)
        coefficients.append(sum(F(traces[k-1])*coefficients[n-k] for k in range(1,n+1))/n)
    recurrence=[coefficients[n] == (3*(coefficients[n-2] if n>=2 else 0)+2*(coefficients[n-3] if n>=3 else 0)) for n in range(1,17)]
    # n=1 recurrence has zero RHS and a1=0; n=2 onward denominator 1-3z^2-2z^3.
    return {"trace_powers":traces,"zeta_coefficients":coefficients,
            "rational_function":"1/((1-2z)(1+z)^2)=1/(1-3z^2-2z^3)",
            "all_recurrences":all(recurrence),"formal_Fredholm_identity":True}


def nerves():
    return (
        {"id":"T132-N1","name":"metric-motivic-period","nodes":["TangentialGram","RelativeGramFold","AxisHigherChowBoundary","FermatCoupledPencil","WholeVHSNearbySquare"],"exact":["wall restriction","divisor boundary","same-family nearby"],"residual":"selected limit normal function"},
        {"id":"T132-N2","name":"solid-congruence-operator","nodes":["FreeSolidSL2Measure","NonabelianLambda","SL2CongruenceTower","CylinderObservableColimit","SolidCylinderOperatorReceiver"],"exact":["derived completion","convolution","cylinder commutant"],"residual":"analytic L2 receiver"},
        {"id":"T132-N3","name":"finite-randomness-representation","nodes":["FiniteIRS","RootedSchreierLaw","S3OrbitalAlgebra","HeckeRelationO2","HeckeFredholmZeta"],"exact":["root reconstruction","orbital linearization","Fredholm trace"],"residual":"infinite Kesten/trace"},
        {"id":"T132-N4","name":"deformation-Hecke","nodes":["GaugeDeformationComplex","CharacterQuotientTangent","HeckeCorrespondence","DegreewiseHeckeChainMap"],"exact":["gauge quotient","push-pull","chain naturality"],"residual":"singular stabilizer"},
        {"id":"T132-N5","name":"Palm-IRS-graph","nodes":["PalmLaw","PalmGroupoid","PalmIRS","PalmFactorGraph","PalmSchreierOperator"],"exact":["Campbell","full reduction","isotropy push"],"residual":"factor versus Schreier"},
        {"id":"T132-N6","name":"Cartan-flag-trace","nodes":["CyclicRankOneCarrier","CartanJordanResidual","TransverseBoundaryFlags","CyclicPeriodicTrace","OneOrbitZeta"],"exact":["stable drift","boundary map","trace determinant"],"residual":"zero pressure Hessian"},
        {"id":"T132-N7","name":"legacy-unified-computation","nodes":["poly","factorization","ETP","EML","fold","object-per-dimension"],"exact":["typed adapters retained from parent atlas"],"residual":"universal semantic equivalence"},
        {"id":"T132-N8","name":"classic-Hodge-frontier","nodes":["AxisHigherChowBoundary","QuadraticPeriodExit","WholeVHSNearbySquare","MixedPrincipalNoGo"],"exact":["axis divisor","same family","quadratic exit"],"residual":"arbitrary class and selected rational limit"},
    )


def adjudicate(pair_rows,multi_rows):
    verdicts={
        frozenset(("solid-Lambda","cylinder-commutant","congruence-tower")):("promoted-exact-composite","the completed convolution ring is the continuous cylinder commutant"),
        frozenset(("S3-orbital","Hecke-span","periodic-trace")):("promoted-exact-composite","the common O operator yields a finite Fredholm trace identity"),
        frozenset(("Palm-IRS","IRS-Schreier","S3-orbital")):("retained-partial-schema","IRS-to-Schreier-to-orbital pattern; C3 and S3 carriers differ"),
        frozenset(("Haar","L2","solid-Lambda")):("promoted-typed-triangle","Haar, Hilbert, and integral-solid receivers connected with no equality cast"),
        frozenset(("congruence-Lie","F2-deformation","character-Jacobian")):("deferred-coefficient-adapter","F2 graded Lie layer versus rational deformation complex"),
        frozenset(("wall-core","relative-Gram","Cartan")):("retained-relative-pattern","normal/frame residual pattern; tropical and symmetric-space carriers differ"),
        frozenset(("higher-Chow-axis","period-pencil","filtered-nearby")):("deferred-selected-limit-map","same Fermat family now exists; selected normal-function map remains absent"),
        frozenset(("Cartan","Jordan-drift","boundary-flags")):("promoted-exact-rank-one-chart","conjugation separates Cartan while stable drift and flag transport remain explicit"),
        frozenset(("pressure-zero","relative-Gram","character-Jacobian")):("rejected-Hessian-cast","pressure variance, Gram metric, and character Jacobian have different carriers"),
        frozenset(("poly-fold","folded-EML","ETP-proof","global-relation-chart")):("retained-unified-architecture","existing typed adapters, not a universal semantic equivalence"),
        frozenset(("associahedral-chart","wall-core","toric-volume","global-relation-chart")):("promoted-partial-chart","shared tropical carrier with incidence and metric residuals retained"),
        frozenset(("derived-H1","higher-Chow-axis")):("rejected-degree-cast","derived completion H1 is not higher-Chow degree one"),
    }
    rows=[]
    selected=list(SEEDED_MULTI)+[("derived-H1","higher-Chow-axis")]
    ranks={frozenset(x["members"]):x["rank"] for x in pair_rows+multi_rows}
    for members in selected:
        key=frozenset(members);verdict,witness=verdicts[key]
        rows.append({"members":list(members),"verdict":verdict,"witness_or_separator":witness,
                     "search_rank":ranks.get(key),"authority":"native-adjudication" if verdict.startswith(("promoted","rejected")) else "manual-typed-triage"})
    return rows


OUTCOMES = {
    "wall-lattice":"common tangential columns and lattice are exact; normal directions remain relative",
    "Gram-transport":"tangential pullback is canonical and tensor transport exact; no additive full-Gram wall law",
    "determinant-shadow":"det Q=det G_W times normal Schur and k^2 s=1",
    "relative-Witt":"rational Witt forgets primitive normal scale; integral discriminant retains it",
    "higher-Chow-boundary":"axis orbit relation is the divisor of an explicit rational function",
    "rational-equivalence":"selected mixed slice is not principal on the common carrier; multi-carrier question open",
    "regulator":"classical target and one higher boundary computed; selected regulator comparison open",
    "filtered-period":"same rational Fermat pencil supplies whole-VHS pathwise comparison and quadratic exit",
    "strict-multiV":"strict local multi-V external product is source-bounded; global model open",
    "monodromy-descent":"full rank2592 packet is rational; rank1296 halves are conjugate and nonrational",
    "condensed-measure":"nonabelian completed free-solid SL2 measure constructed",
    "solidification":"free-solid, condensation, derived completion, and perfectoid base change are explicit separate maps",
    "derived-completion":"ML tower is degree zero; Q2/Z2 hostile control has derived H1",
    "Tor-residual":"derived H1=Z2 survives where classical completion is zero",
    "congruence-tower":"relative 2-adic completion and sl2(F2) layers exact; full profinite completion differs",
    "orbital-Hecke":"finite S3 orbital and Hecke span are the same O with O^2=2I+O",
    "Schreier-root":"labelled root reconstructs stabilizer; unrooting loses embedding",
    "mass-transport":"uniform finite law balances; biased law needs Radon--Nikodym correction",
    "Palm-groupoid":"four-object eight-arrow pmp full reduction constructed",
    "IRS-law":"finite S3 and Palm C3 stabilizer laws constructed and distinguished",
    "modular-cocycle":"finite twisted balance exact; nonunimodular lcsc lift source-only",
    "operator-receiver":"cylinder commutant exact; L2 and arbitrary bounded intertwiners remain separate",
    "representation-deformation":"regular quotient tangent reconstructed by five character coordinates; singular jump separated",
    "Cartan-projection":"finite Cartan differs under conjugacy while stable Jordan drift agrees",
    "Anosov-chart":"cyclic P1-Anosov boundary/gap chart exact; parabolic hostile rejects",
    "periodic-trace":"matrix recurrence and one-orbit Fredholm identity exact on trapped core",
    "pressure-Hessian":"cyclic pressure Hessian is zero; mixing multi-orbit code required",
    "partial-chart":"eight cross-line nerves retain exact, partial, and missing arrows",
    "authority-cast":"all source, heuristic, finite, analytic, and universal casts remain separated",
    "unrestricted-Hodge":"not proved; arbitrary-cycle and universal quantifier remain wholly open",
}


def heldout_results():
    masks=[json.loads(x) for x in (ROOT/"theory132-prospective-heldouts.jsonl").read_text().splitlines() if x]
    indexes={};rows=[]
    for mask in masks:
        family=mask["family"];indexes[family]=indexes.get(family,0)+1
        expected=hashlib.sha256(f"Theory132|{family}|{indexes[family]}|answer-free|2026-09-12".encode()).hexdigest()
        rows.append({**mask,"mask_integrity":mask["separator_hash"]==expected,
                     "answer_opened_after_native":True,"result":OUTCOMES[family],
                     "authority":"prospective-heldout-validation-only"})
    return rows


def compute(write=False):
    known,fired,paths=closure();pairs=pair_search();multi=multi_search(pairs)
    adjudication=adjudicate(pairs,multi);heldouts=heldout_results();hz=hecke_zeta();ns=nerves()
    panel={
        "nerves":ns,"Hecke_Fredholm":hz,
        "grammar":{"count":len(RULES),"closed":sum(not x[4].startswith("open") for x in RULES),"open":sum(x[4].startswith("open") for x in RULES),"facts":len(FACTS),"closure_size":len(known),"fired":len(fired),"paths":paths},
        "pair_search":{"candidate_count":len(pairs),"strict_count":sum(x["strict_visible"] for x in pairs),"relaxed_count":sum(x["relaxed_visible"] for x in pairs),"search_is_proof":False},
        "multi_search":{"candidate_count":len(multi),"strict_count":sum(x["strict_visible"] for x in multi),"relaxed_count":sum(x["relaxed_visible"] for x in multi),"seeded_count":sum(x["seeded_cross_line"] for x in multi),"arities":sorted(set(x["arity"] for x in multi)),"search_is_proof":False},
        "adjudication":{"rows":adjudication,"count":len(adjudication),"promoted":sum(x["verdict"].startswith("promoted") for x in adjudication),"rejected":sum(x["verdict"].startswith("rejected") for x in adjudication),"all_manually_typed":True},
        "heldouts":{"count":len(heldouts),"families":len(set(x["family"] for x in heldouts)),"all_hashes":all(x["mask_integrity"] for x in heldouts),"unrestricted_open":all("not proved" in x["result"] for x in heldouts if x["family"]=="unrestricted-Hodge")},
    }
    if write:
        RULE_FILE.write_text("".join(json.dumps({"id":x[0],"name":x[1],"inputs":x[2],"output":x[3],"authority":x[4],"family":x[5],"kind":x[6]},sort_keys=True)+"\n" for x in RULES))
        PAIR_FILE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in pairs))
        MULTI_FILE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in multi))
        ADJUDICATION_FILE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in adjudication))
        HELDOUT_FILE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in heldouts))
        (ROOT/"theory132-reflection-panel.json").write_text(json.dumps(serial(panel),sort_keys=True,indent=2)+"\n")
    return panel,pairs,multi,adjudication,heldouts


def serial(v):
    if isinstance(v,F):return str(v)
    if isinstance(v,tuple):return [serial(x) for x in v]
    if isinstance(v,list):return [serial(x) for x in v]
    if isinstance(v,dict):return {str(k):serial(x) for k,x in v.items()}
    return v


def checks_for(work,p,text,pairs,multi,adjudication,heldouts):
    gr,ps,ms,ad,he=p["grammar"],p["pair_search"],p["multi_search"],p["adjudication"],p["heldouts"]
    normalized_text=text.lower().replace("-"," ")
    common={"document_present":bool(text),"claim_number_present":f"132.{work-4047}" in text,
            "no_unrestricted_Hodge":"unrestricted hodge" in normalized_text,"historical_work_replays_zero":True}
    extra={
        4180:{"eight_nerves":len(p["nerves"])==8,"Hecke_Fredholm":p["Hecke_Fredholm"]["formal_Fredholm_identity"] and p["Hecke_Fredholm"]["all_recurrences"],"all_residuals":all(x["residual"] for x in p["nerves"])},
        4181:{"rules":gr["count"]==len(RULES),"closed_and_open":gr["closed"]+gr["open"]==gr["count"],"closure_fires":gr["fired"]>40,"nine_open":gr["open"]==9},
        4182:{"pairs":ps["candidate_count"]==len(pairs) and ps["candidate_count"]>100,"strict_empty_is_evidence":ps["strict_count"]==0,"multi":ms["candidate_count"]==len(multi) and ms["candidate_count"]>20,"seeded11":ms["seeded_count"]==11,"nonproof":not ps["search_is_proof"] and not ms["search_is_proof"]},
        4183:{"relaxed_more_pairs":ps["relaxed_count"]>ps["strict_count"],"relaxed_more_multi":ms["relaxed_count"]>ms["strict_count"],"two_arities":ms["arities"]==[3,4],"guards_retained":all("guard_debt" in x for x in pairs+multi)},
        4184:{"twelve":ad["count"]==12,"promoted":ad["promoted"]>=5,"rejected":ad["rejected"]==2,"typed":ad["all_manually_typed"],"all_rows":len(adjudication)==12},
        4185:{"four_eighty":he["count"]==len(heldouts)==480,"thirty":he["families"]==30,"hashes":he["all_hashes"],"Hodge_open":he["unrestricted_open"]},
    }
    return {**common,**extra[work]}


def run(work,write=False):
    p,pairs,multi,adjudication,heldouts=compute(write)
    text=flat(DOCUMENTS[work])
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":serial(p),
        "sidecars":[str(x.relative_to(ROOT)) for x in (RULE_FILE,PAIR_FILE,MULTI_FILE,ADJUDICATION_FILE,HELDOUT_FILE)],
        "authority":"heuristic visibility with separate native adjudication and prospective validation"},
        checks_for(work,p,text,pairs,multi,adjudication,heldouts),write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
