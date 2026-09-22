#!/usr/bin/env python3
"""Append-only publication of Theory240 into grammar, atlas, coordinates, halo, and benchmarks."""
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
from theory240_campaign import PHASES
from theory240_common import FIRST_WORK, LAST_WORK, ROOT, digest, file_digest, finalize_panel, load, safe, seal, valid_digest
from theory240_search import RULES


PARENT_GRAMMAR = "atlas-deltas/theory239/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory239/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory240"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory240"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = (
    "same collision/family, component, codimension, coefficient, Tate twist, filtration, and monodromy retained",
    "ordinary Chow, prelog Chow, higher Chow, nearby, vanishing, matrix-factorization, and sheaf receivers distinguished",
    "source and search expose candidates; exact local checks and receiver-local mathematics adjudicate",
    "finite, kernel, mixed-source, source-scoped, conditional, proposal, negative, and universal authorities separated",
)


def evidence_for(work):
    match = re.search(r"\((evidence/Theory240-[^)]+\.json)\)", (ROOT/f"work-{work}.md").read_text())
    if not match or not (ROOT/match.group(1)).is_file(): raise PublicationError(f"missing receipt {work}")
    return match.group(1)


def phase_bounds():
    for i,(name,*_) in enumerate(PHASES):
        first=FIRST_WORK+32*i; yield name,first,first+31


def completeness():
    phases,receipts=[],[]
    for name,first,last in phase_bounds():
        path=f"theory240-{name}-phase-panel.json"; panel=load(path)
        if not valid_digest(panel) or panel["failures"]: raise PublicationError(f"bad phase {path}")
        phases.append({"phase":name,"path":path,"digest":panel["digest"],"sha256":file_digest(path),"work_range":[first,last]})
        for work in range(first,last+1):
            evidence=evidence_for(work); row=load(evidence)
            if not valid_digest(row) or row["work"]!=work or row["phase"]!=name or row["panel_digest"]!=panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"bad receipt {work}")
            receipts.append({"work":work,"evidence":evidence,"sha256":file_digest(evidence),"document":row["document"]})
    return seal({"schema":"Theory240-campaign-completeness-v1","phase_panels":phases,"receipts":receipts,
                 "phase_count":len(phases),"receipt_count":len(receipts),"work_range":[FIRST_WORK,LAST_WORK],
                 "historical_work_replays":0,"hard_discharges":0,"automatic_promotions":0})


def halo_index(halo):
    return {row["id"]:{**row,"client":client["client"]} for client in halo["clients"] for row in client.get("obligations",[])}


def benchmark_bundle():
    parent=load("benchmark-clients/manifest-v17.json"); halo=load("theory240-halo.json"); index=halo_index(halo)
    packets,entries={},[]; advances=0
    for entry in parent["clients"]:
        old=load(entry["path"]); packet=copy.deepcopy(old); packet.pop("digest",None)
        gains=[];statuses=[];remaining=[]
        for obligation in old["hard_obligations"]:
            row=index.get(obligation["id"])
            if row:
                gains.append(row["gain"]);statuses.append(row["conditioned_status"]);remaining.append(row["remaining"]);advances+=1
            else:
                client=next(c for c in halo["clients"] if c["client"]==entry["client_id"])
                gains.append(client["receipt"]);statuses.append("unchanged-open");remaining.append(obligation["statement"])
        packet.update({"schema":"BenchmarkClientSpec-v18","spec_version":18,"previous_packet_digest":old["digest"],
                       "campaign_state":{"campaign":"Theory240","authority":"append-only selected-rank49 Hodge wall delta; every standing hard obligation remains open",
                       "bounded_advances":gains,"conditioned_statuses":statuses,"remaining_native_inputs":remaining,
                       "hard_discharges":[],"next_exact_input":next((r for s,r in zip(statuses,remaining) if s!="unchanged-open"),remaining[0])}})
        packet["version_pins"]={**packet.get("version_pins",{}),"Theory240_synthesis_digest":load("theory240-synthesis.json")["digest"],
                                "Theory240_adjudication_digest":load("theory240-adjudication.json")["digest"],
                                "Theory240_policy_digest":load("theory240-trajectory-policy.json")["digest"],
                                "parent_v17_manifest_digest":parent["digest"],"automatic_promotions":0}
        packet=seal(packet); path=f"benchmark-clients/{entry['client_id']}-v18.json"; packets[path]=packet
        entries.append({"client_id":entry["client_id"],"path":path,"digest":packet["digest"],"spec_version":18})
    manifest=seal({"schema":"BenchmarkClientManifest-v18","registry_version":18,"previous_manifest_path":"benchmark-clients/manifest-v17.json",
                   "previous_manifest_digest":parent["digest"],"clients":entries,"policy":parent["policy"],
                   "hard_discharge_count":0,"local_advance_count":advances,"automatic_promotions":0})
    return packets,manifest


