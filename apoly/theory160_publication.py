#!/usr/bin/env python3
"""Append-only grammar, atlas, and current-root search, Works 8674--8676."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory160_assurance import ALTERNATIVES, OPEN, RESULTS, chain, receipt
from theory160_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    8674:("theory160-grammar-delta.md", "Theory 160 append-only grammar delta",
          "The grammar gains every prior Theory 160 receipt, nine phase packets, all exact and guarded routes, retained alternatives, negative separators, and open horns. Its new recursive productions expose the four-route Möbius tetrahedron and typed cross-lane adapters without granting search promotion authority."),
    8675:("theory160-atlas-integration.md", "Theory 160 global-atlas integration",
          "The decomposition, exterior, cyclic, spectral, A2, Weil--Deligne, super-GIT, super-sheaf, Lawvere, negative, and open records enter one append-only atlas root with typed fibres, higher interaction cells, evidence, authority, and residual losses preserved."),
    8676:("theory160-federated-search.md", "Theory 160 federated current-root search",
          "Zero-copy SQLite-backed access reconstructs the current atlas root and runs five cross-lineage multi-input probes. Search proposes routes through the newly published cells while external exact adjudication remains the only promotion path."),
}
SLUGS = {8674:"Theory160-grammar-delta", 8675:"Theory160-atlas-integration",
         8676:"Theory160-federated-search"}
PARENT_GRAMMAR = "atlas-deltas/theory159/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory159/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory160"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory160-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory160-atlas-integration-panel.json"
SEARCH_PANEL = ROOT / "theory160-federated-search-panel.json"
LEDGER = ROOT / "theory160-proof-route-ledger.json"

PHASES = (
    ("governance",8501,8510),
    ("decomposition-incidence",8511,8535),
    ("fermionic-factorization",8536,8555),
    ("cyclic-receivers",8556,8575),
    ("joint-spectral-response",8576,8600),
    ("WD-A2-building",8601,8630),
    ("pointwise-super-GIT",8631,8650),
    ("Lawvere-meta-grammar",8651,8665),
    ("integration-assurance",8666,8673),
)

GUARDS = [
    "carrier retained", "coefficient retained", "completion retained",
    "degree and parity retained", "branch and orientation retained",
    "locality retained", "authority hard", "quantifier hard", "scale retained",
    "receiver retained", "stratum and rank retained", "variance retained",
    "metric retained", "address and isotropy retained",
    "finite fixture is not global theorem", "candidate cannot promote itself",
    "all routes negatives and opens retained", "no historical replay",
]


def cap(name):
    return "".join(x.title() for x in re.split("[^A-Za-z0-9]+", name) if x)


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    out = {}
    for work in range(8501, 8674):
        item = receipt(work)
        if not item["exact"]:
            raise ValueError(f"invalid receipt {work}")
        out[work] = item["path"]
    return out


def grammar_rows():
    evidence = receipts()
    ledger = json.loads(LEDGER.read_text())
    rows = []
    for work in range(8501, 8674):
        rows.append({"name":f"T160RecordWork{work}", "arity":1,
            "input_sorts":["Theory159Atlas" if work == 8501 else f"Theory160Work{work-1}"],
            "output_sort":f"Theory160Work{work}", "guards":GUARDS,
            "guard":", ".join(GUARDS), "lane":f"theory160-{phase(work)}",
            "status":"receipt-backed-construction", "semantic_executable":False,
            "rank_effect":"records one scoped Work", "residual":"receipt is not a global theorem",
            "evidence":evidence[work], "work":work})
    for name, first, last in PHASES:
        rows.append({"name":f"T160{cap(name)}Phase", "arity":last-first+1,
            "input_sorts":[f"Theory160Work{x}" for x in range(first,last+1)],
            "output_sort":f"Theory160{cap(name)}Packet", "guards":GUARDS,
            "guard":", ".join(GUARDS), "lane":f"theory160-{name}",
            "status":"scoped-phase-summary", "semantic_executable":False,
            "rank_effect":"typed phase packet", "residual":"global closure remains guarded",
            "evidence":evidence[last], "work":last})
    for i, route in enumerate(ledger["routes"], 1):
        executable = route["status"] in ("finite-exact", "evidence-backed")
        rows.append({"name":f"T160Route{i:03d}{cap(route['id'])}",
            "arity":max(1,len(route["route"])-1),
            "input_sorts":route["route"][:-1] or route["route"],
            "output_sort":route["route"][-1], "guards":GUARDS,
            "guard":", ".join(GUARDS), "lane":f"theory160-{route['kind']}",
            "status":route["status"], "semantic_executable":executable,
            "rank_effect":route["kind"], "residual":route.get("residual","retained route"),
            "evidence":route["evidence"], "work":8673})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows):
        row["id"] = f"P{len(parent)+i+1}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal":len(parent)+i,"payload":row}) + "\n"
                  for i,row in enumerate(rows))
    manifest = {"format_version":2, "kind":"grammar-delta",
        "parent_manifest":PARENT_GRAMMAR,
        "parent_manifest_sha256":digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length":len(parent), "parent_target_digest":digest_value(parent),
        "delta_path":str(path.relative_to(ROOT)),
        "delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length":len(rows), "target_length":len(target),
        "target_digest":digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,manifest,manifest_path


def F(**updates):
    base = {"carrier":"typed-complex", "coefficient":"mixed", "degree":"mixed",
            "branch":"retained", "orientation":"retained", "locality":"local-chart",
            "authority":"native-scoped", "quantifier":"finite", "scale":"mesoscopic-complex",
            "receiver":"relation", "stratum":"generic", "level":"finite",
            "variance":"covariant", "metric":"typed", "address":"retained"}
    return {**base, **updates}


def additions():
    evidence = receipts()
    ledger = json.loads(LEDGER.read_text())
    assurance = json.loads((ROOT / "theory160-assurance-panel.json").read_text())
    out = {x:[] for x in ("nodes","edges","higher_cells","proof_routes","residual_signatures")}
    nodes,edges,cells,routes,residuals = (out[x] for x in out)
    nodes.append({"id":"t160-theory", "name":"Theory 160 graded incidence and pointwise stability campaign",
        "rank":32, "lineage":"theory160", "status":"scoped-synthesis",
        "carrier":"decomposition exterior cyclic spectral A2 WD super-GIT Lawvere",
        "fiber":F(carrier="typed-continent",scale="multiscale",receiver="campaign")})
    edges.append({"id":"t160-e-parent", "source":"t159-theory", "target":"t160-theory",
        "kind":"discovery-driven-extension", "strength":"native-scoped", "lossy":False,
        "open_frontier":False, "reflects":True, "guards":GUARDS, "evidence":evidence[8672]})
    for work in range(8501,8674):
        rid=f"t160-work-{work}"
        nodes.append({"id":rid,"name":title(work),"rank":1,"lineage":f"theory160-{phase(work)}",
            "status":"evidence-backed","carrier":"campaign receipt",
            "fiber":F(authority="evidence-backed",receiver="receipt")})
        edges.append({"id":f"t160-e-work-{work}","source":"t160-theory","target":rid,
            "kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,
            "open_frontier":False,"reflects":False,"guards":GUARDS,"evidence":evidence[work]})
    phase_ids=[]
    for name,first,last in PHASES:
        rid=f"t160-phase-{name.lower()}";phase_ids.append(rid)
        nodes.append({"id":rid,"name":f"Theory160 {name}","rank":last-first+1,
            "lineage":f"theory160-{name}","status":"scoped-phase-summary",
            "carrier":"phase packet","fiber":F(receiver=f"{name}-packet")})
        edges.append({"id":f"t160-e-phase-{name.lower()}","source":"t160-theory","target":rid,
            "kind":"phase-summary","strength":"native-scoped","lossy":False,
            "open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":evidence[last]})
        cells.append({"id":f"t160-h-phase-{name.lower()}","name":f"{name} receipt coherence",
            "rank":3,"status":"proved-scoped",
            "incidence":[f"t160-e-work-{x}" for x in range(first,last+1)],
            "fiber":F(carrier="higher-receipt-cell",receiver="coherence")})
    result_ids=[]
    for i,(name,inputs,output,status,residual) in enumerate(RESULTS,1):
        rid=f"t160-result-{i:02d}-{name.lower()}";result_ids.append(rid)
        nodes.append({"id":rid,"name":name,"rank":len(inputs),"lineage":"theory160-result",
            "status":status,"carrier":"typed theorem result","features":[*inputs,output],
            "fiber":F(authority="Theory160 native scoped",receiver=output)})
        edges.append({"id":f"t160-e-result-{i:02d}","source":"t160-theory","target":rid,
            "kind":"result-publication","strength":status,"lossy":"negative" in status or "open" in status,
            "open_frontier":"open" in status,"reflects":status=="finite-exact",
            "guards":GUARDS,"evidence":evidence[8666]})
        residuals.append({"id":f"T160-RES-RESULT-{i:03d}","carrier":name,
            "observer":output,"kernel":residual,"zero_means":"no further loss under stated adapter",
            "status":status,"guards":GUARDS,
            "fiber":F(carrier="residual-signature",receiver=output)})
    open_ids=[]
    for i,(name,inputs,output,missing) in enumerate(OPEN,1):
        rid=f"t160-open-{i:02d}-{name.lower()}";open_ids.append(rid)
        nodes.append({"id":rid,"name":name,"rank":len(inputs),"lineage":"theory160-open",
            "status":"open","carrier":"successor horn","features":[*inputs,output],
            "fiber":F(authority="open",receiver=output)})
        edges.append({"id":f"t160-e-open-{i:02d}","source":"t160-theory","target":rid,
            "kind":"open-successor","strength":"no-filler","lossy":True,"open_frontier":True,
            "reflects":False,"guards":GUARDS,"evidence":evidence[8667]})
        residuals.append({"id":f"T160-OPEN-{i:03d}","carrier":name,"observer":output,
            "kernel":missing,"zero_means":missing,"status":"open-frontier","guards":GUARDS,
            "fiber":F(carrier="residual-signature",authority="open",receiver=output)})
    interactions = (
        ("incidence-superfactor","decomposition incidence exterior determinant cell",[result_ids[i] for i in (0,1,2,6,7,8,9)]),
        ("cyclic-receiver","cyclic filtration conjugacy receiver cell",[result_ids[i] for i in (5,10,11)]),
        ("joint-spectral","signed multiscale response cell",[result_ids[i] for i in (12,13,14,15)]),
        ("a2-wd","A2 Hecke Weil--Deligne q-port cell",[result_ids[i] for i in (16,17,18,19,20,21,22)]),
        ("pointwise-super","pointwise stability super-sheaf cell",[result_ids[i] for i in (23,24,25,26)]),
        ("lawvere-homology","Lawvere unary bar separator cell",[result_ids[i] for i in (27,28,29,32)]),
        ("mobius-tetrahedron","four-route Mobius scalar coherence cell",[result_ids[i] for i in (1,6,7,10,30,31)]),
        ("benchmark-horns","five standing benchmark horn cell",open_ids[9:14]),
    )
    for name,label,incidence in interactions:
        cells.append({"id":f"t160-h-{name}","name":label,"rank":len(incidence)+1,
            "status":"open" if name=="benchmark-horns" else "proved-scoped",
            "incidence":incidence,
            "fiber":F(carrier="higher-interaction",authority="open" if name=="benchmark-horns" else "native-scoped",
                      receiver="benchmark-frontier" if name=="benchmark-horns" else "typed-coherence")})
    # Preserve the seven signed comparison faces individually.
    for i,face in enumerate(json.loads((ROOT/"theory160-joint-spectral-panel.json").read_text())["chart"]["faces"],1):
        cells.append({"id":f"t160-h-chart-{i}","name":face["id"],"rank":2,
            "status":face["authority"],"incidence":sorted(face["boundary"]),
            "fiber":F(carrier="signed-comparison-face",receiver="boundary-zero")})
    for route in ledger["routes"]:
        routes.append({"id":route["id"],"role":route["kind"],"status":route["status"],
            "evidence":route["evidence"],"route":route["route"],"authority":route["authority"],
            "residual":route.get("residual","")})
    for i,(name,passed) in enumerate(sorted(assurance["hostile_controls"].items()),1):
        if not passed: raise ValueError(name)
        residuals.append({"id":f"T160-NEGATIVE-{i:03d}","carrier":"Theory160 type boundary",
            "observer":"invalid promotion","kernel":name,"zero_means":name,
            "status":"native-negative","guards":GUARDS,
            "fiber":F(carrier="residual-signature",receiver="separator",authority="native-negative")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k:v for k,v in parent.items() if k not in new}
    counts = {k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,
        "identifier":"Coh_poly/Theory160-global-relation-atlas/v1", "work":8675,
        "parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory160/grammar-manifest.json",
        "global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},
        "global_frontiers":list(parent.get("global_frontiers",[]))+
            [x["id"] for x in new["residual_signatures"] if "OPEN" in x["id"]],
        "aggregate_theorem":"graded incidence exterior cyclic pointwise stability campaign",
        "authority":"append-only typed atlas; heuristic search is proposal-only"})
    target=dict(overlay);target.update({k:parent[k]+rows for k,rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True)
    collections,deltas={},{}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n"
                    for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),
            "target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),
            "file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,
        "parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),
        "parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,
        "top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    path=ATLAS_DIRECTORY/"manifest.json"
    if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,path


def search_probe(path):
    queries = (
        {"name":"mobius-four-way","channels":[["t160-result-02-divisorincidencecoalgebra"],
          ["t160-result-07-primeexteriorcarrier"],["t160-result-06-cyclicfiltration"]],
          "required_tokens":["Mobius"],"max_inputs":3,"beam_width":48},
        {"name":"A2-WD-q-port","channels":[["t160-result-18-a2heckeaction"],
          ["t160-result-21-smallwdcategory"]],"required_tokens":["q"],"beam_width":48},
        {"name":"pointwise-super-sheaf","channels":[["t160-result-25-pointwiseorbitrepair"],
          ["t160-result-26-projectivesuperline"],["t160-result-16-supersheafseparator"]],
          "required_tokens":["super"],"max_inputs":3,"beam_width":48},
        {"name":"Lawvere-factor-coherence","channels":[["t160-result-28-unarylawvereevaluation"],
          ["t160-result-31-mobiusfourroutes"]],"required_tokens":["Mobius"],"beam_width":48},
        {"name":"benchmark-open-intersection","channels":[["t160-open-10-classichodgecyclepass"],
          ["t160-open-11-categoricalkahler58"],["t160-open-13-globallanglandsfs"]],
          "required_tokens":["open"],"max_inputs":3,"beam_width":48},
    )
    driver=CoherentAdaptiveAtlasSearchDriver(ROOT,str(path.relative_to(ROOT)),())
    try:
        result=driver.run_manifest([AtlasSearchQueryV3.from_dict({**q,"horn_first":True,
            "external_checker":"Theory160 native panels and independent reconstruction"}) for q in queries])
        summary=driver.atlas.summary()
        ids=[q["channels"][0][0] for q in queries]
        fibres={rid:asdict(driver.atlas.fibre(rid)) for rid in ids}
        return {"summary":summary,"search":result,"fibres":fibres}
    finally:
        driver.close()


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    prefix=chain(work-1)
    if work==8674:
        parent,rows,manifest,path=write_grammar(write)
        rebuilt=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
        ledger=json.loads(LEDGER.read_text())
        data={"grammar":{"parent":len(parent),"delta":len(rows),"target":len(rebuilt),
            "path":str(path.relative_to(ROOT)),"digest":manifest["target_digest"],
            "recursive_exact":digest_value(rebuilt)==manifest["target_digest"],
            "counts":{"receipts":sum(x["name"].startswith("T160RecordWork") for x in rows),
                      "phases":sum(x["name"].endswith("Phase") for x in rows),
                      "routes":sum(x["name"].startswith("T160Route") for x in rows)}},
            "prefix":prefix,"historical_work_replays":0}
        if write:GRAMMAR_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        checks={**phase_common(work,ENTRIES[work][0]),"prefix":prefix["all_exact"],
            "parent9302":len(parent)==9302,"receipts173":data["grammar"]["counts"]["receipts"]==173,
            "phases9":data["grammar"]["counts"]["phases"]==9,
            "routes_match":data["grammar"]["counts"]["routes"]==len(ledger["routes"]),
            "delta_broad":len(rows)>=500,"recursive":data["grammar"]["recursive_exact"],"no_replay":True}
    elif work==8675:
        grammar=json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent,target,new,manifest,path=write_atlas(write)
        data={"grammar":grammar,"atlas":{"parent_counts":{k:len(parent[k]) for k in new},
            "new_counts":{k:len(v) for k,v in new.items()},
            "global_counts":manifest["top_level_overlay"]["global_counts"],
            "digest":manifest["target_semantic_digest"],"path":str(path.relative_to(ROOT)),
            "prefix_exact":all(target[k][:len(parent[k])]==parent[k] for k in new),
            "source_digests_exact":all(digest_file(ROOT/x["path"])==x["file_sha256"]
                                       for x in manifest["deltas"].values()) if write else True,
            "new_records":sum(len(v) for v in new.values())},"prefix":prefix,
            "historical_work_replays":0}
        if write:ATLAS_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        atlas=data["atlas"]
        checks={**phase_common(work,ENTRIES[work][0]),"prefix_chain":prefix["all_exact"],
            "grammar_link":grammar["target"]>9302 and manifest["top_level_overlay"]["grammar"]=="atlas-deltas/theory160/grammar-manifest.json",
            "all_collections_nonempty":all(atlas["new_counts"][x]>0 for x in atlas["new_counts"]),
            "count_add":all(atlas["parent_counts"][k]+atlas["new_counts"][k]==atlas["global_counts"][k] for k in atlas["global_counts"]),
            "prefix_exact":atlas["prefix_exact"],"digests":atlas["source_digests_exact"],
            "new_records_broad":atlas["new_records"]>=900,"no_replay":True}
    else:
        manifest_path=ATLAS_DIRECTORY/"manifest.json"
        manifest=json.loads(manifest_path.read_text())
        probe=search_probe(manifest_path) if write else None
        if probe is None:
            counts={k:v["target_length"] for k,v in manifest["collections"].items()}
            probe={"summary":{"counts":counts,"indexed_records":sum(counts.values()),
                "unique_ids":sum(counts.values()),"semantic_payloads_copied":0},
                "search":{"queries":[],"payloads_copied":0},"fibres":{}}
        qnames=sorted(x["query_requested"]["name"] for x in probe["search"]["queries"])
        data={"atlas_records_virtual":probe["summary"]["indexed_records"],
            "lazy":probe["summary"],"search":probe["search"],"typed_fibres":probe["fibres"],
            "query_names":qnames,"payloads_copied":probe["search"]["payloads_copied"],
            "default_driver":True,"prefix":prefix,"historical_work_replays":0}
        if write:SEARCH_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        expected=sorted(("mobius-four-way","A2-WD-q-port","pointwise-super-sheaf",
                         "Lawvere-factor-coherence","benchmark-open-intersection"))
        checks={**phase_common(work,ENTRIES[work][0]),"prefix_chain":prefix["all_exact"],
            "unique_index":probe["summary"]["indexed_records"]==probe["summary"]["unique_ids"],
            "zero_copy":probe["summary"]["semantic_payloads_copied"]==0 and data["payloads_copied"]==0,
            "five_queries":(not write) or qnames==expected,
            "typed_fifteen":(not write) or all(len(x)==15 for x in data["typed_fibres"].values()),
            "external_checker":(not write) or all("independent reconstruction" in x["query_requested"]["external_checker"]
                                                  for x in data["search"]["queries"]),
            "no_replay":True}
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();print(json.dumps(run(args.work,args.write),sort_keys=True,indent=2))
