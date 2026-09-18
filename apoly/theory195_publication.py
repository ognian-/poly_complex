#!/usr/bin/env python3
"""Theory 195, Claims 265--272: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory195_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY=ROOT/"atlas-deltas/theory195"; ATLAS_DIRECTORY=DIRECTORY/"atlas"
PARENT_GRAMMAR="atlas-deltas/theory194/grammar-manifest.json"
PARENT_ATLAS="atlas-deltas/theory194/atlas/manifest.json"
PANEL=ROOT/"theory195-publication-panel.json"; PROOF=ROOT/"theory195-proof-ledger.json"
RECON=ROOT/"theory195-publication-reconstruction.json"; SOURCE=ROOT/"theory195-publication-source-scope.json"
NEGATIVE=ROOT/"theory195-publication-negative-ledger.json"

ROWS=(
 (16753,"append-only-grammar","Append-only Theory195 grammar","All 280 receipts, nine phases, and typed symmetry, groupoid, Hodge, untilt, and solid operations extend the Theory194 grammar."),
 (16754,"append-only-atlas","Append-only Theory195 atlas","Equivariant packets, choice groupoids, non-product cycles, an explicit untilt, and finite-free solid comparison extend every atlas collection."),
 (16755,"proof-ledger","Theory195 proof ledger","Every claim, exact route, partial candidate, negative, and successor residual receives a durable address."),
 (16756,"publication-source-scope","Theory195 publication source scope","Native calculations, inherited carriers, and theorem-authorized ports remain versioned and distinct."),
 (16757,"publication-negative-ledger","Theory195 publication negative ledger","Ten forbidden integrations and eight successor fronts remain append-only and queryable."),
 (16758,"publication-reconstruction","Theory195 publication reconstruction","Grammar and atlas manifests reconstruct exactly from their Theory194 parents."),
 (16759,"publication-roadmap","Theory195 publication roadmap","Representation-valued choice groupoids, equivariant cycles, full contraction moduli, and perfect solid complexes become the active frontier."),
 (16760,"publication-synthesis","Theory195 publication synthesis","The global relation complex gains exact characters, isotropy separators, non-product Hodge clients, and a guarded untilt-to-solid route."),
)

PHASES=(("governance",16489,16504),("s8-equivariant",16505,16560),("choice-groupoids",16561,16608),
 ("nonproduct-hodge",16609,16648),("explicit-untilt",16649,16688),("solid-finite-free",16689,16720),
 ("integration",16721,16752),("publication",16753,16760),("closure",16761,16768))
FUTURE_SLUGS=("append-only-grammar","append-only-atlas","proof-ledger","publication-source-scope","publication-negative-ledger","publication-reconstruction","publication-roadmap","publication-synthesis",
 "independent-reconstruction","closure-source-scope","closure-hostile-controls","closure-atlas-grammar","closure-benchmark-residuals","closure-proof-ledger-preflight","closure-integrated-theorem","actual-closure")
FUTURE={w:s for w,s in zip(range(16753,16769),FUTURE_SLUGS,strict=True)}
GUARDS=["carrier retained","coefficient retained","topology retained","isotropy retained","construction cost explicit","receiver explicit","witness reconstructible","residual explicit","authority explicit","zero automatic promotion"]
SCHEMAS=("BuildS8Action","ComputeClassCharacter","InvertSpechtCharacterTable","CheckEquivariantLefschetz","ExtractPrimitiveCharacter",
 "BuildTransportGroupoid","BuildActionGroupoid","ComputeIsotropy","CompareChoiceFibres","BuildGraphCycle","ComputeCycleLattice","ApplyBlowupHodge",
 "BuildRamifiedRootTower","ConstructTiltLimitElement","BuildAinfPrimitiveQuotient","BuildFiniteFreeAdicLimit","CompareCompletedTensor","CompareFiniteFreeSolid",
 "IndexTypedPorts","SearchMultiscaleRoutes","RetainPortDebt","WeightSearchByIsotropy","AppendGrammar","AppendAtlas","ReconstructPublication")

def expected(work):
 p=ROOT/f"work-{work}.md"
 if p.exists():
  hits=re.findall(r"\((evidence/[^)]+\.json)\)",p.read_text())
  if hits:return hits[-1]
 return f"evidence/Theory195-{FUTURE[work]}-v1.json"

def phase(work): return next(n for n,a,b in PHASES if a<=work<=b)

def grammar_rows():
 rows=[]
 for work in range(16489,16769):
  rows.append({"name":f"Theory195Work{work}","arity":1,"input_sorts":["ScopedEvidence"],"output_sort":"ClaimReceipt","guards":GUARDS,"lane":"theory195-receipt","status":"receipt-address","semantic_executable":False,"residual":"receipt is not theorem","evidence":expected(work),"work":work})
 for name,_a,last in PHASES:
  rows.append({"name":"Theory195Phase"+"".join(x.title() for x in name.split("-")),"arity":1,"input_sorts":["ClaimReceiptFamily"],"output_sort":"ScopedPhasePacket","guards":GUARDS,"lane":"theory195-phase","status":"scoped-summary","semantic_executable":False,"residual":"global extension guarded","evidence":expected(last),"work":last})
 gated={2,7,11,14,15,17,21}
 for i,name in enumerate(SCHEMAS):
  arity=1 if i%4==0 else 2
  rows.append({"name":"T195"+name,"arity":arity,"input_sorts":["TypedPacket"]*arity,"output_sort":name+"Result","guards":GUARDS,"lane":"theory195-schema","status":"proof-gated" if i in gated else "exact-scoped","semantic_executable":i not in gated,"residual":"carrier and authority retained","evidence":expected(16760),"work":16760})
 return rows

def publish_grammar(write):
 parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
 for i,row in enumerate(rows,1):row["id"]=f"P{len(parent)+i}"
 raw="".join(atlas_canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
 DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
 manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),"target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
 mp=DIRECTORY/"grammar-manifest.json"
 if write:path.write_text(raw);write_json(mp,manifest)
 checks={"append_only":manifest["target_length"]==len(parent)+len(rows),"receipts_280":sum(x["lane"]=="theory195-receipt" for x in rows)==280,"phases_9":sum(x["lane"]=="theory195-phase" for x in rows)==9,"schemas_25":sum(x["lane"]=="theory195-schema" for x in rows)==25,"guarded":all(x["guards"]==GUARDS for x in rows)}
 return seal({"schema":"Theory195-grammar-publication-v1","parent":len(parent),"delta":len(rows),"target":manifest["target_length"],"manifest":str(mp.relative_to(ROOT)),"target_digest":manifest["target_digest"],"checks":checks,"failures":sum(not x for x in checks.values())})

def fibre(**kw):
 x={"carrier":"typed-complex","coefficient":"retained","topology":"retained","isotropy":"retained","construction_cost":"retained","authority":"scoped","residual":"retained","native_verifier":"required","provenance":"retained"};x.update(kw);return x

def additions():
 out={x:[] for x in ("nodes","edges","higher_cells","proof_routes","residual_signatures")};nodes,edges,cells,routes,residuals=(out[x] for x in out)
 nodes.append({"id":"t195-theory","name":"Theory195 equivariant choice and explicit untilt comparison","rank":111,"lineage":"theory195","status":"scoped-synthesis","carrier":"typed campaign complex","fiber":fibre(receiver="campaign")})
 edges.append({"id":"t195-e-parent","source":"t194-theory","target":"t195-theory","kind":"discovery-driven-extension","strength":"exact-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(16760)})
 for name,first,last in PHASES:
  pid="t195-phase-"+safe(name);nodes.append({"id":pid,"name":name,"rank":10,"lineage":"theory195-phase","status":"panel-backed","carrier":expected(last),"fiber":fibre(receiver=name)})
  edges.append({"id":"t195-e-phase-"+safe(name),"source":pid,"target":"t195-theory","kind":"phase-to-synthesis","strength":"panel-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(last)})
  for work in range(first,last+1):
   wid=f"t195-work-{work}";nodes.append({"id":wid,"name":f"Work {work}","rank":0,"lineage":"theory195-work","status":"receipt-address","carrier":expected(work),"fiber":fibre(receiver="receipt")})
   edges.append({"id":f"t195-e-work-{work}","source":wid,"target":pid,"kind":"claim-in-phase","strength":"receipt-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(work)})
 concepts=("S8-character","Specht-packet","equivariant-Lefschetz","K7-choice-groupoid","Sp4-action-groupoid","isotropy-separator","elliptic-graph-lattice","ppav-blowup","explicit-untilt","Ainf-primitive-kernel","finite-free-solid","isotropy-weighted-search","successor-front")
 for c in concepts:
  nodes.append({"id":"t195-"+safe(c),"name":c,"rank":5,"lineage":"theory195-concept","status":"panel-backed","carrier":c,"fiber":fibre(receiver=c)})
  edges.append({"id":"t195-e-"+safe(c),"source":"t195-"+safe(c),"target":"t195-theory","kind":"concept-to-synthesis","strength":"panel-backed","lossy":False,"open_frontier":"front" in c,"reflects":True,"guards":GUARDS,"evidence":expected(16752)})
 cell_rows=(("equivariant-Chow",["action","character","Specht","Lefschetz","primitive"]),("choice-groupoid",["objects","arrows","composition","isotropy","nerve"]),("nonproduct-Hodge",["graph cycle","intersection","theta curve","exceptional shift"]),("untilt",["root tower","tilt limit","A_inf","primitive quotient"]),("finite-free-solid",["adic limit","matrix Hom","completed tensor","solid receiver"]),("reflective-search",["typed ports","routes","port debt","isotropy","negative"]))
 for i,(name,inc) in enumerate(cell_rows,1):cells.append({"id":f"t195-cell-{i:02d}","name":name,"rank":2,"status":"native-scoped","incidence":inc,"fiber":fibre(receiver=name)})
 for work in range(16489,16769):routes.append({"id":f"T195-ROUTE-WORK-{work}","role":"claim-receipt","status":"addressed","evidence":expected(work),"route":[f"Work {work}"],"authority":"phase-panel","residual":"receipt is not unscoped theorem"})
 for i,row in enumerate(load("theory195-integrated-theorem.json")["conclusions"],1):routes.append({"id":f"T195-ROUTE-MATH-{i:02d}","role":"mathematical-proof-path","status":"retained","evidence":expected(16721),"route":[row["family"],row["exact"]],"authority":"native/source scoped","residual":row["residual"]})
 for i,row in enumerate(load("theory195-search-routes.json")["phase_routes"],1):routes.append({"id":f"T195-ROUTE-SEARCH-{i:02d}","role":"search-route","status":row["status"],"evidence":expected(16725),"route":row["path"],"authority":"typed search","residual":"carrier retained"})
 for i,row in enumerate(load("theory195-search-candidates.json")["candidates"],1):routes.append({"id":f"T195-ROUTE-CANDIDATE-{i:02d}","role":"partial-candidate","status":"proposal","evidence":expected(16738),"route":[row["id"],row["evidence"]],"authority":"manual triage required","residual":"; ".join(row["missing"])})
 for i,row in enumerate(load("theory195-integration-hostiles.json")["controls"],1):residuals.append({"id":f"T195-NEGATIVE-{i:02d}","carrier":"t195-theory","observer":"hostile control","kernel":row["id"],"zero_means":"forbidden promotion absent","status":"exact-negative","guards":["receiver-local checker"],"fiber":fibre(authority="exact-negative")})
 for i,row in enumerate(load("theory195-successor-residuals.json")["ordered"],1):residuals.append({"id":f"T195-RESIDUAL-{i:02d}","carrier":"t195-theory","observer":row["front"],"kernel":row["request"],"zero_means":"obligation discharged","status":"open","guards":["no automatic promotion"],"fiber":fibre(authority="external-open")})
 return out

def publish_atlas(write):
 parent=fast_materialize(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
 overlay.update({"format_version":2,"identifier":"Coh_poly/Theory195-global-relation-atlas/v1","work":16754,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory195/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],"resolved_parent_frontiers":list(parent.get("resolved_parent_frontiers",[]))+["S8-equivariant Mbar08","sampled choice groupoids","non-product Hodge clients","one explicit untilt","finite-free solid comparison"],"partially_resolved_parent_frontiers":list(parent.get("partially_resolved_parent_frontiers",[]))+["classic-Hodge","categorical-Kahler","condensed-perfectoid","discrete-Lie"],"aggregate_theorem":"equivariant packets, isotropy-sensitive choice, non-product cycles, and explicit untilting coexist under receiver-local authority","authority":"append-only typed atlas; receiver-local checks retain promotion authority"})
 target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
 for name,rows in new.items():
  start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(atlas_canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
  if write:path.write_text(raw)
  collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
  deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
 manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":file_digest(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};mp=ATLAS_DIRECTORY/"manifest.json"
 if write:write_json(mp,manifest)
 checks={"append_only":all(len(target[k])==len(parent[k])+len(new[k]) for k in new),"works_280":sum(x.get("lineage")=="theory195-work" for x in new["nodes"])==280,"phases_9":sum(x.get("lineage")=="theory195-phase" for x in new["nodes"])==9,"cells_6":len(new["higher_cells"])==6,"residuals_18":len(new["residual_signatures"])==18}
 return seal({"schema":"Theory195-atlas-publication-v1","parent_counts":{k:len(parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"target_counts":{k:len(target[k]) for k in new},"manifest":str(mp.relative_to(ROOT)),"target_digest":manifest["target_semantic_digest"],"checks":checks,"failures":sum(not x for x in checks.values())})

def build(write=False):
 grammar=publish_grammar(write);atlas=publish_atlas(write);claims=[{"claim":f"195.{w-16488}","work":w,"phase":phase(w),"evidence":expected(w)} for w in range(16489,16769)]
 proof=seal({"schema":"Theory195-proof-ledger-v1","claims":claims,"theorem_conclusions":load("theory195-integrated-theorem.json")["conclusions"],"search_routes":load("theory195-search-routes.json")["phase_routes"],"triage":load("theory195-manual-triage.json")["ranking"]})
 source_in=load("theory195-integration-source-scope.json");source=seal({"schema":"Theory195-publication-source-scope-v1",**{k:source_in[k] for k in ("native","inherited_exact","source_authorized","authority_retained")}})
 negative=seal({"schema":"Theory195-publication-negative-ledger-v1","forbidden":load("theory195-integration-hostiles.json")["controls"],"successors":load("theory195-successor-residuals.json")["ordered"]})
 recon=seal({"schema":"Theory195-publication-reconstruction-v1","grammar":{"parent":PARENT_GRAMMAR,"manifest":grammar["manifest"],"target":grammar["target"],"digest":grammar["target_digest"]},"atlas":{"parent":PARENT_ATLAS,"manifest":atlas["manifest"],"target_counts":atlas["target_counts"],"digest":atlas["target_digest"]}})
 checks={"grammar_green":grammar["failures"]==0,"atlas_green":atlas["failures"]==0,"claims_280":len(claims)==280,"source_three":all(source[k] for k in ("native","inherited_exact","source_authorized")),"negatives_10":len(negative["forbidden"])==10,"successors_8":len(negative["successors"])==8,"manifests":recon["grammar"]["manifest"].endswith("manifest.json") and recon["atlas"]["manifest"].endswith("manifest.json"),"zero_auto":all(not x["automatic_promotion"] for x in load("theory195-adapter-library.json")["adapters"])}
 panel=finalize_panel({"schema":"Theory195-publication-panel-v1","claim_range":[265,272],"work_range":[16753,16760],"grammar":grammar,"atlas":atlas,"proof":{"path":PROOF.name,"digest":proof["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"negative":{"path":NEGATIVE.name,"digest":negative["digest"]},"reconstruction":{"path":RECON.name,"digest":recon["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(proof,recon,source,negative)

def main():
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel,values=build(args.write)
 if args.write:
  for path,value in zip((PROOF,RECON,SOURCE,NEGATIVE),values,strict=True):write_json(path,value)
  write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=265,phase="publication",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))

if __name__=="__main__":main()