def grammar_bundle():
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=[]
    for name,first,last in phase_bounds():
        for work in range(first,last+1):
            rows.append({"name":f"Theory240Work{work}","arity":1,"input_sorts":["ScopedEvidence"],"output_sort":"ClaimReceipt",
                         "guards":list(GUARDS),"lane":"theory240-receipt","status":"receipt-address","semantic_executable":False,
                         "executor":None,"residual":"receipt is not itself a proof","evidence":evidence_for(work),"work":work})
        rows.append({"name":"Theory240Phase"+safe(name).title().replace("-",""),"arity":1,"input_sorts":["TypedClaimFamily"],
                     "output_sort":"ValidatedPhasePacket","guards":list(GUARDS),"lane":"theory240-phase","status":"panel-backed",
                     "semantic_executable":False,"executor":None,"residual":"authority remains claim-local","evidence":evidence_for(last),"work":last})
    for rule in RULES:
        rows.append({"name":"T240"+rule.name,"arity":len(rule.inputs),"input_sorts":list(rule.inputs),"output_sort":rule.output,
                     "guards":list(GUARDS),"lane":"theory240-Hodge-wall-schema","status":rule.authority,"semantic_executable":True,
                     "executor":"apoly/theory240_search.py","residual":", ".join(rule.residuals) or "manual theorem promotion required",
                     "evidence":"theory240-search.json","work":LAST_WORK})
    for i,row in enumerate(rows,1): row["id"]=f"P{len(parent)+i}"
    raw="".join(atlas_canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows)).encode("ascii")
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
              "parent_manifest_sha256":file_digest(PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),
              "delta_path":"atlas-deltas/theory240/grammar.jsonl","delta_sha256":hashlib.sha256(raw).hexdigest(),"delta_length":len(rows),
              "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    return parent,rows,raw,manifest


def coordinate(identifier,kind,carrier,values,axes,authority,evidence,guards=()):
    source=load(evidence); typed={"carrier":carrier,"coefficient":"declared per axis","coordinate_type":kind,"values":values,"axes":axes}
    return {"schema":"Theory240-coordinate-object-v1","id":identifier,"coordinate_type":kind,"carrier":carrier,"coefficient":"declared per axis",
            "values":values,"axes":axes,"shape":[len(values)],"normalization":"literal exact","observer":kind,"authority":authority,
            "guards":list(guards),"symmetry":[],"provenance":{"extractor":"Theory240TypedCoordinate/v1","path":evidence,"source_digest":source["digest"]},
            "raw_value_hash":digest(values),"shape_hash":digest([len(values)]),"typed_value_hash":digest(typed),
            "semantic_hash":digest({"typed":typed,"guards":list(guards),"authority":authority})}


