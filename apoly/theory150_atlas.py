#!/usr/bin/env python3
"""Append-only Theory 150 grammar and atlas integration, Works 6895--6896."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical,digest_file,digest_value,populate_sqlite,reconstruct
from federated_atlas import FederatedAtlas
from theory111_closure import reconstruct_grammar
from theory150_common import ROOT,emit,materialize,phase_common


ENTRIES={
 6895:("theory150-grammar-delta.md","Theory 150 grammar delta","The append-only grammar records 193 campaign receipts, twenty-two scoped results and separators, seven strict or relaxed reflective routes, and ten open successor ports. Membership provides search syntax, never mathematical authority."),
 6896:("theory150-atlas-integration.md","Theory 150 global-atlas integration","Theory 150 is appended over the Theory 149 root. Every Work, result, interaction, alternate path, independent check, formal shadow, hostile separator, and open residual remains addressable; recursive JSONL, lazy federation, and SQLite have identical semantics."),
}
SLUGS={w:"Theory150-"+d[10:-3] for w,(d,_,_) in ENTRIES.items()}
PARENT_GRAMMAR="atlas-deltas/theory149/grammar-manifest.json";PARENT_ATLAS="atlas-deltas/theory149/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory150";ATLAS_DIRECTORY=DIRECTORY/"atlas"
GRAMMAR_PANEL=ROOT/"theory150-grammar-integration-panel.json";ATLAS_PANEL=ROOT/"theory150-atlas-integration-panel.json"

PHASES=(("governance",6702,6721),("bivariation",6722,6751),("log-surface",6752,6781),
        ("K2",6782,6811),("Smith",6812,6841),("interactions",6842,6861),
        ("interval",6862,6881),("reflection",6882,6888),("assurance",6889,6894))
GUARDS=["carrier and dialect retained","coefficient, degree, orientation, branch, and metric retained",
        "authority and quantifier retained","guard debt remains explicit","search proposes; native evidence promotes",
        "no historical replay"]
RESULTS=(
 ("RecoveredTheory149","governance","presentation-repair",6702,"UTF-8 synthesis with supersession",("provenance","encoding","scope")),
 ("LosslessFibreLens","governance","native-executable",6709,"dialect-versioned view plus remainder",("adapter","fibre","roundtrip")),
 ("SepticBiVariation","bivariation","native-exact",6751,"rank-two degree-seven deformation",("Fermat","KS","family")),
 ("MixedJacobianFace","bivariation","native-exact",6734,"pure squares zero; mixed rank four",("Jacobian","mixed-jet","object-per-dimension")),
 ("HybridSemistableVariation","bivariation","scoped-source-native",6742,"one unipotent and one KS axis",("semistable","variation","monodromy")),
 ("JetNilpotentTableAdapter","bivariation","native-exact-adapter",6748,"Q[g,h]/(g2,h2) table",("adapter","nilpotent","interaction")),
 ("LogSurfaceCommonCover","log-surface","native-exact",6781,"double-Cech fs-log chart",("log","Cech","surface")),
 ("ResiduePeriodIntersection","log-surface","native-exact",6759,"three receivers equal one",("residue","period","Gysin")),
 ("SignedSquareChainMap","log-surface","native-exact",6768,"2-by-2 subdivision naturality",("chain-map","refinement","sign")),
 ("KummerHigherCycle","K2","source-theorem-native-interface",6792,"inverse-boundary two-support cycle",("K2","Kummer","regulator")),
 ("KummerRankEighteen","K2","source-theorem",6793,"very-general indecomposable rank at least 18",("higher-Chow","rank","receiver")),
 ("LambdaCornerSymbol","K2","native-exact-separator",6800,"local exponents +1,-1",("modulus","local-symbol","reciprocity")),
 ("FermatCoefficientSmith","Smith","native-exact",6841,"1,7^80,49^125,343^10",("Smith","Fermat","integral")),
 ("CrossBlockSaturation","Smith","native-exact-surprise",6826,"additional index 7^180",("fold","incidence","p-adic")),
 ("PartialInteractionCategory","interactions","native-executable",6861,"guarded linear composition",("interaction","composition","guards")),
 ("StructuralCopyBoundary","interactions","native-executable-separator",6849,"nonlinear PROP boundary",("copy","erase","nonlinear")),
 ("ProofTreeDAGCost","interactions","native-exact",6858,"cost 53 versus 32",("proof","sharing","cost")),
 ("FullSuperconnectionBalls","interval","native-rigorous",6881,"three negative point stencils",("interval","superconnection","polar")),
 ("HessianRemainderGap","interval","native-exact-separator",6878,"third/fourth derivative bounds absent",("Hessian","remainder","open")),
 ("ClientReflectiveSearch","reflection","heuristic-checked",6888,"four strict and three relaxed routes",("reflection","search","residual")),
 ("Independent47","assurance","read-free",6889,"47 finite checks",("independent","assurance","finite")),
 ("Formal65","assurance","warning-free-Lean",6890,"65 theorem shadows",("Lean","formal","scope")),
)
OPEN=(
 ("SepticTwoLogDegeneration",("SepticBiVariation","HybridSemistableVariation"),"TwoLogSepticCarrier","only one native nilpotent axis"),
 ("PolarizedNilpotentOrbit",("JetNilpotentTableAdapter","Hodge-filtration","polarization"),"AdmissibleNilpotentOrbit","table adapter lacks Hodge data"),
 ("K2CechRepresentative",("KummerHigherCycle","Cech-overlap"),"ExplicitK2Cocycle","overlap K2 symbol not extracted"),
 ("LambdaModulusRepair",("LambdaCornerSymbol","relative-correction"),"AdmissibleModulusCycle","corner modulus condition fails"),
 ("FermatK2Cap",("KummerHigherCycle","Fermat-response"),"FermatHigherChowCap","carrier and seven-channel map absent"),
 ("IntegralCycleMap",("FermatCoefficientSmith","cycle-class-map"),"IntegralFermatSaturation","coefficient lattice is not Hodge lattice"),
 ("FullHessianCertificate",("FullSuperconnectionBalls","Taylor-remainder"),"CertifiedCoupledHessian","uniform derivative bounds absent"),
 ("SourceKahlerFlow",("FullSuperconnectionBalls","projected-normality"),"SourceResponse","polar repair differs from source"),
 ("HigherBaseWeakFan",("LogSurfaceCommonCover","base-dimension>=3"),"GlobalWeakFan","source reports higher-dimensional gap"),
 ("ClassicHodgeBridge",("SepticBiVariation","arbitrary-Hodge-class","cycle-construction"),"ClassicHodgeTheorem","reverse cycle construction absent"),
)

def phase(w):return next(n for n,a,b in PHASES if a<=w<=b)
def title(w):return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{w}.md").read_text().splitlines()[0])
def receipts():
    out={}
    for w in range(6702,6895):
        text=(ROOT/f"work-{w}.md").read_text();m=re.search(r"\((evidence/[^)]+\.json)\)",text)
        if not m:raise ValueError(f"receipt {w}")
        p=ROOT/m.group(1);row=json.loads(p.read_text())
        if row.get("work")!=w or row.get("failures")!=0:raise ValueError(f"invalid {w}")
        out[w]=p
    return out

def grammar_rows():
    ev=receipts();rows=[]
    for w in range(6702,6895):rows.append({"name":f"T150RecordWork{w}","arity":1,
      "input_sorts":["Theory149GlobalRelationAtlas" if w==6702 else f"Theory150Work{w-1}"],"output_sort":f"Theory150Work{w}",
      "guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory150-{phase(w)}","status":"receipt-backed-construction",
      "semantic_executable":False,"rank_effect":"records one scoped Work","residual":"receipt is not proof",
      "evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":title(w)})
    for name,lane,status,w,residual,features in RESULTS:rows.append({"name":f"T150{name}","arity":len(features),
      "input_sorts":list(features),"output_sort":name,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory150-{lane}",
      "status":status,"semantic_executable":"executable" in status or "exact" in status,"rank_effect":"scoped result or separator",
      "residual":residual,"evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":name})
    refl=json.loads((ROOT/"theory150-reflection-panel.json").read_text())
    for r in refl["strict"]+refl["relaxed"]:rows.append({"name":f"T150Route{r['name']}","arity":len(r["steps"]),
      "input_sorts":r["steps"][:-1],"output_sort":r["steps"][-1],"guards":GUARDS+r["guards"]+r["guard_debt"],
      "guard":", ".join(GUARDS+r["guards"]+r["guard_debt"]),"lane":"theory150-reflection","status":r["status"],
      "semantic_executable":False,"rank_effect":"route retained","residual":"; ".join(r["guard_debt"]) or "none",
      "evidence":"theory150-reflection-panel.json","extra_evidence":[],"work":6888,"title":r["name"]})
    for name,inputs,output,missing in OPEN:rows.append({"name":f"T150Open{name}","arity":len(inputs),"input_sorts":list(inputs),
      "output_sort":output,"guards":GUARDS+["construction absent"],"guard":", ".join(GUARDS+["construction absent"]),
      "lane":"theory150-successor","status":"open-no-filler","semantic_executable":False,"rank_effect":"open port",
      "residual":missing,"evidence":str(ev[6888].relative_to(ROOT)),"extra_evidence":[],"work":6888,"title":name})
    return rows

def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for i,row in enumerate(rows):row["id"]=f"P{len(parent)+i+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+i,"payload":r})+"\n" for i,r in enumerate(rows))
    man={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
      "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),
      "delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),
      "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    mp=DIRECTORY/"grammar-manifest.json"
    if write:path.write_text(raw);mp.write_text(json.dumps(man,sort_keys=True,indent=2)+"\n")
    return parent,rows,man,mp

def additions():
    ev=receipts();nodes=[{"id":"t150-theory","rank":len(RESULTS),"lineage":"Theory150","status":"native-independent-formal-scoped","carrier":"bi-variation, log surface, K2, Smith, interactions, interval"}]
    edges=[{"id":"t150-e-parent","source":"t149-theory","target":"t150-theory","kind":"guarded-refinement","strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":str(ev[6894].relative_to(ROOT))}]
    for w in range(6702,6895):
        nodes.append({"id":f"t150-work-{w}","rank":1,"lineage":f"Theory150-{phase(w)}","status":"evidence-backed","carrier":title(w)})
        edges.append({"id":f"t150-e-work-{w}","source":"t150-theory","target":f"t150-work-{w}","kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":GUARDS,"evidence":str(ev[w].relative_to(ROOT))})
    ids={}
    for i,(name,lane,status,w,carrier,features) in enumerate(RESULTS):
        node=f"t150-result-{i:02d}";ids[name]=node;nodes.append({"id":node,"name":name,"rank":len(features),"lineage":lane,"status":status,"carrier":carrier,"features":list(features)})
        edges.append({"id":f"t150-e-result-{i:02d}","source":"t150-theory","target":node,"kind":"native-result-or-separator","strength":status,"lossy":"separator" in status,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":str(ev[w].relative_to(ROOT))})
    cross=(("variation-mixed","SepticBiVariation","MixedJacobianFace","second-jet",False),
           ("mixed-adapter","MixedJacobianFace","JetNilpotentTableAdapter","lossless-table-adapter",False),
           ("cover-triple","LogSurfaceCommonCover","ResiduePeriodIntersection","three-receiver",False),
           ("cover-chain","LogSurfaceCommonCover","SignedSquareChainMap","refinement",False),
           ("K2-regulator","KummerHigherCycle","KummerRankEighteen","regulator",False),
           ("Smith-cross","FermatCoefficientSmith","CrossBlockSaturation","integral-interaction",False),
           ("ball-gap","FullSuperconnectionBalls","HessianRemainderGap","creates-residual",True),
           ("search-interaction","PartialInteractionCategory","ClientReflectiveSearch","search",False))
    for name,a,b,kind,lossy in cross:edges.append({"id":f"t150-x-{name}","source":ids[a],"target":ids[b],"kind":kind,"strength":"native-scoped","lossy":lossy,"open_frontier":lossy,"reflects":True,"guards":GUARDS,"evidence":"theory150-reflection-panel.json"})
    cells=[{"id":f"t150-h-{name}","name":f"Theory150 {name} coherence","rank":3,"status":"proved-scoped","incidence":[f"t150-e-work-{w}" for w in range(a,b+1)]} for name,a,b in PHASES]
    cells += [{"id":"t150-h-mixed-square","name":"pure-zero/mixed-nonzero square","rank":2,"status":"native-exact","incidence":["t150-x-variation-mixed","t150-x-mixed-adapter"]},
              {"id":"t150-h-receiver-triple","name":"residue-period-intersection","rank":3,"status":"native-exact","incidence":["t150-x-cover-triple","t150-x-cover-chain"]},
              {"id":"t150-h-integral-fold","name":"blockwise/global saturation","rank":2,"status":"native-exact","incidence":["t150-x-Smith-cross"]}]
    routes=[{"id":f"T150-WORK-{w}","role":"campaign receipt","status":"evidence-backed","evidence":str(ev[w].relative_to(ROOT)),"route":[f"Theory150Work{w}"],"authority":"declared scope"} for w in range(6702,6895)]
    for name,_lane,status,w,_carrier,features in RESULTS:routes.append({"id":f"T150-RESULT-{name}","role":"result or separator","status":status,"evidence":str(ev[w].relative_to(ROOT)),"route":[*features,name],"authority":status})
    refl=json.loads((ROOT/"theory150-reflection-panel.json").read_text())
    for i,r in enumerate(refl["strict"]+refl["relaxed"]):routes.append({"id":f"T150-SEARCH-{i:02d}","role":"retained reflective route","status":r["status"],"evidence":"theory150-reflection-panel.json","route":r["steps"],"authority":"heuristic","guard_debt":r["guard_debt"]})
    ind=json.loads((ROOT/"theory150-independent-reconstruction.json").read_text())
    for i,(name,value) in enumerate(sorted(ind["checks"].items())):routes.append({"id":f"T150-INDEPENDENT-{i:03d}","role":"read-free check","status":"passed" if value else "failed","evidence":"theory150-independent-reconstruction.json","route":[name],"authority":"independent finite reconstruction"})
    form=json.loads((ROOT/"theory150-formal-panel.json").read_text())
    for i,name in enumerate(form["theorems"]):routes.append({"id":f"T150-FORMAL-{i:03d}","role":"Lean shadow","status":"passed","evidence":"theory150-formal-panel.json","route":[name],"authority":"formal scoped shadow"})
    hostile=[]
    for p in ("theory150-governance-panel.json","theory150-log-surface-panel.json","theory150-K2-relative-panel.json","theory150-Smith-panel.json","theory150-interactions-panel.json","theory150-interval-panel.json"):
        x=json.loads((ROOT/p).read_text());items=x.get("hostile_rejections",x.get("hostile",{}));items=list(items) if isinstance(items,dict) else items
        hostile.extend((p,z) for z in items)
    for i,(p,z) in enumerate(hostile):routes.append({"id":f"T150-HOSTILE-{i:03d}","role":"hostile separator","status":"rejected","evidence":p,"route":[str(z)],"authority":"native negative"})
    residuals=[]
    for i,(name,inputs,output,missing) in enumerate(OPEN,1):
        routes.append({"id":f"T150-OPEN-ROUTE-{i:02d}","role":"open frontier","status":"no-filler","evidence":str(ev[6888].relative_to(ROOT)),"route":[*inputs,output],"authority":"open"})
        residuals.append({"id":f"T150-OPEN-{i:02d}","carrier":"Theory150","observer":output,"kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals}

def write_atlas(write=False):
    parent=reconstruct(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory150-global-relation-atlas/v1","work":6896,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory150/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],"resolved_parent_frontiers":[],"partially_resolved_parent_frontiers":["T149-OPEN-01","T149-OPEN-03","T149-OPEN-04","T149-OPEN-07"],"aggregate_theorem":"genuine bi-variation, surface comparison, positive/negative K2 split, exact Smith saturation, partial interactions, and rigorous ball stencils with scope stops","authority":"append-only typed atlas; proof and heuristic layers separated"})
    target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
    man={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    mp=ATLAS_DIRECTORY/"manifest.json"
    if write:mp.write_text(json.dumps(man,sort_keys=True,indent=2)+"\n")
    return parent,target,new,man,mp

def sqlite_report(atlas):
    c=sqlite3.connect(":memory:");populate_sqlite(c,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text());tables=("nodes","edges","higher_cells","routes","residual_signatures")
    counts={t:c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in tables};semantic=c.execute("SELECT value FROM atlas_meta WHERE key='semantic_digest'").fetchone()[0]
    q={"works":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't150-work-%'").fetchone()[0],"results":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't150-result-%'").fetchone()[0],"open":c.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T150-OPEN-%'").fetchone()[0],"unresolved":c.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0]};c.close();return {"counts":counts,"semantic_digest":semantic,"queries":q}

def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    if work==6895:
        parent,rows,man,path=write_grammar(write);rebuilt=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
        data={"grammar":{"parent":len(parent),"delta":len(rows),"target":len(rebuilt),"digest":man["target_digest"],"path":str(path.relative_to(ROOT)),"recursive_exact":digest_value(rebuilt)==man["target_digest"]}}
        if write:GRAMMAR_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        checks={**phase_common(work,ENTRIES[work][0]),"parent6259":len(parent)==6259,"delta":len(rows)==193+len(RESULTS)+7+len(OPEN),"recursive":data["grammar"]["recursive_exact"]}
    else:
        grammar=json.loads(GRAMMAR_PANEL.read_text())["grammar"];parent,target,new,man,path=write_atlas(write);rebuilt=reconstruct(str(path.relative_to(ROOT))) if write else target;sql=sqlite_report(rebuilt);lazy=FederatedAtlas(ROOT,latest=str(path.relative_to(ROOT))).summary() if write else None
        data={"grammar":grammar,"atlas":{"parent_counts":{k:len(parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"global_counts":man["top_level_overlay"]["global_counts"],"digest":man["target_semantic_digest"],"path":str(path.relative_to(ROOT)),"prefix_exact":all(target[k][:len(parent[k])]==parent[k] for k in new),"recursive_exact":digest_value(rebuilt)==man["target_semantic_digest"],"SQLite":sql,"lazy":lazy}}
        if write:ATLAS_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        ac=data["atlas"];mapped={"proof_routes" if k=="routes" else k:v for k,v in sql["counts"].items()};q=sql["queries"]
        checks={**phase_common(work,ENTRIES[work][0]),"prefix":ac["prefix_exact"],"recursive":ac["recursive_exact"],"SQLite_counts":mapped==ac["global_counts"],"SQLite_digest":sql["semantic_digest"]==ac["digest"],"lazy_counts":lazy["counts"]==ac["global_counts"],"lazy_zero_copy":lazy["semantic_payloads_copied"]==0,"works193":q["works"]==193,"results22":q["results"]==22,"open10":q["open"]==10,"incidence":q["unresolved"]==0}
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]:raise SystemExit({"work":work,"checks":result["checks"]})
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(6895,6896),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
