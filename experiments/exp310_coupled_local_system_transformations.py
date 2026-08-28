#!/usr/bin/env python3
"""Experiment 310: Work-295 symbolic transformations and extraction."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import coupled_local_system_transformations as model  # noqa:E402
PARENT="f128444";SOURCE="7df5c9406f9a1d3da1f9e1e5d9a1a63f6a861c695d6f24c09ccba6537c1770f1"
SCOPE={"apoly/coupled_local_system_transformations.py","experiments/exp310_coupled_local_system_transformations.py","work-295.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check()
print("\nA. Restriction and tiling\n------------------------")
check("source",sha("apoly/coupled_local_system_transformations.py")==SOURCE)
check("report",model.verify_work295_report(r))
check("tile arithmetic",r.tile_count==3906250000 and r.tiled_total_edge_count==10**12)
check("path restrictions",r.restriction.failures==0 and r.restriction.path_homology==(2,0))
check("local nonreflection",not r.restriction.local_restriction_reflects_global_holonomy)
print("\nB. Reindexing and seam\n---------------------")
check("rotated seam",r.rotated_seam_edge==((r.shift-1)%r.family_size,r.shift%r.family_size))
check("transport preserves",r.incidence_preserved_with_seam_transport and r.seam_transport_preserves_homology)
check("drop rejected",r.dropped_seam_rejected)
check("duplicate rejected",r.duplicated_seam_rejected)
check("orientation typed",r.reversal_requires_inverse and r.unchanged_reversal_rejected)
print("\nC. Typed extraction\n------------------")
check("typing before cost",all(c.cost_evaluated==c.semantic_type_ok for c in r.candidates))
check("three rejected",r.typing_rejections==3)
check("two eligible",r.eligible_count==2)
check("selected",r.selected_identifier=="tiled-swap-Q")
check("lazy",not r.extraction_materializes_ambient and r.ambient_iterations==0)
check("controls",all(ok for _,ok in r.controls))
print("\nD. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