def coordinate_bundle():
    search=load("theory240-search.json"); statuses=search["status_counts"]; corpus=load("theory240-corpus.json")
    rows=[
        coordinate("coord-t240-collision-spectrum","CollisionSpectrumProfile","selected split-octic collision",[2401,301,35,231,35,49,252],
                   ["Milnor","minus-one","low-band","middle-band","high-band","selected","minus-one-complement"],"finite-exact","theory240-collision-mathematics.json"),
        coordinate("coord-t240-specialization","CollisionSpecializationProfile","rank-343 plane lattice at one root collision",[343,294,49,245,49],
                   ["source-rank","ordinary-image","ordinary-kernel","integral-free-coinvariant","two-torsion-multiplicity"],"finite-exact","theory240-specialization.json"),
        coordinate("coord-t240-exceptional-gram","ExceptionalPlaneGramProfile","D1 exceptional surfaces",[64,15,49,2,-14,98,385],
                   ["raw-generators","relations","rank","no-shared","one-shared","diagonal","det-exponent"],"finite-exact-mixed-source","theory240-exceptional-gram.json"),
        coordinate("coord-t240-semistable","SemistableReceiverProfile","degree-eight weighted model",[4,1,1,1,1,8,2,49],
                   ["w-x","w-y1","w-y2","w-y3","w-y4","degree","components","selected-rank"],"mixed-exact-source","theory240-semistable.json"),
        coordinate("coord-t240-categorical","RelativeOrlovProfile","hyperbolically stabilized split-octic LG family",[8,6,2,-1,0,49],
                   ["degree","variables","gap","complement-1","complement-2","selected-rank"],"source-scoped-partial","theory240-categorical-lift.json"),
        coordinate("coord-t240-wall","DominanceNoveltyProfile","three surface-support families in octic P5",[45,9,36,81,17,64,164,172,-8],
                   ["plane-conditions","plane-tangent","plane-defect","quadric-conditions","quadric-tangent","quadric-defect","ambient-conditions","ambient-tangent","ambient-defect"],"finite-exact-negative","theory240-wall-funnel.json"),
        coordinate("coord-t240-higher-cycle","HigherCycleDebtProfile","split-octic semistable higher-cycle interfaces",[3,7,64,49,0],
                   ["typed-carriers","native-debts","raw-pairs","candidate-rank","constructed-Bloch-cycles"],"conditional","theory240-higher-cycle.json"),
        coordinate("coord-t240-corpus","TargetedCorpusProfile","Theory240 read-only corpus",[corpus["targeted_source_count"],corpus["inherited_32_paper_deck"]["paper_count"],len(corpus["ranked_adapters"]),len(corpus["rejected_false_sources"])],
                   ["targeted-sources","inherited-deck","ranked-adapters","false-source-rejections"],"source-audit","theory240-corpus.json"),
        coordinate("coord-t240-search","WallSearchProfile","Theory240 typed wall grammar",[search["rule_count"],search["candidate_count"],statuses["grounded-route"],statuses["conditional-route"],statuses["abductive-hole"]],
                   ["rules","candidates","grounded","conditional","holes"],"checked-proposal","theory240-search.json"),
        coordinate("coord-t240-halo","BenchmarkHaloProfile","four standing clients",[4,3,2,0],
                   ["clients","strict-Hodge-gains","selected-inputs-filled","hard-discharges"],"manual-advisory","theory240-halo.json"),
        coordinate("coord-t240-campaign","CampaignProfile","Theory240 append-only ledger",[24,768,41,13,0],
                   ["phases","works","adjudicated-candidates","Lean-theorems","automatic-promotions"],"protocol-exact","theory240-campaign-ledger.json"),
    ]
    raw="".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii"); parent_count=load("theory239-coordinate-delta.json")["target_count"]
    meta=seal({"schema":"Theory240-coordinate-delta-v1","parent_count":parent_count,"parent_delta":"theory239-coordinate-delta.jsonl",
               "new_count":len(rows),"target_count":parent_count+len(rows),"jsonl":"theory240-coordinate-delta.jsonl",
               "jsonl_sha256":hashlib.sha256(raw).hexdigest(),"records":rows})
    return rows,raw,meta


