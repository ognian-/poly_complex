"""Marked nonaugmentation exterior quotient E/(d ell), over Z."""
from pathlib import Path
from math import gcd
from functools import reduce
import argparse,json,sys
from sage.all import matrix,ZZ
def wedge(i,j):
 if i&j:return None,0
 return i|j,(-1)**sum(bool(i&(1<<a))and bool(j&(1<<b))for a in range(3)for b in range(a))
def execute(v):
 if type(v)is not dict or set(v)!={'schema','linear_form','content','through_degree','power'}or v['schema']!='ExteriorPrincipalInput-v1':raise ValueError('Exact schema required')
 ell=v['linear_form'];d=v['content'];L=v['through_degree'];m=v['power']
 if type(ell)is not list or not 2<=len(ell)<=3 or any(type(x)is not int or abs(x)>20 for x in ell)or reduce(gcd,map(abs,ell))!=1:raise ValueError('Two or three primitive literal integer coefficients required')
 if type(d)is not int or not 1<=d<=20:raise ValueError('Positive literal content1..20 required')
 if type(L)is not int or not 1<=L<=6:raise ValueError('Literal degree1..6 required')
 if type(m)is not int or abs(m)>5:raise ValueError('Literal integer power-5..5 required')
 n=len(ell);N=1<<n;A=matrix(ZZ,N,N)
 for i in range(N):
  for j,c in enumerate(ell):
   k,s=wedge(i,1<<j)
   if s:A[k,i]+=s*c
 assert A*A==0
 S=A.smith_form(transformation=False);ivs=[int(S[i,i])for i in range(N)if S[i,i]]
 assert len(ivs)==N//2 and all(abs(x)==1 for x in ivs)
 rows=[]
 for k in range(1,L+2):
  B=(d if k==1 else 1)*A;sg=B.smith_form(transformation=False);invariants=[abs(int(sg[i,i]))for i in range(N)if sg[i,i]]
  F=[m**(i.bit_count()+k)for i in range(N)];G=[m**(i.bit_count()+k-1)for i in range(N)]
  assert all(B[i,j]*F[j]==G[i]*B[i,j]for i,j in B.nonzero_positions())
  rows.append(dict(degree=k,differential_sparse=[[i,j,int(B[i,j])]for i,j in B.nonzero_positions()],nonzero_Smith_invariants=invariants,image_saturated=all(x==1 for x in invariants),semilinear_diagonal=F))
 return dict(schema='ExteriorPrincipalResult-v1',status='checked',coefficient_ring='Z',linear_form=ell,content=d,through_degree=L,power=m,algebra='Lambda_Z(x_1,...,x_n), ordered left coefficients; d(a e)=a ell e',module='E/(content*ell)',module_free_Z_rank=N//2,module_torsion_invariants=[d]*(N//2)if d>1 else[],nonaugmentation=True,rows=rows,positive_degree_exact=True,first_syzygy='E ell, a saturated integral submodule',presentation_image_saturated=d==1,proof='Primitive ell extends to a unimodular basis. Right multiplication by ell has kernel=image=E ell. Multiplication by nonzero content changes image but not kernel.',semilinear_comparison='x_i->m*x_i; e_k->m^k*e_k',general_module_Groebner_imported=False,native_original_X3_comparison=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit')
  z=execute(json.loads(f.read_text()))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(z,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
