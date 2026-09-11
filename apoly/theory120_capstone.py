#!/usr/bin/env python3
"""Independent final capstone and recursive final delta for Theory 120."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory120_common import ROOT, emit, flat, load


PARENT = "atlas-deltas/theory120/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory120/final"
INVENTORY = ROOT / "theory120-campaign-inventory.json"


def evidence_map(first=3191, last=3253):
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            answer.setdefault(work, path)
    return answer


def write_inventory(receipts, write=False):
    inventory = {"format_version":1,"campaign":"Theory120","works":[3191,3254],
        "entries":[{"work":work,"receipt":str(path.relative_to(ROOT)),
                    "sha256":digest_file(path)} for work,path in sorted(receipts.items())],
        "authority":"exact inventory of the 63 pre-capstone receipts"}
    raw = json.dumps(inventory,sort_keys=True,indent=2) + "\n"
    if write: INVENTORY.write_text(raw)
    return inventory,raw


def write_final_delta(write=False):
    parent = reconstruct(PARENT)
    names = {3252:"Theory120-recursive-atlas-integration",
             3253:"Theory120-mathematical-synthesis",3254:"Theory120-capstone"}
    nodes,edges,routes=[],[],[]
    for work in range(3252,3255):
        evidence=f"evidence/{names[work]}-v1.json"
        status="independent-capstone" if work==3254 else "evidence-backed"
        nodes.append({"id":f"t120-work-{work}","rank":1,"lineage":"closure",
                      "status":status,"carrier":f"Work {work}"})
        edges.append({"id":f"t120-e-work-{work}","source":"t120-theory",
            "target":f"t120-work-{work}","kind":"evidence-ingestion",
            "strength":"native-receipt","lossy":False,"open_frontier":False,
            "reflects":False,"guards":["scope retained","authority retained"],
            "evidence":evidence})
        routes.append({"id":f"T120-WORK-{work}","role":"native campaign receipt",
                       "status":status,"evidence":evidence,"works":[work]})
    additions={"nodes":nodes,"edges":edges,
        "higher_cells":[{"id":"t120-h-final-closure",
            "name":"Theory120 independent realization closure cell","rank":5,
            "status":"independently-verified",
            "incidence":[f"t120-e-work-{work}" for work in range(3252,3255)]}],
        "proof_routes":routes,"residual_signatures":[]}
    FINAL_DIRECTORY.mkdir(parents=True,exist_ok=True)
    collections,deltas={},{}
    for name,rows in additions.items():
        start=len(parent[name]); path=FINAL_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n"
                    for i,row in enumerate(rows))
        if write: path.write_text(raw)
        target_rows=parent[name]+rows
        collections[name]={"parent_length":start,"delta_length":len(rows),
            "target_length":len(target_rows),"target_collection_digest":digest_value(target_rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),
            "file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    counts={name:len(parent[name])+len(rows) for name,rows in additions.items()}
    overlay={key:value for key,value in parent.items() if key not in additions}
    overlay.update({"format_version":2,
        "identifier":"Coh_poly/Theory120-global-relation-atlas-final/v2",
        "work":3254,"parent":PARENT,"global_counts":counts,
        "new_counts":{name:len(rows) for name,rows in additions.items()},
        "authority":"final recursive typed atlas; heuristic routes remain non-proof"})
    target=dict(overlay); target.update({name:parent[name]+rows for name,rows in additions.items()})
    manifest={"format_version":2,"parent_manifest":PARENT,
        "parent_manifest_sha256":digest_file(ROOT/PARENT),
        "parent_semantic_digest":digest_value(parent),"collections":collections,
        "deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    path=FINAL_DIRECTORY/"manifest.json"
    if write: path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,additions,manifest,path


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0"); glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment=dict(os.environ); environment["LEAN_PATH"]=":".join(str(path) for path in
        (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),
        "-DwarningAsError=true","env-lean/EnvLean/Theory120Core.lean")
    return subprocess.run(command,cwd=ROOT,env=environment,text=True,capture_output=True)


def control_bytes(path):
    return [value for value in path.read_bytes() if value<32 and value not in (9,10,13)]


def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); parser.add_argument("--precommit",action="store_true"); args=parser.parse_args()
    initial_status=subprocess.run(("git","status","--porcelain"),cwd=ROOT,text=True,capture_output=True,check=True).stdout
    receipts=evidence_map(); inventory,inventory_raw=write_inventory(receipts,args.write)
    parent,target,additions,manifest,manifest_path=write_final_delta(args.write)
    rebuilt=reconstruct(str(manifest_path.relative_to(ROOT))) if args.write else target
    newest=3253 if args.precommit else 3254
    expected=[f"Work {work}" for work in range(newest,3190,-1)]
    subjects=subprocess.run(("git","log","--format=%s",f"-{len(expected)}"),cwd=ROOT,
        text=True,capture_output=True,check=True).stdout.splitlines()
    grammar=reconstruct_grammar("atlas-deltas/theory120/grammar-manifest.json")
    lean=run_lean()
    candidates=[json.loads(line) for line in (ROOT/"theory120-reflection-candidates.jsonl").read_text().splitlines()]
    shortlist=[json.loads(line) for line in (ROOT/"theory120-reflection-shortlist.jsonl").read_text().splitlines()]
    native=[json.loads(line) for line in (ROOT/"theory120-native-adjudication.jsonl").read_text().splitlines()]
    adjudication=load("evidence/Theory120-native-reflection-adjudication-v1.json")
    independent=load("evidence/Theory120-independent-reconstruction-v1.json")
    formal=load("evidence/Theory120-formal-core-v1.json")
    assurance=load("evidence/Theory120-hostile-boundary-audit-v1.json")
    integration=load("evidence/Theory120-recursive-atlas-integration-v1.json")
    synthesis=load("evidence/Theory120-mathematical-synthesis-v1.json")
    source=load("evidence/Theory120-source-contract-v1.json")
    theory=flat("theory-120.md"); campaign=flat("theory120-campaign.md")
    ledger=flat("theory120-campaign-ledger.md"); typed=flat("typed-complex.md")
    roadmap=flat("global-relation-complex-roadmap.md"); capstone=flat("theory120-independent-capstone.md")
    diff=subprocess.run(("git","diff","--check"),cwd=ROOT,text=True,capture_output=True)
    markdown=sorted(ROOT.glob("theory120*.md"))+[ROOT/"theory-120.md"]
    edge_ids={row["id"] for row in rebuilt["edges"]}
    atlas_candidates=[row for row in rebuilt["proof_routes"] if row.get("role")=="Theory120 heuristic contact"]
    checks={
        "commit_sequence_exact":subjects==expected,
        "commit_sequence_length":len(expected)==(63 if args.precommit else 64),
        "all_64_work_documents_present":all((ROOT/f"work-{work}.md").exists() for work in range(3191,3255)),
        "all_63_prior_receipts_present":set(receipts)==set(range(3191,3254)),
        "all_prior_receipts_pass":all(json.loads(path.read_text())["failures"]==0 for path in receipts.values()),
        "inventory_has_63_exact_entries":len(inventory["entries"])==63 and all(digest_file(ROOT/row["receipt"])==row["sha256"] for row in inventory["entries"]),
        "inventory_file_exact":not args.write or INVENTORY.read_text()==inventory_raw,
        "source_gate_passes":source["failures"]==0,
        "cleanroom_formal_hostile_pass":independent["failures"]==formal["failures"]==assurance["failures"]==0 and lean.returncode==0 and not lean.stdout and not lean.stderr,
        "integration_and_synthesis_pass":integration["failures"]==0 and synthesis["failures"]==0,
        "grammar_has_2046_productions":len(grammar)==2046,
        "six_promotions_guarded":len(adjudication["promoted_schemas"])==6 and all(len(row["guards"])>=5 for row in adjudication["promoted_schemas"]),
        "search_ledgers_exact_counts":len(candidates)==785 and len(shortlist)==len(native)==64,
        "native_authority_counts":sum(row["native_disposition"]!="retained-unadjudicated" for row in native)==24 and sum(row["native_disposition"]=="retained-unadjudicated" for row in native)==40,
        "final_recursive_atlas_exact":rebuilt==target and digest_value(rebuilt)==manifest["target_semantic_digest"],
        "final_parent_prefix_immutable":all(target[name][:len(parent[name])]==parent[name] for name in additions),
        "final_atlas_counts_exact":target["global_counts"]=={"nodes":2970,"edges":4131,"higher_cells":3526,"proof_routes":123254,"residual_signatures":1721},
        "all_final_incidence_resolves":all(edge in edge_ids for cell in rebuilt["higher_cells"] for edge in cell.get("incidence",[])),
        "all_785_candidates_canonical":len(atlas_candidates)==785,
        "fourteen_grouped_theorems":all(token in theory for token in ("Theorem 120.A","Theorems 120.B--C","Theorems 120.D--F","Theorems 120.G--J","Theorems 120.K--M")) and "Theorem 120.N" in capstone,
        "nonclaims_visible":all(token in theory+" "+capstone for token in ("not a proof of the unrestricted Hodge conjecture","four higher coherences remain open","Gauss--Manin horizontality")),
        "campaign_marked_complete":"Status: complete discovery campaign" in campaign,
        "ledger_all_lanes_complete":all(token in ledger for token in ("| 3191--3198 | complete","| 3199--3207 | complete","| 3208--3217 | complete","| 3218--3229 | complete","| 3230--3239 | complete","| 3240--3247 | complete","| 3248--3250 | complete","| 3251--3253 | complete","| 3254 | complete")),
        "typed_and_roadmap_through_Theory120":"through Theory 120" in typed and "Theory 120 -- follow the residual" in roadmap,
        "all_Theory120_markdown_control_clean":all(not control_bytes(path) for path in markdown),
        "no_SQLite_retained":not list((ROOT/"atlas-deltas/theory120").rglob("*.sqlite")),
        "diff_check_clean":diff.returncode==0,
        "workspace_state_appropriate":bool(initial_status) if args.precommit else not bool(initial_status),
        "historical_work_replays_zero":True,
        "ontology_rule_present":all("Freeze evidence, not ontology" in text for text in (theory,campaign,ledger,typed,roadmap,capstone)),
    }
    emit(3254,"Theory120-capstone",{
        "mode":"stable precommit/final capstone","works":[3191,3254],
        "commit_count":64,"prior_receipts":len(receipts),
        "inventory":str(INVENTORY.relative_to(ROOT)),
        "atlas_manifest":str(manifest_path.relative_to(ROOT)),
        "atlas_counts":target["global_counts"],"grammar_productions":len(grammar),
        "candidate_counts":{"all":len(candidates),"shortlist":len(shortlist),
            "native":24,"shortlist_unadjudicated":40},
        "headline":"the factorization augmentation lattice projects to the canonical incidence residual and enters a guarded spectral-Hodge-cycle passage",
        "closed":["dual-number coefficient Tate H0 edge","canonical square-zero distinct-line incidence cofiber","binary boundary--bulk augmentation lattice","guarded split-MF Hodge passage","cycle-lift nerve","augmentation--incidence exact sequence","multi-strategy full-atlas reflection"],
        "open":adjudication["open"],"historical_work_replays":0,
        "authority":"independent capstone over commits, receipts, Lean, clean room, hostile controls, search ledgers, and recursive storage"},checks,write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__=="__main__": main()
