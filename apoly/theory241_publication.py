#!/usr/bin/env python3
"""Append-only Theory 241 publication into atlas, grammar, coordinates, halo, and benchmarks."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_campaign import PHASES
from theory241_common import FIRST_WORK, LAST_WORK, ROOT, digest, file_digest, finalize_panel, load, safe, seal, valid_digest
from theory241_search import RULES


PARENT_GRAMMAR="atlas-deltas/theory240/grammar-manifest.json"
PARENT_ATLAS="atlas-deltas/theory240/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory241";ATLAS_DIRECTORY=DIRECTORY/"atlas"
HALO_DIRECTORY=ROOT/"halo-deltas/theory241"
COLLECTIONS=("nodes","edges","higher_cells","proof_routes","residual_signatures")
GUARDS=(
    "ordered cover, family, component, codimension, coefficient, twist, filtration, and deck action retained",
    "ordinary Chow, higher Chow boundary, prelog Chow, nearby, Hodge tangent, Jacobi, and classical ch2 receivers distinguished",
    "projector is not a generator; first tangent is not an integrable family; selected packet is not an arbitrary class",
    "search and literature propose; exact receiver-local mathematics adjudicates; automatic_promotions=0",
)


def evidence_for(work):
    match=re.search(r"\((evidence/Theory241-[^)]+\.json)\)",(ROOT/f"work-{work}.md").read_text())
    if not match or not (ROOT/match.group(1)).is_file(): raise PublicationError(f"missing receipt {work}")
    return match.group(1)


def phase_bounds():
    for i,(name,*_) in enumerate(PHASES):
        first=FIRST_WORK+32*i;yield name,first,first+31


def completeness():
    phases=[];receipts=[]
    for name,first,last in phase_bounds():
        path=f"theory241-{name}-phase-panel.json";panel=load(path)
        if not valid_digest(panel) or panel["failures"]: raise PublicationError(f"bad phase {path}")
        phases.append({"phase":name,"path":path,"digest":panel["digest"],"sha256":file_digest(path),"work_range":[first,last]})
        for work in range(first,last+1):
            ep=evidence_for(work);row=load(ep)
            if not valid_digest(row) or row["work"]!=work or row["phase"]!=name or row["panel_digest"]!=panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"bad receipt {work}")
            receipts.append({"work":work,"evidence":ep,"sha256":file_digest(ep),"document":row["document"]})
    return seal({"schema":"Theory241-campaign-completeness-v1","phase_panels":phases,"receipts":receipts,
                 "phase_count":len(phases),"receipt_count":len(receipts),"work_range":[FIRST_WORK,LAST_WORK],
                 "historical_work_replays":0,"hard_discharges":0,"automatic_promotions":0})


def benchmark_bundle():
    parent=load("benchmark-clients/manifest-v18.json");halo=load("theory241-halo.json")
    packets={};entries=[]
    ids={"classical-hodge":"classic_Hodge","categorical-kahler":"categorical_Kahler",
         "discrete-lie":"discrete_Lie_RDIC","condensed-perfectoid":"condensed_perfectoid"}
    for entry in parent["clients"]:
        old=load(entry["path"]);packet=copy.deepcopy(old);packet.pop("digest",None)
        h=halo["clients"][ids[entry["client_id"]]]
        if entry["client_id"]=="classical-hodge":
            gains=h["advances"]
            bounded=[gains[min(i,len(gains)-1)] for i,_ in enumerate(old["hard_obligations"])]
            statuses=["strict-bounded-advance"]*len(old["hard_obligations"])
            next_input="compute the polarized second-obstruction ideal on the three quadric-smoothing directions"
        else:
            bounded=[h["reason"]]*len(old["hard_obligations"]);statuses=["unchanged-open"]*len(old["hard_obligations"])
            next_input=old["campaign_state"]["next_exact_input"]
        packet.update({"schema":"BenchmarkClientSpec-v19","spec_version":19,"previous_packet_digest":old["digest"],
                       "campaign_state":{"campaign":"Theory241","authority":"append-only componentwise Hodge return delta; every standing hard obligation remains open",
                       "bounded_advances":bounded,"conditioned_statuses":statuses,
                       "remaining_native_inputs":[o["statement"] for o in old["hard_obligations"]],
                       "hard_discharges":[],"next_exact_input":next_input}})
        packet["version_pins"]={**packet.get("version_pins",{}),"Theory241_synthesis_digest":load("theory241-synthesis.json")["digest"],
                                "Theory241_adjudication_digest":load("theory241-adjudication.json")["digest"],
                                "Theory241_policy_digest":load("theory241-policy.json")["digest"],
                                "parent_v18_manifest_digest":parent["digest"],"automatic_promotions":0}
        packet=seal(packet);path=f"benchmark-clients/{entry['client_id']}-v19.json";packets[path]=packet
        entries.append({"client_id":entry["client_id"],"path":path,"digest":packet["digest"],"spec_version":19})
    manifest=seal({"schema":"BenchmarkClientManifest-v19","registry_version":19,
                   "previous_manifest_path":"benchmark-clients/manifest-v18.json","previous_manifest_digest":parent["digest"],
                   "clients":entries,"policy":parent["policy"],"hard_discharge_count":0,"local_advance_count":4,
                   "automatic_promotions":0})
    return packets,manifest


def grammar_bundle():
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=[]
    for name,first,last in phase_bounds():
        for work in range(first,last+1):
            rows.append({"name":f"Theory241Work{work}","arity":1,"input_sorts":["ScopedEvidence"],"output_sort":"ClaimReceipt",
                         "guards":list(GUARDS),"lane":"theory241-receipt","status":"receipt-address","semantic_executable":False,
                         "executor":None,"residual":"receipt is not itself a proof","evidence":evidence_for(work),"work":work})
        rows.append({"name":"Theory241Phase"+safe(name).title().replace("-",""),"arity":1,"input_sorts":["TypedClaimFamily"],
                     "output_sort":"ValidatedPhasePacket","guards":list(GUARDS),"lane":"theory241-phase","status":"panel-backed",
                     "semantic_executable":False,"executor":None,"residual":"authority remains claim-local","evidence":evidence_for(last),"work":last})
    for rule in RULES:
        rows.append({"name":"T241"+rule.name,"arity":len(rule.inputs),"input_sorts":list(rule.inputs),"output_sort":rule.output,
                     "guards":list(GUARDS),"lane":"theory241-Hodge-return-schema","status":rule.authority,"semantic_executable":True,
                     "executor":"apoly/theory241_search.py","residual":", ".join(rule.residuals) or "manual theorem promotion required",
                     "evidence":"theory241-search.json","work":LAST_WORK})
    for i,row in enumerate(rows,1):row["id"]=f"P{len(parent)+i}"
    raw="".join(atlas_canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows)).encode("ascii")
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
              "parent_manifest_sha256":file_digest(PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),
              "delta_path":"atlas-deltas/theory241/grammar.jsonl","delta_sha256":hashlib.sha256(raw).hexdigest(),"delta_length":len(rows),
              "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    return parent,rows,raw,manifest


def coordinate(identifier,kind,carrier,values,axes,authority,evidence,guards=()):
    source=load(evidence);typed={"carrier":carrier,"coefficient":"declared per axis","coordinate_type":kind,"values":values,"axes":axes}
    return {"schema":"Theory241-coordinate-object-v1","id":identifier,"coordinate_type":kind,"carrier":carrier,
            "coefficient":"declared per axis","values":values,"axes":axes,"shape":[len(values)],"normalization":"literal exact",
            "observer":kind,"authority":authority,"guards":list(guards),"symmetry":[],
            "provenance":{"extractor":"Theory241TypedCoordinate/v1","path":evidence,"source_digest":source["digest"]},
            "raw_value_hash":digest(values),"shape_hash":digest([len(values)]),"typed_value_hash":digest(typed),
            "semantic_hash":digest({"typed":typed,"guards":list(guards),"authority":authority})}


def coordinate_bundle():
    search=load("theory241-search.json");status=search["status_counts"]
    rows=[
        coordinate("coord-t241-integral","ExceptionalIntegralProfile","displayed rank-49 lattice",[36,12,1,385,192],["128-blocks","1024-blocks","8192-blocks","det-exponent","max-index-exponent"],"finite-exact","theory241-integral-comparison.json"),
        coordinate("coord-t241-higher","HigherCycleConstructionProfile","ordered semistable boundary",[128,78,49,127,0,49],["ambient","naive-rank","target-rank","joint-rank","intersection","constructed-boundaries"],"finite-exact-source-composed","theory241-higher-cycle.json"),
        coordinate("coord-t241-incidence","PairPlaneIncidenceProfile","ordered line-sharing plane pairs",[14,81,67,43,-6,98],["parameter-dim","conditions","codim","self","excess","difference-square"],"finite-exact-geometric","theory241-globalization.json"),
        coordinate("coord-t241-projector","ChowCasimirProfile","exceptional D_bc packet",[64,15,49,128],["raw-generators","relations","rank","Casimir-denominator"],"finite-exact-mixed-Chow","theory241-globalization.json"),
        coordinate("coord-t241-ivhs","AntiPlaneIVHSProfile","line-sharing anti-plane class",[36,64,67,3],["single-plane-rank","anti-rank","incidence-codim","tangent-excess"],"finite-exact-source-composed","theory241-ivhs.json"),
        coordinate("coord-t241-walker","WalkerDerivativeProfile","first graded top-Jacobi collision packet",[16,7,7,49],["binary-coefficient","transverse-rank-1","transverse-rank-2","total-rank"],"finite-exact-source-composed","theory241-walker-derivative.json"),
        coordinate("coord-t241-categorical","CategoricalProjectionProfile","relative LG and fixed-fibre packet",[8,6,2,-1,0,49],["degree","variables","gap","complement-1","complement-2","selected-rank"],"strict-partial","theory241-categorical-projection.json"),
        coordinate("coord-t241-corpus","CorpusProfile","Theory241 pinned source intake",[12,5,4,4],["sources","scope-resolutions","surprise-adapters","false-friends"],"source-audit","theory241-corpus.json"),
        coordinate("coord-t241-search","SearchProfile","Theory241 construction grammar",[search["rule_count"],search["candidate_count"],status["grounded-route"],status["conditional-route"],status["abductive-hole"]],["rules","candidates","grounded","conditional","holes"],"checked-proposal","theory241-search.json"),
        coordinate("coord-t241-halo","BenchmarkHaloProfile","four standing clients",[4,1,4,0],["clients","deep-clients","Hodge-advances","hard-discharges"],"manual-advisory","theory241-halo.json"),
        coordinate("coord-t241-campaign","CampaignProfile","Theory241 ledger",[24,768,40,12,0],["phases","works","adjudicated","Lean-theorems","automatic-promotions"],"protocol-exact","theory241-campaign-ledger.json"),
    ]
    raw="".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii");parent_count=load("theory240-coordinate-delta.json")["target_count"]
    meta=seal({"schema":"Theory241-coordinate-delta-v1","parent_count":parent_count,"parent_delta":"theory240-coordinate-delta.jsonl",
               "new_count":len(rows),"target_count":parent_count+len(rows),"jsonl":"theory241-coordinate-delta.jsonl",
               "jsonl_sha256":hashlib.sha256(raw).hexdigest(),"records":rows})
    return rows,raw,meta


def fibre(**updates):
    return {"carrier":"typed-complex","coefficient":"retained","grading":"retained","orientation":"retained","occurrence":"retained",
            "action":"retained","filtration":"retained","effectivity":"retained","observer_family":"retained","receiver":"retained",
            "source_version":"retained","residual_family":"retained","authority":"scoped","registry_version":"Theory241-v1",**updates}


def node(slug,name,status,carrier,rank=8,lineage="theory241-client",features=None):
    row={"id":"t241-"+slug,"name":name,"rank":rank,"lineage":lineage,"status":status,"carrier":carrier,
         "fiber":fibre(authority=status,receiver=slug)}
    if features is not None:row["features"]=[features]
    return row


def atlas_additions(coordinates):
    out={name:[] for name in COLLECTIONS};nodes,edges,cells,routes,residuals=(out[n] for n in COLLECTIONS)
    nodes.append(node("theory","Theory241 Hodge-locus return and collision derivative","mixed-authority","theory241-synthesis.json",156,"theory241"))
    edges.append({"id":"t241-e-parent","source":"t240-theory","target":"t241-theory","kind":"componentwise-Hodge-return-extension",
                  "strength":"append-only","lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":"theory241-synthesis.json"})
    clients=(("integral","integral filtered packet","finite-exact","theory241-integral-comparison.json"),
             ("higher","uniformizer higher cycle","source-composed","theory241-higher-cycle.json"),
             ("global","ordered pair-plane return","mixed-exact","theory241-globalization.json"),
             ("ivhs","anti-plane IVHS fork","finite-exact","theory241-ivhs.json"),
             ("categorical","two-action projection","strict-partial","theory241-categorical-projection.json"),
             ("walker","Walker collision derivative","finite-exact-source","theory241-walker-derivative.json"),
             ("corpus","pinned corpus","source-audit","theory241-corpus.json"),
             ("search","guarded construction search","checked-proposal","theory241-search.json"),
             ("adjudication","manual adjudication","manual-scoped","theory241-adjudication.json"),
             ("halo","conditioned benchmark halo","manual-advisory","theory241-halo.json"),
             ("policy","trajectory policy","computational-advisory","theory241-policy.json"),
             ("formal","selective Lean kernel","kernel-checked","theory241-lean-build-receipt.json"),
             ("review","reconstruction and hostile review","independent-review","theory241-review.json"))
    for slug,name,status,carrier in clients:
        nodes.append(node("client-"+slug,name,status,carrier));edges.append({"id":"t241-e-client-"+slug,"source":"t241-client-"+slug,"target":"t241-theory",
        "kind":"validated-client-of-campaign","strength":status,"lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":carrier})
    for row in coordinates:
        slug=row["id"].removeprefix("coord-t241-");nodes.append(node("coord-"+slug,row["coordinate_type"],row["authority"],row["provenance"]["path"],9,"theory241-coordinate",row["semantic_hash"]))
        edges.append({"id":"t241-e-coord-"+slug,"source":"t241-coord-"+slug,"target":"t241-theory","kind":"typed-coordinate-of-campaign",
                      "strength":row["authority"],"lossy":False,"open_frontier":False,"reflects":True,"guards":list(GUARDS),"evidence":row["provenance"]["path"]})
    sections=(("cycle",["t241-client-higher","t241-client-global"]),("filtered",["t241-client-integral","t241-client-ivhs"]),
              ("categorical",["t241-client-categorical","t241-client-walker"]),("discovery",["t241-client-corpus","t241-client-search","t241-client-adjudication","t241-client-halo"]),
              ("assurance",["t241-client-policy","t241-client-formal","t241-client-review"]))
    for i,(slug,incidence) in enumerate(sections):cells.append({"id":"t241-cell-"+slug,"name":slug+" chart","rank":23+i,"status":"guarded-cross-chart","incidence":incidence,"fiber":fibre(authority="mixed-guarded",receiver=slug)})
    cells.append({"id":"t241-cell-unified","name":"Theory241 guarded Hodge-return synthesis","rank":39,"status":"guarded-cross-chart",
                  "incidence":[r["id"] for r in cells],"fiber":fibre(authority="mixed-guarded",receiver="unified")})
    decisions={r["candidate_id"]:r for r in load("theory241-adjudication.json")["rows"]}
    for i,c in enumerate(load("theory241-search.json")["candidates"],1):
        d=decisions[c["candidate_id"]];routes.append({"id":f"T241-ADJ-{i:03d}","role":"manual-construction-adjudication","status":d["disposition"],
        "evidence":"theory241-adjudication.json","route":[c["candidate_id"]]+c["route"],"authority":c["authority"],"residual":c["missing"]+c["residuals"]})
    for rule in RULES:
        routes.append({"id":"T241-SCHEMA-"+safe(rule.name).upper(),"role":"Hodge-return-construction-schema","status":rule.authority,
                       "evidence":"apoly/theory241_search.py","route":[rule.name,rule.output],"authority":rule.authority,
                       "residual":list(rule.residuals) or ["manual theorem promotion required"]})
    synthesis=load("theory241-synthesis.json")
    for i,text in enumerate(synthesis["successor_frontier"],1):
        routes.append({"id":f"T241-SUCCESSOR-{i:02d}","role":"ranked-successor","status":"open","evidence":"theory241-synthesis.json","route":[text],"authority":"manual-scoped","residual":[text]})
        residuals.append({"id":f"T241-RESIDUAL-SUCCESSOR-{i:02d}","carrier":"t241-theory","observer":"successor native debt","kernel":text,
                          "zero_means":text+" is discharged","status":"open","guards":list(GUARDS),"fiber":fibre(authority="proposal-only")})
    for name,text in synthesis["four_goal_fronts"].items():
        residuals.append({"id":"T241-RESIDUAL-"+safe(name).upper(),"carrier":"t241-theory","observer":name,"kernel":text,
                          "zero_means":name+" is natively complete at its stated scope","status":"mixed","guards":list(GUARDS),"fiber":fibre(authority="mixed")})
    for entry in load("benchmark-clients/manifest-v18.json")["clients"]:
        for obligation in load(entry["path"])["hard_obligations"]:
            residuals.append({"id":"T241-RESIDUAL-BENCHMARK-"+safe(obligation["id"]).upper(),"carrier":"t241-theory","observer":entry["client_id"],
                              "kernel":obligation["id"],"zero_means":"standing hard obligation has a native proof","status":"open","guards":list(GUARDS),"fiber":fibre(authority="standing-open")})
    return out


def atlas_bundle(coordinates,coord_meta):
    parent=fast_materialize(PARENT_ATLAS);new=atlas_additions(coordinates)
    overlay=copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    synthesis=load("theory241-synthesis.json")
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory241-Hodge-locus-return/v1","parent":PARENT_ATLAS,
                    "work":LAST_WORK,"grammar":"atlas-deltas/theory241/grammar-manifest.json","halo":"halo-deltas/theory241/manifest.json",
                    "benchmark_registry":"benchmark-clients/manifest-v19.json",
                    "coordinate_registry":{"parent_count":coord_meta["parent_count"],"delta":coord_meta["jsonl"],"count":coord_meta["target_count"]},
                    "global_counts":{n:len(parent[n])+len(new[n]) for n in COLLECTIONS},"new_counts":{n:len(new[n]) for n in COLLECTIONS},
                    "global_frontiers":list(parent.get("global_frontiers",[]))+[r["id"] for r in new["residual_signatures"]],
                    "aggregate_theorem":synthesis["headline_discoveries"][0],
                    "authority":"search/literature propose; exact receiver-local mathematics adjudicates"})
    target=dict(overlay);target.update({n:parent[n]+new[n] for n in COLLECTIONS});raws={};collections={};deltas={}
    for name in COLLECTIONS:
        start=len(parent[name]);rows=new[name];raw="".join(atlas_canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows)).encode("ascii")
        raws[name]=raw;collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":f"atlas-deltas/theory241/atlas/{name}.jsonl","file_sha256":hashlib.sha256(raw).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":file_digest(PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),
              "collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    return parent,new,target,raws,manifest


def validate_atlas(parent,new,target):
    for name in COLLECTIONS:
        ids=[r["id"] for r in new[name]]
        if len(ids)!=len(set(ids)) or set(ids)&{r["id"] for r in parent[name]}:raise PublicationError(f"ID collision {name}")
    node_ids={r["id"] for r in target["nodes"]}
    for row in new["edges"]:
        if row["source"] not in node_ids or row["target"] not in node_ids:raise PublicationError(f"endpoint {row['id']}")
    ids=node_ids|{r["id"] for r in target["edges"]}|{r["id"] for r in target["higher_cells"]}
    for row in new["higher_cells"]:
        if any(x not in ids for x in row.get("incidence",[])):raise PublicationError(f"incidence {row['id']}")


def halo_manifest():
    packets=[]
    for path,kind in (("theory241-blind.md","role-report"),("theory241-blind.json","packet"),("theory241-blind-computation-panel.json","panel"),
                      ("theory241-corpus.md","source-report"),("theory241-corpus.json","packet"),("theory241-corpus-computation-panel.json","panel"),
                      ("theory241-halo.json","packet"),("theory241-halo-computation-panel.json","panel")):
        value=load(path) if path.endswith(".json") else None
        packets.append({"path":path,"kind":kind,"sha256":file_digest(path),"digest":value.get("digest") if value else None})
    return seal({"schema":"Theory241-halo-delta-manifest-v1","campaign":"Theory241","parent_manifest":"halo-deltas/theory240/manifest.json",
                 "parent_manifest_sha256":file_digest("halo-deltas/theory240/manifest.json"),"blind_input_manifest":"benchmark-clients/manifest-v18.json",
                 "published_registry_manifest":"benchmark-clients/manifest-v19.json","blind_isolation":"logical input boundary before source exposure",
                 "packet_count":len(packets),"packets":packets,"automatic_promotions":0})


def build(write=False):
    complete=completeness();benchmark_packets,benchmark_manifest=benchmark_bundle();gp,gr,graw,gmanifest=grammar_bundle()
    coords,craw,cmeta=coordinate_bundle();parent,new,target,araw,amanifest=atlas_bundle(coords,cmeta);validate_atlas(parent,new,target);halo=halo_manifest()
    lean=load("theory241-lean-build-receipt.json");adjudication=load("theory241-adjudication.json");search=load("theory241-search.json");policy=load("theory241-policy.json")
    assurance=seal({"schema":"Theory241-publication-assurance-v1","Lean_digest":lean["digest"],"reconstruction_digest":load("theory241-independent-reconstruction.json")["digest"],
        "review_digest":load("theory241-review.json")["digest"],"campaign_digest":load("theory241-campaign-ledger.json")["digest"],
        "checks":{"Lean_clean":not lean["unexpected_axioms"],"reconstruction_green":load("theory241-reconstruction-computation-panel.json")["failures"]==0,
                  "review_green":load("theory241-review-computation-panel.json")["failures"]==0,"campaign_green":load("theory241-campaign-computation-panel.json")["failures"]==0,
                  "all_candidates_adjudicated":len(adjudication["rows"])==search["candidate_count"],"all_benchmarks_open":load("theory241-halo.json")["automatic_promotions"]==0,
                  "RL_disabled":policy["RL_enabled"] is False,"zero_promotions":adjudication["automatic_promotions"]==policy["automatic_promotions"]==0},
        "external_model":policy["model"],"historical_work_replays":0,"automatic_promotions":0})
    checks={"twenty_four_phase_panels":complete["phase_count"]==24,"all_768_receipts":complete["receipt_count"]==768,
            "grammar_parent_exact":gmanifest["parent_length"]==len(gp),"grammar_delta_832":gmanifest["delta_length"]==768+24+len(RULES)==832,
            "grammar_reconstructs":digest_value(gp+gr)==gmanifest["target_digest"],"eleven_coordinates":cmeta["new_count"]==11,
            "coordinate_parent_396":cmeta["parent_count"]==396,"atlas_parent_exact":amanifest["parent_semantic_digest"]==digest_value(parent),
            "atlas_target_exact":amanifest["target_semantic_digest"]==digest_value(target),"atlas_nonempty":all(new[n] for n in COLLECTIONS),
            "v19_registry":benchmark_manifest["registry_version"]==19,"four_benchmark_clients":len(benchmark_packets)==4,
            "all_obligations_open":all(o["status"]=="open" for p in benchmark_packets.values() for o in p["hard_obligations"]),
            "halo_eight_packets":halo["packet_count"]==8,"assurance_green":all(assurance["checks"].values()),
            "zero_replays_promotions":complete["historical_work_replays"]==complete["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory241-publication-panel-v1","theory":241,"completeness_digest":complete["digest"],"assurance_digest":assurance["digest"],
        "coordinate_delta_digest":cmeta["digest"],"halo_manifest_digest":halo["digest"],"benchmark_manifest_digest":benchmark_manifest["digest"],
        "grammar_target_digest":gmanifest["target_digest"],"atlas_target_digest":amanifest["target_semantic_digest"],"historical_work_replays":0,"automatic_promotions":0},checks)
    if panel["failures"]:raise PublicationError(str({k:v for k,v in checks.items() if not v}))
    outputs={ROOT/"theory241-campaign-completeness.json":json_bytes(complete),ROOT/"theory241-publication-assurance.json":json_bytes(assurance),
             ROOT/"theory241-coordinate-delta.json":json_bytes(cmeta),ROOT/"theory241-coordinate-delta.jsonl":craw,ROOT/"theory241-closure-panel.json":json_bytes(panel),
             DIRECTORY/"grammar.jsonl":graw,DIRECTORY/"grammar-manifest.json":json_bytes(gmanifest),ATLAS_DIRECTORY/"manifest.json":json_bytes(amanifest),
             HALO_DIRECTORY/"manifest.json":json_bytes(halo),ROOT/"benchmark-clients/manifest-v19.json":json_bytes(benchmark_manifest),ROOT/"benchmark-clients/manifest.json":json_bytes(benchmark_manifest)}
    for path,packet in benchmark_packets.items():outputs[ROOT/path]=json_bytes(packet)
    for name,raw in araw.items():outputs[ATLAS_DIRECTORY/f"{name}.jsonl"]=raw
    if write:
        install(outputs,mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory241/grammar-manifest.json"))!=gmanifest["target_digest"]:raise PublicationError("grammar reconstruction")
        if digest_value(fast_materialize("atlas-deltas/theory241/atlas/manifest.json"))!=amanifest["target_semantic_digest"]:raise PublicationError("atlas reconstruction")
    return panel


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel=build(args.write)
    print(json.dumps({"failures":panel["failures"],"checks":panel["checks"],"atlas_target":panel["atlas_target_digest"]},indent=2))
    raise SystemExit(bool(panel["failures"]))
