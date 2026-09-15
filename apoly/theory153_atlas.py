#!/usr/bin/env python3
"""Append-only grammar and atlas integration, Works 7352--7353."""
from __future__ import annotations
import argparse,hashlib,json,re

from atlas_delta_adapter import canonical,digest_file,digest_value
from federated_atlas import FederatedAtlas,base_objects,delta_objects,manifest_chain,sha_file
from theory111_closure import reconstruct_grammar
from theory153_common import ROOT,emit,materialize,phase_common

ENTRIES={
 7352:("theory153-grammar-delta.md","Theory 153 grammar delta","The append-only grammar records 137 campaign receipts, thirty-two scoped results, eighteen strict or relaxed routes, eight catalytic negatives, and seven open successor ports. Common-driver productions propose but cannot promote."),
 7353:("theory153-atlas-integration.md","Theory 153 global-atlas integration","The A2 braid, extension wall, collision/fusion, common search result, all alternate proof paths, and residual horns are appended over Theory 152 without rewriting any parent record."),
}
SLUGS={7352:"Theory153-grammar-delta",7353:"Theory153-atlas-integration"}
PARENT_GRAMMAR="atlas-deltas/theory152/grammar-manifest.json";PARENT_ATLAS="atlas-deltas/theory152/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory153";ATLAS_DIRECTORY=DIRECTORY/"atlas"
GRAMMAR_PANEL=ROOT/"theory153-grammar-integration-panel.json";ATLAS_PANEL=ROOT/"theory153-atlas-integration-panel.json"
PHASES=(("governance",7215,7228),("braid",7229,7252),("extension",7253,7274),("collision",7275,7296),("search",7297,7324),("interactions",7325,7344),("assurance",7345,7351))
GUARDS=["A2 carrier retained","Iwahori level and q retained","extension receiver retained","collision stratum and branch retained","scale and relaxation debt retained","external checker required","search proposes; evidence promotes","no historical replay"]
RESULTS=(
 ("PromotionBoundary","governance","native-schema",7228,"ten-coordinate promotion boundary",("types","authority","checker")),
 ("A2HeckeBasis","braid","native-exact",7231,"six symbolic basis elements",("A2","Hecke","q")),
 ("A2HeckeQuadratic","braid","native-exact",7233,"two quadratic generators",("Iwahori","quadratic","q")),
 ("A2HeckeBraid","braid","native-exact",7234,"length-three braid",("A2","braid","Hecke")),
 ("A2HeckeAssociativity","braid","native-exact",7235,"216 basis triples",("associativity","Hecke","finite")),
 ("KLLowerTerm","braid","native-exact",7236,"q-weighted corrected braid",("KL","extension","lower-term")),
 ("BurauHeckeReceiver","braid","native-exact",7237,"two-dimensional q representation",("Burau","braid","matrix")),
 ("FullTwistQ3","braid","native-exact",7240,"central word acts by q cubed",("full-twist","pure-braid","q")),
 ("CoxeterQ1Receiver","braid","native-exact-quotient",7241,"S3 specialization",("q=1","Coxeter","quotient")),
 ("HeckeFirstJet","braid","native-exact",7244,"full twist 1+3 epsilon",("first-jet","braid","epsilon")),
 ("IwahoriTateTriangle","braid","source-theorem",7248,"extension triangle above trace",("Iwahori","Tate","extension")),
 ("IwahoriA2Receiver","braid","native-source-scoped",7250,"finite client and sourced lift",("Iwahori","A2","receiver")),
 ("QuiverExt1","extension","native-exact",7255,"one-dimensional Ext1",("quiver","Ext1","A2")),
 ("ExtensionK0Loss","extension","native-exact-separator",7257,"split and nonsplit share K0",("K0","extension","loss")),
 ("EndomorphismSplitDetector","extension","native-exact",7259,"dimensions two versus one",("endomorphism","split","nonsplit")),
 ("KernelCokernelWall","extension","native-exact",7262,"paired rank-one jump",("kernel","cokernel","collision")),
 ("UnderivedBGPWallSeparator","extension","native-exact-separator",7265,"surjectivity fails at a=0",("BGP","wall","separator")),
 ("A2RootBraid","extension","native-exact",7268,"integral reflection braid",("root-lattice","A2","braid")),
 ("KahlerStableOpen","extension","source-plus-native",7270,"positive moment excludes wall",("Kahler","metric","open")),
 ("ExtensionReceiverTheorem","extension","native-scoped",7273,"receiver hierarchy and wall",("extension","receiver","residual")),
 ("ThreePointPartition","collision","native-exact",7276,"five partitions and twelve incidences",("partition","collision","A2")),
 ("B3CollisionHistory","collision","native-exact-shadow",7280,"two generators and braid cell",("B3","collision","history")),
 ("PureBraidResidual","collision","native-exact-separator",7284,"S3 forgets full twist",("pure-braid","residual","full-twist")),
 ("BDFusionAdapter","collision","source-bounded",7287,"disjoint-to-diagonal fusion",("factorization","fusion","Ran")),
 ("NearbyExtensionTriangle","collision","source-guided",7289,"collision-facing triangle",("nearby","extension","triangle")),
 ("RankSkippingCollision","collision","native-source-schema",7293,"incidence and semantic degrees differ",("rank-skip","collision","higher-cell")),
 ("CommonAtlasSearchDriver","search","native-executable",7324,"staged zero-copy proposal engine",("search","multiscale","zero-copy")),
 ("DefaultProposalDecision","search","matched-scoped",7323,"six acceptance gates pass",("default-driver","ablation","authority")),
 ("BECFibre","interactions","native-schema",7325,"twenty-four typed fields",("braid","extension","collision")),
 ("QuadraticTriangleAdapter","interactions","source-plus-native",7327,"triangle traces to quadratic",("Hecke","extension","trace")),
 ("KahlerWallExcision","interactions","native-source-scoped",7332,"stable open plus boundary residual",("Kahler","wall","metric")),
 ("TripleResidualTotalizer","interactions","native-source-scoped",7334,"five retained losses",("braid","extension","collision")),
)
OPEN=(
 ("CategoricalBraidFiller",("A2HeckeBraid","IwahoriTateTriangle","derived-reflection"),"CategoricalA2Braid","functor-level coherence absent"),
 ("NearbyBaseChange",("BDFusionAdapter","NearbyExtensionTriangle","collision-square"),"NearbyCollisionBaseChange","categorical base change absent"),
 ("AffineIwahori",("IwahoriA2Receiver","affine-translation","alcove"),"AffineIwahoriClient","finite Weyl client only"),
 ("SheafExtensionReceiver",("QuiverExt1","IwahoriTateTriangle","sheaf-model"),"ExtensionSensitiveSheaf","native sheaf carrier absent"),
 ("MetricWallCompletion",("KahlerStableOpen","KernelCokernelWall","completion"),"StratifiedKahlerMetric","conditioning diverges"),
 ("RamifiedParameter",("IwahoriA2Receiver","monodromy-N","WeilDeligne"),"RamifiedLanglandsAdapter","parameter correspondence absent"),
 ("HodgeCycle",("NearbyBaseChange","cycle-class","higher-Chow"),"HodgeCycleConstruction","classic cycle pass absent"),
)

