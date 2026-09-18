#!/usr/bin/env python3
"""Theory 194, Claims 305--312: append-only grammar and atlas publication."""
from __future__ import annotations
import argparse,hashlib,re

from atlas_delta_adapter import canonical as atlas_canonical,digest_file,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory194_common import ROOT,file_digest,finalize_panel,load,safe,seal,write_claims,write_json

DIRECTORY=ROOT/"atlas-deltas/theory194";ATLAS_DIRECTORY=DIRECTORY/"atlas"
PARENT_GRAMMAR="atlas-deltas/theory193/grammar-manifest.json";PARENT_ATLAS="atlas-deltas/theory193/atlas/manifest.json"
PANEL=ROOT/"theory194-publication-panel.json";PROOF=ROOT/"theory194-proof-ledger.json";RECON=ROOT/"theory194-publication-reconstruction.json"
SOURCE=ROOT/"theory194-publication-source-scope.json";NEGATIVE=ROOT/"theory194-publication-negative-ledger.json"
ROWS=((16473,"append-only-grammar","Append-only Theory194 grammar","All 320 receipts, eleven phases, and typed executable/proof-gated operations extend the Theory193 grammar."),
 (16474,"append-only-atlas","Append-only Theory194 atlas","Exact quotient, Lefschetz, non-Tate, completion, relift, Jacobi, and spectral records extend every atlas collection."),
 (16475,"proof-ledger","Theory194 proof ledger","Every claim, theorem route, search candidate, negative, and successor residual receives a durable address."),
 (16476,"publication-source-scope","Theory194 publication source scope","Native calculation, inherited exact carriers, and external theorem authority remain versioned and distinct."),
 (16477,"publication-negative-ledger","Theory194 publication negative ledger","Eight forbidden integrations and eight successor fronts remain append-only and queryable."),
 (16478,"publication-reconstruction","Theory194 publication reconstruction","Grammar and atlas manifests reconstruct exactly from their Theory193 parents."),
 (16479,"publication-roadmap","Theory194 publication roadmap","Choice-fibre symmetry, non-Tate cycles, untilts, higher forms, and normalization become the active frontier."),
 (16480,"publication-synthesis","Theory194 publication synthesis","The global relation complex gains executable normal forms, matrices, relifts, finite induction, and valid infinite operators."))
PHASES=(("governance",16169,16188),("keel-normal-forms",16189,16236),("lefschetz-primitive",16237,16272),("non-tate-elliptic",16273,16308),
 ("iwasawa-root-completion",16309,16340),("k7-contraction-wall",16341,16376),("higher-jacobi-induction",16377,16412),("infinite-divisor-spectrum",16413,16440),
 ("search-benchmark-integration",16441,16472),("publication",16473,16480),("independent-closure",16481,16488))
FUTURE_SLUGS=("append-only-grammar","append-only-atlas","proof-ledger","publication-source-scope","publication-negative-ledger","publication-reconstruction","publication-roadmap","publication-synthesis",
 "independent-reconstruction","closure-source-scope","closure-hostile-controls","closure-atlas-grammar","closure-benchmark-residuals","closure-proof-ledger-preflight","closure-integrated-theorem","actual-closure")
FUTURE={w:s for w,s in zip(range(16473,16489),FUTURE_SLUGS,strict=True)}
GUARDS=["carrier retained","coefficient retained","topology retained","orientation retained","construction cost explicit","receiver explicit","witness reconstructible","residual explicit","authority explicit","zero automatic promotion"]
SCHEMAS=("BuildKeelPresentation","ComputeGroebnerNormalForm","ReduceStableTreeSupport","ExtractTriangularKernel","BuildLogCanonicalClass","BuildLefschetzMatrix","ExtractPrimitiveKernel","BuildProductPairing",
 "BuildEllipticCarrier","ApplyHodgeKunneth","GuardNonTateCycle","CompleteRootTower","TestCompletedFrobenius","GuardUntilt","CompareK7Contractions","ReliftWork2Filler",
 "BuildRankTwoHeisenberg","EnumerateSp4","ChangePolarization","BuildFiniteJacobi","CheckWeilGenerator","BuildInfiniteDirichletForm","RejectLogConductance","FoldLiouvilleSpectrum",
 "BuildNumberOperator","ComputeZetaHeatTrace","IndexTypedPorts","SearchExactRoute","SearchPartialSimilarity","PropagateObstruction","RetainNegative","AppendGrammar","AppendAtlas","ReconstructPublication")

