#!/usr/bin/env python3
"""Experiment 299: Work-284 independent review and publication capstone."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import differential_constraint_review as review  # noqa: E402
from apoly import differential_constraint_capstone as capstone  # noqa: E402

PARENT="119d485"
REVIEW_SOURCE="c2e1227a80e8895054344d89820827d9026bd64cf5b2a63ce1acda324fa7b40e"
CAPSTONE_SOURCE="4e0fa258d2e0b5877073e4f250db1170cdaeb891c306a81871c848f8e8423c21"
SCOPE={"apoly/differential_constraint_review.py","apoly/differential_constraint_capstone.py",
       "experiments/exp299_differential_constraint_capstone.py","theory-17.md",
       "theorem-ledger-17.json","differential-constraint-atlas.md","work-284.md"}
PUBLICATIONS={
 "theory-17.md":"d43843e071b06442bc18861fc96654decd6ac0d5262857e9fd0f5636dc7ccd0f",
 "theorem-ledger-17.json":"87d35f23e6f336224eb69cbb367da2f722c18c11097665ec0df3518a58d4cc21",
 "differential-constraint-atlas.md":"ec78a74af89477ee92182ec0378cb52497835c8c2b50a8d6f2105f8774c0b04c",
}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def sha(path): return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""

independent,comparison=review.self_check(); publication=capstone.self_check()
print("\nA. Independent reconstruction\n-----------------------------")
check("review source",sha("apoly/differential_constraint_review.py")==REVIEW_SOURCE)
check("review digest",independent.digest==review.EXPECTED_REVIEW_DIGEST)
check("review verifies",review.verify_independent_review(independent))
check("2,062 fresh checks",independent.checks==2062 and independent.failures==0)
check("guarded counts",independent.guarded_relation_counts==(4,25,20,100))
check("Jacobian/conormal",independent.jacobian_ranks==(1,1,2) and independent.dual_jacobian_failures==0)
check("generic Koszul",independent.koszul_square_checks==15 and independent.koszul_square_failures==0)
check("simplex specialization",independent.simplex_specialization_checks==21 and independent.simplex_specialization_failures==0)
check("cochain DGA/Stokes",independent.cochain_counts==(14,0,132,0,1816,0,52,0))
check("ODE and AD",independent.ode_determinants==(1,2,6,24,120,720) and independent.eml_forward_reverse_pairings==(True,True,True))
check("solution topology",independent.connected_cover_homology==(1,1) and independent.trivial_cover_homology==(2,2))
check("lazy family",independent.lazy_total_cells==15*10**12 and independent.lazy_total_stokes==52*10**12)

print("\nB. Post-seal comparison\n-----------------------")
check("twelve compared fields",comparison.agreement_count==12 and comparison.failure_count==0)
check("typed atlas selection",independent.selected_identifier=="typed-differential-constraint-atlas" and independent.selected_score==45)
check("ontology veto",independent.ontology_candidate_vetoed)

print("\nC. Read-only publication certificate\n------------------------------------")
check("capstone source",sha("apoly/differential_constraint_capstone.py")==CAPSTONE_SOURCE)
check("capstone digest",publication.digest==capstone.EXPECTED_CAPSTONE_DIGEST)
check("capstone verifies",capstone.verify_capstone_report(publication))
check("linear lineage",publication.lineage_commits_exist and publication.lineage_subjects_exact and publication.lineage_parents_exact)
check("source/work pins",publication.source_pins_ok and publication.work_pins_ok)
check("publication pins",publication.publication_pins_ok and all(sha(p)==h for p,h in PUBLICATIONS.items()))
check("ledger shape",publication.ledger_schema==17 and publication.ledger_record_count==23 and publication.ledger_dependencies_resolve)
check("focused attacks",len(publication.attacks)==13 and publication.attack_failures==0)
check("no replay",not publication.predecessor_experiment_replayed and not publication.campaign_builder_executed)

print("\nD. Scope and immutable predecessor\n----------------------------------")
check("Theory 16 immutable",sha("theory-16.md")=="77342d0581e30fef19a20e6f15207097d1a9072afcecb4eb6ac83ed067369d3c")
check("Ledger 16 immutable",sha("theorem-ledger-16.json")=="ae69e0e189d7fbf5f75af574282628d2545895a900bc4211389e1efcf7f25cde")
check("ledger JSON",json.loads((ROOT/"theorem-ledger-17.json").read_text())["schema_version"]==17)
check("parent Work283",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact seven-file scope",changed==SCOPE,sorted(changed^SCOPE))
check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
