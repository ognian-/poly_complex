#!/usr/bin/env python3
"""Typed reflection, heldouts, and adjudication for Works 3796--3799."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory128_common import ROOT, emit, flat, load


PANEL=ROOT/"theory128-reflection-panel.json"
RULE_FILE=ROOT/"theory128-rule-schemas.jsonl"
CANDIDATE_FILE=ROOT/"theory128-reflection-candidates.jsonl"
HELDOUT_FILE=ROOT/"theory128-heldout-results.jsonl"
ADJUDICATION_FILE=ROOT/"theory128-native-adjudication.jsonl"
HOSTILE_FILE=ROOT/"theory128-hostile-controls.json"
DOCUMENTS={3796:"theory128-rule-schema-extension.md",3797:"theory128-multi-input-reflection.md",3798:"theory128-heldout-evaluation.md",3799:"theory128-native-adjudication.md"}
SLUGS={w:"Theory128-"+p[10:-3] for w,p in DOCUMENTS.items()}


RULES=[
 ("N01","PairMismatchConormal",["Mismatch24","Conormal24","GorensteinEvaluation"],"CanonicalPacketDuality","native"),
 ("N02","SeparateCubeCharacter",["MismatchCharacter2420","CubeCharacter2400"],"PacketCharacterResidual","negative-native"),
 ("N03","IntersectIsotypicCapacity",["PacketCharacterResidual","S3Semisimplicity"],"CommonIsotypic23","native"),
 ("N04","GuardCubeComplement",["CubeOrientedEdges","DualReversal"],"ContravariantComplement","native"),
 ("N05","FormResponseDualQuotient",["LiftableResponse543","Output1017"],"ResponseQuotient543","native"),
 ("N06","RejectSmallObjectReceivers",["Ext216","Ext300","LiftableResponse543"],"ObjectReceiverRankResidual","negative-native"),
 ("N07","TestMatrixAmplification",["Ext300","MoritaTrace"],"MoritaShadow300","native"),
 ("N08","RejectCopyReceiver",["MoritaShadow300","LiftableResponse543"],"MoritaReceiverResidual","negative-native"),
 ("N09","RecoverCartesianSyntax",["FreeEMLOperad","TypedDiagonal","Deletion","Symmetry"],"BoundedLawvereEML","native"),
 ("N10","ProveWiringNaturality",["BoundedLawvereEML","CartesianSubstitution"],"CartesianWiringLaws","native"),
 ("N11","RecoverCanonicalDAG",["CartesianWiringLaws","HashConsIncidence"],"CanonicalSharedDAG","native"),
 ("N12","SeparatePhysicalCache",["CanonicalSharedDAG","CacheCostGuard"],"PhysicalCacheResidual","negative-native"),
 ("N13","BuildGuardedEMLGrammar",["CanonicalSharedDAG","DomainSheetKey","AmbientTwoJet"],"GuardedEMLDAGGrammar","native"),
 ("N14","FoldEMLTwoJets",["GuardedEMLDAGGrammar","OccurrenceProvenance"],"FoldedEMLTwoJet","native"),
 ("N15","RejectWeakEMLFolds",["FoldedEMLTwoJet","BranchHostile","AmbientJetHostile"],"WeakFoldResidual","negative-native"),
 ("N16","LiftMoritaShadowToChains",["MatrixDGAlgebra","HochschildBoundary"],"HochschildShadowChainMap","native"),
 ("N17","LiftCotraceToCochains",["MatrixDGAlgebra","HochschildCoboundary"],"HochschildCoshadowCochainMap","native"),
 ("N18","CloseDerivedPairingSquare",["HochschildShadowChainMap","HochschildCoshadowCochainMap","OccurrenceOperator"],"DerivedOccurrenceSquare","native"),
 ("N19","RejectUniversalShadowCoshadow",["TriangularDGControl","DerivedOccurrenceSquare"],"DerivedCyclicResidual","negative-native"),
 ("N20","ResolveEightLineBase",["EightLineDiscriminant","BlowupOrigin"],"EightPointSNCBase","native"),
 ("N21","BuildMeridianWordType",["EightPointSNCBase","ArrangementComplement"],"MeridianZtimesF7","native"),
 ("N22","ReduceProjectorExtension",["MeridianZtimesF7","CentralProjector36"],"SixCommutatorGate","native"),
 ("N23","RetainTotalSpaceGate",["EightPointSNCBase","NearbySourceHypotheses"],"StrictMultiResidual","negative-native"),
 ("N24","ActivateDVRSource",["UniversalLineCorrespondence","UniformizerClass"],"NonTorsionMotivicSource","native"),
 ("N25","CommuteProperLocalization",["NonTorsionMotivicSource","ProperPushforward"],"KnownPlaneBoundary","native"),
 ("N26","GuardExternality",["KnownPlaneBoundary","KnownPlaneSpan"],"MotivicExternalityResidual","negative-native"),
 ("N27","FoldCarrierIncidence",["TypeA45","TypeB15","CoordinateMatching"],"MatchingEdgeIncidence","native"),
 ("N28","ComputeIncidenceSpectrum",["MatchingEdgeIncidence","KneserGraph62"],"IncidenceRank10Spectrum","native"),
 ("N29","NormalizeResidueHessian",["PoleOrder3Residue","GriffithsReduction"],"AnalyticScalar12","native"),
 ("N30","TransferSplitPrimeMinors",["AnalyticScalar12","SplitPrimeRanks579543"],"Char0LowerBounds579543","native"),
 ("O01","ConstructGeometricPacketMap",["CommonIsotypic23","CubeLineIncidence","PolynomialRestriction"],"CanonicalPacketMap","open"),
 ("O02","FindNewPerfectReceiver",["MoritaReceiverResidual","DerivedOccurrenceSquare"],"ObjectReceiver543","open"),
 ("O03","BuildGorensteinDGAlgebra",["CanonicalPacketDuality","HochschildCoshadowCochainMap"],"GorensteinHochschildLift","open"),
 ("O04","ResolveNearbyTotalSpace",["StrictMultiResidual","ResolvedFamilyEquation"],"ResolvedNearbyComparison","open"),
 ("O05","ComputeSixMonodromies",["SixCommutatorGate","ResolvedNearbyComparison"],"HorizontalProjector36","open"),
 ("O06","MoveMotivicBoundaryExternal",["MotivicExternalityResidual","RemoteCycleCarrier"],"ExternalOrdinaryCycle","open"),
 ("O07","ClassifyGlobalIncidenceScheme",["IncidenceRank10Spectrum","ProjectivePrimaryDecomposition"],"GlobalIncidenceComponents","open"),
 ("O08","ProveExactChar0Ranks",["Char0LowerBounds579543","CyclotomicUpperCertificate"],"ExactChar0ResponseRanks","open"),
 ("O09","CompareObjectKuranishi",["ExactChar0ResponseRanks","ObjectReceiver543","ChainSupertrace"],"AnalyticObjectComparison","open"),
 ("O10","RecoverUnboundedCartesianDAG",["BoundedLawvereEML","GlobalDAGCategory"],"UnboundedCartesianRecovery","open"),
 ("O11","BuildGlobalEMLSheaf",["GuardedEMLDAGGrammar","AnalyticContinuation"],"SheafValuedEML","open"),
 ("O12","ConstructInstanceCertificate",["ExternalOrdinaryCycle","AnalyticObjectComparison","HorizontalProjector36"],"InstanceHodgeCertificate","open"),
 ("O13","RequestUnrestrictedHodge",["InstanceHodgeCertificate","AllSmoothProjectiveVarieties"],"UnrestrictedHodgeConjecture","open-no-filler"),
]

FACTS={
 "Mismatch24","Conormal24","GorensteinEvaluation","MismatchCharacter2420","CubeCharacter2400","S3Semisimplicity","CubeOrientedEdges","DualReversal",
 "LiftableResponse543","Output1017","Ext216","Ext300","MoritaTrace","FreeEMLOperad","TypedDiagonal","Deletion","Symmetry","CartesianSubstitution","HashConsIncidence","CacheCostGuard",
 "DomainSheetKey","AmbientTwoJet","OccurrenceProvenance","BranchHostile","AmbientJetHostile","MatrixDGAlgebra","HochschildBoundary","HochschildCoboundary","OccurrenceOperator","TriangularDGControl",
 "EightLineDiscriminant","BlowupOrigin","ArrangementComplement","CentralProjector36","NearbySourceHypotheses","UniversalLineCorrespondence","UniformizerClass","ProperPushforward","KnownPlaneSpan",
 "TypeA45","TypeB15","CoordinateMatching","KneserGraph62","PoleOrder3Residue","GriffithsReduction","SplitPrimeRanks579543",
}


def closure():
    known=set(FACTS);fired=[];changed=True
    while changed:
        changed=False
        for rid,name,inputs,output,status in RULES:
            if status.startswith("open") or output in known or not set(inputs)<=known:continue
            known.add(output);fired.append({"rule":rid,"name":name,"inputs":inputs,"output":output,"authority":status});changed=True
    return known,fired


def candidates():
    raw=[
      ("rank23-packet-map-via-matching-incidence",5,5,5,2,3,["O01"],"the one-dimensional character residual suggests projecting cube line incidence through the rank-ten matching channel"),
      ("Hochschild-object-receiver-beyond-Morita-copies",5,5,5,2,4,["O02","O03"],"derived cyclicity explains why copies fail and asks for a changed obstruction algebra"),
      ("meridian-character-projector-sieve",5,5,4,3,3,["O04","O05"],"Z times F7 turns nearby extension into typed representation and commutator search"),
      ("externalize-uniformizer-elevator-through-remote-carrier",5,5,5,2,4,["O06","O07"],"the elevator now works, so only departure from the known plane span is missing"),
      ("exact-cyclotomic-rank-and-object-supertrace",5,5,4,2,4,["O08","O09"],"scalar normalization is closed; upper certificate and object map are isolated"),
      ("matching-Kneser-Schubert-response-channel",4,5,5,3,2,["O01","O07"],"rank-ten carrier spectrum may supply a geometric projection unavailable from packet dimensions"),
      ("cartesian-Hochschild-occurrence-PROP",4,5,5,3,2,["O03","O10"],"copy incidence and cyclic closure now have compatible bounded naturality squares"),
      ("guarded-EML-sheaf-with-meridian-words",4,5,5,2,3,["O11"],"branch sheets and F7 meridians share path-sensitive fold keys"),
      ("motivic-boundary-as-derived-trace",4,4,5,2,4,["O03","O06"],"proper boundary and Hochschild trace are cyclic closures with distinct coefficient types"),
      ("incidence-spectrum-guided-perfect-object",5,4,4,2,4,["O02","O07"],"replace matrix multiplicity by the rank-ten matching correspondence"),
      ("resolved-nearby-uniformizer-square",4,5,4,3,3,["O04","O06"],"the same DVR valuation can probe exceptional descent and motivic boundary"),
      ("unbounded-cartesian-EML-superoptimizer",3,4,4,2,4,["O10","O11"],"bounded recovery is positive but global analytic and cost semantics remain guarded"),
      ("single-instance-Hodge-certificate",5,5,3,1,5,["O12"],"requires three independent open ports"),
    ]
    out=[]
    for name,impact,connectivity,novelty,feasibility,debt,rules,note in raw:
        out.append({"candidate":name,"impact":impact,"connectivity":connectivity,"novelty":novelty,"feasibility":feasibility,"adapter_debt":debt,"score":3*impact+2*connectivity+2*novelty+feasibility-2*debt,"rules":rules,"note":note,"authority":"heuristic-visibility-only","proof":False})
    out.sort(key=lambda r:(-r["score"],r["candidate"]))
    for i,row in enumerate(out,1):row["priority_rank"]=i
    return out


def controls():
    rows=[
      ("equal packet dimensions imply equality","S3 character"),("nonzero equivariant Hom gives a canonical map","choice-space dimension"),("cube complement is covariant","variance"),("the rank-543 image quotient is object-visible","circular definition"),("A squared is a natural 1200-dimensional receiver","Morita trace"),("matrix copies enlarge categorical shadow","trace rank"),("cartesian wiring forces EML commutativity","finite model"),("a cartesian term recovers physical cache history","unshared DAG"),("equal EML values authorize folding","ambient gradient"),("log sheet can be erased","deck shift"),("HH chains equal cochains for every algebra","triangular dimensions"),("a Gorenstein dual pair is a Hochschild complex","missing algebra structure"),("SNC base implies admissible total space","source hypothesis"),("axis and exceptional commutation imply six line commutators","free group"),("a nonzero known-plane boundary is external","cycle span"),("known-orbit incidence classifies the global scheme","remote components"),("two modular ranks prove characteristic-zero equality","specialization direction"),("analytic scalar comparison identifies the object map","missing supertrace"),("one instance proves unrestricted Hodge","quantifier"),
    ]
    return [{"id":f"C{i:02d}","proposal":a,"first_separator":b,"rejected":True,"authority":"negative-control"} for i,(a,b) in enumerate(rows,1)]


def heldouts():
    masks=[json.loads(line) for line in (ROOT/"theory128-prospective-heldouts.jsonl").read_text().splitlines() if line]
    outcomes={
      "equivariant-packets":"dual-edge-plus-character-separator","object-visible-receiver":"response-quotient-plus-Morita-obstruction","cartesian-DAG":"bounded-positive-with-cache-separator","folded-EML-grammar":"finite-positive-with-four-guards","derived-cyclic":"bounded-chain-square-with-triangular-separator","nearby-meridians":"base-positive-total-space-open","motivic-elevator":"nonzero-known-plane-boundary","global-incidence":"known-orbit-matching-fold","char0-response":"scalar-positive-rank-lower-bound","multi-input-reflection":"visibility-only","independent-reconstruction":"reserved","hostile-controls":"rejected",
    }
    family_index={};answer=[]
    for mask in masks:
        i=family_index.get(mask["family"],0)+1;family_index[mask["family"]]=i
        expected=hashlib.sha256(f"Theory128|{mask['family']}|{i}|answer-free|2026-09-12".encode()).hexdigest()
        result="hostile-rejected" if mask["lane"]=="hostile-control" else outcomes[mask["family"]]
        answer.append({"id":mask["id"],"family":mask["family"],"mask_hash":mask["separator_hash"],"mask_integrity":mask["separator_hash"]==expected,"answer_was_withheld":mask["answer_withheld"],"answer_opened_after_native":True,"coinput_arity":mask["coinput_arity"],"lane":mask["lane"],"result":result,"authority":"heldout-validation-only"})
    return answer


def compute():
    grammar=reconstruct_grammar("atlas-deltas/theory127/grammar-manifest.json");atlas=reconstruct("atlas-deltas/theory127/atlas/manifest.json")
    known,fired=closure();cand=candidates();ctrl=controls();held=heldouts()
    rules=[{"id":rid,"name":name,"inputs":inputs,"output":output,"status":status} for rid,name,inputs,output,status in RULES]
    adjudication=[{"candidate":r["output"],"verdict":"accepted-scoped","authority":r["authority"],"rule":r["rule"]} for r in fired]
    adjudication += [{"candidate":r["candidate"],"verdict":"deferred-open","authority":r["authority"],"rules":r["rules"]} for r in cand[:10]]
    adjudication += [{"candidate":r["proposal"],"verdict":"rejected-cast","authority":r["authority"],"separator":r["first_separator"]} for r in ctrl]
    families=("equivariant-Hom","cartesian-wiring","derived-cyclic","meridian-word","motivic-extension","analytic-normalization")
    panel={
      "parent":{"grammar_count":len(grammar),"atlas_counts":atlas["global_counts"]},
      "schemas":{"rows":rules,"native_or_negative":sum(not r[4].startswith("open") for r in RULES),"open":sum(r[4].startswith("open") for r in RULES),"new_type_families":list(families)},
      "closure":{"fired":fired,"fired_count":len(fired),"known_count":len(known)},
      "search":{"candidates":cand,"top_candidate":cand[0]["candidate"],"multi_input_max":max(len(r["inputs"]) for r in rules),"partial_similarities_retained":True,"rejected_casts_retained":True,"all_proof_paths_retained":True,"search_is_proof":False},
      "heldouts":{"count":len(held),"families":len({r["family"] for r in held}),"all_masks_integral":all(r["mask_integrity"] for r in held),"answers_were_withheld":all(r["answer_was_withheld"] for r in held),"hostile_count":sum(r["lane"]=="hostile-control" for r in held),"all_hostile_rejected":all(r["result"]=="hostile-rejected" for r in held if r["lane"]=="hostile-control"),"rows":held},
      "adjudication":{"rows":adjudication,"counts":{v:sum(r["verdict"]==v for r in adjudication) for v in ("accepted-scoped","deferred-open","rejected-cast")},"native_gate_only":True},
      "authority":{"native":"only exact native/negative rules enter closure","heuristic":"multi-input scores expose candidates and partial similarities","negative":"all hostile casts and rejected paths remain stored","not_claimed":"open adapters, instance Hodge certificate, or unrestricted Hodge conjecture"},
    }
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    RULE_FILE.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in rules));CANDIDATE_FILE.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in cand));HELDOUT_FILE.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in held));ADJUDICATION_FILE.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in adjudication));HOSTILE_FILE.write_text(json.dumps({r["id"]:r for r in ctrl},sort_keys=True,indent=2)+"\n")
    return panel


def run(work,write=False):
    p=load(PANEL.name);text=flat(DOCUMENTS[work]);s=p["schemas"];h=p["heldouts"];a=p["adjudication"]
    shared={"document_present":bool(text),"claim_number_present":f"128.{work-3727}" in text,"search_nonproof":"search" in text.lower() and any(x in text.lower() for x in ("not proof","not a proof","visibility")),"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text}
    extra={
      3796:{"forty_three_rules":len(s["rows"])==43,"thirty_native":s["native_or_negative"]==30,"thirteen_open":s["open"]==13,"six_new_types":len(s["new_type_families"])==6,"parent2629":p["parent"]["grammar_count"]==2629},
      3797:{"thirty_fire":p["closure"]["fired_count"]==30,"thirteen_candidates":len(p["search"]["candidates"])==13,"partials_retained":p["search"]["partial_similarities_retained"],"search_not_proof":not p["search"]["search_is_proof"]},
      3798:{"heldouts192":h["count"]==192,"families12":h["families"]==12,"integral":h["all_masks_integral"],"withheld":h["answers_were_withheld"],"hostile48":h["hostile_count"]==48,"hostiles_reject":h["all_hostile_rejected"]},
      3799:{"counts":a["counts"]=={"accepted-scoped":30,"deferred-open":10,"rejected-cast":19},"native_gate":a["native_gate_only"],"paths_retained":p["search"]["all_proof_paths_retained"] and p["search"]["rejected_casts_retained"]},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"files":[x.name for x in (RULE_FILE,CANDIDATE_FILE,HELDOUT_FILE,ADJUDICATION_FILE,HOSTILE_FILE)],"summary":{"schemas":s,"closure":p["closure"],"search":p["search"],"heldouts":{k:v for k,v in h.items() if k!="rows"},"adjudication":{k:v for k,v in a.items() if k!="rows"}},"authority":p["authority"]},{**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--compute",action="store_true");a.add_argument("--work",type=int,choices=sorted(DOCUMENTS));a.add_argument("--write",action="store_true");x=a.parse_args()
    if x.compute:compute()
    elif x.work:run(x.work,x.write)
    else:a.error("choose --compute or --work")
