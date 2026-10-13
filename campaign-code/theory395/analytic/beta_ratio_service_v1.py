"""Strict exact checked instance for a dependency-labelled Gamma beta-ratio family."""
from fractions import Fraction as F
from pathlib import Path
import json,re,argparse,sys

def rat(x):
 if not isinstance(x,str) or not re.fullmatch(r'[0-9]+(?:/[1-9][0-9]*)?',x):raise ValueError('positive rational strings required')
 z=F(x)
 if z<=0 or z>100:raise ValueError('shape budget 0<a,b<=100')
 return z

def checked(p):
 keys={'schema','a','b','power','primitives','numerator','denominator','total'}
 if not isinstance(p,dict)or set(p)!=keys or p['schema']!='Theory395BetaRatioRequest-v1':raise ValueError('exact schema required')
 a,b=rat(p['a']),rat(p['b']);n=p['power']
 if type(n)is not int or not 0<=n<=32:raise ValueError('integer power0..32 required')
 if p['primitives']!=['A','B']or p['numerator']!='A'or p['denominator']!=['A','B']or p['total']!=['A','B']:raise ValueError('independent A,B and same denominator-total dependency required')
 moments=[F(1)]
 for k in range(n+2):moments.append(moments[-1]*(a+k)/(a+b+k))
 stein=n*(moments[n]-moments[n+1])+a*moments[n]-(a+b)*moments[n+1]
 shift=F(1)
 for k in range(n):shift*=(a+1+k)/(a+b+1+k)
 assert stein==0 and moments[n+1]==a/(a+b)*shift
 return {'schema':'Theory395BetaRatioWitness-v1','parameters':{'a':str(a),'b':str(b),'power':n},'moment':str(moments[n]),'next_moment':str(moments[n+1]),'stein_residual':str(stein),'size_bias_residual':str(moments[n+1]-a/(a+b)*shift),'independent_total_shape':str(a+b),'jacobian':'A=u*t,B=(1-u)*t, determinant=t; source Gamma densities factorize exactly','domain':'nonnegative integer powers only; arbitrary negative or singular tests need endpoint analysis','primitive_independence_is_input':True,'actual_physical_primitive_map':False,'automatic_promotions':0,'native_composition':False}

def hook(pairs):
 out={}
 for k,v in pairs:
  if k in out:raise ValueError('duplicate key')
  out[k]=v
 return out
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:
  raw=Path(args.input).read_bytes()
  if len(raw)>4096:raise ValueError('input byte budget4096')
  result=checked(json.loads(raw,object_pairs_hook=hook));out={'status':'checked-instance','result':result};code=0
 except(ValueError,TypeError,KeyError)as e:out={'status':'rejected','reason':str(e),'automatic_promotions':0};code=2
 print(json.dumps(out,indent=2));sys.exit(code)
