"""Independent actual cubical integer equations for degree-two descent.

The Smith feasibility solver never uses the proposed bilinear criterion.
"""
from pathlib import Path
from itertools import product, combinations
from functools import reduce
from math import gcd
import json, hashlib, time, gzip, runpy
from sage.all import ZZ, matrix, vector
R=Path(__file__).resolve().parents[3]
OUT=R/'campaign-code/theory377/root/integral-degree-two-controls-v1.json.gz'
PAIRS=list(combinations(range(4),2));TRIPLES=list(combinations(range(4),3))
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def add(x,y,n):return tuple((a+b)%n for a,b in zip(x,y))
def generated(n,gens):
 h={(0,0,0,0)}
 for g in gens:h={add(a,tuple(j*x for x in g),n) for a in h for j in range(n)}
 return frozenset(h)
def subgroups(n):
 V=list(product(range(n),repeat=4)); z=frozenset({(0,0,0,0)});seen={z};todo=[z]
 while todo:
  h=todo.pop()
  for v in V:
   if v in h:continue
   k=frozenset(add(a,tuple(j*x for x in v),n) for a in h for j in range(n))
   if k not in seen:seen.add(k);todo.append(k)
 return sorted(seen,key=lambda h:(len(h),sorted(h)))
def form(profile):
 a=matrix(ZZ,4)
 for (i,j),v in zip(PAIRS,profile):a[i,j]=v;a[j,i]=-v
 return a
def criterion(n,h,p):
 a=form(p);basis=[];span=generated(n,[])
 for x in sorted(h):
  if x not in span:basis.append(x);span=generated(n,basis)
 return all(all(v%n==0 for v in a*vector(ZZ,x)) for x in basis) and all((vector(ZZ,x)*a*vector(ZZ,y))%(n*n)==0 for x in basis for y in basis)
def maximum(n,p):
 d1=reduce(gcd,p,0)
 if not d1:return n**4,[0,0]
 pf=p[0]*p[5]-p[1]*p[4]+p[2]*p[3];d2=abs(pf)//d1
 assert abs(pf)%d1==0 and d2%d1==0
 return gcd(n*n,d1)*gcd(n*n,d2),[d1,d2]
