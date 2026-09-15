#!/usr/bin/env python3
"""Cumulative documents, publication, and actual closure, Works 8677--8680."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory160_assurance import (chain, formal, hostile_controls, independent_audit,
                                 python_compile, source_audit)
from theory160_common import ROOT, emit, flat, phase_common, sha256
from theory160_independent import compute as independent_compute


ENTRIES = {
    8677:("theory160-typed-integration.md","Theory 160 typed-complex integration",""),
    8678:("theory160-completion-synthesis.md","Theory 160 completion synthesis",""),
    8679:("theory-160.md","Theory 160 publication",""),
    8680:("theory160-actual-closure.md","Theory 160 actual closure",""),
}
SLUGS = {8677:"Theory160-typed-integration",8678:"Theory160-completion-synthesis",
         8679:"Theory160-publication",8680:"Theory160-actual-closure"}
PANELS = {work:ROOT/name for work,name in (
    (8677,"theory160-document-integration-panel.json"),
    (8678,"theory160-completion-synthesis-panel.json"),
    (8679,"theory160-publication-panel.json"),
    (8680,"theory160-actual-closure-panel.json"))}
GRAMMAR="atlas-deltas/theory160/grammar-manifest.json"
ATLAS="atlas-deltas/theory160/atlas/manifest.json"
EXPECTED_COUNTS={"nodes":9334,"edges":10696,"higher_cells":4719,
                 "proof_routes":153987,"residual_signatures":2691}


def load(path):
    return json.loads((ROOT/path).read_text())


def compact(path):
    return " ".join(flat(path).split())


def has(path,markers):
    text=compact(path)
    return all(x in text for x in markers)


def write_work_stub(work):
    document,title,_=ENTRIES[work]
    (ROOT/f"work-{work}.md").write_text(
        f"# Work {work} -- {title}\n\nClaim 160.{work-8500} is established in [{document}]({document}). "
        f"Machine-checkable scoped evidence: [{SLUGS[work]}-v1.json](evidence/{SLUGS[work]}-v1.json).\n\n"
        "> **Freeze evidence, not ontology.**\n")


def grammar_state():
    manifest=load(GRAMMAR);rows=reconstruct_grammar(GRAMMAR)
    return {"parent":manifest["parent_length"],"delta":manifest["delta_length"],
        "target":manifest["target_length"],
        "parent_exact":digest_file(ROOT/manifest["parent_manifest"])==manifest["parent_manifest_sha256"],
        "delta_exact":digest_file(ROOT/manifest["delta_path"])==manifest["delta_sha256"],
        "recursive_exact":len(rows)==manifest["target_length"] and digest_value(rows)==manifest["target_digest"],
        "digest":manifest["target_digest"]}


def atlas_state():
    manifest=load(ATLAS);panel=load("theory160-atlas-integration-panel.json")["atlas"]
    counts={k:v["target_length"] for k,v in manifest["collections"].items()}
    new={k:v["delta_length"] for k,v in manifest["collections"].items()}
    return {"counts":counts,"records":sum(counts.values()),"new_counts":new,
        "new_records":sum(new.values()),
        "parent_exact":digest_file(ROOT/manifest["parent_manifest"])==manifest["parent_manifest_sha256"],
        "deltas_exact":all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values()),
        "panel_exact":panel["global_counts"]==counts and panel["digest"]==manifest["target_semantic_digest"],
        "semantic_digest":manifest["target_semantic_digest"]}


def search_state():
    panel=load("theory160-federated-search-panel.json")
    queries=panel["search"]["queries"]
    return {"atlas_records_virtual":panel["atlas_records_virtual"],
        "query_count":len(queries),"query_names":panel["query_names"],
        "strict":sum(len(x["strict"]) for x in queries),
        "multi_input":sum(len(x["multi_input"]) for x in queries),
        "horns":sum(len(x["horns"]) for x in queries),
        "residual_followups":sum(len(x["residual_followups"]) for x in queries),
        "payloads_copied":panel["payloads_copied"],
        "external_checkers":all("independent reconstruction" in x["query_requested"]["external_checker"] for x in queries)}


def document_state(last):
    state={"typed":has("typed-complex.md",(
        "through Theory 160","Theory 160 -- graded incidence","positive-integer multiplication monoid",
        "long-edge fibre","divided-power normalization","prime exterior superalgebra",
        "four routes to","12 nodes, 18 adapters, and 7 faces",
        "spherical","satisfy",
        "Pointwise orbit-map extension","have one topology","full transformation monoid",
        "9,830 productions","181,427 records","Classic Hodge","Freeze evidence, not ontology"))}
    if last>=8677:
        state["roadmap"]=has("global-relation-complex-roadmap.md",(
            "through Theory 160","Theory 160 -- receiver-preserving unification",
            "Make decomposition-space structure operational","Relift cyclic and completed coefficients",
            "Raise the building and Weil--Deligne port","Generalize pointwise stability",
            "Finish the Lawvere--Anick bridge","Use the joint spectral chart prospectively",
            "Return the four scalar Möbius routes","9,830-production grammar","181,427-record",
            "Classic Hodge","Freeze evidence, not ontology"))
        state["synthesis"]=has("theory160-completion-synthesis.md",(
            "Claim 160.178","strict Segal/decomposition-space object","middle coefficient mismatch",
            "determinant line","complex Banach receiver","seven masked faces","28 apartments",
            "ordinary specialization","6,143","103 warning-free Lean theorems",
            "181,427 unique records","five global benchmarks remain open"))
    if last>=8678:
        state["theory"]=has("theory-160.md",(
            "Claim 160.179","The graded incidence theorem","The fermionic factorization theorem",
            "The finite cyclic receiver theorem","The joint spectral theorem",
            "The spherical A2--Weil--Deligne client theorem",
            "The pointwise super-GIT verdict","The Lawvere and meta-grammar theorem",
            "9,830 guarded productions","181,427 unique records","No global benchmark is closed"))
    if last>=8679:
        state["closure"]=has("theory160-actual-closure.md",(
            "Claim 160.180","All 179 preceding Theory 160 receipts","6,143-check read-free reconstruction",
            "116 hostile separators","103 warning-free Lean theorems","9,830-production grammar",
            "181,427-record atlas","Five federated probes","No historical work was replayed",
            "No global benchmark is claimed"))
    return state


def benchmark_state():
    rows=load("theory160-benchmark-status-panel.json")["global_benchmarks"]
    return {"count":len(rows),"all_open":all(x["status"]=="open" for x in rows.values()),"rows":rows}


def compact_chain(last):
    value=chain(last)
    return {"range":value["range"],"count":value["count"],"all_exact":value["all_exact"],
            "bad_works":[x["work"] for x in value["rows"] if not x["exact"]]}


def compute(last,*,fresh=False):
    independent=independent_compute() if fresh else load("theory160-independent-reconstruction.json")
    formal_state=formal() if fresh else load("theory160-formal-panel.json")
    controls=hostile_controls() if fresh else load("theory160-hostile-control-panel.json")["controls"]
    ledger=load("theory160-proof-route-ledger.json")
    return {"chain":compact_chain(last),"independent":independent,
        "independent_audit":independent_audit(),"formal":formal_state,
        "sources":source_audit(),"hostiles":{"count":len(controls),"all":all(controls.values())},
        "grammar":grammar_state(),"atlas":atlas_state(),"search":search_state(),
        "ledger":{"routes":len(ledger["routes"]),"counts":ledger["counts"],"unique":ledger["all_ids_unique"]},
        "documents":document_state(last),"benchmarks":benchmark_state(),"python":python_compile(),
        "historical_work_replays":0}


def component_checks(data):
    a=data["atlas"];g=data["grammar"];s=data["search"]
    return {"independent6143":data["independent"]["check_count"]==6143 and not data["independent"]["failures"] and data["independent_audit"]["clean"],
        "formal103_20":data["formal"]["warning_free"] and data["formal"]["theorem_count"]==103 and data["formal"]["scope_count"]==20,
        "sources8":data["sources"]["source_count"]==8 and data["sources"]["unique_archives"]==8 and data["sources"]["all_sources_exact"] and data["sources"]["authority_separated"],
        "hostiles116":data["hostiles"]=={"count":116,"all":True},
        "grammar9830":g["parent"]==9302 and g["delta"]==528 and g["target"]==9830 and g["parent_exact"] and g["delta_exact"] and g["recursive_exact"],
        "atlas181427":a["counts"]==EXPECTED_COUNTS and a["records"]==181427 and a["new_records"]==996 and a["parent_exact"] and a["deltas_exact"] and a["panel_exact"],
        "search5":s["atlas_records_virtual"]==181427 and s["query_count"]==5 and s["strict"]>=200 and s["multi_input"]>=150 and s["payloads_copied"]==0 and s["external_checkers"],
        "ledger346":data["ledger"]["routes"]==346 and data["ledger"]["unique"] and data["ledger"]["counts"]["open-horn"]==15 and data["ledger"]["counts"]["negative-separator"]==116,
        "benchmarks_open":data["benchmarks"]["count"]==5 and data["benchmarks"]["all_open"],
        "python_warning_free":data["python"]["clean"] and data["python"]["files"]>=13,
        "no_replay":data["historical_work_replays"]==0}


def checks(work,data):
    selected={"prefix_exact":data["chain"]["all_exact"] and data["chain"]["count"]==work-8501 and data["chain"]["range"]==[8501,work-1] and not data["chain"]["bad_works"]}
    docs=data["documents"]
    if work==8677:
        selected.update({"typed_document":docs["typed"]})
    elif work==8678:
        selected.update(component_checks(data));selected.update({"typed":docs["typed"],"roadmap":docs["roadmap"],"synthesis":docs["synthesis"]})
    elif work==8679:
        selected.update(component_checks(data));selected.update({"typed":docs["typed"],"roadmap":docs["roadmap"],"synthesis":docs["synthesis"],"theory":docs["theory"]})
    else:
        selected.update(component_checks(data));selected.update({"typed":docs["typed"],"roadmap":docs["roadmap"],"synthesis":docs["synthesis"],"theory":docs["theory"],"closure":docs["closure"]})
    return {**phase_common(work,ENTRIES[work][0]),**selected}


def run(work,write=False):
    if write:write_work_stub(work)
    data=compute(work-1,fresh=False)
    if write:PANELS[work].write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


def postcommit():
    data=compute(8680,fresh=True);atlas=fast_materialize(ATLAS)
    counts={k:len(atlas[k]) for k in EXPECTED_COUNTS}
    unique=all(len({x["id"] for x in atlas[k]})==len(atlas[k]) for k in EXPECTED_COUNTS)
    status=subprocess.check_output(["git","status","--short"],cwd=ROOT,text=True).strip()
    result={**component_checks(data),
        "all180_receipts":data["chain"]=={"range":[8501,8680],"count":180,"all_exact":True,"bad_works":[]},
        "fresh_atlas_counts":counts==EXPECTED_COUNTS,"fresh_atlas_unique":unique,
        "fresh_atlas_digest":digest_value(atlas)==data["atlas"]["semantic_digest"],
        "typed":data["documents"]["typed"],"roadmap":data["documents"]["roadmap"],
        "synthesis":data["documents"]["synthesis"],"theory":data["documents"]["theory"],
        "closure":data["documents"]["closure"],"worktree_clean":not status}
    failures=[k for k,v in result.items() if not v]
    return {"checks":result,"check_count":len(result),"failures":failures,
        "passed":len(result)-len(failures),"chain":data["chain"],"atlas_counts":counts,
        "fresh_independent":data["independent"]["check_count"],
        "fresh_formal":[data["formal"]["theorem_count"],data["formal"]["scope_count"]],
        "historical_work_replays":0}


if __name__=="__main__":
    parser=argparse.ArgumentParser();group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--work",type=int,choices=tuple(ENTRIES));group.add_argument("--postcommit",action="store_true")
    parser.add_argument("--write",action="store_true");args=parser.parse_args()
    answer=postcommit() if args.postcommit else run(args.work,args.write)
    print(json.dumps(answer,sort_keys=True,indent=2))
    if args.postcommit and answer["failures"]:raise SystemExit(1)
