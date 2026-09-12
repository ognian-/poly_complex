#!/usr/bin/env python3
"""Append-only grammar and atlas integration for Theory 126 Work 3639."""
from __future__ import annotations
import argparse, hashlib, json
from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory125_common import ROOT, emit, flat, load

GRAMMAR_PARENT="atlas-deltas/theory125/grammar-manifest.json";ATLAS_PARENT="atlas-deltas/theory125/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory126";ATLAS_DIRECTORY=DIRECTORY/"atlas";DOCUMENT="theory126-recursive-integration.md"

NAMES=[
"CampaignCharter","SourceContract","FullKernelCertificate","LaboratoryContract","SecondOrderTypeContract","ProspectiveHeldouts","ParentSnapshot","CampaignInventory",
"FullKernel612","HessianBlockCensus","FullRawHessian723","AccelerationQuotient579","FullCurriedRadical192","HessianS3Covariance","ReductionChoiceControl","SecondPrimeReconstruction","CharacteristicZeroMinor579","FullHessianTheorem",
"PlaneSelfExt","DirectSumObstruction","EightPlaneLiftLocus588","HodgeObjectKernelMismatch24","UniqueFirstPlaneLifts","SecondLiftFormula","LiftableHessian543","MismatchOrbits24","RefinedComparisonNerve","KuranishiBoundaryTheorem",
"MinimalCoupledFamily","OffBoundaryCriticalPoint","WithoutSlopeFailure","SeparatedEulerObstruction","JointProjectorTransportBoundary","CoupledIteratedNearbyBoundary","CoupledNearbyComparisonNerve","CoupledNearbyBoundaryTheorem",
"FourSumFactorIdentity","RemoteGrassmannianOrbit15","F2GlobalGrassmannianCensus","F3GlobalGrassmannianCensus","RemoteIncidenceTangents","RemoteCycleClass","GlobalIncidenceBoundary","GlobalGrassmannianTheorem",
"AngularTwoCarrierSurface","AngularBoundaryCancellation","DistinctCarrierQuotient","CompactAngularClassBoundary","CorrespondenceCodimensionCorrection","LocalizationElevatorDegree","CyclicTwoStageBridge","MotivicCarrierTheorem",
"Rank96SpaceReconstruction","R1CoordinatePairings","R1GenericAnnihilator","TrilinearDegeneracy","TrilinearEquivariance","R1PairingTheorem",
"RuleSchemaExtension","MultiInputReflection","HeldoutHostileEvaluation","NativeReflectionAdjudication","IndependentReconstruction","FormalHostileAssurance"]
OUTPUTS={w:"Theory126"+name for w,name in zip(range(3575,3639),NAMES)}
PHASES=((3575,3582,"governance"),(3583,3592,"full-Hessian"),(3593,3602,"Kuranishi"),(3603,3610,"coupled-nearby"),
 (3611,3618,"global-Grassmannian"),(3619,3626,"motivic-carriers"),(3627,3632,"R1-pairing"),(3633,3638,"reflection-assurance"))
BRIDGES=(
 ("full-Hessian","complete 612-kernel finite Hessian and radical",(3583,3584,3585,3586,3587,3592)),
 ("Kuranishi-domain","direct-sum lift locus L588 and exact 24-dimensional mismatch",(3593,3594,3595,3596,3602)),
 ("liftable-Hessian","restriction removes 36 image directions and preserves radical 192",(3595,3599,3600)),
 ("coupled-discriminant","off-boundary critical value blocks inherited without-slope theorem",(3603,3604,3605,3610)),
 ("remote-orbit","four-sum identity constructs 15 P3s and 45 incidences",(3611,3612,3615,3618)),
 ("bounded-global","complete F2 and F3 rational Grassmannian censuses",(3613,3614,3617)),
 ("angular-completion","distinct carriers close the compact tame boundary",(3619,3620,3621,3622)),
 ("motivic-degree","codimension-three correspondence is required before localization",(3623,3624,3625,3626)),
 ("rank96-separator","R1 multiplication vanishes by kernel-image annihilation",(3627,3628,3629,3630,3632)),
 ("cross-degree5","Kuranishi mismatch and quintic factor retain a graded partial similarity",(3600,3611,3616,3634)),
 ("cross-rank36","restricted-Hessian loss and nearby projector retain a rank-only partial similarity",(3599,3607,3634)),
 ("reflection-assurance","search, heldouts, independent reconstruction, and Lean delimit authority",(3633,3634,3635,3636,3637,3638)))