def phase(work):return next(n for n,a,b in PHASES if a<=work<=b)
def title(work):return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{work}.md").read_text().splitlines()[0])
def receipts():
 out={}
 for work in range(7215,7352):
  text=(ROOT/f"work-{work}.md").read_text();m=re.search(r"\((evidence/[^)]+\.json)\)",text)
  if not m:raise ValueError(f"missing receipt {work}")
  row=json.loads((ROOT/m.group(1)).read_text())
  if row.get("work")!=work or row.get("failures")!=0:raise ValueError(f"invalid receipt {work}")
  out[work]=m.group(1)
 return out

def grammar_rows():
 ev=receipts();rows=[]
 for work in range(7215,7352):
  rows.append({"name":f"T153RecordWork{work}","arity":1,"input_sorts":["Theory152GlobalRelationAtlas" if work==7215 else f"Theory153Work{work-1}"],"output_sort":f"Theory153Work{work}","guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory153-{phase(work)}","status":"receipt-backed-construction","semantic_executable":False,"rank_effect":"records one scoped Work","residual":"receipt is not proof","evidence":ev[work],"extra_evidence":[],"work":work,"title":title(work)})
 for name,lane,status,work,residual,features in RESULTS:
  rows.append({"name":f"T153{name}","arity":len(features),"input_sorts":list(features),"output_sort":name,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory153-{lane}","status":status,"semantic_executable":"exact" in status or "executable" in status,"rank_effect":"scoped result, adapter, or separator","residual":residual,"evidence":ev[work],"extra_evidence":[],"work":work})
 inter=json.loads((ROOT/"theory153-interactions-panel.json").read_text())
 for i,r in enumerate(inter["strict"]+inter["relaxed"]):
  rows.append({"name":f"T153Route{i:02d}{r['name']}","arity":len(r["steps"]),"input_sorts":r["steps"],"output_sort":r["name"],"guards":GUARDS+list(r["guards"]),"guard":", ".join(GUARDS+list(r["guards"])),"lane":"theory153-reflection","status":r["status"],"semantic_executable":r["status"]=="strict","rank_effect":"retained route","residual":"; ".join(r["guard_debt"]),"evidence":ev[7344],"extra_evidence":[],"work":7344})
 for i,r in enumerate(inter["negatives"]):
  rows.append({"name":f"T153Negative{i:02d}{r['name']}","arity":1,"input_sorts":[r["name"]],"output_sort":"RejectedCast","guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory153-negative","status":"rejected","semantic_executable":False,"rank_effect":"catalytic separator","residual":r["witness"],"evidence":ev[7344],"extra_evidence":[],"work":7344})
 for name,inputs,output,missing in OPEN:
  rows.append({"name":f"T153Open{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory153-open","status":"open","semantic_executable":False,"rank_effect":"successor port","residual":missing,"evidence":ev[7350],"extra_evidence":[],"work":7350})
 return rows

def write_grammar(write=False):
 parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
 for i,row in enumerate(rows):row["id"]=f"P{len(parent)+i+1}"
 target=parent+rows;DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
 raw="".join(canonical({"ordinal":len(parent)+i,"payload":r})+"\n" for i,r in enumerate(rows))
 if write:path.write_text(raw)
 manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),"target_length":len(target),"target_digest":digest_value(target)}
 mp=DIRECTORY/"grammar-manifest.json"
 if write:mp.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
 return parent,rows,manifest,mp

