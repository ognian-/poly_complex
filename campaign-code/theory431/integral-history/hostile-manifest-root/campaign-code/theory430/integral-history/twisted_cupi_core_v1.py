"""A guarded cochain-level obstruction for the original twisted Postnikov continuation."""
from pathlib import Path
from itertools import combinations
import json,random
D=Path(__file__).resolve().parent;R=D.parents[2];qr=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));qrows=qr['rows'];table=qr['group_multiplication'];inv=[next(h for h in range(8)if table[g][h]==0)for g in range(8)]
def action(g,label):
 j,*e=label;r=qrows[g];return(r['puncture_permutation'][j],*(sum(r['linear'][i][k]*e[k]for k in range(4))+r['deck_seams'][j][i]for i in range(4)))
def shift(g,S):return frozenset(action(g,x)for x in S)
def plus(*sets):
 o=frozenset()
 for s in sets:o=o.symmetric_difference(s)
 return o
N=7
faces=lambda n:list(combinations(range(N),n+1))
def delta(p,a):return {f:plus(*(a.get(f[:i]+f[i+1:],frozenset())for i in range(p+2)))for f in faces(p+1)}
def add(a,b):return {f:plus(a.get(f,frozenset()),b.get(f,frozenset()))for f in set(a)|set(b)}
def cupi(p,a,q,b,i):
 n=p+q-i
 if i<0:return {f:frozenset()for f in faces(n)}
 out={}
 for f in faces(n):
  terms=[]
  for U in combinations(range(n+1),n-i):
   U0={u for j,u in enumerate(U,1)if(u+j)%2==0};U1=set(U)-U0;fa=tuple(v for j,v in enumerate(f)if j not in U0);fb=tuple(v for j,v in enumerate(f)if j not in U1)
   if len(fa)==p+1 and len(fb)==q+1:terms.append(a.get(fa,frozenset())&b.get(fb,frozenset()))
  out[f]=plus(*terms)
 return out
def clean(a):return {k:v for k,v in a.items()if v}
labels=[(0,0,0,0,0),(14,1,-1,0,2),(80,-1,0,1,0)]
