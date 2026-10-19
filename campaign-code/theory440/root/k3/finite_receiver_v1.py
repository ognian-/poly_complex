#!/usr/bin/env python3
"""Bounded prime-field counts on the specified actual K3/Kummer models.

Written proof supplies the fibre classification. This service computes the
finite instance; matching counts never proves geometric descent.
"""
from pathlib import Path
import json,sys,argparse,math
SCHEMA='Theory440K3FiniteCountResponse-v1'

def need(v,m):
 if not v: raise ValueError(m)
def object_pairs(pairs):
 d={}
 for k,v in pairs:
  need(k not in d,'duplicate JSON member');d[k]=v
 return d
def chi(n,p):
 t=pow(n%p,(p-1)//2,p);return 0 if t==0 else 1 if t==1 else -1

def run(d):
 need(type(d) is dict and set(d)=={'schema','prime','parameter'},'exact request fields required')
 need(d['schema']=='Theory440K3FiniteCountRequest-v1','wrong schema')
 p=d['prime'];a=d['parameter']
 need(type(p) is int and 5<=p<=101 and all(p%k for k in range(2,math.isqrt(p)+1)),'prime must be integer5..101')
 need(type(a) is int and 0<=a<p and a not in (0,1,p-1),'smooth reduced integerparameter required')
 D=(a*a-1)%p;di=pow(D,-1,p)
 ep=lambda x:(x**3+9*x*x-24*x*di+16*di*di)%p
 em=lambda x:(1-x**3)%p
 t1=-sum(chi(ep(x),p) for x in range(p));t2=-sum(chi(em(x),p) for x in range(p))
 nt=(1+sum(ep(x)==0 for x in range(p)))*(1+sum(em(x)==0 for x in range(p)))
 out={'schema':SCHEMA,'status':'PASS','accepted':True,'prime':p,'parameter':a,
      'elliptic_traces':[t1,t2],'Aminus_rational_2torsion':nt,
      'Kummer_points':1+p*p+2*p+t1*t2+p*nt,'automatic_promotions':0,
      'authority':'bounded exact finite-field count under reviewed fibre classification',
      'native_composable':False,'arithmetic_isomorphism_proved':False,
      'guard':'Same finite counts do not prove isomorphism; different counts separate these finite reductions. Any characteristic-zero conclusion needs a separate good-reduction argument.'}
 for name,c in [('Y',-1),('Ytw',di*di)]:
  e0=1+a*a
  S=sum(chi(x**3+c*(u*u-4*a*a)**3*(u-e0)**2,p) for u in range(p) for x in range(p))
  d4=[];fibres=[]
  for r in (2*a,-2*a):
   B=c*(2*r)**3*(r-e0)**2
   n=sum((x**3+B)%p==0 for x in range(p));d4.append(1+n)
   fibres.append({'place':r%p,'type':'I0*','rational_cubic_roots':n,'points':1+p*(2+n)})
  split=chi(c,p)==1
  a2=2 if split else 0;e6=6 if split else 2
  fibres.extend([{'place':e0%p,'type':'IV','split':split,'points':1+p*(1+a2)},
                 {'place':'infinity','type':'IV*','split':split,'points':1+p*(1+e6)}])
  points=(p+1)**2+S+p*(sum(d4)+a2+e6)
  out[name]={'finite_fibre_character_sum':S,'singular_fibres':fibres,'points':points,
             'equals_Kummer_count':points==out['Kummer_points']}
 return out

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:
  raw=Path(args.input).read_bytes();need(len(raw)<=4096,'input byte limit4096')
  d=json.loads(raw,object_pairs_hook=object_pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
  out=run(d)
 except (ValueError,TypeError,OSError,RecursionError,OverflowError) as e:
  print(json.dumps({'schema':SCHEMA,'status':'REJECT','accepted':False,'reason':str(e),'automatic_promotions':0}));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
