"""Frobenius projection onto the graded d,d* and translation commutant."""
from pathlib import Path
import json,sys
from sage.all import QQ,matrix,vector
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(ROOT/'apoly'));import theory348_metric as C
def outer(x,y):return x.column()*y.row()
def norm(A):return sum(v*v for v in A.list())
def run(top):
 counts=C.FULL_COUNTS[:top+1];I=[matrix.identity(QQ,n,sparse=True)for n in counts]
 B={k:matrix(QQ,counts[k-1],counts[k],{(i,j):v for j,col in enumerate(C.columns(k))for i,v in col},sparse=True)for k in range(1,top+1)}
 for k in range(2,top+1):assert B[k-1]*B[k]==0
 Ts=[];prisms={}
 for k,n in enumerate(counts):
  T=matrix(QQ,n,n,sparse=True)
  if k<top:P=matrix(QQ,counts[k+1],n,sparse=True)
  for j in range(n):
   o,axes=C.cells._decode(k,j);oo=list(o);oo[0]=(oo[0]+1)%3;T[C.cells._address(tuple(oo),axes),j]=1
   if k<top and 0 not in axes:P[C.cells._address(o,(0,)+axes),j]=1
  Ts.append(T)
  if k<top:prisms[k]=P
 L=[]
 for k,n in enumerate(counts):L.append((B[k].transpose()*B[k]if k else matrix(QQ,n))+(B[k+1]*B[k+1].transpose()if k<top else matrix(QQ,n)))
 vals=[0,3,6,9,12]
 def spectral(k,x,l):
  z=x
  for m in vals:
   if m!=l:z=(L[k]*z-m*z)/(l-m)
  assert L[k]*z==l*z
  return z
 G=[matrix(QQ,A)for A in I];K=[matrix(QQ,n)for n in counts];cert=[]
 for k,u in [(2,QQ(1)/5),(3,-QQ(2)/9)]:
  es=[vector(QQ,counts[k],{j:1})for j in [0,1]]
  for a,b,c in [(0,1,u),(1,0,u),(0,0,u*u)]:
   G[k]+=c*outer(es[a],es[b])
   for shift in range(3):
    x,y=Ts[k]**shift*es[a],Ts[k]**shift*es[b]
    for l in vals:
     px,py=spectral(k,x,l),spectral(k,y,l)
     if not l:
      K[k]+=c/3*outer(px,py);continue
     for side in ['exact','coexact']:
      if side=='exact'and k:
       xx=B[k].transpose()*(B[k]*px)/l;yy=B[k].transpose()*(B[k]*py)/l;adj=k-1;tx=B[k]*xx;ty=B[k]*yy
      elif side=='coexact'and k<top:
       xx=B[k+1]*(B[k+1].transpose()*px)/l;yy=B[k+1]*(B[k+1].transpose()*py)/l;adj=k+1;tx=B[k+1].transpose()*xx;ty=B[k+1].transpose()*yy
      else:continue
      K[k]+=c/6*outer(xx,yy);K[adj]+=c/(6*l)*outer(tx,ty)
      cert.append(dict(degree=k,side=side,eigenvalue=l,coefficient=str(c/6),x={str(i):str(v)for i,v in enumerate(xx)if v},y={str(i):str(v)for i,v in enumerate(yy)if v},shift=shift))
 H=[a+b for a,b in zip(I,K)];checks=[]
 for k in range(top+1):
  assert Ts[k].transpose()*H[k]*Ts[k]==H[k] and H[k]*L[k]==L[k]*H[k]
  if k:assert H[k-1]*B[k]==B[k]*H[k]
  print('top',top,'metric',k,'checked',flush=True)
  if k<top:
   P=prisms[k];defect=H[k+1]*P-P*H[k]
   checks.append(dict(degree=k,prism_metric_defect_rank=int(defect.rank())))
 # The coordinate sweep is a genuine homotopy below the retained top; in
 # degree3 it needs the absent C4, so it is only global in the completion.
 homotopy=[]
 for k,n in enumerate(counts):
  Q=(B[k+1]*prisms[k]if k<top else matrix(QQ,n))+(prisms[k-1]*B[k]if k else matrix(QQ,n))
  defect=Q-(Ts[k]-I[k]);homotopy.append(int(defect.rank()))
  if k<top or top==4:assert defect==0
 X=[g-i for g,i in zip(G,I)];inner=sum(sum(a*b for a,b in zip(x.list(),z.list()))for x,z in zip(X,K));knorm=sum(norm(z)for z in K)
 assert inner==knorm
 cost=sum(norm(g-h)for g,h in zip(G,H));assert cost==sum(norm(x)for x in X)-knorm
 return dict(receiver='retained-3-skeleton'if top==3 else 'explicit-completed-4-torus',counts=list(counts),minimum_squared_distance=str(cost),correction_squared_norm=str(knorm),low_rank_certificate=cert,positive_by_unital_CP_conditional_expectation=True,all_adjoint_translation_and_full_laplacian_defects_zero=True,prism_metric_defects=checks,coordinate_prism_chain_homotopy_defect_ranks=homotopy)
def main():
 out=dict(schema='Theory393FullComplexMetric-v1',automatic_promotions=0,rows=[run(3),run(4)],projection='Pinch into harmonic pieces and positive-singular-value exact/coexact pairs; average the paired metrics through d/sqrt(lambda); average the commuting order3 translation. This is the trace orthogonal unital completely positive projection onto the graded commutant of d,d* and translation.',guards=['Retained C4 is absent: the second row is the separately declared completion.','Preserves flat adjoints, not the original sheared adjoints; prism compatibility is tested separately.','The nearest metric depends on the objective and flat coordinate structure; the positive gasket split metric is a different receiver and retained choice, not canonically identified.'])
 (D/'experiments/full-complex-metric-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['receiver'],r['minimum_squared_distance'],r['prism_metric_defects'],r['coordinate_prism_chain_homotopy_defect_ranks'])for r in out['rows']],flush=True)
if __name__=='__main__':main()
