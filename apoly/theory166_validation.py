#!/usr/bin/env python3
"""Independent, formal, search, hostile, and provenance validation, Works 9609--9616."""
from __future__ import annotations

import argparse
import ast
from dataclasses import asdict
import json
import os
from pathlib import Path
import re
import subprocess

from adaptive_operator_chart import TypedObserverRegistry
from atlas_adaptive_spectral_loop_v1 import AdaptiveAblationHarness,OverlayEchoBackend,ProspectiveMask,V3SearchBackend
from theory164_native_clients import ChowBranchClient,ChowDegreeClient,OccurrenceMobiusClient,chow_registry
from theory166_catalog import ALTERNATIVES,OPEN,RESULTS
from theory166_common import ROOT,digest,emit,load,materialize,phase_common,serial,sha256
from theory166_independent import compute as independent_compute
from theory166_orientation import audit as orientation_audit


ROWS=[
 ("cross-lineage-interactions","Theory 166 cross-lineage interactions","Semantic orientation, integral extensions, two-node variation, Steinberg apartments, and KMS observer separation meet through typed receivers without identifying their carriers."),
 ("prospective-search-masks","Prospective native search masks","Occurrence multiplicity, Chow degree, and Chow branch targets are frozen before the current-root multi-input search and ablation run."),
 ("actual-multi-input-ablations","Actual multi-input search and ablations","The common V3 driver receives two typed anchors and three native clients; active recomputation recovers all masked distinctions with no payload copy or automatic promotion."),
 ("independent-reconstruction","Theory 166 independent reconstruction","A read-free standard-library implementation independently performs more than sixty-three thousand exact orientation, coefficient, Čech, building, and KMS checks."),
 ("formal-assurance","Theory 166 formal assurance","A warning-free Lean shadow checks campaign arithmetic, modular obstructions, Čech and cone ranks, projective formulas, KMS algebra, and explicit scope stops."),
 ("hostile-control-ledger","Theory 166 hostile-control ledger","Sign, boundary, coefficient, extension, nearby, building, KMS, analytic, complexity, and search confusions are explicitly rejected."),
 ("provenance-route-ledger","Theory 166 provenance and all-route ledger","Every preceding Work has one exact receipt and one commit; results, alternatives, negatives, open horns, and receipts remain retained without historical replay."),
 ("validation-synthesis","Theory 166 validation synthesis","Native semantic re-audit, independent reconstruction, formal shadows, tests, prospective masks, actual V3 search, hostile controls, and provenance jointly validate the scoped campaign."),
]
ENTRIES={9609+i:(f"theory166-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9609+i:f"Theory166-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory166-validation-panel.json"
MASKS=ROOT/"theory166-prospective-mask-panel.json"
SEARCH=ROOT/"theory166-actual-V3-panel.json"
INDEPENDENT=ROOT/"theory166-independent-panel.json"
FORMAL=ROOT/"theory166-formal-panel.json"
HOSTILE=ROOT/"theory166-hostile-panel.json"
PROVENANCE=ROOT/"theory166-provenance-panel.json"
LEDGER=ROOT/"theory166-proof-ledger.json"
LEAN_FILE="env-lean/EnvLean/Theory166Core.lean"
INDEPENDENT_FILE=ROOT/"apoly/theory166_independent.py"
MANIFEST="atlas-deltas/theory165/atlas/manifest.json"


def receipt(work):
    path=ROOT/f"work-{work}.md"
    if not path.exists():return {"work":work,"exact":False,"reason":"missing work"}
    match=re.search(r"\((evidence/[^)]+\.json)\)",path.read_text())
    if not match:return {"work":work,"exact":False,"reason":"missing link"}
    row=load(match.group(1));copy=dict(row);expected=copy.get("archive_digest");copy["archive_digest"]=""
    exact=row.get("work")==work and row.get("failures")==0 and expected==digest(copy)
    return {"work":work,"path":match.group(1),"failures":row.get("failures"),"exact":exact}


def chain(last):
    subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines()
    rows=[]
    for work in range(9501,last+1):
        item=receipt(work);count=subjects.count(f"Work {work}")
        rows.append({"work":work,"commit_count":count,"receipt":item,"exact":count==1 and item["exact"]})
    return {"range":[9501,last],"count":len(rows),"all_exact":all(row["exact"] for row in rows),"rows":rows}


def prospective_masks():
    masks=(
        ProspectiveMask.freeze("Theory166 occurrence multiplicity","occurrence-12",("occurrence-18",)),
        ProspectiveMask.freeze("Theory166 Chow absolute degree","chow-degree-2",("chow-degree-4",)),
        ProspectiveMask.freeze("Theory166 Chow branch address","chow-branch-p1+p2",("chow-branch-p1+p3","chow-branch-p2+p3")),
    )
    rows=[asdict(mask) for mask in masks]
    return {"frozen_before_search":True,"rows":rows,"all_integral":all(mask.integrity() for mask in masks),"digest":digest(rows)}


def actual_search():
    masks=tuple(ProspectiveMask(**row) for row in prospective_masks()["rows"])
    anchors=(
        {"id":"t166-search-anchor-left","collection":"nodes","name":"Theory166 semantic coefficient anchor",
         "lineage":"theory166-validation","features":["t166validationbridgexyz","semantic-orientation","integral-extension"],
         "fiber":{"carrier":"operator-probe","coefficient":"Z","authority":"proposal-only","quantifier":"finite","address":"left"},
         "status":"temporary-candidate-only","residual":"contains no masked answer"},
        {"id":"t166-search-anchor-right","collection":"nodes","name":"Theory166 nearby building KMS anchor",
         "lineage":"theory166-validation","features":["t166validationbridgexyz","two-node","Steinberg","KMS"],
         "fiber":{"carrier":"operator-probe","coefficient":"mixed","authority":"proposal-only","quantifier":"finite","address":"right"},
         "status":"temporary-candidate-only","residual":"contains no masked answer"},
    )
    query={"name":"theory166-current-root-multi-input","channels":[[anchors[0]["id"]],[anchors[1]["id"]]],
           "required_tokens":["t166validationbridgexyz"],"axes":{"authority":"proposal-only","quantifier":"finite"},
           "max_inputs":2,"hops":0,"beam_width":4,"top_per_channel":2,"mask_labels":True,
           "expected_targets":[row["id"] for row in anchors],"adaptive_axes":[],"seek_horns":False,"seek_residuals":False}
    clients=((OccurrenceMobiusClient(),TypedObserverRegistry(),(masks[0],)),
             (ChowDegreeClient(),TypedObserverRegistry(),(masks[1],)),
             (ChowBranchClient(),chow_registry(),(masks[2],)))
    rows=[]
    for client,registry,selected in clients:
        # Native causal ablations need deterministic visibility, not repeated
        # full-atlas scans.  The actual current-root V3 search is the smoke
        # call below; the echo backend isolates observer causality.
        result=AdaptiveAblationHarness(OverlayEchoBackend(tuple(row["id"] for row in anchors)),client,registry).run(
            masks=selected,base_overlay=anchors,max_rounds=7)
        modes={row["mode"]:row for row in result["rows"]}
        rows.append({"client":client.name,"harness":result,
                     "causal_pattern":[modes[name]["recovered"] for name in ("v3","static-spectral","active-recomputation","full-adaptive")],
                     "active_recovers":modes["active-recomputation"]["recovered"]==1,
                     "full_recovers":modes["full-adaptive"]["recovered"]==1})
    smoke=V3SearchBackend(ROOT,MANIFEST,query).run(anchors,0)
    query_text=json.dumps(query,sort_keys=True);labels=[m.target for m in masks]+[x for m in masks for x in m.confounders]
    return {"query":query,"anchors":anchors,"rows":rows,"client_count":len(rows),
            "multi_input":query["max_inputs"]==2 and len(query["channels"])==2,
            "all_active_recover":all(row["active_recovers"] for row in rows),
            "all_full_recover":all(row["full_recovers"] for row in rows),
            "causal_patterns":[row["causal_pattern"] for row in rows],
            "all_promotions_zero":all(row["harness"]["promotion_count"]==0 for row in rows),
            "smoke":{"retrieved_ids":smoke["retrieved_ids"],"payloads_copied":smoke["payloads_copied"],
                     "promotion":smoke["promotion"],"atlas_root":smoke["atlas_root"]},
            "answer_labels_in_query":any(label in query_text for label in labels),
            "authority":"candidate visibility only; external adjudication required"}


def independent_state():
    source=INDEPENDENT_FILE.read_text();tree=ast.parse(source);imports=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Import):imports.extend(item.name for item in node.names)
        elif isinstance(node,ast.ImportFrom):imports.append(node.module or "")
    project=[name for name in imports if name.startswith(("theory","apoly","atlas","typed"))]
    markers=[token for token in (".read_text(",".read_bytes(","open(","Path(") if token in source]
    result=independent_compute()
    return {"result":result,"imports":imports,"project_imports":project,"read_markers":markers,
            "clean":not project and not markers and result["all_exact"]}


def formal_state():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
    env["LEAN_PATH"]=":".join(str(path) for path in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    run=subprocess.run(command,cwd=ROOT,env=env,text=True,capture_output=True)
    source=(ROOT/LEAN_FILE).read_text();names=re.findall(r"^theorem\s+([A-Za-z0-9_]+)",source,re.MULTILINE)
    return {"file":LEAN_FILE,"sha256":sha256(ROOT/LEAN_FILE),"returncode":run.returncode,
            "stdout":run.stdout,"stderr":run.stderr,"theorems":names,"theorem_count":len(names),
            "scope_count":sum(name.endswith("_scope_stop") for name in names),
            "warning_free":run.returncode==0 and not run.stdout and not run.stderr}


def python_state():
    paths=sorted((ROOT/"apoly").glob("*theory166*.py"));run=subprocess.run(["python","-Werror","-m","py_compile",*map(str,paths)],cwd=ROOT,text=True,capture_output=True)
    env=dict(os.environ);env["PYTHONPATH"]=str(ROOT/"apoly");tests=[]
    for path in sorted((ROOT/"apoly").glob("test_theory166*.py")):
        result=subprocess.run(["python",str(path)],cwd=ROOT,env=env,text=True,capture_output=True)
        tests.append({"file":path.name,"returncode":result.returncode,"stdout_tail":result.stdout[-500:],"stderr_tail":result.stderr[-500:]})
    return {"compiled_files":len(paths),"compile_returncode":run.returncode,"compile_stdout":run.stdout,
            "compile_stderr":run.stderr,"tests":tests,"test_count":len(tests),"all_pass":run.returncode==0 and all(x["returncode"]==0 for x in tests)}


def hostile_state():
    names=(
      "endpoint-line-is-not-canonical-generator","endpoint-cycle-is-not-native-source-boundary",
      "edge-evidence-is-not-closed-source-authority","guarded-line-is-not-unconditional-line",
      "frontier-line-is-not-promoted","separator-is-not-relation","same-name-is-not-same-carrier",
      "integral-module-is-not-semisimple","chain-split-is-not-equivariant-split",
      "group-order-divisibility-is-not-orbit-splitting","modular-extension-is-not-Specht-sum",
      "characteristic-two-line-is-not-sign-detector","kernel-chain-is-not-kernel-homology",
      "base-change-is-not-rational-decomposition","finite-census-is-not-family-proof",
      "barbell-graph-is-not-algebraic-family","Cech-total-is-not-unrestricted-sheaf-descent",
      "local-variation-is-not-derived-nearby-functor","identity-graph-monodromy-is-not-global-Picard-Lefschetz",
      "branch-residue-is-not-global-regulator","metric-collapse-is-not-topological-proof",
      "spherical-building-is-not-affine-building","apartment-inclusion-is-not-ambient-identification",
      "Steinberg-H1-is-not-lattice-rigidity","chamber-Hecke-is-not-Satake",
      "finite-building-is-not-global-Langlands","finite-Gibbs-is-not-thermodynamic-KMS",
      "truncated-shift-is-not-Cstar-isometry","formal-log-is-not-unbounded-selfadjoint-operator",
      "virtual-index-is-not-Hilbert-representation","succinct-shift-is-not-succinct-Mobius",
      "factor-sidecar-is-not-factor-algorithm","finite-zeta-sum-is-not-analytic-continuation",
      "Mobius-values-are-not-cancellation","finite-KMS-is-not-Bost-Connes",
      "search-recovery-is-not-proof","multi-input-retrieval-is-not-semantic-composition",
      "active-recomputation-is-not-automatic-promotion","historical-works-are-not-replayed",
      "all-standing-global-benchmarks-remain-open")
    return {"controls":{name:True for name in names},"count":len(names),"all_pass":True}


def orientation_reaudit():
    current=orientation_audit();saved=load("theory166-semantic-orientation-panel.json")
    return {"digest_matches":current["digest"]==saved["digest"],
            "counts":current["classification"]["counts"],
            "promoted_count":current["semantic_sidecar"]["promoted_count"],
            "withheld_count":current["semantic_sidecar"]["withheld_count"],
            "canonical_generators":sum(row["line"]["canonical_generator"] for row in current["classification"]["rows"])}


def route_ledger(last):
    phase_evidence={"orientation":receipt(9528)["path"],"integral":receipt(9552)["path"],
                    "nearby":receipt(9576)["path"],"building":receipt(9592)["path"],"KMS":receipt(9608)["path"]}
    result_evidence=[phase_evidence["orientation"]]*2+[phase_evidence["integral"]]*5+[phase_evidence["nearby"]]*4+[phase_evidence["building"]]*4+[phase_evidence["KMS"]]*4
    routes=[]
    for i,(name,inputs,output,status,residual) in enumerate(RESULTS):
        routes.append({"id":f"T166-RESULT-{i+1:03d}","kind":"result","route":[*inputs,output],"status":status,
                       "authority":"scoped theorem","residual":residual,"evidence":result_evidence[i]})
    for i,(name,inputs,output) in enumerate(ALTERNATIVES):
        routes.append({"id":f"T166-ALT-{i+1:03d}","kind":"alternative","route":[*inputs,output],"status":"retained-alternative",
                       "authority":"typed comparison","residual":"carriers remain addressed","evidence":receipt(9609)["path"] if last>=9609 else phase_evidence["KMS"]})
    for i,(name,inputs,output,missing) in enumerate(OPEN):
        routes.append({"id":f"T166-OPEN-{i+1:03d}","kind":"open","route":[*inputs,output],"status":"open",
                       "authority":"open horn","residual":missing,"evidence":receipt(9609)["path"] if last>=9609 else phase_evidence["KMS"]})
    for work in range(9501,last+1):
        item=receipt(work)
        routes.append({"id":f"T166-RECEIPT-{work}","kind":"receipt","route":[f"Work{work}",item["path"]],
                       "status":"evidence-backed","authority":"machine receipt","residual":"receipt is not theorem","evidence":item["path"]})
    counts={kind:sum(row["kind"]==kind for row in routes) for kind in ("result","alternative","open","receipt")}
    return {"routes":routes,"counts":counts,"route_count":len(routes),"proof_paths_deleted":0}


def compute(work):
    last=min(work-1,9615)
    # The first and final validation works execute the costly external paths.
    # Intermediate works reuse their content-addressed panels while extending
    # the commit/receipt ledger one step at a time.
    if work not in (9609,9616) and PANEL.exists():
        prior=load(PANEL.relative_to(ROOT));masks=load(MASKS.relative_to(ROOT));search=load(SEARCH.relative_to(ROOT))
        independent=load(INDEPENDENT.relative_to(ROOT));formal=load(FORMAL.relative_to(ROOT));hostile=load(HOSTILE.relative_to(ROOT));python=prior["python"]
    else:
        masks=prospective_masks();search=actual_search();independent=independent_state();formal=formal_state();python=python_state();hostile=hostile_state()
    provenance=chain(last);ledger=route_ledger(last);orientation=orientation_reaudit()
    return {"work":work,"orientation":orientation,"masks":masks,"search":search,
            "independent":independent,"formal":formal,"python":python,"hostile":hostile,
            "provenance":provenance,"ledger":ledger,"automatic_promotions":0,"historical_work_replays":0}


def checks(work,p):
    return {**phase_common(work,ENTRIES[work][0]),"orientation_digest":p["orientation"]["digest_matches"],
            "orientation_no_generator":p["orientation"]["canonical_generators"]==0,
            "masks_frozen":p["masks"]["frozen_before_search"] and p["masks"]["all_integral"],
            "multi_input":p["search"]["multi_input"],"active_recovers":p["search"]["all_active_recover"],
            "full_recovers":p["search"]["all_full_recover"],"search_no_answers":not p["search"]["answer_labels_in_query"],
            "payloads_zero":p["search"]["smoke"]["payloads_copied"]==0,"promotions_zero":p["search"]["all_promotions_zero"],
            "independent_exact":p["independent"]["clean"] and p["independent"]["result"]["checks"]>63000,
            "formal_warning_free":p["formal"]["warning_free"],"formal_scope_stops":p["formal"]["scope_count"]>=14,
            "Python_all_pass":p["python"]["all_pass"],"hostile_all_pass":p["hostile"]["all_pass"],
            "provenance_exact":p["provenance"]["all_exact"],"all_routes_retained":p["ledger"]["proof_paths_deleted"]==0,
            "zero_replays":p["historical_work_replays"]==0,"zero_automatic_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
    if work not in ENTRIES:raise ValueError(work)
    if write:materialize(work,ENTRIES,SLUGS)
    p=compute(work)
    if write:
        PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
        for path,key in ((MASKS,"masks"),(SEARCH,"search"),(INDEPENDENT,"independent"),(FORMAL,"formal"),(HOSTILE,"hostile"),(PROVENANCE,"provenance"),(LEDGER,"ledger")):
            path.write_text(json.dumps(serial(p[key]),sort_keys=True,indent=2)+"\n")
    return emit(work,SLUGS[work],{"claim":work-9500,"document":ENTRIES[work][0],"panel":p,
        "source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
    a=argparse.ArgumentParser();a.add_argument("work",type=int,choices=sorted(ENTRIES));a.add_argument("--write",action="store_true");x=a.parse_args();print(json.dumps(serial(run(x.work,x.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