def cellular(n,h):
 V=list(product(range(n),repeat=4));reps={}
 for v in V:
  if v not in reps:
   orb={add(v,t,n) for t in h};r=min(orb)
   for w in orb:reps[w]=r
 W=sorted(set(reps.values()));cols=[(I,v) for I in PAIRS for v in W];ci={x:j for j,x in enumerate(cols)}
 eq=[(J,v) for J in TRIPLES for v in W];a=matrix(ZZ,len(eq)+6,len(cols))
 for row,(J,v) in enumerate(eq):
  for j,i in enumerate(J):
   I=tuple(k for k in J if k!=i);w=list(v);w[i]=(w[i]+1)%n
   a[row,ci[I,reps[tuple(w)]]]+=(-1)**j;a[row,ci[I,reps[v]]]-=(-1)**j
 for q,I in enumerate(PAIRS):
  for v in V:
   if all(v[k]==0 for k in range(4) if k not in I):a[len(eq)+q,ci[I,reps[v]]]+=1
 d,u,vmat=a.smith_form();assert u*a*vmat==d
 rank=d.rank()
 def solve(p,reconstruct=False):
  b=vector(ZZ,[0]*len(eq)+list(p));ub=u*b
  ok=all(ub[i]%d[i,i]==0 for i in range(rank)) and all(x==0 for x in ub[rank:])
  if not(ok and reconstruct):return ok,None
  y=vector(ZZ,len(cols))
  for i in range(rank):y[i]=ub[i]//d[i,i]
  sol=vmat*y;assert a*sol==b
  atom={(I,w):int(sol[ci[I,reps[w]]]) for I in PAIRS for w in V}
  for J in TRIPLES:
   for w in V:
    charge=0
    for j,i in enumerate(J):
     I=tuple(k for k in J if k!=i);z=list(w);z[i]=(z[i]+1)%n
     charge+=(-1)**j*(atom[I,tuple(z)]-atom[I,w])
    assert charge==0
  periods=[sum(atom[I,w] for w in V if all(w[k]==0 for k in range(4) if k not in I)) for I in PAIRS];assert periods==list(p)
  stab=[t for t in V if all(atom[I,add(w,t,n)]==x for (I,w),x in atom.items())]
  return True,dict(periods=periods,all_coboundaries_zero=True,checked_three_cells=len(TRIPLES)*n**4,checked_two_cells=6*n**4,stabilizer=[list(t) for t in stab],orbit_size=n**4//len(stab),nonzero_cells=[dict(pair=list(I),vertex=list(w),value=x) for (I,w),x in atom.items() if x])
 return solve
started=time.monotonic();assert not OUT.exists()
profiles=[(0,0,0,0,0,0),(1,0,0,0,0,0),(1,0,0,0,0,1),(3,0,0,0,0,0),(3,0,0,0,0,3),(9,0,0,0,0,0),(3,0,0,0,0,9),(2,0,0,0,0,4),(4,0,0,0,0,12),(6,0,0,0,0,18),(1,2,-1,3,1,4),(3,6,-3,9,3,12),(2,4,-2,6,2,8),(9,18,-9,27,9,36),(4,8,-4,12,4,16),(0,3,6,9,12,15)]
families=[]
for n,wanted in [(2,67),(3,212)]:
 groups=subgroups(n);assert len(groups)==wanted;maxima={p:0 for p in profiles};rows=[]
 for index,h in enumerate(groups):
  solve=cellular(n,h);flags=[]
  for p in profiles:
   ok,_=solve(p);assert ok==criterion(n,h,p),(n,h,p,ok)
   flags.append(ok)
   if ok:maxima[p]=max(maxima[p],len(h))
  rows.append(dict(subgroup=[list(x) for x in sorted(h)],feasible=flags))
  if index%50==0:print('N',n,'actual subgroup',index,'/',len(groups),flush=True)
 for p in profiles:assert maxima[p]==maximum(n,p)[0],(n,p,maxima[p],maximum(n,p))
 families.append(dict(N=n,groups=len(groups),profiles=[list(p) for p in profiles],results=rows,maximum_orders=[maxima[p] for p in profiles],elementary_divisors=[maximum(n,p)[1] for p in profiles]))
 print('Completed all actual integer cellular subgroup equations for N',n,flush=True)
examples=[]
for n,p,gens in [
 (3,(3,0,0,0,0,9),[(1,0,0,0),(0,0,1,0),(0,0,0,1)]),
 (4,(4,0,0,0,0,8),[(1,0,0,0),(0,0,1,0),(0,0,0,2)]),
 (6,(6,0,0,0,0,18),[(1,0,0,0),(0,0,1,0),(0,0,0,2)]),
 (3,(3,0,0,0,0,0),[(1,0,0,0),(0,0,1,0),(0,0,0,1)])]:
 h=generated(n,gens);assert len(h)==maximum(n,p)[0]
 ok,w=cellular(n,h)(p,True);assert ok and len(w['stabilizer'])==len(h)
 examples.append(dict(N=n,periods=list(p),generators=gens,witness=w,maximum=len(h)))
 print('Actual minimizing cochain reconstructed N',n,'profile',p,flush=True)
# Hostile coefficient/radical test on the actual original cellular equations.
h=generated(3,[(1,0,0,0),(0,1,0,0)]);p=(3,0,0,0,0,0)
assert all(x%3==0 for x in p);assert not cellular(3,h)(p)[0]
# Explicit native witness retained independently of the Smith solver.
V=list(product(range(3),repeat=4));atom={(I,v):int((I==(0,1) and v[1]==0) or I==(2,3)) for I in PAIRS for v in V}
for J in TRIPLES:
 for v in V:
  total=0
  for j,i in enumerate(J):
   I=tuple(k for k in J if k!=i);t=tuple(int(k==i) for k in range(4));total+=(-1)**j*(atom[I,add(v,t,3)]-atom[I,v])
  assert total==0
periods=[sum(atom[I,v] for v in V if all(v[k]==0 for k in range(4) if k not in I)) for I in PAIRS];assert periods==[3,0,0,0,0,9]
stab=[t for t in V if all(atom[I,add(v,t,3)]==a for (I,v),a in atom.items())];assert len(stab)==27
result=dict(schema='Theory377IntegralDegreeTwoActualCellularControls-v1',status='PASS',proof=pin('campaign-code/theory377/root/integral-degree-two-stabilizer-proof-v1.md'),question=pin('campaign-code/theory377/root/degree-two-question-freeze-v1.json'),code=pin(str(Path(__file__).relative_to(R))),families=families,integer_feasibility_checks=279*len(profiles),reconstructed_minimizers=examples,hostile_mod3_zero_but_not_integrally_feasible=True,explicit_native_witness=dict(periods=periods,stabilizer=[list(x) for x in stab],orbit=3,cells=486,coboundaries=324),elapsed_seconds=time.monotonic()-started,automatic_promotions=0,formal_proof=False)
b=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode();OUT.open('xb').write(gzip.compress(b,mtime=0));print('PASS',result['integer_feasibility_checks'],'exact cellular feasibility checks',flush=True)
