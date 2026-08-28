#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import GF,QQ,PolynomialRing,binomial
from apoly import higher_power_ad_jets as m
PARENT="6ed190c1d534d68f9a67a7c091186c97a843d049";SOURCE="fd4c2f0e036d08e5cc24a1e2b9ed8da1eb5ad27bc96c60e7523777ac3503e82e";SCOPE={"apoly/higher_power_ad_jets.py","experiments/exp321_higher_power_ad_jets.py","work-306.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();checks=0
for row in r.rows:
 n=row.n;R=PolynomialRing(QQ,[f"x{i}" for i in range(n)]);xs=R.gens();prod=R(1)
 for x in xs:prod*=x
 diagonal=sum(prod.derivative(x).subs({y:R.gen(0) for y in xs}) for x in xs)
 assert diagonal==n*R.gen(0)**(n-1);checks+=1
 U=PolynomialRing(QQ,"t");t=U.gen();d=t**n
 for _ in range(n):d=d.derivative()
 assert d(0)==row.ordinary_value_at_detection;checks+=1
for row in r.characteristic_rows:
 k=GF(row.characteristic);R=PolynomialRing(k,"t");t=R.gen();f=t**row.n;d=f;seen=None
 for order in range(1,row.n+1):
  d=d.derivative()
  if d(0)!=0 and seen is None:seen=order
 assert seen==row.ordinary_branch_detection_order;checks+=1
 hasse=[k(binomial(row.n,j))*t**(row.n-j) for j in range(1,row.n+1)]
 assert next(j+1 for j,v in enumerate(hasse) if v(0)!=0)==row.hasse_branch_detection_order;checks+=1
assert sha("apoly/higher_power_ad_jets.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 306: {checks+12} passed, 0 failed")
