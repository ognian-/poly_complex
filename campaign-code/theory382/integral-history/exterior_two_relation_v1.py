"""Integral nonprincipal E/(a*x+b*y ideal) with complete signed first syzygies."""
from pathlib import Path
from math import gcd
import argparse,json,sys
from sage.all import matrix,ZZ,Integer

def prod(u,v):
 if u&v:return None,0
 return u|v,(-1)**sum((u>>i)&1 and(v>>j)&1 for i in range(3)for j in range(i))
def execute(d):
 if type(d)is not dict or set(d)!={'schema','rank','a','b'}or d['schema']!='ExteriorTwoRelationInput-v1':raise ValueError('Exact schema required')
 n,a,b=d['rank'],d['a'],d['b']
 if type(n)is not int or n not in(2,3)or any(type(t)is not int or not 1<=t<=30 for t in(a,b)):raise ValueError('Rank2/3 and literal positive a,b<=30')
 N=2**n;g=gcd(a,b);P=matrix(ZZ,N,2*N);K=matrix(ZZ,2*N,3*N)
 for u in range(N):
  for j,(v,c)in enumerate([(1,a),(2,b)]):
   w,s=prod(u,v)
   if s:P[w,j*N+u]=c*s
  for j,terms in enumerate([[(0,1,1)],[(1,2,1)],[(0,2,b//g),(1,1,a//g)]]):
   for component,v,c in terms:
    w,s=prod(u,v)
    if s:K[component*N+w,j*N+u]+=c*s
 assert P*K==0
 Ds=P.smith_form()[0];Ks=K.smith_form()[0];ps=[abs(int(Ds[i,i]))for i in range(min(Ds.dimensions()))if Ds[i,i]];ks=[abs(int(Ks[i,i]))for i in range(min(Ks.dimensions()))if Ks[i,i]]
 assert len(ks)==2*N-len(ps)and all(x==1 for x in ks)
 # Saturated submodule of full rational kernel of equal rank is the integral kernel.
 wrong=matrix(ZZ,2*N,1);wrong[2,0]=b//g;wrong[N+1,0]=-a//g;bad=P*wrong;assert bad!=0
 return dict(schema='ExteriorTwoRelationResult-v1',status='checked',rank=n,a=a,b=b,gcd=g,basis_masks=list(range(N)),presentation=P.rows(),syzygy_matrix=K.rows(),syzygy_generators=['(x,0)','(0,y)','((b/g)y,(a/g)x)'],presentation_smith=ps,syzygy_smith=ks,kernel_rank=len(ks),image_rank=len(ps),all_first_syzygies_integral=True,quotient_free_rank=N-len(ps),quotient_torsion_invariant_factors=[x for x in ps if x>1],wrong_overlap_nonzero=list(bad.column(0)),nonprincipal_reason='Degree1 image has rank2 over Q; no one homogeneous linear generator spans it.',coefficient_ring='Z',source_field_Groebner_theorem_imported=False,higher_resolution_constructed=False,native_composable=False,automatic_promotions=0)
def normal(z):
 if isinstance(z,Integer):return int(z)
 if hasattr(z,'list'):return normal(z.list())
 if isinstance(z,dict):return{k:normal(v)for k,v in z.items()}
 if isinstance(z,(tuple,list)):return[normal(v)for v in z]
 if isinstance(z,Integer):return int(z)
 return z
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit')
  z=normal(execute(json.loads(f.read_text())))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(z,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