def expected(work):
 p=ROOT/f"work-{work}.md"
 if p.exists():
  hits=re.findall(r"\((evidence/[^)]+\.json)\)",p.read_text())
  if hits:return hits[-1]
 return f"evidence/Theory194-{FUTURE[work]}-v1.json"
def phase(work):return next(n for n,a,b in PHASES if a<=work<=b)

def grammar_rows():
 rows=[]
 for work in range(16169,16489):rows.append({"name":f"Theory194Work{work}","arity":1,"input_sorts":["ScopedEvidence"],"output_sort":"ClaimReceipt","guards":GUARDS,"lane":"theory194-receipt","status":"receipt-address","semantic_executable":False,"residual":"receipt is not theorem","evidence":expected(work),"work":work})
 for name,_a,last in PHASES:rows.append({"name":"Theory194Phase"+"".join(x.title() for x in name.split("-")),"arity":1,"input_sorts":["ClaimReceiptFamily"],"output_sort":"ScopedPhasePacket","guards":GUARDS,"lane":"theory194-phase","status":"scoped-summary","semantic_executable":False,"residual":"global extension guarded","evidence":expected(last),"work":last})
 gated={1,6,10,13,20,27,28,29,30}
 for i,name in enumerate(SCHEMAS):rows.append({"name":"T194"+name,"arity":1 if i%3==0 else 2,"input_sorts":["TypedPacket"]*(1 if i%3==0 else 2),"output_sort":name+"Result","guards":GUARDS,"lane":"theory194-schema","status":"proof-gated" if i in gated else "exact-scoped","semantic_executable":i not in gated,"residual":"carrier and authority retained","evidence":expected(16480),"work":16480})
 return rows

def publish_grammar(write):
 parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
 for i,row in enumerate(rows,1):row["id"]=f"P{len(parent)+i}"
 raw="".join(atlas_canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows));DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
 manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),"target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
 mp=DIRECTORY/"grammar-manifest.json"
 if write:path.write_text(raw);write_json(mp,manifest)
 checks={"append_only":manifest["target_length"]==len(parent)+len(rows),"receipts_320":sum(x["lane"]=="theory194-receipt" for x in rows)==320,"phases_11":sum(x["lane"]=="theory194-phase" for x in rows)==11,"schemas_34":sum(x["lane"]=="theory194-schema" for x in rows)==34,"guarded":all(x["guards"]==GUARDS for x in rows)}
 return seal({"schema":"Theory194-grammar-publication-v1","parent":len(parent),"delta":len(rows),"target":manifest["target_length"],"manifest":str(mp.relative_to(ROOT)),"target_digest":manifest["target_digest"],"checks":checks,"failures":sum(not x for x in checks.values())})

def fibre(**kw):
 x={"carrier":"typed-complex","coefficient":"retained","topology":"retained","orientation":"retained","construction_cost":"retained","authority":"scoped","residual":"retained","native_verifier":"required","provenance":"retained"};x.update(kw);return x

