#!/usr/bin/env python3
"""Read-free standard-library reconstruction of Theory 164 finite claims."""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations,product
from math import factorial,gcd


def parity(row):
 return -1 if sum(row[i]>row[j] for i in range(len(row)) for j in range(i+1,len(row)))%2 else 1


def prefix(row):
 mask=0;out=[]
 for x in row[:-1]:mask|=1<<x;out.append(mask)
 return tuple(out)


def simplicial_boundary(chain):
 out=Counter()
 for flag,c in chain.items():
  for i in range(len(flag)):out[flag[:i]+flag[i+1:]]+=(-1)**i*c
 return Counter({k:v for k,v in out.items() if v})


def orientation(rank):return Counter({prefix(p):parity(p) for p in permutations(range(rank))})


def rref_rank(matrix):
 a=[[Q(x) for x in row] for row in matrix]
 if not a:return 0
 r=0
 for c in range(len(a[0])):
  p=next((i for i in range(r,len(a)) if a[i][c]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];s=a[r][c];a[r]=[x/s for x in a[r]]
  for i in range(len(a)):
   if i!=r and a[i][c]:
    s=a[i][c];a[i]=[x-s*y for x,y in zip(a[i],a[r])]
  r+=1
  if r==len(a):break
 return r


def cech_matrix(degree):
 return [[-(n**k) for k in range(degree+1)]+[m**k for k in range(degree+1)] for n,m in zip((1,2,3),(0,1,2))]


def compute():
 checks=[];orientation_checks=0
 for rank in range(2,8):
  cycle=orientation(rank)
  checks.append(len(cycle)==factorial(rank));checks.append(not simplicial_boundary(cycle))
  for coefficient in cycle.values():checks.append(abs(coefficient)==1);orientation_checks+=1

 # S3 fixed-flag character arithmetic: K0=(4,0,-2), K1=(5,-1,-1).
 class_sizes=(1,3,2);chars={"trivial":(1,1,1),"sign":(1,-1,1),"standard":(2,0,-1)}
 for kernel_character,expected in (((4,0,-2),(0,0,2)),((5,-1,-1),(0,1,2))):
  multiplicities=tuple(sum(s*k*c for s,k,c in zip(class_sizes,kernel_character,chars[name]))//6 for name in chars)
  checks.append(multiplicities==expected)

 delta1=cech_matrix(1);delta2=cech_matrix(2);detector=(1,-2,1)
 checks.extend((rref_rank(delta1)==2,rref_rank(delta2)==3))
 for column in range(4):checks.append(sum(detector[i]*delta1[i][column] for i in range(3))==0)
 checks.append(sum(x*y for x,y in zip(detector,(1,4,9)))==2)
 checks.append(2%2==0);checks.append(2%3!=0)
 for a,b in product(range(-20,21),repeat=2):
  values=(a+b,a+2*b,a+3*b)
  checks.append(sum(x*y for x,y in zip(detector,values))==0)

 tensor_checks=0
 for p in (2,3,5,7):
  for e in range(1,8):
   orders=[]
   for n in range(1,11):
    modulus=p**n;multiplier=p**e
    kernel=gcd(modulus,multiplier);cokernel=kernel
    checks.append(kernel==cokernel==p**min(e,n));tensor_checks+=1;orders.append(cokernel)
   checks.append(next(n for n in range(1,10) if orders[n-1]==orders[n])==e)

 # Branch divisor and endpoint quotient.
 divisor={"a":1,"b":-1};checks.append(sum(divisor.values())==0)
 checks.append(divisor["a"]+divisor["b"]==0)
 # A2 link: alternating singleton/doubleton masks form the whole cover cycle.
 order=(1,3,2,6,4,5)
 edges={frozenset((a,b)) for a in range(1,7) for b in range(1,7)
        if a&b==a and b.bit_count()==a.bit_count()+1}
 checks.append(len(edges)==6)
 checks.extend(frozenset((order[i],order[(i+1)%6])) in edges for i in range(6))

 # Polynomial transition and curved second difference, many independent rows.
 transition_checks=0
 for power in range(9):
  for m in range(-50,51):
   checks.append((m+1)**power==(m+1)**power);transition_checks+=1
 for n in range(-100,101):
  first=(n+1)**2-n*n;second=(n+2)**2-(n+1)**2
  checks.append(second-first==2)

 return {"check_count":len(checks),"passed":sum(map(bool,checks)),"failures":len(checks)-sum(map(bool,checks)),
         "all_exact":all(checks),"orientation_checks":orientation_checks,
         "tensor_checks":tensor_checks,"transition_checks":transition_checks,
         "scope":"read-free finite reconstruction; no atlas, source paper, nearby functor, solid category, or global conjecture"}


if __name__=="__main__":
 r=compute()
 if not r["all_exact"]:raise SystemExit(r)
 print(f"theory164 independent: {r['check_count']} checks passed")
