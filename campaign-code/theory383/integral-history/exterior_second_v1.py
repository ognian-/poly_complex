"""Complete second integral left syzygy and scalar power-map comparison."""
from pathlib import Path
from math import gcd
import runpy,json,argparse,sys
from sage.all import matrix,ZZ
P=runpy.run_path('campaign-code/theory382/integral-history/exterior_two_relation_v1.py');prod=P['prod'];normal=P['normal']
def execute(d):
 if type(d)is not dict or set(d)!={'schema','rank','a','b','power'}or d['schema']!='ExteriorSecondInput-v1':raise ValueError('Exact schema required')
 n,a,b,m=[d[k]for k in('rank','a','b','power')]
 if type(n)is not int or n not in(2,3)or any(type(t)is not int or not 1<=t<=30 for t in(a,b,m)):raise ValueError('rank2/3; literal positive parameters <=30')
 N=2**n;g=gcd(a,b);A=a//g;B=b//g;old=P['execute']({'schema':'ExteriorTwoRelationInput-v1','rank':n,'a':a,'b':b});K=matrix(ZZ,old['syzygy_matrix']);L=matrix(ZZ,3*N,4*N)
 # K(p,q,r)=(p*x+B*r*y,q*y+A*r*x).
 gens=[[(0,1,1)],[(1,2,1)],[(0,2,B),(2,1,1)],[(1,1,A),(2,2,1)]]
 for u in range(N):
  for j,terms in enumerate(gens):
   for component,v,c in terms:
    w,s=prod(u,v)
    if s:L[component*N+w,j*N+u]+=c*s
 assert K*L==0
 ds=L.smith_form()[0];sm=[abs(int(ds[i,i]))for i in range(min(ds.dimensions()))if ds[i,i]]
 assert len(sm)==3*N-K.rank()and all(x==1 for x in sm)
 def scale(blocks,degree):return matrix.diagonal(ZZ,[m**(mask.bit_count()+degree)for _ in range(blocks)for mask in range(N)])
 F0,F1,F2,F3=scale(1,0),scale(2,1),scale(3,2),scale(4,3);Pres=matrix(ZZ,old['presentation']);assert F0*Pres==Pres*F1 and F1*K==K*F2 and F2*L==L*F3
 wrong=matrix(ZZ,L);wrong[2,2*N]=-B;assert K*wrong!=0
 return normal(dict(schema='ExteriorSecondResult-v1',status='checked',rank=n,a=a,b=b,power=m,second_generators=['(x,0,0)','(0,y,0)','(B*y,0,x)','(0,A*x,y)'],B=B,A=A,second_matrix=L.rows(),kernel_rank=len(sm),smith=sm,complete_second_integral_kernel=True,power_chain_comparison_degrees=[0,1,2,3],power_diagonals=[list(z.diagonal())for z in(F0,F1,F2,F3)],wrong_mixed_sign_rejected=True,coefficient_ring='Z',field_Schreyer_not_imported=True,all_higher_resolution=False,native_composable=False,automatic_promotions=0))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
 try:
  p=Path(a.input)
  if p.stat().st_size>10000:raise ValueError('Input byte limit10000')
  out=execute(json.loads(p.read_text()))
 except(ValueError,KeyError,TypeError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
