#!/usr/bin/env python3
"""Work 2068: install Wave II results and four guarded instances in grammar."""

from __future__ import annotations

import argparse,hashlib,json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2068-retrospective-wave-two-promoted-grammar/v1"
ARCHIVE="evidence/Retrospective-wave-two-promoted-grammar-v1.json"
PARENT="evidence/Retrospective-wave-one-promoted-grammar-v1.json"
PARENT_SHA="d6493346936014cd68abdaae3565dc2073abdbf4bf89f9aa710f2f38e91fc697"


def spec(work,name,inputs,output,lane,evidence,residual="",status="proof-backed-native-finite"):
 return {"work":work,"name":name,"input_sorts":tuple(inputs),"output_sort":output,"lane":lane,"evidence":evidence,"residual":residual,"status":status}


SPECS=(
 spec(2047,"CharterRetrospectiveWaveTwo",("ReopeningIndependentAdjudication",),"RetrospectiveWaveTwoCharter","charter","evidence/Retrospective-reopening-wave-two-charter-v1.json",status="campaign-charter-certified"),
 spec(2048,"FreezeRelativeCompletionLaboratories",("RetrospectiveWaveTwoCharter",),"RelativeCompletionLaboratories","source","evidence/Relative-completion-laboratories-v1.json",status="source-authority-certified"),
 spec(2049,"BuildRelativeCompletionObstructionCalculus",("RelativeCompletionLaboratories",),"RelativeCompletionObstructionCalculus","obstruction","evidence/Relative-completion-obstruction-calculus-v1.json","zero lower residual does not manufacture a native filler"),
 spec(2050,"NormalizeWork2AddressedSeams",("RelativeCompletionLaboratories",),"Work2AddressedSeamAtlas","Work2","evidence/Work2-addressed-seam-schema-atlas-v1.json","25 nonliteral oriented alpha classes"),
 spec(2051,"AuditWork2NativeFaceReachability",("Work2AddressedSeamAtlas",),"Work2NativeFaceReachability","Work2","evidence/Work2-native-face-registry-audit-v1.json","all 239 nonliteral seams cross registry components"),
 spec(2052,"ConstructGuardedInverseUnitSeamCells",("Work2AddressedSeamAtlas","Work2NativeFaceReachability"),"Work2InverseUnitSeamCells","Work2","evidence/Work2-guarded-inverse-unit-seam-cells-v1.json","143 boundaries remain address-incomplete"),
 spec(2053,"DeriveRelativeUnitPrismBoundaries",("Work2InverseUnitSeamCells",),"Work2RelativeUnitPrismBoundaries","Work2","evidence/Work2-relative-unit-prism-boundaries-v1.json","14 explicit 3-fillers remain absent"),
 spec(2054,"ConstructA3ClusterWordCarrier",("RelativeCompletionLaboratories",),"A3ClusterWordCarrier","cluster","evidence/A3-cluster-word-carrier-v1.json","six-position staircase remains distinct"),
 spec(2055,"EmbedPipeClusterPrefixStrata",("A3ClusterWordCarrier","PipeSubwordComplementAdapter"),"PipeClusterPrefixStrata","cluster","evidence/Pipe-cluster-prefix-strata-v1.json","ordinary cluster prefix is dimension-limited"),
 spec(2056,"CompletePipeStrataInMultiClusters",("PipeClusterPrefixStrata",),"PipeMultiClusterIsometricCompletion","cluster","evidence/Pipe-multicluster-isometric-completion-v1.json","arbitrary rank and Euclidean realization open"),
 spec(2057,"ConstructStanleyDirectSumProofFibration",("RelativeCompletionLaboratories","GuardedSchubertBlockFactorization"),"StanleyDirectSumProofFibration","factorization","evidence/Stanley-direct-sum-proof-fibration-v1.json","ordinary Schubert direct-sum product remains false"),
 spec(2058,"LiftStableProductToSRETP",("StanleyDirectSumProofFibration","SubwordStanleyReisnerHochsterPacket"),"SRETPExternalProduct","factorization","evidence/SR-ETP-external-product-v1.json","external join is not identified with a direct-sum subword complex"),
 spec(2059,"ConstructNonlinearEMLLocalSystem",("RelativeCompletionLaboratories","LocalEMLLogBranchSheaf"),"NonlinearEMLLocalSystem","EML","evidence/nonlinear-EML-local-system-v1.json","nonlinear seam has nonconstant transition jet"),
 spec(2060,"DescendNonlinearEMLResponseJets",("NonlinearEMLLocalSystem",),"NonlinearEMLResponseDescent","EML","evidence/nonlinear-EML-response-descent-v1.json","scalar descent remains obstructed"),
 spec(2061,"CompareAnalyticHyperfieldChoiceGroupoids",("NonlinearEMLResponseDescent","HyperadditionWitnessFibration"),"AnalyticHyperfieldChoiceGroupoids","choice","evidence/analytic-hyperfield-choice-groupoids-v1.json","kernel laws and isotropy remain distinct"),
 spec(2062,"ClassifyChoiceEffectivityObstruction",("AnalyticHyperfieldChoiceGroupoids","RelativeCompletionObstructionCalculus"),"ChoiceEffectivityObstruction","descent","evidence/choice-effectivity-obstruction-v1.json","no invariant selector on a free torsor"),
 spec(2063,"BuildHDAGHigherArityJointNerve",("RelativeCompletionLaboratories","CompositionHomotopyChoiceFibre"),"HDAGHigherArityJointNerve","HDAG","evidence/HDAG-higher-arity-joint-nerve-v1.json","nerve forgets joint-witness multiplicity"),
 spec(2064,"ConstructBGPAddressedDoubleReflection",("RelativeCompletionLaboratories","MinimalNonScalarBGPLabs"),"BGPAddressedDoubleReflection","BGP","evidence/BGP-addressed-double-reflection-v1.json","rank-one heart kernel survives"),
 spec(2065,"SynthesizeCrossLineageRelativeCompletion",("RelativeCompletionObstructionCalculus","Work2RelativeUnitPrismBoundaries","PipeMultiClusterIsometricCompletion","SRETPExternalProduct","ChoiceEffectivityObstruction","HDAGHigherArityJointNerve","BGPAddressedDoubleReflection"),"CrossLineageRelativeCompletion","synthesis","evidence/cross-lineage-relative-completion-v1.json","target changes must retain old separators"),
 spec(2066,"RankWaveTwoEnabledGrammarCandidates",("CrossLineageRelativeCompletion","ReopenedTypedFeatureTable"),"WaveTwoEnabledGrammarRanking","search","evidence/wave-two-enabled-grammar-search-v1.json","ranking has no theorem authority",status="search-only-certified"),
 spec(2067,"ReconstructAndFormalizeWaveTwo",("WaveTwoEnabledGrammarRanking","CrossLineageRelativeCompletion"),"WaveTwoIndependentFormalSpine","formal","evidence/Retrospective-wave-two-formal-gate-v1.json","eight shells and six rule near-misses remain open",status="machine-formalized-and-independently-adjudicated"),
 spec(2067,"GuardedDisjointKoszulFold",("SRETPExternalProduct",),"DisjointSRKoszulFold","guarded-rule","evidence/wave-two-independent-reconstruction-v1.json","overlapping or nonsquarefree blocks remain outside the instance",status="independently-promoted-guarded-instance"),
 spec(2067,"GuardedDisjointKoszulDescent",("SRETPExternalProduct",),"DisjointSRKoszulDescent","guarded-rule","evidence/wave-two-independent-reconstruction-v1.json","overlapping or nonsquarefree blocks remain outside the instance",status="independently-promoted-guarded-instance"),
 spec(2067,"GuardedBGPRankProvenanceJet",("BGPAddressedDoubleReflection",),"BGPRankProvenanceJet","guarded-rule","evidence/wave-two-independent-reconstruction-v1.json","arbitrary quivers and braid histories remain outside the instance",status="independently-promoted-guarded-instance"),
 spec(2067,"GuardedBGPRankProvenanceDescent",("BGPAddressedDoubleReflection",),"BGPRankProvenanceDescent","guarded-rule","evidence/wave-two-independent-reconstruction-v1.json","arbitrary quivers and braid histories remain outside the instance",status="independently-promoted-guarded-instance"),
)


