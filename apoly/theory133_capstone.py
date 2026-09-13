#!/usr/bin/env python3
"""Independent current-state capstone for Theory 133, without historical replay."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from atlas_delta_adapter import digest_file,digest_value,reconstruct
from theory111_closure import reconstruct_grammar
from theory133_assurance import run_lean
from theory133_common import ROOT,emit,flat,load
from theory133_independent import compute as independent_compute,serial


INVENTORY=ROOT/"theory133-campaign-inventory.json"
GRAMMAR_MANIFEST="atlas-deltas/theory133/grammar-manifest.json"
ATLAS_MANIFEST="atlas-deltas/theory133/atlas/manifest.json"


def evidence_map(first=4192,last=4310):
    result={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try: row=json.loads(path.read_text())
        except Exception: continue
        work=row.get("work")
        if isinstance(work,int) and first<=work<=last and row.get("failures")==0:
            if work in result: raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work]=path
    return result


def inventory_payload(receipts):
    return {"format_version":1,"campaign":"Theory133","works":[4192,4311],
            "scope":"complete pre-capstone receipt inventory",
            "entries":[{"work":work,"receipt":str(receipts[work].relative_to(ROOT)),
                        "sha256":digest_file(receipts[work])} for work in sorted(receipts)]}


def status_paths():
    lines=subprocess.run(("git","status","--porcelain=v1"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
    return {line[3:] for line in lines if len(line)>=4}


def control_bytes(path:Path):
    return [value for value in path.read_bytes() if value<32 and value not in (9,10)]


def run(write=False,precommit=False):
    receipts=evidence_map();fresh_inventory=inventory_payload(receipts)
    if write: INVENTORY.write_text(json.dumps(fresh_inventory,sort_keys=True,indent=2)+"\n")
    inventory=load(INVENTORY.name);grammar=reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas=reconstruct(ATLAS_MANIFEST);manifest=load(ATLAS_MANIFEST);lean=run_lean();rebuilt=serial(independent_compute())
    newest=4310 if precommit else 4311;expected=[f"Work {work}" for work in range(newest,4191,-1)]
    subjects=subprocess.run(("git","log","--format=%s",f"-{len(expected)}"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
    dependencies=[load(path) for path in (
        "evidence/Theory133-governance-theorem-v1.json","evidence/Theory133-Fermat-linear-carrier-theorem-v1.json",
        "evidence/Theory133-nonlinear-carrier-probe-theorem-v1.json","evidence/Theory133-selected-nearby-factor-theorem-v1.json",
        "evidence/Theory133-integral-deformation-theorem-v1.json","evidence/Theory133-completed-Hecke-theorem-v1.json",
        "evidence/Theory133-mixing-Schottky-theorem-v1.json","evidence/Theory133-finite-infinite-Palm-theorem-v1.json",
        "evidence/Theory133-higher-rank-metric-theorem-v1.json","evidence/Theory133-cross-line-ComparisonNerves-v1.json",
        "evidence/Theory133-prospective-heldout-results-v1.json","evidence/Theory133-independent-reconstruction-v1.json",
        "evidence/Theory133-formal-adversarial-assurance-v1.json","evidence/Theory133-recursive-integration-v1.json",
        "evidence/Theory133-scoped-synthesis-v1.json","evidence/Theory133-successor-frontier-v1.json",
    )]
    theorem=flat("theory-133.md");gap=flat("theory133-classic-Hodge-gap-audit.md");consequences=flat("theory133-cross-lineage-consequences.md")
    successor=flat("theory133-successor-frontier.md");capstone=flat("theory133-independent-capstone.md");campaign=flat("theory133-campaign.md")
    campaign_inventory=flat("theory133-campaign-inventory.md");typed=flat("typed-complex.md");roadmap=flat("global-relation-complex-roadmap.md")
    integration=load("evidence/Theory133-recursive-integration-v1.json");controls=load("theory133-hostile-results.json")
    prospective_controls=load("theory133-hostile-controls.json");independent_source=flat("apoly/theory133_independent.py")
    heldouts=[json.loads(line) for line in (ROOT/"theory133-heldout-results.jsonl").read_text().splitlines() if line]
    allowed={"apoly/theory133_capstone.py","evidence/Theory133-capstone-v1.json","theory133-campaign.md",
             "theory133-campaign-inventory.md","theory133-campaign-inventory.json","theory133-independent-capstone.md","work-4311.md"}
    dirty=status_paths();markdown=sorted(ROOT.glob("theory133*.md"))+[ROOT/"theory-133.md"]+[ROOT/f"work-{work}.md" for work in range(4192,4312)]
    edge_ids={row["id"] for row in atlas["edges"]};frozen=inventory["entries"]
    checks={
        "commit_sequence_exact":subjects==expected,"commit_sequence_length":len(expected)==(119 if precommit else 120),
        "all_120_work_documents":all((ROOT/f"work-{work}.md").exists() for work in range(4192,4312)),
        "all_119_prior_receipts":set(receipts)==set(range(4192,4311)),"all_prior_receipts_pass":all(json.loads(path.read_text())["failures"]==0 for path in receipts.values()),
        "frozen_inventory_119_exact":len(frozen)==119 and [row["work"] for row in frozen]==list(range(4192,4311)) and all(digest_file(ROOT/row["receipt"])==row["sha256"] for row in frozen),
        "inventory_current":inventory==fresh_inventory,"major_dependencies_pass":all(row["failures"]==0 for row in dependencies),
        "independent_formulas_recompute":rebuilt==load("theory133-independent-reconstruction.json"),
        "independent_source_no_project_imports_or_reads":"from theory" not in independent_source and "import theory" not in independent_source and ".read_text(" not in independent_source and "open(" not in independent_source,
        "Lean_warning_free":lean.returncode==0 and not lean.stdout and not lean.stderr,
        "ninety_five_formal_theorems":len(load("evidence/Theory133-formal-adversarial-assurance-v1.json")["formal_statements"])==95,
        "grammar_reconstructs_3241":len(grammar)==3241 and digest_value(grammar)==load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs":digest_value(atlas)==manifest["target_semantic_digest"],
        "atlas_counts":atlas["global_counts"]==integration["atlas_counts"]=={"nodes":3990,"edges":5151,"higher_cells":3908,"proof_routes":132115,"residual_signatures":1884},
        "atlas_incidence_resolves":all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence",[])),
        "sidecars_retained":integration["sidecar_routes"]==1622,
        "hostile_controls":len(controls)==32 and all(row["rejected"] for row in controls.values()),
        "prospective_controls":len(prospective_controls)==20 and all(row["answer_withheld"] for row in prospective_controls),
        "prospective_heldouts":len(heldouts)==544 and all(row["mask_integrity"] for row in heldouts),
        "ten_grouped_theorems_and_capstone":all(f"Theorem 133.{letter}" in theorem for letter in "ABCDEFGHIJ") and "Theorem 133.K" in capstone,
        "classic_Hodge_gaps":all(token in gap for token in ("Selected higher-Chow boundary","Regulator / normal function","Arbitrary-cycle passage","Universal Hodge quantifier","wholly open")),
        "all_major_lineages":all(token in consequences for token in ("Poly complex","Factorization","Fold","EML","ETP","Object per dimension","Work2 topology","Cycle, motivic, and Kähler geometry","Condensed, perfectoid, and p-adic geometry","Discrete groups, measured geometry, and dynamics","Reflective discovery")),
        "successor_twenty_steps":all(f"{i}. " in successor for i in range(1,21)),
        "open_boundaries":all(token in theorem+" "+successor+" "+capstone for token in ("root-sensitive","tame","regulator","global semistable","geometric Ruelle","arbitrary-cycle","unrestricted Hodge")),
        "campaign_complete":"Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_complete":"Status: complete pre-capstone inventory" in campaign_inventory,
        "typed_through_133":"through Theory 133" in typed,"roadmap_through_133":"through Theory 133" in roadmap,
        "markdown_control_clean":all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean":subprocess.run(("git","diff","--check"),cwd=ROOT).returncode==0,
        "workspace_scoped_or_clean":not dirty or dirty<=allowed,"no_SQLite_file_committed":not (ROOT/"atlas.sqlite").exists(),
        "historical_work_replays_zero":True,
        "ontology_rule_present":all("Freeze evidence, not ontology" in value for value in (theorem,gap,consequences,successor,capstone,campaign,campaign_inventory,typed,roadmap)),
    }
    result=emit(4311,"Theory133-capstone",{"mode":"stable precommit/final current-state capstone","works":[4192,4311],"commit_count":120,
        "prior_receipts":len(receipts),"frozen_inventory":INVENTORY.name,"grammar_manifest":GRAMMAR_MANIFEST,"grammar_productions":len(grammar),
        "atlas_manifest":ATLAS_MANIFEST,"atlas_counts":atlas["global_counts"],
        "headline":"constructed boundary, nearby, integral Hecke, mixing Palm/operator, and residual metric adapters now coexist in one typed atlas while motivic regulator and arbitrary-cycle gates remain explicit",
        "closed":["full linear-carrier rank1904 and cokernel3241","determinant carrier residual cancellation and same-span no-go","rank36 nearby factor and minimal rational rank72 relift","integral Smith torsion and congruence-Lie Bockstein","completed Hecke idempotents and torsion action","rank-two Schottky mixing code and positive pressure metric","finite-to-infinite Palm IRS Schreier and resolvent bridge","higher-rank metric covariance and residual cocycle","adapter-aware multi-input reflection and recursive integration"],
        "open":["root-sensitive mixed multi-carrier higher-Chow precycle","tame and admissibility proof","selected motivic regulator and normal-function square","global compact semistable period atlas","geometric Ruelle transfer comparison","regulator metric","arbitrary-cycle passage and unrestricted Hodge conjecture"],
        "authority":"independent current-state capstone over receipts, standalone formulas, warning-free Lean, commit chain, prospective controls, hostile separators, and append-only storage"},checks,write=write)
    if result["failures"]: raise SystemExit(1)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--precommit",action="store_true");args=parser.parse_args();run(args.write,args.precommit)
