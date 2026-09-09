#!/usr/bin/env python3
"""Work 2395: append relative-strategy discoveries to grammar and atlas."""
from __future__ import annotations

import argparse,json,re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
PARENT_G="evidence/Witt-Cech-promoted-grammar-v1.json"
PARENT_A="evidence/Witt-Cech-promoted-atlas-v1.json"
GRAMMAR="evidence/Relative-strategy-promoted-grammar-v1.json"
ATLAS="evidence/Relative-strategy-promoted-atlas-v1.json"

STAGES=(
 (2340,"PublishTheory105","Theory105","theory"),(2341,"FreezeRelativeStrategyFrontier","RelativeStrategyFrontier","frontier"),(2342,"CloseWittCechCampaign","WittCechCampaignClosed","capstone"),
 (2343,"FreezeRelativeStrategyCampaign","RelativeStrategyCampaign","charter"),(2344,"FreezeRelativeStrategySources","RelativeStrategySources","source"),(2345,"FreezeRelativeStrategyQuestions","RelativeStrategyQuestions","questions"),(2346,"BuildRelativeStrategyLab","RelativeStrategyLaboratory","laboratory"),
 (2347,"ResolveC4Conflict","C4ConflictResolution","source-control"),(2348,"CensusC4","C4IndependentCensus","source-control"),(2349,"AdaptFacePoset","TypedFacePosetAdapter","adapter"),(2350,"DefineRelativeSM","RelativeStrongMatching","definition"),(2351,"ComputeBoundaryPanel","RelativeBoundaryPanel","geometry"),(2352,"RefuteSubdivisionInvariance","StrategySubdivisionCounterexample","counterexample"),(2353,"SeparateRelativeFullPureMorse","RelativeFullPureMorse","geometry"),(2354,"ProveRelativeStrategyGeometry","FiniteRelativeStrategyGeometry","theorem"),
 (2355,"ComputeBQ8Descent","BQ8CechDescent","descent"),(2356,"SeparateStrictGaugeDescent","StrictGaugeSeparation","descent"),(2357,"ComputeWeakTwoDescent","V4C2WeakTwoDescent","descent"),(2358,"ProveBQ8Effectivity","BQ8EffectivityIsotropy","effectivity"),(2359,"ExposePrestackNearMiss","PrestackEffectivityNearMiss","counterexample"),(2360,"CompareQuaternionSection","QuaternionSectionComparison","adapter"),(2361,"ProveFiniteGroupoidEffectivity","FiniteGroupoidEffectivity","theorem"),
 (2362,"AttachStrategyLocalSystem","StrategySignLocalSystem","local-system"),(2363,"ComputeSignHomology","SignLocalCoefficientHomology","homology"),(2364,"BuildStrategyObjectBicomplex","StrategyObjectBicomplex","bicomplex"),(2365,"ComputeStrategyTransgression","StrategyObjectD2","spectral"),(2366,"TypeObstructionTransfer","TypedStrategyObstructionTransfer","adapter"),(2367,"FoldStrategyLoop","RelativeStrategyFold","fold"),(2368,"ProveFiniteRelativeTransgression","FiniteRelativeTransgression","theorem"),
 (2369,"ComputeResidueTower","SurjectiveResidueTower","completion"),(2370,"ApplyMittagLeffler","MittagLefflerCompletion","derived"),(2371,"ExposeNonMLObstruction","NonMLDerivedObstruction","counterexample"),(2372,"CompleteStrategyTotalization","CompletedStrategyTotalization","completion"),(2373,"BuildEisensteinTower","FiniteEisensteinTower","ramified"),(2374,"SeparateRamifiedCarry","RamifiedCarrySeparation","counterexample"),(2375,"GateCondensedSolid","CondensedSolidGate","gate"),
 (2376,"BuildTensorConnection","TensorConnectionC4","connection"),(2377,"ClassifyGaugeGroupoid","FiniteGaugeGroupoid","groupoid"),(2378,"RelateWittSmithDepth","WittSmithPeriodDepth","arithmetic"),(2379,"ProveTwistedStokes","ChosenFillTwistedStokes","connection"),(2380,"GuardNonflatHolonomy","HolonomyCoinvariantGuard","counterexample"),(2381,"AdaptCoxeterHN","CoxeterHNConnectionReceiver","adapter"),(2382,"ProveConnectionApartment","ConnectionValuedApartment","theorem"),
 (2383,"DiscoverConeCycleFold","ConeCycleRelativeFold","fold"),(2384,"AdaptWittHensel","StrategyWittHenselReceiver","adapter"),(2385,"ReceivePartialApartment","PartialApartmentConnectionReceiver","adapter"),(2386,"ConnectEMLFactorObject","EMLFactorObjectReceiver","adapter"),
 (2387,"FreezeSearchDeck","RelativeStrategySearchDeck","search-freeze"),(2388,"AllocateStrategySearch","RelativeStrategySearchAllocation","visibility"),(2389,"RevealStrategySearch","RelativeStrategySearchReveal","search"),(2390,"ReconstructLowerHandle","LowerMaximalRelativeHandle","proof"),(2391,"ProveStrategySearch","FiniteRelativeStrategySearch","theorem"),
 (2392,"SynthesizeRelativeStrategy","RelativeStrategySynthesis","synthesis"),(2393,"ProveFiniteBoundaryStrategy","FiniteBoundaryStrategyDerivedEffectivity","theorem"),(2394,"FormalizeRelativeStrategy","RelativeStrategyFormalSpine","formal"),
)

