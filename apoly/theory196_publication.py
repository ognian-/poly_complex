#!/usr/bin/env python3
"""Theory 196, Claims 289--304: append-only publication."""
from __future__ import annotations
import argparse,hashlib,re
from atlas_delta_adapter import canonical as atlas_canonical,digest_file,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory196_common import ROOT,file_digest,finalize_panel,load,safe,seal,write_claims,write_json

DIRECTORY=ROOT/"atlas-deltas/theory196";ATLAS_DIRECTORY=DIRECTORY/"atlas";PARENT_GRAMMAR="atlas-deltas/theory195/grammar-manifest.json";PARENT_ATLAS="atlas-deltas/theory195/atlas/manifest.json"
PANEL=ROOT/"theory196-publication-panel.json";PROOF=ROOT/"theory196-proof-ledger.json";RECON=ROOT/"theory196-publication-reconstruction.json";SOURCE=ROOT/"theory196-publication-source-scope.json";NEGATIVE=ROOT/"theory196-publication-negative-ledger.json";COORDPUB=ROOT/"theory196-coordinate-publication.json";QUERY=ROOT/"theory196-publication-coordinate-query.json"
SPECS=(
 ("append-only-grammar","Append-only Theory196 grammar","All 320 receipts, nine phases, and thirty coordinate/representation/perfect schemas extend the Theory195 grammar."),
 ("append-only-atlas","Append-only Theory196 atlas","Every Work, phase, coordinate, morphism, candidate, negative, and residual extends the five canonical collections."),
 ("coordinate-publication","Coordinate publication","Forty-four exact coordinate objects become first-class atlas nodes with a content-addressed JSONL registry."),
 ("coordinate-query-publication","Coordinate query publication","Typed values, shapes, carriers, observers, and hashes remain available to the disposable query projection."),
 ("coordinate-morphism-publication","Coordinate morphism publication","Exact coordinate transformations become higher cells with explicit source and target incidence."),
 ("coordinate-candidate-publication","Coordinate candidate publication","Six collision neighborhoods enter as proposal-only lossy edges with separators."),
 ("representation-publication","Representation publication","Strongly regular, permutation-module, and local-system packets become addressed atlas concepts."),
 ("equivariant-cycle-publication","Equivariant-cycle publication","V4 graph actions and S3-times-C2 blow-up packets become addressed atlas concepts."),
 ("perfect-solid-publication","Perfect-solid publication","Bounded finite-cell complexes, cones, tensors, and completion witnesses become addressed atlas concepts."),
 ("proof-ledger","Theory196 proof ledger","Every claim and exact or candidate route receives a durable address."),
 ("publication-source-scope","Theory196 publication source scope","Native, inherited, and theorem-authorized evidence remains separated."),
 ("publication-negative-ledger","Theory196 publication negative ledger","Ten forbidden promotions and eight successor fronts remain queryable."),
 ("publication-reconstruction","Theory196 publication reconstruction","Grammar and atlas reconstruct exactly from their Theory195 manifests."),
 ("publication-roadmap","Theory196 publication roadmap","Lazy extraction and adapter-demand feedback become the next discovery frontier."),
 ("publication-checksum","Theory196 publication checksum","Coordinate JSONL, grammar, atlas, proof, negative, and source records receive independent digests."),
 ("publication-synthesis","Theory196 publication synthesis","The global atlas gains first-class numerical coordinates without making numerical coincidence an ontology."),
)
ROWS=tuple((17057+i,s,t,x) for i,(s,t,x) in enumerate(SPECS))
PHASES=(("governance",16769,16784),("typed-coordinates",16785,16848),("coordinate-calculus",16849,16896),("choice-representations",16897,16944),("equivariant-cycles",16945,16984),("perfect-solid",16985,17024),("integration",17025,17056),("publication",17057,17072),("closure",17073,17088))
FUTURE_SLUGS=tuple(x[0] for x in SPECS)+("independent-reconstruction","closure-coordinate-registry","closure-coordinate-calculus","closure-choice-representations","closure-equivariant-cycles","closure-perfect-solid","closure-search-spectrum","closure-source-scope","closure-hostile-controls","closure-atlas-grammar","closure-benchmark-residuals","closure-proof-ledger-preflight","closure-integrated-theorem","closure-commit-order","closure-worktree","actual-closure")
FUTURE={w:s for w,s in zip(range(17057,17089),FUTURE_SLUGS,strict=True)}
GUARDS=["carrier retained","coefficient retained","axes ordered","normalization retained","observer retained","isotropy retained","provenance digest retained","authority explicit","search proposes only","zero automatic promotion"]
SCHEMAS=("BuildCoordinateObject","ExtractExactCoordinate","HashSemanticCoordinate","HashTypedValue","HashRawValue","IndexCoordinateShape","ApplyIdentityCharacter","ApplyClassAverage","ApplyPrimitiveDifference","ApplyHodgeDiagonal","ApplyEuler","ApplyKunnethConvolution","ApplyBlowupShift","BuildRepresentationGroupoid","RestrictToIsotropy","BuildLocalSystem","BuildStrongRegularGraph","BuildEquivariantCycle","BuildEquivariantBlowup","BuildPerfectComplex","BuildMappingCone","TotalizeTensor","CompletePerfectTermwise","SolidifyPerfectFinite","SearchCoordinateCollision","PenalizeIsotropyDebt","BuildCoordinateRelationGraph","ComputeExactLaplacianMoments","AppendCoordinateAtlas","ReconstructCoordinatePublication")

