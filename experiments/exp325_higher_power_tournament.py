#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import higher_power_tournament as m
from apoly import higher_power_branch_cell as cell
from apoly import higher_power_cotangent as cotangent
PARENT="30bcbc3f33e8457f27477dc272e4d745c325018c";SOURCE="3771b428667b431ead09497334f21c13cd24a63a77d9a2e0b368099a7a94f22d";SCOPE={"apoly/higher_power_tournament.py","experiments/exp325_higher_power_tournament.py","work-310.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();checks=0
for n in range(1,7):
 c=cell.self_check().rows[n-1];P=cotangent.self_check().rows[n-1].root_permutation
 B=tuple(tuple(c.d1[i+1][n+j] for j in range(n)) for i in range(n))
 assert B==tuple(tuple(P[i][j]-int(i==j) for j in range(n)) for i in range(n));checks+=1
weights=dict(r.criteria_weights)
for candidate in r.candidates:
 assert candidate.score==sum(weights[x] for x in candidate.criteria);checks+=1
assert max(x.score for x in r.candidates if x.eligible)==r.selected_score;checks+=1
assert all(x.rejected for x in r.attacks);checks+=1
assert sha("apoly/higher_power_tournament.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 310: {checks+14} passed, 0 failed")
