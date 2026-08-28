#!/usr/bin/env python3
"""Experiment 309: Work-294 coupled symbolic local system."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import coupled_symbolic_local_system as model  # noqa:E402
PARENT="515684a";SOURCE="d6fee8063e4757caaf2e31fb95879603c4081c5cd3336c29ca8b137e2f727631"
SCOPE={"apoly/coupled_symbolic_local_system.py","experiments/exp309_coupled_symbolic_local_system.py","work-294.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check();p={x.identifier:x for x in r.panels}
print("\nA. Coupled symbolic family\n-------------------------")
check("source",sha("apoly/coupled_symbolic_local_system.py")==SOURCE)
check("report",model.verify_work294_report(r))
check("scale",r.family_size==10**12 and r.ambient_iterations==0)
check("cross-index",r.cross_index_edge_count==10**12 and r.ordinary_edge_count==10**12-1)
check("one seam",r.seam_count==1 and r.seam_is_only_monodromy_location)
check("bounded matrix checks",r.total_finite_checks==15 and r.total_finite_failures==0)
print("\nB. Holonomy law\n---------------")
check("swap",(p["swap"].symbolic_differential_rank_q,p["swap"].h0_q,p["swap"].h1_q)==(2*10**12-1,1,1))
check("trivial",(p["trivial"].h0_q,p["trivial"].h1_q)==(2,2))
check("sign",(p["sign"].h0_q,p["sign"].h1_q,p["sign"].integral_h1)==(0,0,"Z/2"))
check("char2 sign",p["sign"].characteristic_two_homology==(1,1))
check("coupling matters",r.coupling_changes_homology_extensively)
check("sections",r.anti_section_rejected_by_swap_seam and r.invariant_section_survives_swap_seam)
check("not materialized",not r.materialized)
check("controls",all(ok for _,ok in r.controls))
print("\nC. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
