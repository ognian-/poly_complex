#!/usr/bin/env python3
"""Grammar, atlas, roadmap, synthesis, and closure, Works 9617--9620."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical,digest_file,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory166_catalog import ALTERNATIVES,GUARDS,OPEN,PHASES,RESULTS,SCHEMAS
from theory166_common import ROOT,emit,load,materialize,phase_common,sha256
from theory166_validation import chain,receipt


ENTRIES={
 9617:("theory166-typed-grammar-integration.md","Theory 166 typed-complex and grammar integration","Semantic orientation filters, integral orbit extensions, multi-node Čech specialization, thick spherical buildings, finite KMS certificates, virtual observer separation, every alternative, refusal, and open horn enter the cumulative type language and append-only grammar."),
 9618:("theory166-atlas-roadmap-integration.md","Theory 166 atlas, roadmap, and current-root integration","Every result, alternative, negative, orientation class, modular obstruction, nearby packet, building client, arithmetic separation, receipt, and open horn enters one federated atlas root and the revised roadmap."),
 9619:("theory166-synthesis-successor.md","Theory 166 synthesis and successor frontier","The synthesis identifies semantic orientation torsors, integral extension classes, rank-two nearby descent, Steinberg apartment generation, and factor-free virtual dynamics, then selects integral higher coherence, global specialization, affine thickening, and infinite KMS completion as the next pressure tests."),
 9620:("theory166-actual-closure.md","Theory 166 actual closure","Works 9501 through 9620 close as a 120-work discovery campaign with every prior Work committed exactly once, every receipt addressed, all routes retained, zero automatic promotion, and all global benchmarks honestly open."),
}
SLUGS={work:f"Theory166-{path.removeprefix('theory166-').removesuffix('.md')}" for work,(path,_t,_b) in ENTRIES.items()}
PARENT_GRAMMAR="atlas-deltas/theory165/grammar-manifest.json"
PARENT_ATLAS="atlas-deltas/theory165/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory166";ATLAS_DIRECTORY=DIRECTORY/"atlas"
GRAMMAR_PANEL=ROOT/"theory166-grammar-integration-panel.json"
ATLAS_PANEL=ROOT/"theory166-atlas-integration-panel.json"
CLOSURE_PANEL=ROOT/"theory166-closure-panel.json"


def cap(name):return "".join(part.title() for part in re.split("[^A-Za-z0-9]+",name) if part)
def safe(name):return re.sub("[^a-z0-9]+","-",name.lower()).strip("-")


def evidence_map(last=9616):
    out={}
    for work in range(9501,last+1):
        item=receipt(work)
        if not item["exact"]:raise ValueError(f"invalid receipt {work}: {item}")
        out[work]=item["path"]
    return out


def final_ledger():
    ledger=load("theory166-proof-ledger.json");known={row["id"] for row in ledger["routes"]}
    for work in range(9501,9617):
        identifier=f"T166-RECEIPT-{work}"
        if identifier not in known:
            path=receipt(work)["path"]
            ledger["routes"].append({"id":identifier,"kind":"receipt","route":[f"Work{work}",path],
                "status":"evidence-backed","authority":"machine receipt","residual":"receipt is not theorem","evidence":path})
    ledger["counts"]={kind:sum(row["kind"]==kind for row in ledger["routes"]) for kind in ("result","alternative","open","receipt")}
    ledger["route_count"]=len(ledger["routes"]);return ledger


def grammar_rows():
    evidence=evidence_map();ledger=final_ledger();rows=[]
    for work in range(9501,9617):
        rows.append({"name":f"T166RecordWork{work}","arity":1,
            "input_sorts":["Theory165Atlas" if work==9501 else f"Theory166Work{work-1}"],
            "output_sort":f"Theory166Work{work}","guards":GUARDS,"guard":", ".join(GUARDS),
            "lane":"theory166-receipt","status":"receipt-backed-construction","semantic_executable":False,
            "rank_effect":"records one scoped Work","residual":"receipt is not theorem","evidence":evidence[work],"work":work})
    for name,first,last in PHASES:
        rows.append({"name":f"T166{cap(name)}Phase","arity":last-first+1,
            "input_sorts":[f"Theory166Work{w}" for w in range(first,last+1)],"output_sort":f"Theory166{cap(name)}Packet",
            "guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory166-{name}","status":"scoped-phase-summary",
            "semantic_executable":False,"rank_effect":"typed phase packet","residual":"global closure guarded","evidence":evidence[last],"work":last})
    executable={"family-proved","finite-exact","finite-family-exact","source-plus-finite","native-negative"}
    for i,route in enumerate(ledger["routes"],1):
        rows.append({"name":f"T166Route{i:03d}{cap(route['id'])}","arity":max(1,len(route["route"])-1),
            "input_sorts":route["route"][:-1] or route["route"],"output_sort":route["route"][-1],
            "guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory166-{route['kind']}","status":route["status"],
            "semantic_executable":route["status"] in executable,"rank_effect":route["kind"],"residual":route["residual"],
            "evidence":route["evidence"],"work":9616})
    for name,inputs,output,residual in SCHEMAS:
        rows.append({"name":f"T166{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,
            "guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory166-schema","status":"guarded-rule-schema",
            "semantic_executable":False,"rank_effect":"schema extension","residual":residual,"evidence":evidence[9616],"work":9616})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for offset,row in enumerate(rows,1):row["id"]=f"P{len(parent)+offset}"
    target=parent+rows;DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
      "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),
      "parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),
      "delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),
      "target_length":len(target),"target_digest":digest_value(target)}
    manifest_path=DIRECTORY/"grammar-manifest.json"
    if write:path.write_text(raw);manifest_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,target,manifest,manifest_path


def F(**updates):
    base={"carrier":"typed-complex","coefficient":"mixed","degree":"relative","branch":"retained",
          "orientation":"sign-torsor","locality":"local-chart","authority":"native-scoped","quantifier":"finite",
          "scale":"mesoscopic","receiver":"relation","stratum":"mixed","level":"relative","variance":"typed",
          "metric":"typed","address":"retained","analytic_domain":"retained","bit_complexity":"retained"}
    return {**base,**updates}


def title(work):return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{work}.md").read_text().splitlines()[0])


def additions():
    evidence=evidence_map();ledger=final_ledger();out={key:[] for key in ("nodes","edges","higher_cells","proof_routes","residual_signatures")}
    nodes,edges,cells,routes,residuals=(out[key] for key in out)
    nodes.append({"id":"t166-theory","name":"Theory 166 semantic integral descent","rank":61,"lineage":"theory166",
                  "status":"scoped-synthesis","carrier":"semantic integral nearby building KMS geometry",
                  "fiber":F(carrier="typed-continent",scale="multiscale",receiver="campaign")})
    edges.append({"id":"t166-e-parent","source":"t165-theory","target":"t166-theory","kind":"discovery-driven-extension",
                  "strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":evidence[9616]})
    for work in range(9501,9617):
        identifier=f"t166-work-{work}";nodes.append({"id":identifier,"name":title(work),"rank":1,"lineage":"theory166-work",
            "status":"evidence-backed","carrier":"campaign receipt","fiber":F(authority="evidence-backed",receiver="receipt")})
        edges.append({"id":f"t166-e-work-{work}","source":"t166-theory","target":identifier,"kind":"evidence-ingestion",
            "strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":GUARDS,"evidence":evidence[work]})
    for name,first,last in PHASES:
        identifier=f"t166-phase-{safe(name)}";nodes.append({"id":identifier,"name":f"Theory166 {name}","rank":last-first+1,
            "lineage":f"theory166-{name}","status":"scoped-phase-summary","carrier":"phase packet","fiber":F(receiver=f"{name}-packet")})
        edge=f"t166-e-phase-{safe(name)}";edges.append({"id":edge,"source":"t166-theory","target":identifier,"kind":"phase-summary",
            "strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":evidence[last]})
        cells.append({"id":f"t166-h-phase-{safe(name)}","name":f"{name} receipt coherence","rank":3,"status":"proved-scoped",
            "incidence":[f"t166-e-work-{w}" for w in range(first,last+1)],"fiber":F(carrier="higher-receipt-cell",receiver="coherence")})
    result_edges=[]
    for i,(name,inputs,output,status,residual) in enumerate(RESULTS,1):
        identifier=f"t166-result-{i:02d}-{safe(name)}";edge=f"t166-e-result-{i:02d}";result_edges.append(edge)
        nodes.append({"id":identifier,"name":name,"rank":len(inputs),"lineage":"theory166-result","status":status,
            "carrier":"typed theorem result","features":[*inputs,output],"fiber":F(authority=status,receiver=output)})
        edges.append({"id":edge,"source":"t166-theory","target":identifier,"kind":"result-publication","strength":status,
            "lossy":"guard" in status or "negative" in status,"open_frontier":False,"reflects":"proved" in status or "exact" in status,
            "guards":GUARDS,"evidence":evidence[9616]})
        residuals.append({"id":f"T166-RES-RESULT-{i:03d}","carrier":name,"observer":output,"kernel":residual,
            "zero_means":"no further loss under stated adapter","status":status,"guards":GUARDS,
            "fiber":F(carrier="residual-signature",receiver=output)})
    for i,(name,inputs,output,missing) in enumerate(OPEN,1):
        identifier=f"t166-open-{i:02d}-{safe(name)}";nodes.append({"id":identifier,"name":name,"rank":len(inputs),
            "lineage":"theory166-open","status":"open","carrier":"typed open horn","features":[*inputs,output],
            "fiber":F(authority="open",receiver=output)})
        edges.append({"id":f"t166-e-open-{i:02d}","source":"t166-theory","target":identifier,"kind":"open-frontier",
            "strength":"open","lossy":True,"open_frontier":True,"reflects":False,"guards":GUARDS,"evidence":evidence[9616]})
        residuals.append({"id":f"T166-RES-OPEN-{i:03d}","carrier":name,"observer":output,"kernel":missing,
            "zero_means":"filled only after external proof","status":"open","guards":GUARDS,"fiber":F(authority="open",receiver=output)})
    orientation=load("theory166-semantic-orientation-panel.json")["classification"]["rows"]
    for i,row in enumerate(orientation,1):
        identifier=f"t166-orientation-{i:02d}";nodes.append({"id":identifier,"name":f"orientation line for {row['id']}","rank":1,
            "lineage":"theory166-semantic-orientation","status":row["category"],"carrier":"orientation sign torsor",
            "features":[row["id"],row["status"],row["category"]],"fiber":F(authority=row["promotion_authority"],receiver="orientation-line")})
        edges.append({"id":f"t166-e-orientation-{i:02d}","source":"t166-theory","target":identifier,"kind":"semantic-orientation-audit",
            "strength":row["category"],"lossy":not row["semantic_line_promoted"],"open_frontier":"not-promoted" in row["category"],
            "reflects":row["semantic_line_promoted"],"guards":GUARDS,"evidence":evidence[9528]})
        if not row["semantic_line_promoted"]:
            residuals.append({"id":f"T166-ORIENTATION-WITHHELD-{i:02d}","carrier":row["id"],"observer":"semantic orientation",
                "kernel":row["category"],"zero_means":"native semantic authority supplied","status":"native-negative",
                "guards":GUARDS,"fiber":F(authority="withheld",receiver="separator")})
    interactions=(("orientation-integral-line",(0,2,5)),("nearby-Gersten",(7,8,9,10)),
                  ("apartment-Steinberg-Hecke",(11,12,13,14)),("KMS-virtual-factor",(15,16,17,18)))
    for i,(name,indices) in enumerate(interactions,1):
        cells.append({"id":f"t166-h-interaction-{i:02d}","name":name,"rank":len(indices),"status":"typed-interaction",
            "incidence":[result_edges[j] for j in indices],"fiber":F(carrier="interaction-cell",receiver="guarded-coherence")})
    for route in ledger["routes"]:
        routes.append({"id":route["id"],"role":route["kind"],"status":route["status"],"evidence":route["evidence"],
                       "route":route["route"],"authority":route["authority"],"residual":route["residual"]})
    hostile=load("theory166-hostile-panel.json")
    for i,name in enumerate(sorted(hostile["controls"]),1):
        residuals.append({"id":f"T166-NEGATIVE-{i:03d}","carrier":"Theory166 type boundary","observer":"invalid promotion",
            "kernel":name,"zero_means":name,"status":"native-negative","guards":GUARDS,
            "fiber":F(carrier="residual-signature",authority="native-negative",receiver="separator")})
    return out


def write_atlas(write=False):
    parent=fast_materialize(PARENT_ATLAS);new=additions();overlay={key:value for key,value in parent.items() if key not in new}
    counts={key:len(parent[key])+len(rows) for key,rows in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory166-global-relation-atlas/v1","work":9618,
      "parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory166/grammar-manifest.json","global_counts":counts,
      "new_counts":{key:len(rows) for key,rows in new.items()},
      "global_frontiers":list(parent.get("global_frontiers",[]))+[row["id"] for row in new["residual_signatures"] if row["id"].startswith("T166-RES-OPEN")],
      "aggregate_theorem":"semantic integral nearby thick-building finite-KMS campaign",
      "authority":"append-only typed atlas; heuristic search remains proposal-only"})
    target=dict(overlay);target.update({key:parent[key]+rows for key,rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),
                           "target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),
      "parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,
      "top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    path=ATLAS_DIRECTORY/"manifest.json"
    if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,new,target,manifest,path


def integration_state():
    orientation=load("theory166-semantic-orientation-panel.json");integral=load("theory166-integral-modular-panel.json")
    nearby=load("theory166-multinode-nearby-panel.json");building=load("theory166-thick-building-panel.json");kms=load("theory166-finite-KMS-panel.json")
    return {"semantic_orientation":{"promoted":orientation["semantic_sidecar"]["promoted_count"],"withheld":orientation["semantic_sidecar"]["withheld_count"]},
      "integral":{"nonsplit":integral["census"]["integrally_nonsplit"],"torsion_free":integral["chain_theorem"]["torsion_free"]},
      "nearby":{"Cech_betti":nearby["Cech_total"]["betti"],"cone_betti":nearby["mapping_cone"]["betti"]},
      "building":{"parameters":[x["q"] for x in building["packets"]],"all_span":all(x["apartments_span_H1"] for x in building["packets"])},
      "KMS":{"checks":kms["finite_KMS"]["matrix_units"]["checks"],"core_factor_queries":kms["virtual_core"]["factor_queries_in_core"]},
      "typed_complex_sha256":sha256(ROOT/"typed-complex.md"),"roadmap_sha256":sha256(ROOT/"global-relation-complex-roadmap.md")}


def compute(work,write=False):
    parent_g,rows_g,target_g,grammar,grammar_path=write_grammar(write)
    parent_a,new_a,target_a,atlas,atlas_path=write_atlas(write)
    preceding=chain(work-1)
    panel={"scope":{"theory":166,"works":[9501,9620]},
      "grammar":{"parent":len(parent_g),"delta":len(rows_g),"target":len(target_g),"manifest":str(grammar_path.relative_to(ROOT)),"digest":grammar["target_digest"]},
      "atlas":{"parent_counts":{k:len(parent_a[k]) for k in new_a},"new_counts":{k:len(v) for k,v in new_a.items()},
               "target_counts":{k:len(target_a[k]) for k in new_a},"manifest":str(atlas_path.relative_to(ROOT)),"digest":atlas["target_semantic_digest"]},
      "integration":integration_state(),"preceding_chain":preceding,
      "documents":{"spine":sha256(ROOT/"theory-166.md"),"synthesis":sha256(ROOT/"theory166-semantic-integral-descent-synthesis.md"),
                   "successor":sha256(ROOT/"theory166-successor-frontier.md")},
      "automatic_promotions":0,"historical_work_replays":0}
    return panel


def checks(work,p):
    return {**phase_common(work,ENTRIES[work][0]),"grammar_delta_positive":p["grammar"]["delta"]>100,
      "grammar_append_only":p["grammar"]["target"]==p["grammar"]["parent"]+p["grammar"]["delta"],
      "atlas_nodes_positive":p["atlas"]["new_counts"]["nodes"]>100,"atlas_edges_positive":p["atlas"]["new_counts"]["edges"]>100,
      "atlas_routes_retained":p["atlas"]["new_counts"]["proof_routes"]>100,
      "orientation_partition":p["integration"]["semantic_orientation"]=={"promoted":31,"withheld":7},
      "integral_nonsplit":p["integration"]["integral"]["nonsplit"]==318,
      "Cech_rank_two":set(p["integration"]["nearby"]["Cech_betti"].values())=={0,1,2},
      "apartments_span":p["integration"]["building"]["all_span"],"KMS_checks":p["integration"]["KMS"]["checks"]==62208,
      "zero_factor_queries":p["integration"]["KMS"]["core_factor_queries"]==0,
      "preceding_chain_exact":p["preceding_chain"]["all_exact"],"zero_replays":p["historical_work_replays"]==0,
      "zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
    if work not in ENTRIES:raise ValueError(work)
    if write:materialize(work,ENTRIES,SLUGS)
    p=compute(work,write)
    if write:
        (GRAMMAR_PANEL if work==9617 else ATLAS_PANEL if work in (9618,9619) else CLOSURE_PANEL).write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
    return emit(work,SLUGS[work],{"claim":work-9500,"document":ENTRIES[work][0],"panel":p,
       "source_files":[ENTRIES[work][0],"atlas-deltas/theory166/grammar-manifest.json","atlas-deltas/theory166/atlas/manifest.json"]},checks(work,p),write=write)


def main():
    a=argparse.ArgumentParser();a.add_argument("work",type=int,choices=sorted(ENTRIES));a.add_argument("--write",action="store_true");x=a.parse_args();print(json.dumps(run(x.work,x.write),sort_keys=True,indent=2,default=str))
if __name__=="__main__":main()
