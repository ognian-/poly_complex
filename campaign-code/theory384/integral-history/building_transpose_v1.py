"""Signed seven-coset tagged transpose and its exact degree7 composition."""
from pathlib import Path
from itertools import product
import json,runpy
from sage.all import matrix,ZZ
D=Path(__file__).resolve().parent;O=runpy.run_path('campaign-code/theory383/integral-history/building_chains_v1.py');RS=list(O['RS'].values());g,gi,I=[O[k]for k in('g','gi','I')];A=[gi*r for r in RS];N=7
enc=lambda m:[[str(v)for v in r]for r in m.rows()]
K=[[A[i].inverse()*A[j]for j in range(N)]for i in range(N)];assert all(K[i][j]==RS[i].inverse()*RS[j]for i,j in product(range(N),repeat=2));assert all(K[i][k]*K[k][j]==K[i][j]for i,j,k in product(range(N),repeat=3))
checks=0
for dim in (0,1,2):
 verts=[I,matrix.diagonal(ZZ,[2,1,1]),matrix.diagonal(ZZ,[2,2,1])][:dim+1]
 for i,j in product(range(N),repeat=2):
  lhs=[(tuple(tuple(str(x)for x in(K[i][j]*v).list())for v in verts[:k]+verts[k+1:]),(-1)**k)for k in range(dim+1)]if dim else[]
  rhs=[(tuple(tuple(str(x)for x in w.list())for w in [K[i][j]*v for v in verts][:k]+[K[i][j]*v for v in verts][k+1:]),(-1)**k)for k in range(dim+1)]if dim else[]
  assert lhs==rhs;checks+=1
signed=[]
for E in [matrix(ZZ,[[1,2,0],[0,1,1],[0,0,1]]),matrix(ZZ,[[1,0,0],[1,1,0],[0,1,1]])]:
 S=O['signed_matrix'](O['cocycle'](E));assert S*S.transpose()==matrix.identity(ZZ,7);assert S.transpose()==O['signed_matrix'](O['cocycle'](E.inverse()));signed.append(dict(gamma=enc(E),signed=enc(S),transpose=enc(S.transpose())))
out=dict(schema='Theory384SignedTransferTranspose-v1',tagged_matrix_K=[[enc(k)for k in row]for row in K],diagonal_terms=7,offdiagonal_terms=42,composition_identity='K^2=7K; T Tdagger=7id',boundary_checks=checks,signed_inverse_checks=signed,transpose_definition='Tdagger(tau)=sum_i e_i tensor A_i^-1 tau; K_ij=A_i^-1 A_j=r_i^-1 r_j. T(e_i tensor sigma)=A_i sigma.',coinvariant_qualification='Use the original right induced chiPrime and target chi: on coinvariants each summand of Tdagger is T^-1, so Tdagger=7T^-1. No averaging by7 in Z; normalized projection needs Z[1/7].',complex_framing=dict(field='C',group='SL3',fan_rays=[1,-1],stacky_rays=[2,-3],basepoint=1,cocharacter=[1,-1,0],bundle='trivial principalSL3 bundle; torus acts through diag(t,t^-1,1) on fibre',frame='identity at dense torus basepoint1',scaled_integral_ray_images=[[2,-2,0],[-3,3,0]],comparison_to_Q2_building=False,missing_operand='A category-changing field/valuation and equivariant bundle-to-lattice functor respecting the chosen complex framing; the source theorem supplies none.'),historical_rank1_sign_nonextension_retained=True,native_composable=False,automatic_promotions=0)
(D/'building-transpose-v1.json').write_text(json.dumps(out,indent=2));print('transpose',checks,'boundary squares')