def fibre(**updates):
    return {"carrier":"typed-complex","coefficient":"retained","grading":"retained","orientation":"retained","occurrence":"retained",
            "action":"retained","filtration":"retained","effectivity":"retained","observer_family":"retained","receiver":"retained",
            "source_version":"retained","residual_family":"retained","authority":"scoped","registry_version":"Theory240-v1",**updates}


def node(slug,name,status,carrier,rank=8,lineage="theory240-client",features=None):
    row={"id":"t240-"+slug,"name":name,"rank":rank,"lineage":lineage,"status":status,"carrier":carrier,
         "fiber":fibre(authority=status,receiver=slug)}
    if features is not None: row["features"]=[features]
    return row


def atlas_additions(coordinates):
    out={name:[] for name in COLLECTIONS};nodes,edges,cells,routes,residuals=(out[n] for n in COLLECTIONS)
    nodes.append(node("theory","Theory240 selected Hodge wall completion","mixed-authority","theory240-synthesis.json",155,"theory240"))
    edges.append({"id":"t240-e-parent","source":"t239-theory","target":"t240-theory","kind":"semistable-exceptional-specialization-extension",
                  "strength":"append-only","lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":"theory240-synthesis.json"})
    clients=(("collision","correct collision geometry","finite-exact","theory240-collision-mathematics.json"),
             ("semistable","same-collision semistable receiver","mixed-exact-source","theory240-semistable.json"),
             ("exceptional","exceptional Gram theorem","finite-exact-mixed-source","theory240-exceptional-gram.json"),
             ("higher","higher-cycle interface","conditional","theory240-higher-cycle.json"),
             ("categorical","relative categorical lift","source-scoped-partial","theory240-categorical-lift.json"),
             ("wall","wall replacement funnel","mixed-negative-conditional","theory240-wall-funnel.json"),
             ("corpus","targeted corpus","source-audit","theory240-corpus.json"),
             ("search","guarded multiscale search","checked-proposal","theory240-search.json"),
             ("adjudication","manual adjudication","manual-scoped","theory240-adjudication.json"),
             ("halo","conditioned benchmark halo","manual-advisory","theory240-halo.json"),
             ("policy","trajectory policy","computational-advisory","theory240-trajectory-policy.json"),
             ("formal","selective Lean kernel","kernel-checked","theory240-lean-build-receipt.json"),
             ("review","reconstruction and hostile review","independent-review","theory240-review.json"))
    for slug,name,status,carrier in clients:
        nodes.append(node("client-"+slug,name,status,carrier));edges.append({"id":"t240-e-client-"+slug,"source":"t240-client-"+slug,"target":"t240-theory",
        "kind":"validated-client-of-campaign","strength":status,"lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":carrier})
    for row in coordinates:
        slug=row["id"].removeprefix("coord-t240-");nodes.append(node("coord-"+slug,row["coordinate_type"],row["authority"],row["provenance"]["path"],9,"theory240-coordinate",row["semantic_hash"]))
        edges.append({"id":"t240-e-coord-"+slug,"source":"t240-coord-"+slug,"target":"t240-theory","kind":"typed-coordinate-of-campaign",
                      "strength":row["authority"],"lossy":False,"open_frontier":False,"reflects":True,"guards":list(GUARDS),"evidence":row["provenance"]["path"]})
    sections=(("collision","collision/semistable/exceptional chart",["t240-client-collision","t240-client-semistable","t240-client-exceptional"]),
              ("analytic","higher-cycle and categorical chart",["t240-client-higher","t240-client-categorical"]),
              ("global","wall and corpus chart",["t240-client-wall","t240-client-corpus"]),
              ("discovery","search/adjudication/halo chart",["t240-client-search","t240-client-adjudication","t240-client-halo"]),
              ("policy","trajectory policy chart",["t240-client-search","t240-client-policy"]),
              ("assurance","formal and review chart",["t240-client-formal","t240-client-review"]))
    for i,(slug,name,incidence) in enumerate(sections): cells.append({"id":"t240-cell-"+slug,"name":name,"rank":22+i,"status":"guarded-cross-chart","incidence":incidence,"fiber":fibre(authority="mixed-guarded",receiver=slug)})
    cells.append({"id":"t240-cell-unified","name":"Theory240 guarded wall synthesis","rank":38,"status":"guarded-cross-chart",
                  "incidence":[row["id"] for row in cells],"fiber":fibre(authority="mixed-guarded",receiver="unified")})
    search=load("theory240-search.json"); decisions={row["candidate_id"]:row for row in load("theory240-adjudication.json")["decisions"]}
    for i,candidate in enumerate(search["retained_candidates"],1):
        decision=decisions[candidate["candidate_id"]];routes.append({"id":f"T240-ADJ-{i:03d}","role":"manual-wall-adjudication","status":decision["disposition"],
        "evidence":"theory240-adjudication.json","route":[candidate["candidate_id"]]+candidate["route"],"authority":candidate["authority"],"residual":candidate["missing"]+candidate["residuals"]})
    for i,row in enumerate(halo_index(load("theory240-halo.json")).values(),1):
        routes.append({"id":f"T240-HALO-{i:02d}","role":"benchmark-halo","status":row["conditioned_status"],"evidence":"theory240-halo.json",
                       "route":[row["id"]],"authority":"manual-advisory","residual":[row["remaining"]]})
    for rule in RULES:
        routes.append({"id":"T240-SCHEMA-"+safe(rule.name).upper(),"role":"Hodge-wall-construction-schema","status":rule.authority,
                       "evidence":"apoly/theory240_search.py","route":[rule.name,rule.output],"authority":rule.authority,
                       "residual":list(rule.residuals) or ["manual theorem promotion required"]})
    synthesis=load("theory240-synthesis.json")
    for i,text in enumerate(synthesis["recommended_successor"]["lanes"],1):
        routes.append({"id":f"T240-SUCCESSOR-{i:02d}","role":"ranked-successor","status":"open","evidence":"theory240-synthesis.json","route":[text],"authority":"manual-scoped","residual":[text]})
        residuals.append({"id":f"T240-RESIDUAL-SUCCESSOR-{i:02d}","carrier":"t240-theory","observer":"successor native debt","kernel":text,
                          "zero_means":text+" is discharged","status":"open","guards":list(GUARDS),"fiber":fibre(authority="proposal-only")})
    for name,row in synthesis["decisive_inputs"].items():
        residuals.append({"id":"T240-RESIDUAL-"+safe(name).upper(),"carrier":"t240-theory","observer":name,"kernel":row["remaining"],
                          "zero_means":name+" is natively discharged on its declared scope","status":row["status"],"guards":list(GUARDS),"fiber":fibre(authority=row["status"])})
    for entry in load("benchmark-clients/manifest-v17.json")["clients"]:
        for obligation in load(entry["path"])["hard_obligations"]:
            residuals.append({"id":"T240-RESIDUAL-BENCHMARK-"+safe(obligation["id"]).upper(),"carrier":"t240-theory","observer":entry["client_id"],
                              "kernel":obligation["id"],"zero_means":"standing hard obligation has a native proof","status":"open","guards":list(GUARDS),
                              "fiber":fibre(authority="open",receiver=entry["client_id"])})
    return out