def additions():
 ev=receipts();nodes=[{"id":"t153-theory","name":"Theory 153 braid extension collision and common search","rank":24,"lineage":"theory153","status":"scoped-synthesis","carrier":"typed A2 interaction continent"}]
 edges=[{"id":"t153-e-parent","source":"t152-theory","target":"t153-theory","kind":"guarded-continent-extension","strength":"native-source-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":ev[7351]}]
 for w in range(7215,7352):
  nodes.append({"id":f"t153-work-{w}","name":title(w),"rank":1,"lineage":f"theory153-{phase(w)}","status":"evidence-backed","carrier":title(w)})
  edges.append({"id":f"t153-e-work-{w}","source":"t153-theory","target":f"t153-work-{w}","kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":GUARDS,"evidence":ev[w]})
 ids={}
 for i,(name,lane,status,work,carrier,features) in enumerate(RESULTS):
  node=f"t153-result-{i:02d}";ids[name]=node;nodes.append({"id":node,"name":name,"rank":len(features),"lineage":lane,"status":status,"carrier":carrier,"features":list(features)})
  edges.append({"id":f"t153-e-result-{i:02d}","source":"t153-theory","target":node,"kind":"result-adapter-or-separator","strength":status,"lossy":"loss" in name.lower() or "separator" in status,"open_frontier":"source" in status or "scoped" in status,"reflects":True,"guards":GUARDS,"evidence":ev[work]})
 cross=(
  ("hecke-burau","A2HeckeBraid","BurauHeckeReceiver","representation",False),("hecke-jet","A2HeckeBraid","HeckeFirstJet","first-jet",False),
  ("hecke-q1","A2HeckeBasis","CoxeterQ1Receiver","specialization",True),("q1-root","CoxeterQ1Receiver","A2RootBraid","sign-twisted-representation",False),
  ("triangle-quadratic","IwahoriTateTriangle","QuadraticTriangleAdapter","trace",True),("quad-Hecke","QuadraticTriangleAdapter","A2HeckeQuadratic","native-shadow",False),
  ("ext-K0","QuiverExt1","ExtensionK0Loss","receiver-loss",True),("ext-End","QuiverExt1","EndomorphismSplitDetector","detector",False),
  ("ext-wall","QuiverExt1","KernelCokernelWall","degeneration",False),("wall-BGP","KernelCokernelWall","UnderivedBGPWallSeparator","rank-drop",False),
  ("BGP-Kahler","UnderivedBGPWallSeparator","KahlerStableOpen","open-boundary",True),("Kahler-excision","KahlerStableOpen","KahlerWallExcision","relative-chart",False),
  ("partition-B3","ThreePointPartition","B3CollisionHistory","path-lift",True),("B3-pure","B3CollisionHistory","PureBraidResidual","quotient-kernel",True),
  ("collision-fusion","ThreePointPartition","BDFusionAdapter","source-adapter",True),("fusion-nearby","BDFusionAdapter","NearbyExtensionTriangle","collision-extension",True),
  ("nearby-triangle","NearbyExtensionTriangle","IwahoriTateTriangle","source-route",True),("collision-rank","ThreePointPartition","RankSkippingCollision","relative-rank",False),
  ("driver-fibre","CommonAtlasSearchDriver","BECFibre","typed-query",False),("driver-decision","CommonAtlasSearchDriver","DefaultProposalDecision","matched-ablation",False),
  ("driver-total","DefaultProposalDecision","TripleResidualTotalizer","discovery",True),("total-fibre","TripleResidualTotalizer","BECFibre","lossless-packet",False),
 )
 for name,a,b,kind,lossy in cross:
  edges.append({"id":f"t153-x-{name}","source":ids[a],"target":ids[b],"kind":kind,"strength":"native-source-scoped","lossy":lossy,"open_frontier":lossy,"reflects":True,"guards":GUARDS,"evidence":"theory153-interactions-panel.json"})
 cells=[{"id":f"t153-h-{name}","name":f"Theory153 {name} coherence","rank":3,"status":"proved-scoped","incidence":[f"t153-e-work-{w}" for w in range(a,b+1)]} for name,a,b in PHASES]
 cells.extend((
  {"id":"t153-h-Hecke","name":"A2 Hecke braid coherence","rank":2,"status":"native-exact","incidence":["t153-x-hecke-burau","t153-x-hecke-jet","t153-x-hecke-q1"]},
  {"id":"t153-h-extension-receiver","name":"extension receiver triangle","rank":2,"status":"native-exact","incidence":["t153-x-ext-K0","t153-x-ext-End","t153-x-ext-wall"]},
  {"id":"t153-h-wall","name":"BGP Kahler wall square","rank":2,"status":"native-source-scoped","incidence":["t153-x-wall-BGP","t153-x-BGP-Kahler","t153-x-Kahler-excision"]},
  {"id":"t153-h-collision-braid","name":"collision braid cell","rank":2,"status":"native-exact-shadow","incidence":["t153-x-partition-B3","t153-x-B3-pure"]},
  {"id":"t153-h-fusion","name":"collision fusion extension cell","rank":3,"status":"source-bounded","incidence":["t153-x-collision-fusion","t153-x-fusion-nearby","t153-x-nearby-triangle"]},
  {"id":"t153-h-trace","name":"triangle Hecke trace cell","rank":2,"status":"native-source-scoped","incidence":["t153-x-triangle-quadratic","t153-x-quad-Hecke"]},
  {"id":"t153-h-search-adjudication","name":"common driver adjudication cell","rank":3,"status":"matched-scoped","incidence":["t153-x-driver-fibre","t153-x-driver-decision","t153-x-driver-total"]},
  {"id":"t153-h-triple","name":"braid extension collision open horn","rank":3,"status":"open-filler","incidence":["t153-x-nearby-triangle","t153-x-ext-wall","t153-x-partition-B3"]},
  {"id":"t153-h-relative","name":"relative A2 dimensions","rank":8,"status":"native-schema","incidence":["t153-x-collision-rank","t153-x-total-fibre"]},
  {"id":"t153-h-zero-copy","name":"zero-copy search persistence","rank":2,"status":"native-executable","incidence":["t153-x-driver-fibre","t153-x-driver-decision"]},
 ))
 routes=[{"id":f"T153-WORK-{w}","role":"campaign receipt","status":"evidence-backed","evidence":ev[w],"route":[f"Theory153Work{w}"],"authority":"declared scope"} for w in range(7215,7352)]
 for name,_lane,status,work,_carrier,features in RESULTS:routes.append({"id":f"T153-RESULT-{name}","role":"result adapter or separator","status":status,"evidence":ev[work],"route":[*features,name],"authority":status})
 inter=json.loads((ROOT/"theory153-interactions-panel.json").read_text())
 for i,r in enumerate(inter["strict"]+inter["relaxed"]):routes.append({"id":f"T153-SEARCH-{i:02d}","role":"retained reflective route","status":r["status"],"evidence":"theory153-interactions-panel.json","route":r["steps"],"authority":r["authority"],"guard_debt":r["guard_debt"]})
 for i,r in enumerate(inter["negatives"]):routes.append({"id":f"T153-NEGATIVE-{i:02d}","role":"catalytic separator","status":"rejected","evidence":"theory153-interactions-panel.json","route":[r["name"],r["witness"],r["successor"]],"authority":"native negative"})
 independent=json.loads((ROOT/"theory153-independent-reconstruction.json").read_text())
 for i,(name,value) in enumerate(sorted(independent["checks"].items())):routes.append({"id":f"T153-INDEPENDENT-{i:03d}","role":"read-free check","status":"passed" if value else "failed","evidence":"theory153-independent-reconstruction.json","route":[name],"authority":"independent finite reconstruction"})
 formal=json.loads((ROOT/"theory153-formal-panel.json").read_text())
 for i,name in enumerate(formal["theorems"]):routes.append({"id":f"T153-FORMAL-{i:03d}","role":"Lean shadow","status":"passed","evidence":"theory153-formal-panel.json","route":[name],"authority":"formal scoped shadow"})
 gov=json.loads((ROOT/"theory153-governance-panel.json").read_text())["hostile_rejections"]
 hostile=[("theory153-governance-panel.json",x) for x in gov]+[("theory153-interactions-panel.json",x["name"]) for x in inter["negatives"]]+[("theory153-search-panel.json","driver_"+x) for x in json.loads((ROOT/"theory153-search-panel.json").read_text())["acceptance"]]
 for i,(panel,name) in enumerate(hostile):routes.append({"id":f"T153-HOSTILE-{i:03d}","role":"hostile separator","status":"rejected","evidence":panel,"route":[name],"authority":"native negative"})
 residuals=[]
 for i,(name,inputs,output,missing) in enumerate(OPEN,1):
  routes.append({"id":f"T153-OPEN-ROUTE-{i:02d}","role":"open frontier","status":"no-filler","evidence":ev[7350],"route":[*inputs,output],"authority":"open"})
  residuals.append({"id":f"T153-OPEN-{i:02d}","carrier":"Theory153 A2 interaction continent","observer":output,"kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS})
 return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals}

def fast_materialize(latest):
 chain,base=manifest_chain(ROOT,latest);out={k:v for k,v in chain[-1]["data"]["top_level_overlay"].items() if k not in ("nodes","edges","higher_cells","proof_routes","residual_signatures")}
 for collection in ("nodes","edges","higher_cells","proof_routes","residual_signatures"):
  rows=[payload for _o,_n,payload in base_objects(base,collection)]
  for item in chain:
   segment=item["data"]["deltas"][collection];path=ROOT/segment["path"]
   if sha_file(path)!=segment["file_sha256"]:raise ValueError("delta digest")
   for _o,_n,ordinal,payload in delta_objects(path,collection):
    if ordinal!=len(rows):raise ValueError("ordinal")
    rows.append(payload)
  out[collection]=rows
 if digest_value(out)!=chain[-1]["data"]["target_semantic_digest"]:raise ValueError("parent semantic digest")
 return out

def write_atlas(write=False):
 parent=fast_materialize(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
 overlay.update({"format_version":2,"identifier":"Coh_poly/Theory153-global-relation-atlas/v1","work":7353,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory153/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],"resolved_parent_frontiers":["T152-OPEN-02"],"partially_resolved_parent_frontiers":["T152-OPEN-03"],"aggregate_theorem":"typed A2 braid extension collision interaction with default zero-copy proposal search and explicit categorical residuals","authority":"append-only lazy typed atlas; external checkers retain promotion authority"})
 target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
 for name,rows in new.items():
  start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
  if write:path.write_text(raw)
  collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
  deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
 manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};mp=ATLAS_DIRECTORY/"manifest.json"
 if write:mp.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
 return parent,target,new,manifest,mp

