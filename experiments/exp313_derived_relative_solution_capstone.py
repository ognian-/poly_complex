#!/usr/bin/env python3
"""Experiment 313: Work-298 independent review and publication capstone."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import derived_relative_solution_review as review  # noqa:E402
from apoly import derived_relative_solution_capstone as capstone  # noqa:E402

PARENT="34afea263fce2f13eb7b6c3f9e0535e82f11825a"
REVIEW_SOURCE="1df91d516ce9492ee63d5b546c6dbea006abf8179865ff810454a5237580de3f"
CAPSTONE_SOURCE="e5fd5013d0f82860a7bd5185ff2f4ca9a841e25fa2fd4607ebd3f1489c07282b"
PUBLICATIONS={
 "theory-18.md":"52bf1b32ab8e927213d78658d3d79f1469a8557525f19c78bdb3b5b35ef86536",
 "theorem-ledger-18.json":"0ced5b1d5c66609ffe5dbadf7d4ae80ac0781eb38a88a4dca9aae46968ace98e",
 "derived-relative-solution-atlas.md":"6bdba6f2384b252e56a32ddf4dfbbfccdf5433a2a483e84f3b3039f4de5db182",
}
SCOPE={"apoly/derived_relative_solution_review.py","apoly/derived_relative_solution_capstone.py",
 "experiments/exp313_derived_relative_solution_capstone.py","theory-18.md","theorem-ledger-18.json",
 "derived-relative-solution-atlas.md","work-298.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""

independent,comparison=review.self_check();publication=capstone.self_check()
print("\nA. Independent reconstruction\n-----------------------------")
check("review source",sha("apoly/derived_relative_solution_review.py")==REVIEW_SOURCE)
check("review digest",independent.digest==review.EXPECTED_REVIEW_DIGEST)
check("review verifies",review.verify_independent_review(independent))
check("sealed before theorem",independent.theorem_absent_before_seal and comparison.theorem_imported_after_seal)
check("40 fresh checks",independent.checks==40 and independent.failures==0)
check("relative fibers",independent.relative_homology_away==(0,0) and independent.relative_homology_branch==(1,1))
check("absolute distinction",(independent.root_absolute_rank_at_branch,independent.cusp_absolute_rank_at_origin)==(1,0))
check("nonregular gap",independent.nonregular_cycle_residual=="0" and independent.nonregular_next_kernel==("x","y"))
check("cellular chains",independent.source_homology==(1,0,0) and independent.chain_map_exact)
check("literal bridge matrix",independent.boundary_equals_swap_minus_identity)
check("degree and period",independent.dlog_degree==independent.cellular_degree==2 and independent.period_pair==(2,2))
check("continuation",independent.continuation_checks==45 and independent.continuation_failures==0)
check("AD/fold",independent.ad_composition_failures==independent.occurrence_fold_failures==0)
check("factor/ETP boundary",independent.factor_syzygy_residual=="0" and independent.frozen_etp_attempts_admitted==0)
check("symbolic law",independent.symbolic_finite_failures==0 and independent.symbolic_swap_rank==2*10**12-1)
check("transformations",independent.tile_count==3906250000 and independent.restriction_failures==0)
check("tournament",independent.selected_score==independent.ontology_score==50 and independent.ontology_vetoed)

print("\nB. Post-seal theorem comparison\n------------------------------")
check("21 fields",comparison.agreement_count==21 and comparison.failure_count==0)
for field,ok in zip(comparison.fields,comparison.agreements):check("compare "+field,ok)

print("\nC. Read-only capstone\n--------------------")
check("capstone source",sha("apoly/derived_relative_solution_capstone.py")==CAPSTONE_SOURCE)
check("capstone digest",publication.digest==capstone.EXPECTED_CAPSTONE_DIGEST)
check("capstone verifies",capstone.verify_capstone_report(publication))
check("13 frozen works",publication.frozen_work_count==13 and publication.frozen_work_numbers==tuple(range(285,298)))
check("linear commits",publication.commit_objects_exist and publication.commit_subjects_exact and publication.commit_parents_exact and publication.linear_lineage_exact)
check("all artifact pins",publication.source_pins_ok and publication.experiment_pins_ok and publication.narrative_pins_ok)
check("review/theorem pins",publication.review_source_pin_ok and publication.theorem_source_pin_ok)
check("publication pins",publication.publication_pins_ok)
check("ledger",publication.ledger_schema==18 and publication.ledger_record_count==24 and publication.ledger_dependencies_resolve)
check("ledger profile",publication.ledger_status_profile==(("computed",2),("definition",3),("proved",11),("refuted",8)))
check("17 capstone attacks",publication.attack_count==17 and publication.attack_failures==0)
check("no replay",publication.campaign_module_import_count==publication.predecessor_experiment_replay_count==0)

print("\nD. Publications and scope\n------------------------")
for path,expected in PUBLICATIONS.items():check(path+" hash",sha(path)==expected)
check("immutable Theory 17",sha("theory-17.md")=="d43843e071b06442bc18861fc96654decd6ac0d5262857e9fd0f5636dc7ccd0f")
check("immutable Ledger 17",sha("theorem-ledger-17.json")=="87d35f23e6f336224eb69cbb367da2f722c18c11097665ec0df3518a58d4cc21")
check("ledger JSON",json.loads((ROOT/"theorem-ledger-18.json").read_text())["schema_version"]==18)
check("parent Work297",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact seven-file scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