def atlas_bundle(coords,coord_meta):
    parent=fast_materialize(PARENT_ATLAS);new=atlas_additions(coords);overlay={k:v for k,v in parent.items() if k not in new}
    synthesis=load("theory240-synthesis.json");overlay.update({"format_version":2,"identifier":"Coh_poly/Theory240-Hodge-wall-completion/v1","work":LAST_WORK,
        "parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory240/grammar-manifest.json","halo":"halo-deltas/theory240/manifest.json",
        "benchmark_registry":"benchmark-clients/manifest-v18.json","coordinate_registry":{"parent_count":coord_meta["parent_count"],"delta":coord_meta["jsonl"],"count":coord_meta["target_count"]},
        "global_counts":{n:len(parent[n])+len(new[n]) for n in COLLECTIONS},"new_counts":{n:len(new[n]) for n in COLLECTIONS},
        "global_frontiers":list(parent.get("global_frontiers",[]))+[r["id"] for r in new["residual_signatures"]],
        "aggregate_theorem":synthesis["headline_theorems"][2],"authority":"search/literature propose; exact and receiver-local mathematics adjudicate"})
    target=dict(overlay);target.update({n:parent[n]+new[n] for n in COLLECTIONS});raws={};collections={};deltas={}
    for name in COLLECTIONS:
        start=len(parent[name]);rows=new[name];raw="".join(atlas_canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows)).encode("ascii")
        raws[name]=raw;collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":f"atlas-deltas/theory240/atlas/{name}.jsonl","file_sha256":hashlib.sha256(raw).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":file_digest(PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),
              "collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    return parent,new,target,raws,manifest


