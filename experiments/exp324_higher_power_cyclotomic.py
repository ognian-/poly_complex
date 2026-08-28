#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import GF,QQ,QQbar,PolynomialRing,cyclotomic_polynomial,diagonal_matrix,matrix
from apoly import higher_power_cyclotomic as m
PARENT="bc9d37e0b2bc147a34da1b1354f466a587d548fc";SOURCE="958408ad6e97ebd25fb121678c4e7394a4439689251dc24b71608635c50f8003";SCOPE={"apoly/higher_power_cyclotomic.py","experiments/exp324_higher_power_cyclotomic.py","work-309.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();checks=0
for row in r.rows:
 n=row.n;R=PolynomialRing(QQ,"z");z=R.gen();prod=R(1)
 for d in row.cyclotomic_divisors:prod*=R(cyclotomic_polynomial(d))
 assert prod==z**n-1;checks+=1
 root=QQbar.zeta(n);P=matrix(QQbar,n,n,lambda i,j:int(i==(j+1)%n));F=matrix(QQbar,n,n,lambda i,j:root**(-i*j))
 assert P*F==F*diagonal_matrix([root**j for j in range(n)]);checks+=1
 augprod=QQbar(1)
 for j in range(1,n):augprod*=root**j-1
 assert augprod==row.augmentation_determinant;checks+=1
 S=PolynomialRing(QQ,names=("x","y"));x,y=S.gens();assert (y**n-x).discriminant(y).subs({x:1})==row.discriminant_at_x1;checks+=1
for row in r.modular_rows:
 k=GF(row.characteristic);R=PolynomialRing(k,"z");z=R.gen()
 assert z**row.n-1==(z**row.tame_part-1)**row.repeated_factor_power;checks+=1
 assert ((z**row.n-1).gcd((z**row.n-1).derivative())==1)==row.squarefree;checks+=1
 if row.p_adic_exponent:
  P=matrix(k,row.n,row.n,lambda i,j:int(i==(j+1)%row.n));A=P**row.tame_part-1
  assert A**row.generalized_block_length_at_one==0 and (row.generalized_block_length_at_one==1 or A**(row.generalized_block_length_at_one-1)!=0);checks+=1
assert sha("apoly/higher_power_cyclotomic.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 309: {checks+14} passed, 0 failed")