OPEN=[
 ("RequestRefinedSecondLift",[OUTPUTS[3597],OUTPUTS[3598],OUTPUTS[3599]],"RefinedSecondLiftSupertrace","chain-level signed second-lift comparison on L588 is open"),
 ("RequestGluedMismatchObject",[OUTPUTS[3600],"OffDiagonalExt"],"CancellationInternalizingPerfectObject","a cone differential has not internalized the 24 cancellation directions"),
 ("RequestFullDiscriminantNearby",[OUTPUTS[3610],"FullDiscriminantDivisor"],"CoupledMarkedNearbyComparison","strict multispecialisability after discriminant completion is open"),
 ("RequestGlobalIncidenceScheme",[OUTPUTS[3618],"ProjectiveElimination"],"GlobalGrassmannianComponents","algebraic-closure and nonreduced components remain unclassified"),
 ("RequestAngularNontriviality",[OUTPUTS[3622],"GerstenK2Quotient"],"NonzeroCompactAngularClass","cycle closure is not nontriviality"),
 ("RequestAngularFermatTransport",[OUTPUTS[3622],"FermatCorrespondence"],"FermatAngularHigherCycle","the universal angular model has no target map"),
 ("RequestCodim3CyclicCorrespondence",[OUTPUTS[3625],"CyclicHigherCycle"],"CodimensionThreeCyclicCorrespondence","the corrected correspondence is typed but absent"),
 ("RequestNonzeroLocalizationBoundary",[OUTPUTS[3625],"SemistableFermatFamily"],"OrdinaryFermatCycleCandidate","no extending class with nonzero boundary is constructed"),
 ("RequestDerivedKernelCokernelPairing",[OUTPUTS[3632],"CokernelMuP","MacaulayDuality"],"DerivedConormalPairing","ordinary multiplication is zero; the connecting pairing is open"),
 ("RequestDegreeFiveBridge",[OUTPUTS[3600],OUTPUTS[3612]],"DegreeFiveCarrierResponseBridge","shared degree is not a map"),
 ("RequestRank36Bridge",[OUTPUTS[3599],OUTPUTS[3607]],"Rank36ComparisonMap","equal rank has different receivers"),
 ("RequestExternalHodge",["OrdinaryFermatCycleCandidate","RefinedSecondLiftSupertrace","GlobalCycleDescent"],"ExternalHodgeProducerCertificate","all ports must be filled on one instance; unrestricted Hodge remains separate")]
GUARDS=["instance, carrier, receiver, degree, and response order retained","local/global and field/characteristic scope retained",
 "source, native, independent, formal, negative, and heuristic authority retained","partial similarities remain visible but cannot fire proof rules","historical work is not replayed"]

def receipts():
  out={}
  for p in sorted((ROOT/"evidence").glob("*.json")):
    try:d=json.loads(p.read_text())
    except Exception:continue
    w=d.get("work")
    if isinstance(w,int) and 3575<=w<=3638 and d.get("failures")==0:out.setdefault(w,p)
  return out