def validate_atlas(parent,new,target):
    for name in COLLECTIONS:
        ids=[r["id"] for r in new[name]]
        if len(ids)!=len(set(ids)) or set(ids)&{r["id"] for r in parent[name]}: raise PublicationError(f"ID collision {name}")
    node_ids={r["id"] for r in target["nodes"]}
    for row in new["edges"]:
        if row["source"] not in node_ids or row["target"] not in node_ids: raise PublicationError(f"endpoint {row['id']}")
    ids=node_ids|{r["id"] for r in target["edges"]}|{r["id"] for r in target["higher_cells"]}
    for row in new["higher_cells"]:
        if any(x not in ids for x in row.get("incidence",[])): raise PublicationError(f"incidence {row['id']}")


def halo_manifest():
    packets=[]
    for path,kind in (("theory240-blind.md","role-report"),("theory240-blind.json","packet"),("theory240-blind-computation-panel.json","panel"),
                      ("theory240-corpus.md","source-report"),("theory240-corpus.json","packet"),("theory240-corpus-computation-panel.json","panel"),
                      ("theory240-halo.json","packet"),("theory240-halo-computation-panel.json","panel")):
        value=load(path) if path.endswith(".json") else None;packets.append({"path":path,"kind":kind,"sha256":file_digest(path),"digest":value.get("digest") if value else None})
    return seal({"schema":"Theory240-halo-delta-manifest-v1","campaign":"Theory240","parent_manifest":"halo-deltas/theory239/manifest.json",
                 "parent_manifest_sha256":file_digest("halo-deltas/theory239/manifest.json"),"blind_input_manifest":"benchmark-clients/manifest-v17.json",
                 "published_registry_manifest":"benchmark-clients/manifest-v18.json","blind_isolation":"logical input boundary before source exposure",
                 "packet_count":len(packets),"packets":packets,"automatic_promotions":0})


