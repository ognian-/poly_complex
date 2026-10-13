"""Classify and project onto all four actual coordinate-prism metric guards."""
from pathlib import Path
from itertools import combinations,product
import sys,json
from sage.all import QQ,matrix,vector
D=Path(__file__).parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_metric as C
def norm(A):return sum(v*v for v in A.dict().values())
def run(top):
 counts=C.FULL_COUNTS[:top+1];fiber=sum(len(list(combinations(range(4),k)))for k in range(top+1));origins=list(product(range(3),repeat=4));oi={o:i for i,o in enumerate(origins)}
 partial=matrix(QQ,81,sparse=True);G=[]
 for k,n in enumerate(counts):
  X=matrix(QQ,n,sparse=True)
  if k in [2,3]:
   u=QQ(1)/5 if k==2 else -QQ(2)/9;X[0,1]=X[1,0]=u;X[0,0]=u*u
  for (i,j),v in X.dict().items():
   a,s=C.cells._decode(k,i);b,t=C.cells._decode(k,j)
   if s==t:partial[oi[a],oi[b]]+=v
  G.append(matrix.identity(QQ,n,sparse=True)+X)
 A=matrix.identity(QQ,81,sparse=True)
 for shift in origins:
  for (i,j),v in partial.dict().items():
   a=tuple((x+y)%3 for x,y in zip(origins[i],shift));b=tuple((x+y)%3 for x,y in zip(origins[j],shift));A[oi[a],oi[b]]+=v/(81*fiber)
 assert A==A.transpose();assert min(A[i,i]-sum(abs(v)for j,v in A.row(i).dict().items()if j!=i)for i in range(81))>0
 H=[];Bs={};Ps={};Ts={}
 for k,n in enumerate(counts):
  hk=matrix(QQ,n,sparse=True)
  for aa in combinations(range(4),k):
   for (i,j),v in A.dict().items():hk[C.cells._address(origins[i],aa),C.cells._address(origins[j],aa)]=v
  H.append(hk)
  if k:Bs[k]=matrix(QQ,counts[k-1],n,{(i,j):v for j,col in enumerate(C.columns(k))for i,v in col},sparse=True)
  for axis in range(4):
   T=matrix(QQ,n,sparse=True);P=matrix(QQ,counts[k+1],n,sparse=True)if k<top else None
   for j in range(n):
    o,aa=C.cells._decode(k,j);b=list(o);b[axis]=(b[axis]+1)%3;T[C.cells._address(tuple(b),aa),j]=1
    if P is not None and axis not in aa:P[C.cells._address(o,tuple(sorted((*aa,axis)))),j]=(-1)**sum(t<axis for t in aa)
   Ts[k,axis]=T
   if P is not None:Ps[k,axis]=P
 defects=[]
 for k,n in enumerate(counts):
  if k:assert H[k-1]*Bs[k]==Bs[k]*H[k]
  for axis in range(4):
   assert H[k]*Ts[k,axis]==Ts[k,axis]*H[k]
   if k<top:assert H[k+1]*Ps[k,axis]==Ps[k,axis]*H[k]
   Q=(Bs[k+1]*Ps[k,axis]if k<top else matrix(QQ,n,sparse=True))+(Ps[k-1,axis]*Bs[k]if k else matrix(QQ,n,sparse=True))
   Z=Q-(Ts[k,axis]-matrix.identity(QQ,n,sparse=True));r=int(Z.rank())if Z else 0
   assert r==(80 if top==3 and k==3 else 0);defects.append(dict(degree=k,axis=axis,chain_homotopy_defect_rank=r))
 cost=sum(norm(g-h)for g,h in zip(G,H));Xnorm=sum(norm(g-matrix.identity(QQ,g.nrows(),sparse=True))for g in G);cor=fiber*norm(A-matrix.identity(QQ,81,sparse=True));assert cost==Xnorm-cor
 return dict(top=top,fiber_dimension=fiber,metric_commutant_real_dimension=41,origin_metric_sparse=[[int(i),int(j),str(v)]for (i,j),v in A.dict().items()],minimum_squared_distance=str(cost),correction_norm=str(cor),all_four_prism_and_adjoint_differential_translation_defects_zero=True,chain_prism_defects=defects,positive_gershgorin_lower_bound=str(min(A[i,i]-sum(abs(v)for j,v in A.row(i).dict().items()if j!=i)for i in range(81))))
def main():
 rows=[run(t)for t in [3,4]];out=dict(schema='Theory394AllPrismMetric-v1',automatic_promotions=0,rows=rows,classification='All graded symmetric metrics commuting with every actual coordinate creation prism, its flat adjoint and boundary are A on origins tensor identity on the exterior fiber, where A is symmetric translation-invariant on (Z/3)^4. Positivity is positivity of its81 Fourier eigenvalues. There are41 real independent symmetric coefficients.',proof='Creation words applied to degree0 span every retained exterior component, so commuting H is determined by A=H0 and equals A tensor identity. The degree1 boundary in each axis then forces A to commute with that axis translation. Conversely these conditions directly commute with all operators. Partial fiber trace followed by group averaging is the trace-orthogonal unital positive conditional expectation onto this algebra.',guards=['This classifies simultaneous compatibility with all four coordinate prisms, a stronger explicit requirement than the previous single-axis question.','The retained rank80 top chain-homotopy defect persists in each axis; positive metrics cannot create the absent C4 or close original85/95 attachments.','Flat coordinate prisms/adjoints and Frobenius objective are fixed. No assertion about unprovided geometric polarizations.'])
 (D/'experiments/all-prism-metric-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['top'],r['minimum_squared_distance'],r['metric_commutant_real_dimension'])for r in rows],flush=True)
if __name__=='__main__':main()
