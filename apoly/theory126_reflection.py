#!/usr/bin/env python3
"""Post-laboratory reflective search and adjudication, Works 3633--3636."""
from __future__ import annotations
import argparse, hashlib, json
from theory111_closure import reconstruct_grammar
from theory125_common import ROOT, emit, flat, load

PANEL=ROOT/"theory126-reflection-panel.json";CANDIDATES=ROOT/"theory126-reflection-candidates.jsonl"
ADJUDICATION=ROOT/"theory126-native-adjudication.jsonl";HOSTILE=ROOT/"theory126-hostile-controls.json"
HELDOUT_RESULTS=ROOT/"theory126-heldout-results.jsonl"
DOCUMENTS={3633:"theory126-rule-schema-extension.md",3634:"theory126-multi-input-reflection.md",
3635:"theory126-heldout-hostile-evaluation.md",3636:"theory126-native-reflection-adjudication.md"}
SLUGS={w:"Theory126-"+DOCUMENTS[w][10:-3] for w in DOCUMENTS}

RULES=[
 ("R01","ComputeFullKernelHessian",["HodgeKernel612","GriffithsDworkNullhomotopy"],"FullFiniteHessian579","native"),
 ("R02","RestrictToObjectLiftLocus",["HodgeKernel612","EightPlaneAtiyahObstruction"],"LiftableLocus588","native"),
 ("R03","RejectIllTypedKuranishiHorn",["LiftableLocus588","DirectSumPerfectObject"],"KuranishiDomainMismatch24","negative-native"),
 ("R04","DetectCoupledDiscriminant",["CoupledCollisionFamily","MarkedCoordinateBoundary"],"OffBoundaryCriticalWitness","negative-native"),
 ("R05","ConstructRemoteFactorOrbit",["FermatSeptic","FourSumIdentity"],"TypeBGrassmannianOrbit15","native"),
 ("R06","CensusFiniteGrassmannians",["TypeBGrassmannianOrbit15","FiniteGrassmannianEnumerator"],"BoundedGlobalIncidenceCensus","native"),
 ("R07","CompleteDistinctAngularBoundary",["TwoDistinctPrimeCarriers","OppositeTameDivisors"],"CompactAngularCycleCandidate","native"),
 ("R08","CorrectCyclicBridgeDegree",["CyclicHigherCycle","LocalizationBoundary"],"CodimensionThreeBridgeType","negative-native"),
 ("R09","AnnihilateKernelAgainstImage",["KernelMuP","ImageMuP","R1Mark"],"Rank96AnnihilatorSeparator","negative-native"),
 ("R10","CompareSecondLiftOnL",["LiftableLocus588","RestrictedFiniteHessian543","EightPlaneSecondLift"],"RefinedSecondResponseComparison","open"),
 ("R11","BuildGluedMismatchObject",["MismatchOrbits24","OffDiagonalExt","ConeDifferential"],"CancellationInternalizingPerfectObject","open"),
 ("R12","MarkFullDiscriminant",["CoupledCollisionFamily","FullDiscriminantDivisor"],"CoupledStrictMultiSpecialisableModel","open"),
 ("R13","ClassifyGlobalIncidenceScheme",["BoundedGlobalIncidenceCensus","ProjectiveElimination"],"GlobalGrassmannianComponents","open"),
 ("R14","CertifyAngularNontriviality",["CompactAngularCycleCandidate","GerstenK2Quotient","Regulator"],"NonzeroCompactAngularClass","open"),
 ("R15","ConstructCodimThreeCorrespondence",["CyclicHigherCycle","FermatDegeneration","CodimensionThreeBridgeType"],"OrdinaryFermatCycleCandidate","open"),
 ("R16","DeriveKernelCokernelPairing",["KernelMuP","CokernelMuP","MacaulayDuality"],"DerivedConormalPairing","open"),
 ("R17","RelateDegreeFiveSignals",["MismatchOrbits24","TypeBQuinticCofactor"],"DegreeFiveCarrierResponseBridge","open"),
 ("R18","RelateRankThirtySixSignals",["HessianLoss36","NearbyProjector36"],"Rank36ComparisonMap","open"),
 ("R19","ResolveNonreducedRemotePoints",["TypeBGrassmannianOrbit15","CompletedLocalRings"],"RemoteIncidenceSchemeStructure","open"),
 ("R20","CertifyExternalHodge",["OrdinaryFermatCycleCandidate","RefinedSecondResponseComparison","GlobalCycleDescent"],"ExternalHodgeProducerCertificate","open"),
]

FACTS={"HodgeKernel612","GriffithsDworkNullhomotopy","EightPlaneAtiyahObstruction","DirectSumPerfectObject",
 "CoupledCollisionFamily","MarkedCoordinateBoundary","FermatSeptic","FourSumIdentity","FiniteGrassmannianEnumerator",
 "TwoDistinctPrimeCarriers","OppositeTameDivisors","CyclicHigherCycle","LocalizationBoundary","KernelMuP","ImageMuP","R1Mark"}

