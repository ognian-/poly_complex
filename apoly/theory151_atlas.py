#!/usr/bin/env python3
"""Append-only grammar and lazy atlas integration, Works 7064--7065."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from federated_atlas import FederatedAtlas, base_objects, delta_objects, manifest_chain, sha_file
from theory111_closure import reconstruct_grammar
from theory151_common import ROOT, emit, materialize, phase_common


ENTRIES={
 7064:("theory151-grammar-delta.md","Theory 151 grammar delta","The append-only grammar records 162 campaign receipts, thirty-two scoped results and separators, eight strict or relaxed routes, four catalytic negatives, and seven open successor ports. Grammar membership gives search visibility, never proof authority."),
 7065:("theory151-atlas-integration.md","Theory 151 global-atlas integration","Theory 151 is appended over the Theory 150 root. Native results, quotient and exactness separators, all alternate routes, independent checks, formal shadows, hostile cases, and open residuals remain addressable through the lazy atlas and its SQLite metadata projection."),
}
SLUGS={7064:"Theory151-grammar-delta",7065:"Theory151-atlas-integration"}
PARENT_GRAMMAR="atlas-deltas/theory150/grammar-manifest.json";PARENT_ATLAS="atlas-deltas/theory150/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory151";ATLAS_DIRECTORY=DIRECTORY/"atlas"
GRAMMAR_PANEL=ROOT/"theory151-grammar-integration-panel.json";ATLAS_PANEL=ROOT/"theory151-atlas-integration-panel.json"
PHASES=(("governance",6902,6911),("two-log",6912,6941),("K2",6942,6971),("plane",6972,7006),("jet",7007,7036),("interactions",7037,7056),("assurance",7057,7063))
GUARDS=["carrier and relative multidegree retained","coefficient and receiver retained","branch, locality, authority, and quantifier retained","kernel, cokernel, and guard debt explicit","search proposes; native evidence promotes","no historical replay"]

RESULTS=(
 ("CarrierTrichotomy","governance","native-separator",6904,"direct sum, tensor product, and single septic differ",("carrier","two-log","scope")),
 ("PolarizedNormalBlock","two-log","native-exact",6915,"rank-two square-zero Q-skew normal block",("monodromy","polarization","linear-algebra")),
 ("DirectSumTwoLogVHS","two-log","native-exact",6920,"weight-four septic-summand PVHS over a two-log base",("VHS","direct-sum","two-log")),
 ("DirectSumFaceKernel","two-log","native-exact-separator",6923,"mixed face killed with kernel (gh)",("square-algebra","kernel","face")),
 ("TensorTwoLogVHS","two-log","native-exact",6927,"weight-eight tensor-product PVHS",("VHS","tensor","two-log")),
 ("TensorMixedRank","two-log","native-exact",6929,"mixed logarithm rank 270400",("monodromy","mixed","rank")),
 ("LocalRationalFan","two-log","native-scoped",6938,"four-cone local rational fan",("fan","nilpotent-cone","local")),
 ("ResponseTensorTableAdapter","two-log","native-exact-adapter",6937,"faithful Q[g,h]/(g2,h2) table",("adapter","response","tensor")),
 ("NativeK2Transition","K2","native-exact",6945,"overlap defect {f,q}",("K2","Cech","transition")),
 ("ForcedVerticalCorrection","K2","native-exact",6948,"unique vertical divisor correction",("Gersten","boundary","totalizer")),
 ("NativeK2Exactness","K2","native-exact-separator",6952,"completed cycle is a global tame boundary",("K2","exactness","negative")),
 ("NativeModulusObstruction","K2","native-exact-separator",6957,"boundary restriction is not one",("modulus","boundary","obstruction")),
 ("KummerTotalCocycle","K2","native-source-interface",6965,"Cech0 Gersten1 cocycle with zero overlap K2",("Kummer","Cech-Gersten","cocycle")),
 ("KummerNonexactRank18","K2","source-theorem",6968,"regulator nonzero and rank at least eighteen",("Kummer","regulator","rank")),
 ("FermatPlaneIntersection","plane","native-exact",6977,"same-matching intersection kernel",("Fermat","planes","intersection")),
 ("BalancedPlaneLattice","plane","native-exact",6984,"primitive coefficient lattice A6 tensor cubed",("cycle","lattice","A6")),
 ("PlaneAttachmentFactorization","plane","native-exact",6987,"C equals B times T",("factorization","attachment","integral")),
 ("PlaneTransitionSmith","plane","native-exact",6988,"1, 7^80, 49^125, 343^10",("Smith","seven-adic","transition")),
 ("SaturatedPlaneGramSmith","plane","native-exact",6994,"49^125,343^75,2401^15,16807",("intersection","Smith","saturation")),
 ("SaturatedPlaneDiscriminant","plane","native-exact",6995,"discriminant 7^540",("discriminant","plane","seven-adic")),
 ("FormalPlaneKernel","plane","native-exact",6997,"saturated formal kernel rank 126",("kernel","planes","integral")),
 ("PrimeLocalPlanePrimitivity","plane","native-scoped",7000,"primitive away from seven",("localization","cohomology","prime")),
 ("CohomologicalIndexBound","plane","native-scoped-residual",6999,"remaining index divides 7^270",("Hodge","overlattice","open")),
 ("BivariateArbJet","jet","native-rigorous",7007,"C[epsilon,t]/(epsilon3,t2) full client",("jet","Arb","superconnection")),
 ("JetBranchGuards","jet","native-rigorous",7018,"192 positive analytic guards",("branch","polar","local")),
 ("ExactReplacementHessian","jet","native-rigorous",7028,"mixed derivative strictly negative",("Hessian","response","Kahler")),
 ("ExactCouplingParity","jet","native-rigorous",7026,"epsilon-t coefficient exactly zero",("parity","jet","interaction")),
 ("SquareInteractionCore","interactions","native-exact",7038,"universal local square algebra",("object-per-dimension","relative-face","algebra")),
 ("DirectSumQuotientSequence","interactions","native-exact",7042,"A to A/(gh) localizes face loss",("quotient","kernel","attachment")),
 ("RelativeAttachmentTheorem","interactions","native-scoped",7056,"receivers decide survival, exactness, or residual",("interaction","receiver","factorization")),
 ("Independent65","assurance","read-free",7057,"65 independently reconstructed checks",("independent","finite","assurance")),
 ("Formal84","assurance","warning-free-Lean",7058,"84 theorem shadows and fourteen stops",("Lean","formal","scope")),
)
OPEN=(
 ("SingleSepticTwoLog",("DirectSumTwoLogVHS","TensorTwoLogVHS","family-construction"),"SingleSepticTwoLogVHS","no one-family realization"),
 ("UniversalWeakFan",("LocalRationalFan","admissibility","higher-base"),"UniversalWeakFan","only a local rational fan"),
 ("NativeModulusClass",("NativeModulusObstruction","new-support"),"NonzeroModulusClass","current completion is exact and non-admissible"),
 ("SevenPrimaryClosure",("CohomologicalIndexBound","integral-period-data"),"PrimitiveCohomologyClosure","index only bounded by 7^270"),
 ("ClassicHodge",("BalancedPlaneLattice","arbitrary-Hodge-class","cycle-construction"),"ClassicHodgeTheorem","one explicit plane sector is insufficient"),
 ("SourceKahlerFlow",("ExactReplacementHessian","projected-normality"),"SourceResponseFlow","polar repair is a replacement"),
 ("GlobalQuestion518",("ExactReplacementHessian","branch-tube","all-time","all-complexes"),"GlobalKahlerMonotonicity","one local fixture is insufficient"),
)


def phase(w):return next(n for n,a,b in PHASES if a<=w<=b)
def title(w):return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{w}.md").read_text().splitlines()[0])
def receipts():
    out={}
    for w in range(6902,7064):
        text=(ROOT/f"work-{w}.md").read_text();m=re.search(r"\((evidence/[^)]+\.json)\)",text)
        if not m:raise ValueError(f"missing receipt {w}")
        row=json.loads((ROOT/m.group(1)).read_text())
        if row.get("work")!=w or row.get("failures")!=0:raise ValueError(f"invalid receipt {w}")
        out[w]=m.group(1)
    return out


def grammar_rows():
    ev=receipts();rows=[]
    for w in range(6902,7064):rows.append({"name":f"T151RecordWork{w}","arity":1,"input_sorts":["Theory150GlobalRelationAtlas" if w==6902 else f"Theory151Work{w-1}"],"output_sort":f"Theory151Work{w}","guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory151-{phase(w)}","status":"receipt-backed-construction","semantic_executable":False,"rank_effect":"records one scoped Work","residual":"receipt is not proof","evidence":ev[w],"extra_evidence":[],"work":w,"title":title(w)})
    for name,lane,status,w,residual,features in RESULTS:rows.append({"name":f"T151{name}","arity":len(features),"input_sorts":list(features),"output_sort":name,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory151-{lane}","status":status,"semantic_executable":"exact" in status or "rigorous" in status,"rank_effect":"scoped result or separator","residual":residual,"evidence":ev[w],"extra_evidence":[],"work":w,"title":name})
    refl=json.loads((ROOT/"theory151-interactions-panel.json").read_text())
    for r in refl["strict"]+refl["relaxed"]:rows.append({"name":f"T151Route{r['name']}","arity":len(r["steps"]),"input_sorts":r["steps"][:-1],"output_sort":r["steps"][-1],"guards":GUARDS+r["guards"]+r["guard_debt"],"guard":", ".join(GUARDS+r["guards"]+r["guard_debt"]),"lane":"theory151-interactions","status":r["status"],"semantic_executable":False,"rank_effect":"route retained","residual":"; ".join(r["guard_debt"]) or "none","evidence":"theory151-interactions-panel.json","extra_evidence":[],"work":7056,"title":r["name"]})
    for r in refl["negative_successors"]:rows.append({"name":f"T151Negative{r['name']}","arity":1,"input_sorts":[r["name"]],"output_sort":r["successor"],"guards":GUARDS+[r["witness"]],"guard":", ".join(GUARDS+[r["witness"]]),"lane":"theory151-negative","status":"negative-catalytic","semantic_executable":False,"rank_effect":"creates narrower successor","residual":r["witness"],"evidence":"theory151-interactions-panel.json","extra_evidence":[],"work":7056,"title":r["name"]})
    for name,inputs,output,missing in OPEN:rows.append({"name":f"T151Open{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":GUARDS+["construction absent"],"guard":", ".join(GUARDS+["construction absent"]),"lane":"theory151-successor","status":"open-no-filler","semantic_executable":False,"rank_effect":"open port","residual":missing,"evidence":ev[7063],"extra_evidence":[],"work":7063,"title":name})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for i,row in enumerate(rows):row["id"]=f"P{len(parent)+i+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl";raw="".join(canonical({"ordinal":len(parent)+i,"payload":r})+"\n" for i,r in enumerate(rows))
    man={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),"target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)};mp=DIRECTORY/"grammar-manifest.json"
    if write:path.write_text(raw);mp.write_text(json.dumps(man,sort_keys=True,indent=2)+"\n")
    return parent,rows,man,mp


def additions():
    ev=receipts();nodes=[{"id":"t151-theory","rank":len(RESULTS),"lineage":"Theory151","status":"native-independent-formal-scoped","carrier":"two-log, K2, plane lattice, response jet, relative attachment"}]
    edges=[{"id":"t151-e-parent","source":"t150-theory","target":"t151-theory","kind":"guarded-refinement","strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":ev[7063]}]
    for w in range(6902,7064):
        nodes.append({"id":f"t151-work-{w}","rank":1,"lineage":f"Theory151-{phase(w)}","status":"evidence-backed","carrier":title(w)})
        edges.append({"id":f"t151-e-work-{w}","source":"t151-theory","target":f"t151-work-{w}","kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":GUARDS,"evidence":ev[w]})
    ids={}
    for i,(name,lane,status,w,carrier,features) in enumerate(RESULTS):
        node=f"t151-result-{i:02d}";ids[name]=node;nodes.append({"id":node,"name":name,"rank":len(features),"lineage":lane,"status":status,"carrier":carrier,"features":list(features)})
        edges.append({"id":f"t151-e-result-{i:02d}","source":"t151-theory","target":node,"kind":"native-result-or-separator","strength":status,"lossy":"separator" in status,"open_frontier":"residual" in status,"reflects":True,"guards":GUARDS,"evidence":ev[w]})
    cross=(("square-tensor","ResponseTensorTableAdapter","TensorMixedRank","faithful-table",False),("square-quotient","ResponseTensorTableAdapter","DirectSumFaceKernel","quotient-kernel",True),("quotient-sequence","DirectSumFaceKernel","DirectSumQuotientSequence","exact-sequence",False),("K2-total","ForcedVerticalCorrection","NativeK2Exactness","boundary-totalizer",True),("K2-contrast","NativeK2Exactness","KummerTotalCocycle","exact-nonexact-separator",False),("Kummer-receiver","KummerTotalCocycle","KummerNonexactRank18","regulator",False),("plane-factor","BalancedPlaneLattice","PlaneAttachmentFactorization","integral-factorization",False),("plane-Smith","PlaneAttachmentFactorization","PlaneTransitionSmith","cokernel",False),("plane-Gram","BalancedPlaneLattice","SaturatedPlaneGramSmith","intersection",False),("plane-bound","SaturatedPlaneDiscriminant","CohomologicalIndexBound","overlattice-bound",True),("jet-sign","BivariateArbJet","ExactReplacementHessian","analytic-jet",False),("jet-parity","BivariateArbJet","ExactCouplingParity","multidegree",False),("relative-square","SquareInteractionCore","RelativeAttachmentTheorem","interaction-schema",False),("relative-plane","PlaneAttachmentFactorization","RelativeAttachmentTheorem","interaction-schema",False),("relative-K2","NativeK2Exactness","RelativeAttachmentTheorem","interaction-schema",False))
    for name,a,b,kind,lossy in cross:edges.append({"id":f"t151-x-{name}","source":ids[a],"target":ids[b],"kind":kind,"strength":"native-scoped","lossy":lossy,"open_frontier":lossy,"reflects":True,"guards":GUARDS,"evidence":"theory151-interactions-panel.json"})
    cells=[{"id":f"t151-h-{name}","name":f"Theory151 {name} coherence","rank":3,"status":"proved-scoped","incidence":[f"t151-e-work-{w}" for w in range(a,b+1)]} for name,a,b in PHASES]
    cells.extend(({"id":"t151-h-square","name":"faithful/quotient square representations","rank":2,"status":"native-exact","incidence":["t151-x-square-tensor","t151-x-square-quotient","t151-x-quotient-sequence"]},{"id":"t151-h-K2-totalizer","name":"exact/nonexact Cech-Gersten separator","rank":2,"status":"native-source-scoped","incidence":["t151-x-K2-total","t151-x-K2-contrast","t151-x-Kummer-receiver"]},{"id":"t151-h-plane-attachment","name":"coefficient-to-cohomology attachment","rank":3,"status":"native-scoped","incidence":["t151-x-plane-factor","t151-x-plane-Smith","t151-x-plane-Gram","t151-x-plane-bound"]},{"id":"t151-h-jet-response","name":"bivariate response multidegree","rank":3,"status":"native-rigorous","incidence":["t151-x-jet-sign","t151-x-jet-parity"]},{"id":"t151-h-relative","name":"relative attachment comparison","rank":4,"status":"scoped-adapter","incidence":["t151-x-relative-square","t151-x-relative-plane","t151-x-relative-K2"]}))
    routes=[{"id":f"T151-WORK-{w}","role":"campaign receipt","status":"evidence-backed","evidence":ev[w],"route":[f"Theory151Work{w}"],"authority":"declared scope"} for w in range(6902,7064)]
    for name,_lane,status,w,_carrier,features in RESULTS:routes.append({"id":f"T151-RESULT-{name}","role":"result or separator","status":status,"evidence":ev[w],"route":[*features,name],"authority":status})
    refl=json.loads((ROOT/"theory151-interactions-panel.json").read_text())
    for i,r in enumerate(refl["strict"]+refl["relaxed"]):routes.append({"id":f"T151-SEARCH-{i:02d}","role":"retained reflective route","status":r["status"],"evidence":"theory151-interactions-panel.json","route":r["steps"],"authority":r["authority"],"guard_debt":r["guard_debt"]})
    for i,r in enumerate(refl["negative_successors"]):routes.append({"id":f"T151-NEGATIVE-{i:02d}","role":"catalytic separator","status":"negative","evidence":"theory151-interactions-panel.json","route":[r["name"],r["witness"],r["successor"]],"authority":"native negative"})
    ind=json.loads((ROOT/"theory151-independent-reconstruction.json").read_text())
    for i,(name,value) in enumerate(sorted(ind["checks"].items())):routes.append({"id":f"T151-INDEPENDENT-{i:03d}","role":"read-free check","status":"passed" if value else "failed","evidence":"theory151-independent-reconstruction.json","route":[name],"authority":"independent finite reconstruction"})
    form=json.loads((ROOT/"theory151-formal-panel.json").read_text())
    for i,name in enumerate(form["theorems"]):routes.append({"id":f"T151-FORMAL-{i:03d}","role":"Lean shadow","status":"passed","evidence":"theory151-formal-panel.json","route":[name],"authority":"formal scoped shadow"})
    hostile=[]
    for p in ("theory151-governance-panel.json","theory151-two-log-panel.json","theory151-K2-completion-panel.json","theory151-plane-cycle-panel.json","theory151-jet-panel.json","theory151-interactions-panel.json"):
        x=json.loads((ROOT/p).read_text());items=x.get("hostile_rejections",x.get("hostile",{}));items=list(items) if isinstance(items,dict) else items;hostile.extend((p,z) for z in items)
    for i,(p,z) in enumerate(hostile):routes.append({"id":f"T151-HOSTILE-{i:03d}","role":"hostile separator","status":"rejected","evidence":p,"route":[str(z)],"authority":"native negative"})
    residuals=[]
    for i,(name,inputs,output,missing) in enumerate(OPEN,1):
        routes.append({"id":f"T151-OPEN-ROUTE-{i:02d}","role":"open frontier","status":"no-filler","evidence":ev[7063],"route":[*inputs,output],"authority":"open"})
        residuals.append({"id":f"T151-OPEN-{i:02d}","carrier":"Theory151","observer":output,"kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals}


def fast_materialize(latest):
    chain,base=manifest_chain(ROOT,latest);out={k:v for k,v in chain[-1]["data"]["top_level_overlay"].items() if k not in ("nodes","edges","higher_cells","proof_routes","residual_signatures")}
    for collection in ("nodes","edges","higher_cells","proof_routes","residual_signatures"):
        rows=[payload for _o,_n,payload in base_objects(base,collection)]
        for item in chain:
            seg=item["data"]["deltas"][collection];path=ROOT/seg["path"]
            if sha_file(path)!=seg["file_sha256"]:raise ValueError("delta digest")
            for _o,_n,ordinal,payload in delta_objects(path,collection):
                if ordinal!=len(rows):raise ValueError("ordinal")
                rows.append(payload)
        out[collection]=rows
    expected=chain[-1]["data"]["target_semantic_digest"]
    if digest_value(out)!=expected:raise ValueError("parent semantic digest")
    return out


def write_atlas(write=False):
    parent=fast_materialize(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory151-global-relation-atlas/v1","work":7065,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory151/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],"resolved_parent_frontiers":["T150-OPEN-03","T150-OPEN-07"],"partially_resolved_parent_frontiers":["T150-OPEN-01","T150-OPEN-02","T150-OPEN-04","T150-OPEN-06","T150-OPEN-08","T150-OPEN-10"],"aggregate_theorem":"polarized two-log representations, exact K2 totalization, integral plane-cycle saturation, direct response jet, and typed relative attachment with global scope stops","authority":"append-only lazy typed atlas; proof and heuristic layers separated"})
    target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
    man={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};mp=ATLAS_DIRECTORY/"manifest.json"
    if write:mp.write_text(json.dumps(man,sort_keys=True,indent=2)+"\n")
    return parent,target,new,man,mp


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    if work==7064:
        parent,rows,man,path=write_grammar(write);rebuilt=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
        data={"grammar":{"parent":len(parent),"delta":len(rows),"target":len(rebuilt),"digest":man["target_digest"],"path":str(path.relative_to(ROOT)),"recursive_exact":digest_value(rebuilt)==man["target_digest"]}}
        checks={**phase_common(work,ENTRIES[work][0]),"parent6491":len(parent)==6491,"receipts162":sum(x["name"].startswith("T151RecordWork") for x in rows)==162,"results32":len(RESULTS)==32,"routes12":sum(x["name"].startswith(("T151Route","T151Negative")) for x in rows)==12,"opens7":len(OPEN)==7,"recursive":data["grammar"]["recursive_exact"]}
        if write:GRAMMAR_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    else:
        grammar=json.loads(GRAMMAR_PANEL.read_text())["grammar"];parent,target,new,man,path=write_atlas(write);lazy=FederatedAtlas(ROOT,latest=str(path.relative_to(ROOT))).summary() if write else {"counts":man["top_level_overlay"]["global_counts"],"indexed_records":sum(man["top_level_overlay"]["global_counts"].values()),"unique_ids":sum(man["top_level_overlay"]["global_counts"].values()),"semantic_payloads_copied":0}
        data={"grammar":grammar,"atlas":{"parent_counts":{k:len(parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"global_counts":man["top_level_overlay"]["global_counts"],"digest":man["target_semantic_digest"],"path":str(path.relative_to(ROOT)),"prefix_exact":all(target[k][:len(parent[k])]==parent[k] for k in new),"source_digests_exact":all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in man["deltas"].values()),"lazy":lazy,"SQLite_metadata_exact":lazy["indexed_records"]==lazy["unique_ids"]==sum(man["top_level_overlay"]["global_counts"].values())}}
        checks={**phase_common(work,ENTRIES[work][0]),"grammar_link":grammar["target"]==6704,"parent_counts":data["atlas"]["parent_counts"]=={"nodes":7133,"edges":8360,"higher_cells":4528,"proof_routes":149600,"residual_signatures":2107},"works162":sum(n["id"].startswith("t151-work-") for n in new["nodes"])==162,"results32":sum(n["id"].startswith("t151-result-") for n in new["nodes"])==32,"routes400":len(new["proof_routes"])==400,"residuals7":len(new["residual_signatures"])==7,"prefix":data["atlas"]["prefix_exact"],"digests":data["atlas"]["source_digests_exact"],"lazy_counts":lazy["counts"]==data["atlas"]["global_counts"],"SQLite_metadata":data["atlas"]["SQLite_metadata_exact"],"zero_copy":lazy["semantic_payloads_copied"]==0}
        if write:ATLAS_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(7064,7065),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