PROMOTIONS=(
 ("PromoteC4BetaFive","C4BetaFive",2348),("PromoteCanonicalRelativeSM","CanonicalRelativeSM",2354),
 ("PromoteBoundaryContravariance","RelativeBoundaryContravariance",2354),("PromoteSubdivisionCounterexample","StrategySubdivisionNoninvariance",2352),
 ("PromoteLowerMaximalRetention","LowerMaximalStrategyRetention",2353),("PromoteBQ8Effectivity","BQ8DescentEffectivity",2361),
 ("RetainPrestackObstruction","PrestackEssentialSurjectivityObstruction",2359),("PromoteStrategySignSystem","StrategySignMonodromy",2363),
 ("PromoteStrategyD2","StrategyObjectTransgressionTwo",2368),("PromoteCompletedObstruction","CompletedTwoBitObstruction",2372),
 ("PromoteRamifiedCarrySeparation","RamifiedCarryDepthSeparation",2374),("PromoteTensorPeriod","TensorConnectionPeriod",2376),
 ("PromoteGaugeGroupoid","GaugeOrbitIsotropyClassification",2377),("PromoteWittSmithDepth","WittSmithDetectionDepth",2378),
 ("PromoteTwistedStokes","TwistedChosenFillStokes",2379),("PromoteCoinvariantTarget","HolonomyCoinvariantTarget",2380),
 ("PromoteConeCycleFold","BoundedConeCycleCofiberFold",2383),("PromoteWittHenselAddress","WittHenselRankAddress",2384),
 ("PromoteApartmentConnection","PartialApartmentTensorConnection",2385),("PromoteEMLFactorObject","EMLFactorObjectLadder",2386),
 ("PromoteLowerHandle","LowerMaximalHandleTorsion",2390),("PromoteFiniteBoundaryTheorem","FiniteBoundaryStrategyEffectivity",2393),
)


def load(path):return json.loads((ROOT/path).read_text())


def evidence_for(work):
 text=(ROOT/f"work-{work}.md").read_text();return re.search(r"evidence/[^)]+\.json",text).group(0)


def status(lane):
 if lane in ("search-freeze","questions","frontier"):return "prospective"
 if lane in ("visibility",):return "visibility-only"
 if lane in ("search",):return "search-with-native-witness"
 if lane in ("source",):return "source-guarded"
 if lane in ("formal",):return "machine-formalized"
 return "proof-backed-scoped"


