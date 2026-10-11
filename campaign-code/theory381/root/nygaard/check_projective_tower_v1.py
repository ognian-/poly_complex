"""Exact signed finite tensor models supporting a separate all-level tower proof."""
import json
from pathlib import Path
from sage.all import ZZ, QQ, matrix, vector
R=Path(__file__).resolve().parent

def complex_tensor(p,d,r,s,b):
 cells=[]
 for i in range(d+1):
  if i>=r:continue
  for k in (0,1):
   for t in (0,1):cells.append((i,k,t))
 degree=lambda q:2*q[0]-1+q[1]-1+q[2]
 groups={j:[q for q in cells if degree(q)==j] for j in sorted(set(map(degree,cells)))}
 out={}
 for j,basis in groups.items():
  target=groups.get(j+1,[]);D=matrix(ZZ,len(target),len(basis))
  for col,(i,k,t) in enumerate(basis):
   if k==0:D[target.index((i,1,t)),col]+=p**(s*(r-i))
   if t==0:D[target.index((i,k,1)),col]+=(-1 if (2*i-1+k)%2 else 1)*p**b
  out[j]=D
 for j in groups:
  if j+1 in out:assert out[j+1]*out[j]==0
 return groups,out

checks=[]
for p in [2,3,5]:
 for d in [1,2,3]:
  for r in [1,2,4]:
   for b in [1,2,3]:
    for s in [1,2,4]:
     G,D=complex_tensor(p,d,r,s,b);G2,D2=complex_tensor(p,d,r,s+1,b)
     maps={j:matrix.diagonal(ZZ,[p**(r-i) if k==0 else 1 for i,k,t in basis]) for j,basis in G.items()}
     for j in G:
      if j+1 in G:assert D[j]*maps[j]==maps[j+1]*D2[j]
     sectors=[]
     for i in range(min(d+1,r)):
      a=s*(r-i);c=r-i;v=vector(ZZ,[p**(b-min(a,b)),-p**(a-min(a,b))])
      assert vector(ZZ,[p**a,p**b])*v==0
      assert matrix(ZZ,2,1,[-p**b,p**a]).column(0)==-p**min(a,b)*v
      a2=a+c;v2=vector(ZZ,[p**(b-min(a2,b)),-p**(a2-min(a2,b))])
      f=matrix.diagonal(ZZ,[p**c,1]);q=p**(c+min(a,b)-min(a2,b))
      assert f*v2==q*v
      if a>=b:assert q==p**c
      sectors.append(dict(sector=i,cone_exponent=a,coefficient_exponent=b,adjacent_torsion_exponents=[min(a,b)]*2,lower_torsion_transition=q))
     checks.append(dict(prime=p,dimension=d,cut=r,level=s,coefficient_exponent=b,sectors=sectors))
# Truncating the p-adic source contraction leaves an exactly controlled tail.
contractions=[]
for p in [2,3,5]:
 for c in [1,2,3]:
  for N in [1,2,5,8]:
   a=[(j+1)**3-7*j for j in range(N+3)]
   for start in range(2):
    y=sum(p**(c*j)*a[start+j] for j in range(N))
    ynext=sum(p**(c*j)*a[start+1+j] for j in range(N))
    assert y-p**c*ynext==a[start]-p**(c*N)*a[start+N]
   contractions.append(dict(prime=p,step=c,terms=N,residual_valuation_at_least=c*N))
o=dict(schema='Theory381ProjectiveTowerExactChecks-v1',status='PASS',signed_tensor_chain_and_transition_cases=len(checks),contracting_series_tail_cases=len(contractions),checks=checks,contractions=contractions,authority='Exact finite cochain arithmetic. All-level convergence/solid tensor exchange require separate written proof and independent review.',automatic_promotions=0)
p=R/'projective-tower-exact-checks-v1.json';assert not p.exists();p.write_text(json.dumps(o,sort_keys=True,indent=2)+'\n')
print('PASS',len(checks),len(contractions))