def lazy_summary(path):
 atlas=FederatedAtlas(ROOT,latest=str(path.relative_to(ROOT)))
 try:return atlas.summary()
 finally:atlas.connection.close()

def run(work,write=False):
 if write:materialize(work,ENTRIES,SLUGS)
 if work==7352:
  parent,rows,manifest,path=write_grammar(write);rebuilt=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
  data={"grammar":{"parent":len(parent),"delta":len(rows),"target":len(rebuilt),"digest":manifest["target_digest"],"path":str(path.relative_to(ROOT)),"recursive_exact":digest_value(rebuilt)==manifest["target_digest"]}}
  checks={**phase_common(work,ENTRIES[work][0]),"parent6901":len(parent)==6901,"receipts137":sum(x["name"].startswith("T153RecordWork") for x in rows)==137,"results32":len(RESULTS)==32,"routes26":sum(x["name"].startswith(("T153Route","T153Negative")) for x in rows)==26,"opens7":len(OPEN)==7,"delta202":len(rows)==202,"target7103":len(rebuilt)==7103,"recursive":data["grammar"]["recursive_exact"]}
  if write:GRAMMAR_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
 else:
  grammar=json.loads(GRAMMAR_PANEL.read_text())["grammar"];parent,target,new,manifest,path=write_atlas(write);lazy=lazy_summary(path) if write else {"counts":manifest["top_level_overlay"]["global_counts"],"indexed_records":sum(manifest["top_level_overlay"]["global_counts"].values()),"unique_ids":sum(manifest["top_level_overlay"]["global_counts"].values()),"semantic_payloads_copied":0}
  data={"grammar":grammar,"atlas":{"parent_counts":{k:len(parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"global_counts":manifest["top_level_overlay"]["global_counts"],"digest":manifest["target_semantic_digest"],"path":str(path.relative_to(ROOT)),"prefix_exact":all(target[k][:len(parent[k])]==parent[k] for k in new),"source_digests_exact":all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values()),"lazy":lazy,"SQLite_metadata_exact":lazy["indexed_records"]==lazy["unique_ids"]==sum(manifest["top_level_overlay"]["global_counts"].values())}}
  checks={**phase_common(work,ENTRIES[work][0]),"grammar_link":grammar["target"]==7103,"parent_counts":data["atlas"]["parent_counts"]=={"nodes":7496,"edges":8758,"higher_cells":4554,"proof_routes":150416,"residual_signatures":2122},"new_counts":data["atlas"]["new_counts"]=={"nodes":170,"edges":192,"higher_cells":17,"proof_routes":420,"residual_signatures":7},"prefix":data["atlas"]["prefix_exact"],"digests":data["atlas"]["source_digests_exact"],"lazy":lazy["counts"]==data["atlas"]["global_counts"],"SQLite":data["atlas"]["SQLite_metadata_exact"],"zero_copy":lazy["semantic_payloads_copied"]==0}
  if write:ATLAS_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
 result=emit(work,SLUGS[work],data,checks,write=write)
 if result["failures"]:raise SystemExit(result)
 return result
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(7352,7353),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
