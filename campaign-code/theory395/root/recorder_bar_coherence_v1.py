"""Length-filtered bar recursion through arity4 on actual recorder paths.

The convention is |sa|=|a|-1, b1(sa)=-s(da),
b2(sa,sb)=(-1)^|a|s(ab). The accompanying proof supplies all finite arities.
"""
from pathlib import Path
from functools import lru_cache
from itertools import product
from fractions import Fraction as Q
import json,gzip,hashlib
D=Path(__file__).parent;R=D.parents[2]
def sg(n):return -1 if n%2 else 1
class PathDGA:
 def __init__(self,n,weights):
  self.n=n;self.w=weights;self.forms=[];self.lookup={}
 def form(self,k,values):
  v=tuple(values);a=(k,v)
  if a not in self.lookup:self.lookup[a]=len(self.forms);self.forms.append(a)
  return self.lookup[a]
 def zero(self,k):return self.form(k,[Q(0)]*(self.n+1 if k==0 else self.n if k==1 else 0))
 def deg(self,a):return self.forms[a][0]
 @lru_cache(None)
 def d(self,a):
  k,v=self.forms[a];return self.form(1,[v[i+1]-v[i]for i in range(self.n)])if k==0 else self.zero(k+1)
 @lru_cache(None)
 def cup(self,a,b):
  k,x=self.forms[a];l,y=self.forms[b]
  if k==l==0:return self.form(0,[u*v for u,v in zip(x,y)])
  if k==0 and l==1:return self.form(1,[x[j]*y[j]for j in range(self.n)])
  if k==1 and l==0:return self.form(1,[x[j]*y[j+1]for j in range(self.n)])
  return self.zero(k+l)
 @lru_cache(None)
 def E(self,a):return sum(x*y for x,y in zip(self.w,self.forms[a][1]))if self.deg(a)==0 else Q(0)
 @lru_cache(None)
 def P(self,a):return self.form(0,[self.E(a)]*(self.n+1))if self.deg(a)==0 else self.zero(self.deg(a))
 @lru_cache(None)
 def h(self,a):
  if self.deg(a)!=1:return self.zero(self.deg(a)-1)
  v=[Q(0)]
  for x in self.forms[a][1]:v.append(v[-1]+x)
  c=sum(x*y for x,y in zip(self.w,v));return self.form(0,[x-c for x in v])
 @lru_cache(None)
 def obstruction(self,aa):
  n=len(aa)
  if sum(self.deg(a)for a in aa)!=n-2:return Q(0)
  out=Q(0)
  for i in range(n-1):
   eps=sg(sum(self.deg(a)-1 for a in aa[:i])+self.deg(aa[i]))
   out+=eps*self.F(aa[:i]+(self.cup(aa[i],aa[i+1]),)+aa[i+2:])
  for r in range(1,n):out-=self.F(aa[:r])*self.F(aa[r:])
  return out
 @lru_cache(None)
 def F(self,aa):
  n=len(aa)
  if n==1:return self.E(aa[0])
  if sum(self.deg(a)for a in aa)!=n-1:return Q(0)
  out=Q(0)
  for i in range(n):
   # F_n=-R_n K_n; H=-s h s^-1 contributes the second minus.
   eps=sg(sum(self.deg(a)-1 for a in aa[:i]))
   out+=eps*self.obstruction(tuple(self.P(a)for a in aa[:i])+(self.h(aa[i]),)+aa[i+1:])
  return out
 def differential_F(self,aa):
  return sum(sg(sum(self.deg(a)-1 for a in aa[:i]))*self.F(aa[:i]+(self.d(aa[i]),)+aa[i+1:])for i in range(len(aa)))
