#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import GF,QQ,PolynomialRing
from apoly import higher_power_dlog_period as m
PARENT="ade37fa3cd50e5f8200f5004223dd60e49620334";SOURCE="7876985768c26b5e1070fa72c66ffe5923f5d3f148bb5e6b43cedb8e9e970aa2";SCOPE={"apoly/higher_power_dlog_period.py","experiments/exp318_higher_power_dlog_period.py","work-303.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();checks=0
R=PolynomialRing(QQ,"t");t=R.gen()
for row in r.rows:
 n=row.n
 assert (t**n).derivative()==n*t**(n-1);checks+=1
 assert n==row.pullback_coefficient==row.cellular_degree;checks+=1
 assert row.source_normalized_period==row.target_period_on_pushed_cycle;checks+=1
for row in r.coefficient_controls:
 k=GF(row.characteristic);S=PolynomialRing(k,"t");u=S.gen()
 assert ((u**row.n).derivative()==0)==row.formal_dlog_pullback_zero;checks+=1
assert sha("apoly/higher_power_dlog_period.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 303: {checks+9} passed, 0 failed")
