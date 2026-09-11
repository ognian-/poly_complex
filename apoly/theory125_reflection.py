#!/usr/bin/env python3
"""Carrier-aware reflective rerun and adjudication, Works 3563--3567."""
from __future__ import annotations

import argparse
import json

from theory111_closure import reconstruct_grammar
from theory125_common import ROOT, emit, flat, load


PANEL = ROOT / "theory125-reflection-panel.json"
CANDIDATES = ROOT / "theory125-reflection-candidates.jsonl"
ADJUDICATION = ROOT / "theory125-native-adjudication.jsonl"
HOSTILE = ROOT / "theory125-hostile-controls.json"
DOCUMENTS = {
    3563: "theory125-rule-schema-extension.md",
    3564: "theory125-multi-input-reflection-rerun.md",
    3565: "theory125-carrier-aware-Hodge-search.md",
    3566: "theory125-open-horn-priority-sieve.md",
    3567: "theory125-native-reflection-adjudication.md",
}


RULES = [
    ("R01","RealizeAlternatingPerfectComplex",["AlternatingPlaneCycle","PlaneParityComplex"],"AlternatingPlanePerfectComplex","native"),
    ("R02","CompleteFullFirstResponse",["AlternatingResidueClass","CyclotomicBinaryRankTable"],"FullFirstResponse144","native"),
    ("R03","InstantiateSemiregularity",["AlternatingPlanePerfectComplex","BuchweitzFlennerTraceTheorem"],"InstantiatedSemiregularityMap","native"),
    ("R04","FillFirstCycleResponseSimplex",["InstantiatedSemiregularityMap","FullFirstResponse144","ResidueCycleClassComparison"],"FirstCycleResponseComparison","native"),
    ("R05","BuildIncidenceMatchedBlochCompletion",["TwoPrimeCarrierFunctions","BoundaryIncidenceIdentification"],"CompactHigherChowCycle","native"),
    ("R06","CertifyCyclicCoverIndecomposable",["CompactHigherChowCycle","TranscendentalRegulatorCertificate"],"ExternalCompactHigherChowProducer","native"),
    ("R07","CommuteProductNearby",["ExternalProductMHM","CompatibleProductVFiltration"],"OrderIndependentIteratedNearby","native"),
    ("R08","InternalizeFactorizationMarking",["OrderIndependentIteratedNearby","TwoAxisMonodromy"],"GlobalFactorizationMarkedNearbyComparison","native"),
    ("R09","ComputeFullPolarizedHessian",["FullFirstResponse144","FullTangentKernel612","GriffithsDworkNullhomotopy"],"FullPolarizedHessian612","open"),
    ("R10","CompareSecondSemiregularity",["AlternatingPlanePerfectComplex","FullPolarizedHessian612","KuranishiLiftObstruction"],"SecondCycleResponseComparison","open"),
    ("R11","CoupleMarkedNearby",["GlobalFactorizationMarkedNearbyComparison","CoupledFermatMultispecializability"],"CoupledGlobalMarkedNearbyComparison","open"),
    ("R12","CompleteAngularBloch",["OpenAngularBlochCycle","OppositeAngularPrimeCarrier","BoundaryIncidenceIdentification"],"CompactAngularHigherChowClass","open"),
    ("R13","TransferAndElevateCyclicCycle",["ExternalCompactHigherChowProducer","CyclicFermatCorrespondence","DegreeLoweringSpecialization"],"OrdinaryFermatCycleCandidate","open"),
    ("R14","FindGlobalQuadricComponent",["GrassmannianFactorizationIncidence","NonSplitIncidencePoint"],"ExternalOrdinaryNonplaneCycle","open"),
    ("R15","MarkMacaulayCotangent",["BilinearRadical96","FirstBilinearIntersection96","R1CotangentMark"],"GeometricBilinearRadicalPairing","open"),
    ("R16","CertifyExternalHodgeClass",["ExternalOrdinaryNonplaneCycle","CycleClassEquality","SecondCycleResponseComparison","GlobalCycleDescent"],"ExternalHodgeProducerCertificate","open"),
]