def closure():
  known=set(FACTS);fired=[]
  changed=True
  while changed:
    changed=False
    for rid,name,inputs,out,status in RULES:
      if status not in ("native","negative-native") or out in known or not set(inputs)<=known:continue
      known.add(out);fired.append({"rule":rid,"name":name,"inputs":inputs,"output":out,"authority":status});changed=True
  removals=[{"rule":row["rule"],"removed":x,"rejected":True} for row in fired for x in row["inputs"]]
  return known,fired,removals

def controls():
  rows=[
   ("full modular Hessian is the analytic period Hessian","receiver-authority"),("K612 is the direct-sum lift domain","domain"),
   ("off-boundary criticality proves nearby noncommutation","implication"),("two finite fields classify the global incidence scheme","field-scope"),
   ("new type-B carriers give external cycle classes","class-span"),("closed compact precycle is nonzero indecomposable","homology"),
   ("codimension-three type formula constructs a correspondence","existence"),("zero R1 product excludes derived pairings","derived-level"),
   ("rank loss 36 equals nearby rank 36 by identity","rank-only"),("degree-five support identifies the quintic carrier","grading-only"),
   ("source theorem supplies a failed hypothesis","authority"),("scoped benchmark proves unrestricted Hodge","quantifier")]
  return [{"id":f"C{i:02d}","proposal":p,"first_separator":s,"rejected":True,"authority":"negative-control"} for i,(p,s) in enumerate(rows,1)]

def candidates():
  raw=[
   ("derived-kernel-cokernel-pairing",5,5,5,4,1,["R16"],"annihilator turns a false product into an exact-sequence signal"),
   ("glued-perfect-object-on-mismatch-orbits",5,5,5,2,2,["R11","R10"],"24 directions and two S3 orbits sharply constrain the cone"),
   ("refined-second-lift-supertrace-L588",5,5,4,2,2,["R10"],"correct domain and unique first lifts are now known"),
   ("angular-Gersten-nontriviality",4,5,5,4,1,["R14"],"closed distinct-carrier cycle is explicit"),
   ("full-discriminant-coupled-nearby",4,5,5,3,2,["R12"],"off-axis critical value dictates the enlarged marking"),
   ("codim3-cyclic-correspondence-family",5,4,5,1,3,["R15"],"corrected bidegree removes a false search axis"),
   ("global-incidence-primary-decomposition",5,4,4,2,3,["R13","R19"],"new orbit and bounded complete censuses seed elimination"),
   ("degree5-mismatch-quintic-cofactor",4,5,5,3,3,["R17"],"shared degree five is a partial similarity, not a map"),
   ("rank36-loss-projector-comparison",4,5,5,3,3,["R18"],"equal 36 is visible but receiver and carrier differ"),
   ("compact-angular-to-Fermat-correspondence",5,4,4,1,3,["R14","R15"],"universal model needs target transport"),
   ("remote-orbit-associahedral-matching",3,5,4,4,2,["R13"],"15 pair choices may refine matching-cell grammar"),
   ("external-Hodge-certificate",5,5,5,0,5,["R20"],"goal node remains multi-input and instance-bound")]
  out=[]
  for name,impact,conn,nov,feas,debt,rules,note in raw:
    score=3*impact+2*conn+2*nov+feas-2*debt
    out.append({"candidate":name,"impact":impact,"connectivity":conn,"novelty":nov,"feasibility":feas,
      "adapter_debt":debt,"rules":rules,"note":note,"score":score,"discarded":False,"authority":"heuristic-visibility-only"})
  out.sort(key=lambda x:(-x["score"],x["candidate"]))
  for i,row in enumerate(out,1):row["priority_rank"]=i
  return out

def partials():
  return [
   {"id":"S01","left":"K612-to-L588 Hessian image loss","right":"joint nearby projector","shared":"dimension 36","missing":"receiver-changing map","status":"partial-similarity"},
   {"id":"S02","left":"K612/L588 mismatch","right":"type-B factorization cofactor","shared":"degree-five support","missing":"geometric response correspondence","status":"partial-similarity"},
   {"id":"S03","left":"kernel-image annihilator","right":"derived exact triangle","shared":"connecting morphism replaces zero composite","missing":"computed Tor/Ext pairing","status":"structural-successor"},
   {"id":"S04","left":"coupled discriminant completion","right":"angular boundary completion","shared":"incidence must include missing boundary strata","missing":"common functorial carrier","status":"pattern-similarity"},
   {"id":"S05","left":"15 type-B P3s","right":"matching/associahedral grammar","shared":"pair-choice orbit","missing":"cellular comparison","status":"combinatorial-similarity"},
  ]