def build(write=False):
    complete=completeness();benchmark_packets,benchmark_manifest=benchmark_bundle();gp,gr,graw,gmanifest=grammar_bundle()
    coords,craw,cmeta=coordinate_bundle();parent,new,target,araw,amanifest=atlas_bundle(coords,cmeta);validate_atlas(parent,new,target);halo=halo_manifest()
    lean=load("theory240-lean-build-receipt.json");adjudication=load("theory240-adjudication.json");search=load("theory240-search.json");policy=load("theory240-trajectory-policy.json")
    assurance=seal({"schema":"Theory240-publication-assurance-v1","Lean_digest":lean["digest"],"reconstruction_digest":load("theory240-independent-reconstruction.json")["digest"],
        "review_digest":load("theory240-review.json")["digest"],"campaign_digest":load("theory240-campaign-ledger.json")["digest"],
        "checks":{"Lean_clean":not lean["unexpected_axioms"],"reconstruction_green":load("theory240-reconstruction-computation-panel.json")["failures"]==0,
                  "review_green":load("theory240-review-computation-panel.json")["failures"]==0,"campaign_green":load("theory240-campaign-computation-panel.json")["failures"]==0,
                  "all_candidates_adjudicated":len(adjudication["decisions"])==search["candidate_count"],"all_benchmarks_open":load("theory240-halo.json")["hard_discharges"]==0,
                  "RL_disabled":policy["RL_enabled"] is False,"zero_promotions":adjudication["automatic_promotions"]==policy["automatic_promotions"]==0},
        "external_model":policy["model"],"historical_work_replays":0,"automatic_promotions":0})
    checks={"twenty_four_phase_panels":complete["phase_count"]==24,"all_768_receipts":complete["receipt_count"]==768,
            "grammar_parent_exact":gmanifest["parent_length"]==len(gp),"grammar_delta_834":gmanifest["delta_length"]==768+24+len(RULES)==834,
            "grammar_reconstructs":digest_value(gp+gr)==gmanifest["target_digest"],"eleven_coordinates":cmeta["new_count"]==11,
            "coordinate_parent_385":cmeta["parent_count"]==385,"atlas_parent_exact":amanifest["parent_semantic_digest"]==digest_value(parent),
            "atlas_target_exact":amanifest["target_semantic_digest"]==digest_value(target),"atlas_nonempty":all(new[n] for n in COLLECTIONS),
            "v18_registry":benchmark_manifest["registry_version"]==18,"four_benchmark_clients":len(benchmark_packets)==4,
            "all_obligations_open":all(o["status"]=="open" for p in benchmark_packets.values() for o in p["hard_obligations"]),
            "halo_eight_packets":halo["packet_count"]==8,"assurance_green":all(assurance["checks"].values()),
            "zero_replays_promotions":complete["historical_work_replays"]==complete["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory240-publication-panel-v1","theory":240,"completeness_digest":complete["digest"],"assurance_digest":assurance["digest"],
        "coordinate_delta_digest":cmeta["digest"],"halo_manifest_digest":halo["digest"],"benchmark_manifest_digest":benchmark_manifest["digest"],
        "grammar_target_digest":gmanifest["target_digest"],"atlas_target_digest":amanifest["target_semantic_digest"],"historical_work_replays":0,"automatic_promotions":0},checks)
    if panel["failures"]: raise PublicationError(str({k:v for k,v in checks.items() if not v}))
    outputs={ROOT/"theory240-campaign-completeness.json":json_bytes(complete),ROOT/"theory240-publication-assurance.json":json_bytes(assurance),
             ROOT/"theory240-coordinate-delta.json":json_bytes(cmeta),ROOT/"theory240-coordinate-delta.jsonl":craw,ROOT/"theory240-closure-panel.json":json_bytes(panel),
             DIRECTORY/"grammar.jsonl":graw,DIRECTORY/"grammar-manifest.json":json_bytes(gmanifest),ATLAS_DIRECTORY/"manifest.json":json_bytes(amanifest),
             HALO_DIRECTORY/"manifest.json":json_bytes(halo),ROOT/"benchmark-clients/manifest-v18.json":json_bytes(benchmark_manifest),ROOT/"benchmark-clients/manifest.json":json_bytes(benchmark_manifest)}
    for path,packet in benchmark_packets.items(): outputs[ROOT/path]=json_bytes(packet)
    for name,raw in araw.items(): outputs[ATLAS_DIRECTORY/f"{name}.jsonl"]=raw
    if write:
        install(outputs,mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory240/grammar-manifest.json"))!=gmanifest["target_digest"]: raise PublicationError("grammar reconstruction")
        if digest_value(fast_materialize("atlas-deltas/theory240/atlas/manifest.json"))!=amanifest["target_semantic_digest"]: raise PublicationError("atlas reconstruction")
    return panel


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel=build(args.write)
    print(json.dumps({"failures":panel["failures"],"checks":panel["checks"],"atlas_target":panel["atlas_target_digest"]},indent=2))
    raise SystemExit(bool(panel["failures"]))