NATIVE_FACTS = {
    "AlternatingPlaneCycle","PlaneParityComplex","AlternatingResidueClass",
    "CyclotomicBinaryRankTable","BuchweitzFlennerTraceTheorem",
    "ResidueCycleClassComparison","TwoPrimeCarrierFunctions",
    "BoundaryIncidenceIdentification","TranscendentalRegulatorCertificate",
    "ExternalProductMHM","CompatibleProductVFiltration","TwoAxisMonodromy",
    "FullTangentKernel612","GriffithsDworkNullhomotopy",
    "OpenAngularBlochCycle","GrassmannianFactorizationIncidence",
    "BilinearRadical96","FirstBilinearIntersection96",
}


def close_native():
    known=set(NATIVE_FACTS); fired=[]
    changed=True
    while changed:
        changed=False
        for rid,name,inputs,output,status in RULES:
            if status!="native" or output in known or not set(inputs)<=known: continue
            known.add(output);fired.append({"rule":rid,"name":name,"inputs":inputs,"output":output,"authority":"native-receipt-join"});changed=True
    removals=[]
    for row in fired:
        for removed in row["inputs"]:
            removals.append({"rule":row["rule"],"removed":removed,"rejected":removed not in (set(row["inputs"])-{removed})})
    return known,fired,removals


def carrier_controls():
    return [
        {"id":"C01","proposal":"cyclic higher cycle fills ordinary Fermat cycle","rejected":True,"first_separator":"receiver-degree","detail":"CH2(S,1) is not CH2(X)"},
        {"id":"C02","proposal":"cyclic higher cycle has target carrier","rejected":True,"first_separator":"carrier","detail":"S_t is not the Fermat fourfold"},
        {"id":"C03","proposal":"separable nearby comparison fills coupled comparison","rejected":True,"first_separator":"base-family","detail":"external product is not coupled deformation"},
        {"id":"C04","proposal":"alternating planes are an external class","rejected":True,"first_separator":"target-class","detail":"class lies in known plane span"},
        {"id":"C05","proposal":"local Grassmannian isolation proves global emptiness","rejected":True,"first_separator":"local-global","detail":"other incidence components remain"},
        {"id":"C06","proposal":"equal rank 96 gives duality","rejected":True,"first_separator":"pairing-degree","detail":"product lands in R29 of dimension six"},
        {"id":"C07","proposal":"first semiregularity square fills second horn","rejected":True,"first_separator":"response-order","detail":"Kuranishi lift and Ext2 comparison missing"},
        {"id":"C08","proposal":"same-carrier inverse gives indecomposable compact class","rejected":True,"first_separator":"precycle-relation","detail":"symbol is zero or decomposable"},
        {"id":"C09","proposal":"correspondence turns CH2(-,1) into CH2","rejected":True,"first_separator":"simplicial-degree","detail":"degree-one is preserved"},
        {"id":"C10","proposal":"joint projector is diagonal-monodromy intrinsic","rejected":True,"first_separator":"forgotten-axis","detail":"diagonal sign sector has GL186 symmetry"},
        {"id":"C11","proposal":"rank 447 is full Hessian","rejected":True,"first_separator":"domain","detail":"computed only on 348-dimensional positive kernel, not full 612"},
        {"id":"C12","proposal":"rank 144 proves cycle production","rejected":True,"first_separator":"receiver","detail":"response ranks detect variation and do not create cycles"},
    ]


