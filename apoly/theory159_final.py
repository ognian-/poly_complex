#!/usr/bin/env python3
"""Benchmark ledger, campaign assurance, publication, and closure, Works 8496--8500."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory159_assurance import chain, formal, independent_audit, python_compile, source_audit
from theory159_common import ROOT, emit, flat, materialize, phase_common, sha256
from theory159_documents import roadmap_state, typed_state
from theory159_independent import compute as independent_compute
from theory159_multiscale import compute as multiscale_compute


ENTRIES = {
    8496:("theory159-benchmark-status.md","Theory 159 benchmark status",
          "Five ongoing benchmarks receive exact advances and sharper missing-map specifications, but classic Hodge, categorical Kähler Conjecture 5.8, higher-rank discrete-Lie rigidity, global Langlands/Fargues--Scholze, and prime asymptotics all remain open."),
    8497:("theory159-campaign-assurance.md","Theory 159 campaign assurance",
          "All finite clients, independent and formal reconstructions, hostile controls, sources, sequential receipts, append-only publications, current-root queries, cumulative documents, and explicit global gaps agree before synthesis."),
    8498:("theory159-completion-synthesis.md","Theory 159 completion synthesis",""),
    8499:("theory-159.md","Theory 159 publication",""),
    8500:("theory159-actual-closure.md","Theory 159 actual closure",""),
}
SLUGS = {8496:"Theory159-benchmark-status",8497:"Theory159-campaign-assurance",
         8498:"Theory159-completion-synthesis",8499:"Theory159-publication",
         8500:"Theory159-actual-closure"}
PANELS = {work:ROOT/name for work,name in (
    (8496,"theory159-benchmark-status-panel.json"),(8497,"theory159-campaign-assurance-panel.json"),
    (8498,"theory159-completion-synthesis-panel.json"),(8499,"theory159-publication-panel.json"),
    (8500,"theory159-actual-closure-panel.json"))}
GRAMMAR = "atlas-deltas/theory159/grammar-manifest.json"
ATLAS = "atlas-deltas/theory159/atlas/manifest.json"
EXPECTED_COUNTS = {"nodes":9103,"edges":10465,"higher_cells":4695,
                   "proof_routes":153641,"residual_signatures":2527}


def load(path):return json.loads((ROOT/path).read_text())


def has(path,markers):
    text=" ".join(flat(path).split());return all(x in text for x in markers)


def write_work_stub(work):
    document,title,_body=ENTRIES[work]
    (ROOT/f"work-{work}.md").write_text(
        f"# Work {work} -- {title}\n\nClaim 159.{work-8360} is established in [{document}]({document}). "
        f"Machine-checkable scoped evidence: [{SLUGS[work]}-v1.json](evidence/{SLUGS[work]}-v1.json).\n\n"
        "> **Freeze evidence, not ontology.**\n")


def benchmark_gaps():
    return {
        "classic_Hodge":{"status":"open","advance":"integral Gr(2,5), Work2 obstruction, Z/5 residue",
            "missing":"arbitrary rational Hodge class to algebraic higher-Chow cycle and regulator"},
        "categorical_Kahler_5_8":{"status":"open","advance":"second-jet no-go and fifth-order derived receiver threshold",
            "missing":"all-Hilbert dagger-compatible comparison"},
        "higher_rank_discrete_Lie":{"status":"open","advance":"response-complete rank-one radial/building contract",
            "missing":"higher-rank apartments, lattice invariant, and rigidity transfer"},
        "global_Langlands_FS":{"status":"open","advance":"weighted rank-two WD pair, N=0 face, natural cone, building response",
            "missing":"parameter category, automorphic category, and reciprocity"},
        "prime_asymptotics":{"status":"open","advance":"Mobius Euler, cross-n prism, weighted Dirichlet fold",
            "missing":"analytic continuation, cancellation or spectral gap, and prime distribution"},
    }


def grammar_state():
    manifest=load(GRAMMAR);rows=reconstruct_grammar(GRAMMAR)
    return {"parent":manifest["parent_length"],"delta":manifest["delta_length"],"target":manifest["target_length"],
        "parent_exact":digest_file(ROOT/manifest["parent_manifest"])==manifest["parent_manifest_sha256"],
        "delta_exact":digest_file(ROOT/manifest["delta_path"])==manifest["delta_sha256"],
        "recursive_exact":len(rows)==manifest["target_length"] and digest_value(rows)==manifest["target_digest"],
        "digest":manifest["target_digest"]}


def atlas_state():
    manifest=load(ATLAS);panel=load("theory159-atlas-integration-panel.json")["atlas"]
    counts={k:v["target_length"] for k,v in manifest["collections"].items()}
    new={k:v["delta_length"] for k,v in manifest["collections"].items()}
    return {"counts":counts,"records":sum(counts.values()),"new_counts":new,"new_records":sum(new.values()),
        "parent_exact":digest_file(ROOT/manifest["parent_manifest"])==manifest["parent_manifest_sha256"],
        "deltas_exact":all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values()),
        "panel_exact":panel["global_counts"]==counts and panel["digest"]==manifest["target_semantic_digest"],
        "semantic_digest":manifest["target_semantic_digest"]}


def document_state(last):
    state={"typed":typed_state(),"roadmap":roadmap_state(),
        "benchmark":has("theory159-benchmark-status.md",(
            "Claim 159.136","Classic Hodge conjecture","Categorical Kähler Conjecture 5.8",
            "Higher-rank discrete-Lie rigidity","Global Langlands and Fargues--Scholze",
            "Prime asymptotics","20 open horns","only new mathematics can fill them"))}
    if last>=8497:
        state["synthesis"]=has("theory159-completion-synthesis.md",(
            "Claim 159.138","canonical cyclic subgroup filtration","class one","derived conormal or fifth-order jet",
            "degree six by \\(3/2\\)","955 read-free","180,431 unique records","Classic Hodge still lacks"))
    if last>=8498:
        state["theory"]=has("theory-159.md",(
            "Claim 159.139","Factorization as a typed fibration","cyclic filtration--extension theorem",
            "Work2, Chow, and the missing receiver","Ramification and building response",
            "Signed reflection and publication","9,302 productions","180,431 unique records"))
    if last>=8499:
        state["closure"]=has("theory159-actual-closure.md",(
            "Claim 159.140","All 139 preceding Theory 159 receipts","955-check read-free",
            "109 warning-free Lean","9,302-production","180,431-record","No global benchmark is claimed"))
    return state


def compact_chain(last):
    c=chain(last);return {"range":c["range"],"count":c["count"],"all_exact":c["all_exact"],
                          "bad_works":[x["work"] for x in c["rows"] if not x["exact"]]}


def compute(last,*,fresh=False):
    independent=independent_compute() if fresh else load("theory159-independent-reconstruction.json")
    formal_state=formal() if fresh else load("theory159-formal-panel.json")
    assurance=load("theory159-assurance-panel.json")
    federation=multiscale_compute(write=False) if fresh else load("theory159-multiscale-panel.json")
    ledger=load("theory159-proof-route-ledger.json")
    return {"chain":compact_chain(last),"independent":independent,"independent_audit":independent_audit(),
        "formal":formal_state,"sources":source_audit(),"hostiles":{"count":assurance["hostile_count"],"all":assurance["all_hostile_pass"]},
        "grammar":grammar_state(),"atlas":atlas_state(),"federation":federation,
        "ledger":{"routes":len(ledger["routes"]),"counts":ledger["counts"],"unique":ledger["all_ids_unique"]},
        "documents":document_state(last),"benchmark_gaps":benchmark_gaps(),"python":python_compile(),
        "historical_work_replays":0}


def component_checks(data):
    docs=data["documents"];fed=data["federation"];atlas=data["atlas"]
    return {"independent955":data["independent"]["check_count"]==955 and not data["independent"]["failures"] and data["independent_audit"]["clean"],
        "formal109_23":data["formal"]["warning_free"] and data["formal"]["theorem_count"]==109 and data["formal"]["scope_count"]==23,
        "sources_exact":data["sources"]["source_count"]==10 and data["sources"]["unique_archives"]==8 and data["sources"]["all_sources_exact"] and data["sources"]["authority_separated"],
        "hostiles89":data["hostiles"]=={"count":89,"all":True},
        "grammar9302":data["grammar"]["parent"]==8880 and data["grammar"]["delta"]==422 and data["grammar"]["target"]==9302 and data["grammar"]["parent_exact"] and data["grammar"]["delta_exact"] and data["grammar"]["recursive_exact"],
        "atlas180431":atlas["counts"]==EXPECTED_COUNTS and atlas["records"]==180431 and atlas["new_records"]==826 and atlas["parent_exact"] and atlas["deltas_exact"] and atlas["panel_exact"],
        "federation826":fed["atlas_records_virtual"]==180431 and fed["lazy_handles"]==826 and fed["payloads_copied"]==0 and fed["recursive_exact"] and fed["SQLite_exact"] and fed["default_driver"],
        "ledger283":data["ledger"]["routes"]==283 and data["ledger"]["unique"] and data["ledger"]["counts"]["open-horn"]==20 and data["ledger"]["counts"]["negative-separator"]==89,
        "typed_roadmap":all(v for s in (docs["typed"],docs["roadmap"]) for k,v in s.items() if k not in ("digest","document","markers")) and all(docs["typed"]["markers"].values()) and all(docs["roadmap"]["markers"].values()),
        "benchmark_open":docs["benchmark"] and len(data["benchmark_gaps"])==5 and all(x["status"]=="open" for x in data["benchmark_gaps"].values()),
        "python_warning_free":data["python"]["clean"] and data["python"]["files"]>=16,
        "no_replay":data["historical_work_replays"]==0}


def checks(work,data):
    selected={"prefix_exact":data["chain"]["all_exact"] and data["chain"]["count"]==work-8361 and data["chain"]["range"]==[8361,work-1] and not data["chain"]["bad_works"]}
    if work==8496:
        selected.update({"five_open":len(data["benchmark_gaps"])==5 and all(x["status"]=="open" for x in data["benchmark_gaps"].values()),
                         "benchmark_document":data["documents"]["benchmark"]})
    else:
        selected.update(component_checks(data))
        selected["synthesis_document"]=work<8498 or data["documents"].get("synthesis",False)
        selected["theory_document"]=work<8499 or data["documents"].get("theory",False)
        selected["closure_document"]=work<8500 or data["documents"].get("closure",False)
    return {**phase_common(work,ENTRIES[work][0]),**selected}


def run(work,write=False):
    if write:
        if work==8497:materialize(work,ENTRIES,SLUGS)
        else:write_work_stub(work)
    data=compute(work-1,fresh=False)
    if write:PANELS[work].write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


def postcommit():
    data=compute(8500,fresh=True);atlas=fast_materialize(ATLAS)
    counts={k:len(atlas[k]) for k in EXPECTED_COUNTS};unique=all(len({x["id"] for x in atlas[k]})==len(atlas[k]) for k in EXPECTED_COUNTS)
    status=subprocess.check_output(["git","status","--short"],cwd=ROOT,text=True).strip()
    final={**component_checks(data),"all140_receipts":data["chain"]=={"range":[8361,8500],"count":140,"all_exact":True,"bad_works":[]},
        "fresh_atlas_counts":counts==EXPECTED_COUNTS,"fresh_atlas_unique":unique,
        "fresh_atlas_digest":digest_value(atlas)==data["atlas"]["semantic_digest"],
        "synthesis":data["documents"].get("synthesis",False),"theory":data["documents"].get("theory",False),
        "closure":data["documents"].get("closure",False),"worktree_clean":not status}
    failures=[k for k,v in final.items() if not v]
    return {"checks":final,"check_count":len(final),"failures":failures,"passed":len(final)-len(failures),
        "chain":data["chain"],"atlas_counts":counts,"fresh_independent":data["independent"]["check_count"],
        "fresh_formal":[data["formal"]["theorem_count"],data["formal"]["scope_count"]],"historical_work_replays":0}


if __name__=="__main__":
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument("--work",type=int,choices=tuple(ENTRIES));g.add_argument("--postcommit",action="store_true");p.add_argument("--write",action="store_true")
    a=p.parse_args();answer=postcommit() if a.postcommit else run(a.work,a.write);print(json.dumps(answer,sort_keys=True,indent=2));
    if a.postcommit and answer["failures"]:raise SystemExit(1)
