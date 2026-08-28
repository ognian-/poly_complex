#!/usr/bin/env python3
"""Experiment 311: Work-296 typed adapters and frozen tournament."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import derived_relative_solution_tournament as model  # noqa:E402
PARENT="1b41529";SOURCE="adfe754f5caf26795faf462e60aab892898f1343bb66260cfbb298f0624ccbf3"
SCOPE={"apoly/derived_relative_solution_tournament.py","experiments/exp311_derived_relative_solution_tournament.py","work-296.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check()
print("\nA. Evidence before tournament\n----------------------------")
check("source",sha("apoly/derived_relative_solution_tournament.py")==SOURCE)
check("report",model.verify_work296_report(r))
check("ten verified works",r.evidence_works==tuple(range(286,296)) and r.all_evidence_verified_before_tournament)
check("charter frozen",r.tournament_weight==50)
print("\nB. Typed adapters\n----------------")
for a in r.adapters:check(a.identifier,a.failures==0 and a.checks>0)
check("55 checks",r.adapter_checks==55 and r.adapter_failures==0)
check("boundary/local matrix",r.boundary_matrix_equals_swap_minus_identity)
check("N=1 symbolic matrix",r.n1_symbolic_matrix_equals_swap_minus_identity)
check("degree triple",r.degree_values==(2,2,2))
check("cotangent nonreflection",not r.cotangent_reflects_monodromy)
print("\nC. Frozen tournament\n--------------------")
check("selected",r.selected_identifier=="typed-derived-relative-root-atlas" and r.selected_score==50)
check("ontology tied raw",r.ontology_candidate_score==50)
check("ontology veto",r.ontology_candidate_vetoed)
check("fatal beats score",not r.score_overrides_fatal)
check("theorem still unclaimed",not r.theorem_preclaimed)
print("\nD. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