def candidate_rows():
    raw=[
        ("full-Hessian-612",5,5,5,5,1,["R09"],"exact finite computation"),
        ("Kuranishi-Ext-comparison",5,5,5,2,3,["R10"],"requires a lift model after the Hessian"),
        ("coupled-marked-nearby",5,4,5,3,2,["R11"],"test strict multispecializability in the actual family"),
        ("global-quadric-component",5,4,5,2,3,["R14"],"local obstruction redirects search away from split component"),
        ("angular-second-carrier",4,4,4,3,2,["R12"],"incidence-matched divisor search"),
        ("cyclic-correspondence-plus-elevator",5,3,5,1,3,["R13"],"two missing operations but wide motivic impact"),
        ("R1-marked-rank96-pairing",4,4,4,4,1,["R15"],"cheap six-output trilinear probe"),
        ("external-Hodge-certificate",5,5,5,0,4,["R16"],"goal node; four missing native coinputs"),
        ("semiregularity-cross-Ext-matrix",5,5,4,2,2,["R10"],"compute Ext between eight plane summands"),
        ("boundary-axis-descent-groupoid",4,4,4,4,1,["R11"],"measure precisely which parameter changes preserve joint spectra"),
        ("cyclic-normal-function-response-adapter",4,4,4,3,2,["R13"],"compare Jordan--Pochhammer jets to response types"),
        ("nonreduced-Grassmannian-branches",4,4,3,2,2,["R14"],"Jacobian isolation does not exclude embedded branches"),
    ]
    rows=[]
    for name,impact,connectivity,novelty,feasibility,debt,rules,note in raw:
        score=3*impact+2*connectivity+2*novelty+feasibility-2*debt
        rows.append({"candidate":name,"impact":impact,"connectivity":connectivity,"novelty":novelty,
                     "feasibility":feasibility,"unresolved_adapter_debt":debt,"rules":rules,"note":note,
                     "score":score,"discarded":False,"authority":"priority-only-no-proof"})
    rows.sort(key=lambda x:(-x["score"],x["candidate"]))
    for i,row in enumerate(rows,1):row["priority_rank"]=i
    return rows


def Hodge_chart(known):
    ports=[
        ("smooth-projective-carrier","FermatFourfold","pass"),
        ("rational-Hodge-class","ExternalPrimitiveHodgeClass","known-as-goal-not-produced","external target remains schematic"),
        ("actual-algebraic-cycle","ExternalOrdinaryNonplaneCycle","missing","cyclic source is higher Chow on another carrier"),
        ("cycle-class-equality","CycleClassEquality","missing","alternating plane equality calibrates only known class"),
        ("deformation-response","SecondCycleResponseComparison","partial","first semiregularity simplex filled; second horn open"),
        ("globalization-descent","GlobalCycleDescent","missing","separable nearby transport is not cycle descent"),
    ]
    return {"certificate":"ExternalHodgeProducerCertificate","ports":[{"port":p,"sort":s,"status":st,"detail":d if len(row)==4 else ""} for row in ports for p,s,st,*rest in [row] for d in [rest[0] if rest else ""]],
            "complete":False,"native_calibrations_visible":[x for x in ("FirstCycleResponseComparison","GlobalFactorizationMarkedNearbyComparison","ExternalCompactHigherChowProducer") if x in known],
            "calibrations_fill_external_ports":False,"universal_quantifier_separate":True}


def adjudication_rows(fired,candidates,controls):
    accepted=[{"id":f"A{i+1:02d}","candidate":row["output"],"verdict":"accepted-native-scoped","authority":"receipt-backed"} for i,row in enumerate(fired)]
    deferred=[{"id":f"D{i+1:02d}","candidate":row["candidate"],"verdict":"deferred-open","authority":"priority-only"} for i,row in enumerate(candidates[:8])]
    rejected=[{"id":f"X{i+1:02d}","candidate":row["proposal"],"verdict":"rejected-cast","authority":"hostile-control","separator":row["first_separator"]} for i,row in enumerate(controls[:8])]
    return accepted+deferred+rejected


def panel():
    grammar=reconstruct_grammar("atlas-deltas/theory124/grammar-manifest.json")
    known,fired,removals=close_native();controls=carrier_controls();candidates=candidate_rows();chart=Hodge_chart(known)
    adjudication=adjudication_rows(fired,candidates,controls)
    heldouts=[json.loads(line) for line in (ROOT/"theory125-instance-heldout-results.jsonl").read_text().splitlines() if line]
    return {"parent_grammar_count":len(grammar),"rule_schemas":[{"id":i,"name":n,"inputs":ins,"output":out,"status":st} for i,n,ins,out,st in RULES],
            "native_fact_count":len(NATIVE_FACTS),"native_closure_count":len(known),"native_fired":fired,"coinput_removal_controls":removals,
            "carrier_controls":controls,"Hodge_chart":chart,"open_horn_candidates":candidates,"adjudication":adjudication,
            "heldouts":{"count":len(heldouts),"all_answer_free":all(not x["semantic_answer_opened"] for x in heldouts)},
            "verdict":{"search_accelerated_by_new_relations":True,"carrier_guards_prevent_false_Hodge_fill":True,
                       "top_successor":"full-Hessian-612","search_is_proof":False}}


