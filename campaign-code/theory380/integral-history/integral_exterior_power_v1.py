"""Bounded integral exterior augmentation resolution and semilinear power maps."""
from pathlib import Path
from itertools import product
import argparse,json,sys
from sage.all import matrix,ZZ,QQ

def compositions(d,n):
 if n==1:return[(d,)]
 return[(i,)+t for i in range(d+1)for t in compositions(d-i,n-1)]
def wedge(i,j):
 if i&j:return None,0
 sign=(-1)**sum(bool(i&(1<<a))and bool(j&(1<<b))for a in range(8)for b in range(a))
 return i|j,sign
def execute(v):
 if type(v)is not dict or set(v)!={'schema','variables','through_degree','power'}or v.get('schema')!='IntegralExteriorPowerInput-v1':raise ValueError('Malformed input schema')
 n=v['variables'];L=v['through_degree'];m=v['power']
 if type(n)is not int or not 1<=n<=3:raise ValueError('Literal variable count1..3')
 if type(L)is not int or not 1<=L<=5:raise ValueError('Literal degree1..5')
 if type(m)is not int or not -4<=m<=4:raise ValueError('Literal integer power-4..4')
 bases={k:[(I,a)for a in compositions(k,n)for I in range(1<<n)]for k in range(L+2)};indices={k:{b:i for i,b in enumerate(bs)}for k,bs in bases.items()};ds={};rows=[]
 for k in range(1,L+2):
  A=matrix(ZZ,len(bases[k-1]),len(bases[k]))
  for col,(I,a)in enumerate(bases[k]):
   for j,count in enumerate(a):
    if count:
     J,sg=wedge(I,1<<j)
     if sg:
      b=tuple(x-int(i==j)for i,x in enumerate(a));A[indices[k-1][J,b],col]+=sg
  ds[k]=A
  f1=[m**(I.bit_count()+k)for I,a in bases[k]];f0=[m**(I.bit_count()+k-1)for I,a in bases[k-1]]
  assert all(A[i,j]*f1[j]==f0[i]*A[i,j]for i in range(A.nrows())for j in range(A.ncols()))
  S=A.smith_form(transformation=False);invariants=[int(S[i,i])for i in range(min(S.nrows(),S.ncols()))if S[i,i]];assert all(abs(x)==1 for x in invariants)
  rows.append(dict(degree=k,free_module_rank=len(compositions(k,n)),underlying_Z_rank=len(bases[k]),differential_rank=len(invariants),nonzero_Smith_invariants=invariants,semilinear_power_diagonal=f1,differential_sparse=[[i,j,int(A[i,j])]for i,j in A.nonzero_positions()]))
 for k in range(1,L+1):
  assert ds[k]*ds[k+1]==0
  assert ds[k].ncols()-ds[k].rank()==ds[k+1].rank()
 # Augmentation E->Z has kernel rank2^n-1, exactly image d1.
 assert ds[1].rank()==(1<<n)-1
 return dict(schema='IntegralExteriorPowerResult-v1',status='checked',variables=n,through_degree=L,power=m,coefficient_ring='Z',rows=rows,finite_segment_exact=True,kernel_saturation_verified_by_unit_Smith_invariants=True,augmentation_exact=True,semilinear_comparison='x_i maps to m*x_i; e_alpha in homological degree k maps to m^k e_alpha',integral_map_not_generally_invertible=m not in[-1,1],general_presentations=False,unbounded_resolution_claimed=False,native_original_X3_comparison=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Byte limit')
  o=execute(json.loads(f.read_text()))
 except(ValueError,TypeError)as e:o=dict(schema='IntegralExteriorPowerResult-v1',status='guard-rejected',reason=str(e),automatic_promotions=0);print(json.dumps(o));return 2
 print(json.dumps(o,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