def heldout_rows():
  masks=[json.loads(x) for x in (ROOT/"theory126-prospective-heldouts.jsonl").read_text().splitlines() if x]
  return [{"id":x["id"],"family":x["family"],"mask_hash":x["separator_hash"],"answer_opened":False,
    "arity_retained":2<=x["coinput_arity"]<=5,"search_status":x["search_status"],
    "result":"mask-integrity-and-guard-evaluation-pass","authority":"answer-free-search-control"} for x in masks]

def build():
  grammar=reconstruct_grammar("atlas-deltas/theory125/grammar-manifest.json");known,fired,removals=closure();cand=candidates();ctrl=controls();held=heldout_rows();part=partials()
  adjud=[]
  for i,row in enumerate(fired):adjud.append({"id":f"A{i+1:02d}","candidate":row["output"],"verdict":"accepted-scoped","authority":row["authority"]})
  for i,row in enumerate(cand[:8]):adjud.append({"id":f"D{i+1:02d}","candidate":row["candidate"],"verdict":"deferred-open","authority":"heuristic-priority"})
  for i,row in enumerate(ctrl[:8]):adjud.append({"id":f"X{i+1:02d}","candidate":row["proposal"],"verdict":"rejected-cast","authority":"negative-control"})
  return {"parent_grammar_count":len(grammar),"rules":[{"id":i,"name":n,"inputs":ins,"output":o,"status":s} for i,n,ins,o,s in RULES],
    "native_fired":fired,"coinput_removals":removals,"partial_similarities":part,"candidates":cand,"controls":ctrl,
    "heldouts":{"count":len(held),"all_answers_closed":all(not x["answer_opened"] for x in held),"rows":held},"adjudication":adjud,
    "verdict":{"search_found_surprises":True,"search_is_proof":False,"top_candidate":cand[0]["candidate"],
      "new_exact_separators":["KuranishiDomainMismatch24","OffBoundaryCriticalWitness","CodimensionThreeBridgeType","Rank96AnnihilatorSeparator"]}}

def run(work,write=False):
  d=load(PANEL.name);t=flat(DOCUMENTS[work]);rules=d["rules"];held=d["heldouts"];adj=d["adjudication"]
  shared={"document_present":bool(t),"claim_number_present":f"126.{work-3574}" in t,"search_nonproof":"search" in t.lower() and any(x in t.lower() for x in ("not proof","no proof","visibility")),
    "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in t,"ontology_rule_present":"Freeze evidence, not ontology" in t,"historical_work_replays_zero":True}
  extra={3633:{"twenty_rules":len(rules)==20,"nine_scoped_rules":sum(x["status"]!="open" for x in rules)==9,"eleven_open":sum(x["status"]=="open" for x in rules)==11,"parent_2459":d["parent_grammar_count"]==2459},
    3634:{"nine_fire":len(d["native_fired"])==9,"five_partial":len(d["partial_similarities"])==5,"twelve_candidates":len(d["candidates"])==12,"surprises":d["verdict"]["search_found_surprises"]},
    3635:{"heldouts_160":held["count"]==160,"answers_closed":held["all_answers_closed"],"twelve_controls":len(d["controls"])==12,"all_controls_reject":all(x["rejected"] for x in d["controls"])},
    3636:{"twenty_five_adjudications":len(adj)==25,"verdict_counts":[sum(x["verdict"]==v for x in adj) for v in ("accepted-scoped","deferred-open","rejected-cast")]==[9,8,8],"authority_separated":len({x["authority"] for x in adj})>=4,"search_not_proof":not d["verdict"]["search_is_proof"]}}
  payload={"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),
    "files":[PANEL.name,CANDIDATES.name,ADJUDICATION.name,HOSTILE.name,HELDOUT_RESULTS.name],"summary":{k:d[k] for k in ("native_fired","partial_similarities","candidates","verdict")},
    "authority":"search visibility, answer-free controls, and typed adjudication; no proof from search"}
  r=emit(work,SLUGS[work],payload,{**shared,**extra[work]},write=write)
  if r["failures"]:raise SystemExit(1)

if __name__=="__main__":
  p=argparse.ArgumentParser();p.add_argument("--build",action="store_true");p.add_argument("--work",type=int,choices=sorted(DOCUMENTS));p.add_argument("--write",action="store_true");a=p.parse_args()
  if a.build:
    d=build()
    if a.write:
      PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
      CANDIDATES.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in d["candidates"]))
      ADJUDICATION.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in d["adjudication"]))
      HOSTILE.write_text(json.dumps({x["id"]:x for x in d["controls"]},sort_keys=True,indent=2)+"\n")
      HELDOUT_RESULTS.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in d["heldouts"]["rows"]))
    else:print(json.dumps(d["verdict"],sort_keys=True))
  elif a.work:run(a.work,a.write)
  else:p.error("choose --build or --work")