def expected(work):
 p=ROOT/f"work-{work}.md"
 if p.exists():
  h=re.findall(r"\((evidence/[^)]+\.json)\)",p.read_text())
  if h:return h[-1]
 return f"evidence/Theory196-{FUTURE[work]}-v1.json"
def phase(work):return next(n for n,a,b in PHASES if a<=work<=b)
def grammar_rows():
 rows=[]
 for w in range(16769,17089):rows.append({"name":f"Theory196Work{w}","arity":1,"input_sorts":["ScopedEvidence"],"output_sort":"ClaimReceipt","guards":GUARDS,"lane":"theory196-receipt","status":"receipt-address","semantic_executable":False,"residual":"receipt is not theorem","evidence":expected(w),"work":w})
 for n,_a,last in PHASES:rows.append({"name":"Theory196Phase"+"".join(x.title() for x in n.split("-")),"arity":1,"input_sorts":["ClaimReceiptFamily"],"output_sort":"ScopedPhasePacket","guards":GUARDS,"lane":"theory196-phase","status":"scoped-summary","semantic_executable":False,"residual":"global extension guarded","evidence":expected(last),"work":last})
 gated={1,6,12,13,15,22,23,28}
 for i,n in enumerate(SCHEMAS):
  arity=1 if i%3==0 else 2;rows.append({"name":"T196"+n,"arity":arity,"input_sorts":["TypedPacket"]*arity,"output_sort":n+"Result","guards":GUARDS,"lane":"theory196-schema","status":"proof-gated" if i in gated else "exact-scoped","semantic_executable":i not in gated,"residual":"receiver and authority retained","evidence":expected(17072),"work":17072})
 return rows
def publish_grammar(write):
 parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
 for i,x in enumerate(rows,1):x["id"]=f"P{len(parent)+i}"
 raw="".join(atlas_canonical({"ordinal":len(parent)+i,"payload":x})+"\n" for i,x in enumerate(rows));DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
 manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),"target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)};mp=DIRECTORY/"grammar-manifest.json"
 if write:path.write_text(raw);write_json(mp,manifest)
 checks={"append_only":manifest["target_length"]==len(parent)+len(rows),"receipts_320":sum(x["lane"]=="theory196-receipt" for x in rows)==320,"phases_9":sum(x["lane"]=="theory196-phase" for x in rows)==9,"schemas_30":sum(x["lane"]=="theory196-schema" for x in rows)==30,"guarded":all(x["guards"]==GUARDS for x in rows)}
 return seal({"schema":"Theory196-grammar-publication-v1","parent":len(parent),"delta":len(rows),"target":manifest["target_length"],"manifest":str(mp.relative_to(ROOT)),"target_digest":manifest["target_digest"],"checks":checks,"failures":sum(not x for x in checks.values())})
def fibre(**kw):
 x={"carrier":"typed-complex","coefficient":"retained","axes":"ordered","normalization":"retained","observer":"retained","isotropy":"retained","authority":"scoped","residual":"retained","provenance":"digest-addressed"};x.update(kw);return x