def run(path):
 n=len(path)-1;w=[Q(j+1,(n+1)*(n+2)//2)for j in range(n+1)];A=PathDGA(n,w)
 f=A.form(0,[Q(j,n)for j in range(n+1)]);g=A.form(0,[Q(int(j>n//2))for j in range(n+1)])
 forms=[f,g,A.d(f),A.d(g)];checks=[];nonzero=[]
 for arity in [2,3,4]:
  count=0
  for aa in product(forms,repeat=arity):
   if sum(A.deg(a)for a in aa)==arity-2:
    assert A.differential_F(aa)==A.obstruction(aa),(arity,aa);count+=1
   if arity==4 and sum(A.deg(a)for a in aa)==3:
    v=A.F(aa)
    if v:nonzero.append(dict(inputs=[forms.index(a)for a in aa],value=str(v)))
  checks.append(dict(arity=arity,exact_bar_equations=count))
 assert nonzero
 # Faithful refined state pushes to the old state under monotone collapse.
 wf=[]
 for q in w[:-1]:wf.extend([q/2,q/2])
 wf.append(w[-1]);B=PathDGA(2*n,wf)
 def pull(a):
  k,x=A.forms[a]
  if k==0:return B.form(0,[x[j//2]for j in range(2*n+1)])
  if k==1:return B.form(1,[x[j//2]if j%2 else Q(0)for j in range(2*n)])
  return B.zero(k)
 for a in forms:
  assert B.E(pull(a))==A.E(a)
  assert B.forms[B.h(pull(a))]==B.forms[pull(A.h(a))]
 for a,b in product(forms,repeat=2):assert B.forms[B.cup(pull(a),pull(b))]==B.forms[pull(A.cup(a,b))]
 checked=[]
 for sample in nonzero[:4]:
  aa=tuple(forms[i]for i in sample['inputs']);assert B.F(tuple(pull(a)for a in aa))==A.F(aa);checked.append(sample)
 return dict(edges=n,bar_checks=checks,nonzero_F4_count=len(nonzero),nonzero_F4_samples=nonzero[:8],binary_refinement_F4_samples=checked,coarse_state='triangular(j+1)',fine_state='w_j/2 at2j and2j+1 for j<n; w_n at2n',faithful_states=True)
def main():
 src=R/'campaign-code/theory392/integral-history/native-three-connector-v1.json.gz';raw=src.read_bytes();z=json.loads(gzip.decompress(raw));rows=[run(p)for p in z['full_first_macro_paths']]
 out=dict(schema='Theory395RecorderBarCoherence-v1',automatic_promotions=0,source=dict(path=str(src.relative_to(R)),sha256=hashlib.sha256(raw).hexdigest()),rows=rows,
  recursion='R_n=sum_i F_(n-1)(1^i tensor b2 tensor1)-sum_(r+s=n)b2(F_r tensor F_s). K_n=sum_i P^i tensor H tensor1, H=-s h s^-1. F_n=-R_n K_n. All tensor signs use suspended degrees.',
  proof='Lower morphism equations and b^2=0 imply delta R_n=0. The sub-DGA retract and h i=0 give R_n P^tensor n=0 and K_n P^tensor n=0. Since delta K_n=1-P^tensor n, delta(-R_n K_n)=R_n. This induction gives every finite arity on the tensor coalgebra direct sum; no infinite analytic sum is taken.',
  naturality='The monotone subdivision collapse pullback p* is strict cup, commutes with differential and the cumulative h for the displayed pushed faithful state, and intertwines E/P. The recursion is therefore natural in all finite arities; actual F4 samples are checked on both full paths.',
  authority='Written algebraic all-finite-arity derivation plus exact current-path arities2..4 and binary F4 probes; not Lean-verified or native atlas composition.',
  guards=['The weights and subdivided geometric carrier are explicit choices, not the original physical itinerary/PF state or an inserted machine instruction.','The algebraic A-infinity retraction is not a Floer/categorical-Kahler adapter or a primitive original single-recorder2cell.','All85/95 graded marking and original attachment/state comparisons remain distinct obligations.'])
 (D/'experiments').mkdir(exist_ok=True);(D/'experiments/recorder-bar-coherence-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['edges'],r['bar_checks'],r['nonzero_F4_count'])for r in rows],flush=True)
if __name__=='__main__':main()
