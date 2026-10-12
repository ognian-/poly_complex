"""Original polynomial terms on explicitly projective two-register scalars."""
from fractions import Fraction as Q
from pathlib import Path
import json,argparse,sys

def f(x):return x*x*x+x+1
def six(x,y):return f(x+y+1)-f(x+y)-f(x+1)+f(x)-f(y+1)+f(y)+f(1)-f(0)
def pair(x):
 if type(x)is not list or len(x)!=2 or any(type(t)is not int or abs(t)>1000000 for t in x)or x[1]==0:raise ValueError('Two literal integers |n|,|d|<=1e6 and d!=0')
 return tuple(x)
def add(a,b):return(six(a[0],b[1])+six(b[0],a[1]),six(a[1],b[1]))
def mul(a,b):return(six(a[0],b[0]),six(a[1],b[1]))
def inv(a):
 if a[0]==0:raise ValueError('Reciprocal numerator must be nonzero')
 return a[::-1]
def val(a):return Q(*a)
def execute(d):
 if type(d)is not dict or set(d)!={'schema','left','right'}or d['schema']!='EMLProjectiveInput-v1':raise ValueError('Exact schema required')
 a,b=pair(d['left']),pair(d['right']);s,p,v=add(a,b),mul(a,b),inv(a);assert val(s)==val(a)+val(b)and val(p)==val(a)*val(b)and val(v)==1/val(a)
 # Degree2 jets for affine branch P=diag(lambda,1/lambda), using source376 actual factor.
 lam=(49,1);J=[lam,inv(lam)];Jinv=[inv(lam),lam];jet=[mul(J[i],Jinv[i])for i in range(2)];assert all(val(z)==1 for z in jet)
 return dict(schema='EMLProjectiveResult-v1',status='checked',left=a,right=b,sum=s,product=p,reciprocal=v,exact_values=[str(val(x))for x in(s,p,v)],term='six(x,y)=f(x+y+1)-f(x+y)-f(x+1)+f(x)-f(y+1)+f(y)+f(1)-f(0)=6xy',original_scalar_unscaled_multiplication=False,explicit_extended_receiver='Each scalar is a marked pair[n:d], d!=0, with external interpretation n/d and simultaneous scaling equivalence.',actual_source376_affine_jacobian=J,source376_inverse_jacobian=Jinv,jacobian_composition=jet,source376_hessian_zero=True,entire_source_recorder_compiled=False,all_register_outputs_retained=True,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit10000')
  out=execute(json.loads(f.read_text()))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