def all_coordinates():return load("theory196-coordinate-registry.json")["records"]+load("theory196-coordinate-delta.json")["records"]
def additions():
 out={x:[] for x in ("nodes","edges","higher_cells","proof_routes","residual_signatures")};nodes,edges,cells,routes,resids=(out[x] for x in out)
 nodes.append({"id":"t196-theory","name":"Theory196 typed-coordinate calculus and clients","rank":112,"lineage":"theory196","status":"scoped-synthesis","carrier":"typed campaign complex","fiber":fibre(receiver="campaign")});edges.append({"id":"t196-e-parent","source":"t195-theory","target":"t196-theory","kind":"discovery-driven-extension","strength":"exact-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(17072)})
 for n,a,b in PHASES:
  pid="t196-phase-"+safe(n);nodes.append({"id":pid,"name":n,"rank":10,"lineage":"theory196-phase","status":"panel-backed","carrier":expected(b),"fiber":fibre(receiver=n)});edges.append({"id":"t196-e-phase-"+safe(n),"source":pid,"target":"t196-theory","kind":"phase-to-synthesis","strength":"panel-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(b)})
  for w in range(a,b+1):
   wid=f"t196-work-{w}";nodes.append({"id":wid,"name":f"Work {w}","rank":0,"lineage":"theory196-work","status":"receipt-address","carrier":expected(w),"fiber":fibre(receiver="receipt")});edges.append({"id":f"t196-e-work-{w}","source":wid,"target":pid,"kind":"claim-in-phase","strength":"receipt-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(w)})
 concepts=("typed-coordinate","coordinate-morphism","coordinate-collision","isotropy-local-system","Sp4-strongly-regular","equivariant-graph-cycle","small-diagonal-blowup","bounded-perfect-solid","relation-Laplacian","adapter-demand-feedback","successor-front")
 for c in concepts:nodes.append({"id":"t196-"+safe(c),"name":c,"rank":5,"lineage":"theory196-concept","status":"panel-backed","carrier":c,"fiber":fibre(receiver=c)});edges.append({"id":"t196-e-"+safe(c),"source":"t196-"+safe(c),"target":"t196-theory","kind":"concept-to-synthesis","strength":"panel-backed","lossy":False,"open_frontier":"front" in c,"reflects":True,"guards":GUARDS,"evidence":expected(17056)})
 coords=all_coordinates();coord_nodes={}
 for r in coords:
  nid="t196-coordinate-"+safe(r["id"]);coord_nodes[r["id"]]=nid;nodes.append({"id":nid,"name":r["id"],"rank":1,"lineage":"theory196-coordinate","status":"exact-coordinate","carrier":r["carrier"],"features":[r["coordinate_type"],str(r["shape"]),r["observer"]],"fiber":fibre(coefficient=r["coefficient"],receiver="coordinate",axes=r["axes"],normalization=r["normalization"],observer=r["observer"],values=r["values"],semantic_hash=r["semantic_hash"],source=r["provenance"])})
  edges.append({"id":"t196-e-coordinate-"+safe(r["id"]),"source":nid,"target":"t196-theory","kind":"coordinate-of-campaign","strength":"exact-addressed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":r["provenance"]["path"]})
 morph=load("theory196-coordinate-morphisms.json")["morphisms"]
 for m in morph:
  inc=[]
  if m["target"] in coord_nodes:
   for j,s in enumerate(m["sources"]):
    if s in coord_nodes:
     eid=f"t196-e-morphism-{m['id']}-{j}";edges.append({"id":eid,"source":coord_nodes[s],"target":coord_nodes[m["target"]],"kind":m["operation"],"strength":"exact-coordinate-morphism","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(17029)});inc.append(eid)
  if inc:cells.append({"id":"t196-cell-morphism-"+m["id"],"name":m["operation"],"rank":2,"status":"native-exact","incidence":inc,"fiber":fibre(receiver="coordinate-morphism")})
 for i,c in enumerate(load("theory196-integrated-candidates.json")["candidates"],1):
  if c["left"] in coord_nodes and c["right"] in coord_nodes:edges.append({"id":f"t196-e-candidate-{i:02d}","source":coord_nodes[c["left"]],"target":coord_nodes[c["right"]],"kind":"coordinate-similarity","strength":c["status"],"lossy":True,"open_frontier":"open" in c["status"],"reflects":True,"guards":GUARDS+["separator="+c["separator"]],"evidence":expected(17034+i)})
 for i,(name,inc) in enumerate((("coordinate-registry",["schema","extractor","hash","JSONL","SQLite"]),("representation-choice",["groupoid","isotropy","local system","tensor"]),("equivariant-cycle",["cycle","action","Hodge","character"]),("perfect-solid",["complex","cone","tensor","completion","solid"]),("coordinate-search",["collision","separator","relation graph","spectral moment"])),1):cells.append({"id":f"t196-cell-{i:02d}","name":name,"rank":2,"status":"native-scoped","incidence":inc,"fiber":fibre(receiver=name)})
 for w in range(16769,17089):routes.append({"id":f"T196-ROUTE-WORK-{w}","role":"claim-receipt","status":"addressed","evidence":expected(w),"route":[f"Work {w}"],"authority":"phase-panel","residual":"receipt is not unscoped theorem"})
 for i,x in enumerate(load("theory196-integrated-theorem.json")["conclusions"],1):routes.append({"id":f"T196-ROUTE-MATH-{i:02d}","role":"mathematical-proof-path","status":"retained","evidence":expected(17025),"route":[x["family"],x["exact"]],"authority":"native/source scoped","residual":x["residual"]})
 for i,x in enumerate(load("theory196-integrated-routes.json")["routes"],1):routes.append({"id":f"T196-ROUTE-SEARCH-{i:02d}","role":"search-route","status":x["status"],"evidence":expected(17040),"route":x["path"],"authority":"typed search","residual":"carrier retained"})
 for i,x in enumerate(load("theory196-integration-hostiles.json")["controls"],1):resids.append({"id":f"T196-NEGATIVE-{i:02d}","carrier":"t196-theory","observer":"hostile control","kernel":x["id"],"zero_means":"forbidden promotion absent","status":"exact-negative","guards":["receiver-local checker"],"fiber":fibre(authority="exact-negative")})
 for i,x in enumerate(load("theory196-successor-residuals.json")["ordered"],1):resids.append({"id":f"T196-RESIDUAL-{i:02d}","carrier":"t196-theory","observer":x["front"],"kernel":x["request"],"zero_means":"obligation discharged","status":"open","guards":["no automatic promotion"],"fiber":fibre(authority="external-open")})
 return out
def publish_atlas(write):
 parent=fast_materialize(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
 overlay.update({"format_version":2,"identifier":"Coh_poly/Theory196-global-relation-atlas/v1","work":17058,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory196/grammar-manifest.json","coordinate_registry":{"base":"theory196-coordinate-objects.jsonl","delta":"theory196-coordinate-delta.jsonl","count":44,"index":"theory196-integrated-coordinate-index.json"},"global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],"resolved_parent_frontiers":list(parent.get("resolved_parent_frontiers",[]))+["typed coordinate layer","representation-valued choice separator","equivariant small-diagonal blow-up","bounded perfect solid calculus"],"partially_resolved_parent_frontiers":list(parent.get("partially_resolved_parent_frontiers",[]))+["classic-Hodge","categorical-Kahler","condensed-perfectoid","discrete-Lie"],"aggregate_theorem":"typed coordinates expose exact morphisms and guarded collisions across representation, Hodge, groupoid, and perfect-complex clients","authority":"append-only atlas and coordinate JSONL; search remains proposal-only"})
 target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
 for name,rows in new.items():
  start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(atlas_canonical({"collection":name,"ordinal":start+i,"payload":x})+"\n" for i,x in enumerate(rows))
  if write:path.write_text(raw)
  collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)};deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
 manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":file_digest(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};mp=ATLAS_DIRECTORY/"manifest.json"
 if write:write_json(mp,manifest)
 checks={"append_only":all(len(target[k])==len(parent[k])+len(new[k]) for k in new),"works_320":sum(x.get("lineage")=="theory196-work" for x in new["nodes"])==320,"phases_9":sum(x.get("lineage")=="theory196-phase" for x in new["nodes"])==9,"coordinates_44":sum(x.get("lineage")=="theory196-coordinate" for x in new["nodes"])==44,"residuals_18":len(new["residual_signatures"])==18}
 return seal({"schema":"Theory196-atlas-publication-v1","parent_counts":{k:len(parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"target_counts":{k:len(target[k]) for k in new},"manifest":str(mp.relative_to(ROOT)),"target_digest":manifest["target_semantic_digest"],"checks":checks,"failures":sum(not x for x in checks.values())})
def build(write=False):
 grammar=publish_grammar(write);atlas=publish_atlas(write);coords=all_coordinates();claims=[{"claim":f"196.{w-16768}","work":w,"phase":phase(w),"evidence":expected(w)} for w in range(16769,17089)]
 proof=seal({"schema":"Theory196-proof-ledger-v1","claims":claims,"theorem_conclusions":load("theory196-integrated-theorem.json")["conclusions"],"coordinate_morphisms":load("theory196-coordinate-morphisms.json")["morphisms"],"triage":load("theory196-integration-triage.json")["ranking"]})
 source_in=load("theory196-integration-source-scope.json");source=seal({"schema":"Theory196-publication-source-scope-v1",**source_in})
 negative=seal({"schema":"Theory196-publication-negative-ledger-v1","forbidden":load("theory196-integration-hostiles.json")["controls"],"successors":load("theory196-successor-residuals.json")["ordered"]})
 coordpub=seal({"schema":"Theory196-coordinate-publication-v1","count":len(coords),"semantic_hashes":sorted(x["semantic_hash"] for x in coords),"base_JSONL":"theory196-coordinate-objects.jsonl","delta_JSONL":"theory196-coordinate-delta.jsonl","first_class_atlas_nodes":True,"canonical_payload":"JSONL plus evidence sources"})
 query=seal({"schema":"Theory196-publication-coordinate-query-v1","queries":{"count":len(coords),"types":len({x["coordinate_type"] for x in coords}),"semantic_unique":len({x["semantic_hash"] for x in coords})==len(coords),"length6":sum(x["shape"]==[6] for x in coords),"groupoids":sum(x["coordinate_type"]=="GroupoidCardinalityProfile" for x in coords),"raw_collisions":len(load("theory196-integrated-coordinate-index.json")["raw_collisions"])}},)
 recon=seal({"schema":"Theory196-publication-reconstruction-v1","grammar":{"parent":PARENT_GRAMMAR,"manifest":grammar["manifest"],"target":grammar["target"],"digest":grammar["target_digest"]},"atlas":{"parent":PARENT_ATLAS,"manifest":atlas["manifest"],"target_counts":atlas["target_counts"],"digest":atlas["target_digest"]},"coordinates":{"count":len(coords),"digest":digest_value(coords)}})
 checks={"grammar_green":grammar["failures"]==0,"atlas_green":atlas["failures"]==0,"claims_320":len(claims)==320,"coordinates_44":len(coords)==44 and query["queries"]["semantic_unique"],"types_27":query["queries"]["types"]==27,"source":source["authority_retained"],"negatives_10":len(negative["forbidden"])==10,"successors_8":len(negative["successors"])==8,"manifests":recon["grammar"]["manifest"].endswith("manifest.json") and recon["atlas"]["manifest"].endswith("manifest.json"),"zero_auto":all(not x for x in [load("theory196-coordinate-contract.json")["automatic_promotion"],load("theory196-coordinate-calculus-contract.json")["automatic_promotion"]])}
 panel=finalize_panel({"schema":"Theory196-publication-panel-v1","claim_range":[289,304],"work_range":[17057,17072],"grammar":grammar,"atlas":atlas,"coordinates":{"path":COORDPUB.name,"digest":coordpub["digest"]},"query":{"path":QUERY.name,"digest":query["digest"]},"proof":{"path":PROOF.name,"digest":proof["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"negative":{"path":NEGATIVE.name,"digest":negative["digest"]},"reconstruction":{"path":RECON.name,"digest":recon["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(proof,recon,source,negative,coordpub,query)
def main():
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,vals=build(a.write)
 if a.write:
  for path,val in zip((PROOF,RECON,SOURCE,NEGATIVE,COORDPUB,QUERY),vals,strict=True):write_json(path,val)
  write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=289,phase="publication",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
