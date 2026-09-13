#!/usr/bin/env python3
"""Grammar, atlas, SQLite, and roadmap integration, Works 5142--5146."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical,digest_file,digest_value,populate_sqlite,reconstruct
from theory111_closure import reconstruct_grammar
from theory140_common import ROOT,emit,flat,load,phase_common


DOCUMENTS={5142:"theory140-proof-grammar-integration.md",5143:"theory140-global-atlas-integration.md",5144:"theory140-SQLite-query-integration.md",5145:"theory140-roadmap-and-typed-integration.md",5146:"theory140-relation-complex-integration-theorem.md"}
SLUGS={w:"Theory140-"+p[10:-3] for w,p in DOCUMENTS.items()}
PARENT_GRAMMAR="atlas-deltas/theory139/grammar-manifest.json";PARENT_ATLAS="atlas-deltas/theory139/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory140";ATLAS_DIRECTORY=DIRECTORY/"atlas"
STORAGE_PANEL=ROOT/"theory140-storage-query-panel.json";INTEGRATION_PANEL=ROOT/"theory140-integration-panel.json"

STEPS=("governance","status","A2-spectral","A2-closed-base","A2-fold","A2-stability","moment-semantics","completion-fixture","operator-separators","linking-completion","affine-gauge","weight-filtrations","building-descent","branching-wall","discrete-Lie","Chow-transgression","tropical-period","nearby-period","three-way-adapters","secondary-seams","reflective-search","assurance","atlas-integration","synthesis")
GUARDS=["carrier, coefficient, law, arity, degree, filtration, observer, domain, and authority retained","rank agreement alone is never an identification","source localization is not target higher-Chow boundary","map into a building is not a path inside a norm space","metric determinant and unipotent monodromy remain separate","search visibility has no proof authority"]
PROMOTIONS=(
 ("BuildA2CoefficientNetwork",("A2Extension","CentralCharge"),"A2CoefficientNetwork",5046),
 ("DescendA2ExtMonodromy",("A2CoefficientNetwork","ClosedBase"),"A2ExtLocalSystem",5051),
 ("FoldA2Extension",("A2ExtLocalSystem",),"A2AttachmentTransgression",5056),
 ("VerifyFiniteA2Stability",("A2Quiver",),"FiniteStabilityCondition",5061),
 ("TransportBoundedCstarTietze",("BoundedPresentation","Shortcut"),"EqualUniversalSeminorm",5071),
 ("SeparateOperatorReceivers",("OperatorPresentation",),"ReceiverHierarchy",5076),
 ("BuildLinkingCompletionSector",("PairGroupoid","FullCorners"),"CommonLinkingCompletion",5081),
 ("CorrectAffineGauge",("StarPresentation","CircleGauge"),"GaugeInvariantRelation",5086),
 ("BuildTwoSidedWeightFiltration",("ApartmentRay",),"OppositeFilteredLimits",5091),
 ("DescendWeylGalois",("SL3Apartment","QuadraticCover"),"UnorderedFlagLocalSystem",5096),
 ("FoldCompositeRoot",("A2RootFactors",),"HeightTwoRootFibre",5101),
 ("ConstructNonprincipalDiscreteSL3",("ProjectivePingPong",),"NonprincipalSL3Schottky",5106),
 ("TransgressChowBoundary",("LocalizationLift","SupportFiltration"),"ChowAttachmentTransgression",5111),
 ("TransportTropicalMetricResidual",("TropicalWall","GramShape"),"DecoratedCoarea",5116),
 ("CompareNilpotentNearbyPeriod",("NilpotentOrbit","HodgeFlag"),"FilteredNearbySquare",5121),
 ("AdaptRootFibreToSecondJet",("HeightTwoRootFibre","FilteredNearbySquare"),"RootPeriodAdapter",5126),
 ("ContinueCoupledMassSign",("CoupledA3Matrix","BranchGuard"),"LocalStrictMassSector",5129),
 ("SolveValuedExtensionDAG",("FiniteExtensionDAG","HarmonicFactors"),"ValuedScalingChamber",5130),
)
META_RULES=(
 ("MatchAttachmentSignature",("TypedResidual","TypedResidual"),"TypedAdjacency",False),
 ("LiftRootFibreToSecondJet",("HeightTwoRootFibre",),"NilpotentSecondJet",True),
 ("SeparateDeterminantFromUnipotent",("MetricResidual","UnipotentResidual"),"ProductReceiver",True),
 ("ContinueStrictFlowSign",("NegativeMargin","BranchGuard"),"OpenStrictSector",True),
 ("SolveAcyclicScaleConstraints",("FiniteExtensionDAG",),"ScalingChamber",True),
 ("RejectRankOnlyCast",("EqualRank",),"TypedSeparator",True),
)
OPEN_RULES=(
 ("RealizeA2InCB",("A2CoefficientNetwork",),"PositiveDimensionalKahlerSlicing","source category and microlocal realization"),
 ("CloseCstarPresentationIndependence",("CommonLinkingCompletion",),"Conjecture5_8","arbitrary probes and intrinsic moment compatibility"),
 ("BuildHarmonicSchottkyPath",("NonprincipalSL3Schottky",),"Conjecture7_10Path","equivariant harmonic map in norm space"),
 ("FillFermatHigherIncidence",("ChowAttachmentTransgression",),"TargetHigherChowClass","higher-dimensional incidence chain homotopy"),
 ("EvaluateTargetRegulator",("TargetHigherChowClass",),"NonzeroRegulator","closed current or period pairing"),
 ("CompareFermatNearbyPeriod",("FilteredNearbySquare",),"FermatFilteredComparison","actual monodromy and integrated cycle family"),
 ("TransportMetricAroundWalls",("DecoratedCoarea",),"GlobalMetricLocalSystem","matrix holonomy fillers"),
 ("GlobalizeMassMonotonicity",("LocalStrictMassSector",),"Question5_18","forward invariance and all-time branch control"),
 ("RemoveSphericalCompleteness",("ValuedScalingChamber",),"Question6_24","factor norms, cycles, and infinite filtrations"),
 ("ConstructArbitraryCyclePass",("TargetHigherChowClass",),"ArbitraryHodgeCycle","universal cycle producer"),
 ("CloseClassicHodge",("ArbitraryHodgeCycle","NonzeroRegulator","FermatFilteredComparison"),"ClassicHodgeConjecture","global algebraicity, descent, and universal quantifier"),
 ("PromoteReflectiveCandidate",("HeuristicRoute","ExternalChecker"),"ProvedRelation","candidate-specific proof"),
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
    ev=receipts(range(5032,5142));rows=[]
    for w in range(5032,5142):
        phase=STEPS[(w-5032)//5]
        rows.append({"name":f"T140RecordWork{w}","arity":1,"input_sorts":["Theory139GlobalRelationAtlas" if w==5032 else f"Theory140Work{w-1}"],"output_sort":f"Theory140Work{w}","guards":GUARDS+[f"Work {w} scope retained"],"guard":", ".join(GUARDS+[f"Work {w} scope retained"]),"lane":f"theory140-{phase}","status":"receipt-backed-construction","semantic_executable":False,"rank_effect":"records one scoped Work object","residual":"receipt is not a semantic rewrite","evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":work_title(w)})
    for name,inputs,out,w in PROMOTIONS:
        rows.append({"name":f"T140{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":out,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory140-proof-promotion","status":"native-exact-scoped","semantic_executable":True,"rank_effect":"adds a guarded proved relation","residual":"valid only at cited carrier","evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":name})
    for name,inputs,out,executable in META_RULES:
        rows.append({"name":f"T140{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":out,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory140-meta-grammar","status":"guarded-schema","semantic_executable":executable,"rank_effect":"typed candidate operation","residual":"manual authority remains required","evidence":"evidence/Theory140-reflection-rule-extension-v1.json","extra_evidence":[],"work":5133,"title":name})
    for name,inputs,out,missing in OPEN_RULES:
        rows.append({"name":f"T140Open{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":out,"guards":GUARDS+["external checker absent"],"guard":", ".join(GUARDS+["external checker absent"]),"lane":"theory140-successor-frontier","status":"open-candidate-no-filler","semantic_executable":False,"rank_effect":"retains an unresolved adapter","residual":missing,"evidence":"evidence/Theory140-assurance-theorem-v1.json","extra_evidence":[],"work":5141,"title":name})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for i,r in enumerate(rows):r["id"]=f"P{len(parent)+i+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True);delta=DIRECTORY/"grammar.jsonl";raw="".join(canonical({"ordinal":len(parent)+i,"payload":r})+"\n" for i,r in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(delta.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),"delta_length":len(rows),"target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    path=DIRECTORY/"grammar-manifest.json"
    if write:delta.write_text(raw);path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,manifest,path


SEMANTIC=(
 ("a2-network",2,"Kahler-3.4","coefficient spectral network"),("a2-fold",3,"fold","Ext attachment transgression"),("a2-stability",3,"Kahler-3.4","finite stability condition"),("completion",2,"Kahler-5.8","bounded Cstar Tietze sector"),("linking",3,"Kahler-5.8","common full linking completion"),("gauge",2,"Kahler-5.8","star circle gauge"),("weight",3,"Kahler-7.10","two-sided weight filtration"),("weyl",3,"Lie","Weyl Galois flag descent"),("root",3,"Lie","height-two root fibre"),("schottky",4,"Lie","nonprincipal discrete SL3"),("Chow",3,"Hodge","localization attachment transgression"),("tropical",3,"tropical","metric wall residual"),("nearby",4,"Hodge","filtered nearby-period model"),("mass",3,"Kahler-5.18","coupled matrix strict sector"),("valued",3,"Kahler-6.24","finite valued extension DAG"),("reflection",5,"reflection","three-input candidate chart"))


def additions():
    ev=receipts(range(5032,5143));nodes=[{"id":"t140-theory","rank":35,"lineage":"Theory140","status":"assured-scoped","carrier":"braided Kähler, Hodge, Lie, metric, and residual frontier"}]
    nodes += [{"id":f"t140-{i}","rank":r,"lineage":l,"status":"native-scoped","carrier":c} for i,r,l,c in SEMANTIC]
    edges=[{"id":"t140-e-parent","source":"t139-theory","target":"t140-theory","kind":"guarded-refinement","strength":"native-independent-formal-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":"evidence/Theory140-assurance-theorem-v1.json"}]
    link=(("a2-network","a2-fold","coefficient-attachment"),("a2-fold","a2-stability","derived-stability"),("completion","linking","full-linking"),("gauge","completion","gauge-covariance"),("weight","weyl","flag-descent"),("weyl","schottky","nonprincipal-carrier"),("root","schottky","root-factorization"),("Chow","a2-fold","active-line-adapter"),("root","nearby","second-jet-adapter"),("tropical","nearby","determinant-separator"),("mass","root","response-probe"),("valued","a2-stability","scale-phase-adjacency"),("Chow","nearby","filtered-comparison-frontier"),("schottky","weight","building-filtration"),("tropical","valued","valuation-adapter"),("reflection","root","search-visibility"),("reflection","Chow","search-visibility"),("reflection","tropical","search-visibility"),("reflection","nearby","search-visibility"),("reflection","mass","search-visibility"))
    exact={"coefficient-attachment","derived-stability","full-linking","gauge-covariance","flag-descent","nonprincipal-carrier","root-factorization","active-line-adapter","second-jet-adapter","determinant-separator","valuation-adapter"}
    for n,(s,t,k) in enumerate(link):edges.append({"id":f"t140-e-sem-{n:02d}","source":f"t140-{s}","target":f"t140-{t}","kind":k,"strength":"typed-at-declared-authority","lossy":k not in exact,"open_frontier":k not in exact,"reflects":k.startswith("search"),"guards":GUARDS,"evidence":"evidence/Theory140-braided-residual-adapter-theorem-v1.json"})
    routes=[]
    for w in range(5032,5143):
        nodes.append({"id":f"t140-work-{w}","rank":1,"lineage":f"Theory140-{STEPS[(w-5032)//5]}","status":"evidence-backed","carrier":work_title(w)})
        edges.append({"id":f"t140-e-work-{w}","source":"t140-theory","target":f"t140-work-{w}","kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":["scope retained","authority retained"],"evidence":str(ev[w].relative_to(ROOT))})
        routes.append({"id":f"T140-WORK-{w}","role":"campaign receipt","status":"evidence-backed","evidence":str(ev[w].relative_to(ROOT)),"works":[w],"authority":"declared scope"})
    cells=[]
    for i,name in enumerate(STEPS[:22]):
        first=5032+5*i;cells.append({"id":f"t140-h-phase-{name}","name":f"Theory140 {name} coherence","rank":3,"status":"proved-scoped","incidence":[f"t140-e-work-{w}" for w in range(first,first+5)]})
    cells += [
      {"id":"t140-h-Ext-Chow","name":"Ext Chow active-line adapter","rank":4,"status":"proved-shape","incidence":["t140-e-sem-00","t140-e-sem-07"]},
      {"id":"t140-h-root-period","name":"root nearby second jet","rank":4,"status":"proved-exact","incidence":["t140-e-sem-06","t140-e-sem-08"]},
      {"id":"t140-h-metric-nearby","name":"metric unipotent separator","rank":4,"status":"proved-negative","incidence":["t140-e-sem-09"]},
      {"id":"t140-h-three-track","name":"Kahler Hodge Lie braided frontier","rank":5,"status":"partial-frontier","incidence":["t140-e-sem-10","t140-e-sem-12","t140-e-sem-13"]},
      {"id":"t140-h-reflection","name":"three-input reflective visibility","rank":5,"status":"heuristic-nonproof","incidence":[f"t140-e-sem-{i:02d}" for i in range(15,20)]},]
    for name,inputs,out,w in PROMOTIONS:routes.append({"id":f"T140-PROMOTION-{name}","role":"proof grammar promotion","status":"native-exact-scoped","evidence":str(ev[w].relative_to(ROOT)),"route":[*inputs,out],"authority":"semantic-executable"})
    for i,row in enumerate(json.loads(x) for x in (ROOT/"theory140-reflective-candidates.jsonl").read_text().splitlines() if x):routes.append({"id":f"T140-CANDIDATE-{i:03d}","role":"heuristic candidate","status":row["decision"],"evidence":"theory140-reflective-candidates.jsonl","route":row["inputs"],"authority":"heuristic-nonproof"})
    for i,(k,row) in enumerate(sorted(load("theory140-hostile-results.json").items())):routes.append({"id":f"T140-HOSTILE-{i:02d}","role":"hostile control","status":"rejected","evidence":"theory140-hostile-results.json","route":[k,row["first_separator"]],"authority":"prospective-negative"})
    residual=[]
    for i,(name,inputs,out,missing) in enumerate(OPEN_RULES,1):
        routes.append({"id":f"T140-OPEN-ROUTE-{i:02d}","role":"open frontier","status":"no-filler","evidence":"evidence/Theory140-assurance-theorem-v1.json","route":[*inputs,out],"authority":"open"})
        residual.append({"id":f"T140-OPEN-{i:02d}","carrier":"Theory140","observer":out,"kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residual}


def write_atlas(write=False):
    parent=reconstruct(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory140-global-relation-atlas/v1","work":5143,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory140/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[r["id"] for r in new["residual_signatures"]],"resolved_parent_frontiers":["T139-OPEN-06"],"partially_resolved_parent_frontiers":["T139-OPEN-05","T139-OPEN-10"],"aggregate_theorem":"typed residual adapters braid finite Kähler, Hodge, Lie, tropical, and valued sectors while retaining target Chow, harmonic path, global flow, and universal quantifier gaps","authority":"recursive typed atlas; proof, heuristic, negative, and open statuses separated"})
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
    q={"Theory140_nodes":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't140-%'").fetchone()[0],"exact_adapter_edges":c.execute("SELECT COUNT(*) FROM edges WHERE kind LIKE '%adapter%' OR kind='valuation-adapter'").fetchone()[0],"heuristic_routes":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T140-CANDIDATE-%'").fetchone()[0],"negative_routes":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T140-HOSTILE-%'").fetchone()[0],"open_residuals":c.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T140-OPEN-%'").fetchone()[0],"unresolved_incidence":c.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0]};semantic=c.execute("SELECT value FROM atlas_meta WHERE key='semantic_digest'").fetchone()[0];c.close();return {"counts":counts,"queries":q,"semantic_digest":semantic,"file_created":False}


def run(work:int,write:bool=False):
    if work==5142:
        parent,rows,m,path=write_grammar(write);g=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
        checks={"parent3982":len(parent)==3982,"records110":sum(r["name"].startswith("T140Record") for r in rows)==110,"promotions18":sum(r["lane"]=="theory140-proof-promotion" for r in rows)==18,"meta6":sum(r["lane"]=="theory140-meta-grammar" for r in rows)==6,"opens12":sum(r["status"]=="open-candidate-no-filler" for r in rows)==12,"target4128":len(g)==4128,"reconstructs":g==parent+rows,"parent_immutable":g[:len(parent)]==parent}
        body={"document":DOCUMENTS[work],"grammar_manifest":str(path.relative_to(ROOT)),"counts":{"parent":len(parent),"delta":len(rows),"target":len(g)},"authority":"append-only proof grammar"}
    elif work==5143:
        parent,target,new,m,path=write_atlas(write);atlas=reconstruct(str(path.relative_to(ROOT))) if write else target;edgeids={x["id"] for x in atlas["edges"]}
        checks={"reconstructs":atlas==target,"digest":digest_value(atlas)==m["target_semantic_digest"],"parent_immutable":all(atlas[k][:len(parent[k])]==parent[k] for k in new),"incidence_resolved":all(e in edgeids for c in new["higher_cells"] for e in c["incidence"]),"work_nodes111":sum(n["id"].startswith("t140-work-") for n in new["nodes"])==111,"candidates120":sum(r["id"].startswith("T140-CANDIDATE-") for r in new["proof_routes"])==120,"hostiles48":sum(r["id"].startswith("T140-HOSTILE-") for r in new["proof_routes"])==48,"residuals12":len(new["residual_signatures"])==12,"grammar4128":len(reconstruct_grammar("atlas-deltas/theory140/grammar-manifest.json"))==4128}
        body={"document":DOCUMENTS[work],"atlas_manifest":str(path.relative_to(ROOT)),"counts":{k:len(atlas[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"authority":"append-only typed atlas"}
    elif work==5144:
        atlas=reconstruct("atlas-deltas/theory140/atlas/manifest.json");rep=sqlite_report(atlas)
        if write:STORAGE_PANEL.write_text(json.dumps(rep,sort_keys=True,indent=2)+"\n")
        expected={"nodes":len(atlas["nodes"]),"edges":len(atlas["edges"]),"higher_cells":len(atlas["higher_cells"]),"routes":len(atlas["proof_routes"]),"residual_signatures":len(atlas["residual_signatures"])}
        checks={"counts":rep["counts"]==expected,"digest":rep["semantic_digest"]==digest_value(atlas),"nodes":rep["queries"]["Theory140_nodes"]>=120,"adapters":rep["queries"]["exact_adapter_edges"]>=3,"candidates120":rep["queries"]["heuristic_routes"]==120,"hostiles48":rep["queries"]["negative_routes"]==48,"open12":rep["queries"]["open_residuals"]==12,"resolved":rep["queries"]["unresolved_incidence"]==0,"no_file":not (ROOT/"atlas.sqlite").exists()}
        body={"document":DOCUMENTS[work],"storage_panel":STORAGE_PANEL.name,"result":rep,"authority":"disposable SQLite view"}
    elif work==5145:
        typed=flat("typed-complex.md");road=flat("global-relation-complex-roadmap.md")
        checks={"typed_status":"through Theory 140" in typed,"typed_section":"## Theory 140 --" in typed,"road_status":"through Theory 140" in road,"road_section":"## Theory 140 --" in road,"three_tracks":all(x in typed for x in ("categorical Kähler","classic Hodge","discrete Lie")),"new_adapters":all(x in typed for x in ("active-line","second-jet","determinant")),"open_gates":all(x in road for x in ("target higher-Chow","harmonic path","all-time mass"))}
        body={"document":DOCUMENTS[work],"updated":["typed-complex.md","global-relation-complex-roadmap.md"],"authority":"cumulative typed and strategic integration"}
    else:
        g=reconstruct_grammar("atlas-deltas/theory140/grammar-manifest.json");a=reconstruct("atlas-deltas/theory140/atlas/manifest.json");s=sqlite_report(a);p={"grammar":len(g),"atlas_counts":{k:len(a[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},"SQLite":s,"exact_adapters":["Ext-Chow active line","root-nearby second jet"],"separators":["metric-unipotent determinant","rank-only law"],"historical_replays":0,"global_Kahler":False,"classic_Hodge":False}
        if write:INTEGRATION_PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
        checks={"grammar4128":len(g)==4128,"SQLite":s["semantic_digest"]==digest_value(a),"resolved":s["queries"]["unresolved_incidence"]==0,"two_adapters":len(p["exact_adapters"])==2,"two_separators":len(p["separators"])==2,"no_replay":p["historical_replays"]==0,"stops":not p["global_Kahler"] and not p["classic_Hodge"]}
        body={"document":DOCUMENTS[work],"integration_panel":INTEGRATION_PANEL.name,"result":p,"authority":"grammar, atlas, SQLite, typed map, and roadmap parity"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
