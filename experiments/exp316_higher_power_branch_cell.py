#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import QQ,matrix
from apoly import higher_power_branch_cell as m
PARENT="051fb7ce45e63f48196fdce02fae9d2a4937ae56";SOURCE="fd965098741d6cc3a07ebea57ead3b8bb0de541db399a1c5fb6aecad098dd424";SCOPE={"apoly/higher_power_branch_cell.py","experiments/exp316_higher_power_branch_cell.py","work-301.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();checks=0
for row in r.rows:
 d1=matrix(QQ,row.d1);d2=matrix(QQ,row.d2);f0=matrix(QQ,row.f0);f1=matrix(QQ,row.f1);f2=matrix(QQ,row.f2)
 td1=matrix(QQ,m.target_boundaries()[0]);td2=matrix(QQ,m.target_boundaries()[1])
 assert d1*d2==0;checks+=1
 assert td1*f1==f0*d1 and td2*f2==f1*d2;checks+=2
 h0=d1.nrows()-d1.rank();h1=d1.ncols()-d1.rank()-d2.rank();h2=d2.ncols()-d2.rank()
 assert (h0,h1,h2)==(1,0,0);checks+=1
 bd1=matrix(QQ,[list(x[row.n:]) for x in row.d1[1:]]);assert (bd1.nrows()-bd1.rank(),bd1.ncols()-bd1.rank())==(1,1);checks+=1
assert sha("apoly/higher_power_branch_cell.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 301: {checks+7} passed, 0 failed")
