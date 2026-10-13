"""Retained rational SDR of the actual binary metric quotient, including extra H3."""
from pathlib import Path
from itertools import combinations, product
from hashlib import sha256
import json, gzip
from sage.all import QQ, matrix, vector
R=Path(__file__).resolve().parents[3]; D=Path(__file__).parent
def enc(A):return [[str(x) for x in r] for r in A.rows()]
def sparse(A):return dict(shape=[A.nrows(),A.ncols()],entries=[[i,j,str(v)] for (i,j),v in sorted(A.dict().items()) if v])
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def kron(mats):
 z=matrix(QQ,[[1]],sparse=True)
 for a in mats:z=z.tensor_product(a)
 return z
def blockdiag(mats):
 n=sum(a.nrows() for a in mats);m=sum(a.ncols() for a in mats)
 z=matrix(QQ,n,m,sparse=True);r=c=0
 for a in mats:
  for (i,j),v in a.dict().items():z[r+i,c+j]=v
  r+=a.nrows();c+=a.ncols()
 return z
def main():
 src='campaign-code/theory396/root/subdivision-quotient-v1.json'
 old=json.loads((R/src).read_bytes()); q=matrix(QQ,old['quotient_map'],sparse=True)
 b=matrix(QQ,old['quotient_boundary'],sparse=True);G=matrix(QQ,old['quotient_gram'])
 B=matrix(QQ,3,3,lambda i,j:int(i==(j+1)%3)-int(i==j),sparse=True)
 S0=matrix(QQ,6,3,{(2*j,j):1 for j in range(3)},sparse=True)
 S1=matrix(QQ,6,3,{(2*j+e,j):1 for j in range(3) for e in range(2)},sparse=True)
 inc=[q*S0,q*S1];extra=q*vector(QQ,[(-1)**j for j in range(6)])
 T0=inc[0].augment((b*extra).column());T1=inc[1].augment(extra.column())
 assert T0.det()!=0 and T1.det()!=0
 p=[T0.inverse()[:3,:],T1.inverse()[:3,:]]
 h=extra.column()*T0.inverse().row(3).row()
 one=matrix.identity(QQ,4,sparse=True);Q=[inc[k]*p[k] for k in range(2)]
 assert p[0]*b==B*p[1] and b*inc[1]==inc[0]*B
 assert b*h==one-Q[0] and h*b==one-Q[1]
 assert h*inc[0]==0 and p[1]*h==0
 assert all(p[k]*inc[k]==matrix.identity(QQ,3) for k in range(2))
 # Augmentation retained, needed for the declared square-zero cochain extension.
 aug=vector(QQ,[1]*6)*matrix(QQ,6,4,{(i,j):1 for j,i in enumerate(old['quotient_basis_indices'])})
 assert vector(QQ,[1]*3)*p[0]==aug
 orthogonal=[inc[k].transpose()*G for k in range(2)]
 orthdef=orthogonal[0]*b-B*orthogonal[1]
 assert orthdef!=0
 subsets=[list(combinations(range(4),k)) for k in range(5)]
 def differential(k,n,bb):
  z=matrix(QQ,len(subsets[k-1])*n**4,len(subsets[k])*n**4,sparse=True)
  I=matrix.identity(QQ,n,sparse=True)
  for aj,A in enumerate(subsets[k]):
   for j,axis in enumerate(A):
    target=tuple(a for a in A if a!=axis);ai=subsets[k-1].index(target)
    t=(-1)**j*kron([bb if r==axis else I for r in range(4)])
    for (r,c),v in t.dict().items():z[ai*n**4+r,aj*n**4+c]=v
  return z
 ds=[None]+[differential(k,4,b) for k in range(1,5)]
 dc=[None]+[differential(k,3,B) for k in range(1,5)]
 Is=[blockdiag([kron([inc[int(j in A)] for j in range(4)]) for A in subsets[k]]) for k in range(5)]
 Ps=[blockdiag([kron([p[int(j in A)] for j in range(4)]) for A in subsets[k]]) for k in range(5)]
 Hs=[]
 for k in range(4):
  z=matrix(QQ,len(subsets[k+1])*256,len(subsets[k])*256,sparse=True)
  for aj,A in enumerate(subsets[k]):
   for axis in range(4):
    if axis in A:continue
    target=tuple(sorted(A+(axis,)));ai=subsets[k+1].index(target)
    t=(-1)**sum(j<axis for j in A)*kron([Q[int(j in A)] if j<axis else h if j==axis else one for j in range(4)])
    for (r,c),v in t.dict().items():z[ai*256+r,aj*256+c]+=v
  Hs.append(z)
 identities=[]
 for k in range(5):
  assert Ps[k]*Is[k]==matrix.identity(QQ,Is[k].ncols())
  residual=matrix.identity(QQ,Is[k].nrows(),sparse=True)-Is[k]*Ps[k]
  left=matrix(QQ,residual.nrows(),residual.ncols(),sparse=True)
  if k<4:left+=ds[k+1]*Hs[k]
  if k>0:left+=Hs[k-1]*ds[k]
  assert left==residual
  if k:
   assert ds[k]*Is[k]==Is[k-1]*dc[k]
   assert Ps[k-1]*ds[k]==dc[k]*Ps[k]
  if k<4:
   assert Ps[k+1]*Hs[k]==0 and Hs[k]*Is[k]==0
  if k<3:assert Hs[k+1]*Hs[k]==0
  identities.append(dict(degree=k,coarse_dimension=Is[k].ncols(),quotient_dimension=Is[k].nrows(),SDR_identity=True))
  print('PASS tensorSDRdegree',k,flush=True)
 # In the three-skeleton, the omitted degree4 homotopy becomes the extra projector.
 E=ds[4]*Hs[3]
 assert E*E==E and ds[3]*E==0 and Ps[3]*E==0
 assert E.trace()==175
 assert matrix.identity(QQ,1024)-Is[3]*Ps[3]-Hs[2]*ds[3]==E
 # Preserve literal85 marks. Actual order is origin then axis; tensor order axis then origin.
 mp='campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
 M0=matrix(QQ,json.loads((R/mp).read_bytes())['full_marked_comparison']['columns'])
 M=matrix(QQ,324,85,lambda r,c:M0[4*(r%81)+(r//81),c],sparse=True)
 assert ds[3]*Is[3]*M==0 and Ps[3]*Is[3]*M==M and E*Is[3]*M==0
 quotientmetric=blockdiag([kron([G]*4)]*4)
 assert Is[3].transpose()*quotientmetric*Is[3]==matrix.identity(QQ,324)
 # Retain full exact operators compactly, with no change to historical quotient evidence.
 ops=dict(schema='Theory397QuotientSDROperators-v1',basis_order='axis subset lexicographic, then4-coordinate lexicographic origin',
   inclusions=[sparse(x) for x in Is],retractions=[sparse(x) for x in Ps],homotopies=[sparse(x) for x in Hs],
   quotient_boundaries=[sparse(x) for x in ds[1:]],extra_top_projector=sparse(E))
 raw=(json.dumps(ops,sort_keys=True,separators=(',',':'))+'\n').encode()
 opath=D/'quotient-sdr-operators-v1.json.gz';opath.write_bytes(gzip.compress(raw,mtime=0))
 out=dict(schema='Theory397QuotientRetainedSDR-v1',automatic_promotions=0,inputs=[pin(src),pin(mp)],
   quotient_retractions_1d=[enc(x) for x in p],quotient_homotopy_1d=enc(h),
   quotient_embedding_1d=[enc(x) for x in inc],split_basis=[enc(T0),enc(T1)],
   fixed_metric_orthogonal_projection_chain_defect=enc(orthdef),tensor_identities=identities,
   marked85_retained=True,marked_rank=84,extra_top_projector_trace_rank=175,
   original_H3_rank=84,quotient_H3_rank=259,
   operator_manifest=pin(str(opath.relative_to(R))),
   changed_positive_metric='Gprime_k=p_k^T R_k p_k+(1-I_k p_k)^T Gquotient_k(1-I_k p_k); R3 is actual Work2dualchainmetric after the recorded basis permutation, other Rk=I.',
   metric_proof='The two squared norms vanish together only on0; pI=1 gives I^TGprimeI=R and Ip is selfadjoint. Since Ip is a chain projection its image and kernel also reduce the graded adjoint. This replaces the fixed quotient metric.',
   declared_cup='Under C*(Q)=p^*C*(X) plus ker(I^*), give the latter its existing differential and square-zero multiplication. Coarse elements act through the chosen vertex augmentation. This is a new unital associative DGA; p^* and I^* are DGA maps. All175additional H3classes survive.',
   cup_guards=['The new DGA uses a retained augmentation and rational splitting. It does not descend the fine Serre cup; the inherited pairing6 obstruction remains.','No claim of an integral Qlattice map or physical/Floer model.','The core SDR includes full degree4 for proof; its three-skeleton retains the175top projector rather than contracting it.'],
   geometry_candidate='V=(Ei)^2 minus256selected12torsion points, retaining original81points and original3skeleton; relative retraction V~X wedge175S3 requires retained puncture arcs. Exact algebraic/geometric realization is adjudicated separately.',
   native_composition=False,whole_parent_closed=False)
 (D/'quotient-retract-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print('PASS all85marks; exact175extra projector; declared cup and changedmetric proof inputs',flush=True)
if __name__=='__main__':main()
