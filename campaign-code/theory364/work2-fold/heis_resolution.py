"""Full untruncated Heisenberg mapping-cone resolution and changed derived receivers."""
import sys,json
from pathlib import Path
from sage.all import ZZ,QQ,matrix
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import heisenberg_probe as H
OUT=Path(__file__).resolve().parent
one={H.E:1};t={H.inv(H.X):1};y={H.Y:1};z={H.Z:1}
sub=lambda a,b:H.add((a,1),(b,-1))
prod=H.grprod
zero={}
# Row convention: input left coefficient multiplies its boundary entries on the right.
D1=[[sub(y,one)],[sub(z,one)],[sub(t,one)]]
D2=[[sub(one,z),sub(y,one),zero],[sub(prod(t,z),one),t,sub(one,y)],[zero,sub(t,one),sub(one,z)]]
D3=[[sub(prod(t,z),one),sub(z,one),sub(one,y)]]
def multiply(A,B):
 return [[H.add(*[(prod(A[i][k],B[k][j]),1) for k in range(len(B))]) for j in range(len(B[0]))] for i in range(len(A))]
def encode(A):return [[H.enc(a) for a in row] for row in A]
assert all(not v for row in multiply(D2,D1) for v in row)
assert all(not v for row in multiply(D3,D2) for v in row)
def rightmat(r,N):
 bs=H.basis(N);ix={m:i for i,m in enumerate(bs)};M=matrix(ZZ,len(bs),len(bs),0);pr=H.trunc_group(r,N)
 for j,m in enumerate(bs):
  for v,c in H.pprod({m:1},pr,N).items():M[ix[v],j]=c
 return M
def matrix_of(D,N):
 d=len(H.basis(N));M=matrix(ZZ,len(D[0])*d,len(D)*d,0)
 for i,row in enumerate(D):
  for j,r in enumerate(row):M.set_block(j*d,i*d,rightmat(r,N))
 return M
def homology(down,up):
 K=down.right_kernel().basis_matrix().transpose()
 if K.ncols()==0:return dict(free_rank=0,torsion=[],kernel_rank=0,image_rank=0)
 coords=K.change_ring(QQ).solve_right(up.change_ring(QQ));assert K*coords==up
 assert all(v in ZZ for v in coords.list());coords=matrix(ZZ,coords)
 S=coords.smith_form()[0];nonzero=[abs(int(S[i,i])) for i in range(min(S.nrows(),S.ncols())) if S[i,i]]
 return dict(free_rank=K.ncols()-len(nonzero),torsion=[v for v in nonzero if v!=1],kernel_rank=K.ncols(),image_rank=len(nonzero))
rows=[]
for N in [2,3,4,5]:
 d=len(H.basis(N));d1,d2,d3=[matrix_of(D,N) for D in [D1,D2,D3]]
 assert d1*d2==0 and d2*d3==0
 groups=[homology(matrix(ZZ,0,d,0),d1),homology(d1,d2),homology(d2,d3),homology(d3,matrix(ZZ,d,0,0))]
 rows.append(dict(N=N,rank_B=d,D1=[list(r) for r in d1],D2=[list(r) for r in d2],D3=[list(r) for r in d3],homology=groups,chain_equations_exact=True,nonflat_higher_homology=any(g['free_rank'] or g['torsion'] for g in groups[1:])))
 print('N',N,'B',d,'H',[(g['free_rank'],g['torsion']) for g in groups],flush=True)
# Orientation/order hostile: a tempting change t*z to z*t is harmless here, but t*y is not.
wrong=[row[:] for row in D3];wrong[0][0]=sub(prod(t,y),one)
bad=multiply(wrong,D2);assert any(v for row in bad for v in row)
out=dict(schema='Theory364FullIntegralHeisenbergResolution-v1',automatic_promotions=0,coefficient_ring='Z[Heis(Z)] untruncated',group_convention='xyx^-1y^-1=z; t=x^-1; t(zy)t^-1=y; tzt^-1=z',basis_C1=['y','z','t'],basis_C2=['[y,z]','tzyt^-1y^-1','tzt^-1z^-1'],basis_C3=['actual torus-shear mapping-cone cell'],chain_ranks=[1,3,3,1],right_coefficient_D1=encode(D1),right_coefficient_D2=encode(D2),right_coefficient_D3=encode(D3),D2D1_exact_untruncated_zero=True,D3D2_exact_untruncated_zero=True,full_resolution_exactness_authority='written mapping-cone proof with actual torus shear; not finite computation alone',new_bounded_regular_derived_receivers=rows,wrong_noncentral_replacement_hostile=encode(bad),original_work2_degree3_attachment=False,nonclaims=['regular truncated tensor complex exact','full original Work2 cubical higher map','a native executor or standing Discrete-Lie building map'])
(OUT/'heis-full-resolution-and-derived-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
