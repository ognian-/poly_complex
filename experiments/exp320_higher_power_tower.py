#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import GF,QQ,PolynomialRing,matrix
from apoly import higher_power_tower as m
PARENT="e96c8d446b34fbbbf9f6993cdbe7688669ce1cab";SOURCE="fc4f079d306771184564695233bb79f1526624425d754dc951c7eed099659c49";SCOPE={"apoly/higher_power_tower.py","experiments/exp320_higher_power_tower.py","work-305.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();checks=0
R=PolynomialRing(QQ,names=("t","u"));t,u=R.gens()
for row in r.rows:
 a,b=row.a,row.b
 J=matrix(R,[[-b*t**(b-1),1],[0,-a*u**(a-1)]])
 assert J.det().subs({u:t**b})==a*b*t**(a*b-1);checks+=1
 assert (b-1)+b*(a-1)==a*b-1;checks+=1
 images=row.mixed_radix_images;assert sorted(images)==list(range(a*b)) and m.permutation_order(images)==a*b;checks+=2
 B=matrix(QQ,row.branch_matrix);assert B.rank()==row.branch_rank;checks+=1
for row in r.characteristic_rows:
 k=GF(row.characteristic);J=matrix(k,[[-row.b,1],[0,-row.a]])
 assert J.rank()==row.punctured_conormal_rank;checks+=1
assert sha("apoly/higher_power_tower.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 305: {checks+11} passed, 0 failed")