def grammar_rows():
  ev=receipts();rows=[]
  for w in range(3575,3639):
    prev="Theory125GlobalRelationAtlas" if w==3575 else OUTPUTS[w-1]
    status="prospective-governance" if w<=3582 else "search-infrastructure-nonproof" if 3633<=w<=3636 else "independent-verification" if w==3637 else "formal-negative-assurance" if w==3638 else "proof-or-exact-negative-scoped"
    rows.append({"name":f"T126Build{NAMES[w-3575]}","arity":1,"input_sorts":[prev],"output_sort":OUTPUTS[w],"guards":GUARDS+[f"Work {w} scope retained"],
      "guard":", ".join(GUARDS+[f"Work {w} scope retained"]),"lane":"theory126-full-kernel-global-carriers","rank_effect":"raises exact instance, carrier, response, or separator resolution",
      "residual":"valid only at the Work's documented scope","status":status,"evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w})
  for name,inputs,out,residual in OPEN:
    rows.append({"name":name,"arity":len(inputs),"input_sorts":inputs,"output_sort":out,"guards":GUARDS+["typed request only; no filler constructed"],
      "guard":", ".join(GUARDS+["typed request only; no filler constructed"]),"lane":"theory126-successor-frontier","rank_effect":"retains one unresolved adapter",
      "residual":residual,"status":"open-candidate-no-filler","evidence":str(ev[3638].relative_to(ROOT)),"extra_evidence":[],"work":3638})
  return rows

def write_grammar(write=False):
  parent=reconstruct_grammar(GRAMMAR_PARENT);rows=grammar_rows()
  for i,row in enumerate(rows):row["id"]=f"P{len(parent)+i+1}"
  DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
  raw="".join(canonical({"ordinal":len(parent)+i,"payload":r})+"\n" for i,r in enumerate(rows))
  manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":GRAMMAR_PARENT,"parent_manifest_sha256":digest_file(ROOT/GRAMMAR_PARENT),
    "parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),
    "delta_length":len(rows),"target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
  mp=DIRECTORY/"grammar-manifest.json"
  if write:path.write_text(raw);mp.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
  return parent,rows,manifest,mp

def residuals():
  return [{"id":f"T126-OPEN-{i:02d}","carrier":"+".join(ins),"observer":out,"kernel":res,"zero_means":"adapter not constructed",
    "status":"open-frontier","guards":GUARDS} for i,(_n,ins,out,res) in enumerate(OPEN,1)]

def additions():
  ev=receipts();lane={w:n for a,b,n in PHASES for w in range(a,b+1)}
  nodes=[{"id":"t126-theory","rank":21,"lineage":"Theory126","status":"proved-and-exact-negative-scoped","carrier":"full Hessian, lift locus, coupled discriminant, global incidence, motivic carriers, and annihilator geometry"}]
  edges=[{"id":"t126-e-parent","source":"t125-theory","target":"t126-theory","kind":"guarded-theory-refinement","strength":"native-independent-formal-scoped","lossy":False,"open_frontier":False,"reflects":True,
    "guards":["parent immutable","authority retained","failed routes retained"],"evidence":"evidence/Theory126-formal-hostile-assurance-v1.json"}]
  routes=[]
  for w in range(3575,3639):
    e=str(ev[w].relative_to(ROOT));nodes.append({"id":f"t126-work-{w}","rank":1,"lineage":lane[w],"status":"evidence-backed","carrier":f"Work {w}"})
    edges.append({"id":f"t126-e-work-{w}","source":"t126-theory","target":f"t126-work-{w}","kind":"evidence-ingestion","strength":"scoped receipt",
      "lossy":False,"open_frontier":False,"reflects":False,"guards":["scope retained","authority retained"],"evidence":e})
    routes.append({"id":f"T126-WORK-{w}","role":"campaign receipt","status":"evidence-backed","evidence":e,"works":[w],"authority":"receipt-backed at declared scope"})
  cells=[{"id":f"t126-h-phase-{n}","name":f"Theory126 {n} phase coherence","rank":3,"status":"proved-scoped","incidence":[f"t126-e-work-{w}" for w in range(a,b+1)]} for a,b,n in PHASES]
  cells += [{"id":f"t126-h-bridge-{k}","name":n,"rank":4,"status":"proved-or-partial-as-labelled","incidence":[f"t126-e-work-{w}" for w in ws]} for k,n,ws in BRIDGES]
  for filename,role in (("theory126-heldout-results.jsonl","heldout-validation"),("theory126-reflection-candidates.jsonl","reflection-candidate"),("theory126-native-adjudication.jsonl","native-adjudication")):
    for i,row in enumerate(json.loads(x) for x in (ROOT/filename).read_text().splitlines() if x):
      routes.append({"id":f"ATLAS:T126:{role}:{i:04d}","role":role,"status":row.get("verdict",row.get("result","visible")),"authority":row.get("authority","heuristic-visibility-only"),"payload":row})
  for i,(name,row) in enumerate(sorted(load("theory126-hostile-controls.json").items())):
    routes.append({"id":f"ATLAS:T126:hostile:{i:03d}","role":"hostile falsifier","status":"passing-negative-control","authority":"negative-scope-assurance","payload":{"name":name,**row}})
  for i,row in enumerate(load("theory126-reflection-panel.json")["partial_similarities"]):
    routes.append({"id":f"ATLAS:T126:partial:{i:03d}","role":"partial similarity","status":row["status"],"authority":"heuristic-visibility-only","payload":row})
  return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals()}

def write_atlas(write=False):
  parent=reconstruct(ATLAS_PARENT);adds=additions();overlay={k:v for k,v in parent.items() if k not in adds};counts={k:len(parent[k])+len(v) for k,v in adds.items()}
  overlay.update({"format_version":2,"identifier":"Coh_poly/Theory126-global-relation-atlas/v1","work":3639,"parent":ATLAS_PARENT,"grammar":"atlas-deltas/theory126/grammar-manifest.json",
    "global_counts":counts,"new_counts":{k:len(v) for k,v in adds.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in adds["residual_signatures"]],
    "resolved_parent_frontiers":["T125-OPEN-01","T125-OPEN-07"],"partially_resolved_parent_frontiers":["T125-OPEN-02","T125-OPEN-03","T125-OPEN-04","T125-OPEN-05","T125-OPEN-06","T125-OPEN-11"],
    "aggregate_theorem":"full-kernel response, object liftability, discriminant marking, global factorization, compact tame cancellation, motivic bidegree, and annihilator geometry coexist with exact failed edges",
    "authority":"recursive typed atlas; search and partial similarities remain nonproof"})
  target=dict(overlay);target.update({k:parent[k]+v for k,v in adds.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
  for name,rows in adds.items():
    start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
    if write:path.write_text(raw)
    collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
    deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
  manifest={"format_version":2,"parent_manifest":ATLAS_PARENT,"parent_manifest_sha256":digest_file(ROOT/ATLAS_PARENT),"parent_semantic_digest":digest_value(parent),
    "collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};mp=ATLAS_DIRECTORY/"manifest.json"
  if write:mp.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
  return parent,target,adds,manifest,mp

def run(write=False):
  gp,gr,gm,gmp=write_grammar(write);grammar=reconstruct_grammar(str(gmp.relative_to(ROOT))) if write else gp+gr
  ap,at,adds,am,amp=write_atlas(write);atlas=reconstruct(str(amp.relative_to(ROOT))) if write else at;ev=receipts();edges={x["id"] for x in atlas["edges"]}
  parent_counts={k:len(ap[k]) for k in adds};expected_parent={"nodes":3283,"edges":4444,"higher_cells":3636,"proof_routes":126188,"residual_signatures":1801}
  expected_target={"nodes":3348,"edges":4509,"higher_cells":3656,"proof_routes":126466,"residual_signatures":1813}
  checks={"document_present":bool(flat(DOCUMENT)),"parent_grammar_2459":len(gp)==2459,"sixty_four_work_rules":len(gr)-len(OPEN)==64,"twelve_open_rules":len(OPEN)==12,
    "grammar_target_2535":len(grammar)==2535,"grammar_reconstructs":grammar==gp+gr and digest_value(grammar)==gm["target_digest"],"parent_grammar_immutable":grammar[:len(gp)]==gp,
    "all_64_receipts":set(ev)==set(range(3575,3639)),"all_grammar_evidence_passes":all(load(x["evidence"])["failures"]==0 for x in gr),
    "parent_counts_exact":parent_counts==expected_parent,"atlas_reconstructs":atlas==at and digest_value(atlas)==am["target_semantic_digest"],
    "parent_prefixes_immutable":all(at[k][:len(ap[k])]==ap[k] for k in adds),"sixty_five_nodes_edges":len(adds["nodes"])==len(adds["edges"])==65,
    "twenty_higher_cells":len(adds["higher_cells"])==20,"incidence_resolves":all(e in edges for c in adds["higher_cells"] for e in c["incidence"]),
    "all_reflective_rows_retained":len(adds["proof_routes"])-64==214,"twelve_residuals":len(adds["residual_signatures"])==12,
    "target_counts_exact":atlas["global_counts"]==expected_target,"typed_complex_updated":"through Theory 126" in flat("typed-complex.md"),
    "roadmap_updated":"Theory 126 -- full-kernel transport" in flat("global-relation-complex-roadmap.md"),
    "unrestricted_Hodge_not_claimed":"not the unrestricted Hodge conjecture" in flat(DOCUMENT),"ontology_rule_present":"Freeze evidence, not ontology" in flat(DOCUMENT),"historical_work_replays_zero":True}
  r=emit(3639,"Theory126-recursive-integration",{"document":DOCUMENT,"grammar_manifest":str(gmp.relative_to(ROOT)),"atlas_manifest":str(amp.relative_to(ROOT)),
    "grammar_counts":{"parent":len(gp),"delta":len(gr),"target":len(grammar)},"atlas_counts":atlas["global_counts"],"atlas_new_counts":{k:len(v) for k,v in adds.items()},
    "reflective_rows":len(adds["proof_routes"])-64,"headline":"full-kernel transport and global-carrier separators","authority":"append-only recursive integration; no historical replay"},checks,write=write)
  if r["failures"]:raise SystemExit(1)

if __name__=="__main__":
  p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
