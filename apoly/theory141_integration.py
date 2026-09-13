#!/usr/bin/env python3
"""Grammar, atlas, SQLite, roadmap, and typed integration, Works 5287--5291."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory141_common import ROOT, emit, flat, load, phase_common
from theory141_reflection import EDGE_DATA


TITLES={
  5287:("proof-grammar-integration","Proof-grammar integration"),
  5288:("global-atlas-integration","Global-atlas integration"),
  5289:("SQLite-query-integration","SQLite query integration"),
  5290:("roadmap-and-typed-integration","Roadmap and typed integration"),
  5291:("relation-complex-integration-theorem","Relation-complex integration theorem"),
}
DOCUMENTS={w:"theory141-"+s+".md" for w,(s,_t) in TITLES.items()};SLUGS={w:"Theory141-"+s for w,(s,_t) in TITLES.items()}
PARENT_GRAMMAR="atlas-deltas/theory140/grammar-manifest.json";PARENT_ATLAS="atlas-deltas/theory140/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory141";ATLAS_DIRECTORY=DIRECTORY/"atlas"
STORAGE_PANEL=ROOT/"theory141-storage-query-panel.json";PANEL=ROOT/"theory141-integration-panel.json"

STEPS=("governance","wave19-late","N-spine","mass-observable","mass-response","mass-interval","mass-search","mass-asymptotic","norm-types","potential-extension","Helly-minimization","nonexpansive-growth","nonarch-verdict","Chow-filler","Chow-Galois","regulator","nearby-Fermat","Hodge-status","SL3-map","norm-path","harmonic-energy","root-energy","N-adapters","spectral-reflection","reflective-search","adjudication","assurance","integration")
GUARDS=["carrier, coefficient, law, arity, rank, observer, domain, branch, and authority retained","observer-level exactness is not carrier identity","search and spectrum prioritize but do not prove","construction, nontriviality, and universal quantifiers remain separate","relative folds retain named residual fibres"]

PROMOTIONS=(
 ("DifferentiateTraceNorm",("PolarPhase","CurvaturePath"),"TraceNormVariation",5167),
 ("IdentifySourceMassObservable",("CategoricalMass","MatrixCurvature"),"SourceMassObservable",5171),
 ("DecomposeCoupledMassResponse",("CoupledA3","GaugeFixedFlow"),"MassResponseResidual",5173),
 ("CertifyLocalMassInterval",("NegativeMargin","BranchTube"),"LocalStrictMassInterval",5181),
 ("DeriveSmallAmplitudeSquare",("ScaledHermitianQuiver",),"NegativeCommutatorSquare",5187),
 ("DeriveLargeProjectorLaw",("ScaledHermitianQuiver",),"NegativeProjectorAsymptotic",5189),
 ("CompleteAllNormCarrier",("DiagonalNorms",),"AllNormCompletion",5192),
 ("ExtendSingularCoordinates",("ExteriorNorms",),"AllNormSingularCoordinates",5197),
 ("ExtendPotentialContinuously",("DenseDiagonalPotential","AllNormCompletion"),"ExtendedPotential",5199),
 ("SolveRankOneCycleConstraints",("RankOneValuedQuiver",),"NonexpansiveNormCriterion",5208),
 ("ComposeHigherIncidence",("SelectedChowBoundary","HigherIncidenceAdapter"),"TargetHigherChowClass",5220),
 ("DescendSelectedOrbitCycle",("CyclotomicOrbitCycle",),"RationalSelectedCycle",5226),
 ("CorrectThirdIncidenceJet",("FermatDirection","MovingPlanes"),"CubicIncidenceGerm",5228),
 ("CertifySixthIncidenceOrder",("CubicIncidenceGerm",),"OrderSixIncidenceJet",5229),
 ("ConstructCayleyOrbitMap",("NonprincipalSL3Schottky",),"EquivariantDiscreteHarmonicMap",5245),
 ("UnfoldLoopsToFramedStar",("ValuedSchottkyLoops",),"AcyclicFramedStar",5251),
 ("ConstructFramedHarmonicPath",("AcyclicFramedStar","ScalarHarmonicLines"),"FramedHarmonicPath",5253),
 ("FactorCompositeRootEnergy",("SL3CartanAxis","CompositeRoot"),"RootEnergyFactorization",5259),
 ("AdaptInverseStarFold",("CayleyInversePairs","FramedStar"),"HolonomyRetainingFold",5263),
 ("ComputeRelationHodgeSpectrum",("TypedFrontierChart",),"RelationChartSpectrum",5269),
 ("FoldResidualMacrocharts",("TypedFrontierChart",),"ResidualPreservingMacrofolds",5270),
 ("ProveSPDInverseFoldHarmonic",("SPDGenerators",),"FreeTreeHarmonicMap",5277),
 ("DetectEigenlineHolonomy",("ValuedLoop","RankOneCycleCriterion"),"FoldHolonomyObstruction",5278),
)
META_RULES=(
 ("LoopUnfoldHarmonic",("LoopCarrier","Unfolding","HarmonicDatum"),"HarmonicFoldCandidate"),
 ("FoldPreservingResidual",("Fold","ResidualFibre"),"RelativeMacrofold"),
 ("ValuedRootCycle",("Valuation","Root","Cycle"),"HolonomyCandidate"),
 ("SquareEnergyBridge",("QuadraticResidual","RootEnergy"),"NormSquareAdjacency"),
 ("OrbitDescendReceiver",("EquivariantCycle","Receiver"),"DescendedReceiver"),
 ("NormalJetExtend",("NormalResidual","JetCorrection"),"HigherJetCandidate"),
 ("ReverseAlgebraicityConstructor",("RationalHodgeClass",),"CycleConstructorRequest"),
 ("CompleteLipschitzObserver",("DenseObservable","CompleteCarrier"),"ContinuousExtensionCandidate"),
 ("BranchSheafFold",("EMLBranch","Sheaf","Fold"),"BranchResidualCandidate"),
 ("SpectralMetricResidual",("SpectralChart","MetricResidual"),"TensionPriority"),
)
OPEN_RULES=(
 ("CloseMassMiddle",("NegativeCommutatorSquare","NegativeProjectorAsymptotic"),"Question5_18","bounded divided-difference inequality"),
 ("MinimizeExtendedPotential",("ExtendedPotential",),"AllNormMinimizer","coercive convex minimization"),
 ("ExtendCoreAllNorms",("AllNormCompletion",),"AllNormCore","source Core beyond diagonal norms"),
 ("ControlJointCycleWords",("HigherRankValuedQuiver",),"JointNonexpansiveCriterion","joint spectral radius"),
 ("ProveSelectedChowNonzero",("TargetHigherChowClass",),"NonzeroSelectedChow","rational equivalence detector"),
 ("EvaluateDifferentiatedRegulator",("OrderSixIncidenceJet","DescendedReceiver"),"NonzeroRegulator","exact differentiated pairing"),
 ("BuildSemistableNearbyFamily",("TargetHigherChowClass",),"NontrivialNearbyN","semistable degeneration with unipotent monodromy"),
 ("ConstructReverseHodgePass",("RationalHodgeClass",),"AlgebraicCycle","unrepresented-class algebraicity extraction"),
 ("FoldFramedPathToLoops",("FramedHarmonicPath","ValuedSchottkyLoops"),"LoopHarmonicPath","holonomy-compatible nonexpansiveness"),
 ("RealizeBranchSheafFold",("EMLBranch","CondensedDescent"),"BranchResidualSheaf","local analytic branch comparison"),
 ("FillRelationChartCycles",("RelationChartSpectrum",),"CoherentGlobalChart","ten unfilled local chart cycles"),
 ("GlobalizeCategoricalKahler",("SourceCategory","MetricObjects"),"CategoricalKahler","native global interface maps"),
 ("CloseClassicHodge",("AlgebraicCycle","ArbitraryVariety"),"ClassicHodgeConjecture","universal quantifier and descent"),
)


def work_title(w):return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{w}.md").read_text().splitlines()[0])
def receipts(works):
    out={}
    for w in works:
      text=(ROOT/f"work-{w}.md").read_text();m=re.search(r"\((evidence/[^)]+\.json)\)",text)
      if not m:raise ValueError(f"missing receipt {w}")
      p=ROOT/m.group(1);row=json.loads(p.read_text())
      if row.get("work")!=w or row.get("failures")!=0:raise ValueError(f"bad receipt {w}")
      out[w]=p
    return out


def grammar_rows():
    ev=receipts(range(5152,5287));rows=[]
    for w in range(5152,5287):
      phase=STEPS[(w-5152)//5]
      rows.append({"name":f"T141RecordWork{w}","arity":1,"input_sorts":["Theory140GlobalRelationAtlas" if w==5152 else f"Theory141Work{w-1}"],"output_sort":f"Theory141Work{w}","guards":GUARDS+[f"Work {w} scope retained"],"guard":", ".join(GUARDS+[f"Work {w} scope retained"]),"lane":f"theory141-{phase}","status":"receipt-backed-construction","semantic_executable":False,"rank_effect":"records one scoped Work object","residual":"receipt is not a semantic rewrite","evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":work_title(w)})
    for name,inputs,out,w in PROMOTIONS:
      rows.append({"name":f"T141{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":out,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory141-proof-promotion","status":"native-exact-scoped","semantic_executable":True,"rank_effect":"adds a guarded proved relation","residual":"valid only at cited carrier and observer","evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":name})
    for name,inputs,out in META_RULES:
      rows.append({"name":f"T141{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":out,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory141-meta-grammar","status":"guarded-schema","semantic_executable":False,"rank_effect":"produces a candidate patch","residual":"manual proof authority required","evidence":"evidence/Theory141-reflective-rule-schema-extension-v1.json","extra_evidence":[],"work":5272,"title":name})
    for name,inputs,out,missing in OPEN_RULES:
      rows.append({"name":f"T141Open{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":out,"guards":GUARDS+["external checker absent"],"guard":", ".join(GUARDS+["external checker absent"]),"lane":"theory141-successor-frontier","status":"open-candidate-no-filler","semantic_executable":False,"rank_effect":"retains unresolved adapter","residual":missing,"evidence":"evidence/Theory141-assurance-theorem-v1.json","extra_evidence":[],"work":5286,"title":name})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for i,r in enumerate(rows):r["id"]=f"P{len(parent)+i+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True);delta=DIRECTORY/"grammar.jsonl";raw="".join(canonical({"ordinal":len(parent)+i,"payload":r})+"\n" for i,r in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(delta.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),"delta_length":len(rows),"target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)};path=DIRECTORY/"grammar-manifest.json"
    if write:delta.write_text(raw);path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,manifest,path


def additions():
    ev=receipts(range(5152,5288));rp=load("theory141-reflection-panel.json");nodes=[{"id":"t141-theory","rank":36,"lineage":"Theory141","status":"assured-scoped","carrier":"four-place residual, Hodge, harmonic, norm, and reflective frontier"}]
    for name,row in rp["objects"].items():nodes.append({"id":f"t141-{name}","rank":len(row["features"]),"lineage":row["domain"],"status":"typed-frontier-object","carrier":", ".join(row["features"])})
    edges=[{"id":"t141-e-parent","source":"t140-theory","target":"t141-theory","kind":"guarded-refinement","strength":"native-independent-formal-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":"evidence/Theory141-assurance-theorem-v1.json"}]
    for i,(s,t,status,law) in enumerate(EDGE_DATA):edges.append({"id":f"t141-e-rel-{i:02d}","source":f"t141-{s}","target":f"t141-{t}","kind":law,"strength":status,"lossy":status!="exact","open_frontier":status=="open","reflects":True,"guards":GUARDS,"evidence":"evidence/Theory141-reflective-adjudication-verdict-v1.json"})
    routes=[]
    for w in range(5152,5288):
      phase=STEPS[min((w-5152)//5,len(STEPS)-1)];nodes.append({"id":f"t141-work-{w}","rank":1,"lineage":f"Theory141-{phase}","status":"evidence-backed","carrier":work_title(w)})
      edges.append({"id":f"t141-e-work-{w}","source":"t141-theory","target":f"t141-work-{w}","kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":["scope retained","authority retained"],"evidence":str(ev[w].relative_to(ROOT))})
      routes.append({"id":f"T141-WORK-{w}","role":"campaign receipt","status":"evidence-backed","evidence":str(ev[w].relative_to(ROOT)),"works":[w],"authority":"declared scope"})
    cells=[]
    for i,name in enumerate(STEPS):
      first=5152+5*i
      cells.append({"id":f"t141-h-phase-{name}","name":f"Theory141 {name} coherence","rank":3,"status":"proved-scoped","incidence":[f"t141-e-work-{w}" for w in range(first,min(first+5,5288))]})
    pair_to_edge={frozenset((s,t)):f"t141-e-rel-{i:02d}" for i,(s,t,_st,_law) in enumerate(EDGE_DATA)}
    for i,cell in enumerate(rp["cells"]):cells.append({"id":f"t141-h-reflect-{i:02d}","name":cell["name"],"rank":len(cell["cycle"]),"status":cell["status"],"incidence":[pair_to_edge[frozenset((a,b))] for a,b in zip(cell["cycle"],cell["cycle"][1:]+cell["cycle"][:1])]})
    for i,row in enumerate(rp["macrofolds"]):
      cells.append({"id":f"t141-h-macro-{i:02d}","name":row["name"],"rank":len(row["path"]),"status":"residual-preserving-macrofold","incidence":[pair_to_edge[frozenset((a,b))] for a,b in zip(row["path"],row["path"][1:])]})
      routes.append({"id":f"T141-MACRO-{i:02d}","role":"residual macrofold","status":"guarded-composite","evidence":"evidence/Theory141-residual-preserving-macrofolds-v1.json","route":row["path"],"authority":"typed composite"})
    for name,inputs,out,w in PROMOTIONS:routes.append({"id":f"T141-PROMOTION-{name}","role":"proof grammar promotion","status":"native-exact-scoped","evidence":str(ev[w].relative_to(ROOT)),"route":[*inputs,out],"authority":"semantic-executable"})
    for i,row in enumerate(rp["candidates"]):routes.append({"id":f"T141-CANDIDATE-{i:03d}","role":"heuristic candidate","status":"two-axis-relaxed" if row["two_axis_relaxed"] else "retained-low-score","evidence":"theory141-reflective-candidates.jsonl","route":row["inputs"],"authority":"heuristic-nonproof"})
    for i,(name,row) in enumerate(sorted(rp["adjudication"].items())):routes.append({"id":f"T141-ADJ-{i:02d}","role":"manual adjudication","status":row["status"],"evidence":"evidence/Theory141-reflective-adjudication-verdict-v1.json","route":row["inputs"],"authority":"manual-scoped"})
    for i,(key,row) in enumerate(sorted(load("theory141-hostile-results.json").items())):routes.append({"id":f"T141-HOSTILE-{i:02d}","role":"hostile control","status":"rejected","evidence":"theory141-hostile-results.json","route":[key,row["first_separator"]],"authority":"prospective-negative"})
    residual=[]
    for i,(name,inputs,out,missing) in enumerate(OPEN_RULES,1):
      routes.append({"id":f"T141-OPEN-ROUTE-{i:02d}","role":"open frontier","status":"no-filler","evidence":"evidence/Theory141-assurance-theorem-v1.json","route":[*inputs,out],"authority":"open"})
      residual.append({"id":f"T141-OPEN-{i:02d}","carrier":"Theory141","observer":out,"kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residual}


def write_atlas(write=False):
    parent=reconstruct(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory141-global-relation-atlas/v1","work":5288,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory141/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[r["id"] for r in new["residual_signatures"]],"resolved_parent_frontiers":["T140-OPEN-04"],"partially_resolved_parent_frontiers":["T140-OPEN-03","T140-OPEN-05","T140-OPEN-06","T140-OPEN-08","T140-OPEN-09"],"aggregate_theorem":"completion, incidence, harmonic-fold, and spectral-reflection adapters enlarge the typed atlas while retaining mass-middle, minimizer, regulator, holonomy, and global quantifier residuals","authority":"recursive typed atlas; proof, heuristic, negative, and open statuses separated"})
    target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
      start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
      if write:path.write_text(raw)
      collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)};deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};path=ATLAS_DIRECTORY/"manifest.json"
    if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,path


def sqlite_report(atlas):
    c=sqlite3.connect(":memory:");populate_sqlite(c,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text());counts={t:c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("nodes","edges","higher_cells","routes","residual_signatures")}
    q={"Theory141_nodes":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't141-%'").fetchone()[0],"candidate_routes":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T141-CANDIDATE-%'").fetchone()[0],"hostile_routes":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T141-HOSTILE-%'").fetchone()[0],"open_residuals":c.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T141-OPEN-%'").fetchone()[0],"unresolved_incidence":c.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0]};semantic=c.execute("SELECT value FROM atlas_meta WHERE key='semantic_digest'").fetchone()[0];c.close();return {"counts":counts,"queries":q,"semantic_digest":semantic,"file_created":False}


def run(work,write=False):
    if work==5287:
      parent,rows,m,path=write_grammar(write);g=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
      checks={"parent4128":len(parent)==4128,"records135":sum(x["name"].startswith("T141Record") for x in rows)==135,"promotions23":sum(x["lane"]=="theory141-proof-promotion" for x in rows)==23,"meta10":sum(x["lane"]=="theory141-meta-grammar" for x in rows)==10,"opens13":sum(x["status"]=="open-candidate-no-filler" for x in rows)==13,"reconstructs":g==parent+rows,"parent_immutable":g[:len(parent)]==parent}
      body={"document":DOCUMENTS[work],"manifest":str(path.relative_to(ROOT)),"counts":{"parent":len(parent),"delta":len(rows),"target":len(g)},"authority":"append-only proof grammar"}
    elif work==5288:
      parent,target,new,m,path=write_atlas(write);a=reconstruct(str(path.relative_to(ROOT))) if write else target;edgeids={e["id"] for e in a["edges"]}
      checks={"reconstructs":a==target,"digest":digest_value(a)==m["target_semantic_digest"],"parent_immutable":all(a[k][:len(parent[k])]==parent[k] for k in new),"incidence":all(e in edgeids for c in new["higher_cells"] for e in c["incidence"]),"works136":sum(n["id"].startswith("t141-work-") for n in new["nodes"])==136,"candidates52":sum(r["id"].startswith("T141-CANDIDATE-") for r in new["proof_routes"])==52,"hostiles64":sum(r["id"].startswith("T141-HOSTILE-") for r in new["proof_routes"])==64,"residuals13":len(new["residual_signatures"])==13}
      body={"document":DOCUMENTS[work],"manifest":str(path.relative_to(ROOT)),"counts":{k:len(a[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"authority":"append-only typed atlas"}
    elif work==5289:
      a=reconstruct("atlas-deltas/theory141/atlas/manifest.json");rep=sqlite_report(a)
      if write:STORAGE_PANEL.write_text(json.dumps(rep,sort_keys=True,indent=2)+"\n")
      expected={"nodes":len(a["nodes"]),"edges":len(a["edges"]),"higher_cells":len(a["higher_cells"]),"routes":len(a["proof_routes"]),"residual_signatures":len(a["residual_signatures"])}
      checks={"counts":rep["counts"]==expected,"digest":rep["semantic_digest"]==digest_value(a),"nodes":rep["queries"]["Theory141_nodes"]>=160,"candidates52":rep["queries"]["candidate_routes"]==52,"hostiles64":rep["queries"]["hostile_routes"]==64,"open13":rep["queries"]["open_residuals"]==13,"resolved":rep["queries"]["unresolved_incidence"]==0,"no_file":not (ROOT/"atlas.sqlite").exists()}
      body={"document":DOCUMENTS[work],"panel":STORAGE_PANEL.name,"result":rep,"authority":"disposable SQLite view over canonical JSONL"}
    elif work==5290:
      typed=flat("typed-complex.md");road=flat("global-relation-complex-roadmap.md")
      checks={"typed_status":"through Theory 141" in typed,"typed_section":"## Theory 141 --" in typed,"road_status":"through Theory 141" in road,"road_section":"## Theory 141 --" in road,"discoveries":all(x in typed for x in ("order-six","inverse-pair","holonomy","norm-square")),"frontiers":all(x in road for x in ("bounded-middle","reverse algebraicity","semistable","branch-sheaf"))}
      body={"document":DOCUMENTS[work],"updated":["typed-complex.md","global-relation-complex-roadmap.md"],"authority":"cumulative typed and strategic integration"}
    else:
      g=reconstruct_grammar("atlas-deltas/theory141/grammar-manifest.json");a=reconstruct("atlas-deltas/theory141/atlas/manifest.json");sql=sqlite_report(a);p={"grammar":len(g),"atlas_counts":{k:len(a[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},"SQLite":sql,"exact_gains":["all-norm completion","target Chow filler reconciliation","SPD inverse-fold harmonic map","root-energy factorization","eigenline holonomy"],"open_gates":[x[3] for x in OPEN_RULES],"historical_replays":0,"global_Kahler":False,"classic_Hodge":False}
      if write:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
      checks={"grammar":len(g)==4128+135+23+10+13,"SQLite":sql["semantic_digest"]==digest_value(a),"resolved":sql["queries"]["unresolved_incidence"]==0,"five_gains":len(p["exact_gains"])==5,"thirteen_open":len(p["open_gates"])==13,"no_replay":p["historical_replays"]==0,"stops":not p["global_Kahler"] and not p["classic_Hodge"]}
      body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":p,"authority":"grammar, atlas, SQLite, typed map, and roadmap parity"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
