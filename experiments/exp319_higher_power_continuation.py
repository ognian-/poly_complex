#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import CyclotomicField,PolynomialRing,matrix
from apoly import higher_power_continuation as m
from apoly.higher_power_cotangent import cycle_matrix
PARENT="9ce9c6b74bac81bd11f6363d33905e26200a9e82";SOURCE="e3d51ab6c55303a79b8bcd23d07b249ec6fc6a0d579ed35947705c97aa56c1e9";SCOPE={"apoly/higher_power_continuation.py","experiments/exp319_higher_power_continuation.py","work-304.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();checks=0
for n in range(1,7):
 K=CyclotomicField(n);z=K.gen() if n>2 else K(-1 if n==2 else 1)
 R=PolynomialRing(K,names=("u","y"));u,y=R.gens();prod=R(1)
 for j in range(n):prod*=y-z**j*u
 assert prod==y**n-u**n;checks+=1
 P=matrix(K,cycle_matrix(n));assert P**n==1;checks+=1
 for w in range(-6,7):
  row=next(x for x in r.rows if x.n==n and x.winding==w)
  assert matrix(K,row.root_permutation)==P**w;checks+=1
  assert matrix(K,row.source_loop_root_permutation)==1;checks+=1
assert sha("apoly/higher_power_continuation.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 304: {checks+10} passed, 0 failed")