def build(write=False):
 pg,pa=load(PARENT_G),load(PARENT_A)
 specs=[];previous="FiniteDerivedTowerGate"
 for work,name,output,lane in STAGES:
  evidence=evidence_for(work)
  specs.append({"work":work,"name":name,"input_sorts":[previous],"output_sort":output,
                "lane":lane,"evidence":evidence,"status":status(lane),
                "residual":"typed campaign frontier retained"})
  previous=output
 for name,output,work in PROMOTIONS:
  specs.append({"work":work,"name":name,"input_sorts":["RelativeStrategySynthesis"],
                "output_sort":output,"lane":"bounded-promotion","evidence":evidence_for(work),
                "status":"independently-proof-backed","residual":"broader carrier remains open"})
 start=len(pg["productions"])+1
 new=tuple({"id":f"P{start+i}",**s,"arity":1,
            "guard":"carrier, coefficient, boundary, domain, and authority typed",
            "guards":["boundary","carrier","coefficient","effectivity","domain","search never proves"],
            "rank_effect":"object, strategy, Cech, spectral, connection, coefficient, and proof ranks"}
           for i,s in enumerate(specs))
 productions=tuple(pg["productions"])+new
 outputs={p.get("output_sort") for p in productions}
 receipts=tuple({"production":p["id"],"evidence":p["evidence"],"passes":load(p["evidence"])["failures"]==0} for p in new)
 gchecks={
  "parent_grammar_exact_prefix":list(productions[:len(pg["productions"])])==pg["productions"],
  "fifty_five_work_stages":len(STAGES)==55,
  "twenty_two_bounded_promotions":len(PROMOTIONS)==22,
  "seventy_seven_new_productions":len(new)==77,
  "grammar_count_1361":len(productions)==1361,
  "all_input_sorts_resolve":all(s in outputs for p in new for s in p["input_sorts"]),
  "all_receipts_pass":all(r["passes"] for r in receipts),
  "search_freeze_prospective":next(p for p in new if p["work"]==2387)["status"]=="prospective",
  "allocation_visibility_only":next(p for p in new if p["work"]==2388)["status"]=="visibility-only",
  "formal_stage_machine_checked":next(p for p in new if p["work"]==2394)["status"]=="machine-formalized",
 }
 grammar={"parent":PARENT_G,"productions":productions,"new_productions":new,"receipts":receipts,
          "authority":"append-only persistent typed grammar"}
 gres=emit_artifact("Coh_poly/work2395-relative-strategy-promoted-grammar/v1",GRAMMAR,grammar,gchecks,write=write)

 nodes=list(pa["nodes"]);edges=list(pa["edges"]);higher=list(pa["higher_cells"])
 proof=list(pa["proof_routes"]);residual=list(pa["residual_signatures"])
 carrier={n.get("carrier"):n["id"] for n in nodes if n.get("carrier")};new_nodes=[]
 for i,p in enumerate(new,1):
  nid=f"rs-{p['id'].lower()}";new_nodes.append(nid)
  source=carrier[p["input_sorts"][0]];carrier[p["output_sort"]]=nid
  nodes.append({"id":nid,"lineage":f"relative-strategy+{p['lane']}","rank":600+i,
                "carrier":p["output_sort"],"authority":p["status"],"evidence":p["evidence"],
                "equivalence_mode":"typed-relative"})
  eid=f"rs-e{i:04d}"
  edges.append({"id":eid,"source":source,"target":nid,"kind":p["name"],"strength":p["status"],
                "guards":p["guards"],"lossy":True,"reflects":False,
                "open_frontier":p["status"] in ("prospective","visibility-only","source-guarded"),
                "evidence":p["evidence"]})
  higher.append({"id":f"rs-h{i:04d}","name":p["name"],"rank":700+i,
                 "incidence":[eid],"status":p["status"]})

 questions=load(evidence_for(2345))["questions"];qroot=carrier["RelativeStrategyQuestions"]
 for i,q in enumerate(questions,1):
  nid=f"rs-query-{q['id'].lower()}";nodes.append({"id":nid,"lineage":"relative-strategy-query",
   "rank":790,"carrier":f"RelativeStrategyQuery::{q['id']}","authority":"frozen-open-interface",
   "evidence":evidence_for(2345),"equivalence_mode":"prospective"})
  eid=f"rs-qe{i:03d}";edges.append({"id":eid,"source":qroot,"target":nid,"kind":"freeze-query",
   "strength":"prospective","guards":[q["success"],q["falsifier"]],"lossy":False,"reflects":False,
   "open_frontier":True,"evidence":evidence_for(2345)})
  higher.append({"id":f"rs-qh{i:03d}","name":q["question"],"rank":791,"incidence":[eid],"status":"open"})

 deck=load(evidence_for(2387));reveal=load(evidence_for(2389));formal=load(evidence_for(2394))
 search_routes=tuple({"id":f"RS-SEARCH-{x['id']}","role":"heuristic-candidate","status":"search-only",
                      "question":x["question"],"support":x["support"],"evidence":evidence_for(2387)} for x in deck["candidates"])
 reveal_routes=tuple({"id":f"RS-REVEAL-{x['id']}","role":"native-disposition","status":x["verdict"],
                      "question":x["question"],"witness":x["witness"],"evidence":evidence_for(2389)} for x in reveal["routes"])
 promotion_routes=tuple({"id":f"RS-PROMOTION-{i:02d}","role":"bounded-promotion","status":"promoted",
                         "theorem":output,"evidence":evidence_for(work)} for i,(_n,output,work) in enumerate(PROMOTIONS,1))
 rejection_routes=tuple({"id":f"RS-REJECTION-{i:02d}","role":"false-upgrade","status":"rejected",
                         "claim":x["question"],"evidence":evidence_for(2389)} for i,x in enumerate(reveal["routes"],1) if x["verdict"]=="rejected")
 formal_routes=tuple({"id":f"RS-LEAN-{i:02d}","role":"machine-formalized","status":"Lean-warning-free",
                      "theorem":name,"evidence":evidence_for(2394)} for i,name in enumerate(formal["theorem_names"],1))
 proof.extend(search_routes);proof.extend(reveal_routes);proof.extend(promotion_routes);proof.extend(rejection_routes);proof.extend(formal_routes)

 residual_types=(
  ("C4-source-table","editorial beta mismatch","exact census"),("strict-relative","discarded trimmed faces","canonical induced relative"),
  ("face-poset","attachment multiplicity and degree","order complex"),("subdivision","strategy topology change","object homotopy"),
  ("pure-compression","lower-maximal handle","maximum facets"),("isotropy","automorphism group","orbit set"),
  ("section-defect","chosen lift compositor","effective object"),("prestack-effectivity","missing global component","local cocycle"),
  ("strategy-local-system","monodromy","untwisted homology"),("obstruction-transfer","declared typed ports","rank coincidence"),
  ("finite-infinite","ML hypothesis","finite Delta receipts"),("non-ML","R1lim class","finite solvability"),
  ("ramified-carry","untilt addition law","multiplicative residue"),("condensed-solid","site/solidification","profinite set"),
  ("connection-period","transported sign","unsigned norm"),("chosen-fill","two-cell declaration","loop period"),
  ("nonflat-holonomy","coinvariant target","raw period"),("pure-cone","homology match not isomorphism","root-forgetting"),
  ("EML-holonomy","global transition word","local first jet"),("search-score","native proof","heuristic visibility"),
 )
 residual.extend({"id":f"RS-R{i:02d}","born_at":name,"carrier":kind,"observer":observer,
                  "kernel":"typed information loss","zero_means":"only the declared bounded gate closes"}
                 for i,(name,kind,observer) in enumerate(residual_types,1))
 counts={"nodes":len(nodes),"edges":len(edges),"higher_cells":len(higher),
         "proof_routes":len(proof),"residual_signatures":len(residual)}
 achecks={
  "all_parent_arrays_exact_prefixes":nodes[:len(pa["nodes"])]==pa["nodes"] and edges[:len(pa["edges"])]==pa["edges"] and higher[:len(pa["higher_cells"])]==pa["higher_cells"] and proof[:len(pa["proof_routes"])]==pa["proof_routes"] and residual[:len(pa["residual_signatures"])]==pa["residual_signatures"],
  "seventy_seven_rule_nodes":len(new_nodes)==77,
  "thirty_two_query_nodes":sum(n.get("lineage")=="relative-strategy-query" for n in nodes)==32,
  "all_search_and_reveal_routes":len(search_routes)==len(reveal_routes)==8,
  "twenty_two_promotions_seven_rejections":(len(promotion_routes),len(rejection_routes))==(22,7),
  "all_formal_theorems_retained":len(formal_routes)==formal["theorem_count"]==32,
  "twenty_new_residual_signatures":len(residual_types)==20,
  "search_routes_nonauthoritative":all(x["status"]=="search-only" for x in search_routes),
  "negative_routes_first_class":all(x["status"]=="rejected" for x in rejection_routes),
  "global_counts_exact":counts=={"nodes":2011,"edges":3184,"higher_cells":3152,"proof_routes":43820,"residual_signatures":1552},
 }
 atlas={"parent":PARENT_A,"grammar":GRAMMAR,"nodes":nodes,"edges":edges,"higher_cells":higher,
        "proof_routes":proof,"residual_signatures":residual,
        "global_frontiers":tuple(pa.get("global_frontiers",()))+tuple(q["id"] for q in questions)+tuple(x[0] for x in residual_types[:10]),
        "global_counts":counts,"route_counts":{"heuristic":len(search_routes),"reveals":len(reveal_routes),
          "promotions":len(promotion_routes),"rejections":len(rejection_routes),"formal":len(formal_routes)},
        "authority":"append-only persistent global relation atlas"}
 ares=emit_artifact("Coh_poly/work2395-relative-strategy-promoted-atlas/v1",ATLAS,atlas,achecks,write=write)
 return gres,ares


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