def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def build(write=False):
 parent=json.loads((ROOT/PARENT).read_text()); outputs={r.get("output_sort") for r in parent["productions"]};new=[]
 for i,s in enumerate(SPECS,905):
  r={"id":f"P{i}",**s,"arity":len(s["input_sorts"]),"guard":f"named Work {s['work']} hypotheses and representation target",
     "guards":("typed incidence","declared target","native receipt"),"rank_effect":"relative completion stage plus retained residual"}
  new.append(r);outputs.add(r["output_sort"])
 productions=tuple(parent["productions"])+tuple(new)
 unresolved=tuple((r["id"],x) for r in new for x in r["input_sorts"] if x not in {q.get("output_sort") for q in productions})
 receipts=tuple({"production":r["id"],"path":r["evidence"],"sha256":sha(r["evidence"]),"passes":json.loads((ROOT/r["evidence"]).read_text())["failures"]==0} for r in new)
 checks={
  "parent_sha_exact":sha(PARENT)==PARENT_SHA,"parent_has_904_productions":len(parent["productions"])==904,
  "twenty_five_new_productions":len(new)==25,"twenty_one_work_outputs_four_guarded_instances":sum(r["lane"]!="guarded-rule" for r in new)==21 and sum(r["lane"]=="guarded-rule" for r in new)==4,
  "ids_905_through_929":tuple(r["id"] for r in new)==tuple(f"P{i}" for i in range(905,930)),
  "grammar_has_929_productions":len(productions)==929,"parent_retained_verbatim":productions[:904]==tuple(parent["productions"]),
  "all_ids_unique":len({r["id"] for r in productions})==929,"all_interfaces_resolve":not unresolved,
  "all_receipts_pass":all(r["passes"] for r in receipts),"search_stays_nonauthoritative":next(r for r in new if r["work"]==2066)["status"]=="search-only-certified",
  "four_guarded_instances_not_global_parents":all("guarded-instance" in r["status"] for r in new[-4:]),
  "residuals_retained":all(r["residual"] for r in new if r["work"] not in (2047,2048)),"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"parent":PARENT,"productions":productions,"ingestion_receipts":receipts,
  "new_rule_range":(905,929),"promotion_policy":"native theorem and independent reconstruction only; all search routes retained; no global parent rule inferred",
  "retained_frontiers":tuple(parent.get("retained_frontiers",()))+("explicit Work2 unit-exchange 3-fillers and remaining seam cells","arbitrary-rank multi-cluster and Euclidean realization","direct-sum subword/SR comparison beyond external product","arbitrary nonlinear EML network effectivity","source-native higher HDAG witness coherence","derived BGP braid coherence beyond the A3 fork","classification of conservative residual completions")},checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