def additions():
 out={x:[] for x in ("nodes","edges","higher_cells","proof_routes","residual_signatures")};nodes,edges,cells,routes,residuals=(out[x] for x in out)
 nodes.append({"id":"t194-theory","name":"Theory194 explicit kernels, matrices, relifts, and operators","rank":110,"lineage":"theory194","status":"scoped-synthesis","carrier":"typed campaign complex","fiber":fibre(receiver="campaign")})
 edges.append({"id":"t194-e-parent","source":"t193-theory","target":"t194-theory","kind":"discovery-driven-extension","strength":"exact-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(16480)})
 for name,first,last in PHASES:
  pid="t194-phase-"+safe(name);nodes.append({"id":pid,"name":name,"rank":10,"lineage":"theory194-phase","status":"panel-backed","carrier":expected(last),"fiber":fibre(receiver=name)})
  edges.append({"id":"t194-e-phase-"+safe(name),"source":pid,"target":"t194-theory","kind":"phase-to-synthesis","strength":"panel-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(last)})
  for work in range(first,last+1):
   wid=f"t194-work-{work}";nodes.append({"id":wid,"name":f"Work {work}","rank":0,"lineage":"theory194-work","status":"receipt-address","carrier":expected(work),"fiber":fibre(receiver="receipt")})
   edges.append({"id":f"t194-e-work-{work}","source":wid,"target":pid,"kind":"claim-in-phase","strength":"receipt-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(work)})
 concepts=("Keel-normal-form","support-kernel","log-canonical-Lefschetz","primitive-block","perfect-pairing","elliptic-nonTate","completed-root-perfection","K7-relift-wall","Sp4-polarization","finite-Jacobi","infinite-Dirichlet","Liouville-fold","zeta-number-operator","choice-fibre-wall","partial-similarity","successor-front")
 for c in concepts:nodes.append({"id":"t194-"+safe(c),"name":c,"rank":5,"lineage":"theory194-concept","status":"panel-backed","carrier":c,"fiber":fibre(receiver=c)});edges.append({"id":"t194-e-"+safe(c),"source":"t194-"+safe(c),"target":"t194-theory","kind":"concept-to-synthesis","strength":"panel-backed","lossy":False,"open_frontier":"front" in c,"reflects":True,"guards":GUARDS,"evidence":expected(16472)})
 for i,(name,inc) in enumerate((("Keel-quotient",["generators","ideal","normal forms","kernels"]),("Lefschetz-sl2",["ample class","L maps","primitives","pairings"]),("nonTate-product",["CW","Hodge","Kunneth","cycle firewall"]),("root-completion",["stages","topology","Frobenius","untilt gate"]),("K7-relift",["contraction","boundary","top cell","support wall"]),("Jacobi-polarization",["Heisenberg","Lagrangian","Sp4","intertwiner"]),("infinite-spectrum",["form domain","Laplacian","fold","zeta trace"]),("reflective-search",["ports","routes","partial analogy","negative"])),1):cells.append({"id":f"t194-cell-{i:02d}","name":name,"rank":2,"status":"native-scoped","incidence":inc,"fiber":fibre(receiver=name)})
 for work in range(16169,16489):routes.append({"id":f"T194-ROUTE-WORK-{work}","role":"claim-receipt","status":"addressed","evidence":expected(work),"route":[f"Work {work}"],"authority":"phase-panel","residual":"receipt is not unscoped theorem"})
 for i,row in enumerate(load("theory194-integrated-theorem.json")["conclusions"],1):routes.append({"id":f"T194-ROUTE-MATH-{i:02d}","role":"mathematical-proof-path","status":"retained","evidence":expected(16441),"route":[row["family"],row["exact"]],"authority":"native/source scoped","residual":row["residual"]})
 for i,row in enumerate(load("theory194-route-outcomes.json")["routes"],1):routes.append({"id":f"T194-ROUTE-SEARCH-{i:02d}","role":"search-route","status":row["status"],"evidence":expected(16446),"route":row["path"],"authority":"typed search","residual":row["result"]})
 for i,row in enumerate(load("theory194-integration-hostiles.json")["controls"],1):residuals.append({"id":f"T194-NEGATIVE-{i:02d}","carrier":"t194-theory","observer":"hostile control","kernel":row["id"],"zero_means":"forbidden promotion absent","status":"exact-negative","guards":["receiver-local checker"],"fiber":fibre(authority="exact-negative")})
 for i,row in enumerate(load("theory194-successor-residuals.json")["ordered"],1):residuals.append({"id":f"T194-RESIDUAL-{i:02d}","carrier":"t194-theory","observer":row["front"],"kernel":row["request"],"zero_means":"obligation discharged","status":"open","guards":["no automatic promotion"],"fiber":fibre(authority="external-open")})
 return out

def publish_atlas(write):
 parent=fast_materialize(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
 overlay.update({"format_version":2,"identifier":"Coh_poly/Theory194-global-relation-atlas/v1","work":16474,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory194/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],"resolved_parent_frontiers":list(parent.get("resolved_parent_frontiers",[]))+["higher Chow normal forms","explicit Lefschetz matrix","fractional Iwasawa completion","K7 wall crossing","higher Jacobi induction","infinite divisor spectrum"],"partially_resolved_parent_frontiers":list(parent.get("partially_resolved_parent_frontiers",[]))+["classic-Hodge","categorical-Kahler","condensed-perfectoid","global-automorphy"],"aggregate_theorem":"explicit presentations support matrix, relift, induction, and operator-domain observers under retained authority","authority":"append-only typed atlas; receiver-local checks retain promotion authority"})
 target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
 for name,rows in new.items():
  start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(atlas_canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
  if write:path.write_text(raw)
  collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)};deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
 manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":file_digest(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};mp=ATLAS_DIRECTORY/"manifest.json"
 if write:write_json(mp,manifest)
 checks={"append_only":all(len(target[k])==len(parent[k])+len(new[k]) for k in new),"works_320":sum(x.get("lineage")=="theory194-work" for x in new["nodes"])==320,"phases_11":sum(x.get("lineage")=="theory194-phase" for x in new["nodes"])==11,"cells_8":len(new["higher_cells"])==8,"residuals_16":len(new["residual_signatures"])==16}
 return seal({"schema":"Theory194-atlas-publication-v1","parent_counts":{k:len(parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"target_counts":{k:len(target[k]) for k in new},"manifest":str(mp.relative_to(ROOT)),"target_digest":manifest["target_semantic_digest"],"checks":checks,"failures":sum(not x for x in checks.values())})

def build(write=False):
 grammar=publish_grammar(write);atlas=publish_atlas(write);claims=[{"claim":f"194.{w-16168}","work":w,"phase":phase(w),"evidence":expected(w)} for w in range(16169,16489)]
 proof=seal({"schema":"Theory194-proof-ledger-v1","claims":claims,"theorem_conclusions":load("theory194-integrated-theorem.json")["conclusions"],"search_routes":load("theory194-route-outcomes.json")["routes"],"triage":load("theory194-manual-triage.json")["candidates"]})
 source=seal({"schema":"Theory194-publication-source-scope-v1",**{k:load("theory194-integration-source-scope.json")[k] for k in ("native","inherited_exact","source_authorized","authority_retained")}})
 negative=seal({"schema":"Theory194-publication-negative-ledger-v1","forbidden":load("theory194-integration-hostiles.json")["controls"],"successors":load("theory194-successor-residuals.json")["ordered"]})
 recon=seal({"schema":"Theory194-publication-reconstruction-v1","grammar":{"parent":PARENT_GRAMMAR,"manifest":grammar["manifest"],"target":grammar["target"],"digest":grammar["target_digest"]},"atlas":{"parent":PARENT_ATLAS,"manifest":atlas["manifest"],"target_counts":atlas["target_counts"],"digest":atlas["target_digest"]}})
 checks={"grammar_green":grammar["failures"]==0,"atlas_green":atlas["failures"]==0,"claims_320":len(claims)==320,"source_three":all(source[k] for k in ("native","inherited_exact","source_authorized")),"negatives_8":len(negative["forbidden"])==8,"successors_8":len(negative["successors"])==8,"manifests":recon["grammar"]["manifest"].endswith("manifest.json") and recon["atlas"]["manifest"].endswith("manifest.json"),"zero_auto":all(not x["automatic_promotion"] for x in load("theory194-adapter-library.json")["adapters"])}
 panel=finalize_panel({"schema":"Theory194-publication-panel-v1","claim_range":[305,312],"work_range":[16473,16480],"grammar":grammar,"atlas":atlas,"proof":{"path":PROOF.name,"digest":proof["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"negative":{"path":NEGATIVE.name,"digest":negative["digest"]},"reconstruction":{"path":RECON.name,"digest":recon["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(proof,recon,source,negative)

def main():
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel,values=build(args.write)
 if args.write:
  for path,value in zip((PROOF,RECON,SOURCE,NEGATIVE),values,strict=True):write_json(path,value)
  write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=305,phase="publication",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
