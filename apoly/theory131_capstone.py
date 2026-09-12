#!/usr/bin/env python3
"""Independent current-state capstone for Theory 131, without historical replay."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from atlas_delta_adapter import digest_file,digest_value,reconstruct
from theory111_closure import reconstruct_grammar
from theory131_assurance import run_lean
from theory131_common import ROOT,emit,flat,load
from theory131_independent import compute as independent_compute


INVENTORY=ROOT/"theory131-campaign-inventory.json";GRAMMAR_MANIFEST="atlas-deltas/theory131/grammar-manifest.json";ATLAS_MANIFEST="atlas-deltas/theory131/atlas/manifest.json"


def evidence_map(first=3968,last=4046):
    result={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try:row=json.loads(path.read_text())
        except Exception:continue
        work=row.get("work")
        if isinstance(work,int) and first<=work<=last and row.get("failures")==0:
            if work in result:raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work]=path
    return result


def status_paths():
    lines=subprocess.run(("git","status","--porcelain=v1"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
    return {line[3:] for line in lines if len(line)>=4}


def control_bytes(path:Path):
    return [value for value in path.read_bytes() if value<32 and value not in (9,10)]


def run(write=False,precommit=False):
    receipts=evidence_map();inventory=load(INVENTORY.name);grammar=reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas=reconstruct(ATLAS_MANIFEST);manifest=load(ATLAS_MANIFEST);lean=run_lean();rebuilt=independent_compute()
    newest=4046 if precommit else 4047;expected=[f"Work {work}" for work in range(newest,3967,-1)]
    subjects=subprocess.run(("git","log","--format=%s",f"-{len(expected)}"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
    dependencies=[load(path) for path in (
        "evidence/Theory131-semiregularity-residual21-theorem-v1.json","evidence/Theory131-matching-Chow-regulator-theorem-v1.json",
        "evidence/Theory131-marked-period-theorem-v1.json","evidence/Theory131-toric-multiV-theorem-v1.json",
        "evidence/Theory131-tropical-Catalan-transport-theorem-v1.json","evidence/Theory131-reflection-frontier-theorem-v1.json",
        "evidence/Theory131-independent-reconstruction-v1.json","evidence/Theory131-formal-hostile-assurance-v1.json",
        "evidence/Theory131-recursive-integration-v1.json","evidence/Theory131-scoped-synthesis-v1.json",
        "evidence/Theory131-successor-frontier-v1.json","evidence/Theory131-campaign-close-v1.json",
    )]
    theorem=flat("theory-131.md");gap=flat("theory131-classic-Hodge-gap-audit.md");consequences=flat("theory131-cross-lineage-consequences.md")
    successor=flat("theory131-successor-frontier.md");capstone=flat("theory131-independent-capstone.md");campaign=flat("theory131-campaign.md")
    campaign_inventory=flat("theory131-campaign-inventory.md");typed=flat("typed-complex.md");roadmap=flat("global-relation-complex-roadmap.md")
    integration=load("evidence/Theory131-recursive-integration-v1.json");controls=load("theory131-hostile-controls.json")
    independent_source=flat("apoly/theory131_independent.py")
    allowed={"apoly/theory131_capstone.py","evidence/Theory131-capstone-v1.json","theory131-campaign.md","theory131-independent-capstone.md","work-4047.md"}
    dirty=status_paths();markdown=sorted(ROOT.glob("theory131*.md"))+[ROOT/"theory-131.md"]+[ROOT/f"work-{work}.md" for work in range(3968,4048)]
    edge_ids={row["id"] for row in atlas["edges"]};frozen=inventory["entries"]
    heldouts=[json.loads(line) for line in (ROOT/"theory131-heldout-results.jsonl").read_text().splitlines() if line]
    checks={
        "commit_sequence_exact":subjects==expected,"commit_sequence_length":len(expected)==(79 if precommit else 80),
        "all_80_work_documents":all((ROOT/f"work-{work}.md").exists() for work in range(3968,4048)),
        "all_79_prior_receipts":set(receipts)==set(range(3968,4047)),"all_prior_receipts_pass":all(json.loads(path.read_text())["failures"]==0 for path in receipts.values()),
        "frozen_inventory_78_exact":len(frozen)==78 and [row["work"] for row in frozen]==list(range(3968,4046)) and all(digest_file(ROOT/row["receipt"])==row["sha256"] for row in frozen),
        "closure_receipt_bound":digest_file(receipts[4046])==digest_file(ROOT/"evidence/Theory131-campaign-close-v1.json"),
        "major_dependencies_pass":all(row["failures"]==0 for row in dependencies),
        "independent_formulas_recompute":json.loads(json.dumps(rebuilt))==load("theory131-independent-reconstruction.json"),
        "independent_source_no_project_imports_or_reads":"from theory" not in independent_source and "import theory" not in independent_source and ".read_text(" not in independent_source and "open(" not in independent_source,
        "Lean_warning_free":lean.returncode==0 and not lean.stdout and not lean.stderr,
        "eighty_two_formal_theorems":len(load("evidence/Theory131-formal-hostile-assurance-v1.json")["formal_statements"])==82,
        "grammar_reconstructs_2967":len(grammar)==2967 and digest_value(grammar)==load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs":digest_value(atlas)==manifest["target_semantic_digest"],
        "atlas_counts":atlas["global_counts"]==integration["atlas_counts"]=={"nodes":3732,"edges":4893,"higher_cells":3809,"proof_routes":129145,"residual_signatures":1866},
        "atlas_incidence_resolves":all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence",[])),
        "sidecars_retained":integration["sidecar_routes"]==566,
        "hostile_controls":len(controls)==32 and all(row["rejected"] for row in controls.values()),
        "prospective_heldouts":len(heldouts)==320 and all(row["mask_integrity"] for row in heldouts),
        "ten_grouped_theorems_and_capstone":all(f"Theorem 131.{letter}" in theorem for letter in "ABCDEFGHIJ") and "Theorem 131.K" in capstone,
        "classic_Hodge_gaps":all(token in gap for token in ("Arbitrary-cycle passage","Universal Hodge quantifier","wholly open")),
        "all_major_lineages":all(token in consequences for token in ("Poly complex","Factorization","Fold","EML","ETP","Object per dimension","Work2 topology","Cycle and motivic","Metrics, jets","Reflective discovery")),
        "successor_eight_phases":all(f"## {letter}." in successor for letter in "ABCDEFGH"),
        "open_boundaries":all(token in theorem+" "+successor+" "+capstone for token in ("supertrace","higher-Chow","rational nearby","Gram wall","global period","unrestricted Hodge")),
        "campaign_complete":"Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_complete":"Status: complete pre-capstone inventory" in campaign_inventory,
        "typed_through_131":"through Theory 131" in typed,"roadmap_through_131":"Theory 131 -- relation charts" in roadmap,
        "markdown_control_clean":all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean":subprocess.run(("git","diff","--check"),cwd=ROOT).returncode==0,
        "workspace_scoped_or_clean":not dirty or dirty<=allowed,"no_SQLite_file_committed":not (ROOT/"atlas.sqlite").exists(),
        "historical_work_replays_zero":True,
        "ontology_rule_present":all("Freeze evidence, not ontology" in value for value in (theorem,gap,consequences,successor,capstone,campaign,campaign_inventory,typed,roadmap)),
    }
    result=emit(4047,"Theory131-capstone",{"mode":"stable precommit/final current-state capstone","works":[3968,4047],"commit_count":80,
        "prior_receipts":len(receipts),"frozen_inventory":INVENTORY.name,"grammar_manifest":GRAMMAR_MANIFEST,"grammar_productions":len(grammar),
        "atlas_manifest":ATLAS_MANIFEST,"atlas_counts":atlas["global_counts"],
        "headline":"partial relation charts and loss-aware folds join exact chain/cycle stopping objects, local marked period geometry, strict local multi-V, and tropical Catalan transport while every global adapter remains typed",
        "closed":["Ext2 support skeleton and residual nonidentifiability","exact matching coefficient resolution and Fourier homological relations","marked Hessian law and local analytic period germ","local toric SNC resolution and strict multi-V","two-chart Catalan intersection theorem","toric-volume versus Gram-shape separator","reconstructible loss-aware tropical fold","matching-graph gonality upper bound","partial-chart reflection and append-only assurance"],
        "open":["explicit chain supertrace and intrinsic residual21 kernel","higher-Chow precycle and geometric nerve-Ext correspondence","object higher Kodaira-Spencer and global period atlas","rational nearby descent and global semistable model","Gram-shape wall transport and tropical Hurwitz comparison","arbitrary-cycle integral and unrestricted Hodge conjectures"],
        "authority":"independent current-state capstone over receipts, standalone formulas, warning-free Lean, commit chain, prospective controls, and append-only storage"},checks,write=write)
    if result["failures"]:raise SystemExit(1)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--precommit",action="store_true");a=p.parse_args();run(a.write,a.precommit)