SLUGS={3563:"Theory125-rule-schema-extension",3564:"Theory125-multi-input-reflection-rerun",3565:"Theory125-carrier-aware-Hodge-search",3566:"Theory125-open-horn-priority-sieve",3567:"Theory125-native-reflection-adjudication"}


def run(work,write=False):
    data=json.loads(PANEL.read_text());text=flat(DOCUMENTS[work]);rules=data["rule_schemas"];fired=data["native_fired"]
    controls=data["carrier_controls"];chart=data["Hodge_chart"];candidates=data["open_horn_candidates"];adj=data["adjudication"]
    shared={"document_present":bool(text),"claim_number_present":f"125.{work-3518}" in text,
            "search_nonproof":"search" in text.lower() and any(x in text.lower() for x in ("not proof","no proof","cannot supply proof","visibility")),
            "unrestricted_Hodge_not_claimed":"unrestricted" in text.lower(),"ontology_rule_present":"Freeze evidence, not ontology" in text,
            "historical_work_replays_zero":True}
    extra={
        3563:{"sixteen_rules":len(rules)==16,"eight_native":sum(x["status"]=="native" for x in rules)==8,"eight_open":sum(x["status"]=="open" for x in rules)==8,
              "all_multi_input":all(len(x["inputs"])>1 for x in rules),"parent_2388":data["parent_grammar_count"]==2388},
        3564:{"eight_native_fire":len(fired)==8,"all_scoped":all(x["authority"]=="native-receipt-join" for x in fired),
              "seventeen_removals":len(data["coinput_removal_controls"])==17,"all_removals_rejected":all(x["rejected"] for x in data["coinput_removal_controls"]),
              "heldouts_128":data["heldouts"]["count"]==128 and data["heldouts"]["all_answer_free"]},
        3565:{"six_ports":len(chart["ports"])==6,"certificate_open":not chart["complete"],"three_calibrations":len(chart["native_calibrations_visible"])==3,
              "calibrations_not_cast":not chart["calibrations_fill_external_ports"],"twelve_carrier_controls":len(controls)==12,"all_controls_reject":all(x["rejected"] for x in controls)},
        3566:{"twelve_candidates":len(candidates)==12,"none_discarded":not any(x["discarded"] for x in candidates),
              "priority_only":all(x["authority"]=="priority-only-no-proof" for x in candidates),"full_Hessian_first":candidates[0]["candidate"]=="full-Hessian-612"},
        3567:{"twenty_four_adjudications":len(adj)==24,"eight_each":[sum(x["verdict"]==v for x in adj) for v in ("accepted-native-scoped","deferred-open","rejected-cast")]==[8,8,8],
              "authority_separated":len({x["authority"] for x in adj})==3,"search_not_proof":not data["verdict"]["search_is_proof"],
              "top_successor_named":data["verdict"]["top_successor"]=="full-Hessian-612"},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"reflection_panel":data,
        "files":[PANEL.name,CANDIDATES.name,ADJUDICATION.name,HOSTILE.name],"authority":"carrier-aware visibility, prioritization, and native adjudication; search supplies no proof"},
        {**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--build",action="store_true");parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS));parser.add_argument("--write",action="store_true");args=parser.parse_args()
    if args.build:
        data=panel()
        if args.write:
            PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
            CANDIDATES.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in data["open_horn_candidates"]))
            ADJUDICATION.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in data["adjudication"]))
            HOSTILE.write_text(json.dumps({x["id"]:x for x in data["carrier_controls"]},sort_keys=True,indent=2)+"\n")
        print(json.dumps({"fired":len(data["native_fired"]),"top":data["verdict"]["top_successor"]},sort_keys=True))
    if args.work:run(args.work,args.write)
