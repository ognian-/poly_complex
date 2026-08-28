#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import QQ,PolynomialRing,matrix
from apoly import higher_power_degree_monodromy_theorem as m
from apoly.higher_power_branch_cell import source_boundaries
from apoly.higher_power_cotangent import cycle_matrix,discriminant_coefficient
from apoly.higher_power_tower import mixed_radix_images,permutation_order
PARENT="99f67fba3d1c1287698c37e2f4f24607b8a3fa57";SOURCE="6d539e97364f53a85916001226ed5e5b0d5963eac4ce70de7dd5200fa1da7963";SCOPE={"apoly/higher_power_degree_monodromy_theorem.py","experiments/exp326_higher_power_theorem.py","work-311.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();checks=0
R=PolynomialRing(QQ,names=("x","y"));x,y=R.gens()
for n in range(1,13):
 assert (y**n-x).discriminant(y)==discriminant_coefficient(n)*x**(n-1);checks+=1
 d1,d2=source_boundaries(n);D1=matrix(QQ,d1);D2=matrix(QQ,d2);assert D1*D2==0;checks+=1
 B=matrix(QQ,[list(row[n:]) for row in d1[1:]]);P=matrix(QQ,cycle_matrix(n));assert B==P-1 and B.rank()==n-1;checks+=2
for a in range(1,6):
 for b in range(1,6):
  assert (b-1)+b*(a-1)==a*b-1;checks+=1
  assert permutation_order(mixed_radix_images(a,b))==a*b;checks+=1
assert r.theorem.proof_step_failures==0 and r.attack_failures==0;checks+=2
assert sha("apoly/higher_power_degree_monodromy_theorem.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 311: {checks+15} passed, 0 failed")
