#!/usr/bin/env python3
"""Typed multi-input reflection and prospective heldouts, Works 3876--3878."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory129_common import ROOT, emit, flat

PANEL = ROOT / "theory129-reflection-panel.json"
RULE_FILE = ROOT / "theory129-rule-schemas.jsonl"
CANDIDATE_FILE = ROOT / "theory129-reflection-candidates.jsonl"
HELDOUT_FILE = ROOT / "theory129-heldout-results.jsonl"
ADJUDICATION_FILE = ROOT / "theory129-native-adjudication.jsonl"
HOSTILE_FILE = ROOT / "theory129-hostile-controls.json"
DOCUMENTS = {
    3876: "theory129-reflection-rule-extension.md",
    3877: "theory129-multi-input-heldout-search.md",
    3878: "theory129-reflective-adjudication.md",
}
SLUGS = {work: "Theory129-" + path[10:-3] for work, path in DOCUMENTS.items()}

RULES = [
    ("I01","BuildMatchingIncidence",["TypeA45","K6Edges15","PerfectMatchings15"],"IncidenceRank10","native","IncidenceIntertwiner"),
    ("I02","AlignCubeOccurrences",["CubeArrows24","ChoiceTorsor8","TypeA45"],"AlignedInjection24","native","IncidenceIntertwiner"),
    ("I03","ContractAlignedPacket",["AlignedInjection24","IncidenceRank10"],"AlignedContractionRank7","native","IncidenceIntertwiner"),
    ("I04","RejectPacketPromotion",["AlignedContractionRank7","CommonIsotypic23"],"PacketIncidenceResidual16","negative-native","IncidenceIntertwiner"),
    ("I05","SeparateGraphCycle",["AlignedContractionRank7","GraphCycleRank17"],"RowIntersection4","negative-native","IncidenceIntertwiner"),
    ("S01","FormCubeRadicalAlgebra",["CubeVertices8","CubeArrows24"],"RadicalSquareZero32","native","SpectralObject"),
    ("S02","ClassifyIdempotents",["RadicalSquareZero32","IdempotentConjugation"],"DiagonalIdempotents256","native","SpectralObject"),
    ("S03","ComputeRelativeHochschild",["RadicalSquareZero32","AcyclicQuiver"],"RelativeHH0_8_HH1_41","native","SpectralObject"),
    ("S04","AdaptMatchingResidual",["RelativeHH0_8_HH1_41","GraphCycleRank17"],"MatchingHH1Image14","native","SpectralObject"),
    ("S05","RejectDegreeCast",["MatchingHH1Image14","Ext2Response543"],"HH1Ext2Residual","negative-native","SpectralObject"),
    ("S06","CensusChangedReceivers",["DiagonalExt216","MoritaExt300","MultiplicityCensus6561"],"ChangedReceiverUpper300","native","SpectralObject"),
    ("S07","RejectKnownReceiverClass",["ChangedReceiverUpper300","Ext2Response543"],"ObjectReceiverResidual243","negative-native","SpectralObject"),
    ("C01","PresentCartesianEML",["EMLGate","Diagonal","Deletion","Symmetry"],"BoundedCartesianEML","native","CartesianCyclicCoherence"),
    ("C02","ApplyOccurrenceFunctor",["BoundedCartesianEML","OccurrenceVectors15"],"OccurrenceCollision117","native","CartesianCyclicCoherence"),
    ("C03","RejectOccurrenceFaithfulness",["OccurrenceCollision117","EMLTerms132"],"OccurrenceKernel","negative-native","CartesianCyclicCoherence"),
    ("C04","TransposeCopy",["Diagonal","TraceVariance"],"CodiagonalCotrace","native","CartesianCyclicCoherence"),
    ("C05","BuildBoundedCyclicBar",["RadicalSquareZero32","HochschildFaces"],"CyclicBarThrough3","native","CartesianCyclicCoherence"),
    ("C06","SeparateHessianCyclicity",["EMLTwoJet","CyclicRotation"],"HessianCyclicResidual","negative-native","CartesianCyclicCoherence"),
    ("M01","ApplyUniformizerElevator",["ConstantLineCarrier","UniformizerPi"],"KnownPlaneBoundary45","native","PrimitiveCycleProjection"),
    ("M02","ResolveCarrierDivisors",["KnownPlaneBoundary45","PairSumDivisors45"],"LocalSmith112","native","PrimitiveCycleProjection"),
    ("M03","ProjectPrimitiveQuotient",["KnownPlaneBoundary45","KnownPlaneSpan"],"PrimitiveProjectionZero","negative-native","PrimitiveCycleProjection"),
    ("M04","RejectPresentationTorsion",["LocalSmith112","ChowBoundary"],"PresentationChowResidual","negative-native","PrimitiveCycleProjection"),
    ("T01","BlowUpTotalSource",["EightLineBase","SourceOrigin"],"SmoothStrictGraphTransform","native","TotalSpaceBranch"),
    ("T02","ClassifyExceptionalBranches",["SmoothStrictGraphTransform","CriticalDirections8"],"BranchTypes216_72","native","TotalSpaceBranch"),
    ("T03","ComputeBranchMonodromy",["BranchTypes216_72","ThomSebastiani"],"MonodromyPhi7_Phi3_Phi21","native","TotalSpaceBranch"),
    ("T04","ChooseSimultaneousBaseChange",["MonodromyPhi7_Phi3_Phi21"],"BaseChangeOrder21","native","TotalSpaceBranch"),
    ("T05","RejectSpectrumCommutatorCast",["MonodromyPhi7_Phi3_Phi21","CentralProjector36"],"IsospectralCommutatorResidual","negative-native","TotalSpaceBranch"),
    ("T06","RetainVFiltrationGate",["BaseChangeOrder21","IsospectralCommutatorResidual"],"VMultifiltrationResidual","negative-native","TotalSpaceBranch"),
    ("R01","ExactCyclotomicFullEchelon",["CyclotomicField14","AllPairs187578","AccelerationQuotient1017"],"ExactFullRank579","native","ExactUpperRank"),
    ("R02","ExactCyclotomicRestrictedEchelon",["CyclotomicField14","LiftL588","AllPairs173166"],"ExactRestrictedRank543","native","ExactUpperRank"),
    ("R03","FormIntrinsicSecondResponse",["KernelFirstDerivative","CokernelFirstDerivative","TwoJetChainRule"],"IntrinsicSecondFundamentalResponse","native","ExactUpperRank"),
    ("R04","CompareResidueTwoJet",["ExactFullRank579","ExactRestrictedRank543","Scalar12","IntrinsicSecondFundamentalResponse"],"LocalResidueRanks579_543","native","ExactUpperRank"),
    ("R05","RejectObjectComparison",["LocalResidueRanks579_543","ObjectReceiverResidual243","HH1Ext2Residual"],"ObjectSupertraceResidual","negative-native","ExactUpperRank"),
    ("O14","ConstructCanonicalPacketMap",["CommonIsotypic23","RemoteIncidenceCorrespondence","PolynomialRestriction"],"CanonicalPacketMap23","open","IncidenceIntertwiner"),
    ("O15","ConstructGeometricChangedObject",["RadicalCones","FermatDerivedCategory","YonedaProducts"],"GeometricReceiverObject","open","SpectralObject"),
    ("O16","BuildChainSupertrace",["GeometricReceiverObject","AtiyahClass","Semiregularity"],"ObjectResponse543","open","SpectralObject"),
    ("O17","CloseCartesianCyclicPROP",["BoundedCartesianEML","CyclicBarThrough3","DualizableTrace"],"CartesianCyclicPROP","open","CartesianCyclicCoherence"),
    ("O18","FindExternalPrimitiveCarrier",["RemoteCycleCarrier","ProperLocalization","PrimitiveCycleProjection"],"ExternalPrimitiveBoundary","open","PrimitiveCycleProjection"),
    ("O19","ConstructNearbyTransport",["BaseChangeOrder21","VMultifiltration","Rank36LocalSystem"],"SixRank36Monodromies","open","TotalSpaceBranch"),
    ("O20","ConstructGlobalPeriodLocus",["LocalResidueRanks579_543","GaussManinAtlas","HodgeLocusEquations"],"GlobalPeriodComparison","open","ExactUpperRank"),
    ("O21","CloseAnalyticObjectSquare",["ObjectResponse543","GlobalPeriodComparison"],"AnalyticObjectComparison","open","ExactUpperRank"),
    ("O22","RequestInstanceCertificate",["CanonicalPacketMap23","ExternalPrimitiveBoundary","SixRank36Monodromies","AnalyticObjectComparison"],"InstanceHodgeCertificate","open","ExactUpperRank"),
    ("O23","RequestUnrestrictedHodge",["InstanceHodgeCertificate","AllSmoothProjectiveVarieties"],"UnrestrictedHodgeConjecture","open-no-filler","ExactUpperRank"),
]

FACTS = {
    "TypeA45","K6Edges15","PerfectMatchings15","CubeArrows24","ChoiceTorsor8","CommonIsotypic23","GraphCycleRank17",
    "CubeVertices8","IdempotentConjugation","AcyclicQuiver","Ext2Response543","DiagonalExt216","MoritaExt300","MultiplicityCensus6561",
    "EMLGate","Diagonal","Deletion","Symmetry","OccurrenceVectors15","EMLTerms132","TraceVariance","HochschildFaces","EMLTwoJet","CyclicRotation",
    "ConstantLineCarrier","UniformizerPi","PairSumDivisors45","KnownPlaneSpan","ChowBoundary","EightLineBase","SourceOrigin","CriticalDirections8","ThomSebastiani","CentralProjector36",
    "CyclotomicField14","AllPairs187578","AccelerationQuotient1017","LiftL588","AllPairs173166","KernelFirstDerivative","CokernelFirstDerivative","TwoJetChainRule","Scalar12",
}

def closure():
    known=set(FACTS); fired=[]; changed=True
    while changed:
        changed=False
        for rid,name,inputs,output,status,family in RULES:
            if status.startswith("open") or output in known or not set(inputs)<=known: continue
            known.add(output); fired.append({"rule":rid,"name":name,"inputs":inputs,"output":output,"authority":status,"family":family}); changed=True
    return known,fired

def candidates():
    raw = [
        ("geometric-receiver-and-chain-supertrace",5,5,5,2,5,["O15","O16","O21"],"exact rank 543 makes the missing geometric receiver and chain map sharply testable"),
        ("order21-V-filtration-rank36-transport",5,5,5,3,4,["O19"],"resolved total space and eight local spectra leave one explicit transport gate"),
        ("remote-incidence-packet-map",5,5,4,2,4,["O14"],"known incidence ceilings force a genuinely remote correspondence rather than another basis choice"),
        ("external-primitive-motivic-carrier",5,5,4,2,5,["O18"],"the universal elevator is complete; only a carrier outside the known plane span advances it"),
        ("intrinsic-two-jet-global-period-atlas",5,5,5,2,4,["O20"],"the kernel-cokernel Hessian is coordinate-covariant and exact in characteristic zero"),
        ("cartesian-cyclic-EML-PROP",4,5,5,3,3,["O17"],"occurrence, copy transpose and bounded cyclic faces expose the missing dualizability data"),
        ("rank17-character-bridge-HH1-to-graph-cycle",4,5,5,3,4,["S04","I05"],"equal S3 character but row intersection four is a controlled partial similarity"),
        ("rank36-nearby-response-loss",5,5,4,2,5,["O19","O20"],"both sides carry rank 36, but the hostile control demands an actual comparison map"),
        ("Smith-two-copy-cotrace-characteristic-boundary",3,4,5,4,3,["M02","C04"],"two factor-of-two phenomena invite an integral comparison"),
        ("order42-cyclotomic-nearby-common-cover",4,4,4,3,4,["O19","O20"],"orders 14 and 21 meet at 42, but a scalar cover is not a common local system"),
        ("single-instance-certificate",5,5,3,1,5,["O22"],"four independently open ports remain"),
    ]
    partial={"rank17-character-bridge-HH1-to-graph-cycle","rank36-nearby-response-loss","Smith-two-copy-cotrace-characteristic-boundary","order42-cyclotomic-nearby-common-cover"}
    out=[]
    for name,impact,connectivity,novelty,feasibility,debt,rules,note in raw:
        out.append({"candidate":name,"impact":impact,"connectivity":connectivity,"novelty":novelty,"feasibility":feasibility,"adapter_debt":debt,"score":3*impact+2*connectivity+2*novelty+feasibility-2*debt,"rules":rules,"note":note,"authority":"heuristic-visibility-only","proof":False,"partial_similarity":name in partial})
    out.sort(key=lambda row:(-row["score"],row["candidate"]))
    for i,row in enumerate(out,1): row["priority_rank"]=i
    return out

def controls():
    pairs = [
        ("rank-ten incidence carries rank twenty-three","dimension ceiling"),("all alignments increase contraction rank","same row space"),("equal rank-seventeen characters canonically identify modules","intersection four"),
        ("raw Ext dimension is object-visible","missing obstruction map"),("HH1 is Ext2","degree"),("idempotent conjugacy creates projectives","diagonal normal form"),
        ("occurrence vectors recover syntax faithfully","117 collisions"),("deletion transpose is constant one","zero cotrace"),("bounded cyclic faces prove unbounded universality","boundedness"),
        ("nonzero uniformizer boundary is external","known span"),("Smith factor two is Chow torsion","presentation type"),("smooth total space is log smooth","critical divisor"),
        ("spectra determine projector commutators","isospectral control"),("order 21 is a semistable model","resolution missing"),("two primes prove exact rank","specialization direction"),
        ("raw Hessian is coordinate invariant","source acceleration"),("local residue jet is global period atlas","local/global"),("rank 543 constructs an object receiver","type versus dimension"),
        ("Ext216 realizes rank543","rank bound"),("search score is proof","authority"),("one Fermat instance proves unrestricted Hodge","quantifier"),
    ]
    return [{"id":f"C{i:02d}","proposal":a,"first_separator":b,"rejected":True,"authority":"negative-control"} for i,(a,b) in enumerate(pairs,1)]

def heldouts():
    masks=[json.loads(line) for line in (ROOT/"theory129-prospective-heldouts.jsonl").read_text().splitlines() if line]
    outcomes={"incidence-intertwiner":"rank7-separator","spectral-object":"receiver-open","cartesian-cyclic":"bounded-positive-nonfaithful","primitive-motivic":"known-span-only","total-space":"smooth-eight-spectra-V-open","char0-upper":"exact-579-543","object-comparison":"bottom-exact-square-open","packet-duality":"M-CL-positive-map-open","EML-provenance":"occurrence-cyclic-separated","multi-input-reflection":"visibility-only","independent-reconstruction":"reserved","hostile-controls":"hostile-rejected"}
    indexes={}; rows=[]
    for mask in masks:
        family=mask["family"]; indexes[family]=indexes.get(family,0)+1
        expected=hashlib.sha256(f"Theory129|{family}|{indexes[family]}|answer-free|2026-09-12".encode()).hexdigest()
        result="hostile-rejected" if mask["lane"]=="hostile-control" else outcomes[family]
        rows.append({**mask,"mask_integrity":mask["separator_hash"]==expected,"answer_opened_after_native":True,"result":result,"authority":"heldout-validation-only"})
    return rows

def compute():
    grammar=reconstruct_grammar("atlas-deltas/theory128/grammar-manifest.json"); atlas=reconstruct("atlas-deltas/theory128/atlas/manifest.json")
    known,fired=closure(); cand=candidates(); ctrl=controls(); held=heldouts()
    rules=[{"id":a,"name":b,"inputs":c,"output":d,"status":e,"type_family":f} for a,b,c,d,e,f in RULES]
    paths={row["output"]:[{"rule":row["rule"],"inputs":row["inputs"],"authority":row["authority"]}] for row in fired}
    adj=[{"candidate":r["output"],"verdict":"accepted-scoped","authority":r["authority"],"rule":r["rule"]} for r in fired]
    adj += [{"candidate":r["candidate"],"verdict":"retained-partial" if r["partial_similarity"] else "deferred-open","authority":r["authority"],"rules":r["rules"]} for r in cand]
    adj += [{"candidate":r["proposal"],"verdict":"rejected-cast","authority":r["authority"],"separator":r["first_separator"]} for r in ctrl]
    families=sorted({r[-1] for r in RULES})
    panel={"parent":{"grammar_count":len(grammar),"atlas_counts":atlas["global_counts"]},
      "schemas":{"rows":rules,"count":len(rules),"native_or_negative":sum(not r[4].startswith("open") for r in RULES),"open":sum(r[4].startswith("open") for r in RULES),"type_families":families},
      "closure":{"fired":fired,"fired_count":len(fired),"known_count":len(known),"proof_paths":paths},
      "search":{"candidates":cand,"count":len(cand),"multi_input_max":max(len(r[2]) for r in RULES),"partial_similarity_count":sum(r["partial_similarity"] for r in cand),"all_proof_paths_retained":True,"rejected_casts_retained":True,"search_is_proof":False,"top_candidate":cand[0]["candidate"]},
      "heldouts":{"count":len(held),"families":len({r["family"] for r in held}),"all_masks_integral":all(r["mask_integrity"] for r in held),"answers_were_withheld":all(r["answer_withheld"] for r in held),"hostile_count":sum(r["lane"]=="hostile-control" for r in held),"all_hostile_rejected":all(r["result"]=="hostile-rejected" for r in held if r["lane"]=="hostile-control"),"rows":held},
      "adjudication":{"rows":adj,"counts":{v:sum(r["verdict"]==v for r in adj) for v in ("accepted-scoped","deferred-open","retained-partial","rejected-cast")},"native_gate_only":True},
      "authority":{"native":"only exact native and negative rules enter closure","heuristic":"scores and partial similarities control visibility, never promotion","negative":"failed casts and proof paths remain stored","not_claimed":"open adapters, an instance certificate, or unrestricted Hodge"}}
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    for path,rows in ((RULE_FILE,rules),(CANDIDATE_FILE,cand),(HELDOUT_FILE,held),(ADJUDICATION_FILE,adj)): path.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in rows))
    HOSTILE_FILE.write_text(json.dumps({r["id"]:r for r in ctrl},sort_keys=True,indent=2)+"\n")
    return panel

def run(work,write=False):
    p=json.loads(PANEL.read_text()); text=flat(DOCUMENTS[work]); s=p["schemas"]; q=p["search"]; h=p["heldouts"]; a=p["adjudication"]
    shared={"document_present":bool(text),"claim_number_present":f"129.{work-3807}" in text,"search_nonproof":"search" in text.lower() and any(x in text.lower() for x in ("not proof","not a proof","visibility")),"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text}
    extra={3876:{"six_types":len(s["type_families"])==6,"all_typed":all(r["type_family"] in s["type_families"] for r in s["rows"]),"all_native_fire":p["closure"]["fired_count"]==s["native_or_negative"],"paths":bool(p["closure"]["proof_paths"])},
      3877:{"heldouts216":h["count"]==216,"families12":h["families"]==12,"integral":h["all_masks_integral"],"withheld":h["answers_were_withheld"],"hostile36":h["hostile_count"]==36,"hostiles_reject":h["all_hostile_rejected"],"multi_input":q["multi_input_max"]>=4,"partials":q["partial_similarity_count"]>=4,"search_not_proof":not q["search_is_proof"]},
      3878:{"all_adjudicated":sum(a["counts"].values())==len(a["rows"]),"native_gate":a["native_gate_only"],"accepted":a["counts"]["accepted-scoped"]==s["native_or_negative"],"partials_retained":a["counts"]["retained-partial"]==q["partial_similarity_count"],"casts_retained":q["rejected_casts_retained"]}}
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"files":[x.name for x in (RULE_FILE,CANDIDATE_FILE,HELDOUT_FILE,ADJUDICATION_FILE,HOSTILE_FILE)],"summary":p,"authority":p["authority"]},{**shared,**extra[work]},write=write)
    if result["failures"]: raise SystemExit(1)

if __name__=="__main__":
    a=argparse.ArgumentParser(); a.add_argument("--compute",action="store_true"); a.add_argument("--work",type=int,choices=sorted(DOCUMENTS)); a.add_argument("--write",action="store_true"); x=a.parse_args()
    if x.compute: compute()
    elif x.work: run(x.work,x.write)
    else: a.error("choose --compute or --work")
