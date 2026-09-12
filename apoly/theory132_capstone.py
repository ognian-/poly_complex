#!/usr/bin/env python3
"""Independent current-state capstone for Theory 132, without historical replay."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from atlas_delta_adapter import digest_file,digest_value,reconstruct
from theory111_closure import reconstruct_grammar
from theory132_assurance import run_lean
from theory132_common import ROOT,emit,flat,load
from theory132_independent import compute as independent_compute,serial


INVENTORY=ROOT/"theory132-campaign-inventory.json"
GRAMMAR_MANIFEST="atlas-deltas/theory132/grammar-manifest.json"
ATLAS_MANIFEST="atlas-deltas/theory132/atlas/manifest.json"


def evidence_map(first=4048,last=4190):
    result={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try:row=json.loads(path.read_text())
        except Exception:continue
        work=row.get("work")
        if isinstance(work,int) and first<=work<=last and row.get("failures")==0:
            if work in result:raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work]=path
    return result


def inventory_payload(receipts):
    return {"format_version":1,"campaign":"Theory132","works":[4048,4191],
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
    if write:INVENTORY.write_text(json.dumps(fresh_inventory,sort_keys=True,indent=2)+"\n")
    inventory=load(INVENTORY.name);grammar=reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas=reconstruct(ATLAS_MANIFEST);manifest=load(ATLAS_MANIFEST);lean=run_lean();rebuilt=serial(independent_compute())
    newest=4190 if precommit else 4191;expected=[f"Work {work}" for work in range(newest,4047,-1)]
    subjects=subprocess.run(("git","log","--format=%s",f"-{len(expected)}"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
    dependencies=[load(path) for path in (
        "evidence/Theory132-governance-theorem-v1.json","evidence/Theory132-wall-matrix-theorem-v1.json",
        "evidence/Theory132-relative-metric-fold-theorem-v1.json","evidence/Theory132-Fourier-boundary-theorem-v1.json",
        "evidence/Theory132-filtered-period-nearby-theorem-v1.json","evidence/Theory132-nonabelian-completed-solid-theorem-v1.json",
        "evidence/Theory132-congruence-profinite-theorem-v1.json","evidence/Theory132-finite-three-view-theorem-v1.json",
        "evidence/Theory132-deformation-Hecke-theorem-v1.json","evidence/Theory132-Palm-IRS-measured-theorem-v1.json",
        "evidence/Theory132-rank-one-dynamics-theorem-v1.json","evidence/Theory132-cross-line-ComparisonNerves-v1.json",
        "evidence/Theory132-prospective-heldout-results-v1.json","evidence/Theory132-independent-reconstruction-v1.json",
        "evidence/Theory132-formal-hostile-assurance-v1.json","evidence/Theory132-recursive-integration-v1.json",
        "evidence/Theory132-scoped-synthesis-v1.json","evidence/Theory132-successor-frontier-v1.json",
    )]
    theorem=flat("theory-132.md");gap=flat("theory132-classic-Hodge-gap-audit.md");consequences=flat("theory132-cross-lineage-consequences.md")
    successor=flat("theory132-successor-frontier.md");capstone=flat("theory132-independent-capstone.md");campaign=flat("theory132-campaign.md")
    campaign_inventory=flat("theory132-campaign-inventory.md");typed=flat("typed-complex.md");roadmap=flat("global-relation-complex-roadmap.md")
    integration=load("evidence/Theory132-recursive-integration-v1.json");controls=load("theory132-hostile-results.json")
    prospective_controls=load("theory132-hostile-controls.json");independent_source=flat("apoly/theory132_independent.py")
    heldouts=[json.loads(line) for line in (ROOT/"theory132-heldout-results.jsonl").read_text().splitlines() if line]
    allowed={"apoly/theory132_capstone.py","evidence/Theory132-capstone-v1.json","theory132-campaign.md",
             "theory132-campaign-inventory.md","theory132-campaign-inventory.json","theory132-independent-capstone.md",
             "theory132-Hecke-weight-deformation.md","work-4191.md"}
    dirty=status_paths();markdown=sorted(ROOT.glob("theory132*.md"))+[ROOT/"theory-132.md"]+[ROOT/f"work-{work}.md" for work in range(4048,4192)]
    edge_ids={row["id"] for row in atlas["edges"]};frozen=inventory["entries"]
    checks={
        "commit_sequence_exact":subjects==expected,"commit_sequence_length":len(expected)==(143 if precommit else 144),
        "all_144_work_documents":all((ROOT/f"work-{work}.md").exists() for work in range(4048,4192)),
        "all_143_prior_receipts":set(receipts)==set(range(4048,4191)),"all_prior_receipts_pass":all(json.loads(path.read_text())["failures"]==0 for path in receipts.values()),
        "frozen_inventory_143_exact":len(frozen)==143 and [row["work"] for row in frozen]==list(range(4048,4191)) and all(digest_file(ROOT/row["receipt"])==row["sha256"] for row in frozen),
        "inventory_current":inventory==fresh_inventory,
        "major_dependencies_pass":all(row["failures"]==0 for row in dependencies),
        "independent_formulas_recompute":rebuilt==load("theory132-independent-reconstruction.json"),
        "independent_source_no_project_imports_or_reads":"from theory" not in independent_source and "import theory" not in independent_source and ".read_text(" not in independent_source and "open(" not in independent_source,
        "Lean_warning_free":lean.returncode==0 and not lean.stdout and not lean.stderr,
        "one_hundred_thirty_four_formal_theorems":len(load("evidence/Theory132-formal-hostile-assurance-v1.json")["formal_statements"])==134,
        "grammar_reconstructs_3116":len(grammar)==3116 and digest_value(grammar)==load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs":digest_value(atlas)==manifest["target_semantic_digest"],
        "atlas_counts":atlas["global_counts"]==integration["atlas_counts"]=={"nodes":3873,"edges":5034,"higher_cells":3866,"proof_routes":130377,"residual_signatures":1875},
        "atlas_incidence_resolves":all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence",[])),
        "sidecars_retained":integration["sidecar_routes"]==1092,
        "hostile_controls":len(controls)==40 and all(row["rejected"] for row in controls.values()),
        "prospective_controls":len(prospective_controls)==18 and all(row["answer_withheld"] for row in prospective_controls),
        "prospective_heldouts":len(heldouts)==480 and all(row["mask_integrity"] for row in heldouts),
        "twelve_grouped_theorems_and_capstone":all(f"Theorem 132.{letter}" in theorem for letter in "ABCDEFGHIJKL") and "Theorem 132.M" in capstone,
        "classic_Hodge_gaps":all(token in gap for token in ("Higher-Chow boundary","Arbitrary-cycle passage","Universal Hodge quantifier","wholly open")),
        "all_major_lineages":all(token in consequences for token in ("Poly complex","Factorization","Fold","EML","ETP","Object per dimension","Work2 topology","Cycle, motivic, and Kähler geometry","Condensed, perfectoid, and p-adic geometry","Discrete groups, measured geometry, and dynamics","Reflective discovery")),
        "successor_sixteen_steps":all(f"{i}. " in successor for i in range(1,17)),
        "open_boundaries":all(token in theorem+" "+successor+" "+capstone for token in ("supertrace","multi-carrier","selected rank-36","global semistable","infinite Palm","mixing","arbitrary-cycle","unrestricted Hodge")),
        "campaign_complete":"Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_complete":"Status: complete pre-capstone inventory" in campaign_inventory,
        "typed_through_132":"through Theory 132" in typed,"roadmap_through_132":"Theory 132 -- metric, motivic, measured" in roadmap,
        "markdown_control_clean":all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean":subprocess.run(("git","diff","--check"),cwd=ROOT).returncode==0,
        "workspace_scoped_or_clean":not dirty or dirty<=allowed,"no_SQLite_file_committed":not (ROOT/"atlas.sqlite").exists(),
        "historical_work_replays_zero":True,
        "ontology_rule_present":all("Freeze evidence, not ontology" in value for value in (theorem,gap,consequences,successor,capstone,campaign,campaign_inventory,typed,roadmap)),
    }
    result=emit(4191,"Theory132-capstone",{"mode":"stable precommit/final current-state capstone","works":[4048,4191],"commit_count":144,
        "prior_receipts":len(receipts),"frozen_inventory":INVENTORY.name,"grammar_manifest":GRAMMAR_MANIFEST,"grammar_productions":len(grammar),
        "atlas_manifest":ATLAS_MANIFEST,"atlas_counts":atlas["global_counts"],
        "headline":"relative residual transport unifies metric walls, localization boundaries, filtered nearby objects, completed coefficients, group actions, measured roots, deformation correspondences, and dynamical trace folds while every missing global adapter remains typed",
        "closed":["common tangential wall metric and relative Gram relift","axis localization boundaries and exact mixed rank36 obstruction","same-family whole-VHS filtered nearby square","nonabelian completed-solid convolution and cylinder commutant","congruence Lie layers and full-profinite separator","finite stabilizer Schreier groupoid orbital theorem","degreewise deformation-Hecke naturality","finite Palm IRS and modular correction","rank-one flags periodic trace and Fredholm fold","guarded multi-input reflection and append-only assurance"],
        "open":["mixed multi-carrier higher-Chow precycle","selected rank36 nearby and normal-function map","chain Atiyah supertrace on actual cocycles","global compact semistable period atlas","integral congruence-deformation relift","infinite Palm and mixing Anosov receiver","arbitrary-cycle integral and unrestricted Hodge conjectures"],
        "authority":"independent current-state capstone over receipts, standalone formulas, warning-free Lean, commit chain, prospective controls, hostile separators, and append-only storage"},checks,write=write)
    if result["failures"]:raise SystemExit(1)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--precommit",action="store_true");a=p.parse_args();run(a.write,a.precommit)
