"""Exact nearest invariant pair of metrics preserving a declared flat adjoint."""
from pathlib import Path
import json,sys
from sage.all import QQ,matrix,vector
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).with_name('experiments')
sys.path.insert(0,str(ROOT/'apoly'));import theory348_metric as actual

def enc(A):return [[str(x) for x in r] for r in A.rows()]
def main():
 nv,nw=actual.FULL_COUNTS[2:4];B=matrix(QQ,nv,nw,{(i,j):c for j,col in enumerate(actual.columns(3)) for i,c in col},sparse=True);d=B.transpose();Ls=B*d;Lt=d*B
 def shift(k):
  n=actual.FULL_COUNTS[k];T=matrix(QQ,n,n,sparse=True)
  for j in range(n):
   o,axes=actual.cells._decode(k,j);o=list(o);o[0]=(o[0]+1)%3;T[actual.cells._address(tuple(o),axes),j]=1
  return T
 Ts,Tt=shift(2),shift(3);assert Tt*d==d*Ts
 vals=[0,3,6,9,12]
 def project(L,x,l):
  z=x
  for m in vals:
   if m!=l:z=(L*z-m*z)/(l-m)
  assert L*z==l*z
  return z
 def outer(x,y):return x.column()*y.row()
 Gs=matrix.identity(QQ,nv,sparse=True);Gt=matrix.identity(QQ,nw,sparse=True)
 terms=[]
 for side,n,u,G,T in [('source',nv,QQ(1)/5,Gs,Ts),('target',nw,-QQ(2)/9,Gt,Tt)]:
  es=[vector(QQ,n,{j:1}) for j in [0,1]]
  for i,j,c in [(0,1,u),(1,0,u),(0,0,u*u)]:
   G+=c*outer(es[i],es[j])
   for k in range(3):terms.append((side,c/3,T**k*es[i],T**k*es[j]))
  if side=='source':Gs=G
  else:Gt=G
 Ks=matrix(QQ,nv,sparse=True);Kt=matrix(QQ,nw,sparse=True);certificate=[]
 for side,c,x,y in terms:
  L=Ls if side=='source' else Lt
  for l in vals:
   px,py=project(L,x,l),project(L,y,l)
   if not px or not py:continue
   weight=c if l==0 else c/2
   if side=='source':
    Ks+=weight*outer(px,py)
    if l:Kt+=weight/l*outer(d*px,d*py)
   else:
    Kt+=weight*outer(px,py)
    if l:Ks+=weight/l*outer(B*px,B*py)
   certificate.append(dict(side=side,coefficient=str(c),eigenvalue=l,projected_x={str(i):str(v) for i,v in enumerate(px) if v},projected_y={str(i):str(v) for i,v in enumerate(py) if v}))
 Hs=matrix.identity(QQ,nv)+Ks;Ht=matrix.identity(QQ,nw)+Kt
 assert Ht*d==d*Hs and Ts.transpose()*Hs*Ts==Hs and Tt.transpose()*Ht*Tt==Ht
 # Hs^-1 d^t Ht = d^t follows from Hs d^t=d^t Ht, no huge inverse required.
 assert Hs*B==B*Ht
 Xs=Gs-matrix.identity(QQ,nv);Xt=Gt-matrix.identity(QQ,nw)
 norm=lambda M:sum(v*v for v in M.list())
 inner=lambda M,N:sum(a*b for a,b in zip(M.list(),N.list()))
 assert inner(Xs,Ks)+inner(Xt,Kt)==norm(Ks)+norm(Kt)
 cost=norm(Gs-Hs)+norm(Gt-Ht);assert cost==norm(Xs)+norm(Xt)-norm(Ks)-norm(Kt)
 Rs=sum((Ts**(-k)*Gs*Ts**k for k in range(3)),matrix(QQ,nv))/3;Rt=sum((Tt**(-k)*Gt*Tt**k for k in range(3)),matrix(QQ,nw))/3
 residual=Rt*d-d*Rs;assert residual!=0
 originaladjoint_defect=Gs*B*Tt-Ts*Gs*B # Original full inverse-based adjoint has the same equivariance criterion after invariant metrics only if it commutes; compute exact sparse inverse2x2.
 Gis=matrix.identity(QQ,nv);u=QQ(1)/5;Gis[0,1]=Gis[1,0]=-u;Gis[1,1]=1+u*u;assert Gis*Gs==matrix.identity(QQ,nv)
 Aold=Gis*B*Gt;bad=Aold*Tt-Ts*Aold;assert bad!=0
 out=dict(schema='Theory392JointAdjointMetric-v1',automatic_promotions=0,receiver='Actual addressed Theory348 cochains in degrees2 and3; differential d=B3^t',source_dimension=nv,target_dimension=nw,parameters=['1/5','-2/9'],constraint='H3*d=d*H2, equivalently retain the flat adjoint d^t after changing both metrics; both metrics commute with original order3 translation',metric_objective='sum of squared Frobenius distances to both original positive shear metrics',singular_square_values=vals,projected_low_rank_terms=certificate,minimum_squared_distance=str(cost),projection_correction_squared_norm=str(norm(Ks)+norm(Kt)),reynolds_only_compatibility_defect_rank=int(residual.rank()),nearest_pair_compatibility_defect_rank=0,nearest_pair_translation_defect_rank=0,positive_by_unital_completely_positive_projection=True,original_adjoint_translation_defect_rank=int(bad.rank()),original_adjoint_preservation_with_invariant_metrics='Impossible for this input: invariant H2,H3 and equivariant d force their adjoint to be equivariant; original adjoint fails.',guards=['The compatibility constraint preserves the flat adjoint, not the original metric adjoint.','Two adjacent degrees only; other degrees and original Psi/infinite-domain realization remain separate.','The exact projection is a retained choice depending on the stated Frobenius objective and flat differential.'])
 (OUT/'joint-adjoint-metric-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print({k:out[k] for k in ['minimum_squared_distance','reynolds_only_compatibility_defect_rank','original_adjoint_translation_defect_rank']},flush=True)
if __name__=='__main__':main()
